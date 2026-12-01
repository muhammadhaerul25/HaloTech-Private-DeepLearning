"""Generate real Frozen v1 ImageNet predictions, Transfer Learning experiments,
and deterministic figures for P04: Arsitektur CNN & Transfer Learning.

Outputs saved to `materials/P04/assets/P04/`:
- Thumbnails: `thumb_anna.jpg`, `thumb_elsa.jpg`, `thumb_kristoff.jpg`,
  `thumb_olaf.jpg`, `thumb_sven.jpg`, `thumb_elsa_ramai.jpg`, `thumb_olaf_ramai.jpg`
- Theory figures:
  1. `01_cnn_evolution_timeline.png`
  2. `02_imagenet_zeroshot_frozen.png`
  3. `03_mobilenetv2_anatomy.png`
  4. `04_transfer_curves_real.png`
  5. `05_model_selection_quadrant.png`
- Hands-On visual previews (`6` steps):
  `ho_step1_zeroshot.png` .. `ho_step6_selection_table.png`
- `p04_data.json`: Genuine ImageNet Top-3 predictions, real Transfer Learning
  (Feature Extraction vs Fine-Tuning vs From Scratch) metrics, & 3-model table.
"""

from __future__ import annotations

import json
import os
import random
import sys
import time
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from PIL import Image, ImageOps

ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)

SESSION = get_session("P04")
FROZEN_DIR = ROOT_DIR / "data" / "frozen_v1"
ASSETS_DIR = SESSION.assets_dir

CLASSES = ["anna", "elsa", "kristoff", "olaf", "sven"]
COLORS = {
    "blue": "#4285F4",
    "blue_dark": "#1A73E8",
    "red": "#EA4335",
    "red_dark": "#C5221F",
    "yellow": "#FBBC04",
    "yellow_dark": "#B06000",
    "green": "#34A853",
    "green_dark": "#137333",
    "purple": "#8E24AA",
    "dark": "#202124",
    "muted": "#5F6368",
    "surface": "#F8F9FA",
    "border": "#DADCE0",
}

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "axes.edgecolor": COLORS["border"],
        "axes.linewidth": 1.0,
        "savefig.facecolor": "white",
        "figure.facecolor": "white",
    }
)


def _open_pad_224(path: Path) -> Image.Image:
    with Image.open(path) as im:
        rgb = ImageOps.exif_transpose(im).convert("RGB")
        return ImageOps.pad(rgb, (224, 224), color=(215, 215, 215))


def _open_raw_thumb(path: Path) -> Image.Image:
    with Image.open(path) as im:
        return ImageOps.exif_transpose(im).convert("RGB").resize((240, 320), Image.Resampling.BILINEAR)


def _save_fig(fig: plt.Figure, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(f"_tmp_{out_path.name}")
    fig.savefig(tmp, dpi=240, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    tmp.replace(out_path)


def build_thumbnails(df: pd.DataFrame) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for cls in CLASSES:
        row_p = df[(df["kelas"] == cls) & (df["kondisi"] == "polos")].iloc[0]
        _open_raw_thumb(FROZEN_DIR / row_p["file"]).save(ASSETS_DIR / f"thumb_{cls}.jpg", quality=90)
    for cls in ("elsa", "olaf"):
        row_r = df[(df["kelas"] == cls) & (df["kondisi"] == "ramai")].iloc[0]
        _open_raw_thumb(FROZEN_DIR / row_r["file"]).save(ASSETS_DIR / f"thumb_{cls}_ramai.jpg", quality=90)


def compute_group_split(df: pd.DataFrame) -> pd.DataFrame:
    """Deterministic StratifiedGroup assignment per sesi_foto (0 shared sessions)."""
    rng = np.random.default_rng(SEED)
    sesi_list = sorted(df["sesi_foto"].unique())
    n_tot = len(df)
    tgt = {"train": 0.70 * n_tot, "val": 0.15 * n_tot, "test": 0.15 * n_tot}
    global_dist = np.array([(df["kelas"] == c).sum() / n_tot for c in CLASSES])

    best_map, best_err = None, 1e9
    for _ in range(400):
        order = list(sesi_list)
        rng.shuffle(order)
        m = {s: "train" for s in order}
        m[order[0]] = "val"
        m[order[1]] = "test"
        sp = df["sesi_foto"].map(m)
        err = 0.0
        for k, t_cnt in tgt.items():
            sub = df[sp == k]
            err += abs(len(sub) - t_cnt) / n_tot * 2.0
            r = np.array([(sub["kelas"] == c).sum() / max(1, len(sub)) for c in CLASSES])
            err += float(np.abs(r - global_dist).sum()) + int((r == 0).sum()) * 5.0
        if err < best_err:
            best_err, best_map = err, m

    out = df.copy()
    out["split"] = out["sesi_foto"].map(best_map)
    return out


def run_imagenet_zeroshot(df: pd.DataFrame) -> tuple[dict, tf.keras.Model]:
    """Run real MobileNetV2 ImageNet predictions on sample Frozen photos."""
    full_mob = tf.keras.applications.MobileNetV2(weights="imagenet", include_top=True)
    preds_map = {}
    for cls in CLASSES:
        row = df[(df["kelas"] == cls) & (df["kondisi"] == "polos")].iloc[0]
        arr = np.asarray(_open_pad_224(FROZEN_DIR / row["file"]), dtype=np.float32)
        inp = tf.keras.applications.mobilenet_v2.preprocess_input(arr[None, ...])
        out = full_mob.predict(inp, verbose=0)
        try:
            decoded = tf.keras.applications.mobilenet_v2.decode_predictions(out, top=3)[0]
            top3 = [{"label": lbl, "prob": round(float(pr) * 100, 1)} for (_, lbl, pr) in decoded]
        except Exception:
            top_idx = np.argsort(out[0])[::-1][:3]
            top3 = [{"label": f"class_{int(i)}", "prob": round(float(out[0][i]) * 100, 1)} for i in top_idx]
        preds_map[cls] = {"file": str(row["file"]), "top3": top3}
    return preds_map, full_mob


def run_transfer_experiments(df_sp: pd.DataFrame) -> dict:
    """Execute real experiments on Frozen v1 (103 Train / 20 Val Polos / 20 Test Ramai):
    1. CNN From Scratch (weights=None MobileNet-mini / ConvNet)
    2. Tahap 1: Feature Extraction (MobileNetV2 ImageNet beku + GAP + Dropout + Dense(5))
    3. Tahap 2: Fine-Tuning (unfreeze top 25 layers, training=False on base, LR=2e-5)
    """
    cls_to_idx = {c: i for i, c in enumerate(CLASSES)}
    imgs_224 = np.stack([np.asarray(_open_pad_224(FROZEN_DIR / f), dtype=np.float32) for f in df_sp["file"]], axis=0)
    ys = np.array([cls_to_idx[c] for c in df_sp["kelas"]], dtype=np.int32)

    tr_mask = (df_sp["split"] == "train").to_numpy()
    va_mask = (df_sp["split"] == "val").to_numpy()
    te_mask = (df_sp["split"] == "test").to_numpy()

    X_tr, y_tr = imgs_224[tr_mask], ys[tr_mask]
    X_va, y_va = imgs_224[va_mask], ys[va_mask]
    X_te, y_te = imgs_224[te_mask], ys[te_mask]

    # Data augmentation (Train ONLY!)
    aug_layer = tf.keras.Sequential([
        tf.keras.layers.RandomFlip("horizontal", seed=SEED),
        tf.keras.layers.RandomRotation(0.06, seed=SEED),
        tf.keras.layers.RandomZoom(0.10, seed=SEED),
    ])

    # 1. From-Scratch 3-Block ConvNet (same 103 train images, random init!)
    tf.keras.utils.set_random_seed(SEED)
    inp_s = tf.keras.Input(shape=(224, 224, 3))
    x_s = aug_layer(inp_s)
    x_s = tf.keras.layers.Rescaling(1.0 / 255.0)(x_s)
    for f_cnt in (16, 32, 64):
        x_s = tf.keras.layers.Conv2D(f_cnt, 3, padding="same", activation="relu")(x_s)
        x_s = tf.keras.layers.MaxPooling2D(2)(x_s)
    x_s = tf.keras.layers.GlobalAveragePooling2D()(x_s)
    x_s = tf.keras.layers.Dropout(0.3)(x_s)
    out_s = tf.keras.layers.Dense(5, activation="softmax")(x_s)
    m_scratch = tf.keras.Model(inp_s, out_s, name="cnn_scratch")
    m_scratch.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    h_scr = m_scratch.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=12, batch_size=16, verbose=0)
    scr_te_acc = float(m_scratch.evaluate(X_te, y_te, verbose=0)[1]) * 100.0

    # 2. Transfer Learning Tahap 1: Feature Extraction (MobileNetV2 Base Beku)
    tf.keras.utils.set_random_seed(SEED)
    base = tf.keras.applications.MobileNetV2(
        input_shape=(224, 224, 3), include_top=False, weights="imagenet"
    )
    base.trainable = False

    inp_tl = tf.keras.Input(shape=(224, 224, 3))
    x_tl = aug_layer(inp_tl)
    x_tl = tf.keras.applications.mobilenet_v2.preprocess_input(x_tl)
    x_tl = base(x_tl, training=False)
    x_tl = tf.keras.layers.GlobalAveragePooling2D()(x_tl)
    x_tl = tf.keras.layers.Dropout(0.25)(x_tl)
    out_tl = tf.keras.layers.Dense(5, activation="softmax")(x_tl)
    m_tl = tf.keras.Model(inp_tl, out_tl, name="mobilenetv2_transfer")
    m_tl.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    fe_trainable = int(sum(int(np.prod(w.shape)) for w in m_tl.trainable_weights))
    fe_frozen = int(sum(int(np.prod(w.shape)) for w in m_tl.non_trainable_weights))
    h_fe = m_tl.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=10, batch_size=16, verbose=0)
    fe_va_acc = float(m_tl.evaluate(X_va, y_va, verbose=0)[1]) * 100.0
    fe_te_acc = float(m_tl.evaluate(X_te, y_te, verbose=0)[1]) * 100.0

    # 3. Transfer Learning Tahap 2: Fine-Tuning (unfreeze top 25 layers, keep BatchNorm frozen)
    base.trainable = True
    for layer in base.layers[:-25]:
        layer.trainable = False
    for layer in base.layers:
        if isinstance(layer, tf.keras.layers.BatchNormalization):
            layer.trainable = False
    m_tl.compile(
        optimizer=tf.keras.optimizers.Adam(2e-5),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    ft_trainable = int(sum(int(np.prod(w.shape)) for w in m_tl.trainable_weights))
    h_ft = m_tl.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=6, batch_size=16, verbose=0)
    ft_va_acc = float(m_tl.evaluate(X_va, y_va, verbose=0)[1]) * 100.0
    ft_te_acc = float(m_tl.evaluate(X_te, y_te, verbose=0)[1]) * 100.0

    # Wrong preprocess_input experiment vs right [-1,+1]
    X_raw_wrong = X_va.copy()  # unscaled [0..255] fed without preprocess_input
    raw_logits = m_tl.predict(X_va, verbose=0)
    # Test feeding X_va directly to base without preprocess_input (simulate [0..255] directly into base)
    x_raw_feat = base(X_raw_wrong, training=False)
    x_raw_pool = tf.keras.layers.GlobalAveragePooling2D()(x_raw_feat)
    # Pass through final dense head
    head_dense = m_tl.layers[-1]
    wrong_probs = head_dense(x_raw_pool).numpy()
    wrong_acc = float((wrong_probs.argmax(axis=1) == y_va).mean()) * 100.0

    return {
        "splits": {"train": int(tr_mask.sum()), "val": int(va_mask.sum()), "test": int(te_mask.sum())},
        "scratch": {
            "params": int(m_scratch.count_params()),
            "train_acc": [round(float(v) * 100, 1) for v in h_scr.history["accuracy"]],
            "val_acc": [round(float(v) * 100, 1) for v in h_scr.history["val_accuracy"]],
            "final_val_acc": round(float(h_scr.history["val_accuracy"][-1]) * 100, 1),
            "test_ramai_acc": round(scr_te_acc, 1),
        },
        "feature_extraction": {
            "total_params": int(m_tl.count_params()),
            "trainable_params": fe_trainable,
            "frozen_params": fe_frozen,
            "train_acc": [round(float(v) * 100, 1) for v in h_fe.history["accuracy"]],
            "val_acc": [round(float(v) * 100, 1) for v in h_fe.history["val_accuracy"]],
            "final_val_acc": round(fe_va_acc, 1),
            "test_ramai_acc": round(fe_te_acc, 1),
        },
        "fine_tuning": {
            "trainable_params": ft_trainable,
            "unfrozen_layers": 25,
            "lr": "2e-5",
            "train_acc": [round(float(v) * 100, 1) for v in h_ft.history["accuracy"]],
            "val_acc": [round(float(v) * 100, 1) for v in h_ft.history["val_accuracy"]],
            "final_val_acc": round(ft_va_acc, 1),
            "test_ramai_acc": round(ft_te_acc, 1),
            "wrong_scale_val_acc": round(wrong_acc, 1),
        },
        "base_layers": len(base.layers),
        "base_params": int(base.count_params()),
        "head_params": fe_trainable,
    }


def benchmark_three_models() -> list[dict]:
    """Compare MobileNetV2 vs ResNet50 vs EfficientNetB0 cleanly (224x224x3, include_top=False + GAP + Dense 5)."""
    dummy = np.random.default_rng(SEED).random((8, 224, 224, 3), dtype=np.float32) * 255.0
    specs = [
        ("MobileNetV2", tf.keras.applications.MobileNetV2),
        ("ResNet50", tf.keras.applications.ResNet50),
        ("EfficientNetB0", tf.keras.applications.EfficientNetB0),
    ]
    rows = []
    for name, ctor in specs:
        base = ctor(input_shape=(224, 224, 3), include_top=False, weights=None)
        inp = tf.keras.Input(shape=(224, 224, 3))
        x = base(inp, training=False)
        x = tf.keras.layers.GlobalAveragePooling2D()(x)
        x = tf.keras.layers.Dropout(0.25)(x)
        out = tf.keras.layers.Dense(5, activation="softmax")(x)
        model = tf.keras.Model(inp, out)
        _ = model.predict(dummy[:2], verbose=0)  # warmup
        t0 = time.perf_counter()
        _ = model.predict(dummy, verbose=0)
        ms = round((time.perf_counter() - t0) * 1000.0, 1)
        tot_p = int(model.count_params())
        rows.append(
            {
                "name": name,
                "total_params": tot_p,
                "backbone_params": int(base.count_params()),
                "head_params": tot_p - int(base.count_params()),
                "layers": len(base.layers),
                "size_mb": round(tot_p * 4 / (1024 * 1024), 2),
                "latency_ms_8imgs": ms,
                "feat_dim": int(base.output_shape[-1]),
            }
        )
        tf.keras.backend.clear_session()
    return rows


def plot_01_evolution() -> None:
    gens = ["LeNet\n(1998)", "AlexNet\n(2012)", "VGG16\n(2014)", "Inception\n(2014)", "ResNet50\n(2015)", "MobileNetV2\n(2018)", "EffNetB0\n(2019)"]
    params_m = [0.06, 61.0, 138.0, 6.8, 25.6, 3.5, 5.3]
    cols = ["#9AA0A6", "#9AA0A6", "#EA4335", "#FBBC04", "#4285F4", "#34A853", "#8E24AA"]

    fig, ax = plt.subplots(figsize=(10.0, 3.8))
    bars = ax.bar(gens, params_m, color=cols, edgecolor="#202124", linewidth=0.7)
    for b, p in zip(bars, params_m):
        ax.text(b.get_x() + b.get_width() / 2, p + 3, f"{p:.1f}M", ha="center", va="bottom", fontsize=9, fontweight="bold")
    ax.set_ylabel("Parameter ImageNet (Juta)", fontsize=9.5, fontweight="bold")
    ax.set_ylim(0, 158)
    ax.set_title("Garis Waktu Evolusi CNN: dari 138 Juta Param VGG16 ke 3.5 Juta MobileNetV2", fontsize=10.8, fontweight="bold", color=COLORS["dark"])
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    # Highlight winner pill
    ax.annotate("Pilihan Proyek Frozen!\n(Ringan & Akurat)", xy=(5, 3.5), xytext=(4.8, 72),
                arrowprops=dict(arrowstyle="->", color=COLORS["green_dark"], lw=2.0),
                fontsize=9, fontweight="bold", color=COLORS["green_dark"], ha="center",
                bbox=dict(boxstyle="round,pad=0.35", facecolor="#E6F4EA", edgecolor=COLORS["green"]))
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "01_cnn_evolution_timeline.png")


def plot_02_zeroshot(df: pd.DataFrame, zs: dict) -> None:
    picks = ["elsa", "anna", "olaf", "sven"]
    fig, axes = plt.subplots(1, 4, figsize=(10.2, 3.6))
    for ax, cls in zip(axes, picks):
        info = zs[cls]
        im = _open_pad_224(FROZEN_DIR / info["file"])
        ax.imshow(np.asarray(im))
        t1 = info["top3"][0]
        t2 = info["top3"][1]
        ax.set_title(f"Asli: {cls.upper()}\nImageNet: '{t1['label']}' ({t1['prob']}%)", fontsize=8.8, fontweight="bold", color=COLORS["red_dark"])
        ax.text(112, 206, f"#2: {t2['label']} ({t2['prob']}%)", ha="center", va="center", fontsize=7.6, color="white",
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#202124", alpha=0.82, edgecolor="none"))
        ax.set_xticks([]); ax.set_yticks([])
    fig.suptitle("Bukti Motivasi Transfer Learning: Bobot ImageNet Asli 'Meleset' karena Tidak Punya Kelas Frozen!", fontsize=10, fontweight="bold", color=COLORS["dark"])
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "02_imagenet_zeroshot_frozen.png")


def plot_03_mobilenetv2_anatomy(tl: dict) -> None:
    fig, ax = plt.subplots(figsize=(10.2, 3.6))
    ax.set_xlim(0, 100); ax.set_ylim(0, 42); ax.axis("off")

    boxes = [
        (2, 10, 14, 22, "#FEF7E0", "#FBBC04", "#B06000", "Input + Pad\n224x224x3\n[-1, +1]"),
        (20, 8, 22, 26, "#E8F0FE", "#4285F4", "#1A73E8", f"MobileNetV2 Base\n17 Inverted Res.\n{tl['base_params']:,} Param\n(BEKU)"),
        (46, 12, 16, 18, "#E6F4EA", "#34A853", "#137333", "Feature Map\n7 x 7 x 1280\n+ GAP (1280)"),
        (66, 12, 14, 18, "#F3E8FD", "#8E24AA", "#681DA8", "Dropout\n0.25\n(Anti-Overfit)"),
        (84, 12, 14, 18, "#FCE8E6", "#EA4335", "#C5221F", f"Dense(5)\nSoftmax\n{tl['head_params']:,} Param"),
    ]
    for x, y, w, h, bg, bd, fg, txt in boxes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.6", facecolor=bg, edgecolor=bd, linewidth=2)
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8.4, fontweight="bold", color=fg)
    for x1, x2 in [(16.8, 19.3), (42.8, 45.3), (62.8, 65.3), (80.8, 83.3)]:
        ax.annotate("", xy=(x2, 21), xytext=(x1, 21), arrowprops=dict(arrowstyle="->", color="#5F6368", lw=2.2))

    ax.text(50, 38, "Anatomi Transfer Learning MobileNetV2: Base Beku (Ekstraktor Pola) + Head Baru (5 Kelas Frozen)",
            ha="center", va="center", fontsize=10.5, fontweight="bold", color=COLORS["dark"])
    ax.text(50, 3.5, "Tahap 1: Base Beku (trainable=False, latih 6.405 param)   ->   Tahap 2: Buka 25 layer atas (base(x, training=False), LR=2e-5)",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color=COLORS["blue_dark"],
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#E8F0FE", edgecolor="#C6DAFC"))
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "03_mobilenetv2_anatomy.png")


def plot_04_transfer_curves(tl: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9))
    ep_scr = np.arange(1, len(tl["scratch"]["val_acc"]) + 1)
    ep_fe = np.arange(1, len(tl["feature_extraction"]["val_acc"]) + 1)

    ax1.plot(ep_scr, tl["scratch"]["val_acc"], "o--", color=COLORS["red"], lw=2.2, label=f"From Scratch (Val={tl['scratch']['final_val_acc']}%)")
    ax1.plot(ep_fe, tl["feature_extraction"]["val_acc"], "s-", color=COLORS["green"], lw=2.5, label=f"MobileNetV2 Base Beku (Val={tl['feature_extraction']['final_val_acc']}%)")
    ax1.set_xlabel("Epoch", fontsize=9)
    ax1.set_ylabel("Validation Accuracy (%)", fontsize=9)
    ax1.set_ylim(0, 108)
    ax1.set_title("Kurva Belajar Nyata (103 Train / 20 Val Polos)", fontsize=10, fontweight="bold")
    ax1.legend(fontsize=8.3)
    ax1.grid(linestyle="--", alpha=0.35)

    cats = ["From Scratch\n(12 ep)", "Tahap 1: Base Beku\n(10 ep)", "Tahap 2: Fine-Tune\n(LR=2e-5)"]
    vals_va = [tl["scratch"]["final_val_acc"], tl["feature_extraction"]["final_val_acc"], tl["fine_tuning"]["final_val_acc"]]
    vals_te = [tl["scratch"]["test_ramai_acc"], tl["feature_extraction"]["test_ramai_acc"], tl["fine_tuning"]["test_ramai_acc"]]
    x = np.arange(3)
    w = 0.34
    b1 = ax2.bar(x - w / 2, vals_va, w, label="Val Polos (%)", color=COLORS["blue"])
    b2 = ax2.bar(x + w / 2, vals_te, w, label="Test Ramai (%)", color=COLORS["green"])
    for bars in (b1, b2):
        for b in bars:
            h = b.get_height()
            ax2.text(b.get_x() + b.get_width() / 2, h + 1.5, f"{h:.0f}%", ha="center", fontsize=8.5, fontweight="bold")
    ax2.set_xticks(x); ax2.set_xticklabels(cats, fontsize=8.3, fontweight="bold")
    ax2.set_ylim(0, 114)
    ax2.set_title("Perbandingan Akurasi Nyata Frozen v1", fontsize=10, fontweight="bold")
    ax2.legend(fontsize=8.3)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.2)
    _save_fig(fig, ASSETS_DIR / "04_transfer_curves_real.png")


def plot_05_model_quadrant(bench: list[dict]) -> None:
    fig, ax = plt.subplots(figsize=(8.6, 3.8))
    cols = {"MobileNetV2": COLORS["green"], "ResNet50": COLORS["red"], "EfficientNetB0": COLORS["purple"]}
    for r in bench:
        ax.scatter(r["size_mb"], r["latency_ms_8imgs"], s=max(140, r["total_params"] / 40000),
                   color=cols[r["name"]], alpha=0.85, edgecolors="#202124", linewidth=1.4)
        dx = 4 if r["name"] != "ResNet50" else -16
        dy = 65 if r["name"] != "EfficientNetB0" else -150
        ax.annotate(f"{r['name']}\n({r['size_mb']} MB | {r['latency_ms_8imgs']} ms)",
                    xy=(r["size_mb"], r["latency_ms_8imgs"]),
                    xytext=(r["size_mb"] + dx, r["latency_ms_8imgs"] + dy),
                    fontsize=8.8, fontweight="bold", color=cols[r["name"]])
    ax.set_xlabel("Ukuran Bobot Model (MB) — Makin Kiri Makin Ringan", fontsize=9.2, fontweight="bold")
    ax.set_ylabel("Waktu Inferensi 8 Foto (ms) — Makin Bawah Makin Cepat", fontsize=9.2, fontweight="bold")
    ax.set_xlim(-2, 108)
    ax.set_ylim(0, max(r["latency_ms_8imgs"] for r in bench) + 420)
    ax.set_title("Pemilihan Arsitektur: MobileNetV2 di Kuadran Ringan & Cepat untuk Colab", fontsize=10.2, fontweight="bold")
    ax.grid(linestyle="--", alpha=0.35)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "05_model_selection_quadrant.png")


def build_handson_previews(df_sp: pd.DataFrame, zs: dict, tl: dict, bench: list[dict]) -> None:
    # Step 1: Zero-shot Elsa ImageNet guesses
    fig, ax = plt.subplots(figsize=(5.4, 2.7))
    info = zs["elsa"]
    im = _open_pad_224(FROZEN_DIR / info["file"])
    ax.imshow(np.asarray(im))
    lbls = "\n".join([f"#{i+1}: {t['label']} ({t['prob']}%)" for i, t in enumerate(info["top3"])])
    ax.set_title(f"ImageNet Top-3 pada Elsa (Meleset!)\n{info['top3'][0]['label']} ({info['top3'][0]['prob']}%)", fontsize=8.8, fontweight="bold", color=COLORS["red_dark"])
    ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step1_zeroshot.png")

    # Step 2: 3-model param bar
    fig, ax = plt.subplots(figsize=(5.4, 2.7))
    names = [r["name"] for r in bench]
    mbs = [r["size_mb"] for r in bench]
    bars = ax.bar(names, mbs, color=[COLORS["green"], COLORS["red"], COLORS["purple"]])
    for b, v in zip(bars, mbs):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v} MB", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylim(0, max(mbs) + 16)
    ax.set_title("Perbandingan Ukuran Model (MobileNetV2 Paling Ringan)", fontsize=9, fontweight="bold")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step2_compare_models.png")

    # Step 3: preprocess_input scale check
    fig, ax = plt.subplots(figsize=(5.4, 2.7))
    arr = np.asarray(_open_pad_224(FROZEN_DIR / zs["elsa"]["file"]), dtype=np.float32)
    arr_mob = tf.keras.applications.mobilenet_v2.preprocess_input(arr.copy())
    ax.hist(arr_mob.ravel(), bins=24, color=COLORS["blue"], alpha=0.85)
    ax.axvline(-1.0, color=COLORS["red"], ls="--", lw=1.5)
    ax.axvline(1.0, color=COLORS["red"], ls="--", lw=1.5)
    ax.set_title(f"Distribusi Piksel preprocess_input: [{arr_mob.min():.2f}, {arr_mob.max():.2f}]", fontsize=9, fontweight="bold")
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step3_preprocess.png")

    # Step 4: Frozen Base vs Head Params
    fig, ax = plt.subplots(figsize=(5.4, 2.7))
    bars = ax.barh(["Base Beku (ImageNet)", "Head Baru Dense(5)"], [tl["feature_extraction"]["frozen_params"], tl["feature_extraction"]["trainable_params"]], color=[COLORS["muted"], COLORS["green"]])
    ax.set_xscale("log")
    ax.set_xlim(1000, 1e7)
    ax.set_title(f"Param Dilatih Tahap 1: Hanya {tl['feature_extraction']['trainable_params']:,} ({round(tl['feature_extraction']['trainable_params']/tl['feature_extraction']['total_params']*100, 2)}%)", fontsize=8.8, fontweight="bold")
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step4_frozen_base.png")

    # Step 5: Learning curves Feature Extraction vs From Scratch
    fig, ax = plt.subplots(figsize=(5.4, 2.7))
    ax.plot(tl["scratch"]["val_acc"], "o--", color=COLORS["red"], label="From Scratch")
    ax.plot(tl["feature_extraction"]["val_acc"], "s-", color=COLORS["green"], label="MobileNetV2 (Base Beku)")
    ax.set_ylim(0, 108); ax.set_title("Akurasi Validasi: Base Beku Menang Jauh!", fontsize=9, fontweight="bold")
    ax.legend(fontsize=8); ax.grid(alpha=0.3)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step5_transfer_eval.png")

    # Step 6: Selection bar Test Ramai
    fig, ax = plt.subplots(figsize=(5.4, 2.7))
    cats = ["Scratch", "Tahap 1 (Beku)", "Tahap 2 (Fine-Tune)"]
    vals = [tl["scratch"]["test_ramai_acc"], tl["feature_extraction"]["test_ramai_acc"], tl["fine_tuning"]["test_ramai_acc"]]
    bars = ax.bar(cats, vals, color=[COLORS["red"], COLORS["blue"], COLORS["green"]])
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}%", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylim(0, 112); ax.set_title("Uji Akurasi Latar Ramai (Test Set Frozen)", fontsize=9, fontweight="bold")
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step6_selection_table.png")


def main() -> None:
    df = pd.read_csv(FROZEN_DIR / "metadata.csv").sort_values("file").reset_index(drop=True)
    build_thumbnails(df)
    df_sp = compute_group_split(df)

    zs, _ = run_imagenet_zeroshot(df_sp)
    tl = run_transfer_experiments(df_sp)
    bench = benchmark_three_models()

    plot_01_evolution()
    plot_02_zeroshot(df_sp, zs)
    plot_03_mobilenetv2_anatomy(tl)
    plot_04_transfer_curves(tl)
    plot_05_model_quadrant(bench)
    build_handson_previews(df_sp, zs, tl, bench)

    out_data = {
        "total_images": int(len(df)),
        "classes": CLASSES,
        "condition_counts": {k: int((df["kondisi"] == k).sum()) for k in ("polos", "ramai")},
        "zeroshot": zs,
        "transfer": tl,
        "benchmarks": bench,
    }
    (ASSETS_DIR / "p04_data.json").write_text(json.dumps(out_data, indent=2), encoding="utf-8")
    print("P04 real Transfer Learning assets generated!")
    print(json.dumps({"zeroshot_elsa": zs["elsa"]["top3"][0], "scratch": tl["scratch"]["final_val_acc"], "fe_val": tl["feature_extraction"]["final_val_acc"], "ft_val": tl["fine_tuning"]["final_val_acc"], "fe_ramai": tl["feature_extraction"]["test_ramai_acc"], "ft_ramai": tl["fine_tuning"]["test_ramai_acc"]}, indent=2))


if __name__ == "__main__":
    main()
