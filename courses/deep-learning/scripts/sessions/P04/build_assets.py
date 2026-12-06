"""Generate real Frozen v1 CNN & Transfer Learning experiments and visual assets for P04.

Strictly follows the approved P04 v2 blueprint (P02 Standard):
- Focuses exclusively on CNN + Transfer Learning (MobileNetV2 framed as Pretrained CNN).
- Baseline from-scratch model matches P03's CNN Klasik (101,829 parameters).
- Train/Validation split ONLY (temporary group split by sesi_foto; test set is strictly locked until P08).
- All numbers are dynamically computed from `data/frozen_v1/` with SEED = 42 and exported to `p04_data.json`.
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
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from PIL import Image, ImageOps

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)

SESSION = get_session("P04")
FROZEN_DIR = SESSION.data_dir / "frozen_v1"
ASSETS_DIR = SESSION.assets_dir

CLASSES = ["anna", "elsa", "christoph", "olaf", "sven"]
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
CLS_COLORS = {
    "anna": "#EA4335",
    "elsa": "#4285F4",
    "christoph": "#FBBC04",
    "olaf": "#34A853",
    "sven": "#8E24AA",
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


def _center_crop_square(im: Image.Image, crop_frac: float = 0.74) -> Image.Image:
    w, h = im.size
    side = int(min(w, h) * crop_frac)
    cx, cy = w // 2, int(h * 0.48)
    left = max(0, min(w - side, cx - side // 2))
    top = max(0, min(h - side, cy - side // 2))
    return im.crop((left, top, left + side, top + side))


def _save_fig(fig: plt.Figure, out_path: Path, dpi: int = 210) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(f"_tmp_{out_path.name}")
    fig.savefig(tmp, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    tmp.replace(out_path)


def _apply_conv2d(img2d: np.ndarray, kernel: np.ndarray, stride: int = 1, padding: int = 0) -> np.ndarray:
    if padding > 0:
        img2d = np.pad(img2d, ((padding, padding), (padding, padding)), mode="constant", constant_values=0.0)
    kh, kw = kernel.shape
    h, w = img2d.shape
    oh = (h - kh) // stride + 1
    ow = (w - kw) // stride + 1
    out = np.zeros((oh, ow), dtype=np.float32)
    for r in range(oh):
        for c in range(ow):
            out[r, c] = float(np.sum(img2d[r * stride : r * stride + kh, c * stride : c * stride + kw] * kernel))
    return out


def _apply_maxpool2(fmap: np.ndarray) -> np.ndarray:
    h, w = fmap.shape
    oh, ow = h // 2, w // 2
    out = np.zeros((oh, ow), dtype=np.float32)
    for r in range(oh):
        for c in range(ow):
            out[r, c] = float(np.max(fmap[r * 2 : r * 2 + 2, c * 2 : c * 2 + 2]))
    return out


# ---------------------------------------------------------------------------
# Thumbnails + E1: Pixel Grid & Conv2D Edge Filters on Elsa
# ---------------------------------------------------------------------------
def build_thumbnails_and_e1(df: pd.DataFrame) -> tuple[dict, dict[str, Path]]:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    sample_paths: dict[str, Path] = {}
    for cls in CLASSES:
        row_p = df[(df["kelas"] == cls) & (df["kondisi"] == "polos")].iloc[0]
        p = FROZEN_DIR / row_p["file"]
        sample_paths[cls] = p
        with Image.open(p) as im:
            sq = _center_crop_square(ImageOps.exif_transpose(im).convert("RGB")).resize((220, 220), Image.Resampling.LANCZOS)
            sq.save(ASSETS_DIR / f"thumb_{cls}.jpg", quality=92)
    for cls in ("elsa", "olaf"):
        row_r = df[(df["kelas"] == cls) & (df["kondisi"] == "ramai")].iloc[0]
        p = FROZEN_DIR / row_r["file"]
        sample_paths[f"{cls}_ramai"] = p
        with Image.open(p) as im:
            sq = _center_crop_square(ImageOps.exif_transpose(im).convert("RGB")).resize((220, 220), Image.Resampling.LANCZOS)
            sq.save(ASSETS_DIR / f"thumb_{cls}_ramai.jpg", quality=92)

    # E1: Tight-cropped 28x28 RGB + luminance Elsa grid for Sim #1 (Kernel & Konvolusi Live)
    from PIL import ImageEnhance
    elsa_sq_rgb = Image.open(ASSETS_DIR / "thumb_elsa.jpg").convert("RGB")
    ew, eh = elsa_sq_rgb.size
    elsa_crop = elsa_sq_rgb.crop((int(ew * 0.28), int(eh * 0.21), int(ew * 0.72), int(eh * 0.65)))
    elsa_crop = ImageEnhance.Sharpness(ImageEnhance.Contrast(elsa_crop).enhance(1.30)).enhance(1.45)
    elsa_28_rgb = np.asarray(elsa_crop.resize((28, 28), Image.Resampling.LANCZOS), dtype=np.uint8)
    elsa_28_gray = np.round((0.299 * elsa_28_rgb[:, :, 0] + 0.587 * elsa_28_rgb[:, :, 1] + 0.114 * elsa_28_rgb[:, :, 2]) / 255.0, 3).astype(np.float32)

    elsa_sq = elsa_sq_rgb.convert("L")
    elsa_16 = np.round(np.asarray(elsa_sq.resize((16, 16), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0, 3)

    # Generate 01_conv_filters_relu.png (S09) & ho_step1_conv_edge.png (L1)
    elsa_64 = np.asarray(elsa_sq.resize((64, 64), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0
    k_sobel_v = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float32)
    k_sobel_h = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=np.float32)
    k_sharp = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float32)
    k_diag = np.array([[0, 1, 2], [-1, 0, 1], [-2, -1, 0]], dtype=np.float32)

    fm_v_raw = _apply_conv2d(elsa_64, k_sobel_v, stride=1, padding=1)
    fm_v_relu = np.maximum(0.0, fm_v_raw)
    fm_h_relu = np.maximum(0.0, _apply_conv2d(elsa_64, k_sobel_h, stride=1, padding=1))
    fm_s_relu = np.maximum(0.0, _apply_conv2d(elsa_64, k_sharp, stride=1, padding=1))
    fm_d_relu = np.maximum(0.0, _apply_conv2d(elsa_64, k_diag, stride=1, padding=1))
    fm_v_pool = _apply_maxpool2(fm_v_relu)

    neg_pct = round(float((fm_v_raw < 0).mean() * 100.0), 1)

    # Figure for S09: 1 Foto -> Banyak Filter + ReLU
    vmax_raw = max(1e-3, float(np.abs(fm_v_raw).max()))
    fig, axes = plt.subplots(1, 5, figsize=(11.2, 2.6))
    panels = [
        (elsa_64, "Input Grayscale\n64×64", "gray", None, None),
        (fm_v_raw, f"Sobel V (Mentah)\n{neg_pct}% nilai negatif", "coolwarm", -vmax_raw, vmax_raw),
        (fm_v_relu, "Setelah ReLU\nNegatif → 0", "viridis", 0.0, None),
        (fm_h_relu, "Filter #2 (Sobel H)\nTepi Horizontal", "viridis", 0.0, None),
        (fm_d_relu, "Filter #3 (Diagonal)\nKontur Gaun", "viridis", 0.0, None),
    ]
    for ax, (arr, ttl, cmap, vmin, vmax) in zip(axes, panels):
        ax.imshow(arr, cmap=cmap, vmin=vmin, vmax=vmax)
        ax.set_title(ttl, fontsize=9.2, fontweight="bold", color=COLORS["dark"], pad=5)
        ax.set_xticks([])
        ax.set_yticks([])
        for sp_ax in ax.spines.values():
            sp_ax.set_edgecolor(COLORS["border"])
            sp_ax.set_linewidth(1.0)
    fig.suptitle("Satu Foto Elsa → Banyak Filter Menghasilkan Tumpukan Feature Map (Biru = Negatif → 0 oleh ReLU)",
                 fontsize=10.3, fontweight="bold", color=COLORS["dark"], y=1.02)
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "01_conv_filters_relu.png")

    # Figure for S10: Real Elsa Pooling & 1px Shift Stability (01b_pooling_elsa.png)
    elsa_64_shift = np.roll(elsa_64, shift=1, axis=1)
    fm_v_shift_pool = _apply_maxpool2(np.maximum(0.0, _apply_conv2d(elsa_64_shift, k_sobel_v, stride=1, padding=1)))
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.25))
    pool_panels = [
        (fm_v_relu, "Sebelum Pool (64×64)\n4.096 sel peta", "viridis"),
        (fm_v_pool, "MaxPool 2×2 (32×32)\n1.024 sel (hemat 75%)", "viridis"),
        (fm_v_shift_pool, "Geser 1px + MaxPool\nPola utama tetap utuh!", "viridis"),
    ]
    for ax, (arr, ttl, cmap) in zip(axes, pool_panels):
        ax.imshow(arr, cmap=cmap, vmin=0.0)
        ax.set_title(ttl, fontsize=8.6, fontweight="bold", color=COLORS["dark"], pad=4)
        ax.set_xticks([])
        ax.set_yticks([])
        for sp_ax in ax.spines.values():
            sp_ax.set_edgecolor(COLORS["border"])
            sp_ax.set_linewidth(1.0)
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "01b_pooling_elsa.png")

    # Figure for Hands-On L1: ho_step1_conv_edge.png
    fig, axes = plt.subplots(1, 4, figsize=(9.2, 2.35))
    ho1_panels = [
        (np.asarray(Image.open(ASSETS_DIR / "thumb_elsa.jpg")), "1. Foto Elsa\n(Asli RGB)", None),
        (fm_v_relu, "2. Sobel Vertikal\n64×64 (+ReLU)", "viridis"),
        (fm_h_relu, "3. Sobel Horizontal\n64×64 (+ReLU)", "magma"),
        (fm_v_pool, "4. MaxPool 2×2\n32×32 (Pola Terkuat)", "viridis"),
    ]
    for ax, (arr, ttl, cmap) in zip(axes, ho1_panels):
        ax.imshow(arr, cmap=cmap)
        ax.set_title(ttl, fontsize=9, fontweight="bold", color=COLORS["dark"], pad=4)
        ax.axis("off")
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step1_conv_edge.png")

    # Figures for S06 (Dense Flatten vs Conv2D 2D Scan on the EXACT same Elsa reference photo)
    import matplotlib.patches as patches
    elsa_rgb_220 = np.asarray(Image.open(ASSETS_DIR / "thumb_elsa.jpg").convert("RGB"), dtype=np.uint8)
    elsa_24 = np.asarray(Image.open(ASSETS_DIR / "thumb_elsa.jpg").convert("RGB").resize((24, 24), Image.Resampling.BILINEAR), dtype=np.uint8)

    # S06 Left: 00_dense_flatten_elsa.png
    fig = plt.figure(figsize=(5.3, 1.92))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.55], wspace=0.22)
    ax_l = fig.add_subplot(gs[0])
    ax_r = fig.add_subplot(gs[1])
    ax_l.imshow(elsa_rgb_220)
    for y_sl in range(28, 220, 28):
        ax_l.axhline(y_sl, color=COLORS["red"], lw=1.0, ls="--", alpha=0.85)
    # Two vertically adjacent pixels on Elsa's upper torso (tetangga atas-bawah)
    ax_l.scatter([110], [84], s=36, color=COLORS["red"], edgecolor="white", lw=1.0, zorder=5)
    ax_l.scatter([110], [98], s=36, color=COLORS["blue"], edgecolor="white", lw=1.0, zorder=5)
    ax_l.set_title("1. Dipotong Per Baris", fontsize=8.4, fontweight="bold", color=COLORS["dark"], pad=4)
    ax_l.set_xticks([]); ax_l.set_yticks([])
    for sp_ax in ax_l.spines.values():
        sp_ax.set_edgecolor(COLORS["red"]); sp_ax.set_linewidth(1.5)

    # Unroll real Elsa rows into multi-segment 1D bar (4 stacked segments representing continuous 1D strip)
    flat_cols = elsa_24.reshape(1, -1, 3)  # (1, 576, 3)
    ax_r.set_xlim(0, 100); ax_r.set_ylim(0, 100); ax_r.axis("off")
    ax_r.set_title("2. Diluruskan (Flatten 1D)", fontsize=8.4, fontweight="bold", color=COLORS["red_dark"], pad=4)
    seg_len = flat_cols.shape[1] // 3
    y_bands = [(75, 87, 0), (36, 48, seg_len), (12, 24, 2 * seg_len)]
    for y0, y1, st in y_bands:
        seg = flat_cols[:, st : st + seg_len, :]
        ax_r.imshow(seg, aspect="auto", extent=[4, 96, y0, y1], interpolation="nearest")
        ax_r.add_patch(patches.Rectangle((4, y0), 92, y1 - y0, fill=False, edgecolor="#DADCE0", lw=1.0))
    # Show upper & lower neighbors separated far apart across 1D index!
    ax_r.scatter([46], [42], s=34, color=COLORS["red"], edgecolor="white", lw=1.0, zorder=6)
    ax_r.scatter([78], [42], s=34, color=COLORS["blue"], edgecolor="white", lw=1.0, zorder=6)
    ax_r.annotate("", xy=(77, 51), xytext=(47, 51),
                  arrowprops=dict(arrowstyle="<->", color=COLORS["red_dark"], lw=1.4, connectionstyle="arc3,rad=-0.24"))
    ax_r.text(62, 57.5, "Terpisah 672 indeks!", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color=COLORS["red_dark"])
    ax_r.text(50, 1.5, "[x₁, x₂, ..., x₁₅₀.₅₂₈] (1 baris lurus)", ha="center", va="bottom", fontsize=7.0, fontweight="bold", color=COLORS["muted"])
    fig.text(0.39, 0.48, "Flatten()\n→", ha="center", va="center", fontsize=8.0, fontweight="bold", color=COLORS["red_dark"])
    plt.subplots_adjust(left=0.03, right=0.98, top=0.84, bottom=0.06)
    _save_fig(fig, ASSETS_DIR / "00_dense_flatten_elsa.png", dpi=180)

    # S06 Right: 00_conv2d_scan_elsa.png
    fig = plt.figure(figsize=(5.3, 1.92))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.0], wspace=0.34)
    ax_c1 = fig.add_subplot(gs[0])
    ax_c2 = fig.add_subplot(gs[1])
    ax_c1.imshow(elsa_rgb_220)
    for g in range(28, 220, 28):
        ax_c1.axvline(g, color="white", lw=0.6, alpha=0.45)
        ax_c1.axhline(g, color="white", lw=0.6, alpha=0.45)
    # Highlight 3x3 sliding window right on Elsa's dress edge + step arrow
    ax_c1.add_patch(patches.Rectangle((84, 84), 42, 42, fill=True, facecolor=(0.918, 0.263, 0.208, 0.22), edgecolor=COLORS["red"], lw=2.0))
    ax_c1.add_patch(patches.Rectangle((104, 84), 42, 42, fill=False, edgecolor=COLORS["yellow"], lw=1.4, ls="--"))
    ax_c1.annotate("", xy=(146, 105), xytext=(126, 105), arrowprops=dict(arrowstyle="->", color=COLORS["yellow"], lw=1.8))
    ax_c1.set_title("1. Foto 2D Utuh + Jendela 3×3", fontsize=8.2, fontweight="bold", color=COLORS["dark"], pad=4)
    ax_c1.set_xticks([]); ax_c1.set_yticks([])
    for sp_ax in ax_c1.spines.values():
        sp_ax.set_edgecolor(COLORS["blue"]); sp_ax.set_linewidth(1.5)

    ax_c2.imshow(fm_v_relu, cmap="viridis", vmin=0.0)
    ax_c2.add_patch(patches.Rectangle((24, 24), 12, 12, fill=False, edgecolor=COLORS["yellow"], lw=1.8))
    ax_c2.set_title("2. Feature Map (Pola Utuh)", fontsize=8.2, fontweight="bold", color=COLORS["green_dark"], pad=4)
    ax_c2.set_xticks([]); ax_c2.set_yticks([])
    for sp_ax in ax_c2.spines.values():
        sp_ax.set_edgecolor(COLORS["green"]); sp_ax.set_linewidth(1.5)
    fig.text(0.50, 0.50, "Conv2D(3×3)\n→", ha="center", va="center", fontsize=8.0, fontweight="bold", color=COLORS["blue_dark"])
    plt.subplots_adjust(left=0.04, right=0.96, top=0.84, bottom=0.06)
    _save_fig(fig, ASSETS_DIR / "00_conv2d_scan_elsa.png", dpi=180)

    return {
        "elsa_16_gray": elsa_16.tolist(),
        "elsa_28_gray": elsa_28_gray.tolist(),
        "elsa_28_rgb": elsa_28_rgb.tolist(),
        "sobel_v_neg_pct": neg_pct,
        "sobel_v_max": round(float(fm_v_relu.max()), 2),
        "sharp_max": round(float(fm_s_relu.max()), 2),
    }, sample_paths


# ---------------------------------------------------------------------------
# E2: Parameter Sharing (Conv2D vs Dense) & CNN Klasik P03 Exact Layer Specs
# ---------------------------------------------------------------------------
def run_e2_cnn_architecture() -> tuple[dict, tf.keras.Model]:
    inp = tf.keras.Input(shape=(224, 224, 3), name="foto_frozen_224")

    # P02 1-Layer Dense(5) = 752,645 params
    m_p02 = tf.keras.Model(inp, tf.keras.layers.Dense(5, activation="softmax")(tf.keras.layers.Flatten()(inp)))
    # P02 MLP 1-Hidden Dense(128) -> Dense(5) = 19,268,357 params (19.27 Juta, sesuai P02 Slide 32 & Bab 4)
    mx = tf.keras.layers.Dense(128, activation="relu")(tf.keras.layers.Flatten()(inp))
    m_mlp = tf.keras.Model(inp, tf.keras.layers.Dense(5, activation="softmax")(mx))
    # Single layer comparison: Conv2D(32, 3) vs Dense(32) on 224x224x3
    m_conv1 = tf.keras.Model(inp, tf.keras.layers.Conv2D(32, 3, padding="same", activation="relu")(inp))
    m_dense1 = tf.keras.Model(inp, tf.keras.layers.Dense(32, activation="relu")(tf.keras.layers.Flatten()(inp)))

    # CNN Klasik (Dari Nol: 101,829 parameters)
    cx = tf.keras.layers.Conv2D(32, 3, padding="same", activation="relu", name="conv1_32")(inp)
    cx = tf.keras.layers.MaxPooling2D(2, name="pool1")(cx)
    cx = tf.keras.layers.Conv2D(64, 3, padding="same", activation="relu", name="conv2_64")(cx)
    cx = tf.keras.layers.MaxPooling2D(2, name="pool2")(cx)
    cx = tf.keras.layers.Conv2D(128, 3, padding="same", activation="relu", name="conv3_128")(cx)
    cx = tf.keras.layers.MaxPooling2D(2, name="pool3")(cx)
    cx = tf.keras.layers.GlobalAveragePooling2D(name="gap")(cx)
    cx = tf.keras.layers.Dense(64, activation="relu", name="dense_64")(cx)
    cout = tf.keras.layers.Dense(5, activation="softmax", name="output_5")(cx)
    m_cnn = tf.keras.Model(inp, cout, name="CNN_Klasik_Dari_Nol")

    layer_specs = []
    for lyr in m_cnn.layers:
        shp = [int(x) for x in lyr.output.shape[1:]]
        layer_specs.append({
            "name": lyr.name,
            "type": lyr.__class__.__name__,
            "output_shape": shp,
            "params": int(lyr.count_params()),
        })

    e2 = {
        "p02_1layer_params": int(m_p02.count_params()),
        "p02_mlp_params": int(m_mlp.count_params()),
        "p03_mlp_params": int(m_mlp.count_params()),
        "single_conv32_params": int(m_conv1.count_params()),
        "single_dense32_params": int(m_dense1.count_params()),
        "param_sharing_ratio": round(m_dense1.count_params() / m_conv1.count_params(), 1),
        "mlp_vs_cnn_ratio": round(m_mlp.count_params() / m_cnn.count_params()),
        "cnn_klasik_total_params": int(m_cnn.count_params()),
        "cnn_klasik_layers": layer_specs,
    }
    return e2, m_cnn


# ---------------------------------------------------------------------------
# E3 & E4: MobileNetV2 Pretrained Feature Maps (4 Depths x 5 Chars) + Zero-Shot
# ---------------------------------------------------------------------------
def run_e3_e4_pretrained(df: pd.DataFrame) -> tuple[dict, dict, tf.keras.Model]:
    # Load cached MobileNetV2 ImageNet (full & no_top)
    full_mob = tf.keras.applications.MobileNetV2(weights="imagenet", include_top=True)
    base_mob = tf.keras.applications.MobileNetV2(input_shape=(224, 224, 3), include_top=False, weights="imagenet")

    # E4: Zero-shot ImageNet predictions for all 5 chars (polos) + elsa/olaf ramai
    zeroshot = {}
    targets = [(c, "polos", c) for c in CLASSES] + [("elsa", "ramai", "elsa_ramai"), ("olaf", "ramai", "olaf_ramai")]
    for cls, kond, key in targets:
        row = df[(df["kelas"] == cls) & (df["kondisi"] == kond)].iloc[0]
        arr = np.asarray(_open_pad_224(FROZEN_DIR / row["file"]), dtype=np.float32)
        inp = tf.keras.applications.mobilenet_v2.preprocess_input(arr[None, ...])
        preds = full_mob.predict(inp, verbose=0)
        decoded = tf.keras.applications.mobilenet_v2.decode_predictions(preds, top=3)[0]
        zeroshot[key] = {
            "kelas": cls,
            "kondisi": kond,
            "file": str(row["file"]),
            "top3": [{"label": lbl, "prob": round(float(pr) * 100.0, 1)} for (_, lbl, pr) in decoded],
        }

    # Hands-On L2 preview figure: ho_step2_zeroshot_summary.png
    fig, axes = plt.subplots(1, 5, figsize=(10.6, 2.55))
    for ax, cls in zip(axes, CLASSES):
        ax.imshow(Image.open(ASSETS_DIR / f"thumb_{cls}.jpg"))
        t1 = zeroshot[cls]["top3"][0]
        t2 = zeroshot[cls]["top3"][1]
        ax.set_title(f"Asli: {cls.title()}", fontsize=9.5, fontweight="bold", color=COLORS["dark"], pad=4)
        ax.set_xlabel(f"ImageNet:\n{t1['label']} ({t1['prob']}%)\n{t2['label']} ({t2['prob']}%)",
                      fontsize=7.8, color=COLORS["red_dark"], fontweight="bold")
        ax.set_xticks([])
        ax.set_yticks([])
    fig.suptitle(f"Zero-Shot Pretrained CNN ({len(base_mob.layers)} layer · {base_mob.count_params():,} param): Label Meleset, Fiturnya Kaya!",
                 fontsize=10.2, fontweight="bold", color=COLORS["dark"], y=1.03)
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step2_zeroshot_summary.png")

    # E3: Real Feature Maps at 4 depths across 5 characters
    depth_specs = [
        ("d1", "Conv1_relu", "Layer 4/154 · Tepi & Gradien Warna", "112×112×32"),
        ("d2", "block_6_expand_relu", "Layer 57/154 · Tekstur & Kontur", "28×28×192"),
        ("d3", "block_13_expand_relu", "Layer 119/154 · Bagian Objek", "14×14×576"),
        ("d4", "out_relu", "Layer 154/154 · Konsep Semantik (Grad-CAM)", "7×7×1280"),
    ]
    probe = tf.keras.Model(
        inputs=base_mob.input,
        outputs=[base_mob.get_layer(name).output for _, name, _, _ in depth_specs],
    )

    fmap_stats = {"depths": [], "by_char": {}}
    for dkey, lname, ddesc, dshape in depth_specs:
        fmap_stats["depths"].append({"key": dkey, "layer": lname, "desc": ddesc, "shape": dshape})

    elsa_depth_grids = []
    elsa_gap_stats = {}

    for cls in CLASSES:
        row = df[(df["kelas"] == cls) & (df["kondisi"] == "polos")].iloc[0]
        arr = np.asarray(_open_pad_224(FROZEN_DIR / row["file"]), dtype=np.float32)
        inp = tf.keras.applications.mobilenet_v2.preprocess_input(arr[None, ...])
        outs = probe.predict(inp, verbose=0)
        fmap_stats["by_char"][cls] = {}

        for idx_d, ((dkey, lname, ddesc, dshape), fmap) in enumerate(zip(depth_specs, outs)):
            fm = fmap[0]  # (H, W, C)
            ch_means = fm.mean(axis=(0, 1))
            top4 = np.argsort(ch_means)[::-1][:4]
            sparsity = round(float((fm <= 1e-6).mean() * 100.0), 1)
            fmap_stats["by_char"][cls][dkey] = {
                "shape": list(fm.shape),
                "mean_act": round(float(fm.mean()), 3),
                "max_act": round(float(fm.max()), 2),
                "zero_pct": sparsity,
                "top_channels": [int(c) for c in top4],
                "img": f"assets/P04/fmap_{cls}_{dkey}.png",
            }
            # Render clean 2x2 grid of top-4 real feature maps
            fig, axs = plt.subplots(2, 2, figsize=(3.6, 3.35))
            for sub_ax, ch in zip(axs.flat, top4):
                sub_ax.imshow(fm[:, :, ch], cmap="viridis", interpolation="nearest")
                sub_ax.set_title(f"Ch #{int(ch)}", fontsize=9.2, fontweight="bold", color=COLORS["dark"], pad=3)
                sub_ax.set_xticks([])
                sub_ax.set_yticks([])
                for sp_ax in sub_ax.spines.values():
                    sp_ax.set_edgecolor(COLORS["border"])
                    sp_ax.set_linewidth(0.9)
            plt.subplots_adjust(wspace=0.09, hspace=0.22, left=0.02, right=0.98, top=0.90, bottom=0.02)
            _save_fig(fig, ASSETS_DIR / f"fmap_{cls}_{dkey}.png", dpi=150)

            if cls == "elsa":
                elsa_depth_grids.append((lname, dshape, fm[:, :, top4[0]]))
                if dkey in ("d1", "d2", "d4"):
                    fig_s, ax_s = plt.subplots(figsize=(1.8, 1.8))
                    ax_s.imshow(fm[:, :, top4[0]], cmap="viridis", interpolation="nearest")
                    ax_s.axis("off")
                    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
                    _save_fig(fig_s, ASSETS_DIR / f"s20_{dkey}.png", dpi=120)
                if dkey == "d4":
                    # Capture exact GAP stats for Zoom-In A (Slide 25)
                    top5_gap = np.argsort(ch_means)[::-1][:5]
                    ch0 = int(top5_gap[0])
                    elsa_gap_stats = {
                        "tensor_shape": list(fm.shape),
                        "gap_dim": int(fm.shape[-1]),
                        "sample_channel": ch0,
                        "sample_7x7": np.round(fm[:, :, ch0], 2).tolist(),
                        "sample_7x7_mean": round(float(ch_means[ch0]), 3),
                        "top5_channels": [
                            {"ch": int(c), "val": round(float(ch_means[c]), 3)} for c in top5_gap
                        ],
                        "overall_mean": round(float(ch_means.mean()), 3),
                        "overall_max": round(float(ch_means.max()), 3),
                        "zero_channels": int((ch_means <= 1e-6).sum()),
                    }

    # Hands-On L3 preview figure: ho_step3_fmap_depths.png
    fig, axes = plt.subplots(1, 5, figsize=(10.5, 2.3))
    axes[0].imshow(Image.open(ASSETS_DIR / "thumb_elsa.jpg"))
    axes[0].set_title("Input Elsa\n224×224×3", fontsize=8.8, fontweight="bold", color=COLORS["dark"])
    axes[0].axis("off")
    for ax, (lname, dshape, ch_img) in zip(axes[1:], elsa_depth_grids):
        ax.imshow(ch_img, cmap="viridis", interpolation="nearest")
        ax.set_title(f"{lname}\n{dshape}", fontsize=8.2, fontweight="bold", color=COLORS["blue_dark"])
        ax.axis("off")
    fig.suptitle("Hierarki Feature Map Pretrained CNN (MobileNetV2 ImageNet): Semakin Dalam → Semakin Abstrak",
                 fontsize=10, fontweight="bold", color=COLORS["dark"], y=1.03)
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step3_fmap_depths.png")

    e3_e4 = {
        "base_layers": int(len(base_mob.layers)),
        "base_params": int(base_mob.count_params()),
        "full_imagenet_params": int(full_mob.count_params()),
        "base_bn_layers": int(sum(1 for l in base_mob.layers if isinstance(l, tf.keras.layers.BatchNormalization))),
        "base_dw_layers": int(sum(1 for l in base_mob.layers if isinstance(l, tf.keras.layers.DepthwiseConv2D))),
        "base_size_mb": round(base_mob.count_params() * 4 / (1024 * 1024), 2),
        "zeroshot": zeroshot,
        "feature_maps": fmap_stats,
        "elsa_gap": elsa_gap_stats,
    }
    return e3_e4, zeroshot, base_mob


# ---------------------------------------------------------------------------
# E5: 2D PCA Embedding Space (Raw Pixels vs MobileNetV2 1280-d Features)
# ---------------------------------------------------------------------------
def _pca_2d_norm(X: np.ndarray) -> tuple[np.ndarray, float]:
    Xc = X - X.mean(axis=0, keepdims=True)
    _, s, vt = np.linalg.svd(Xc, full_matrices=False)
    coords = Xc @ vt[:2].T
    # Normalize to [-1, 1] per axis for crisp canvas rendering
    for j in range(2):
        m = max(1e-6, float(np.abs(coords[:, j]).max()))
        coords[:, j] = coords[:, j] / m
    var_exp = float((s[:2] ** 2).sum() / max(1e-9, (s ** 2).sum()) * 100.0)
    return coords, round(var_exp, 1)


def _loo_1nn_acc(X: np.ndarray, y: np.ndarray) -> float:
    # Cosine-normalized 1-NN leave-one-out accuracy as objective cluster separability score
    norms = np.linalg.norm(X, axis=1, keepdims=True) + 1e-8
    Xn = X / norms
    sim = Xn @ Xn.T
    np.fill_diagonal(sim, -1e9)
    preds = y[np.argmax(sim, axis=1)]
    return round(float((preds == y).mean() * 100.0), 1)


def run_e5_pca_space(df: pd.DataFrame, imgs_224: np.ndarray, base_mob: tf.keras.Model) -> dict:
    cls_to_idx = {c: i for i, c in enumerate(CLASSES)}
    ys = np.array([cls_to_idx[c] for c in df["kelas"]], dtype=np.int32)

    # Raw pixels downsampled to 32x32x3 flattened (3,072-d)
    raw_vecs = np.stack(
        [np.asarray(Image.fromarray(img.astype(np.uint8)).resize((32, 32)), dtype=np.float32).reshape(-1) / 255.0
         for img in imgs_224],
        axis=0,
    )
    # MobileNetV2 ImageNet GAP 1280-d embeddings (ZERO training!)
    inp = tf.keras.applications.mobilenet_v2.preprocess_input(imgs_224.copy())
    fmaps = base_mob.predict(inp, batch_size=32, verbose=0)
    feat_vecs = fmaps.mean(axis=(1, 2))  # GlobalAveragePooling2D -> (N, 1280)

    raw_2d, raw_var = _pca_2d_norm(raw_vecs)
    feat_2d, feat_var = _pca_2d_norm(feat_vecs)
    raw_1nn = _loo_1nn_acc(raw_vecs, ys)
    feat_1nn = _loo_1nn_acc(feat_vecs, ys)

    points = []
    for i, row in df.reset_index(drop=True).iterrows():
        points.append({
            "kelas": str(row["kelas"]),
            "kondisi": str(row["kondisi"]),
            "rx": round(float(raw_2d[i, 0]), 3),
            "ry": round(float(raw_2d[i, 1]), 3),
            "fx": round(float(feat_2d[i, 0]), 3),
            "fy": round(float(feat_2d[i, 1]), 3),
        })

    return {
        "n_points": len(points),
        "raw_dim": int(raw_vecs.shape[1]),
        "feat_dim": int(feat_vecs.shape[1]),
        "raw_pca_var_pct": raw_var,
        "feat_pca_var_pct": feat_var,
        "raw_1nn_acc": raw_1nn,
        "feat_1nn_acc": feat_1nn,
        "points": points,
    }


# ---------------------------------------------------------------------------
# Temporary Group Split (Train / Val ONLY; Test strictly locked until P08!)
# ---------------------------------------------------------------------------
def compute_temp_group_split(df: pd.DataFrame) -> pd.DataFrame:
    """Deterministic StratifiedGroup assignment per sesi_foto matching P03 (0 shared sessions).
    Test sessions are explicitly marked 'locked_test_p08' and NEVER evaluated in P04.
    """
    p03_json = get_session("P03").assets_dir / "p03_data.json"
    if p03_json.exists():
        p03_d = json.loads(p03_json.read_text(encoding="utf-8"))
        sess_det = p03_d.get("split_summary", {}).get("sessions_detail", [])
        if sess_det:
            s_map = {
                r["sesi"]: ("locked_test_p08" if r["split_group"] == "test" else str(r["split_group"]))
                for r in sess_det
            }
            if set(df["sesi_foto"].unique()).issubset(s_map.keys()):
                out = df.copy()
                out["split"] = out["sesi_foto"].map(s_map)
                return out

    # Fallback: exact P03 500-trial greedy StratifiedGroup algorithm
    rng = np.random.default_rng(SEED)
    sesi_list = sorted(df["sesi_foto"].unique())
    n_tot = len(df)
    tgt = {"train": 0.70 * n_tot, "val": 0.15 * n_tot, "locked_test_p08": 0.15 * n_tot}
    global_dist = np.array([(df["kelas"] == c).sum() / n_tot for c in CLASSES], dtype=float)

    best_map, best_err = {}, float("inf")
    for _ in range(500):
        order = list(sesi_list)
        rng.shuffle(order)
        m = {s: "train" for s in order}
        m[order[0]] = "val"
        m[order[1]] = "locked_test_p08"
        cur_val = int((df["sesi_foto"] == order[0]).sum())
        cur_test = int((df["sesi_foto"] == order[1]).sum())
        idx_p = 2
        while cur_val < tgt["val"] * 0.75 and idx_p < len(order) - 3:
            m[order[idx_p]] = "val"
            cur_val += int((df["sesi_foto"] == order[idx_p]).sum())
            idx_p += 1
        while cur_test < tgt["locked_test_p08"] * 0.75 and idx_p < len(order) - 2:
            m[order[idx_p]] = "locked_test_p08"
            cur_test += int((df["sesi_foto"] == order[idx_p]).sum())
            idx_p += 1

        sp = df["sesi_foto"].map(m)
        err = 0.0
        for k, t_cnt in tgt.items():
            sub = df[sp == k]
            err += abs(len(sub) - t_cnt) / n_tot * 2.0
            if len(sub) == 0:
                err += 100.0
                continue
            r = np.array([(sub["kelas"] == c).sum() / len(sub) for c in CLASSES], dtype=float)
            err += float(np.abs(r - global_dist).sum()) + int((r == 0).sum()) * 5.0
        if err < best_err:
            best_err, best_map = err, m

    out = df.copy()
    out["split"] = out["sesi_foto"].map(best_map)
    return out


# ---------------------------------------------------------------------------
# E6: Trainable Parameters vs Unfrozen Layers Curve (N = 0..154)
# ---------------------------------------------------------------------------
def run_e6_unfreeze_sweep() -> list[dict]:
    base = tf.keras.applications.MobileNetV2(input_shape=(224, 224, 3), include_top=False, weights="imagenet")
    inp = tf.keras.Input(shape=(224, 224, 3))
    x = base(inp, training=False)
    x = tf.keras.layers.GlobalAveragePooling2D()(x)
    x = tf.keras.layers.Dropout(0.25)(x)
    out = tf.keras.layers.Dense(5, activation="softmax")(x)
    m = tf.keras.Model(inp, out)

    total_layers = len(base.layers)
    total_params = int(m.count_params())
    sweep = []
    for n_open in (0, 10, 20, 30, 50, 80, 110, 154):
        if n_open == 0:
            base.trainable = False
        else:
            base.trainable = True
            for lyr in base.layers[: max(0, total_layers - n_open)]:
                lyr.trainable = False
            for lyr in base.layers:
                if isinstance(lyr, tf.keras.layers.BatchNormalization):
                    lyr.trainable = False
        tr_p = int(sum(int(np.prod(w.shape)) for w in m.trainable_weights))
        fr_p = total_params - tr_p
        sweep.append({
            "unfrozen_layers": n_open,
            "trainable_params": tr_p,
            "frozen_params": fr_p,
            "trainable_pct": round(tr_p / total_params * 100.0, 2),
        })
    return sweep


# ---------------------------------------------------------------------------
# E7 & E8: Real Training Race (Train/Val ONLY!) + Preprocess & BatchNorm Traps
# ---------------------------------------------------------------------------
def run_e7_e8_training_and_traps(df_sp: pd.DataFrame, imgs_224: np.ndarray) -> tuple[dict, dict]:
    cls_to_idx = {c: i for i, c in enumerate(CLASSES)}
    ys = np.array([cls_to_idx[c] for c in df_sp["kelas"]], dtype=np.int32)

    tr_mask = (df_sp["split"] == "train").to_numpy()
    va_mask = (df_sp["split"] == "val").to_numpy()
    locked_cnt = int((df_sp["split"] == "locked_test_p08").sum())

    X_tr, y_tr = imgs_224[tr_mask], ys[tr_mask]
    X_va, y_va = imgs_224[va_mask], ys[va_mask]
    val_conds = df_sp.loc[va_mask, "kondisi"].value_counts().to_dict()

    # 5 showcase polos photos (1 per class) for per-epoch prediction trace (Ultimate Sim S36 & Zoom-In C S27)
    show_idx = [int(df_sp[(df_sp["kelas"] == c) & (df_sp["kondisi"] == "polos")].index[0]) for c in CLASSES]
    X_show = imgs_224[show_idx]

    aug_layer = tf.keras.Sequential([
        tf.keras.layers.RandomFlip("horizontal", seed=SEED),
        tf.keras.layers.RandomRotation(0.06, seed=SEED),
        tf.keras.layers.RandomZoom(0.10, seed=SEED),
    ], name="train_only_aug")

    # -----------------------------------------------------------------------
    # 1. CNN Klasik P03 From Scratch (101,829 parameters — matches P03!)
    # -----------------------------------------------------------------------
    tf.keras.utils.set_random_seed(SEED)
    inp_s = tf.keras.Input(shape=(224, 224, 3))
    xs = aug_layer(inp_s)
    xs = tf.keras.layers.Rescaling(1.0 / 255.0)(xs)
    xs = tf.keras.layers.Conv2D(32, 3, padding="same", activation="relu")(xs)
    xs = tf.keras.layers.MaxPooling2D(2)(xs)
    xs = tf.keras.layers.Conv2D(64, 3, padding="same", activation="relu")(xs)
    xs = tf.keras.layers.MaxPooling2D(2)(xs)
    xs = tf.keras.layers.Conv2D(128, 3, padding="same", activation="relu")(xs)
    xs = tf.keras.layers.MaxPooling2D(2)(xs)
    xs = tf.keras.layers.GlobalAveragePooling2D()(xs)
    xs = tf.keras.layers.Dense(64, activation="relu")(xs)
    outs = tf.keras.layers.Dense(5, activation="softmax")(xs)
    m_scr = tf.keras.Model(inp_s, outs, name="cnn_klasik_scratch")
    m_scr.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    t0 = time.perf_counter()
    h_scr = m_scr.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=12, batch_size=16, verbose=0)
    scr_time = round(time.perf_counter() - t0, 1)
    scr_show_probs = np.round(m_scr.predict(X_show, verbose=0) * 100.0, 1).tolist()

    # -----------------------------------------------------------------------
    # 2. Transfer Learning Tahap 1: Feature Extraction (Base Beku + Head Baru)
    # -----------------------------------------------------------------------
    tf.keras.utils.set_random_seed(SEED)
    base = tf.keras.applications.MobileNetV2(input_shape=(224, 224, 3), include_top=False, weights="imagenet")
    base.trainable = False

    inp_tl = tf.keras.Input(shape=(224, 224, 3))
    xt = aug_layer(inp_tl)
    xt = tf.keras.applications.mobilenet_v2.preprocess_input(xt)
    xt = base(xt, training=False)
    xt = tf.keras.layers.GlobalAveragePooling2D(name="gap_1280")(xt)
    xt = tf.keras.layers.Dropout(0.25, name="dropout_025")(xt)
    outt = tf.keras.layers.Dense(5, activation="softmax", name="head_dense_5")(xt)
    m_tl = tf.keras.Model(inp_tl, outt, name="pretrained_cnn_transfer")
    m_tl.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    fe_trainable = int(sum(int(np.prod(w.shape)) for w in m_tl.trainable_weights))
    fe_frozen = int(sum(int(np.prod(w.shape)) for w in m_tl.non_trainable_weights))

    # Capture epoch-0 (before training) + per-epoch predictions on 5 showcase photos for Ultimate Sim S36!
    epoch_snapshots = []
    p0 = m_tl.predict(X_show, verbose=0)
    va0_loss, va0_acc = m_tl.evaluate(X_va, y_va, verbose=0)
    epoch_snapshots.append({
        "epoch": 0,
        "stage": "Belum Latih (Head Acak)",
        "val_acc": round(float(va0_acc) * 100.0, 1),
        "val_loss": round(float(va0_loss), 3),
        "show_probs": {c: np.round(p0[i] * 100.0, 1).tolist() for i, c in enumerate(CLASSES)},
    })

    class _TraceCB(tf.keras.callbacks.Callback):
        def __init__(self, stage_lbl: str, ep_offset: int = 0):
            super().__init__()
            self.stage_lbl = stage_lbl
            self.ep_offset = ep_offset

        def on_epoch_end(self, epoch, logs=None):
            ps = self.model.predict(X_show, verbose=0)
            epoch_snapshots.append({
                "epoch": self.ep_offset + epoch + 1,
                "stage": self.stage_lbl,
                "val_acc": round(float(logs["val_accuracy"]) * 100.0, 1),
                "val_loss": round(float(logs["val_loss"]), 3),
                "show_probs": {c: np.round(ps[i] * 100.0, 1).tolist() for i, c in enumerate(CLASSES)},
            })

    t0 = time.perf_counter()
    h_fe = m_tl.fit(
        X_tr, y_tr,
        validation_data=(X_va, y_va),
        epochs=10,
        batch_size=16,
        verbose=0,
        callbacks=[_TraceCB("Tahap 1: Feature Extraction", ep_offset=0)],
    )
    fe_time = round(time.perf_counter() - t0, 1)
    fe_val_acc = round(float(m_tl.evaluate(X_va, y_va, verbose=0)[1]) * 100.0, 1)
    fe_show_probs = {c: np.round(m_tl.predict(X_show, verbose=0)[i] * 100.0, 1).tolist() for i, c in enumerate(CLASSES)}

    # -----------------------------------------------------------------------
    # E8: Real Preprocess Scale Trap & BatchNorm training=True vs False Trap
    # -----------------------------------------------------------------------
    head_gap = m_tl.get_layer("gap_1280")
    head_dense = m_tl.get_layer("head_dense_5")

    def _eval_scaled(x_in: np.ndarray, *, base_training: bool = False, batch_sz: int = 20) -> tuple[float, np.ndarray]:
        preds_list = []
        for s in range(0, len(x_in), batch_sz):
            xb = tf.convert_to_tensor(x_in[s : s + batch_sz], dtype=tf.float32)
            hb = base(xb, training=base_training)
            hb = head_gap(hb)
            pb = head_dense(hb).numpy()
            preds_list.append(pb)
        all_p = np.concatenate(preds_list, axis=0)
        acc = round(float((np.argmax(all_p, axis=1) == y_va).mean() * 100.0), 1)
        return acc, all_p

    xva_m11 = tf.keras.applications.mobilenet_v2.preprocess_input(X_va.copy())
    xva_01 = X_va.copy() / 255.0
    xva_255 = X_va.copy()

    acc_m11, p_m11 = _eval_scaled(xva_m11, base_training=False)
    acc_01, p_01 = _eval_scaled(xva_01, base_training=False)
    acc_255, p_255 = _eval_scaled(xva_255, base_training=False)

    # Elsa polos showcase prediction under 3 scales
    elsa_arr = X_show[1:2]  # index 1 = elsa
    def _pred_one(x_one: np.ndarray) -> dict:
        pr = head_dense(head_gap(base(tf.convert_to_tensor(x_one, dtype=tf.float32), training=False))).numpy()[0]
        idx = int(np.argmax(pr))
        return {
            "pred": CLASSES[idx],
            "conf": round(float(pr[idx]) * 100.0, 1),
            "probs": [round(float(v) * 100.0, 1) for v in pr],
            "min": round(float(x_one.min()), 2),
            "mean": round(float(x_one.mean()), 2),
            "max": round(float(x_one.max()), 2),
        }

    scale_traps = {
        "m11": {"label": "Benar: preprocess_input [-1, +1]", "val_acc": acc_m11, "elsa": _pred_one(tf.keras.applications.mobilenet_v2.preprocess_input(elsa_arr.copy()))},
        "01": {"label": "Salah: Bagi 255 [0, +1]", "val_acc": acc_01, "elsa": _pred_one(elsa_arr.copy() / 255.0)},
        "255": {"label": "Salah Parah: Mentah [0, 255]", "val_acc": acc_255, "elsa": _pred_one(elsa_arr.copy())},
    }

    # BatchNorm training=True vs training=False trap (exact Stage-2 Fine-Tuning bug: base.trainable=True!)
    bn_acc_false, bn_p_false = _eval_scaled(xva_m11, base_training=False, batch_sz=4)
    # Save base weights so the diagnostic pass never mutates moving_mean/moving_variance before real Fine-Tuning
    saved_base_weights = base.get_weights()
    base.trainable = True  # Simulates unfreezing base without forcing training=False
    bn_acc_true_b4, bn_p_true_b4 = _eval_scaled(xva_m11, base_training=True, batch_sz=4)
    base.set_weights(saved_base_weights)
    bn_acc_true_b2, bn_p_true_b2 = _eval_scaled(xva_m11, base_training=True, batch_sz=2)
    f_false_4 = base(tf.convert_to_tensor(xva_m11[:4], dtype=tf.float32), training=False).numpy()
    f_true_4 = base(tf.convert_to_tensor(xva_m11[:4], dtype=tf.float32), training=True).numpy()
    feat_rel_diff = round(float(np.abs(f_true_4 - f_false_4).mean() / max(1e-6, np.abs(f_false_4).mean()) * 100.0), 1)
    # Restore pristine ImageNet moving stats + frozen state before real Fine-Tuning
    base.set_weights(saved_base_weights)
    base.trainable = False

    bn_drift_b4 = round(float(np.abs(bn_p_true_b4 - bn_p_false).mean() * 100.0), 1)
    bn_drift_b2 = round(float(np.abs(bn_p_true_b2 - bn_p_false).mean() * 100.0), 1)

    traps = {
        "preprocess": scale_traps,
        "batchnorm": {
            "val_acc_training_false": bn_acc_false,
            "val_acc_training_true_bs4": bn_acc_true_b4,
            "val_acc_training_true_bs2": bn_acc_true_b2,
            "mean_prob_drift_bs4_pp": bn_drift_b4,
            "mean_prob_drift_bs2_pp": bn_drift_b2,
            "feature_rel_diff_bs4_pct": feat_rel_diff,
        },
    }

    # -----------------------------------------------------------------------
    # 3. Transfer Learning Tahap 2: Fine-Tuning (unfreeze top 30 layers, LR=2e-5)
    # -----------------------------------------------------------------------
    base.trainable = True
    for lyr in base.layers[:-30]:
        lyr.trainable = False
    for lyr in base.layers:
        if isinstance(lyr, tf.keras.layers.BatchNormalization):
            lyr.trainable = False
    m_tl.compile(
        optimizer=tf.keras.optimizers.Adam(2e-5),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    ft_trainable = int(sum(int(np.prod(w.shape)) for w in m_tl.trainable_weights))
    t0 = time.perf_counter()
    h_ft = m_tl.fit(
        X_tr, y_tr,
        validation_data=(X_va, y_va),
        epochs=6,
        batch_size=16,
        verbose=0,
        callbacks=[_TraceCB("Tahap 2: Fine-Tuning (LR 2e-5)", ep_offset=10)],
    )
    ft_time = round(time.perf_counter() - t0, 1)
    ft_val_acc = round(float(m_tl.evaluate(X_va, y_va, verbose=0)[1]) * 100.0, 1)

    # -----------------------------------------------------------------------
    # Generate Deterministic Figures for Slides & Hands-On L4, L5, L6
    # -----------------------------------------------------------------------
    # 1. S14: 02_cnn_scratch_limit.png
    ep_s = list(range(1, len(h_scr.history["accuracy"]) + 1))
    ln5 = float(np.log(5.0))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.25))
    ax1.plot(ep_s, [v * 100 for v in h_scr.history["accuracy"]], "-o", color=COLORS["blue"], lw=2.2, ms=4.5, label="Train Acc")
    ax1.plot(ep_s, [v * 100 for v in h_scr.history["val_accuracy"]], "--s", color=COLORS["red"], lw=2.4, ms=5, label="Val Acc")
    ax1.axhline(20.0, ls=":", color=COLORS["muted"], lw=1.4, label="Tebak Acak 5 Kelas (20%)")
    ax1.set_ylim(0, 102)
    ax1.set_title("Akurasi CNN Klasik (From Scratch)", fontsize=10, fontweight="bold", color=COLORS["dark"])
    ax1.set_xlabel("Epoch")
    ax1.set_ylabel("Akurasi (%)")
    ax1.grid(alpha=0.25)
    ax1.legend(fontsize=8.0, loc="upper left")

    ax2.plot(ep_s, h_scr.history["loss"], "-o", color=COLORS["blue"], lw=2.2, ms=4.5, label="Train Loss")
    ax2.plot(ep_s, h_scr.history["val_loss"], "--s", color=COLORS["red"], lw=2.4, ms=5, label="Val Loss")
    ax2.axhline(ln5, ls=":", color=COLORS["red_dark"], lw=1.5, label=f"Tebak Acak ln(5) = {ln5:.3f}")
    ax2.set_ylim(0.9, 2.15)
    ax2.set_title(f"Loss Stagnan di ~{h_scr.history['val_loss'][-1]:.2f} (Underfitting)", fontsize=10, fontweight="bold", color=COLORS["dark"])
    ax2.set_xlabel("Epoch")
    ax2.set_ylabel("Cross-Entropy Loss")
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=8.0, loc="lower left")
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "02_cnn_scratch_limit.png")

    # 2. Hands-On L4: ho_step4_preprocess_hist.png
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 2.5))
    ax1.hist(elsa_arr.ravel(), bins=36, color=COLORS["red"], alpha=0.82, edgecolor="white", lw=0.4)
    ax1.set_title(f"Sebelum preprocess_input\nRentang [{elsa_arr.min():.0f}, {elsa_arr.max():.0f}] (Mentah uint8)", fontsize=9.2, fontweight="bold", color=COLORS["red_dark"])
    ax1.set_xlabel("Nilai Piksel")
    ax1.set_ylabel("Jumlah Piksel")
    ax1.grid(alpha=0.22)

    elsa_m11 = tf.keras.applications.mobilenet_v2.preprocess_input(elsa_arr.copy())
    ax2.hist(elsa_m11.ravel(), bins=36, color=COLORS["green"], alpha=0.85, edgecolor="white", lw=0.4)
    ax2.axvline(0.0, color=COLORS["dark"], ls="--", lw=1.2)
    ax2.set_title(f"Sesudah preprocess_input\nRentang [{elsa_m11.min():.2f}, {elsa_m11.max():.2f}] (Wajib [-1, +1])", fontsize=9.2, fontweight="bold", color=COLORS["green_dark"])
    ax2.set_xlabel("Nilai Piksel Terpusat Nol")
    ax2.grid(alpha=0.22)
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step4_preprocess_hist.png")

    # 3. Hands-On L5: ho_step5_fe_curves.png
    ep_fe = list(range(1, len(h_fe.history["accuracy"]) + 1))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.0, 2.55))
    ax1.plot(ep_fe, [v * 100 for v in h_fe.history["accuracy"]], "-o", color=COLORS["blue"], lw=2.2, ms=4.5, label="Train Acc")
    ax1.plot(ep_fe, [v * 100 for v in h_fe.history["val_accuracy"]], "-s", color=COLORS["green"], lw=2.5, ms=5, label="Val Acc")
    ax1.set_ylim(0, 105)
    ax1.set_title(f"Tahap 1 Feature Extraction (6.405 Param)\nVal Acc Akhir: {fe_val_acc:.1f}%", fontsize=9.2, fontweight="bold", color=COLORS["green_dark"])
    ax1.set_xlabel("Epoch")
    ax1.set_ylabel("Akurasi (%)")
    ax1.grid(alpha=0.25)
    ax1.legend(fontsize=8)

    ax2.plot(ep_fe, h_fe.history["loss"], "-o", color=COLORS["blue"], lw=2.2, ms=4.5, label="Train Loss")
    ax2.plot(ep_fe, h_fe.history["val_loss"], "-s", color=COLORS["green"], lw=2.5, ms=5, label="Val Loss")
    ax2.set_title("Loss Turun Mulus Tanpa Overfit Parah", fontsize=9.2, fontweight="bold", color=COLORS["dark"])
    ax2.set_xlabel("Epoch")
    ax2.set_ylabel("Loss")
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=8)
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step5_fe_curves.png")

    # 4. Hands-On L6: ho_step6_scratch_vs_tl.png
    scr_val_final = round(float(h_scr.history["val_accuracy"][-1]) * 100.0, 1)
    fig, ax = plt.subplots(figsize=(8.8, 2.55))
    labels = [
        f"CNN Klasik\n(Dari Nol)\n({m_scr.count_params():,} param latih)",
        f"Pretrained CNN\nTahap 1: Base Beku\n({fe_trainable:,} param latih)",
        f"Pretrained CNN\nTahap 2: Fine-Tuning\n({ft_trainable:,} param latih)",
    ]
    vals = [scr_val_final, fe_val_acc, ft_val_acc]
    bar_cols = [COLORS["red"], COLORS["blue"], COLORS["green"]]
    bars = ax.bar(labels, vals, color=bar_cols, width=0.52, edgecolor="white", lw=1.5)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2.5, f"{v:.1f}%", ha="center", va="bottom",
                fontsize=10.5, fontweight="bold", color=COLORS["dark"])
    ax.set_ylim(0, 112)
    ax.set_ylabel("Validation Accuracy (%)")
    ax.set_title("Bukti Nyata Frozen v1 (Split Sementara Train/Val · Test Set Dikunci untuk P08)",
                 fontsize=9.6, fontweight="bold", color=COLORS["dark"])
    ax.grid(axis="y", alpha=0.25)
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step6_scratch_vs_tl.png")

    transfer = {
        "splits": {
            "train": int(tr_mask.sum()),
            "val": int(va_mask.sum()),
            "locked_test_p08": locked_cnt,
            "val_conditions": {str(k): int(v) for k, v in val_conds.items()},
        },
        "scratch": {
            "name": "CNN Klasik (From Scratch)",
            "params": int(m_scr.count_params()),
            "trainable_params": int(m_scr.count_params()),
            "train_acc": [round(float(v) * 100.0, 1) for v in h_scr.history["accuracy"]],
            "val_acc": [round(float(v) * 100.0, 1) for v in h_scr.history["val_accuracy"]],
            "train_loss": [round(float(v), 3) for v in h_scr.history["loss"]],
            "val_loss": [round(float(v), 3) for v in h_scr.history["val_loss"]],
            "final_val_acc": scr_val_final,
            "train_time_sec": scr_time,
            "show_probs": {c: scr_show_probs[i] for i, c in enumerate(CLASSES)},
        },
        "feature_extraction": {
            "name": "Pretrained CNN — Tahap 1 (Base Beku)",
            "total_params": int(m_tl.count_params()),
            "trainable_params": fe_trainable,
            "frozen_params": fe_frozen,
            "train_acc": [round(float(v) * 100.0, 1) for v in h_fe.history["accuracy"]],
            "val_acc": [round(float(v) * 100.0, 1) for v in h_fe.history["val_accuracy"]],
            "train_loss": [round(float(v), 3) for v in h_fe.history["loss"]],
            "val_loss": [round(float(v), 3) for v in h_fe.history["val_loss"]],
            "final_val_acc": fe_val_acc,
            "train_time_sec": fe_time,
            "show_probs": fe_show_probs,
        },
        "fine_tuning": {
            "name": "Pretrained CNN — Tahap 2 (Fine-Tuning)",
            "unfrozen_layers": 30,
            "trainable_params": ft_trainable,
            "lr": "2e-5",
            "train_acc": [round(float(v) * 100.0, 1) for v in h_ft.history["accuracy"]],
            "val_acc": [round(float(v) * 100.0, 1) for v in h_ft.history["val_accuracy"]],
            "train_loss": [round(float(v), 3) for v in h_ft.history["loss"]],
            "val_loss": [round(float(v), 3) for v in h_ft.history["val_loss"]],
            "final_val_acc": ft_val_acc,
            "train_time_sec": ft_time,
        },
        "epoch_snapshots": epoch_snapshots,
    }
    return transfer, traps


def main() -> None:
    print("Memuat metadata dataset dinamis dari data/frozen_v1/...")
    df = pd.read_csv(FROZEN_DIR / "metadata.csv")
    print(f"Total foto terbaca: {len(df)} | Kelas: {sorted(df['kelas'].unique())}")

    print("1/6 Membuat thumbnail & E1 (Grid Elsa 16x16 + Conv2D Edge/ReLU)...")
    e1, _ = build_thumbnails_and_e1(df)

    print("2/6 Menjalankan E2 (Parameter Sharing & CNN Klasik Dari Nol)...")
    e2, _ = run_e2_cnn_architecture()

    print("3/6 Menjalankan E3 & E4 (Feature Map 4 Kedalaman x 5 Karakter + Zero-Shot ImageNet)...")
    e3_e4, _, base_mob = run_e3_e4_pretrained(df)

    print("4/6 Memuat seluruh foto (224x224) & menjalankan E5 (PCA 2D Piksel vs Fitur 1280-d)...")
    imgs_224 = np.stack([np.asarray(_open_pad_224(FROZEN_DIR / f), dtype=np.float32) for f in df["file"]], axis=0)
    e5 = run_e5_pca_space(df, imgs_224, base_mob)

    print("5/6 Menjalankan E6 (Sweep Trainable Param per N Layer Dibuka)...")
    e6 = run_e6_unfreeze_sweep()

    print("6/6 Menjalankan E7 & E8 (Training Race Train/Val ONLY + Preprocess & BatchNorm Traps)...")
    df_sp = compute_temp_group_split(df)
    e7, e8 = run_e7_e8_training_and_traps(df_sp, imgs_224)

    payload = {
        "total_images": int(len(df)),
        "classes": CLASSES,
        "class_counts": {c: int((df["kelas"] == c).sum()) for c in CLASSES},
        "condition_counts": {
            "polos": int((df["kondisi"] == "polos").sum()),
            "ramai": int((df["kondisi"] == "ramai").sum()),
        },
        "e1_conv": e1,
        "e2_arch": e2,
        "pretrained": e3_e4,
        "e5_pca": e5,
        "e6_unfreeze": e6,
        "transfer": e7,
        "traps": e8,
    }
    out_json = ASSETS_DIR / "p04_data.json"
    tmp_json = out_json.with_name("_tmp_p04_data.json")
    tmp_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp_json.replace(out_json)

    print("\n=== RINGKASAN HASIL EKSPERIMEN NYATA P04 ===")
    print(f"Dataset       : {payload['total_images']} foto (polos={payload['condition_counts']['polos']}, ramai={payload['condition_counts']['ramai']})")
    print(f"Split temp    : {e7['splits']}")
    print(f"E2 CNN Klasik : {e2['cnn_klasik_total_params']:,} param | Conv32 vs Dense32 = {e2['single_conv32_params']:,} vs {e2['single_dense32_params']:,} ({e2['param_sharing_ratio']}x)")
    print(f"E5 PCA 1-NN   : Raw pixels {e5['raw_1nn_acc']}% -> ImageNet 1280-d {e5['feat_1nn_acc']}%")
    print(f"E7 Val Acc    : Scratch {e7['scratch']['final_val_acc']}% ({e7['scratch']['train_time_sec']}s) -> FE {e7['feature_extraction']['final_val_acc']}% ({e7['feature_extraction']['train_time_sec']}s) -> FT {e7['fine_tuning']['final_val_acc']}% ({e7['fine_tuning']['train_time_sec']}s)")
    print(f"E8 Preprocess : [-1,+1]={e8['preprocess']['m11']['val_acc']}% | [0,1]={e8['preprocess']['01']['val_acc']}% | [0,255]={e8['preprocess']['255']['val_acc']}%")
    print(f"E8 BatchNorm  : training=False {e8['batchnorm']['val_acc_training_false']}% | training=True(bs=4) {e8['batchnorm']['val_acc_training_true_bs4']}% (drift {e8['batchnorm']['mean_prob_drift_bs4_pp']}pp) | (bs=2) {e8['batchnorm']['val_acc_training_true_bs2']}%")
    print(f"Saved: {out_json}")


if __name__ == "__main__":
    main()
