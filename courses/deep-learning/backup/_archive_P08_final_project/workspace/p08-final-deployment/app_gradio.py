"""Aplikasi Web Demo Klasifikasi 5 Karakter Disney Frozen (100% CNN + Grad-CAM).
Jalankan lokal: `python app_gradio.py` atau upload folder ini ke Hugging Face Spaces (SDK: Gradio).
"""
from __future__ import annotations

from pathlib import Path
import gradio as gr
from PIL import Image

from inference_utils import load_artifacts, predict_with_guardrail

BASE_DIR = Path(__file__).resolve().parent
MODEL, MODEL_CARD, GRAD_MODEL = load_artifacts(BASE_DIR / "models" / "model_final.keras", BASE_DIR / "model_card.json")
CLASS_NAMES = list(MODEL_CARD["classes"])


def run_demo(image: Image.Image, threshold_pct: float):
    if image is None:
        return {}, None, "Silakan unggah foto figurin Frozen terlebih dahulu."
    res = predict_with_guardrail(
        image, MODEL, GRAD_MODEL, CLASS_NAMES, threshold=float(threshold_pct) / 100.0, with_gradcam=True
    )
    top3_str = " | ".join(f"{x['label']}: {x['prob_pct']:.1f}%" for x in res["top3"])
    note = (
        f"Prediksi: **{res['pred_label']}** ({res['confidence_pct']:.1f}%)

"
        f"Status Guardrail: **{res['status']}** (Ambang {res['threshold_pct']:.0f}%)

"
        f"Top-3: {top3_str}

"
        f"Kecepatan Inferensi + Grad-CAM: `{res['latency_ms']} ms`

"
        f"> *Catatan Ilmiah: Peta panas Grad-CAM adalah indikasi fokus visual kasar, bukan bukti kausal.*"
    )
    return res["probs_dict"], Image.fromarray(res["gradcam_overlay"]), note


demo = gr.Interface(
    fn=run_demo,
    inputs=[
        gr.Image(type="pil", label="Unggah Foto Figurin Frozen (Bebas Rasio — Auto EXIF & Letterbox 512x512)"),
        gr.Slider(minimum=30, maximum=85, value=50, step=5, label="Confidence Threshold / Batas Yakin (%)"),
    ],
    outputs=[
        gr.Label(num_top_classes=5, label="Probabilitas 5 Karakter (Softmax)"),
        gr.Image(type="pil", label="Visualisasi Fokus CNN (Grad-CAM)"),
        gr.Markdown(label="Ringkasan Keputusan & Guardrail"),
    ],
    title="Frozen Figurine Classifier — 100% Pure CNN + Grad-CAM",
    description="Demo CRISP-DM Fase 6 (Deployment) berbasis model_final.keras (98.085 params, 1.19 MB). Mengubah foto otomatis lewat EXIF transpose + Letterbox 512x512 agar bebas Training-Serving Skew.",
)

if __name__ == "__main__":
    demo.launch()
