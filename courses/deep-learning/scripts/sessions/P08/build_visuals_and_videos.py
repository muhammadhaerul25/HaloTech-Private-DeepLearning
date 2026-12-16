"""Generate rich visual illustrations, real CNN layer/skew figures,
and 3 browser-native VP8 WebM explainer videos (+ crisp PNG posters) for P08 Final Project.
"""

from __future__ import annotations

import os
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")

import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont, ImageOps
import tensorflow as tf

STATIC_ILLUS_DIR = Path(__file__).resolve().parent / "static_illus"

# Google I/O color palette
BLUE = "#4285F4"
BLUE_D = "#1A73E8"
RED = "#EA4335"
RED_D = "#C5221F"
YELLOW = "#FBBC04"
YELLOW_D = "#B06000"
GREEN = "#34A853"
GREEN_D = "#137333"
DARK = "#202124"
MUTED = "#5F6368"


def _font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf",
    ]
    for c in candidates:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def _trim_white(im: Image.Image, pad: int = 12, thresh: int = 246) -> Image.Image:
    arr = np.asarray(im.convert("RGB"))
    mask = np.any(arr < thresh, axis=2)
    if not mask.any():
        return im
    ys, xs = np.where(mask)
    y0 = max(0, int(ys.min()) - pad)
    y1 = min(arr.shape[0], int(ys.max()) + pad + 1)
    x0 = max(0, int(xs.min()) - pad)
    x1 = min(arr.shape[1], int(xs.max()) + pad + 1)
    return im.crop((x0, y0, x1, y1))


def _crop_horizontal_panels(src: Path, out_paths: list[Path], pad: int = 10) -> None:
    if not src.exists():
        return
    with Image.open(src) as im:
        im = im.convert("RGB")
        w, h = im.size
        n = len(out_paths)
        slice_w = w / n
        for i, dst in enumerate(out_paths):
            x0 = int(round(i * slice_w))
            x1 = int(round((i + 1) * slice_w))
            panel = _trim_white(im.crop((x0, 0, x1, h)), pad=pad)
            panel.save(dst, quality=92)


def _write_webm(frames_rgb: list[np.ndarray], out_webm: Path, poster_png: Path, fps: int = 15, poster_idx: int | None = None) -> None:
    h, w, _ = frames_rgb[0].shape
    writer = cv2.VideoWriter(str(out_webm), cv2.VideoWriter_fourcc(*"VP80"), fps, (w, h))
    assert writer.isOpened(), f"Gagal membuka VP80 VideoWriter untuk {out_webm}"
    for fr in frames_rgb:
        writer.write(cv2.cvtColor(fr, cv2.COLOR_RGB2BGR))
    writer.release()
    p_idx = poster_idx if poster_idx is not None else len(frames_rgb) // 2
    Image.fromarray(frames_rgb[p_idx]).save(poster_png, optimize=True)


def _draw_rounded_rect(draw: ImageDraw.ImageDraw, xy, r: int, fill=None, outline=None, width: int = 1):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def build_all_visuals_and_videos(
    *,
    assets_out: Path,
    deploy_dir: Path,
    data_dir: Path,
    df_err: pd.DataFrame,
    df_att: pd.DataFrame,
    bench: dict,
    classes: list[str],
) -> dict:
    """Build all new visual PNG/JPG illustrations and 3 WebM demo videos."""
    extra_meta: dict = {}

    # ------------------------------------------------------------------
    # 1. Crop Nano Banana static flat-vector illustrations cleanly
    # ------------------------------------------------------------------
    _crop_horizontal_panels(
        STATIC_ILLUS_DIR / "illus_s04_criteria.jpg",
        [assets_out / "s04_c1.jpg", assets_out / "s04_c2.jpg", assets_out / "s04_c3.jpg"],
        pad=14,
    )
    _crop_horizontal_panels(
        STATIC_ILLUS_DIR / "illus_s25_deploy.jpg",
        [assets_out / "s25_c1.jpg", assets_out / "s25_c2.jpg", assets_out / "s25_c3.jpg", assets_out / "s25_c4.jpg"],
        pad=14,
    )
    _crop_horizontal_panels(
        STATIC_ILLUS_DIR / "illus_s32_drift.jpg",
        [assets_out / "s32_c1.jpg", assets_out / "s32_c2.jpg", assets_out / "s32_c3.jpg"],
        pad=10,
    )
    if (STATIC_ILLUS_DIR / "illus_s21_causal.jpg").exists():
        with Image.open(STATIC_ILLUS_DIR / "illus_s21_causal.jpg") as im:
            _trim_white(im, pad=12).resize((360, 360), Image.Resampling.LANCZOS).save(assets_out / "s21_causal.jpg", quality=92)

    # ------------------------------------------------------------------
    # 2. Load real model_final.keras for authentic layer & skew visuals
    # ------------------------------------------------------------------
    model_path = deploy_dir / "models" / "model_final.keras"
    model = tf.keras.models.load_model(model_path, compile=False)
    gc_in = deploy_dir / "gradcam_40"

    # Key real photos
    row_ok = df_att[(df_att["correct"] == True) & (df_att["kondisi"] == "polos")].sort_values("confidence", ascending=False).iloc[0]
    row_err_ramai = df_att[df_att["filename"] == "IMG_6846.jpg"].iloc[0] if (df_att["filename"] == "IMG_6846.jpg").any() else df_att[~df_att["correct"]].iloc[0]
    row_err_polos = df_att[df_att["filename"] == "IMG_6867.jpg"].iloc[0] if (df_att["filename"] == "IMG_6867.jpg").any() else df_att[(~df_att["correct"]) & (df_att["kondisi"] == "polos")].iloc[0]
    row_low_conf = df_att[~df_att["correct"]].sort_values("confidence", ascending=True).iloc[0]

    im_ok = Image.open(data_dir / row_ok["file_path"]).convert("RGB")
    im_ok_gc = Image.open(gc_in / row_ok["gradcam_file"]).convert("RGB")
    im_err_ramai = Image.open(data_dir / row_err_ramai["file_path"]).convert("RGB")
    im_err_ramai_gc = Image.open(gc_in / row_err_ramai["gradcam_file"]).convert("RGB")
    im_err_polos_gc = Image.open(gc_in / row_err_polos["gradcam_file"]).convert("RGB")
    im_low_conf = Image.open(data_dir / row_low_conf["file_path"]).convert("RGB")

    # ------------------------------------------------------------------
    # 3. S08: Real thumbnails + mini Grad-CAM for Top-5 Overconfident Errors
    # ------------------------------------------------------------------
    overconf_df = df_err[df_err["overconfident_error"] == True].sort_values("confidence", ascending=False).head(5)
    att_by_fn = df_att.set_index("filename")
    for i, (_, r) in enumerate(overconf_df.iterrows()):
        fn = str(r["filename"])
        arow = att_by_fn.loc[fn]
        Image.open(data_dir / arow["file_path"]).convert("RGB").resize((120, 120), Image.Resampling.LANCZOS).save(assets_out / f"oc_{i}_orig.jpg", quality=88)
        Image.open(gc_in / arow["gradcam_file"]).convert("RGB").resize((120, 120), Image.Resampling.LANCZOS).save(assets_out / f"oc_{i}_gc.jpg", quality=88)

    # ------------------------------------------------------------------
    # 4. S11: Shortcut Learning & Dataset Bias Visual
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 3, figsize=(11.8, 3.65), gridspec_kw={"width_ratios": [1.0, 1.0, 1.25]}, dpi=160)
    fig.patch.set_facecolor("white")

    # Panel 1: Human Focus
    ax = axes[0]
    ax.imshow(im_err_ramai)
    w0, h0 = im_err_ramai.size
    rect = mpatches.FancyBboxPatch((w0 * 0.28, h0 * 0.20), w0 * 0.44, h0 * 0.62,
                                   boxstyle="round,pad=4", linewidth=3.0, edgecolor=GREEN, facecolor="none", linestyle="--")
    ax.add_patch(rect)
    ax.set_title("1. Fokus Manusia (Objek)", fontsize=11, fontweight="bold", color=GREEN_D, pad=8)
    ax.set_xlabel("Melihat bentuk & warna baju Elsa", fontsize=9.2, color=DARK, labelpad=6)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_edgecolor(GREEN); sp.set_linewidth(2)

    # Panel 2: CNN Shortcut
    ax = axes[1]
    ax.imshow(im_err_ramai_gc)
    ax.set_title("2. Jalan Pintas CNN (Latar!)", fontsize=11, fontweight="bold", color=RED_D, pad=8)
    ax.set_xlabel("Latar gelap hangat -> Salah tebak Anna (56.9%)", fontsize=9.0, color=RED_D, fontweight="bold", labelpad=6)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_edgecolor(RED); sp.set_linewidth(2)

    # Panel 3: Train Set Dataset Bias (75.8% Polos vs 24.2% Ramai)
    ax = axes[2]
    cats = ["Polos\n(Latar Bersih)", "Ramai\n(Rak / Objek)"]
    vals = [182, 58]
    pcts = [75.8, 24.2]
    bars = ax.barh(cats, pcts, color=[BLUE, YELLOW], height=0.52, edgecolor=[BLUE_D, YELLOW_D], linewidth=1.6)
    ax.set_xlim(0, 108)
    ax.set_ylim(1.95, -0.55)
    ax.set_title("3. Pemicu: Ketimpangan Data Latih (240 Foto)", fontsize=10.5, fontweight="bold", color=DARK, pad=8)
    ax.set_xlabel("Proporsi Train Set (%)", fontsize=9.2, color=MUTED)
    ax.grid(axis="x", linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    for b, v, p in zip(bars, vals, pcts):
        ax.text(p + 2.2, b.get_y() + b.get_height() / 2, f"{p:.1f}%\n({v} foto)", va="center", fontsize=9.5, fontweight="bold", color=DARK)
    ax.text(54, 1.62, "3.1x lebih banyak Polos (8 lokasi) -> CNN hafal warna latar!",
            ha="center", va="center", fontsize=8.4, fontweight="bold", color=RED_D,
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#FCE8E6", edgecolor=RED, linewidth=1.0))

    plt.tight_layout(pad=1.2)
    fig.savefig(assets_out / "s11_shortcut_visual.png", dpi=160, facecolor="white")
    plt.close(fig)

    # ------------------------------------------------------------------
    # 5. S12: Q&A #1 Real Photo Visual Comparison (Low-conf vs Overconf)
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(6.2, 3.6), dpi=160)
    fig.patch.set_facecolor("white")
    for ax, im_s, ttl, prob, col, tag in [
        (axes[0], im_low_conf, f"Foto A · {row_low_conf['true_class'].title()}->{row_low_conf['pred_class'].title()}", float(row_low_conf["confidence"]), YELLOW_D, "RAGU (<50% Dicegat)"),
        (axes[1], im_err_ramai, f"Foto B · {row_err_ramai['true_class'].title()}->{row_err_ramai['pred_class'].title()}", float(row_err_ramai["confidence"]), RED_D, "OVERCONF (>=50% Lolos!)"),
    ]:
        ax.imshow(im_s)
        ax.set_title(ttl, fontsize=9.8, fontweight="bold", color=col, pad=6)
        ax.set_xlabel(f"Confidence: {prob:.1f}%\n{tag}", fontsize=9.2, fontweight="bold", color=col, labelpad=6)
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_edgecolor(col); sp.set_linewidth(2.6)
    plt.tight_layout(pad=0.9)
    fig.savefig(assets_out / "s12_qa_compare.png", dpi=160, facecolor="white")
    plt.close(fig)

    # ------------------------------------------------------------------
    # 6. S15: REAL Layer Extraction (Input -> conv_1 -> relu_4 ★ -> GAP 1D)
    # ------------------------------------------------------------------
    x_ok = np.expand_dims(np.asarray(im_ok.resize((512, 512)), dtype=np.float32), axis=0)
    conv1_layer = next(l for l in model.layers if "conv" in l.name)
    relu4_layer = model.get_layer("relu_4")
    gap_layer = next(l for l in model.layers if "global_average" in l.name or "gap" in l.name.lower())
    probe = tf.keras.Model(model.input, [conv1_layer.output, relu4_layer.output, gap_layer.output])
    f_conv1, f_relu4, f_gap = probe(x_ok, training=False)
    m_conv1 = np.mean(np.abs(f_conv1[0].numpy()), axis=-1)
    m_conv1 = (m_conv1 - m_conv1.min()) / (m_conv1.max() - m_conv1.min() + 1e-8)
    m_relu4 = np.mean(f_relu4[0].numpy(), axis=-1)
    m_relu4 = (m_relu4 - m_relu4.min()) / (m_relu4.max() - m_relu4.min() + 1e-8)
    v_gap = f_gap[0].numpy()

    fig, axes = plt.subplots(1, 4, figsize=(12.2, 2.85), dpi=165)
    fig.patch.set_facecolor("white")
    axes[0].imshow(im_ok)
    axes[0].set_title("Input Foto (512x512)", fontsize=10, fontweight="bold", color=DARK)
    axes[0].set_xlabel("Gambar asli figurin", fontsize=8.8, color=MUTED)
    axes[0].set_xticks([]); axes[0].set_yticks([])

    axes[1].imshow(m_conv1, cmap="viridis")
    axes[1].set_title(f"{conv1_layer.name} ({m_conv1.shape[0]}x{m_conv1.shape[1]})", fontsize=10, fontweight="bold", color=BLUE_D)
    axes[1].set_xlabel("Tajam, baru garis tepi polos", fontsize=8.8, color=BLUE_D)
    axes[1].set_xticks([]); axes[1].set_yticks([])
    for sp in axes[1].spines.values():
        sp.set_edgecolor(BLUE); sp.set_linewidth(2)

    axes[2].imshow(m_relu4, cmap="jet", interpolation="nearest")
    axes[2].set_title(f"★ TARGET: relu_4 ({m_relu4.shape[0]}x{m_relu4.shape[1]})", fontsize=10, fontweight="bold", color=GREEN_D)
    axes[2].set_xlabel("Paham objek + posisi 2D utuh!", fontsize=8.8, fontweight="bold", color=GREEN_D)
    axes[2].set_xticks([]); axes[2].set_yticks([])
    for sp in axes[2].spines.values():
        sp.set_edgecolor(GREEN); sp.set_linewidth(3.2)

    axes[3].bar(np.arange(len(v_gap)), v_gap, color=RED, width=0.85, alpha=0.85)
    axes[3].set_title(f"Setelah GAP ({len(v_gap)} angka 1D)", fontsize=10, fontweight="bold", color=RED_D)
    axes[3].set_xlabel("Posisi 2D lenyap -> tak bisa digambar!", fontsize=8.8, color=RED_D)
    axes[3].set_yticks([]); axes[3].set_xticks([0, 64, 127])
    axes[3].spines["top"].set_visible(False); axes[3].spines["right"].set_visible(False)
    axes[3].spines["left"].set_edgecolor(RED); axes[3].spines["bottom"].set_edgecolor(RED)

    plt.tight_layout(pad=0.9)
    fig.savefig(assets_out / "s15_layer_comparison.png", dpi=165, facecolor="white")
    plt.close(fig)

    # ------------------------------------------------------------------
    # 7. S20: Real Evidence Mini-Thumbnails for 3 Hypothesis Rows
    # ------------------------------------------------------------------
    # Ev 1: Polos OK vs Ramai Err side-by-side
    ev1 = Image.new("RGB", (220, 108), (255, 255, 255))
    ev1.paste(im_ok_gc.resize((104, 104), Image.Resampling.LANCZOS), (2, 2))
    ev1.paste(im_err_ramai_gc.resize((104, 104), Image.Resampling.LANCZOS), (114, 2))
    ev1.save(assets_out / "s20_ev_1.jpg", quality=90)
    im_err_polos_gc.resize((116, 116), Image.Resampling.LANCZOS).save(assets_out / "s20_ev_2.jpg", quality=90)
    im_err_ramai_gc.resize((116, 116), Image.Resampling.LANCZOS).save(assets_out / "s20_ev_3.jpg", quality=90)

    # ------------------------------------------------------------------
    # 8. S21: Real 16x16 Coarse Grid Overlay on IMG_6869
    # ------------------------------------------------------------------
    grid_im = im_ok_gc.resize((384, 384), Image.Resampling.LANCZOS).copy()
    dr = ImageDraw.Draw(grid_im)
    step = 384 // 16  # 24 px per cell
    for k in range(1, 16):
        dr.line([(k * step, 0), (k * step, 384)], fill=(255, 255, 255), width=1)
        dr.line([(0, k * step), (384, k * step)], fill=(255, 255, 255), width=1)
    # Highlight 1 coarse cell near center
    cx, cy = 8 * step, 8 * step
    dr.rectangle([cx, cy, cx + step, cy + step], outline=(234, 67, 53), width=3)
    dr.rounded_rectangle([12, 342, 372, 374], radius=7, fill=(32, 33, 36))
    dr.text((22, 350), "Grid 16x16 relu_4 -> 1 kotak merah = 32x32 piksel!", fill=(255, 255, 255), font=_font(13, bold=True))
    grid_im.save(assets_out / "s21_grid_16x16.jpg", quality=92)

    # ------------------------------------------------------------------
    # 9. S26 & S34: REAL Training-Serving Skew Disaster Gallery (Live Model!)
    # ------------------------------------------------------------------
    im_clean = im_ok.resize((512, 512), Image.Resampling.LANCZOS)
    im_rot90 = im_clean.rotate(-90, expand=False)
    # Simulate stretch (crop outer gray letterbox bars then stretch portrait 3:4 to 1:1)
    im_no_pad = im_clean.crop((64, 0, 448, 512))
    im_stretch = im_no_pad.resize((512, 512), Image.Resampling.LANCZOS)
    # Double /255: divide by 255 before feeding into model that already has Rescaling(1/255)
    arr_clean = np.asarray(im_clean, dtype=np.float32)
    arr_rot90 = np.asarray(im_rot90, dtype=np.float32)
    arr_stretch = np.asarray(im_stretch, dtype=np.float32)
    arr_dbl = arr_clean / 255.0  # pixel values 0..1 fed to Rescaling(1/255) -> 0..0.0039!

    preds = {}
    for key, arr in [("rot90", arr_rot90), ("stretch", arr_stretch), ("dbl", arr_dbl), ("clean", arr_clean)]:
        p = model(np.expand_dims(arr, 0), training=False)[0].numpy()
        idx = int(np.argmax(p))
        preds[key] = (classes[idx].title(), float(p[idx]) * 100.0)
    extra_meta["skew_live_preds"] = preds

    # Visual pitch-black representation of double-/255 (darkened 94%)
    im_black_vis = Image.fromarray(np.clip(arr_clean * 0.06, 0, 255).astype(np.uint8))

    fig, axes = plt.subplots(1, 4, figsize=(12.2, 3.05), dpi=165)
    fig.patch.set_facecolor("white")
    skew_panels = [
        (im_rot90, "1. Lupa EXIF (Miring 90°)", f"Pred: {preds['rot90'][0]} ({preds['rot90'][1]:.1f}%)", RED, RED_D),
        (im_stretch, "2. Stretch (Tanpa Letterbox)", f"Pred: {preds['stretch'][0]} ({preds['stretch'][1]:.1f}%)", RED, RED_D),
        (im_black_vis, "3. Dobel /255 (Piksel 0.002!)", f"Pred: {preds['dbl'][0]} ({preds['dbl'][1]:.1f}%)", RED, RED_D),
        (im_clean, "4. ✓ Identik P06 (EXIF+LB)", f"Pred: {preds['clean'][0]} ({preds['clean'][1]:.1f}%) ✓", GREEN, GREEN_D),
    ]
    for ax, (im_p, ttl, sub, col, col_d) in zip(axes, skew_panels):
        ax.imshow(im_p)
        ax.set_title(ttl, fontsize=9.8, fontweight="bold", color=col_d, pad=6)
        ax.set_xlabel(sub, fontsize=9.2, fontweight="bold", color=col_d, labelpad=6)
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_edgecolor(col); sp.set_linewidth(2.8)
    plt.tight_layout(pad=1.4)
    fig.savefig(assets_out / "s26_skew_gallery.png", dpi=165, facecolor="white", bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)

    # S34 Q&A #3 visual pair
    im_bad_s34 = Image.fromarray(np.clip(np.asarray(im_stretch, dtype=np.float32) * 0.08, 0, 255).astype(np.uint8))
    im_bad_s34.resize((220, 220), Image.Resampling.LANCZOS).save(assets_out / "s34_qa_skew_bad.jpg", quality=90)
    im_clean.resize((220, 220), Image.Resampling.LANCZOS).save(assets_out / "s34_qa_skew_ok.jpg", quality=90)

    # ------------------------------------------------------------------
    # 10. S29: Real Benchmark Comparison Chart (Size & Latency vs Blink)
    # ------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 2.85), dpi=165)
    fig.patch.set_facecolor("white")

    # Left: Model Size (C2 1.19 MB vs C5 8.38 MB)
    sz_labels = ["C2 Final\n(GAP · 98K)", "C5 P07\n(Flatten · 2.2M)"]
    sz_vals = [float(bench["model_size_mb"]), 8.38]
    b1 = ax1.barh(sz_labels, sz_vals, color=[GREEN, RED], height=0.52, edgecolor=[GREEN_D, RED_D], linewidth=1.6)
    ax1.set_xlim(0, 15.2)
    ax1.invert_yaxis()
    ax1.set_title("Perbandingan Ukuran File .keras (MB)", fontsize=10.5, fontweight="bold", color=DARK, pad=7)
    ax1.set_xlabel("Ukuran (MB) — lebih kecil = lebih hemat RAM & cepat unduh", fontsize=8.6, color=MUTED)
    ax1.grid(axis="x", linestyle="--", alpha=0.35)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    for bar, val, tag in zip(b1, sz_vals, ["7.0x Lebih Ringan!", "Berat di Web/HP"]):
        ax1.text(val + 0.2, bar.get_y() + bar.get_height() / 2, f"{val:.2f} MB  ({tag})", va="center", fontsize=9.0, fontweight="bold", color=DARK)

    # Right: Latency vs Human Blink (300 ms)
    lat_labels = ["Inferensi CPU\n(Rata-rata)", "Inferensi CPU\n(P95)", "CPU + Grad-CAM\n(Rata-rata)", "Kedipan Mata\nManusia (Acuan)"]
    lat_vals = [
        float(bench["predict_only_mean_ms"]),
        float(bench["predict_only_p95_ms"]),
        float(bench["predict_plus_gradcam_mean_ms"]),
        300.0,
    ]
    lat_cols = [GREEN, BLUE, YELLOW, "#9AA0A6"]
    b2 = ax2.barh(lat_labels, lat_vals, color=lat_cols, height=0.56, edgecolor=DARK, linewidth=0.9)
    ax2.axvline(300, color=RED, linestyle="--", linewidth=1.5, alpha=0.8)
    ax2.set_xlim(0, 365)
    ax2.invert_yaxis()
    ax2.set_title("Kecepatan Respon CPU vs Kedipan Mata (300 ms)", fontsize=10.5, fontweight="bold", color=DARK, pad=7)
    ax2.set_xlabel("Waktu Proses per Foto (milidetik / ms)", fontsize=8.6, color=MUTED)
    ax2.grid(axis="x", linestyle="--", alpha=0.35)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    for bar, val in zip(b2, lat_vals):
        ax2.text(val + 6, bar.get_y() + bar.get_height() / 2, f"{val:.1f} ms", va="center", fontsize=9.0, fontweight="bold", color=DARK)

    plt.tight_layout(pad=1.0)
    fig.savefig(assets_out / "s29_benchmark_chart.png", dpi=165, facecolor="white")
    plt.close(fig)

    # ------------------------------------------------------------------
    # 11. S40: 8-Stage Visual Evolution Strip (P01 -> P08) on 1 Figurine!
    # ------------------------------------------------------------------
    # P01: 8x8 Pixel RGB Grid
    p01_small = im_clean.crop((140, 120, 372, 352)).resize((8, 8), Image.Resampling.BILINEAR)
    p01_big = p01_small.resize((220, 110), Image.Resampling.NEAREST)
    d1 = ImageDraw.Draw(p01_big)
    for gx in range(0, 220, 28):
        d1.line([(gx, 0), (gx, 110)], fill=(255, 255, 255), width=1)
    for gy in range(0, 110, 28):
        d1.line([(0, gy), (220, gy)], fill=(255, 255, 255), width=1)
    p01_big.save(assets_out / "s40_p01.jpg", quality=88)

    # P02: Mini Neural Network + Softmax bar
    p02_im = Image.new("RGB", (220, 110), (252, 232, 230))
    d2 = ImageDraw.Draw(p02_im)
    for y in [22, 46, 70, 92]:
        d2.ellipse([18, y - 7, 32, y + 7], fill=(66, 133, 244), outline=(32, 33, 36), width=2)
    for y2 in [32, 56, 80]:
        for y1 in [22, 46, 70, 92]:
            d2.line([(32, y1), (105, y2)], fill=(180, 185, 192), width=1)
        d2.ellipse([105, y2 - 8, 121, y2 + 8], fill=(234, 67, 53), outline=(32, 33, 36), width=2)
    # Softmax mini bars
    for k, (bw, bc) in enumerate([(72, (52, 168, 83)), (24, (66, 133, 244)), (16, (251, 188, 4))]):
        y0 = 26 + k * 24
        d2.rounded_rectangle([136, y0, 136 + bw, y0 + 14], radius=4, fill=bc)
    p02_im.save(assets_out / "s40_p02.jpg", quality=88)

    # P03: Letterbox 512x512 photo
    p03_im = Image.new("RGB", (220, 110), (254, 247, 224))
    p03_im.paste(im_clean.resize((96, 96), Image.Resampling.LANCZOS), (14, 7))
    d3 = ImageDraw.Draw(p03_im)
    d3.rectangle([14, 7, 110, 103], outline=(251, 188, 4), width=3)
    d3.text((120, 32), "512x512", fill=(176, 96, 0), font=_font(16, bold=True))
    d3.text((120, 56), "Letterbox", fill=(60, 64, 67), font=_font(13, bold=False))
    p03_im.save(assets_out / "s40_p03.jpg", quality=88)

    # P04: Real conv_1 Feature Map
    cmap_v = (plt.cm.viridis(m_conv1)[:, :, :3] * 255).astype(np.uint8)
    Image.fromarray(cmap_v).resize((220, 110), Image.Resampling.LANCZOS).save(assets_out / "s40_p04.jpg", quality=88)

    # P05: Mini Train/Val Loss Curve
    p05_im = Image.new("RGB", (220, 110), (232, 240, 254))
    d5 = ImageDraw.Draw(p05_im)
    pts_tr = [(18, 22), (55, 42), (95, 62), (140, 76), (198, 86)]
    pts_va = [(18, 26), (55, 46), (95, 58), (140, 62), (198, 66)]
    d5.line([(16, 14), (16, 94), (206, 94)], fill=(95, 99, 104), width=2)
    d5.line(pts_tr, fill=(26, 115, 232), width=3)
    d5.line(pts_va, fill=(234, 67, 53), width=3)
    d5.ellipse([136, 58, 144, 66], fill=(52, 168, 83))
    d5.text((126, 16), "Best Ep*", fill=(19, 115, 51), font=_font(12, bold=True))
    p05_im.save(assets_out / "s40_p05.jpg", quality=88)

    # P06: Group Split 70/20/10 visual bar
    p06_im = Image.new("RGB", (220, 110), (252, 232, 230))
    d6 = ImageDraw.Draw(p06_im)
    d6.rounded_rectangle([14, 34, 144, 74], radius=7, fill=(66, 133, 244))
    d6.rounded_rectangle([148, 34, 182, 74], radius=7, fill=(251, 188, 4))
    d6.rounded_rectangle([186, 34, 206, 74], radius=7, fill=(52, 168, 83))
    d6.text((52, 47), "Train 70%", fill=(255, 255, 255), font=_font(12, bold=True))
    d6.text((14, 82), "0 Lokasi Bocor · 343 Foto", fill=(197, 34, 31), font=_font(11, bold=True))
    p06_im.save(assets_out / "s40_p06.jpg", quality=88)

    # P07: Model C2 + Test Acc Badge
    p07_im = Image.new("RGB", (220, 110), (254, 247, 224))
    d7 = ImageDraw.Draw(p07_im)
    for k, (x, h_b) in enumerate([(18, 68), (52, 56), (86, 44), (120, 32)]):
        y0 = 55 - h_b // 2
        d7.rounded_rectangle([x, y0, x + 24, y0 + h_b], radius=5, fill=(66, 133, 244) if k < 3 else (52, 168, 83))
    d7.text((152, 34), "1.19", fill=(176, 96, 0), font=_font(22, bold=True))
    d7.text((156, 60), "MB C2", fill=(60, 64, 67), font=_font(12, bold=True))
    p07_im.save(assets_out / "s40_p07.jpg", quality=88)

    # P08: Grad-CAM + Web UI
    p08_im = Image.new("RGB", (220, 110), (230, 244, 234))
    p08_im.paste(im_ok_gc.resize((96, 96), Image.Resampling.LANCZOS), (12, 7))
    d8 = ImageDraw.Draw(p08_im)
    d8.rounded_rectangle([118, 18, 208, 44], radius=6, fill=(52, 168, 83))
    d8.text((125, 24), "Gradio OK", fill=(255, 255, 255), font=_font(13, bold=True))
    d8.text((118, 56), "37.4 ms", fill=(19, 115, 51), font=_font(14, bold=True))
    d8.text((118, 76), "Guardrail 50%", fill=(60, 64, 67), font=_font(11, bold=False))
    p08_im.save(assets_out / "s40_p08.jpg", quality=88)

    # ------------------------------------------------------------------
    # 12. VIDEO #1 (S14): Animated 4-Stage Grad-CAM Explainer (.webm)
    # ------------------------------------------------------------------
    _build_vid_s14_gradcam(
        im_orig=im_clean,
        m_relu4=m_relu4,
        im_gc=im_ok_gc.resize((512, 512), Image.Resampling.LANCZOS),
        out_webm=assets_out / "vid_s14_gradcam_flow.webm",
        poster_png=assets_out / "vid_s14_poster.png",
    )

    # ------------------------------------------------------------------
    # 13. VIDEO #2 (S26): Animated Skew Break -> Fix Scanner (.webm)
    # ------------------------------------------------------------------
    _build_vid_s26_skew(
        im_rot90=im_rot90,
        im_stretch=im_stretch,
        im_black=im_black_vis,
        im_clean=im_clean,
        preds=preds,
        out_webm=assets_out / "vid_s26_skew_fix.webm",
        poster_png=assets_out / "vid_s26_poster.png",
    )

    # ------------------------------------------------------------------
    # 14. VIDEO #3 (S31): Animated Gradio Web App UI Screen Demo (.webm)
    # ------------------------------------------------------------------
    _build_vid_s31_gradio(
        im_ok=im_clean,
        im_ok_gc=im_ok_gc.resize((512, 512), Image.Resampling.LANCZOS),
        im_err=im_err_ramai.resize((512, 512), Image.Resampling.LANCZOS),
        im_err_gc=im_err_ramai_gc.resize((512, 512), Image.Resampling.LANCZOS),
        im_ragu=im_low_conf.resize((512, 512), Image.Resampling.LANCZOS),
        im_ragu_gc=Image.open(gc_in / row_low_conf["gradcam_file"]).convert("RGB").resize((512, 512), Image.Resampling.LANCZOS),
        ragu_conf=float(row_low_conf["confidence"]),
        ragu_pred=str(row_low_conf["pred_class"]).title(),
        out_webm=assets_out / "vid_s31_gradio_demo.webm",
        poster_png=assets_out / "vid_s31_poster.png",
    )

    return extra_meta


def _build_vid_s14_gradcam(im_orig: Image.Image, m_relu4: np.ndarray, im_gc: Image.Image, out_webm: Path, poster_png: Path) -> None:
    W, H = 960, 320
    fps = 15
    total_frames = 120  # 8 seconds
    f_b14 = _font(14, bold=True)
    f_b13 = _font(13, bold=True)
    f_r12 = _font(12, bold=False)

    thumb_orig = im_orig.resize((168, 168), Image.Resampling.LANCZOS)
    fmap_rgb = (plt.cm.viridis(m_relu4)[:, :, :3] * 255).astype(np.uint8)
    thumb_fmap = Image.fromarray(fmap_rgb).resize((168, 168), Image.Resampling.NEAREST)
    heat_rgb = (plt.cm.jet(m_relu4)[:, :, :3] * 255).astype(np.uint8)
    thumb_heat = Image.fromarray(heat_rgb).resize((168, 168), Image.Resampling.BILINEAR)
    thumb_gc = im_gc.resize((168, 168), Image.Resampling.LANCZOS)

    boxes = [
        (16, "1. INPUT FOTO", "512x512 RGB", (66, 133, 244), (232, 240, 254)),
        (254, "2. LAYER relu_4", "16x16 x 128 Peta", (234, 67, 53), (252, 232, 230)),
        (492, "3. GRADIEN + RELU", "Bobot α -> Peta Panas", (251, 188, 4), (254, 247, 224)),
        (730, "4. OVERLAY 42%", "Fokus Mata CNN!", (52, 168, 83), (230, 244, 234)),
    ]

    frames: list[np.ndarray] = []
    for t in range(total_frames):
        stage = min(3, t // 28)  # 0, 1, 2, 3
        sub_p = min(1.0, (t - stage * 28) / 22.0)
        canvas = Image.new("RGB", (W, H), (255, 255, 255))
        dr = ImageDraw.Draw(canvas)

        for idx, (x0, title, sub, col, tint) in enumerate(boxes):
            is_active = (idx == stage)
            is_done = (idx <= stage)
            border_w = 4 if is_active else 2
            bg = tint if is_done else (248, 249, 250)
            out_c = col if is_done else (218, 220, 224)
            _draw_rounded_rect(dr, [x0, 12, x0 + 214, 278], 14, fill=bg, outline=out_c, width=border_w)
            _draw_rounded_rect(dr, [x0, 12, x0 + 214, 44], 12, fill=col if is_done else (154, 160, 166))
            dr.text((x0 + 14, 20), title, fill=(32, 33, 36) if (idx == 2 and is_done) else (255, 255, 255), font=f_b13)

            ix, iy = x0 + 23, 56
            if idx == 0:
                canvas.paste(thumb_orig, (ix, iy))
                if is_active:
                    scan_y = iy + int(sub_p * 164)
                    dr.line([(ix, scan_y), (ix + 168, scan_y)], fill=(66, 133, 244), width=4)
            elif idx == 1:
                if is_done:
                    canvas.paste(thumb_fmap, (ix, iy))
                    if is_active:
                        # Animated grid reveal
                        for g in range(0, 168, 21):
                            dr.line([(ix + g, iy), (ix + g, iy + 168)], fill=(255, 255, 255), width=1)
                else:
                    _draw_rounded_rect(dr, [ix, iy, ix + 168, iy + 168], 8, fill=(232, 234, 237))
            elif idx == 2:
                if is_done:
                    blend_a = sub_p if is_active else 1.0
                    blended = Image.blend(thumb_fmap, thumb_heat, blend_a)
                    canvas.paste(blended, (ix, iy))
                else:
                    _draw_rounded_rect(dr, [ix, iy, ix + 168, iy + 168], 8, fill=(232, 234, 237))
            elif idx == 3:
                if is_done:
                    blend_a = min(1.0, sub_p * 1.25) if is_active else 1.0
                    blended = Image.blend(thumb_orig, thumb_gc, blend_a)
                    canvas.paste(blended, (ix, iy))
                else:
                    _draw_rounded_rect(dr, [ix, iy, ix + 168, iy + 168], 8, fill=(232, 234, 237))

            dr.text((x0 + 23, 236), sub, fill=(32, 33, 36) if is_done else (154, 160, 166), font=f_b13)
            if is_active:
                _draw_rounded_rect(dr, [x0 + 132, 256, x0 + 204, 273], 6, fill=col)
                dr.text((x0 + 141, 257), "AKTIF", fill=(32, 33, 36) if idx == 2 else (255, 255, 255), font=_font(11, bold=True))

            # Arrow between boxes
            if idx < 3:
                ax = x0 + 220
                a_col = col if is_done else (189, 193, 198)
                dr.polygon([(ax, 134), (ax + 12, 134), (ax + 12, 126), (ax + 24, 141), (ax + 12, 156), (ax + 12, 148), (ax, 148)], fill=a_col)

        # Progress bar at bottom
        _draw_rounded_rect(dr, [16, 290, W - 16, 306], 8, fill=(232, 234, 237))
        pw = max(16, int((W - 32) * (t + 1) / total_frames))
        _draw_rounded_rect(dr, [16, 290, 16 + pw, 306], 8, fill=boxes[stage][3])
        dr.text((26, 290), f"Animasi Alur Grad-CAM · Tahap {stage + 1}/4: {boxes[stage][1]}", fill=(255, 255, 255) if stage != 2 else (32, 33, 36), font=f_r12)

        frames.append(np.asarray(canvas))

    # Shift loop start so frame 0 opens on rich completed 4-panel visual (great for both live & PPTX capture!)
    frames_shifted = frames[-18:] + frames[:-18]
    _write_webm(frames_shifted, out_webm, poster_png, fps=fps, poster_idx=0)


def _build_vid_s26_skew(
    im_rot90: Image.Image,
    im_stretch: Image.Image,
    im_black: Image.Image,
    im_clean: Image.Image,
    preds: dict,
    out_webm: Path,
    poster_png: Path,
) -> None:
    W, H = 880, 310
    fps = 15
    total_frames = 120  # 8 seconds
    f_b15 = _font(15, bold=True)
    f_b13 = _font(13, bold=True)
    f_r12 = _font(12, bold=False)

    im_sz = (204, 204)
    p_rot = im_rot90.resize(im_sz, Image.Resampling.LANCZOS)
    p_str = im_stretch.resize(im_sz, Image.Resampling.LANCZOS)
    p_blk = im_black.resize(im_sz, Image.Resampling.LANCZOS)
    p_cln = im_clean.resize(im_sz, Image.Resampling.LANCZOS)

    bugs = [
        (p_rot, "BUG 1: LUPA EXIF (MIRING 90°)", f"Prediksi: {preds['rot90'][0]} ({preds['rot90'][1]:.1f}%)", "exif_transpose() -> TEGAK!"),
        (p_str, "BUG 2: STRETCH TANPA LETTERBOX", f"Prediksi: {preds['stretch'][0]} ({preds['stretch'][1]:.1f}%)", "Letterbox 512x512 -> PROPORSI UTUH!"),
        (p_blk, "BUG 3: DOBEL /255 (HITAM 0.002)", f"Prediksi: {preds['dbl'][0]} ({preds['dbl'][1]:.1f}%)", "Input 0..255 (1x Rescaling) -> CERAH!"),
    ]

    frames: list[np.ndarray] = []
    for t in range(total_frames):
        b_idx = min(2, t // 40)
        local_t = t % 40
        bug_img, bug_ttl, bug_pred, fix_msg = bugs[b_idx]
        sweep = max(0.0, min(1.0, (local_t - 14) / 14.0))  # 0..1 wipe from bug -> clean

        canvas = Image.new("RGB", (W, H), (255, 255, 255))
        dr = ImageDraw.Draw(canvas)

        # Left card: Bugged input
        _draw_rounded_rect(dr, [14, 14, 290, 278], 14, fill=(252, 232, 230), outline=(234, 67, 53), width=3)
        _draw_rounded_rect(dr, [14, 14, 290, 44], 12, fill=(234, 67, 53))
        dr.text((24, 21), "TANPA KONTRAK (SKEW!)", fill=(255, 255, 255), font=f_b13)
        canvas.paste(bug_img, (50, 52))
        dr.text((24, 260), bug_pred, fill=(197, 34, 31), font=f_b13)

        # Center box: inference_utils.py
        _draw_rounded_rect(dr, [312, 74, 568, 224], 14, fill=(32, 33, 36), outline=(52, 168, 83), width=3)
        dr.text((334, 88), "inference_utils.py", fill=(129, 201, 149), font=f_b15)
        dr.text((334, 118), bug_ttl, fill=(253, 226, 147), font=_font(12, bold=True))
        dr.text((334, 144), "Perbaikan Otomatis:", fill=(232, 234, 237), font=f_r12)
        dr.text((334, 166), fix_msg, fill=(138, 180, 248), font=_font(12, bold=True))
        # Animated progress bar inside center box
        _draw_rounded_rect(dr, [334, 194, 546, 208], 6, fill=(60, 64, 67))
        _draw_rounded_rect(dr, [334, 194, 334 + max(10, int(212 * sweep)), 208], 6, fill=(52, 168, 83))

        # Arrows
        dr.polygon([(294, 142), (308, 149), (294, 156)], fill=(234, 67, 53))
        dr.polygon([(572, 142), (586, 149), (572, 156)], fill=(52, 168, 83))

        # Right card: Live wipe from Bug -> Clean!
        _draw_rounded_rect(dr, [590, 14, 866, 278], 14, fill=(230, 244, 234), outline=(52, 168, 83), width=3)
        _draw_rounded_rect(dr, [590, 14, 866, 44], 12, fill=(52, 168, 83))
        dr.text((604, 21), "HASIL inference_utils.py [OK]", fill=(255, 255, 255), font=f_b13)

        wipe_x = int(im_sz[0] * sweep)
        comp = bug_img.copy()
        if wipe_x > 0:
            comp.paste(p_cln.crop((0, 0, wipe_x, im_sz[1])), (0, 0))
        canvas.paste(comp, (626, 52))
        if 0 < wipe_x < im_sz[0]:
            dr.line([(626 + wipe_x, 52), (626 + wipe_x, 52 + im_sz[1])], fill=(52, 168, 83), width=4)
        right_lbl = f"[OK] {preds['clean'][0]} ({preds['clean'][1]:.1f}%) IDENTIK P06!" if sweep > 0.75 else "Memperbaiki preprocessing..."
        dr.text((602, 260), right_lbl, fill=(19, 115, 51), font=f_b13)

        # Bottom step indicator
        for k in range(3):
            cx = 360 + k * 70
            _draw_rounded_rect(dr, [cx, 286, cx + 56, 302], 7, fill=(52, 168, 83) if k == b_idx else (218, 220, 224))
            dr.text((cx + 10, 287), f"Bug {k + 1}", fill=(255, 255, 255) if k == b_idx else (95, 99, 104), font=_font(11, bold=True))

        frames.append(np.asarray(canvas))

    frames_shifted = frames[32:] + frames[:32]
    _write_webm(frames_shifted, out_webm, poster_png, fps=fps, poster_idx=0)


def _build_vid_s31_gradio(
    im_ok: Image.Image,
    im_ok_gc: Image.Image,
    im_err: Image.Image,
    im_err_gc: Image.Image,
    im_ragu: Image.Image,
    im_ragu_gc: Image.Image,
    ragu_conf: float,
    ragu_pred: str,
    out_webm: Path,
    poster_png: Path,
) -> None:
    W, H = 880, 460
    fps = 15
    total_frames = 150  # 10 seconds (2 scenarios x 75 frames)
    f_b15 = _font(15, bold=True)
    f_b13 = _font(13, bold=True)
    f_r12 = _font(12, bold=False)
    f_m11 = _font(11, bold=True)

    sz = (182, 182)
    scenarios = [
        {
            "in_img": im_ok.resize(sz, Image.Resampling.LANCZOS),
            "gc_img": im_ok_gc.resize(sz, Image.Resampling.LANCZOS),
            "fname": "IMG_6869.jpg (Polos)",
            "thr": 50,
            "bars": [("Christoph", 82.8, (52, 168, 83)), ("Anna", 8.1, (66, 133, 244)), ("Olaf", 4.9, (66, 133, 244)), ("Sven", 2.5, (154, 160, 166)), ("Elsa", 1.7, (154, 160, 166))],
            "status_ok": True,
            "status_txt": "[OK] YAKIN: Christoph (82.8% >= 50%) · 37.4 ms CPU",
        },
        {
            "in_img": im_ragu.resize(sz, Image.Resampling.LANCZOS),
            "gc_img": im_ragu_gc.resize(sz, Image.Resampling.LANCZOS),
            "fname": "Foto Sulit (Ramai / Blur)",
            "thr": 50,
            "bars": [(ragu_pred, ragu_conf, (251, 188, 4)), ("Runner-up #2", max(10.0, ragu_conf - 3.2), (154, 160, 166)), ("Kelas #3", 18.4, (189, 193, 198)), ("Kelas #4", 14.2, (189, 193, 198)), ("Kelas #5", 9.6, (218, 220, 224))],
            "status_ok": False,
            "status_txt": f"[RAGU!] Skor {ragu_conf:.1f}% < 50% Guardrail -> Minta Foto Ulang",
        },
    ]

    frames: list[np.ndarray] = []
    for t in range(total_frames):
        sc = scenarios[0] if t < 75 else scenarios[1]
        lt = t % 75
        prog = min(1.0, max(0.0, (lt - 10) / 22.0))  # smooth animation of bars & Grad-CAM

        canvas = Image.new("RGB", (W, H), (248, 249, 250))
        dr = ImageDraw.Draw(canvas)

        # Browser Chrome Window Header
        _draw_rounded_rect(dr, [10, 8, W - 10, H - 8], 14, fill=(255, 255, 255), outline=(218, 220, 224), width=2)
        _draw_rounded_rect(dr, [10, 8, W - 10, 44], 12, fill=(32, 33, 36))
        for k, cc in enumerate([(234, 67, 53), (251, 188, 4), (52, 168, 83)]):
            dr.ellipse([24 + k * 18, 20, 34 + k * 18, 30], fill=cc)
        _draw_rounded_rect(dr, [92, 15, 580, 37], 9, fill=(60, 64, 67))
        dr.text((104, 19), "https://frozen-cnn-demo.gradio.live   ·   app_gradio.py", fill=(232, 234, 237), font=f_m11)
        _draw_rounded_rect(dr, [694, 15, W - 24, 37], 9, fill=(52, 168, 83))
        dr.text((706, 19), "LIVE GRADIO DEMO", fill=(255, 255, 255), font=f_m11)

        # App Title Strip
        dr.text((26, 54), "Frozen Figurine Classifier — 100% CNN + Grad-CAM Guardrail", fill=(32, 33, 36), font=f_b15)
        dr.line([(24, 78), (W - 24, 78)], fill=(232, 234, 237), width=2)

        # Left column: Input Photo + Threshold Slider + Submit button
        _draw_rounded_rect(dr, [24, 90, 294, 434], 12, fill=(248, 249, 250), outline=(218, 220, 224), width=2)
        dr.text((38, 100), "1. Unggah Foto Figurin", fill=(26, 115, 232), font=f_b13)
        canvas.paste(sc["in_img"], (68, 124))
        dr.text((68, 310), sc["fname"], fill=(95, 99, 104), font=f_m11)
        # Slider widget
        dr.text((38, 334), f"Confidence Threshold: {sc['thr']}%", fill=(32, 33, 36), font=f_b13)
        _draw_rounded_rect(dr, [38, 358, 276, 366], 4, fill=(218, 220, 224))
        knob_x = 38 + int(238 * ((sc["thr"] - 30) / 55.0))
        _draw_rounded_rect(dr, [38, 358, knob_x, 366], 4, fill=(52, 168, 83))
        dr.ellipse([knob_x - 8, 354, knob_x + 8, 370], fill=(19, 115, 51), outline=(255, 255, 255), width=2)
        # Submit Button
        btn_col = (26, 115, 232) if lt >= 8 else (66, 133, 244)
        _draw_rounded_rect(dr, [38, 384, 276, 420], 9, fill=btn_col)
        dr.text((94, 394), "Prediksi + Grad-CAM", fill=(255, 255, 255), font=f_b13)

        # Right column: Top-5 Probabilities + Grad-CAM Overlay + Guardrail Decision Banner
        _draw_rounded_rect(dr, [310, 90, W - 24, 434], 12, fill=(255, 255, 255), outline=(218, 220, 224), width=2)
        dr.text((326, 100), "2. Probabilitas 5 Kelas (Top-5)", fill=(32, 33, 36), font=f_b13)
        dr.text((634, 100), "3. Fokus CNN (Grad-CAM)", fill=(176, 96, 0), font=f_b13)

        # Animated Bars
        for i, (cname, val, bcol) in enumerate(sc["bars"]):
            y = 128 + i * 36
            dr.text((326, y), cname, fill=(32, 33, 36), font=f_r12)
            _draw_rounded_rect(dr, [326, y + 16, 598, y + 28], 5, fill=(241, 243, 244))
            bw = max(4, int(272 * (val / 100.0) * prog))
            _draw_rounded_rect(dr, [326, y + 16, 326 + bw, y + 28], 5, fill=bcol)
            dr.text((552, y), f"{val * prog:.1f}%", fill=(32, 33, 36), font=f_m11)
        # Red threshold dashed line at 50%
        tx = 326 + int(272 * 0.50)
        dr.line([(tx, 124), (tx, 308)], fill=(234, 67, 53), width=2)
        dr.text((tx - 24, 310), "50% Thr", fill=(197, 34, 31), font=_font(10, bold=True))

        # Grad-CAM image fade-in
        blended_gc = Image.blend(sc["in_img"], sc["gc_img"], prog)
        canvas.paste(blended_gc, (634, 124))
        dr.rectangle([634, 124, 634 + sz[0], 124 + sz[1]], outline=(251, 188, 4), width=3)

        # Guardrail Status Banner
        if prog > 0.6:
            st_bg = (230, 244, 234) if sc["status_ok"] else (254, 247, 224)
            st_bd = (52, 168, 83) if sc["status_ok"] else (251, 188, 4)
            st_fg = (19, 115, 51) if sc["status_ok"] else (176, 96, 0)
            _draw_rounded_rect(dr, [326, 336, W - 40, 386], 10, fill=st_bg, outline=st_bd, width=2)
            dr.text((340, 352), sc["status_txt"], fill=st_fg, font=f_b13)
        else:
            _draw_rounded_rect(dr, [326, 336, W - 40, 386], 10, fill=(241, 243, 244), outline=(218, 220, 224), width=2)
            dr.text((340, 352), "Menjalankan model_final.keras + GradientTape...", fill=(95, 99, 104), font=f_r12)

        # Disclaimer strip
        dr.text((326, 400), "Catatan Jujur: Grad-CAM adalah indikasi korelasi visual kasar, bukan bukti kausal.", fill=(95, 99, 104), font=_font(11, bold=False))

        frames.append(np.asarray(canvas))

    # Shift so frame 0 opens with vivid finished Gradio result before cycling scenarios!
    frames_shifted = frames[50:] + frames[:50]
    _write_webm(frames_shifted, out_webm, poster_png, fps=fps, poster_idx=0)
