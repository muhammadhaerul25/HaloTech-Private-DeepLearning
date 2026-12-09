"""Generate real Dataset Frozen Final Model Selection (CNN Parameters & Hyperparameters),
Training (Train/Val/Test + Callbacks) & Evaluation assets for P05.

100% pure CNN (no other model architectures):
- Dynamically reads `data/frozen_v1/metadata.csv` (no hardcoded photo counts).
- SEED = 42 deterministic runs.
- Compares 5 CNN configurations differing in Parameters (filters/blocks/Flatten vs GAP/Dense)
  AND Hyperparameters (Learning Rate, Dropout, Head architecture).
- Performs leak-free Stratified Group Split by `sesi_foto` + SHA-256 duplicate audit (`train`, `val`, `test`).
- Evaluates one-shot on Test Set: Accuracy, Precision, Recall, F1-Score (Macro & Weighted),
  Confusion Matrix 5x5, and Polos vs Ramai breakdown.
- Exports `p05_data.json` + high-DPI Matplotlib PNG visuals to `materials/P05/assets/P05/`.
"""

from __future__ import annotations

import json
import os
import random
import shutil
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


def _confusion_matrix_np(y_true: np.ndarray, y_pred: np.ndarray, n_classes: int) -> np.ndarray:
    cm = np.zeros((n_classes, n_classes), dtype=np.int32)
    for t, p in zip(y_true, y_pred):
        cm[int(t), int(p)] += 1
    return cm


def _metrics_from_cm(cm: np.ndarray) -> dict:
    total = int(cm.sum())
    acc = float(np.trace(cm)) / total if total > 0 else 0.0
    per_cls = []
    supports = cm.sum(axis=1)
    for i in range(cm.shape[0]):
        tp = int(cm[i, i])
        fp = int(cm[:, i].sum() - tp)
        fn = int(cm[i, :].sum() - tp)
        tn = int(total - tp - fp - fn)
        p = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        r = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2.0 * p * r / (p + r)) if (p + r) > 0 else 0.0
        per_cls.append(
            {
                "support": int(supports[i]),
                "tp": tp,
                "fp": fp,
                "fn": fn,
                "tn": tn,
                "precision": p,
                "recall": r,
                "f1": f1,
            }
        )
    p_macro = float(np.mean([c["precision"] for c in per_cls]))
    r_macro = float(np.mean([c["recall"] for c in per_cls]))
    f1_macro = float(np.mean([c["f1"] for c in per_cls]))
    w = supports / max(1, total)
    p_weight = float(np.sum([w[i] * per_cls[i]["precision"] for i in range(len(per_cls))]))
    r_weight = float(np.sum([w[i] * per_cls[i]["recall"] for i in range(len(per_cls))]))
    f1_weight = float(np.sum([w[i] * per_cls[i]["f1"] for i in range(len(per_cls))]))
    return {
        "accuracy": acc,
        "precision_macro": p_macro,
        "recall_macro": r_macro,
        "f1_macro": f1_macro,
        "precision_weighted": p_weight,
        "recall_weighted": r_weight,
        "f1_weighted": f1_weight,
        "per_cls": per_cls,
    }


ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)

SESSION = get_session("P05")
FROZEN_DIR = SESSION.data_dir / "frozen_v1"
ASSETS_DIR = SESSION.assets_dir
RESULTS_DIR = SESSION.results_dir

CLASSES = ["anna", "elsa", "christoph", "olaf", "sven"]
CLS_LABELS = ["Anna", "Elsa", "Christoph", "Olaf", "Sven"]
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


def _save_fig(fig: plt.Figure, out_path: Path, dpi: int = 210) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(f"_tmp_{out_path.name}")
    fig.savefig(tmp, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    tmp.replace(out_path)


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


def _save_square_thumb(rel_file: str, out_name: str, size: int = 200) -> str:
    with Image.open(FROZEN_DIR / rel_file) as im:
        sq = _center_crop_square(ImageOps.exif_transpose(im).convert("RGB")).resize((size, size), Image.Resampling.LANCZOS)
        sq.save(ASSETS_DIR / out_name, quality=90)
    return f"assets/P05/{out_name}"


def _export_visual_examples(
    df_sp: pd.DataFrame,
    df_te: pd.DataFrame,
    y_te: np.ndarray,
    pred_te: np.ndarray,
    probs_te: np.ndarray,
) -> dict:
    """Export real Frozen photos for P05 bottom-up visual illustrations (same-session, split wadah, TP/FP/FN/TN, Polos/Ramai audit, Olaf Q&A)."""
    # 1. Real 3x3 patch from Elsa thumbnail (RGB channels + grayscale)
    elsa_im = Image.open(ASSETS_DIR / "thumb_elsa.jpg").convert("RGB").resize((24, 24), Image.Resampling.BILINEAR)
    arr_e = np.asarray(elsa_im, dtype=np.float32) / 255.0
    # Dress edge region around rows 11..14, cols 9..12
    patch_rgb = arr_e[11:14, 9:12, :]
    patch_r = [[round(float(patch_rgb[r, c, 0]), 2) for c in range(3)] for r in range(3)]
    patch_g = [[round(float(patch_rgb[r, c, 1]), 2) for c in range(3)] for r in range(3)]
    patch_b = [[round(float(patch_rgb[r, c, 2]), 2) for c in range(3)] for r in range(3)]
    patch_gray = [[round(float(0.299 * patch_rgb[r, c, 0] + 0.587 * patch_rgb[r, c, 1] + 0.114 * patch_rgb[r, c, 2]), 2) for c in range(3)] for r in range(3)]

    # 2. Same-session pair (2 real photos from the exact same sesi_foto & kelas)
    same_pair = None
    for pref_cls in ("elsa", "anna", "olaf", "christoph", "sven"):
        sub_c = df_sp[df_sp["kelas"] == pref_cls]
        for sesi_id, grp in sub_c.groupby("sesi_foto"):
            if len(grp) >= 2:
                r1, r2 = grp.iloc[0], grp.iloc[min(2, len(grp) - 1)]
                same_pair = {
                    "sesi": str(sesi_id),
                    "kelas": pref_cls.title(),
                    "kondisi": str(r1["kondisi"]),
                    "img1": _save_square_thumb(r1["file"], "same_sesi_1.jpg", 200),
                    "img2": _save_square_thumb(r2["file"], "same_sesi_2.jpg", 200),
                }
                break
        if same_pair:
            break

    # 3. Per-split real session thumbnails (1 polos + 1 ramai per split)
    split_thumbs = {}
    for sp_k in ("train", "val", "test"):
        sub_sp = df_sp[df_sp["split"] == sp_k]
        row_p = sub_sp[sub_sp["kondisi"] == "polos"].iloc[0]
        row_r = sub_sp[sub_sp["kondisi"] == "ramai"].iloc[0]
        split_thumbs[sp_k] = {
            "polos": {
                "img": _save_square_thumb(row_p["file"], f"split_{sp_k}_polos.jpg", 180),
                "sesi": str(row_p["sesi_foto"]),
                "kelas": str(row_p["kelas"]).title(),
            },
            "ramai": {
                "img": _save_square_thumb(row_r["file"], f"split_{sp_k}_ramai.jpg", 180),
                "sesi": str(row_r["sesi_foto"]),
                "kelas": str(row_r["kelas"]).title(),
            },
        }

    # Helper to package a Test Set sample row
    def _pkg_te(idx_i: int, out_name: str, size: int = 190) -> dict:
        row_t = df_te.iloc[idx_i]
        yt_i = int(y_te[idx_i])
        yp_i = int(pred_te[idx_i])
        conf = round(float(probs_te[idx_i, yp_i]) * 100.0, 1)
        return {
            "img": _save_square_thumb(row_t["file"], out_name, size),
            "true_kelas": CLASSES[yt_i],
            "true_label": CLS_LABELS[yt_i],
            "pred_kelas": CLASSES[yp_i],
            "pred_label": CLS_LABELS[yp_i],
            "conf_pct": conf,
            "kondisi": str(row_t["kondisi"]),
            "sesi": str(row_t["sesi_foto"]),
            "correct": yt_i == yp_i,
        }

    # 4. Christoph TP / FP / FN / TN real Test Set photos
    chr_idx = CLASSES.index("christoph")
    tp_idxs = [i for i in range(len(df_te)) if y_te[i] == chr_idx and pred_te[i] == chr_idx]
    fp_idxs = [i for i in range(len(df_te)) if y_te[i] != chr_idx and pred_te[i] == chr_idx]
    fn_idxs = [i for i in range(len(df_te)) if y_te[i] == chr_idx and pred_te[i] != chr_idx]
    tn_idxs = [i for i in range(len(df_te)) if y_te[i] != chr_idx and pred_te[i] != chr_idx and y_te[i] == pred_te[i]]
    if not tn_idxs:
        tn_idxs = [i for i in range(len(df_te)) if y_te[i] != chr_idx and pred_te[i] != chr_idx]

    tp_pick = max(tp_idxs, key=lambda i: probs_te[i, pred_te[i]]) if tp_idxs else 0
    fp_pick = max(fp_idxs, key=lambda i: probs_te[i, pred_te[i]]) if fp_idxs else 0
    fn_pick = max(fn_idxs, key=lambda i: probs_te[i, pred_te[i]]) if fn_idxs else 0
    tn_pick = max(tn_idxs, key=lambda i: probs_te[i, pred_te[i]]) if tn_idxs else 0
    chr_outcomes = {
        "tp": _pkg_te(tp_pick, "eval_chr_tp.jpg"),
        "fp": _pkg_te(fp_pick, "eval_chr_fp.jpg"),
        "fn": _pkg_te(fn_pick, "eval_chr_fn.jpg"),
        "tn": _pkg_te(tn_pick, "eval_chr_tn.jpg"),
    }

    # 5. Polos vs Ramai real Test Set audit grid (3 Polos + 3 Ramai, diverse classes)
    def _pick_diverse(cand_idxs: list[int], k: int = 3) -> list[int]:
        picked: list[int] = []
        seen_cls: set[int] = set()
        for i in sorted(cand_idxs, key=lambda j: float(probs_te[j, pred_te[j]]), reverse=True):
            if int(y_te[i]) not in seen_cls:
                picked.append(i)
                seen_cls.add(int(y_te[i]))
            if len(picked) == k:
                break
        for i in cand_idxs:
            if len(picked) >= k:
                break
            if i not in picked:
                picked.append(i)
        return picked[:k]

    polos_ok = [i for i in range(len(df_te)) if df_te.iloc[i]["kondisi"] == "polos" and y_te[i] == pred_te[i]]
    polos_all = [i for i in range(len(df_te)) if df_te.iloc[i]["kondisi"] == "polos"]
    ramai_err = [i for i in range(len(df_te)) if df_te.iloc[i]["kondisi"] == "ramai" and y_te[i] != pred_te[i]]
    ramai_all = [i for i in range(len(df_te)) if df_te.iloc[i]["kondisi"] == "ramai"]

    audit_polos = [
        _pkg_te(idx_i, f"audit_polos_{k+1}.jpg", 180)
        for k, idx_i in enumerate(_pick_diverse(polos_ok if len(polos_ok) >= 3 else polos_all, 3))
    ]
    audit_ramai = [
        _pkg_te(idx_i, f"audit_ramai_{k+1}.jpg", 180)
        for k, idx_i in enumerate(_pick_diverse(ramai_err if len(ramai_err) >= 3 else ramai_all, 3))
    ]

    # 6. Olaf Q&A #4 real Test Set photos (2 TP Olaf + 3 FP mistaken for Olaf)
    olaf_idx = CLASSES.index("olaf")
    olaf_tp_idxs = [i for i in range(len(df_te)) if y_te[i] == olaf_idx and pred_te[i] == olaf_idx]
    olaf_fp_idxs = [i for i in range(len(df_te)) if y_te[i] != olaf_idx and pred_te[i] == olaf_idx]
    olaf_qa = {
        "tp": [_pkg_te(idx_i, f"qa_olaf_tp_{k+1}.jpg", 150) for k, idx_i in enumerate(_pick_diverse(olaf_tp_idxs, 2))],
        "fp": [_pkg_te(idx_i, f"qa_olaf_fp_{k+1}.jpg", 150) for k, idx_i in enumerate(_pick_diverse(olaf_fp_idxs, 3))],
    }

    return {
        "elsa_patch_3x3": {"gray": patch_gray, "r": patch_r, "g": patch_g, "b": patch_b},
        "same_session": same_pair,
        "split_thumbs": split_thumbs,
        "chr_outcomes": chr_outcomes,
        "audit_polos": audit_polos,
        "audit_ramai": audit_ramai,
        "olaf_qa": olaf_qa,
    }


def build_thumbnails(df: pd.DataFrame) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for cls in CLASSES:
        row_p = df[(df["kelas"] == cls) & (df["kondisi"] == "polos")].iloc[0]
        with Image.open(FROZEN_DIR / row_p["file"]) as im:
            sq = _center_crop_square(ImageOps.exif_transpose(im).convert("RGB")).resize((220, 220), Image.Resampling.LANCZOS)
            sq.save(ASSETS_DIR / f"thumb_{cls}.jpg", quality=92)
    for cls in ("elsa", "olaf"):
        row_r = df[(df["kelas"] == cls) & (df["kondisi"] == "ramai")].iloc[0]
        with Image.open(FROZEN_DIR / row_r["file"]) as im:
            sq = _center_crop_square(ImageOps.exif_transpose(im).convert("RGB")).resize((220, 220), Image.Resampling.LANCZOS)
            sq.save(ASSETS_DIR / f"thumb_{cls}_ramai.jpg", quality=92)


def compute_stratified_group_split(df: pd.DataFrame) -> pd.DataFrame:
    """Deterministic ~60/20/20 stratified group split grouped strictly by `sesi_foto`,
    ensuring ALL 5 classes AND both `polos` & `ramai` conditions appear in Train, Val, and Test.
    """
    df_sp = df.copy()
    sesi_list = sorted(df_sp["sesi_foto"].unique())
    n_tot = len(df_sp)
    if len(sesi_list) < 6:
        rng = np.random.default_rng(SEED)
        sh = list(sesi_list)
        rng.shuffle(sh)
        m = {s: ("val" if i == 0 else ("test" if i == 1 else "train")) for i, s in enumerate(sh)}
        df_sp["split"] = df_sp["sesi_foto"].map(m)
        return df_sp

    rng = np.random.default_rng(SEED)
    g_dist = np.array([(df_sp["kelas"] == c).sum() / n_tot for c in CLASSES], dtype=float)
    g_pol = float((df_sp["kondisi"] == "polos").mean())
    sesi_polos = [s for s in sesi_list if (df_sp.loc[df_sp["sesi_foto"] == s, "kondisi"] == "polos").any()]
    sesi_ramai = [s for s in sesi_list if (df_sp.loc[df_sp["sesi_foto"] == s, "kondisi"] == "ramai").any()]

    best_map, best_err = {}, float("inf")
    for _ in range(1500):
        sp_p = list(sesi_polos)
        sp_r = list(sesi_ramai)
        rng.shuffle(sp_p)
        rng.shuffle(sp_r)
        m = {s: "train" for s in sesi_list}
        m[sp_p[0]], m[sp_p[1]] = "val", "test"
        if len(sp_r) >= 3:
            m[sp_r[0]], m[sp_r[1]] = "val", "test"
        splits_col = df_sp["sesi_foto"].map(m)
        c_tr = int((splits_col == "train").sum())
        c_va = int((splits_col == "val").sum())
        c_te = int((splits_col == "test").sum())
        if c_tr < int(0.50 * n_tot) or min(c_va, c_te) < int(0.15 * n_tot):
            continue
        ok = True
        for sp_k in ("train", "val", "test"):
            sub = df_sp[splits_col == sp_k]
            if sub["kelas"].nunique() < len(CLASSES) or sub["kondisi"].nunique() < 2:
                ok = False
                break
        if not ok:
            continue
        err = abs(c_tr / n_tot - 0.60) * 1.5 + abs(c_va / n_tot - 0.20) + abs(c_te / n_tot - 0.20)
        for sp_k in ("train", "val", "test"):
            sub = df_sp[splits_col == sp_k]
            dist = np.array([(sub["kelas"] == c).sum() / len(sub) for c in CLASSES], dtype=float)
            pol = float((sub["kondisi"] == "polos").mean())
            err += float(np.abs(dist - g_dist).sum()) * 1.5 + abs(pol - g_pol) * 0.4
        if err < best_err:
            best_err = err
            best_map = m

    df_sp["split"] = df_sp["sesi_foto"].map(best_map)
    return df_sp


def _count_params(model: tf.keras.Model) -> tuple[int, int, int]:
    tot = int(model.count_params())
    trn = int(sum(int(np.prod(w.shape)) for w in model.trainable_weights))
    non_trn = tot - trn
    return tot, trn, non_trn


def _measure_latency_ms(model: tf.keras.Model, sample_1: np.ndarray, runs: int = 8) -> float:
    _ = model(sample_1, training=False)
    t0 = time.perf_counter()
    for _ in range(runs):
        _ = model(sample_1, training=False)
    return round((time.perf_counter() - t0) / runs * 1000.0, 1)


def _build_cnn_variant(
    filters: tuple[int, ...],
    dense_units: int,
    dropout_rate: float = 0.0,
    use_gap: bool = True,
    name: str = "CNN",
) -> tf.keras.Model:
    """Build a pure standard CNN architecture parameterized by filters, pooling head, dropout, and dense units."""
    inp = tf.keras.Input(shape=(224, 224, 3), name="input_foto")
    x = tf.keras.layers.Resizing(96, 96, name="resize_96")(inp)
    x = tf.keras.layers.Rescaling(1.0 / 255.0, name="rescale_0_1")(x)
    for i, f in enumerate(filters, start=1):
        x = tf.keras.layers.Conv2D(f, 3, padding="same", activation="relu", name=f"conv_{i}")(x)
        x = tf.keras.layers.MaxPooling2D(2, name=f"pool_{i}")(x)
    x = tf.keras.layers.GlobalAveragePooling2D(name="gap")(x) if use_gap else tf.keras.layers.Flatten(name="flatten")(x)
    if dropout_rate > 0:
        x = tf.keras.layers.Dropout(dropout_rate, name="dropout")(x)
    x = tf.keras.layers.Dense(dense_units, activation="relu", name="dense_hidden")(x)
    out = tf.keras.layers.Dense(len(CLASSES), activation="softmax", name="output_5")(x)
    return tf.keras.Model(inp, out, name=name)


def run_experiments() -> dict:
    df = pd.read_csv(FROZEN_DIR / "metadata.csv")
    build_thumbnails(df)
    df_sp = compute_stratified_group_split(df)

    h_tr = set(df_sp.loc[df_sp["split"] == "train", "sha256"])
    h_va = set(df_sp.loc[df_sp["split"] == "val", "sha256"])
    h_te = set(df_sp.loc[df_sp["split"] == "test", "sha256"])
    hash_overlap = len(h_tr & h_va) + len(h_tr & h_te) + len(h_va & h_te)

    s_tr = set(df_sp.loc[df_sp["split"] == "train", "sesi_foto"])
    s_va = set(df_sp.loc[df_sp["split"] == "val", "sesi_foto"])
    s_te = set(df_sp.loc[df_sp["split"] == "test", "sesi_foto"])
    sesi_overlap = len(s_tr & s_va) + len(s_tr & s_te) + len(s_va & s_te)

    df_sp[["file", "kelas", "kondisi", "sesi_foto", "sha256", "split"]].to_csv(
        ASSETS_DIR / "split_log_p05.csv", index=False
    )

    imgs = np.stack([np.asarray(_open_pad_224(FROZEN_DIR / f), dtype=np.float32) for f in df_sp["file"]], axis=0)
    cls_to_idx = {c: i for i, c in enumerate(CLASSES)}
    y_all = np.array([cls_to_idx[c] for c in df_sp["kelas"]], dtype=np.int32)

    m_tr = (df_sp["split"] == "train").to_numpy()
    m_va = (df_sp["split"] == "val").to_numpy()
    m_te = (df_sp["split"] == "test").to_numpy()

    x_tr, y_tr = imgs[m_tr], y_all[m_tr]
    x_va, y_va = imgs[m_va], y_all[m_va]
    x_te, y_te = imgs[m_te], y_all[m_te]
    df_te = df_sp[m_te].reset_index(drop=True)

    specs = [
        {
            "key": "cnn_kecil",
            "label": "CNN Kecil (2 Blok · GAP)",
            "short": "CNN Kecil\n(2 Blok GAP)",
            "arch_desc": "2 Blok Conv(16→32) + GAP + Dense(16)",
            "hyper_desc": "LR=1e-3 | Dropout=0.0 | Batch=16",
            "filters": (16, 32),
            "dense_units": 16,
            "dropout": 0.0,
            "use_gap": True,
            "lr": 1e-3,
            "epochs": 35,
            "batch_size": 16,
            "note": "Kapasitas terlalu mini (5.701 params) — gagal menangkap bentuk karakter (Underfitting).",
        },
        {
            "key": "cnn_bad_lr",
            "label": "CNN Sedang (LR=1e-2 Terlalu Besar)",
            "short": "CNN Sedang\n(LR=1e-2)",
            "arch_desc": "3 Blok Conv(32→64→128) + GAP + Dense(64)",
            "hyper_desc": "LR=1e-2 (terlalu besar) | Dropout=0.3 | Batch=16",
            "filters": (32, 64, 128),
            "dense_units": 64,
            "dropout": 0.30,
            "use_gap": True,
            "lr": 1e-2,
            "epochs": 24,
            "batch_size": 16,
            "note": "Jumlah Parameter sama persis dengan CNN Sedang GAP, tetapi Hyperparameter LR=1e-2 terlalu liar sehingga gagal konvergen!",
        },
        {
            "key": "cnn_sedang_gap",
            "label": "CNN Sedang · GAP (LR=1e-3)",
            "short": "CNN Sedang\n(GAP LR=1e-3)",
            "arch_desc": "3 Blok Conv(32→64→128) + GAP + Dense(64)",
            "hyper_desc": "LR=1e-3 | Dropout=0.3 | Batch=16",
            "filters": (32, 64, 128),
            "dense_units": 64,
            "dropout": 0.30,
            "use_gap": True,
            "lr": 1e-3,
            "epochs": 35,
            "batch_size": 16,
            "note": "Sangat ringan (101.829 params, 0,39 MB), dan perbaikan LR menaikkan Val dibanding LR=1e-2, namun GAP merata-ratakan posisi spasial.",
        },
        {
            "key": "cnn_sweet_flat",
            "label": "CNN 3 Blok · Flatten (LR=1e-3)",
            "short": "CNN 3 Blok\n(Flatten)",
            "arch_desc": "3 Blok Conv(32→64→128) + Flatten + Dense(128)",
            "hyper_desc": "LR=1e-3 | Flatten Head | Batch=16",
            "filters": (32, 64, 128),
            "dense_units": 128,
            "dropout": 0.0,
            "use_gap": False,
            "lr": 1e-3,
            "epochs": 35,
            "batch_size": 16,
            "note": "Sweet Spot CNN Biasa: menjaga peta posisi spasial lewat Flatten(128) dengan ukuran masih ringkas (9,36 MB) -> Val Acc tertinggi!",
        },
        {
            "key": "cnn_raksasa",
            "label": "CNN Raksasa (Flatten + Dense 512)",
            "short": "CNN Raksasa\n(Dense 512)",
            "arch_desc": "3 Blok Conv(32→64→128) + Flatten + Dense(512)",
            "hyper_desc": "LR=1e-3 | Dropout=0.0 | Dense(512)",
            "filters": (32, 64, 128),
            "dense_units": 512,
            "dropout": 0.0,
            "use_gap": False,
            "lr": 1e-3,
            "epochs": 25,
            "batch_size": 16,
            "note": "Terlalu banyak parameter bebas (9,53 juta params, 36,37 MB) untuk dataset kecil -> cepat menghafal Train & turun di Val (Overfitting)!",
        },
    ]

    print("1/4 Melatih & Mengukur Parameters + Hyperparameters 5 Kandidat CNN Biasa (SEED=42)...", flush=True)
    candidates = []
    trained_models = {}
    histories = {}
    sample_1 = x_tr[:1]

    def _fmt_hist(h) -> dict:
        return {
            "epochs": list(range(1, len(h.history["loss"]) + 1)),
            "train_loss": [round(float(x), 4) for x in h.history["loss"]],
            "val_loss": [round(float(x), 4) for x in h.history["val_loss"]],
            "train_acc": [round(float(x) * 100.0, 1) for x in h.history["accuracy"]],
            "val_acc": [round(float(x) * 100.0, 1) for x in h.history["val_accuracy"]],
            "best_epoch": int(np.argmin(h.history["val_loss"]) + 1),
        }

    for sp_cfg in specs:
        tf.keras.utils.set_random_seed(SEED)
        mdl = _build_cnn_variant(
            filters=sp_cfg["filters"],
            dense_units=sp_cfg["dense_units"],
            dropout_rate=sp_cfg["dropout"],
            use_gap=sp_cfg["use_gap"],
            name=sp_cfg["key"],
        )
        tot, trn, non_trn = _count_params(mdl)
        size_mb = round(tot * 4.0 / (1024.0 * 1024.0), 2)
        lat_ms = _measure_latency_ms(mdl, sample_1)

        mdl.compile(
            optimizer=tf.keras.optimizers.Adam(sp_cfg["lr"]),
            loss="sparse_categorical_crossentropy",
            metrics=["accuracy"],
        )
        cb = [
            tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=8, restore_best_weights=True),
            tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=3, min_lr=1e-5),
        ]
        t0 = time.perf_counter()
        h = mdl.fit(
            x_tr,
            y_tr,
            validation_data=(x_va, y_va),
            epochs=sp_cfg["epochs"],
            batch_size=sp_cfg["batch_size"],
            callbacks=cb,
            verbose=0,
        )
        dt = round(time.perf_counter() - t0, 1)
        _, va_acc = mdl.evaluate(x_va, y_va, verbose=0)
        _, tr_acc = mdl.evaluate(x_tr, y_tr, verbose=0)
        va_acc_pct = round(float(va_acc) * 100.0, 1)
        tr_acc_pct = round(float(tr_acc) * 100.0, 1)

        trained_models[sp_cfg["key"]] = mdl
        histories[sp_cfg["key"]] = _fmt_hist(h)
        candidates.append(
            {
                "key": sp_cfg["key"],
                "label": sp_cfg["label"],
                "short": sp_cfg["short"],
                "arch_desc": sp_cfg["arch_desc"],
                "hyper_desc": sp_cfg["hyper_desc"],
                "lr": sp_cfg["lr"],
                "dropout": sp_cfg["dropout"],
                "batch_size": sp_cfg["batch_size"],
                "head_type": "GAP" if sp_cfg["use_gap"] else "Flatten",
                "total_params": tot,
                "trainable_params": trn,
                "non_trainable_params": non_trn,
                "size_mb": size_mb,
                "latency_ms": lat_ms,
                "layers": len(mdl.layers),
                "val_acc": va_acc_pct,
                "train_acc": tr_acc_pct,
                "train_time_sec": dt,
                "note": sp_cfg["note"],
            }
        )
        print(f"  - {sp_cfg['label']:36s} | params={trn:9,d} ({size_mb:5.2f} MB) | Val={va_acc_pct:5.1f}% | Train={tr_acc_pct:5.1f}% | {dt}s", flush=True)

    # Pure Validation Selection: highest val_acc, tie-break smallest trainable_params
    best_cand = max(candidates, key=lambda c: (c["val_acc"], -c["trainable_params"]))
    winner_key = best_cand["key"]
    winner_label = best_cand["label"]
    winner_model = trained_models[winner_key]
    for row in candidates:
        row["selected"] = (row["key"] == winner_key)

    print(f"2/4 Pemenang Model Selection pada Validation Set ({len(df_sp[m_va])} foto): {winner_label} ({best_cand['val_acc']}%)")
    print(f"3/4 Evaluasi SEKALI pada Test Set ({len(df_te)} foto) memakai pemenang Val: {winner_label}...")

    probs_te = winner_model.predict(x_te, verbose=0)
    pred_te = np.argmax(probs_te, axis=1)
    cm = _confusion_matrix_np(y_te, pred_te, len(CLASSES))
    rep_all = _metrics_from_cm(cm)

    def _compute_subset_metrics(mask_bool: np.ndarray) -> dict:
        yt = y_te[mask_bool]
        yp = pred_te[mask_bool]
        cm_sub = _confusion_matrix_np(yt, yp, len(CLASSES))
        m_sub = _metrics_from_cm(cm_sub)
        return {
            "count": int(mask_bool.sum()),
            "accuracy": round(m_sub["accuracy"] * 100.0, 1),
            "precision_macro": round(m_sub["precision_macro"] * 100.0, 1),
            "recall_macro": round(m_sub["recall_macro"] * 100.0, 1),
            "f1_macro": round(m_sub["f1_macro"] * 100.0, 1),
            "precision_weighted": round(m_sub["precision_weighted"] * 100.0, 1),
            "recall_weighted": round(m_sub["recall_weighted"] * 100.0, 1),
            "f1_weighted": round(m_sub["f1_weighted"] * 100.0, 1),
            "cm": cm_sub.tolist(),
        }

    mask_polos = (df_te["kondisi"] == "polos").to_numpy()
    mask_ramai = (df_te["kondisi"] == "ramai").to_numpy()

    eval_all = _compute_subset_metrics(np.ones(len(df_te), dtype=bool))
    eval_polos = _compute_subset_metrics(mask_polos)
    eval_ramai = _compute_subset_metrics(mask_ramai)

    # Underfit / Accuracy-Paradox diagnostic on weak baseline (cnn_kecil)
    weak_model = trained_models["cnn_kecil"]
    pred_weak_te = np.argmax(weak_model.predict(x_te, verbose=0), axis=1)
    cm_weak = _confusion_matrix_np(y_te, pred_weak_te, len(CLASSES))
    m_weak_eval = _metrics_from_cm(cm_weak)
    weak_te_acc = round(m_weak_eval["accuracy"] * 100.0, 1)
    weak_te_f1m = round(m_weak_eval["f1_macro"] * 100.0, 1)
    cm_weak_te = cm_weak.tolist()

    per_class_metrics = []
    for idx, cls in enumerate(CLASSES):
        r_cls = rep_all["per_cls"][idx]
        per_class_metrics.append(
            {
                "kelas": cls,
                "label": CLS_LABELS[idx],
                "support": r_cls["support"],
                "tp": r_cls["tp"],
                "fp": r_cls["fp"],
                "fn": r_cls["fn"],
                "tn": r_cls["tn"],
                "precision": round(r_cls["precision"] * 100.0, 1),
                "recall": round(r_cls["recall"] * 100.0, 1),
                "f1_score": round(r_cls["f1"] * 100.0, 1),
            }
        )

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(candidates)[
        ["label", "total_params", "trainable_params", "size_mb", "latency_ms", "lr", "dropout", "head_type", "train_acc", "val_acc", "selected"]
    ].to_csv(RESULTS_DIR / "p05_model_selection.csv", index=False)
    pd.DataFrame(per_class_metrics).to_csv(RESULTS_DIR / "p05_eval_report.csv", index=False)

    print("4/4 Mengekspor foto contoh nyata & grafik inti untuk slide & Hands-On P05...")
    visual_examples = _export_visual_examples(df_sp, df_te, y_te, pred_te, probs_te)
    _plot_all_figures(df_sp, candidates, histories, cm, eval_all, eval_polos, eval_ramai, per_class_metrics, winner_key, winner_label)

    split_summary = {}
    for sp_name in ("train", "val", "test"):
        sub = df_sp[df_sp["split"] == sp_name]
        split_summary[sp_name] = {
            "total": int(len(sub)),
            "polos": int((sub["kondisi"] == "polos").sum()),
            "ramai": int((sub["kondisi"] == "ramai").sum()),
            "sesi": sorted(sub["sesi_foto"].unique().tolist()),
            "per_class": {c: int((sub["kelas"] == c).sum()) for c in CLASSES},
        }

    return {
        "session": "P05",
        "total_images": int(len(df_sp)),
        "classes": CLASSES,
        "class_labels": CLS_LABELS,
        "condition_counts": {
            "polos": int((df_sp["kondisi"] == "polos").sum()),
            "ramai": int((df_sp["kondisi"] == "ramai").sum()),
        },
        "splits": split_summary,
        "anti_leakage": {
            "hash_overlap": hash_overlap,
            "sesi_overlap": sesi_overlap,
            "unique_sessions": int(df_sp["sesi_foto"].nunique()),
        },
        "candidates": candidates,
        "winner": {
            "key": winner_key,
            "label": winner_label,
            "val_acc": best_cand["val_acc"],
            "test_acc": eval_all["accuracy"],
            "test_f1_macro": eval_all["f1_macro"],
            "test_f1_weighted": eval_all["f1_weighted"],
        },
        "histories": histories,
        "visual_examples": visual_examples,
        "test_eval": {
            "all": eval_all,
            "polos": eval_polos,
            "ramai": eval_ramai,
            "polos_ramai_gap_pp": round(eval_polos["accuracy"] - eval_ramai["accuracy"], 1),
            "per_class": per_class_metrics,
            "weak_compare": {
                "key": "cnn_kecil",
                "label": candidates[0]["label"],
                "test_acc": weak_te_acc,
                "test_f1_macro": weak_te_f1m,
                "cm": cm_weak_te,
            },
        },
    }


def _plot_all_figures(
    df_sp: pd.DataFrame,
    candidates: list[dict],
    histories: dict,
    cm: np.ndarray,
    eval_all: dict,
    eval_polos: dict,
    eval_ramai: dict,
    per_class: list[dict],
    winner_key: str,
    winner_label: str,
) -> None:
    # Clean up redundant theory comparison charts that are replaced by photo/diagram illustrations
    for stale_png in ("01_model_selection_params.png", "02_train_val_test_splits.png", "05_eval_polos_vs_ramai.png"):
        stale_p = ASSETS_DIR / stale_png
        if stale_p.exists():
            stale_p.unlink()

    names_short = [c["short"] for c in candidates]
    bar_cols = [COLORS["red"], COLORS["yellow"], COLORS["blue"], COLORS["green"], COLORS["purple"]]

    fig, ax = plt.subplots(figsize=(7.6, 3.0))
    bars = ax.bar(names_short, [c["size_mb"] for c in candidates], color=bar_cols, width=0.54, edgecolor=COLORS["dark"], linewidth=0.8)
    ax.set_ylabel("Ukuran Bobot (MB)", fontsize=9.5, fontweight="bold")
    ax.set_title("Perbandingan Ukuran & Total Parameters 5 Kandidat CNN Biasa", fontsize=10.5, fontweight="bold")
    ax.set_ylim(0, max(c["size_mb"] for c in candidates) * 1.24)
    ax.grid(axis="y", ls="--", alpha=0.35)
    for b, c in zip(bars, candidates):
        p_txt = f"{c['total_params']/1e6:.2f}M" if c["total_params"] >= 1e6 else f"{c['total_params']//1000}K"
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.7, f"{c['size_mb']} MB\n({p_txt})", ha="center", va="bottom", fontsize=8.3, fontweight="bold")
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step1_model_candidates.png")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.4), gridspec_kw={"width_ratios": [1.3, 1.0]})
    x = np.arange(len(CLASSES))
    w = 0.25
    tr_cnt = [int(((df_sp["split"] == "train") & (df_sp["kelas"] == c)).sum()) for c in CLASSES]
    va_cnt = [int(((df_sp["split"] == "val") & (df_sp["kelas"] == c)).sum()) for c in CLASSES]
    te_cnt = [int(((df_sp["split"] == "test") & (df_sp["kelas"] == c)).sum()) for c in CLASSES]
    ax1.bar(x - w, tr_cnt, width=w, color=COLORS["blue"], label=f"Train (n={sum(tr_cnt)})")
    ax1.bar(x, va_cnt, width=w, color=COLORS["yellow"], label=f"Val (n={sum(va_cnt)})")
    ax1.bar(x + w, te_cnt, width=w, color=COLORS["green"], label=f"Test (n={sum(te_cnt)})")
    ax1.set_xticks(x)
    ax1.set_xticklabels(CLS_LABELS, fontsize=9.5, fontweight="bold")
    ax1.set_ylim(0, max(tr_cnt) * 1.28)
    ax1.set_ylabel("Jumlah Foto", fontsize=9.5, fontweight="bold")
    ax1.set_title("Distribusi Kelas per Split (Group Split per sesi_foto)", fontsize=10.3, fontweight="bold")
    ax1.grid(axis="y", ls="--", alpha=0.35)
    ax1.legend(fontsize=8.6, ncol=3, loc="upper center")

    sp_names = ["Train", "Val", "Test"]
    polos_c = [int(((df_sp["split"] == k.lower()) & (df_sp["kondisi"] == "polos")).sum()) for k in sp_names]
    ramai_c = [int(((df_sp["split"] == k.lower()) & (df_sp["kondisi"] == "ramai")).sum()) for k in sp_names]
    ax2.bar(sp_names, polos_c, color="#A8DAB5", edgecolor=COLORS["green_dark"], label="Polos")
    ax2.bar(sp_names, ramai_c, bottom=polos_c, color="#F6AEA9", edgecolor=COLORS["red_dark"], label="Ramai")
    ax2.set_ylabel("Jumlah Foto", fontsize=9.5, fontweight="bold")
    ax2.set_title("Komposisi Polos vs Ramai (0 Leakage Sesi/Hash)", fontsize=10.3, fontweight="bold")
    ax2.grid(axis="y", ls="--", alpha=0.35)
    ax2.legend(fontsize=8.8)
    for idx_s in range(3):
        tot_s = polos_c[idx_s] + ramai_c[idx_s]
        ax2.text(idx_s, tot_s + 2.5, f"Total {tot_s}\n({polos_c[idx_s]}P / {ramai_c[idx_s]}R)", ha="center", fontsize=8.3, fontweight="bold")
    ax2.set_ylim(0, max(p + r for p, r in zip(polos_c, ramai_c)) * 1.24)
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step2_split_dist.png")

    # Simplified, ultra-clean training curve for S19 & Hands-On Step 3: Winner Train vs Val ONLY + Best Checkpoint & Overfit Zone
    h_win = histories[winner_key]
    ep_w = h_win["epochs"]
    be_w = h_win["best_epoch"]
    be_idx = be_w - 1

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.35))
    ax1.axvspan(be_w, ep_w[-1], color="#FCE8E6", alpha=0.55, label=f"Zona Overfitting (Ep {be_w+1}–{ep_w[-1]})")
    ax1.plot(ep_w, h_win["train_loss"], "--o", ms=4.2, lw=2.0, color=COLORS["blue"], label="Train Loss (turun terus)")
    ax1.plot(ep_w, h_win["val_loss"], "-s", ms=4.8, lw=2.5, color=COLORS["red"], label="Validation Loss (naik pasca Ep 6)")
    ax1.axvline(be_w, color=COLORS["green_dark"], ls=":", lw=2.0)
    ax1.scatter([be_w], [h_win["val_loss"][be_idx]], s=85, color=COLORS["green_dark"], zorder=6)
    ax1.annotate(
        f"Best Checkpoint\nEp {be_w} (Val Loss {h_win['val_loss'][be_idx]:.2f})",
        xy=(be_w, h_win["val_loss"][be_idx]),
        xytext=(be_w - 4.4 if be_w > 5 else be_w + 1.0, max(h_win["val_loss"]) * 0.62),
        arrowprops={"arrowstyle": "->", "color": COLORS["green_dark"], "lw": 1.4},
        fontsize=8.3,
        fontweight="bold",
        color=COLORS["green_dark"],
        bbox={"boxstyle": "round,pad=0.28", "fc": "#E6F4EA", "ec": COLORS["green_dark"]},
    )
    ax1.set_xlabel("Epoch", fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("Loss (Cross-Entropy)", fontsize=9.5, fontweight="bold")
    ax1.set_title(f"Kurva Loss: {winner_label}", fontsize=10.2, fontweight="bold")
    ax1.grid(ls="--", alpha=0.35)
    ax1.legend(fontsize=8.0, loc="upper left")

    ax2.axvspan(be_w, ep_w[-1], color="#FCE8E6", alpha=0.55, label="Jarak Train–Val Melebar")
    ax2.plot(ep_w, h_win["train_acc"], "--o", ms=4.2, lw=2.0, color=COLORS["blue"], label="Train Accuracy")
    ax2.plot(ep_w, h_win["val_acc"], "-s", ms=4.8, lw=2.5, color=COLORS["green_dark"], label="Validation Accuracy")
    ax2.axvline(be_w, color=COLORS["green_dark"], ls=":", lw=2.0)
    ax2.scatter([be_w], [h_win["val_acc"][be_idx]], s=85, color=COLORS["green_dark"], zorder=6)
    ax2.annotate(
        f"Bobot Dipulihkan\nEp {be_w} (Val {h_win['val_acc'][be_idx]:.1f}%)",
        xy=(be_w, h_win["val_acc"][be_idx]),
        xytext=(be_w + 1.1, 14),
        arrowprops={"arrowstyle": "->", "color": COLORS["green_dark"], "lw": 1.4},
        fontsize=8.3,
        fontweight="bold",
        color=COLORS["green_dark"],
        bbox={"boxstyle": "round,pad=0.28", "fc": "#E6F4EA", "ec": COLORS["green_dark"]},
    )
    ax2.set_ylim(0, 105)
    ax2.set_xlabel("Epoch", fontsize=9.5, fontweight="bold")
    ax2.set_ylabel("Accuracy (%)", fontsize=9.5, fontweight="bold")
    ax2.set_title("Train Acc 90%+ vs Val Acc Mentok ~42%", fontsize=10.2, fontweight="bold")
    ax2.grid(ls="--", alpha=0.35)
    ax2.legend(fontsize=8.0, loc="upper left")
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "03_training_curves_p05.png")
    shutil.copy2(ASSETS_DIR / "03_training_curves_p05.png", ASSETS_DIR / "ho_step3_training_curves.png")

    fig, ax = plt.subplots(figsize=(5.4, 4.3))
    ax.imshow(cm, cmap="Blues", vmin=0)
    ax.set_xticks(range(len(CLS_LABELS)))
    ax.set_yticks(range(len(CLS_LABELS)))
    ax.set_xticklabels(CLS_LABELS, fontsize=9.5, fontweight="bold")
    ax.set_yticklabels(CLS_LABELS, fontsize=9.5, fontweight="bold")
    ax.set_xlabel("Prediksi Model (Kolom -> Precision)", fontsize=9.8, fontweight="bold", color=COLORS["blue_dark"])
    ax.set_ylabel("Label Asli (Baris -> Recall)", fontsize=9.8, fontweight="bold", color=COLORS["green_dark"])
    ax.set_title(f"Confusion Matrix Test Set ({eval_all['count']} Foto · {winner_label})\nAccuracy = {eval_all['accuracy']}% | Macro F1 = {eval_all['f1_macro']}%", fontsize=9.6, fontweight="bold", pad=10)
    thresh = cm.max() * 0.55 if cm.max() > 0 else 1
    for r in range(len(CLS_LABELS)):
        for c in range(len(CLS_LABELS)):
            val = int(cm[r, c])
            txt_c = "white" if val >= thresh else COLORS["dark"]
            ax.text(c, r, str(val), ha="center", va="center", fontsize=11.5, fontweight="bold", color=txt_c)
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "04_confusion_matrix_test.png")
    shutil.copy2(ASSETS_DIR / "04_confusion_matrix_test.png", ASSETS_DIR / "ho_step4_confusion_matrix.png")

    fig, ax = plt.subplots(figsize=(8.0, 3.1))
    x = np.arange(len(CLS_LABELS))
    w = 0.25
    ps = [r["precision"] for r in per_class]
    rs = [r["recall"] for r in per_class]
    fs = [r["f1_score"] for r in per_class]
    b1 = ax.bar(x - w, ps, width=w, color=COLORS["blue"], label="Precision (%)")
    b2 = ax.bar(x, rs, width=w, color=COLORS["yellow"], label="Recall (%)")
    b3 = ax.bar(x + w, fs, width=w, color=COLORS["green"], label="F1-Score (%)")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{r['label']}\n(n={r['support']})" for r in per_class], fontsize=9.2, fontweight="bold")
    ax.set_ylim(0, 118)
    ax.set_ylabel("Skor (%)", fontsize=9.5, fontweight="bold")
    ax.set_title(f"Precision, Recall & F1-Score per Kelas pada Test Set (Macro F1 = {eval_all['f1_macro']}%)", fontsize=10.2, fontweight="bold")
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(fontsize=8.5, ncol=3, loc="upper right")
    for bars_g in (b1, b2, b3):
        for b in bars_g:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1.5, f"{b.get_height():.0f}", ha="center", fontsize=7.6, fontweight="bold")
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step5_prf1_bars.png")

    fig, ax = plt.subplots(figsize=(7.6, 3.1))
    metrics_k = ["Accuracy", "Macro Precision", "Macro Recall", "Macro F1"]
    polos_v = [eval_polos["accuracy"], eval_polos["precision_macro"], eval_polos["recall_macro"], eval_polos["f1_macro"]]
    ramai_v = [eval_ramai["accuracy"], eval_ramai["precision_macro"], eval_ramai["recall_macro"], eval_ramai["f1_macro"]]
    x = np.arange(len(metrics_k))
    w = 0.32
    bp = ax.bar(x - w / 2, polos_v, width=w, color=COLORS["green"], label=f"Polos (n={eval_polos['count']})")
    br = ax.bar(x + w / 2, ramai_v, width=w, color=COLORS["red"], label=f"Ramai (n={eval_ramai['count']})")
    ax.set_xticks(x)
    ax.set_xticklabels(metrics_k, fontsize=9.5, fontweight="bold")
    ax.set_ylim(0, 116)
    ax.set_ylabel("Skor Test Set (%)", fontsize=9.5, fontweight="bold")
    ax.set_title("Perbandingan Evaluasi Kondisi Polos vs Ramai di Test Set (CNN Biasa)", fontsize=10.2, fontweight="bold")
    ax.grid(axis="y", ls="--", alpha=0.35)
    ax.legend(fontsize=8.8)
    for b in list(bp) + list(br):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 1.8, f"{b.get_height():.1f}%", ha="center", fontsize=8.4, fontweight="bold")
    gap_acc = round(eval_polos["accuracy"] - eval_ramai["accuracy"], 1)
    sign_txt = f"Gap {'-' if gap_acc >= 0 else '+'}{abs(gap_acc)} pp"
    ax.annotate(
        sign_txt,
        xy=(0 + w / 2, eval_ramai["accuracy"] + 7),
        xytext=(0.55, max(polos_v[0], ramai_v[0]) + 18),
        arrowprops={"arrowstyle": "->", "color": COLORS["red_dark"], "lw": 1.3},
        fontsize=8.6,
        fontweight="bold",
        color=COLORS["red_dark"],
        bbox={"boxstyle": "round,pad=0.25", "fc": "#FCE8E6", "ec": COLORS["red"]},
    )
    plt.tight_layout()
    _save_fig(fig, ASSETS_DIR / "ho_step6_polos_ramai.png")


def main() -> None:
    payload = run_experiments()
    out_json = ASSETS_DIR / "p05_data.json"
    out_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    sp = payload["splits"]
    ev = payload["test_eval"]
    print("\n=== RINGKASAN EKSPERIMEN NYATA P05 (100% CNN BIASA) ===")
    print(f"Dataset    : {payload['total_images']} foto (polos={payload['condition_counts']['polos']}, ramai={payload['condition_counts']['ramai']})")
    print(f"Splits     : Train={sp['train']['total']} | Val={sp['val']['total']} | Test={sp['test']['total']} | OverlapHash={payload['anti_leakage']['hash_overlap']} | OverlapSesi={payload['anti_leakage']['sesi_overlap']}")
    print(f"Pemenang   : {payload['winner']['label']} (Val Acc={payload['winner']['val_acc']}%)")
    print(f"Test All   : Acc={ev['all']['accuracy']}% | Macro P={ev['all']['precision_macro']}% R={ev['all']['recall_macro']}% F1={ev['all']['f1_macro']}%")
    print(f"Polos/Ramai: Polos={ev['polos']['accuracy']}% (F1={ev['polos']['f1_macro']}%) vs Ramai={ev['ramai']['accuracy']}% (F1={ev['ramai']['f1_macro']}%)")
    print(f"Saved JSON : {out_json}")


if __name__ == "__main__":
    main()
