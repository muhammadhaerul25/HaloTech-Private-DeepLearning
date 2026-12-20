"""Generate real Dataset Frozen Final assets & Half-Project pipeline artifacts for P06:
Half-Project: Dataset Preparation (Ready to Train).

7-Stage End-to-End Pipeline (SEED = 42, dynamic read from `data/frozen_v1/`):
1. Collection      : Scan disk, EXIF check, corrupt check, SHA-256 duplicate audit.
2. Annotation      : Validate `metadata.csv` schema, `kelas -> label_id (0..4)`, quarantine log (`IMG_7030.HEIC`).
3. Data Splitting  : Stratified Group Split by `sesi_foto` (`overlap_sesi=0`, `overlap_hash=0`) + compare vs naive Random Split.
4. Data Analytics  : Train-only EDA (class x condition balance, brightness, contrast, Canny edge density Polos vs Ramai).
5. Data Processing : EXIF transpose, Stretch vs Letterbox `512x512`, uint8 -> float32 `[0, 1]`, Train-only RGB mean/std.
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
IMG_SIZE = 512
BATCH_SIZE = 16
PAD_COLOR = (215, 215, 215)

random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)

SESSION = get_session("P06")
FROZEN_DIR = SESSION.data_dir / "frozen_v1"
_WS_COLLECTED = SESSION.material_dir / "workspace" / "dataset-collected"
COLLECTED_DIR = _WS_COLLECTED if _WS_COLLECTED.exists() else (SESSION.material_dir / "dataset-collected")
SPLIT_DIR = SESSION.course_dir / "split"
ASSETS_DIR = SESSION.assets_dir
RESULTS_DIR = SESSION.results_dir


def _src_img_path(row: pd.Series | dict) -> Path:
    """Resolve P06 collected high-res JPG (768x1024) when available, else fallback to frozen_v1."""
    stem = Path(str(row["orig_file"])).stem
    cand = COLLECTED_DIR / str(row["kelas"]) / f"{stem}.jpg"
    if cand.exists():
        return cand
    return FROZEN_DIR / str(row["file"])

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


def _save_square_thumb(src_path: str | Path, out_name: str, size: int = 220) -> str:
    p = Path(src_path)
    full_p = p if p.is_absolute() else (FROZEN_DIR / p)
    with Image.open(full_p) as im:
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
    """Exact deterministic Stratified Group Split by sesi_foto targeting 70/20/10 (SEED = 42)."""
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
    for _ in range(5000):
        sp_p, sp_r = list(sesi_p), list(sesi_r)
        rng.shuffle(sp_p)
        rng.shuffle(sp_r)
        m = {s: "train" for s in sesi_list}
        n_vp = 2 if rng.random() < 0.5 else 1
        for s in sp_p[:n_vp]:
            m[s] = "val"
        m[sp_p[n_vp]] = "test"
        m[sp_r[0]] = "val"
        m[sp_r[1]] = "test"
        sps = df_sp["sesi_foto"].map(m)
        c_tr, c_va, c_te = int((sps == "train").sum()), int((sps == "val").sum()), int((sps == "test").sum())
        if c_tr < int(0.60 * n_tot) or c_va < int(0.15 * n_tot) or c_te < int(0.08 * n_tot):
            continue
        ok = True
        err = 3.0 * (abs(c_tr / n_tot - 0.70) + abs(c_va / n_tot - 0.20) + abs(c_te / n_tot - 0.10))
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
    """Simulate a naive 70/20/10 random split (ignoring sesi_foto) to measure real session leakage."""
    rng = np.random.default_rng(SEED)
    idx = np.arange(len(df))
    rng.shuffle(idx)
    n_tr = int(round(0.70 * len(df)))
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


def _plot_eda_polos_vs_ramai(df_in: pd.DataFrame, out_path: Path) -> None:
    """Descriptive EDA figure on all collected valid photos: Brightness, Contrast, Edge Density (Polos vs Ramai)."""
    pol = df_in[df_in["kondisi"] == "polos"]
    ram = df_in[df_in["kondisi"] == "ramai"]

    bright_ymax = max(215.0, float(np.percentile(df_in["brightness"], 98)) * 1.20)
    cont_ymax = max(72.0, float(np.percentile(df_in["contrast"], 98)) * 1.18)
    edge_ymax = max(0.095, float(np.percentile(ram["edge_density"], 95)) * 1.28)

    fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.25))
    specs = [
        ("brightness", "1. Tingkat Terang Foto", "Rata-rata piksel (0–255)", 0.0, bright_ymax),
        ("contrast", "2. Kontras Gelap–Terang", "Beda warna gelap & terang", 10.0, cont_ymax),
        ("edge_density", "3. Keramaian Garis Latar", "Porsi piksel garis pengganggu", 0.0, edge_ymax),
    ]
    for ax, (col, title, ylab, y0, y1) in zip(axes, specs):
        data_p = pol[col].to_numpy(dtype=float)
        data_r = ram[col].to_numpy(dtype=float)
        bp = ax.boxplot(
            [data_p, data_r],
            tick_labels=[f"Polos\n(n={len(pol)})", f"Ramai\n(n={len(ram)})"],
            widths=0.46,
            patch_artist=True,
            showfliers=False,
            boxprops={"linewidth": 1.6},
            medianprops={"color": COLORS["dark"], "linewidth": 2.2},
            whiskerprops={"color": COLORS["muted"], "linewidth": 1.3},
            capprops={"color": COLORS["muted"], "linewidth": 1.3},
        )
        bp["boxes"][0].set_facecolor("#D2E3FC")
        bp["boxes"][0].set_edgecolor(COLORS["blue_dark"])
        bp["boxes"][1].set_facecolor("#FAD2CF")
        bp["boxes"][1].set_edgecolor(COLORS["red_dark"])

        mp, mr = float(np.mean(data_p)), float(np.mean(data_r))
        fmt = "{:.4f}" if col == "edge_density" else "{:.1f}"
        ax.scatter([1, 2], [mp, mr], color=[COLORS["blue_dark"], COLORS["red_dark"]], zorder=5, s=40)
        top_y = y0 + (y1 - y0) * 0.91
        ax.text(
            1, top_y, f"Rata-rata: {fmt.format(mp)}", ha="center", va="center",
            fontsize=8.3, fontweight="bold", color=COLORS["blue_dark"],
            bbox={"boxstyle": "round,pad=0.25", "fc": "#E8F0FE", "ec": COLORS["blue"], "lw": 0.9},
        )
        ax.text(
            2, top_y, f"Rata-rata: {fmt.format(mr)}", ha="center", va="center",
            fontsize=8.3, fontweight="bold", color=COLORS["red_dark"],
            bbox={"boxstyle": "round,pad=0.25", "fc": "#FCE8E6", "ec": COLORS["red"], "lw": 0.9},
        )

        ax.set_title(title, fontsize=10.8, fontweight="bold", color=COLORS["dark"], pad=8)
        ax.set_ylabel(ylab, fontsize=8.8, color=COLORS["muted"])
        ax.set_ylim(y0, y1)
        ax.grid(axis="y", linestyle="--", alpha=0.35)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=2.2)
    _save_fig(fig, out_path)


def _plot_exif_rgb_io(src_path: Path, out_path: Path) -> dict:
    """Render Input->Process->Output visual for EXIF orientation fix & RGB 3-channel separation."""
    with Image.open(src_path) as im:
        rgb = ImageOps.exif_transpose(im).convert("RGB")
        w_o, h_o = rgb.size
        thumb = rgb.copy()
        thumb.thumbnail((320, 320), Image.Resampling.LANCZOS)
    arr = np.asarray(thumb, dtype=np.uint8)
    rot_raw = thumb.rotate(90, expand=True)

    r_only = np.zeros_like(arr); r_only[:, :, 0] = arr[:, :, 0]
    g_only = np.zeros_like(arr); g_only[:, :, 1] = arr[:, :, 1]
    b_only = np.zeros_like(arr); b_only[:, :, 2] = arr[:, :, 2]

    fig, axes = plt.subplots(1, 5, figsize=(12.2, 3.2))
    panels = [
        (rot_raw, f"INPUT: Foto Miring\n{h_o}x{w_o} (Sebelum EXIF)", COLORS["red"]),
        (thumb, f"OUTPUT: Tegak RGB\n({h_o}, {w_o}, 3) · 3 Channel", COLORS["blue"]),
        (r_only, f"Channel R (Merah)\nmean={arr[:,:,0].mean():.0f} [0..255]", "#C5221F"),
        (g_only, f"Channel G (Hijau)\nmean={arr[:,:,1].mean():.0f} [0..255]", "#137333"),
        (b_only, f"Channel B (Biru)\nmean={arr[:,:,2].mean():.0f} [0..255]", "#1A73E8"),
    ]
    for ax, (img_show, ttl, col) in zip(axes, panels):
        ax.imshow(img_show)
        ax.set_title(ttl, fontsize=9.0, fontweight="bold", color=col, pad=7)
        for sp in ax.spines.values():
            sp.set_edgecolor(col)
            sp.set_linewidth(1.8)
        ax.set_xticks([])
        ax.set_yticks([])

    fig.tight_layout(pad=0.9)
    _save_fig(fig, out_path)
    return {
        "r_mean": int(round(float(arr[:, :, 0].mean()))),
        "g_mean": int(round(float(arr[:, :, 1].mean()))),
        "b_mean": int(round(float(arr[:, :, 2].mean()))),
    }


def _plot_ready_batch(images_batch: np.ndarray, labels_batch: np.ndarray, out_path: Path) -> None:
    """Render 1 real verified tf.data batch (16 x 512 x 512 x 3) ready for model.fit()."""
    n_show = min(16, len(images_batch))
    fig, axes = plt.subplots(2, 8, figsize=(12.6, 4.45))
    for i, ax in enumerate(axes.flat):
        if i < n_show:
            ax.imshow(np.clip(images_batch[i], 0.0, 1.0))
            lbl = CLS_LABELS[int(labels_batch[i])]
            ax.set_title(f"y={int(labels_batch[i])} ({lbl})", fontsize=8.4, fontweight="bold", color=COLORS["dark"], pad=4)
            for sp in ax.spines.values():
                sp.set_edgecolor(COLORS["green"])
                sp.set_linewidth(1.2)
        ax.set_xticks([])
        ax.set_yticks([])

    fig.suptitle(
        f"1 Batch Nyata tf.data Siap model.fit() — shape={tuple(images_batch.shape)}, "
        f"dtype={images_batch.dtype}, range=[{images_batch.min():.2f}, {images_batch.max():.2f}] (Tanpa Augmentasi)",
        fontsize=11,
        fontweight="bold",
        color=COLORS["green_dark"],
        y=0.97,
    )
    fig.subplots_adjust(left=0.015, right=0.985, top=0.84, bottom=0.03, hspace=0.28, wspace=0.08)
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
    bright_vals: list[float] = []
    cont_vals: list[float] = []
    edge_vals: list[float] = []
    try:
        import cv2  # type: ignore
        has_cv2 = True
    except ImportError:
        has_cv2 = False

    for _, row_idx in df.iterrows():
        p = _src_img_path(row_idx)
        total_bytes += p.stat().st_size
        disk_hashes.append(_sha256_file(p))
        try:
            with Image.open(p) as im:
                im.verify()
            with Image.open(p) as im2:
                sizes_set.add(f"{im2.size[0]}x{im2.size[1]}")
                gray = np.asarray(im2.convert("L"), dtype=np.uint8)
                bright_vals.append(round(float(gray.mean()), 2))
                cont_vals.append(round(float(gray.std()), 2))
                if has_cv2:
                    edges = cv2.Canny(gray, 100, 200)
                else:
                    edges = np.asarray(Image.fromarray(gray).filter(ImageFilter.FIND_EDGES), dtype=np.uint8) > 38
                edge_vals.append(round(float(np.count_nonzero(edges)) / float(edges.size), 4))
        except Exception:
            corrupt_count += 1
            bright_vals.append(float(row_idx.get("brightness", 0.0)))
            cont_vals.append(float(row_idx.get("contrast", 0.0)))
            edge_vals.append(float(row_idx.get("edge_density", 0.0)))

    unique_hashes = len(set(disk_hashes))
    duplicate_count = len(disk_hashes) - unique_hashes
    df["disk_sha256"] = disk_hashes
    df["brightness"] = bright_vals
    df["contrast"] = cont_vals
    df["edge_density"] = edge_vals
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
        src_p = _src_img_path(row)
        thumb_rel = _save_square_thumb(src_p, f"thumb_{c}.jpg", size=240)
        with Image.open(src_p) as im_s:
            c_w, c_h = im_s.size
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
            "clean_size": f"{c_w}x{c_h}",
            "file_kb": round(src_p.stat().st_size / 1024.0, 1),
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
    # STAGE 4: EXPLORATORY DATA ANALYSIS (EDA DESKRIPTIF — SELURUH 343 FOTO)
    # -------------------------------------------------------------------------
    all_pol = df_sp[df_sp["kondisi"] == "polos"]
    all_ram = df_sp[df_sp["kondisi"] == "ramai"]
    eda_all = {
        "n_total": int(len(df_sp)),
        "polos": {
            "count": int(len(all_pol)),
            "brightness_mean": round(float(all_pol["brightness"].mean()), 1),
            "contrast_mean": round(float(all_pol["contrast"].mean()), 1),
            "edge_mean": round(float(all_pol["edge_density"].mean()), 4),
        },
        "ramai": {
            "count": int(len(all_ram)),
            "brightness_mean": round(float(all_ram["brightness"].mean()), 1),
            "contrast_mean": round(float(all_ram["contrast"].mean()), 1),
            "edge_mean": round(float(all_ram["edge_density"].mean()), 4),
        },
        "edge_ratio": round(float(all_ram["edge_density"].mean() / max(1e-6, all_pol["edge_density"].mean())), 2),
        "brightness_drop": round(float(all_pol["brightness"].mean() - all_ram["brightness"].mean()), 1),
    }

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
    _plot_eda_polos_vs_ramai(df_sp, ASSETS_DIR / "01_eda_polos_vs_ramai.png")

    # Export real thumbnail of quarantined IMG_7030.HEIC from raw zip (if present)
    quarantine_thumb_rel = ""
    raw_zip_candidates = [
        SESSION.material_dir / "dataset_frozen_raw.zip",
        SESSION.data_dir / "raw" / "Frozen final -20261209T045057Z-1-001.zip",
        ROOT_DIR / "Frozen final -20261209T045057Z-1-001.zip",
    ]
    raw_zip_path = next((p for p in raw_zip_candidates if p.exists()), None)
    if raw_zip_path and raw_zip_path.exists():
        try:
            import io
            import zipfile
            import pillow_heif

            pillow_heif.register_heif_opener()
            with zipfile.ZipFile(raw_zip_path, "r") as zf:
                q_members = [m for m in zf.namelist() if "IMG_7030" in m and m.lower().endswith(".heic") and not m.startswith("__MACOSX")]
                if q_members:
                    with Image.open(io.BytesIO(zf.read(q_members[0]))) as qim:
                        q_rgb = ImageOps.exif_transpose(qim).convert("RGB")
                        q_rgb.thumbnail((240, 240), Image.Resampling.LANCZOS)
                        q_rgb.save(ASSETS_DIR / "quarantine_img7030.jpg", quality=88)
                        quarantine_thumb_rel = "assets/P06/quarantine_img7030.jpg"
        except Exception:
            quarantine_thumb_rel = ""

    # -------------------------------------------------------------------------
    # STAGE 5: DATA PROCESSING (LETTERBOX 512x512 + TRAIN-ONLY RGB MEAN/STD)
    # -------------------------------------------------------------------------
    def _export_proc_variants(row_s: pd.Series, prefix: str) -> dict:
        with Image.open(_src_img_path(row_s)) as im:
            rgb = ImageOps.exif_transpose(im).convert("RGB")
            orig_w, orig_h = rgb.size
            # Natural aspect display thumbnail (3:4 portrait, no letterbox bars)
            disp = rgb.copy()
            disp.thumbnail((512, 512), Image.Resampling.LANCZOS)
            disp.save(ASSETS_DIR / f"{prefix}_orig.jpg", quality=92)
            # Stretched 512x512 (BAD)
            stretch = rgb.resize((IMG_SIZE, IMG_SIZE), Image.Resampling.BILINEAR)
            stretch.save(ASSETS_DIR / f"{prefix}_stretch.jpg", quality=92)
            # Letterbox 512x512 (GOOD)
            lb = ImageOps.pad(rgb, (IMG_SIZE, IMG_SIZE), color=PAD_COLOR, method=Image.Resampling.LANCZOS)
            lb.save(ASSETS_DIR / f"{prefix}_letterbox.jpg", quality=92)
            # Canny Edge map computed directly on unpadded 3:4 image (no artificial letterbox border lines)
            canny = _edge_map_rgb(disp)
            canny.save(ASSETS_DIR / f"{prefix}_canny.jpg", quality=92)
        return {
            "orig_size": f"{orig_w}x{orig_h}",
            "orig": f"assets/P06/{prefix}_orig.jpg",
            "stretch": f"assets/P06/{prefix}_stretch.jpg",
            "letterbox": f"assets/P06/{prefix}_letterbox.jpg",
            "canny": f"assets/P06/{prefix}_canny.jpg",
            "lb_array": np.asarray(lb, dtype=np.float32),
        }

    proc_polos = _export_proc_variants(elsa_polos_row, "proc_polos")
    proc_ramai = _export_proc_variants(elsa_run_row, "proc_ramai")
    rgb_io_meta = _plot_exif_rgb_io(_src_img_path(elsa_polos_row), ASSETS_DIR / "proc_exif_rgb_io.png")

    # Compute exact Train-only RGB channel mean & std on Train Letterbox images [0, 1]
    tr_sum = np.zeros(3, dtype=np.float64)
    tr_sq = np.zeros(3, dtype=np.float64)
    n_px_total = 0
    for _, row_tr in df_tr.iterrows():
        with Image.open(_src_img_path(row_tr)) as im:
            lb = ImageOps.pad(ImageOps.exif_transpose(im).convert("RGB"), (IMG_SIZE, IMG_SIZE), color=PAD_COLOR, method=Image.Resampling.LANCZOS)
            arr = np.asarray(lb, dtype=np.float64) / 255.0
            tr_sum += arr.sum(axis=(0, 1))
            tr_sq += (arr ** 2).sum(axis=(0, 1))
            n_px_total += IMG_SIZE * IMG_SIZE
    tr_mean = (tr_sum / n_px_total).tolist()
    tr_std = np.sqrt(np.maximum(1e-9, (tr_sq / n_px_total) - (tr_sum / n_px_total) ** 2)).tolist()

    # Extract real 3x3 patch from Elsa blue dress (scaled cleanly to IMG_SIZE, B channel) and render visual guide
    el_arr = proc_polos["lb_array"].astype(np.uint8)
    r0 = int(round(140 * IMG_SIZE / 224))
    c0 = int(round(104 * IMG_SIZE / 224))
    patch_rgb = el_arr[r0 : r0 + 3, c0 : c0 + 3, :]
    sample_px = patch_rgb[:, :, 2]  # Blue channel of Elsa's blue dress
    px_uint8 = [[int(sample_px[r, c]) for c in range(3)] for r in range(3)]
    px_01 = [[round(float(sample_px[r, c]) / 255.0, 2) for c in range(3)] for r in range(3)]

    from matplotlib.patches import Rectangle
    fig, axes = plt.subplots(1, 4, figsize=(12.4, 3.25))
    # Panel 1: Elsa photo with zoom box on blue dress
    axes[0].imshow(el_arr)
    axes[0].add_patch(Rectangle((c0 - 16, r0 - 16), 36, 36, fill=False, edgecolor="#EA4335", linewidth=2.4))
    axes[0].set_title(f"1. Foto Asli Elsa ({IMG_SIZE}x{IMG_SIZE})\nFokus 3x3 titik warna gaun", fontsize=9.2, fontweight="bold", color=COLORS["dark"], pad=7)
    # Panel 2: 3x3 color swatches + uint8 numbers
    axes[1].imshow(patch_rgb, interpolation="nearest")
    for rr in range(3):
        for cc in range(3):
            lum = float(patch_rgb[rr, cc].mean())
            tcol = "white" if lum < 145 else "#202124"
            axes[1].text(cc, rr, f"{px_uint8[rr][cc]}", ha="center", va="center", fontsize=11.5, fontweight="bold", color=tcol)
    axes[1].set_title("2. INPUT: Angka Warna [0..255]\n(Nilai kanal biru sebelum dibagi)", fontsize=9.2, fontweight="bold", color=COLORS["red_dark"], pad=7)
    # Panel 3: Exact same 3x3 color swatches + float32 [0.0, 1.0] numbers
    axes[2].imshow(patch_rgb, interpolation="nearest")
    for rr in range(3):
        for cc in range(3):
            lum = float(patch_rgb[rr, cc].mean())
            tcol = "white" if lum < 145 else "#202124"
            axes[2].text(cc, rr, f"{px_01[rr][cc]:.2f}", ha="center", va="center", fontsize=11.0, fontweight="bold", color=tcol)
    axes[2].set_title("3. OUTPUT: Dibagi 255 -> [0.0, 1.0]\n(Warna sama, angka mengecil)", fontsize=9.2, fontweight="bold", color=COLORS["green_dark"], pad=7)
    # Panel 4: Normalized photo preview
    axes[3].imshow(el_arr.astype(np.float32) / 255.0)
    axes[3].set_title("4. Foto Setelah Normalisasi\nTampilan SAMA, siap masuk CNN!", fontsize=9.2, fontweight="bold", color=COLORS["blue_dark"], pad=7)

    panel_colors = [COLORS["dark"], COLORS["red"], COLORS["green"], COLORS["blue"]]
    for ax_n, col_n in zip(axes, panel_colors):
        for sp_b in ax_n.spines.values():
            sp_b.set_edgecolor(col_n)
            sp_b.set_linewidth(2.0)
        ax_n.set_xticks([]); ax_n.set_yticks([])
    fig.tight_layout(pad=0.9)
    _save_fig(fig, ASSETS_DIR / "proc_pixel_norm_io.png")

    # -------------------------------------------------------------------------
    # STAGE 6: DATA AUGMENTATION (HIDDEN / DISABLED FOR THIS PROJECT STAGE)
    # -------------------------------------------------------------------------
    for stale_aug in list(ASSETS_DIR.glob("aug_*.jpg")) + [ASSETS_DIR / "02_augmentation_grid.png"]:
        stale_aug.unlink(missing_ok=True)

    # -------------------------------------------------------------------------
    # STAGE 7: DATASET FINAL — PHYSICAL EXPORT + tf.data VERIFICATION (NO AUG)
    # -------------------------------------------------------------------------
    if SPLIT_DIR.exists():
        shutil.rmtree(SPLIT_DIR)
    for sp_name in ("train", "val", "test"):
        for cls_name in CLASSES:
            (SPLIT_DIR / sp_name / cls_name).mkdir(parents=True, exist_ok=True)

    exported_rows: list[dict] = []
    for _, row in df_sp.iterrows():
        src = _src_img_path(row)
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

    export_mb = round(sum(p.stat().st_size for p in SPLIT_DIR.rglob("*.jpg")) / (1024 * 1024), 2)

    split_log_df = pd.DataFrame(exported_rows)
    split_log_path = SPLIT_DIR / "split_log.csv"
    split_log_df.to_csv(split_log_path, index=False)
    split_log_df.to_csv(RESULTS_DIR / "p06_split_log.csv", index=False)

    # Build real tf.data pipelines via Keras image_dataset_from_directory (NO augmentation yet)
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

    train_ds = raw_train_ds.map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE).cache().prefetch(AUTOTUNE)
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
    fig.suptitle(f"Audit Collection: {len(df)} Foto Valid | 0 Corrupt | 0 Duplikat SHA-256 | {df['sesi_foto'].nunique()} Lokasi Foto", fontsize=10.5, fontweight="bold", color=COLORS["blue_dark"], y=1.03)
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
    ax.set_title("Stratified Group Split (SEED=42): 0 Lokasi Terpecah | 0 Foto Duplikat", fontsize=10.2, fontweight="bold", color=COLORS["green_dark"], pad=8)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step3_split_audit.png")

    # HO Step 5: Stretch vs Letterbox 512x512 visual comparison
    fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.0))
    for ax, (fname, ttl, col) in zip(axes, [
        ("proc_polos_orig.jpg", f"Asli ({proc_polos['orig_size']} | 3:4)", COLORS["dark"]),
        ("proc_polos_stretch.jpg", f"Stretch {IMG_SIZE}x{IMG_SIZE} (Gepeng - Hindari)", COLORS["red_dark"]),
        ("proc_polos_letterbox.jpg", f"Letterbox {IMG_SIZE}x{IMG_SIZE} (Utuh - Pakai)", COLORS["green_dark"]),
    ]):
        ax.imshow(Image.open(ASSETS_DIR / fname))
        ax.set_title(ttl, fontsize=9.5, fontweight="bold", color=col)
        ax.set_xticks([]); ax.set_yticks([])
        for sp_b in ax.spines.values():
            sp_b.set_edgecolor(col); sp_b.set_linewidth(1.8)
    fig.suptitle(f"Data Processing: Letterbox {IMG_SIZE}×{IMG_SIZE} + Train-Only RGB Mean={[round(v, 3) for v in tr_mean]}", fontsize=10, fontweight="bold", color=COLORS["dark"], y=1.02)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step5_letterbox_compare.png")

    # HO Step 4: Numbered Grouping Gallery (Train / Valid / Test with counts & %)
    fig, axes = plt.subplots(3, 5, figsize=(12.6, 5.45))
    split_specs = [
        ("train", "1. TRAIN", "Target 70%", COLORS["blue_dark"], "#E8F0FE"),
        ("val", "2. VALID", "Target 20%", COLORS["yellow_dark"], "#FEF7E0"),
        ("test", "3. TEST", "Target 10%", COLORS["green_dark"], "#E6F4EA"),
    ]
    photo_num = 1
    for r_idx, (sp_key, sp_title, tgt_lbl, col, bg_col) in enumerate(split_specs):
        sub_sp = df_sp[df_sp["split"] == sp_key]
        s_m = splits_meta[sp_key]
        for c_idx, (c_name, c_lbl) in enumerate(zip(CLASSES, CLS_LABELS)):
            ax = axes[r_idx, c_idx]
            # Mix polos and ramai samples visibly across columns
            want_cond = "ramai" if (c_idx % 2 == 1) else "polos"
            cand = sub_sp[(sub_sp["kelas"] == c_name) & (sub_sp["kondisi"] == want_cond)]
            if len(cand) == 0:
                cand = sub_sp[sub_sp["kelas"] == c_name]
            row_s = cand.iloc[0]
            with Image.open(FROZEN_DIR / row_s["file"]) as im_g:
                sq = _center_crop_square(ImageOps.exif_transpose(im_g).convert("RGB")).resize((180, 180), Image.Resampling.LANCZOS)
            ax.imshow(sq)
            ax.text(
                8, 18, f"#{photo_num:02d}",
                fontsize=9.0, fontweight="bold", color="white",
                bbox={"boxstyle": "round,pad=0.22", "fc": col, "ec": "white", "lw": 0.9},
            )
            loc_idx = sorted(df_sp["sesi_foto"].unique()).index(str(row_s["sesi_foto"])) + 1
            ax.set_xlabel(f"{c_lbl} · Lok {loc_idx:02d} ({row_s['kondisi']})", fontsize=8.0, fontweight="bold", color=COLORS["dark"], labelpad=3)
            for sp_b in ax.spines.values():
                sp_b.set_edgecolor(col)
                sp_b.set_linewidth(1.8)
            ax.set_xticks([]); ax.set_yticks([])
            if c_idx == 0:
                ax.set_ylabel(
                    f"{sp_title}\n{s_m['total']} foto\n({s_m['pct']}% | {tgt_lbl})\n{len(s_m['sessions'])} lokasi",
                    fontsize=8.6, fontweight="bold", color=col, rotation=0, labelpad=48, va="center",
                    bbox={"boxstyle": "round,pad=0.35", "fc": bg_col, "ec": col, "lw": 1.2},
                )
            photo_num += 1
    fig.suptitle(
        f"Galeri Grouping Split (Target 70/20/10): Train {splits_meta['train']['total']} ({splits_meta['train']['pct']}%) · "
        f"Valid {splits_meta['val']['total']} ({splits_meta['val']['pct']}%) · Test {splits_meta['test']['total']} ({splits_meta['test']['pct']}%)",
        fontsize=10.6, fontweight="bold", color=COLORS["dark"], y=0.985,
    )
    fig.subplots_adjust(left=0.145, right=0.985, top=0.905, bottom=0.055, hspace=0.30, wspace=0.09)
    _save_fig(fig, ASSETS_DIR / "ho_step4_split_gallery.png")

    ready_manifest = {
        "project": "FrozenVision — Data Preparation (CRISP-DM Fase 1–3)",
        "methodology": "CRISP-DM (Cross-Industry Standard Process for Data Mining) — Phase 1 to Phase 3",
        "dataset_display_name": "FrozenVision Dataset",
        "seed": SEED,
        "img_size": IMG_SIZE,
        "batch_size": BATCH_SIZE,
        "classes": CLASSES,
        "total_images": int(len(df_sp)),
        "dataset_final_size_mb": export_mb,
        "target_split_ratio": {"train": 0.70, "val": 0.20, "test": 0.10},
        "quarantined_files": ds_summary.get("excluded_files", {"IMG_7030.HEIC": "Foto dinding kosong tanpa karakter figurin"}),
        "splits": {k: {"total": v["total"], "pct": v["pct"], "polos": v["polos"], "ramai": v["ramai"], "sessions": len(v["sessions"])} for k, v in splits_meta.items()},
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
            "enabled": False,
            "applied_to": [],
            "val_test_augmentation": False,
            "note": "Data augmentation dinonaktifkan pada tahap Data Preparation FrozenVision (diaktifkan saat tahap Modeling).",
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
        "material_folder": SESSION.dir_name,
        "material_rel_dir": f"courses/{SESSION.course_slug}/materials/{SESSION.dir_name}",
        "dataset_final_size_mb": export_mb,
        "seed": SEED,
        "img_size": IMG_SIZE,
        "batch_size": BATCH_SIZE,
        "total_images": int(len(df_sp)),
        "total_size_mb": round(total_bytes / (1024 * 1024), 2),
        "sessions_count": int(df_sp["sesi_foto"].nunique()),
        "classes": CLASSES,
        "class_labels": CLS_LABELS,
        "by_class": {c: int((df_sp["kelas"] == c).sum()) for c in CLASSES},
        "by_class_cond": {
            c: {
                "polos": int(((df_sp["kelas"] == c) & (df_sp["kondisi"] == "polos")).sum()),
                "ramai": int(((df_sp["kelas"] == c) & (df_sp["kondisi"] == "ramai")).sum()),
                "total": int((df_sp["kelas"] == c).sum()),
            }
            for c in CLASSES
        },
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
            "img": quarantine_thumb_rel,
        },
        "running_example": {
            "orig_file": str(elsa_run_row["orig_file"]),
            "clean_file": str(elsa_run_row["file"]),
            "kelas": "Elsa",
            "label_id": int(elsa_run_row["label_id"]),
            "kondisi": str(elsa_run_row["kondisi"]),
            "sesi_foto": str(elsa_run_row["sesi_foto"]),
            "orig_size": f"{int(elsa_run_row['orig_w'])}x{int(elsa_run_row['orig_h'])}",
            "clean_size": proc_ramai["orig_size"],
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
        "eda_all": eda_all,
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
            "train_mean": [round(v, 4) for v in tr_mean],
            "train_std": [round(v, 4) for v in tr_std],
            "patch_uint8": px_uint8,
            "patch_01": px_01,
            "rgb_io": rgb_io_meta,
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
