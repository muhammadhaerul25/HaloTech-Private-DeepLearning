"""Generate real Dataset Frozen Final assets & Half-Project pipeline artifacts for P06:
Half-Project: Dataset Preparation (Ready to Train).

7-Stage End-to-End Pipeline (SEED = 42, dynamic read from `data/frozen_v1/`):
1. Collection      : Scan disk, EXIF check, corrupt check, SHA-256 duplicate audit.
2. Annotation      : Validate `metadata.csv` schema, `kelas -> label_id (0..4)`, quarantine log (`IMG_7030.HEIC`).
3. Data Splitting  : Stratified Group Split by `sesi_foto` (`overlap_sesi=0`, `overlap_hash=0`) + compare vs naive Random Split.
4. Data Analytics  : Train-only EDA (class x condition balance, brightness, contrast, Canny edge density Polos vs Ramai).
5. Data Processing : EXIF transpose, Stretch vs Letterbox `224x224`, uint8 -> float32 `[0, 1]`, Train-only RGB mean/std.
6. Data Augmentation: Safe Train-only Keras augmentation pipeline (Flip, Rotate, Zoom, Contrast, Brightness); 0% on Val/Test.
7. Ready to Train  : Physical export `split/train|val|test/<kelas>/` + `split_log.csv` + `ready_to_train.json` + verified `tf.data` batch.
"""

from __future__ import annotations

import hashlib
import json
import os
import random
import shutil
import sys
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

SEED = 42
IMG_SIZE = 224
BATCH_SIZE = 16
PAD_COLOR = (215, 215, 215)

random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)

SESSION = get_session("P06")
FROZEN_DIR = SESSION.data_dir / "frozen_v1"
SPLIT_DIR = SESSION.course_dir / "split"
ASSETS_DIR = SESSION.assets_dir
RESULTS_DIR = SESSION.results_dir

CLASSES = ["anna", "christoph", "elsa", "olaf", "sven"]
CLS_LABELS = ["Anna", "Christoph", "Elsa", "Olaf", "Sven"]

COLORS = {
    "blue": "#4285F4",
    "blue_dark": "#1A73E8",
    "red": "#EA4335",
    "red_dark": "#C5221F",
    "yellow": "#FBBC04",
    "yellow_dark": "#B06000",
    "green": "#34A853",
    "green_dark": "#137333",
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


def _save_fig(fig: plt.Figure, out_path: Path, dpi: int = 210) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(f"_tmp_{out_path.name}")
    fig.savefig(tmp, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    tmp.replace(out_path)


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _center_crop_square(im: Image.Image, crop_frac: float = 0.74) -> Image.Image:
    w, h = im.size
    side = int(min(w, h) * crop_frac)
    cx, cy = w // 2, int(h * 0.48)
    left = max(0, min(w - side, cx - side // 2))
    top = max(0, min(h - side, cy - side // 2))
    return im.crop((left, top, left + side, top + side))


def _save_square_thumb(rel_file: str, out_name: str, size: int = 200) -> str:
    with Image.open(FROZEN_DIR / rel_file) as im:
        sq = _center_crop_square(ImageOps.exif_transpose(im).convert("RGB")).resize(
            (size, size), Image.Resampling.LANCZOS
        )
        sq.save(ASSETS_DIR / out_name, quality=90)
    return f"assets/P06/{out_name}"


def _edge_map_rgb(pil_img: Image.Image) -> Image.Image:
    """Compute crisp high-contrast edge map visualization (OpenCV Canny if available, else Sobel/PIL)."""
    arr_gray = np.asarray(pil_img.convert("L"), dtype=np.uint8)
    try:
        import cv2  # type: ignore

        edges = cv2.Canny(arr_gray, 80, 160)
    except Exception:
        edges = np.asarray(pil_img.convert("L").filter(ImageFilter.FIND_EDGES), dtype=np.uint8)
        edges = np.where(edges > 38, 255, 0).astype(np.uint8)
    # Render dark navy background with bright cyan/yellow edges for high slide legibility
    vis = np.zeros((edges.shape[0], edges.shape[1], 3), dtype=np.uint8)
    vis[:, :] = (24, 30, 44)
    mask = edges > 0
    vis[mask] = (251, 188, 4)  # Google Yellow edges on dark background
    return Image.fromarray(vis, mode="RGB")


def _stratified_group_split(df: pd.DataFrame) -> pd.DataFrame:
    """Exact deterministic Stratified Group Split by sesi_foto (SEED = 42, synced with P05)."""
    df_sp = df.copy()
    sesi_list = sorted(df_sp["sesi_foto"].unique())
    n_tot = len(df_sp)
    rng = np.random.default_rng(SEED)
    g_dist = np.array([(df_sp["kelas"] == c).sum() / n_tot for c in CLASSES], dtype=float)
    g_pol = float((df_sp["kondisi"] == "polos").mean())
    sesi_p = [s for s in sesi_list if (df_sp.loc[df_sp["sesi_foto"] == s, "kondisi"] == "polos").any()]
    sesi_r = [s for s in sesi_list if (df_sp.loc[df_sp["sesi_foto"] == s, "kondisi"] == "ramai").any()]

    best_map: dict[str, str] = {}
    best_err = float("inf")
    for _ in range(1500):
        sp_p, sp_r = list(sesi_p), list(sesi_r)
        rng.shuffle(sp_p)
        rng.shuffle(sp_r)
        m = {s: "train" for s in sesi_list}
        m[sp_p[0]], m[sp_p[1]] = "val", "test"
        if len(sp_r) >= 3:
            m[sp_r[0]], m[sp_r[1]] = "val", "test"
        sps = df_sp["sesi_foto"].map(m)
        c_tr, c_va, c_te = int((sps == "train").sum()), int((sps == "val").sum()), int((sps == "test").sum())
        if c_tr < int(0.50 * n_tot) or min(c_va, c_te) < int(0.15 * n_tot):
            continue
        ok = True
        err = abs(c_tr / n_tot - 0.65) + abs(c_va / n_tot - 0.18) + abs(c_te / n_tot - 0.17)
        for sp_name in ("train", "val", "test"):
            sub = df_sp[sps == sp_name]
            if len(sub["kelas"].unique()) < len(CLASSES) or len(sub["kondisi"].unique()) < 2:
                ok = False
                break
            d_cls = np.array([(sub["kelas"] == c).sum() / len(sub) for c in CLASSES], dtype=float)
            err += float(np.abs(d_cls - g_dist).sum()) + abs(float((sub["kondisi"] == "polos").mean()) - g_pol)
        if ok and err < best_err:
            best_err = err
            best_map = dict(m)

    if not best_map:
        raise RuntimeError("Gagal menemukan Stratified Group Split yang valid!")
    df_sp["split"] = df_sp["sesi_foto"].map(best_map)
    return df_sp


def _naive_random_split_stats(df: pd.DataFrame) -> dict:
    """Simulate a naive 65/18/17 random split (ignoring sesi_foto) to measure real session leakage."""
    rng = np.random.default_rng(SEED)
    idx = np.arange(len(df))
    rng.shuffle(idx)
    n_tr = int(round(0.62 * len(df)))
    n_va = int(round(0.20 * len(df)))
    sp = np.empty(len(df), dtype=object)
    sp[idx[:n_tr]] = "train"
    sp[idx[n_tr : n_tr + n_va]] = "val"
    sp[idx[n_tr + n_va :]] = "test"
    tmp = df.copy()
    tmp["split"] = sp

    s_tr = set(tmp.loc[tmp["split"] == "train", "sesi_foto"])
    s_va = set(tmp.loc[tmp["split"] == "val", "sesi_foto"])
    s_te = set(tmp.loc[tmp["split"] == "test", "sesi_foto"])
    leaked_tr_va = sorted(s_tr & s_va)
    leaked_tr_te = sorted(s_tr & s_te)
    leaked_any = sorted((s_tr & s_va) | (s_tr & s_te) | (s_va & s_te))
    return {
        "counts": {
            "train": int((sp == "train").sum()),
            "val": int((sp == "val").sum()),
            "test": int((sp == "test").sum()),
        },
        "total_sessions": int(df["sesi_foto"].nunique()),
        "leaked_train_val": len(leaked_tr_va),
        "leaked_train_test": len(leaked_tr_te),
        "leaked_any_sessions": len(leaked_any),
        "leaked_pct": round(100.0 * len(leaked_any) / max(1, df["sesi_foto"].nunique()), 1),
    }


def _plot_eda_polos_vs_ramai(df_tr: pd.DataFrame, out_path: Path) -> None:
    """Essential Train-only EDA figure: Brightness, Contrast, Edge Density (Polos vs Ramai)."""
    pol = df_tr[df_tr["kondisi"] == "polos"]
    ram = df_tr[df_tr["kondisi"] == "ramai"]

    fig, axes = plt.subplots(1, 3, figsize=(11.2, 3.6))
    specs = [
        ("brightness", "Brightness (0–255)", "Skala Terang Foto", 0, 220),
        ("contrast", "Contrast (Std Piksel)", "Rentang Gelap–Terang", 15, 75),
        ("edge_density", "Canny Edge Density", "Keramaian Garis Latar", 0.0, 0.11),
    ]
    for ax, (col, title, ylab, y0, y1) in zip(axes, specs):
        data_p = pol[col].to_numpy(dtype=float)
        data_r = ram[col].to_numpy(dtype=float)
        bp = ax.boxplot(
            [data_p, data_r],
            tick_labels=[f"Polos\n(n={len(pol)})", f"Ramai\n(n={len(ram)})"],
            widths=0.46,
            patch_artist=True,
            boxprops={"linewidth": 1.5},
            medianprops={"color": COLORS["dark"], "linewidth": 2.0},
            whiskerprops={"color": COLORS["muted"], "linewidth": 1.2},
            capprops={"color": COLORS["muted"], "linewidth": 1.2},
            flierprops={"marker": "o", "markersize": 3.5, "alpha": 0.45},
        )
        bp["boxes"][0].set_facecolor("#D2E3FC")
        bp["boxes"][0].set_edgecolor(COLORS["blue_dark"])
        bp["boxes"][1].set_facecolor("#FAD2CF")
        bp["boxes"][1].set_edgecolor(COLORS["red_dark"])

        # Annotate exact means cleanly in a pill at the top of each column (zero overlap with median line)
        mp, mr = float(np.mean(data_p)), float(np.mean(data_r))
        fmt = "{:.3f}" if col == "edge_density" else "{:.1f}"
        ax.scatter([1, 2], [mp, mr], color=[COLORS["blue_dark"], COLORS["red_dark"]], zorder=5, s=36)
        top_y = y0 + (y1 - y0) * 0.93
        ax.text(
            1, top_y, f"μ = {fmt.format(mp)}", ha="center", va="center",
            fontsize=8.6, fontweight="bold", color=COLORS["blue_dark"],
            bbox={"boxstyle": "round,pad=0.24", "fc": "#E8F0FE", "ec": COLORS["blue"], "lw": 0.9},
        )
        ax.text(
            2, top_y, f"μ = {fmt.format(mr)}", ha="center", va="center",
            fontsize=8.6, fontweight="bold", color=COLORS["red_dark"],
            bbox={"boxstyle": "round,pad=0.24", "fc": "#FCE8E6", "ec": COLORS["red"], "lw": 0.9},
        )

        ax.set_title(title, fontsize=11, fontweight="bold", color=COLORS["dark"], pad=8)
        ax.set_ylabel(ylab, fontsize=9, color=COLORS["muted"])
        ax.set_ylim(y0, y1)
        ax.grid(axis="y", linestyle="--", alpha=0.35)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.suptitle(
        f"Data Analytics (EDA Khusus Train Set, n={len(df_tr)} Foto): Karakteristik Visual Polos vs Ramai",
        fontsize=12,
        fontweight="bold",
        color=COLORS["dark"],
        y=1.02,
    )
    fig.tight_layout()
    _save_fig(fig, out_path)


def _plot_augmentation_grid(elsa_lb_arr: np.ndarray, aug_layer: tf.keras.Sequential, out_path: Path) -> None:
    """Plot 1 original Train Letterbox photo + 5 real safe Keras augmented variants."""
    fig, axes = plt.subplots(1, 6, figsize=(12.2, 2.55))
    x0 = tf.convert_to_tensor(elsa_lb_arr[None, ...], dtype=tf.float32)

    axes[0].imshow(np.clip(elsa_lb_arr / 255.0, 0.0, 1.0))
    axes[0].set_title("Asli (Letterbox)", fontsize=9.5, fontweight="bold", color=COLORS["blue_dark"])
    for sp in axes[0].spines.values():
        sp.set_edgecolor(COLORS["blue_dark"])
        sp.set_linewidth(2.2)
    axes[0].set_xticks([])
    axes[0].set_yticks([])

    tf.random.set_seed(SEED + 7)
    for i in range(1, 6):
        aug_im = aug_layer(x0, training=True)[0].numpy()
        axes[i].imshow(np.clip(aug_im / 255.0, 0.0, 1.0))
        axes[i].set_title(f"Train Aug #{i}", fontsize=9.5, fontweight="bold", color=COLORS["green_dark"])
        for sp in axes[i].spines.values():
            sp.set_edgecolor(COLORS["green"])
            sp.set_linewidth(1.5)
        axes[i].set_xticks([])
        axes[i].set_yticks([])

    fig.suptitle(
        "Data Augmentation Aman (Khusus Train Set): Identitas Elsa Tetap Utuh di Setiap Variasi",
        fontsize=11.5,
        fontweight="bold",
        color=COLORS["dark"],
        y=1.03,
    )
    fig.tight_layout()
    _save_fig(fig, out_path)


def _plot_ready_batch(images_batch: np.ndarray, labels_batch: np.ndarray, out_path: Path) -> None:
    """Render 1 real verified tf.data batch (16 x 224 x 224 x 3) ready for model.fit()."""
    n_show = min(16, len(images_batch))
    fig, axes = plt.subplots(2, 8, figsize=(12.6, 3.6))
    for i, ax in enumerate(axes.flat):
        if i < n_show:
            ax.imshow(np.clip(images_batch[i], 0.0, 1.0))
            lbl = CLS_LABELS[int(labels_batch[i])]
            ax.set_title(f"y={int(labels_batch[i])} ({lbl})", fontsize=8.3, fontweight="bold", color=COLORS["dark"], pad=3)
            for sp in ax.spines.values():
                sp.set_edgecolor(COLORS["green"])
                sp.set_linewidth(1.2)
        ax.set_xticks([])
        ax.set_yticks([])

    fig.suptitle(
        f"Dataset Final Ready to Train — 1 Batch Nyata tf.data: shape={tuple(images_batch.shape)}, "
        f"dtype={images_batch.dtype}, range=[{images_batch.min():.2f}, {images_batch.max():.2f}]",
        fontsize=11,
        fontweight="bold",
        color=COLORS["green_dark"],
        y=1.01,
    )
    fig.tight_layout(h_pad=0.9, w_pad=0.5)
    _save_fig(fig, out_path)


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    meta_path = FROZEN_DIR / "metadata.csv"
    summary_path = FROZEN_DIR / "dataset_summary.json"
    if not meta_path.exists():
        raise SystemExit(f"Dataset Frozen Final tidak ditemukan: {meta_path}")

    df = pd.read_csv(meta_path)
    ds_summary = json.loads(summary_path.read_text(encoding="utf-8")) if summary_path.exists() else {}

    # -------------------------------------------------------------------------
    # STAGE 1: DATA COLLECTION & FILE AUDIT
    # -------------------------------------------------------------------------
    corrupt_count = 0
    disk_hashes: list[str] = []
    sizes_set: set[str] = set()
    total_bytes = 0
    for rel_f in df["file"]:
        p = FROZEN_DIR / rel_f
        total_bytes += p.stat().st_size
        disk_hashes.append(_sha256_file(p))
        try:
            with Image.open(p) as im:
                im.verify()
            with Image.open(p) as im2:
                sizes_set.add(f"{im2.size[0]}x{im2.size[1]}")
        except Exception:
            corrupt_count += 1

    unique_hashes = len(set(disk_hashes))
    duplicate_count = len(disk_hashes) - unique_hashes
    df["disk_sha256"] = disk_hashes
    assert corrupt_count == 0, f"Ditemukan {corrupt_count} file rusak!"
    assert duplicate_count == 0, f"Ditemukan {duplicate_count} file duplikat!"

    # -------------------------------------------------------------------------
    # STAGE 2: ANNOTATION & METADATA STANDARDIZATION
    # -------------------------------------------------------------------------
    cls_to_id = {c: i for i, c in enumerate(CLASSES)}
    df["label_id"] = df["kelas"].map(cls_to_id)
    missing_labels = int(df["label_id"].isna().sum())
    assert missing_labels == 0, "Ada label kelas di luar CLASS_NAMES!"

    # Pick 1 sample row per character for Sim #1 Inspector
    inspector_samples: dict[str, dict] = {}
    for c, lbl in zip(CLASSES, CLS_LABELS):
        sub_p = df[(df["kelas"] == c) & (df["kondisi"] == "polos")]
        row = sub_p.iloc[len(sub_p) // 2] if len(sub_p) else df[df["kelas"] == c].iloc[0]
        thumb_rel = _save_square_thumb(row["file"], f"thumb_{c}.jpg", size=220)
        inspector_samples[c] = {
            "kelas": c,
            "label": lbl,
            "label_id": int(row["label_id"]),
            "file": str(row["file"]),
            "orig_file": str(row["orig_file"]),
            "kondisi": str(row["kondisi"]),
            "sub_kondisi": str(row["sub_kondisi"]),
            "sesi_foto": str(row["sesi_foto"]),
            "orig_size": f"{int(row['orig_w'])}x{int(row['orig_h'])}",
            "clean_size": f"{int(row['w'])}x{int(row['h'])}",
            "file_kb": round(float(row["file_kb"]), 1),
            "sha256_short": str(row["disk_sha256"])[:14] + "...",
            "brightness": round(float(row["brightness"]), 1),
            "contrast": round(float(row["contrast"]), 1),
            "edge_density": round(float(row["edge_density"]), 4),
            "img": thumb_rel,
            "status": "VALID",
        }

    # Pick running-example Elsa Ramai photo (IMG_6691.HEIC -> elsa/ramai/elsa_ramai_01.jpg)
    elsa_run_df = df[df["orig_file"] == "IMG_6691.HEIC"]
    elsa_run_row = elsa_run_df.iloc[0] if len(elsa_run_df) else df[(df["kelas"] == "elsa") & (df["kondisi"] == "ramai")].iloc[0]
    elsa_polos_row = df[(df["kelas"] == "elsa") & (df["kondisi"] == "polos")].iloc[4]

    # -------------------------------------------------------------------------
    # STAGE 3: STRATIFIED GROUP SPLIT (ANTI-LEAKAGE)
    # -------------------------------------------------------------------------
    df_sp = _stratified_group_split(df)
    s_tr = set(df_sp.loc[df_sp["split"] == "train", "sesi_foto"])
    s_va = set(df_sp.loc[df_sp["split"] == "val", "sesi_foto"])
    s_te = set(df_sp.loc[df_sp["split"] == "test", "sesi_foto"])
    overlap_sesi = len((s_tr & s_va) | (s_tr & s_te) | (s_va & s_te))

    h_tr = set(df_sp.loc[df_sp["split"] == "train", "disk_sha256"])
    h_va = set(df_sp.loc[df_sp["split"] == "val", "disk_sha256"])
    h_te = set(df_sp.loc[df_sp["split"] == "test", "disk_sha256"])
    overlap_hash = len((h_tr & h_va) | (h_tr & h_te) | (h_va & h_te))
    assert overlap_sesi == 0 and overlap_hash == 0, "Data leakage terdeteksi!"

    random_cmp = _naive_random_split_stats(df)

    # Same-session pair for S13 visual proof (2 consecutive Elsa photos from S01_ramai_terang)
    s01_elsa = df_sp[(df_sp["sesi_foto"] == "S01_ramai_terang") & (df_sp["kelas"] == "elsa")]
    if len(s01_elsa) < 2:
        s01_elsa = df_sp[df_sp["sesi_foto"] == df_sp["sesi_foto"].iloc[0]]
    p1_row, p2_row = s01_elsa.iloc[0], s01_elsa.iloc[1]
    same_sesi_pair = {
        "sesi": str(p1_row["sesi_foto"]),
        "kelas": str(p1_row["kelas"]).title(),
        "kondisi": str(p1_row["kondisi"]),
        "file1": str(p1_row["orig_file"]),
        "file2": str(p2_row["orig_file"]),
        "img1": _save_square_thumb(p1_row["file"], "same_sesi_1.jpg", size=200),
        "img2": _save_square_thumb(p2_row["file"], "same_sesi_2.jpg", size=200),
    }

    # Split preview thumbnails (1 polos + 1 ramai per split)
    split_thumbs: dict[str, dict] = {}
    splits_meta: dict[str, dict] = {}
    for sp_name in ("train", "val", "test"):
        sub = df_sp[df_sp["split"] == sp_name]
        pol_sub = sub[sub["kondisi"] == "polos"]
        ram_sub = sub[sub["kondisi"] == "ramai"]
        r_p = pol_sub.iloc[0]
        r_r = ram_sub.iloc[0]
        split_thumbs[sp_name] = {
            "polos_img": _save_square_thumb(r_p["file"], f"split_{sp_name}_polos.jpg", size=160),
            "polos_sesi": str(r_p["sesi_foto"]),
            "polos_cls": str(r_p["kelas"]).title(),
            "ramai_img": _save_square_thumb(r_r["file"], f"split_{sp_name}_ramai.jpg", size=160),
            "ramai_sesi": str(r_r["sesi_foto"]),
            "ramai_cls": str(r_r["kelas"]).title(),
        }
        splits_meta[sp_name] = {
            "total": int(len(sub)),
            "pct": round(100.0 * len(sub) / len(df_sp), 1),
            "polos": int(len(pol_sub)),
            "ramai": int(len(ram_sub)),
            "sessions": sorted(sub["sesi_foto"].unique().tolist()),
            "by_class": {c: int((sub["kelas"] == c).sum()) for c in CLASSES},
        }

    # -------------------------------------------------------------------------
    # STAGE 4: DATA ANALYTICS (EDA — TRAIN-ONLY)
    # -------------------------------------------------------------------------
    df_tr = df_sp[df_sp["split"] == "train"].copy()
    tr_pol = df_tr[df_tr["kondisi"] == "polos"]
    tr_ram = df_tr[df_tr["kondisi"] == "ramai"]

    eda_train = {
        "n_train": int(len(df_tr)),
        "polos": {
            "count": int(len(tr_pol)),
            "brightness_mean": round(float(tr_pol["brightness"].mean()), 1),
            "contrast_mean": round(float(tr_pol["contrast"].mean()), 1),
            "edge_mean": round(float(tr_pol["edge_density"].mean()), 4),
        },
        "ramai": {
            "count": int(len(tr_ram)),
            "brightness_mean": round(float(tr_ram["brightness"].mean()), 1),
            "contrast_mean": round(float(tr_ram["contrast"].mean()), 1),
            "edge_mean": round(float(tr_ram["edge_density"].mean()), 4),
        },
        "edge_ratio": round(float(tr_ram["edge_density"].mean() / max(1e-6, tr_pol["edge_density"].mean())), 2),
        "brightness_drop": round(float(tr_pol["brightness"].mean() - tr_ram["brightness"].mean()), 1),
    }
    _plot_eda_polos_vs_ramai(df_tr, ASSETS_DIR / "01_eda_polos_vs_ramai.png")

    # -------------------------------------------------------------------------
    # STAGE 5: DATA PROCESSING (LETTERBOX 224x224 + TRAIN-ONLY RGB MEAN/STD)
    # -------------------------------------------------------------------------
    def _export_proc_variants(rel_file: str, prefix: str) -> dict:
        with Image.open(FROZEN_DIR / rel_file) as im:
            rgb = ImageOps.exif_transpose(im).convert("RGB")
            orig_w, orig_h = rgb.size
            # Natural aspect display thumbnail
            disp = rgb.copy()
            disp.thumbnail((224, 224), Image.Resampling.LANCZOS)
            disp.save(ASSETS_DIR / f"{prefix}_orig.jpg", quality=90)
            # Stretched 224x224 (BAD)
            stretch = rgb.resize((IMG_SIZE, IMG_SIZE), Image.Resampling.BILINEAR)
            stretch.save(ASSETS_DIR / f"{prefix}_stretch.jpg", quality=90)
            # Letterbox 224x224 (GOOD)
            lb = ImageOps.pad(rgb, (IMG_SIZE, IMG_SIZE), color=PAD_COLOR, method=Image.Resampling.LANCZOS)
            lb.save(ASSETS_DIR / f"{prefix}_letterbox.jpg", quality=92)
            # Canny Edge map on Letterbox
            canny = _edge_map_rgb(lb)
            canny.save(ASSETS_DIR / f"{prefix}_canny.jpg", quality=92)
        return {
            "orig_size": f"{orig_w}x{orig_h}",
            "orig": f"assets/P06/{prefix}_orig.jpg",
            "stretch": f"assets/P06/{prefix}_stretch.jpg",
            "letterbox": f"assets/P06/{prefix}_letterbox.jpg",
            "canny": f"assets/P06/{prefix}_canny.jpg",
            "lb_array": np.asarray(lb, dtype=np.float32),
        }

    proc_polos = _export_proc_variants(elsa_polos_row["file"], "proc_polos")
    proc_ramai = _export_proc_variants(elsa_run_row["file"], "proc_ramai")

    # Compute exact Train-only RGB channel mean & std on 213 Train Letterbox images [0, 1]
    tr_sum = np.zeros(3, dtype=np.float64)
    tr_sq = np.zeros(3, dtype=np.float64)
    n_px_total = 0
    for rel_f in df_tr["file"]:
        with Image.open(FROZEN_DIR / rel_f) as im:
            lb = ImageOps.pad(ImageOps.exif_transpose(im).convert("RGB"), (IMG_SIZE, IMG_SIZE), color=PAD_COLOR)
            arr = np.asarray(lb, dtype=np.float64) / 255.0
            tr_sum += arr.sum(axis=(0, 1))
            tr_sq += (arr ** 2).sum(axis=(0, 1))
            n_px_total += IMG_SIZE * IMG_SIZE
    tr_mean = (tr_sum / n_px_total).tolist()
    tr_std = np.sqrt(np.maximum(1e-9, (tr_sq / n_px_total) - (tr_sum / n_px_total) ** 2)).tolist()

    # Extract 1 real 3x3 patch from Elsa Letterbox (center dress area) for S21 uint8 -> float32 table
    el_arr = proc_polos["lb_array"]
    sample_px = el_arr[118:121, 108:111, 0]  # R channel 3x3
    px_uint8 = [[int(round(float(sample_px[r, c]))) for c in range(3)] for r in range(3)]
    px_01 = [[round(float(sample_px[r, c]) / 255.0, 2) for c in range(3)] for r in range(3)]
    px_m11 = [[round((float(sample_px[r, c]) / 127.5) - 1.0, 2) for c in range(3)] for r in range(3)]

    # -------------------------------------------------------------------------
    # STAGE 6: DATA AUGMENTATION (SAFE TRAIN-ONLY PIPELINE)
    # -------------------------------------------------------------------------
    data_augmentation = tf.keras.Sequential(
        [
            tf.keras.layers.RandomFlip("horizontal", seed=SEED),
            tf.keras.layers.RandomRotation(0.08, fill_mode="nearest", seed=SEED),
            tf.keras.layers.RandomZoom(0.10, fill_mode="nearest", seed=SEED),
            tf.keras.layers.RandomContrast(0.15, seed=SEED),
            tf.keras.layers.RandomBrightness(0.12, seed=SEED),
        ],
        name="frozen_train_augmentation",
    )
    _plot_augmentation_grid(proc_polos["lb_array"], data_augmentation, ASSETS_DIR / "02_augmentation_grid.png")

    # Individual deterministic previews for Interactive Sim #4 (Augmentation Studio)
    lb_pil = Image.open(ASSETS_DIR / "proc_polos_letterbox.jpg").convert("RGB")
    lb_pil.save(ASSETS_DIR / "aug_orig.jpg", quality=90)
    ImageOps.mirror(lb_pil).save(ASSETS_DIR / "aug_flip.jpg", quality=90)
    lb_pil.rotate(16, resample=Image.Resampling.BICUBIC, fillcolor=PAD_COLOR).save(ASSETS_DIR / "aug_rot.jpg", quality=90)
    z_crop = lb_pil.crop((14, 14, IMG_SIZE - 14, IMG_SIZE - 14)).resize((IMG_SIZE, IMG_SIZE), Image.Resampling.LANCZOS)
    z_crop.save(ASSETS_DIR / "aug_zoom.jpg", quality=90)
    ImageEnhance.Brightness(lb_pil).enhance(0.76).save(ASSETS_DIR / "aug_bright.jpg", quality=90)
    ImageEnhance.Contrast(lb_pil).enhance(1.32).save(ASSETS_DIR / "aug_contrast.jpg", quality=90)
    # Bad/Extreme augmentation example (upside-down + heavy dark + over-zoomed crop)
    ext = ImageOps.flip(lb_pil).crop((46, 52, IMG_SIZE - 46, IMG_SIZE - 40)).resize((IMG_SIZE, IMG_SIZE), Image.Resampling.LANCZOS)
    ext = ImageEnhance.Brightness(ext).enhance(0.35)
    ext.save(ASSETS_DIR / "aug_extreme.jpg", quality=90)

    # -------------------------------------------------------------------------
    # STAGE 7: DATASET FINAL — PHYSICAL EXPORT + tf.data VERIFICATION
    # -------------------------------------------------------------------------
    if SPLIT_DIR.exists():
        shutil.rmtree(SPLIT_DIR)
    for sp_name in ("train", "val", "test"):
        for cls_name in CLASSES:
            (SPLIT_DIR / sp_name / cls_name).mkdir(parents=True, exist_ok=True)

    exported_rows: list[dict] = []
    for _, row in df_sp.iterrows():
        src = FROZEN_DIR / row["file"]
        sp_name = str(row["split"])
        cls_name = str(row["kelas"])
        dst_name = Path(str(row["file"])).name
        dst = SPLIT_DIR / sp_name / cls_name / dst_name
        with Image.open(src) as im:
            lb = ImageOps.pad(
                ImageOps.exif_transpose(im).convert("RGB"),
                (IMG_SIZE, IMG_SIZE),
                color=PAD_COLOR,
                method=Image.Resampling.LANCZOS,
            )
            lb.save(dst, quality=92)
        exported_rows.append(
            {
                "file": str(row["file"]),
                "exported_path": f"{sp_name}/{cls_name}/{dst_name}",
                "kelas": cls_name,
                "label_id": int(row["label_id"]),
                "kondisi": str(row["kondisi"]),
                "sesi_foto": str(row["sesi_foto"]),
                "split": sp_name,
                "sha256": str(row["disk_sha256"]),
                "seed": SEED,
            }
        )

    split_log_df = pd.DataFrame(exported_rows)
    split_log_path = SPLIT_DIR / "split_log.csv"
    split_log_df.to_csv(split_log_path, index=False)
    # Also save a small tracked copy in results/ for reference
    split_log_df.to_csv(RESULTS_DIR / "p06_split_log.csv", index=False)

    # Build real tf.data pipelines via Keras image_dataset_from_directory
    rescale = tf.keras.layers.Rescaling(1.0 / 255.0)
    AUTOTUNE = tf.data.AUTOTUNE

    raw_train_ds = tf.keras.utils.image_dataset_from_directory(
        SPLIT_DIR / "train",
        labels="inferred",
        label_mode="int",
        class_names=CLASSES,
        image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        shuffle=True,
        seed=SEED,
        verbose=0,
    )
    raw_val_ds = tf.keras.utils.image_dataset_from_directory(
        SPLIT_DIR / "val",
        labels="inferred",
        label_mode="int",
        class_names=CLASSES,
        image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        shuffle=False,
        verbose=0,
    )
    raw_test_ds = tf.keras.utils.image_dataset_from_directory(
        SPLIT_DIR / "test",
        labels="inferred",
        label_mode="int",
        class_names=CLASSES,
        image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        shuffle=False,
        verbose=0,
    )

    train_ds = (
        raw_train_ds.map(lambda x, y: (data_augmentation(x, training=True), y), num_parallel_calls=AUTOTUNE)
        .map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE)
        .prefetch(AUTOTUNE)
    )
    val_ds = raw_val_ds.map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE).cache().prefetch(AUTOTUNE)
    test_ds = raw_test_ds.map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE).cache().prefetch(AUTOTUNE)

    imgs_b, lbls_b = next(iter(train_ds))
    val_b, _ = next(iter(val_ds))
    imgs_np = imgs_b.numpy()
    lbls_np = lbls_b.numpy()
    assert imgs_np.shape == (BATCH_SIZE, IMG_SIZE, IMG_SIZE, 3), f"Shape batch salah: {imgs_np.shape}"
    assert imgs_np.dtype == np.float32
    assert float(imgs_np.min()) >= 0.0 and float(imgs_np.max()) <= 1.0
    assert val_b.shape[1:] == (IMG_SIZE, IMG_SIZE, 3)

    _plot_ready_batch(imgs_np, lbls_np, ASSETS_DIR / "03_ready_to_train_batch.png")

    # 4 crisp Hands-On output visuals for Slides S40, S41, S42, S44 (Steps 1, 2, 3, 5)
    # HO Step 1: Collection 5-class gallery + audit badges
    fig, axes = plt.subplots(1, 5, figsize=(10.5, 2.55))
    for ax, c, lbl in zip(axes, CLASSES, CLS_LABELS):
        im_t = Image.open(ASSETS_DIR / f"thumb_{c}.jpg")
        cnt = int((df["kelas"] == c).sum())
        ax.imshow(im_t)
        ax.set_title(f"{lbl}\n({cnt} foto)", fontsize=9.5, fontweight="bold", color=COLORS["dark"])
        ax.set_xticks([]); ax.set_yticks([])
    fig.suptitle(f"Audit Collection: {len(df)} Foto Valid | 0 Corrupt | 0 Duplikat SHA-256 | 13 Sesi", fontsize=10.5, fontweight="bold", color=COLORS["blue_dark"], y=1.03)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step1_collection.png")

    # HO Step 2: Annotation class x condition heatmap table
    mat_cc = np.array([[int(((df["kelas"] == c) & (df["kondisi"] == k)).sum()) for k in ("polos", "ramai")] for c in CLASSES])
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    im_h = ax.imshow(mat_cc, cmap="Blues", aspect="auto", vmin=0, vmax=60)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["Polos (0)", "Ramai (1)"], fontsize=9.5, fontweight="bold")
    ax.set_yticks(range(len(CLASSES))); ax.set_yticklabels([f"{i} · {l}" for i, l in enumerate(CLS_LABELS)], fontsize=9.5, fontweight="bold")
    for r in range(len(CLASSES)):
        for k_i in range(2):
            v = mat_cc[r, k_i]
            ax.text(k_i, r, f"{v} foto", ha="center", va="center", fontsize=10, fontweight="bold", color="white" if v > 36 else COLORS["dark"])
    ax.set_title("Audit Annotation: label_id (0–4) × Kondisi (+ 1 Karantina: IMG_7030)", fontsize=10, fontweight="bold", color=COLORS["dark"], pad=8)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step2_annotation.png")

    # HO Step 3: Stratified Group Split matrix (Train/Val/Test x 5 classes)
    mat_sp = np.array([[int(((df_sp["split"] == s_n) & (df_sp["kelas"] == c)).sum()) for c in CLASSES] for s_n in ("train", "val", "test")])
    fig, ax = plt.subplots(figsize=(7.6, 3.0))
    ax.imshow(mat_sp, cmap="Greens", aspect="auto", vmin=0, vmax=60)
    ax.set_xticks(range(len(CLASSES))); ax.set_xticklabels(CLS_LABELS, fontsize=9.5, fontweight="bold")
    ax.set_yticks([0, 1, 2]); ax.set_yticklabels([f"Train ({splits_meta['train']['total']})", f"Val ({splits_meta['val']['total']})", f"Test ({splits_meta['test']['total']})"], fontsize=9.5, fontweight="bold")
    for r in range(3):
        for c_i in range(len(CLASSES)):
            v = mat_sp[r, c_i]
            ax.text(c_i, r, str(v), ha="center", va="center", fontsize=10.5, fontweight="bold", color="white" if v > 34 else COLORS["dark"])
    ax.set_title("Stratified Group Split (SEED=42): Overlap Sesi = 0 | Overlap Hash = 0", fontsize=10.2, fontweight="bold", color=COLORS["green_dark"], pad=8)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step3_split_audit.png")

    # HO Step 5: Stretch vs Letterbox 224x224 visual comparison
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.0))
    for ax, (fname, ttl, col) in zip(axes, [
        ("proc_polos_orig.jpg", "Asli (567x768 | 3:4)", COLORS["dark"]),
        ("proc_polos_stretch.jpg", "Stretch 224x224 (Gepeng - Hindari)", COLORS["red_dark"]),
        ("proc_polos_letterbox.jpg", "Letterbox 224x224 (Utuh - Pakai)", COLORS["green_dark"]),
    ]):
        ax.imshow(Image.open(ASSETS_DIR / fname))
        ax.set_title(ttl, fontsize=9.5, fontweight="bold", color=col)
        ax.set_xticks([]); ax.set_yticks([])
        for sp_b in ax.spines.values():
            sp_b.set_edgecolor(col); sp_b.set_linewidth(1.8)
    fig.suptitle(f"Data Processing: Letterbox 224×224 + Train-Only RGB Mean={[round(v, 3) for v in tr_mean]}", fontsize=10, fontweight="bold", color=COLORS["dark"], y=1.02)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step5_letterbox_compare.png")

    ready_manifest = {
        "project": "Klasifikasi Karakter Frozen (Half-Project: Ready to Train)",
        "dataset_display_name": "Dataset Frozen Final",
        "seed": SEED,
        "img_size": IMG_SIZE,
        "batch_size": BATCH_SIZE,
        "classes": CLASSES,
        "total_images": int(len(df_sp)),
        "quarantined_files": ds_summary.get("excluded_files", {"IMG_7030.HEIC": "Foto dinding kosong tanpa karakter figurin"}),
        "splits": {k: {"total": v["total"], "polos": v["polos"], "ramai": v["ramai"], "sessions": len(v["sessions"])} for k, v in splits_meta.items()},
        "leakage_audit": {"overlap_sesi": overlap_sesi, "overlap_hash": overlap_hash, "corrupt_files": corrupt_count, "duplicate_files": duplicate_count},
        "processing": {
            "exif_corrected": True,
            "resize_method": "letterbox_pad",
            "pad_color_rgb": list(PAD_COLOR),
            "dtype": "float32",
            "pixel_range": [0.0, 1.0],
            "train_only_rgb_mean": [round(v, 4) for v in tr_mean],
            "train_only_rgb_std": [round(v, 4) for v in tr_std],
        },
        "augmentation": {
            "applied_to": ["train"],
            "val_test_augmentation": False,
            "layers": ["RandomFlip(horizontal)", "RandomRotation(0.08)", "RandomZoom(0.10)", "RandomContrast(0.15)", "RandomBrightness(0.12)"],
        },
        "tf_data_batch_verified": {
            "images_shape": list(imgs_np.shape),
            "labels_shape": list(lbls_np.shape),
            "dtype": str(imgs_np.dtype),
            "min": round(float(imgs_np.min()), 4),
            "max": round(float(imgs_np.max()), 4),
            "train_batches": int(len(raw_train_ds)),
            "val_batches": int(len(raw_val_ds)),
            "test_batches": int(len(raw_test_ds)),
        },
        "ready_to_train": True,
    }
    (SPLIT_DIR / "ready_to_train.json").write_text(json.dumps(ready_manifest, indent=2), encoding="utf-8")
    (RESULTS_DIR / "p06_ready_to_train.json").write_text(json.dumps(ready_manifest, indent=2), encoding="utf-8")

    # -------------------------------------------------------------------------
    # SAVE p06_data.json FOR HTML SLIDES, PRESENTER NOTES, & SIMULATORS
    # -------------------------------------------------------------------------
    p06_data = {
        "dataset_name": "Dataset Frozen Final",
        "seed": SEED,
        "img_size": IMG_SIZE,
        "batch_size": BATCH_SIZE,
        "total_images": int(len(df_sp)),
        "total_size_mb": round(total_bytes / (1024 * 1024), 2),
        "sessions_count": int(df_sp["sesi_foto"].nunique()),
        "classes": CLASSES,
        "class_labels": CLS_LABELS,
        "by_class": {c: int((df_sp["kelas"] == c).sum()) for c in CLASSES},
        "condition_counts": {
            "polos": int((df_sp["kondisi"] == "polos").sum()),
            "ramai": int((df_sp["kondisi"] == "ramai").sum()),
        },
        "collection_audit": {
            "corrupt": corrupt_count,
            "duplicates": duplicate_count,
            "unique_hashes": unique_hashes,
            "clean_resolutions": sorted(sizes_set),
            "orig_resolution": f"{int(df['orig_w'].mode().iloc[0])}x{int(df['orig_h'].mode().iloc[0])}",
        },
        "quarantine": {
            "count": int(ds_summary.get("excluded_raw_count", 1)),
            "file": "IMG_7030.HEIC",
            "reason": "Foto dinding kosong tanpa karakter figurin (dikarantina saat audit Annotation)",
        },
        "running_example": {
            "orig_file": str(elsa_run_row["orig_file"]),
            "clean_file": str(elsa_run_row["file"]),
            "kelas": "Elsa",
            "label_id": int(elsa_run_row["label_id"]),
            "kondisi": str(elsa_run_row["kondisi"]),
            "sesi_foto": str(elsa_run_row["sesi_foto"]),
            "orig_size": f"{int(elsa_run_row['orig_w'])}x{int(elsa_run_row['orig_h'])}",
            "clean_size": f"{int(elsa_run_row['w'])}x{int(elsa_run_row['h'])}",
            "sha256_short": str(elsa_run_row["disk_sha256"])[:14] + "...",
            "brightness": round(float(elsa_run_row["brightness"]), 1),
            "contrast": round(float(elsa_run_row["contrast"]), 1),
            "edge_density": round(float(elsa_run_row["edge_density"]), 4),
        },
        "inspector_samples": inspector_samples,
        "same_session_pair": same_sesi_pair,
        "splits": splits_meta,
        "split_thumbs": split_thumbs,
        "leakage_audit": {"overlap_sesi": overlap_sesi, "overlap_hash": overlap_hash},
        "random_split_compare": random_cmp,
        "eda_train": eda_train,
        "processing": {
            "polos": {k: v for k, v in proc_polos.items() if k != "lb_array"},
            "ramai": {k: v for k, v in proc_ramai.items() if k != "lb_array"},
            "polos_meta": {
                "file": str(elsa_polos_row["file"]),
                "brightness": round(float(elsa_polos_row["brightness"]), 1),
                "contrast": round(float(elsa_polos_row["contrast"]), 1),
                "edge_density": round(float(elsa_polos_row["edge_density"]), 4),
            },
            "ramai_meta": {
                "file": str(elsa_run_row["file"]),
                "brightness": round(float(elsa_run_row["brightness"]), 1),
                "contrast": round(float(elsa_run_row["contrast"]), 1),
                "edge_density": round(float(elsa_run_row["edge_density"]), 4),
            },
            "train_mean": [round(v, 3) for v in tr_mean],
            "train_std": [round(v, 3) for v in tr_std],
            "patch_uint8": px_uint8,
            "patch_01": px_01,
            "patch_m11": px_m11,
        },
        "ready_manifest": ready_manifest,
    }
    out_json = ASSETS_DIR / "p06_data.json"
    out_json.write_text(json.dumps(p06_data, indent=2), encoding="utf-8")

    print("Aset P06 terbangun sukses:")
    print(f"  - Total foto valid : {p06_data['total_images']} ({p06_data['condition_counts']['polos']} Polos / {p06_data['condition_counts']['ramai']} Ramai)")
    print(f"  - Split Resmi      : Train {splits_meta['train']['total']} / Val {splits_meta['val']['total']} / Test {splits_meta['test']['total']} (Overlap Sesi={overlap_sesi}, Hash={overlap_hash})")
    print(f"  - Random Split Bug : {random_cmp['leaked_any_sessions']}/{random_cmp['total_sessions']} sesi bocor ({random_cmp['leaked_pct']}%)")
    print(f"  - Train EDA        : Polos bright={eda_train['polos']['brightness_mean']} edge={eda_train['polos']['edge_mean']} | Ramai bright={eda_train['ramai']['brightness_mean']} edge={eda_train['ramai']['edge_mean']} ({eda_train['edge_ratio']}x)")
    print(f"  - Train-only RGB   : mean={p06_data['processing']['train_mean']} std={p06_data['processing']['train_std']}")
    print(f"  - Batch Verified   : shape={ready_manifest['tf_data_batch_verified']['images_shape']} dtype={ready_manifest['tf_data_batch_verified']['dtype']} range=[{ready_manifest['tf_data_batch_verified']['min']}, {ready_manifest['tf_data_batch_verified']['max']}]")
    print(f"  - Physical Export  : {SPLIT_DIR}")
    print(f"  - JSON Data        : {out_json}")


if __name__ == "__main__":
    main()
