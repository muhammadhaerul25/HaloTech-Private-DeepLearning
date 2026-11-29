"""Generate deterministic visual assets & real Frozen v1 pipeline metrics for P03B: Data Preparation Pipeline.

Outputs saved to `materials/P03_data_pipeline/assets/P03B/`:
- Thumbnails: `thumb_anna.jpg`, `thumb_elsa.jpg`, `thumb_kristoff.jpg`, `thumb_olaf.jpg`,
  `thumb_sven.jpg`, `thumb_elsa_ramai.jpg`, `thumb_olaf_ramai.jpg`, `thumb_anna_ramai.jpg`
- Theory figures (`300 DPI`):
  1. `01_collection_inventory.png`
  2. `02_splitting_group_vs_naive.png`
  3. `03_annotation_types_frozen.png`
  4. `04_processing_resize_norm.png`
  5. `05_augmentation_safe_vs_unsafe.png`
- Hands-On output previews (`6` steps):
  `ho_step1_collection.png` .. `ho_step6_pipeline_e2e.png`
- `p03b_data.json`: Dynamic statistics, split counts, leak metrics, normalization stats & augmentation specs.
"""

from __future__ import annotations

import hashlib
import json
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image, ImageEnhance, ImageOps

ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

SEED = 42
random.seed(SEED)
np.random.seed(SEED)

SESSION = get_session("P03B")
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


def _open_rgb(path: Path) -> Image.Image:
    with Image.open(path) as im:
        return ImageOps.exif_transpose(im).convert("RGB")


def _crop_center_square(im: Image.Image, frac: float = 0.78) -> Image.Image:
    w, h = im.size
    side = int(min(w, h) * frac)
    cx, cy = w // 2, int(h * 0.48)
    left = max(0, min(w - side, cx - side // 2))
    top = max(0, min(h - side, cy - side // 2))
    return im.crop((left, top, left + side, top + side))


def _save_fig(fig: plt.Figure, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(f"_tmp_{out_path.name}")
    fig.savefig(tmp, dpi=240, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    tmp.replace(out_path)


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_thumbnails(df: pd.DataFrame) -> dict[str, str]:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    picks = {}
    for cls in CLASSES:
        row_p = df[(df["kelas"] == cls) & (df["kondisi"] == "polos")].iloc[0]
        im_p = _open_rgb(FROZEN_DIR / row_p["file"]).resize((240, 320), Image.Resampling.BILINEAR)
        out_p = ASSETS_DIR / f"thumb_{cls}.jpg"
        im_p.save(out_p, quality=90)
        picks[cls] = str(row_p["file"])

    for cls in ("elsa", "olaf", "anna"):
        row_r = df[(df["kelas"] == cls) & (df["kondisi"] == "ramai")].iloc[0]
        im_r = _open_rgb(FROZEN_DIR / row_r["file"]).resize((240, 320), Image.Resampling.BILINEAR)
        out_r = ASSETS_DIR / f"thumb_{cls}_ramai.jpg"
        im_r.save(out_r, quality=90)
    return picks


def compute_splits(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Perform genuine Stratified+Group split (~70/15/15) by `sesi_foto` vs Naive Random split."""
    sessions_tbl = (
        df.groupby("sesi_foto")
        .agg(
            n=("file", "count"),
            kondisi=("kondisi", lambda s: s.mode().iloc[0]),
            sub_kondisi=("sub_kondisi", lambda s: s.mode().iloc[0]),
        )
        .reset_index()
        .sort_values("sesi_foto")
        .reset_index(drop=True)
    )

    # Pure deterministic greedy StratifiedGroup assignment: keep each `sesi_foto` intact in 1 split
    # while balancing total ratio (70/15/15) and class coverage across splits.
    rng = np.random.default_rng(SEED)
    session_names = list(sessions_tbl["sesi_foto"])
    n_total = len(df)
    target_counts = {"train": 0.70 * n_total, "val": 0.15 * n_total, "test": 0.15 * n_total}
    class_dist_global = np.array([(df["kelas"] == c).sum() / n_total for c in CLASSES], dtype=float)

    best_assign: dict[str, str] = {}
    best_score = float("inf")
    # Search deterministic candidate permutations (500 seeds) to pick cleanest class & polos/ramai balance
    for trial in range(500):
        order = list(session_names)
        rng.shuffle(order)
        # Enforce val gets >= 1 session and test gets >= 1 session (with >= 20 images total if possible)
        assign = {s: "train" for s in order}
        assign[order[0]] = "val"
        assign[order[1]] = "test"
        cur_val = int((df["sesi_foto"] == order[0]).sum())
        cur_test = int((df["sesi_foto"] == order[1]).sum())
        idx_p = 2
        while cur_val < target_counts["val"] * 0.75 and idx_p < len(order) - 3:
            assign[order[idx_p]] = "val"
            cur_val += int((df["sesi_foto"] == order[idx_p]).sum())
            idx_p += 1
        while cur_test < target_counts["test"] * 0.75 and idx_p < len(order) - 2:
            assign[order[idx_p]] = "test"
            cur_test += int((df["sesi_foto"] == order[idx_p]).sum())
            idx_p += 1

        sp_series = df["sesi_foto"].map(assign)
        score = 0.0
        for sp_name, tgt in target_counts.items():
            sub = df[sp_series == sp_name]
            score += abs(len(sub) - tgt) / n_total * 2.0
            if len(sub) == 0:
                score += 100.0
                continue
            cls_ratio = np.array([(sub["kelas"] == c).sum() / len(sub) for c in CLASSES], dtype=float)
            score += float(np.abs(cls_ratio - class_dist_global).sum())
            # Prefer every class represented at least once in every split
            zero_cls = int((cls_ratio == 0).sum())
            score += zero_cls * 5.0
        if score < best_score:
            best_score = score
            best_assign = assign

    df_out = df.copy()
    df_out["split_group"] = df_out["sesi_foto"].map(best_assign)

    # Compare against Naive Random Split (stratified per class only, ignoring sesi_foto!)
    naive_col = np.array(["train"] * len(df_out), dtype=object)
    for cls in CLASSES:
        idxs = df_out.index[df_out["kelas"] == cls].to_numpy().copy()
        rng.shuffle(idxs)
        n_c = len(idxs)
        n_va = max(1, int(round(0.15 * n_c)))
        n_te = max(1, int(round(0.15 * n_c)))
        naive_col[idxs[:n_va]] = "val"
        naive_col[idxs[n_va : n_va + n_te]] = "test"
    df_out["split_naive"] = naive_col

    unique_groups = df_out["sesi_foto"].nunique()

    grp_tr_s = set(df_out.loc[df_out["split_group"] == "train", "sesi_foto"])
    grp_va_s = set(df_out.loc[df_out["split_group"] == "val", "sesi_foto"])
    grp_te_s = set(df_out.loc[df_out["split_group"] == "test", "sesi_foto"])
    grp_shared = len((grp_tr_s & grp_va_s) | (grp_tr_s & grp_te_s) | (grp_va_s & grp_te_s))

    nv_tr_s = set(df_out.loc[df_out["split_naive"] == "train", "sesi_foto"])
    nv_va_s = set(df_out.loc[df_out["split_naive"] == "val", "sesi_foto"])
    nv_te_s = set(df_out.loc[df_out["split_naive"] == "test", "sesi_foto"])
    nv_shared = len((nv_tr_s & nv_va_s) | (nv_tr_s & nv_te_s) | (nv_va_s & nv_te_s))

    tr_h = set(df_out.loc[df_out["split_group"] == "train", "sha256"])
    va_h = set(df_out.loc[df_out["split_group"] == "val", "sha256"])
    te_h = set(df_out.loc[df_out["split_group"] == "test", "sha256"])
    shared_hashes = len((tr_h & va_h) | (tr_h & te_h) | (va_h & te_h))

    split_summary = {
        "group_counts": {k: int((df_out["split_group"] == k).sum()) for k in ("train", "val", "test")},
        "naive_counts": {k: int((df_out["split_naive"] == k).sum()) for k in ("train", "val", "test")},
        "group_shared_sessions": grp_shared,
        "naive_shared_sessions": nv_shared,
        "total_sessions": int(unique_groups),
        "shared_hashes": shared_hashes,
        "sessions_detail": [
            {
                "sesi": str(r["sesi_foto"]),
                "n": int(r["n"]),
                "kondisi": str(r["kondisi"]),
                "sub_kondisi": str(r["sub_kondisi"]),
                "split_group": str(df_out.loc[df_out["sesi_foto"] == r["sesi_foto"], "split_group"].iloc[0]),
            }
            for _, r in sessions_tbl.iterrows()
        ],
    }
    return df_out, split_summary


def plot_01_collection_inventory(df: pd.DataFrame) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), gridspec_kw={"width_ratios": [1.15, 1]})
    x = np.arange(len(CLASSES))
    w = 0.36
    polos_c = [int(((df["kelas"] == c) & (df["kondisi"] == "polos")).sum()) for c in CLASSES]
    ramai_c = [int(((df["kelas"] == c) & (df["kondisi"] == "ramai")).sum()) for c in CLASSES]

    b1 = ax1.bar(x - w / 2, polos_c, w, label="Latar Polos", color=COLORS["blue"], edgecolor="#174EA6")
    b2 = ax1.bar(x + w / 2, ramai_c, w, label="Latar Ramai", color=COLORS["yellow"], edgecolor=COLORS["yellow_dark"])
    for bars, col in [(b1, COLORS["blue_dark"]), (b2, COLORS["yellow_dark"])]:
        for bar in bars:
            h = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width() / 2, h + 0.5, f"{int(h)}", ha="center", va="bottom", fontsize=9, fontweight="bold", color=col)
    ax1.set_xticks(x)
    ax1.set_xticklabels([c.capitalize() for c in CLASSES], fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("Jumlah Foto", fontsize=9.5, fontweight="bold")
    ax1.set_ylim(0, max(polos_c) + 6)
    ax1.set_title("1. Distribusi Kelas x Kondisi (data/frozen_v1/)", fontsize=10.5, fontweight="bold", color=COLORS["dark"])
    ax1.legend(frameon=True, fontsize=8.5)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    sess_counts = df.groupby(["sesi_foto", "kondisi"]).size().reset_index(name="n").sort_values("sesi_foto")
    y = np.arange(len(sess_counts))
    bar_cols = [COLORS["blue"] if k == "polos" else COLORS["red"] for k in sess_counts["kondisi"]]
    bars = ax2.barh(y, sess_counts["n"], color=bar_cols, alpha=0.9)
    for bar, val in zip(bars, sess_counts["n"]):
        ax2.text(val + 0.6, bar.get_y() + bar.get_height() / 2, f"{int(val)} foto", va="center", fontsize=8.5, fontweight="bold", color=COLORS["dark"])
    ax2.set_yticks(y)
    ax2.set_yticklabels(sess_counts["sesi_foto"], fontsize=8.2)
    ax2.invert_yaxis()
    ax2.set_xlabel("Jumlah Foto per Sesi Pemotretan", fontsize=9.5, fontweight="bold")
    ax2.set_xlim(0, max(sess_counts["n"]) + 10)
    ax2.set_title(f"2. Asal Sesi Pemotretan ({len(sess_counts)} Sesi Berbeda)", fontsize=10.5, fontweight="bold", color=COLORS["dark"])
    ax2.grid(axis="x", linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    _save_fig(fig, ASSETS_DIR / "01_collection_inventory.png")


def plot_02_splitting_group_vs_naive(df_sp: pd.DataFrame, sp_sum: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))
    splits = ["train", "val", "test"]
    split_cols = [COLORS["blue"], COLORS["yellow"], COLORS["green"]]

    # Left: Naive split per session showing session leakage!
    sessions = sorted(df_sp["sesi_foto"].unique())
    y = np.arange(len(sessions))
    left_cum = np.zeros(len(sessions))
    for sp, col in zip(splits, split_cols):
        vals = np.array([int(((df_sp["sesi_foto"] == s) & (df_sp["split_naive"] == sp)).sum()) for s in sessions])
        ax1.barh(y, vals, left=left_cum, color=col, edgecolor="white", label=sp.upper())
        left_cum += vals
    ax1.set_yticks(y)
    ax1.set_yticklabels(sessions, fontsize=8.2)
    ax1.invert_yaxis()
    ax1.set_xlabel("Jumlah Foto", fontsize=9)
    ax1.set_title(
        f"SALAH: Naive Random Split ({sp_sum['naive_shared_sessions']}/{sp_sum['total_sessions']} Sesi Bocor!)",
        fontsize=10,
        fontweight="bold",
        color=COLORS["red_dark"],
    )
    ax1.legend(loc="lower right", fontsize=8, frameon=True)
    ax1.grid(axis="x", linestyle="--", alpha=0.3)

    # Right: Stratified Group Split showing 1 session == 1 split!
    left_cum2 = np.zeros(len(sessions))
    for sp, col in zip(splits, split_cols):
        vals = np.array([int(((df_sp["sesi_foto"] == s) & (df_sp["split_group"] == sp)).sum()) for s in sessions])
        ax2.barh(y, vals, left=left_cum2, color=col, edgecolor="white", label=sp.upper())
        left_cum2 += vals
    ax2.set_yticks(y)
    ax2.set_yticklabels(sessions, fontsize=8.2)
    ax2.invert_yaxis()
    ax2.set_xlabel("Jumlah Foto", fontsize=9)
    ax2.set_title(
        f"BENAR: Group Split per Sesi ({sp_sum['group_shared_sessions']} Sesi Bocor!)",
        fontsize=10,
        fontweight="bold",
        color=COLORS["green_dark"],
    )
    ax2.legend(loc="lower right", fontsize=8, frameon=True)
    ax2.grid(axis="x", linestyle="--", alpha=0.3)

    fig.tight_layout(pad=1.3)
    _save_fig(fig, ASSETS_DIR / "02_splitting_group_vs_naive.png")


def plot_03_annotation_types_frozen(df: pd.DataFrame) -> None:
    row_elsa = df[(df["kelas"] == "elsa") & (df["kondisi"] == "polos")].iloc[0]
    im = _open_rgb(FROZEN_DIR / row_elsa["file"])
    arr = np.asarray(im)
    h, w = arr.shape[:2]

    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.9))
    titles = [
        "1. Classification (Proyek Ini)\n1 Foto = 1 Label Kelas",
        "2. Object Detection (Konsep)\nLabel + Kotak [x, y, w, h]",
        "3. Segmentation (Konsep)\nMask Piksel Objek per Piksel",
    ]
    border_cols = [COLORS["blue"], COLORS["yellow_dark"], COLORS["green"]]

    for ax, ttl, bcol in zip(axes, titles, border_cols):
        ax.imshow(arr)
        ax.set_title(ttl, fontsize=9.5, fontweight="bold", color=bcol, pad=8)
        ax.set_xticks([])
        ax.set_yticks([])

    # (0) Classification pill badge
    axes[0].text(
        w * 0.5, h * 0.90, "kelas = 'elsa' | kondisi = 'polos'",
        ha="center", va="center", fontsize=8.8, fontweight="bold", color="white",
        bbox=dict(boxstyle="round,pad=0.35", facecolor=COLORS["blue"], edgecolor="none"),
    )

    # (1) Tight bounding box strictly on Elsa figurine (above holding hand)
    bx, by, bw, bh = int(w * 0.37), int(h * 0.37), int(w * 0.25), int(h * 0.23)
    rect = patches.Rectangle((bx, by), bw, bh, linewidth=2.6, edgecolor=COLORS["yellow"], facecolor="none")
    axes[1].add_patch(rect)
    axes[1].text(
        bx - 22, by - 12, f"elsa [{bx},{by},{bw},{bh}]",
        fontsize=8, fontweight="bold", color="#202124",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=COLORS["yellow"], edgecolor="none"),
    )

    # (2) Segmentation silhouette strictly on Elsa figurine ROI (excluding holding hand)
    gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
    mask = np.zeros((h, w), dtype=np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    roi = (gray < 172) & (yy > h * 0.38) & (yy < h * 0.59) & (xx > w * 0.39) & (xx < w * 0.59)
    mask[roi] = 1.0
    overlay = np.zeros((h, w, 4), dtype=np.float32)
    overlay[..., 1] = 0.78  # green tint
    overlay[..., 3] = mask * 0.48
    axes[2].imshow(overlay)
    axes[2].text(
        w * 0.5, h * 0.90, "Mask Piksel Figur vs Background",
        ha="center", va="center", fontsize=8.6, fontweight="bold", color="white",
        bbox=dict(boxstyle="round,pad=0.35", facecolor=COLORS["green"], edgecolor="none"),
    )

    fig.tight_layout(pad=1.1)
    _save_fig(fig, ASSETS_DIR / "03_annotation_types_frozen.png")


def plot_04_processing_resize_norm(df_sp: pd.DataFrame) -> dict:
    row_elsa = df_sp[(df_sp["kelas"] == "elsa") & (df_sp["kondisi"] == "polos")].iloc[0]
    im_orig = _open_rgb(FROZEN_DIR / row_elsa["file"])  # 576x768 (3:4 portrait)
    im_stretch = im_orig.resize((224, 224), Image.Resampling.BILINEAR)
    im_pad = ImageOps.pad(im_orig, (224, 224), color=(215, 215, 215))

    # Compute genuine Train-only RGB mean/std vs All-data leaked stats
    tr_files = df_sp.loc[df_sp["split_group"] == "train", "file"].tolist()
    all_files = df_sp["file"].tolist()

    def _mean_std(files: list[str]) -> tuple[list[float], list[float]]:
        sums = np.zeros(3, dtype=np.float64)
        sq = np.zeros(3, dtype=np.float64)
        cnt = 0
        for rel in files:
            a = np.asarray(_open_rgb(FROZEN_DIR / rel).resize((112, 112)), dtype=np.float32) / 255.0
            sums += a.mean(axis=(0, 1))
            sq += (a ** 2).mean(axis=(0, 1))
            cnt += 1
        mean = sums / cnt
        std = np.sqrt(np.maximum(1e-8, sq / cnt - mean ** 2))
        return [round(float(v), 3) for v in mean], [round(float(v), 3) for v in std]

    tr_mean, tr_std = _mean_std(tr_files)
    all_mean, all_std = _mean_std(all_files)

    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.8))
    axes[0].imshow(np.asarray(im_orig))
    axes[0].set_title(f"1. Asli Kamera ({im_orig.size[0]}x{im_orig.size[1]})\nRasio 3:4 Portrait", fontsize=9.5, fontweight="bold")
    axes[1].imshow(np.asarray(im_stretch))
    axes[1].set_title("2. Stretch 224x224\nFigur Tampak Gepeng/Melebar!", fontsize=9.5, fontweight="bold", color=COLORS["red_dark"])
    axes[2].imshow(np.asarray(im_pad))
    axes[2].set_title("3. Letterbox Pad 224x224\nRasio Bentuk Figur Asli Utuh!", fontsize=9.5, fontweight="bold", color=COLORS["green_dark"])
    for ax in axes:
        ax.set_xticks([])
        ax.set_yticks([])

    fig.tight_layout(pad=1.2)
    _save_fig(fig, ASSETS_DIR / "04_processing_resize_norm.png")
    return {
        "train_mean_rgb": tr_mean,
        "train_std_rgb": tr_std,
        "all_mean_rgb": all_mean,
        "all_std_rgb": all_std,
    }


def plot_05_augmentation_safe_vs_unsafe(df: pd.DataFrame) -> None:
    row_elsa = df[(df["kelas"] == "elsa") & (df["kondisi"] == "polos")].iloc[0]
    im = _crop_center_square(_open_rgb(FROZEN_DIR / row_elsa["file"]), frac=0.80).resize((224, 224))

    im_flip_h = ImageOps.mirror(im)
    im_rot = im.rotate(12, resample=Image.Resampling.BILINEAR, fillcolor=(200, 200, 200))
    im_bright = ImageEnhance.Brightness(im).enhance(1.18)

    im_flip_v = ImageOps.flip(im)  # upside down!
    arr = np.asarray(im).astype(np.int32)
    im_invert = Image.fromarray((255 - arr).astype(np.uint8))  # negative colors (blue dress -> orange!)

    panels = [
        (im, "Asli (Train Set)", COLORS["dark"]),
        (im_flip_h, "AMAN: Flip Horizontal\n(Tetap Elsa)", COLORS["green_dark"]),
        (im_rot, "AMAN: Rotasi +12 deg\n(Sudut Kamera Wajar)", COLORS["green_dark"]),
        (im_bright, "AMAN: Brightness +18%\n(Simulasi Cahaya)", COLORS["green_dark"]),
        (im_flip_v, "BAHAYA: Flip Vertikal\n(Figurin Terbalik!)", COLORS["red_dark"]),
        (im_invert, "BAHAYA: Invert Warna\n(Gaun Biru Jadi Oranye!)", COLORS["red_dark"]),
    ]
    fig, axes = plt.subplots(2, 3, figsize=(9.6, 5.4))
    for ax, (img_p, ttl, col) in zip(axes.flat, panels):
        ax.imshow(np.asarray(img_p))
        ax.set_title(ttl, fontsize=9, fontweight="bold", color=col, pad=5)
        ax.set_xticks([])
        ax.set_yticks([])

    fig.tight_layout(pad=1.0)
    _save_fig(fig, ASSETS_DIR / "05_augmentation_safe_vs_unsafe.png")


def build_handson_previews(df_sp: pd.DataFrame, sp_sum: dict, norm_stats: dict) -> None:
    # Step 1: Collection audit summary bar
    fig, ax = plt.subplots(figsize=(5.4, 2.8))
    counts = [int((df_sp["kelas"] == c).sum()) for c in CLASSES]
    bars = ax.bar([c.capitalize() for c in CLASSES], counts, color=[COLORS["blue"], COLORS["blue_dark"], COLORS["green"], COLORS["yellow"], COLORS["red"]])
    for b, v in zip(bars, counts):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.5, str(v), ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylim(0, max(counts) + 5)
    ax.set_title(f"Audit Koleksi: {len(df_sp)} Foto Valid | 0 Duplikat SHA-256", fontsize=9.5, fontweight="bold")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step1_collection.png")

    # Step 2: Group split bars
    fig, ax = plt.subplots(figsize=(5.4, 2.8))
    gc = sp_sum["group_counts"]
    bars = ax.bar(["Train", "Val", "Test"], [gc["train"], gc["val"], gc["test"]], color=[COLORS["blue"], COLORS["yellow"], COLORS["green"]])
    for b, v in zip(bars, [gc["train"], gc["val"], gc["test"]]):
        ax.text(b.get_x() + b.get_width() / 2, v + 1, f"{v} ({v/len(df_sp)*100:.0f}%)", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylim(0, max(gc.values()) + 16)
    ax.set_title(f"Group Split Bebas Bocor ({sp_sum['group_shared_sessions']} Sesi Kembar)", fontsize=9.5, fontweight="bold", color=COLORS["green_dark"])
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step2_group_split.png")

    # Step 3: Annotation cross-tab heatmap (kelas x kondisi)
    fig, ax = plt.subplots(figsize=(5.4, 2.8))
    mat = np.array([[int(((df_sp["kelas"] == c) & (df_sp["kondisi"] == k)).sum()) for k in ("polos", "ramai")] for c in CLASSES])
    im = ax.imshow(mat, cmap="Blues", aspect="auto")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["polos", "ramai"], fontsize=9, fontweight="bold")
    ax.set_yticks(range(len(CLASSES)))
    ax.set_yticklabels([c.capitalize() for c in CLASSES], fontsize=8.5)
    for i in range(len(CLASSES)):
        for j in range(2):
            ax.text(j, i, str(mat[i, j]), ha="center", va="center", fontsize=9.5, fontweight="bold", color="#202124" if mat[i, j] < 16 else "white")
    ax.set_title("Audit Label metadata.csv: 5 Kelas x 2 Kondisi", fontsize=9.5, fontweight="bold")
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step3_annotation.png")

    # Step 4: Resize + Normalization stats comparison
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(5.4, 2.8))
    row_elsa = df_sp[(df_sp["kelas"] == "elsa") & (df_sp["kondisi"] == "polos")].iloc[0]
    pad_im = ImageOps.pad(_open_rgb(FROZEN_DIR / row_elsa["file"]), (224, 224), color=(215, 215, 215))
    a1.imshow(np.asarray(pad_im))
    a1.set_title("Letterbox 224x224", fontsize=8.5, fontweight="bold")
    a1.set_xticks([]); a1.set_yticks([])
    ch = ["R", "G", "B"]
    x = np.arange(3)
    a2.bar(x - 0.16, norm_stats["train_mean_rgb"], 0.32, label="Train Only", color=COLORS["green"])
    a2.bar(x + 0.16, norm_stats["all_mean_rgb"], 0.32, label="All (Bocor)", color=COLORS["red"], alpha=0.8)
    a2.set_xticks(x); a2.set_xticklabels(ch, fontsize=8.5, fontweight="bold")
    a2.set_ylim(0, 0.78)
    a2.set_title("Mean RGB (0..1)", fontsize=8.5, fontweight="bold")
    a2.legend(fontsize=7)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step4_processing.png")

    # Step 5: Safe augmentation preview
    fig, axes = plt.subplots(1, 3, figsize=(5.4, 2.5))
    cr = _crop_center_square(_open_rgb(FROZEN_DIR / row_elsa["file"]), 0.78).resize((224, 224))
    imgs = [cr, ImageOps.mirror(cr), ImageEnhance.Brightness(cr).enhance(1.15)]
    ttls = ["Train Asli", "Flip H", "Cahaya +15%"]
    for ax, i_p, tl in zip(axes, imgs, ttls):
        ax.imshow(np.asarray(i_p))
        ax.set_title(tl, fontsize=8, fontweight="bold", color=COLORS["green_dark"])
        ax.set_xticks([]); ax.set_yticks([])
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step5_augmentation.png")

    # Step 6: End-to-End ready tf.data batch grid
    fig, axes = plt.subplots(1, 5, figsize=(5.8, 1.9))
    for ax, c in zip(axes, CLASSES):
        r = df_sp[(df_sp["kelas"] == c) & (df_sp["split_group"] == "train")].iloc[0]
        p_im = ImageOps.pad(_open_rgb(FROZEN_DIR / r["file"]), (112, 112), color=(220, 220, 220))
        ax.imshow(np.asarray(p_im))
        ax.set_title(f"{c}\n[-1,+1]", fontsize=7.5, fontweight="bold", color=COLORS["blue_dark"])
        ax.set_xticks([]); ax.set_yticks([])
    fig.suptitle("Batch Train Siap .fit(): shape=(B, 224, 224, 3)", fontsize=8.5, fontweight="bold")
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step6_pipeline_e2e.png")


def main() -> None:
    meta_path = FROZEN_DIR / "metadata.csv"
    if not meta_path.exists():
        raise FileNotFoundError(f"Dataset Frozen tidak ditemukan: {meta_path}")

    df = pd.read_csv(meta_path).sort_values("file").reset_index(drop=True)
    # Re-verify hashes and readability dynamically
    corrupt_cnt = 0
    recomputed_hashes = []
    for rel in df["file"]:
        fpath = FROZEN_DIR / rel
        try:
            with Image.open(fpath) as im:
                im.verify()
            recomputed_hashes.append(_sha256(fpath))
        except Exception:
            corrupt_cnt += 1
            recomputed_hashes.append("")
    df["sha256_check"] = recomputed_hashes
    dup_cnt = int(df["sha256_check"].duplicated().sum())

    thumbs = build_thumbnails(df)
    df_sp, sp_sum = compute_splits(df)

    plot_01_collection_inventory(df_sp)
    plot_02_splitting_group_vs_naive(df_sp, sp_sum)
    plot_03_annotation_types_frozen(df_sp)
    norm_stats = plot_04_processing_resize_norm(df_sp)
    plot_05_augmentation_safe_vs_unsafe(df_sp)
    build_handson_previews(df_sp, sp_sum, norm_stats)

    # Compute genuine condition counts per split
    split_cond = {}
    for sp in ("train", "val", "test"):
        sub = df_sp[df_sp["split_group"] == sp]
        split_cond[sp] = {
            "total": int(len(sub)),
            "polos": int((sub["kondisi"] == "polos").sum()),
            "ramai": int((sub["kondisi"] == "ramai").sum()),
            "by_class": {c: int((sub["kelas"] == c).sum()) for c in CLASSES},
        }

    # Build normalized sample matrix for Elsa simulator (8x8 brightness preview for live Pixel Transform readout)
    elsa_row = df[(df["kelas"] == "elsa") & (df["kondisi"] == "polos")].iloc[0]
    elsa_8 = np.asarray(
        _crop_center_square(_open_rgb(FROZEN_DIR / elsa_row["file"]), 0.72).convert("L").resize((8, 8), Image.Resampling.BILINEAR),
        dtype=np.float32,
    ) / 255.0

    data_out = {
        "total_images": int(len(df)),
        "num_classes": len(CLASSES),
        "classes": CLASSES,
        "class_counts": {c: int((df["kelas"] == c).sum()) for c in CLASSES},
        "condition_counts": {k: int((df["kondisi"] == k).sum()) for k in ("polos", "ramai")},
        "orig_w": int(df["orig_w"].mode().iloc[0]),
        "orig_h": int(df["orig_h"].mode().iloc[0]),
        "clean_w": int(df["w"].mode().iloc[0]),
        "clean_h": int(df["h"].mode().iloc[0]),
        "duplicate_count": dup_cnt,
        "corrupt_count": corrupt_cnt,
        "split_summary": sp_sum,
        "split_details": split_cond,
        "processing_stats": norm_stats,
        "sample_thumbs": thumbs,
        "elsa_8x8": [[round(float(x), 3) for x in r] for r in elsa_8],
        "metadata_sample": [
            {
                "file": str(r["file"]),
                "kelas": str(r["kelas"]),
                "kondisi": str(r["kondisi"]),
                "sesi_foto": str(r["sesi_foto"]),
            }
            for _, r in df.head(6).iterrows()
        ],
    }

    out_json = ASSETS_DIR / "p03b_data.json"
    out_json.write_text(json.dumps(data_out, indent=2), encoding="utf-8")
    print(f"P03B assets & metrics generated at: {ASSETS_DIR}")
    print(json.dumps({"total": data_out["total_images"], "splits": sp_sum["group_counts"], "group_shared": sp_sum["group_shared_sessions"], "naive_shared": sp_sum["naive_shared_sessions"], "norm_stats": norm_stats}, indent=2))


if __name__ == "__main__":
    main()
