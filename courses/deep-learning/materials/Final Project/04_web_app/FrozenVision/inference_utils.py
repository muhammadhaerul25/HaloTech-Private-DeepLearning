"""Production Inference, Anti-Skew Preprocessing & Grad-CAM Utilities.

Model: FrozenVision 100% Pure CNN (`model_final.keras`).
Guaranteed identical preprocessing to training pipeline:
  EXIF transpose -> RGB -> Letterbox 512x512 pad (215, 215, 215), uint8 [0..255].
  (Rescaling 1./255 runs INSIDE the Keras model — never divide by 255 twice!)
"""
from __future__ import annotations

import gc
import json
import time
from pathlib import Path
from typing import Any

import matplotlib
import numpy as np
import pandas as pd
import tensorflow as tf
from PIL import Image, ImageOps

IMG_SIZE = 512
PAD_COLOR = (215, 215, 215)


def load_artifacts(
    model_path: str | Path,
    model_card_path: str | Path,
) -> tuple[tf.keras.Model, dict[str, Any], tf.keras.Model]:
    """Load Keras CNN model, model_card.json, and Grad-CAM sub-model once."""
    card = json.loads(Path(model_card_path).read_text(encoding="utf-8"))
    model = tf.keras.models.load_model(str(model_path), compile=False)
    target_act = card.get("last_conv_activation", "relu_4")
    target_conv = card.get("last_conv_layer", "conv_4")
    layer_names = {layer.name for layer in model.layers}
    layer_name = target_act if target_act in layer_names else target_conv
    grad_model = tf.keras.Model(
        inputs=model.inputs,
        outputs=[model.get_layer(layer_name).output, model.output],
    )
    return model, card, grad_model


def preprocess_for_inference(image_input: str | Path | Image.Image) -> np.ndarray:
    """EXIF transpose + RGB + Letterbox 512x512 (identik pipeline training -> bebas Training-Serving Skew)."""
    im = Image.open(image_input) if isinstance(image_input, (str, Path)) else image_input
    rgb = ImageOps.exif_transpose(im).convert("RGB")
    if rgb.size != (IMG_SIZE, IMG_SIZE):
        rgb = ImageOps.pad(
            rgb,
            (IMG_SIZE, IMG_SIZE),
            color=PAD_COLOR,
            method=Image.Resampling.LANCZOS,
        )
    return np.asarray(rgb, dtype=np.uint8)


def predict_with_guardrail(
    image_input: str | Path | Image.Image,
    model: tf.keras.Model,
    grad_model: tf.keras.Model,
    class_names: list[str],
    threshold: float = 0.50,
    with_gradcam: bool = True,
    collect_gc: bool = False,
) -> dict[str, Any]:
    """Run single-image CNN inference with Confidence Threshold Guardrail & optional Grad-CAM."""
    t0 = time.perf_counter()
    img_uint8 = preprocess_for_inference(image_input)
    x = tf.cast(np.expand_dims(img_uint8, axis=0), tf.float32)

    if with_gradcam:
        with tf.GradientTape() as tape:
            conv_out, preds = grad_model(x, training=False)
            if isinstance(preds, (list, tuple)):
                preds = preds[0]
            top_id = int(tf.argmax(preds[0]).numpy())
            score = preds[:, top_id]
        grads = tape.gradient(score, conv_out)
        pooled = tf.reduce_mean(grads, axis=(0, 1, 2))
        hm = tf.maximum(tf.reduce_sum(conv_out[0] * pooled, axis=-1), 0.0)
        hm_max = float(tf.reduce_max(hm).numpy())
        if hm_max > 1e-10:
            hm_small = (hm / (hm_max + 1e-8)).numpy()
        else:
            hm_small = np.zeros(conv_out.shape[1:3], dtype=np.float32)
        hm_pil = Image.fromarray(np.uint8(np.clip(hm_small, 0, 1) * 255)).resize(
            (IMG_SIZE, IMG_SIZE), Image.Resampling.BILINEAR
        )
        hm_full = np.asarray(hm_pil, dtype=np.float32) / 255.0
        jet_rgb = (matplotlib.colormaps["jet"](hm_full)[..., :3] * 255.0).astype(np.float32)
        overlay = np.clip(0.58 * img_uint8.astype(np.float32) + 0.42 * jet_rgb, 0, 255).astype(np.uint8)
        probs = preds[0].numpy().astype(np.float64)
    else:
        raw_out = model(x, training=False)
        if isinstance(raw_out, (list, tuple)):
            raw_out = raw_out[0]
        probs = raw_out[0].numpy().astype(np.float64)
        top_id = int(np.argmax(probs))
        overlay = img_uint8

    latency_ms = round((time.perf_counter() - t0) * 1000.0, 1)
    order = np.argsort(-probs)
    top_conf = float(probs[top_id])
    is_confident = top_conf >= float(threshold)

    if collect_gc:
        gc.collect()

    return {
        "pred_class": class_names[top_id],
        "pred_label": class_names[top_id].title(),
        "confidence": round(top_conf, 4),
        "confidence_pct": round(top_conf * 100.0, 2),
        "threshold_pct": round(float(threshold) * 100.0, 1),
        "status": "YAKIN" if is_confident else "RAGU (PERLU VERIFIKASI MANUSIA)",
        "status_short": "YAKIN" if is_confident else "RAGU",
        "is_confident": is_confident,
        "top3": [
            {
                "class": class_names[i],
                "label": class_names[i].title(),
                "prob_pct": round(float(probs[i]) * 100.0, 2),
            }
            for i in order[:3]
        ],
        "probs_dict": {
            class_names[i].title(): round(float(probs[i]) * 100.0, 2)
            for i in range(len(class_names))
        },
        "latency_ms": latency_ms,
        "preprocessed_rgb": img_uint8,
        "gradcam_overlay": overlay,
    }


def compute_threshold_stats(df_preds: pd.DataFrame, threshold: float) -> dict[str, Any]:
    """Compute Coverage vs Answered Accuracy on Test Set predictions for a given threshold."""
    total = len(df_preds)
    if total == 0:
        return {
            "total": 0,
            "answered": 0,
            "refused": 0,
            "coverage_pct": 0.0,
            "answered_acc_pct": 0.0,
            "overall_acc_pct": 0.0,
        }
    conf_col = "confidence" if "confidence" in df_preds.columns else "pred_prob"
    # Detect whether confidence is stored in 0..1 or 0..100
    max_val = float(df_preds[conf_col].max())
    thr_val = threshold * 100.0 if max_val > 1.5 else threshold
    mask = df_preds[conf_col] >= thr_val
    answered = int(mask.sum())
    refused = int(total - answered)
    correct_col = "is_correct" if "is_correct" in df_preds.columns else "correct"
    overall_acc = float(df_preds[correct_col].mean() * 100.0)
    ans_acc = float(df_preds.loc[mask, correct_col].mean() * 100.0) if answered > 0 else 0.0
    return {
        "total": total,
        "answered": answered,
        "refused": refused,
        "coverage_pct": round((answered / total) * 100.0, 1),
        "answered_acc_pct": round(ans_acc, 1),
        "overall_acc_pct": round(overall_acc, 1),
    }
