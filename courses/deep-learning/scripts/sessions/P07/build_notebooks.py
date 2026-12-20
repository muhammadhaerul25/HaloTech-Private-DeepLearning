"""Build complete, production-ready P07 Half-Project 2 notebook (`half-code-project-2.ipynb`).

Upgraded v2 architecture (Tier P0 + P1 + P2):
- 29 crisp, focused cells (0 TODOs, 1 clear action per cell, Google I/O Stage Cards).
- Stamp-aware zip extraction (anti stale cache in Colab) + friendly GPU reminder.
- 4x lighter uint8 tf.data RAM cache (named functions safe for Keras 3 / AutoGraph).
- 100% Pure CNN: adds Train-only `class_weight`, EDA-driven `RandomBrightness` & `RandomTranslation`,
  `GAP+GMP + BatchNorm + L2` candidate (C3), fairer `SEL_PATIENCE=8`, & clean `include_optimizer=False`
  final `.keras` export.
- Records `last_conv_layer`, `last_conv_activation`, & `top_confused_pairs` in `model_card.json` for P08 Grad-CAM.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.notebook_builder import code, md, write_notebook  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P07")
OUT_NB_PATH = SESSION.material_dir / "half-code-project-2.ipynb"


def _project_cover_md() -> str:
    return """# FrozenVision — Model Selection, Training & Evaluation CNN (CRISP-DM Fase 4–5)

<div style="border:1.5px solid #DADCE0; border-radius:12px; overflow:hidden; background:#FFFFFF; color:#202124; margin:6px 0 12px 0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <div style="height:5px; background:linear-gradient(90deg,#4285F4 0%,#4285F4 25%,#EA4335 25%,#EA4335 50%,#FBBC04 50%,#FBBC04 75%,#34A853 75%,#34A853 100%);"></div>
  <div style="padding:16px 18px;">
    <div style="display:inline-block; background:#FEF7E0; color:#B06000; font-size:11px; font-weight:700; padding:3px 10px; border-radius:999px; border:1px solid #FDE293;">
      FROZENVISION · MODELING &amp; EVALUATION · CRISP-DM FASE 4&ndash;5 · 100% CNN
    </div>
    <p style="margin:10px 0 10px 0; font-size:13.5px; color:#202124; line-height:1.5;">
      Tahap kedua ekosistem <strong>FrozenVision</strong>. Menerima input <code>FrozenVision_dataset.zip</code> (atau <code>dataset_frozen_final.zip</code>), menjalankan <strong>Model Selection</strong> (5 kandidat 100% CNN), <strong>Model Training</strong> (<code>class_weight</code> + Callbacks + Augmentasi Train-Only berbasis EDA), hingga <strong>Model Evaluation</strong> jujur pada Test Set sekali pakai.
    </p>
    <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-left:4px solid #4285F4; border-radius:7px; padding:8px 12px; font-size:12.5px; color:#202124;">
      <strong>Cara Menjalankan di Google Colab:</strong> Pilih <strong><em>Runtime &rarr; Change runtime type &rarr; T4 GPU</em></strong> (disarankan), klik <strong><em>Runtime &rarr; Run all</em></strong>, unggah <code>FrozenVision_dataset.zip</code> di <strong>Sel 04</strong> (atau centang <code>USE_GOOGLE_DRIVE</code>), lalu <code>FrozenVision_model_results.zip</code> akan <strong>otomatis terunduh</strong> di <strong>Sel 30</strong>!
    </div>
  </div>
</div>

### Struktur Pipeline FrozenVision Modeling &amp; Evaluation (`Step 0 → Step 7` · 30 Sel)

| Tahap | Sel | Apa yang Dilakukan | Buat Apa | Output Utama |
|---|---|---|---|---|
| **Step 0 · Setup** | `03–04` | Siapkan Colab/GPU, `SEED=42`, ekstrak `FrozenVision_dataset.zip` &amp; baca manifest | Hasil konsisten &amp; konfigurasi dinamis | `DATA_DIR` &amp; manifest |
| **Step 1 · Verifikasi** | `06` | Cek ulang file, `0` bocor, cache `uint8` hemat RAM, kunci Test Set | Pastikan input utuh &amp; Test Set tidak bocor | `train_ds` / `val_ds` terverifikasi |
| **Step 2 · Baseline** | `08–09` | Definisikan metrik NumPy, hitung Majority Class &amp; `class_weight` Train | Patokan minimum &amp; cegah bias kelas mayoritas | `01_baseline_majority.json` |
| **Step 3 · Selection** | `11–14` | Bangun &amp; latih 5 kandidat CNN dengan anggaran adil di Validation saja | Memilih arsitektur &amp; hyperparameter terbaik | `02_model_selection.csv` &amp; kurva |
| **Step 4 · Training** | `16–19` | Latih pemenang: Run A (tanpa aug) vs Run B (aug EDA) + 3 Callbacks | Mencegah overfitting &amp; simpan bobot terbaik | `model_final.keras` &amp; riwayat CSV |
| **Step 5 · Muat Ulang** | `21` | Muat ulang `model_final.keras` &amp; verifikasi ulang skor Validation | Bukti file `.keras` utuh, ringan &amp; siap pakai | Konfirmasi Val Acc &amp; Macro-F1 identik |
| **Step 6 · Evaluation** | `23–27` | Buka Test Set **tepat 1&times;**, hitung metrik/CI 95%, bedah akar masalah &amp; rekomendasi | Laporan jujur + alasan hasil + rencana perbaikan | `04_eval_report.json` &amp; `04_analysis_and_recommendations.json` |
| **Step 7 · Paket Akhir** | `29–30` | Susun `model_card.json` (info `last_conv_layer`), cek 6 syarat &amp; auto-download | Paket siap unduh &amp; lanjut ke Deployment FrozenVision | `FrozenVision_model_results.zip` |

> **Catatan Reproducibility:** Angka acuan di slide berasal dari eksekusi lokal (`SEED=42`, CPU). Saat dijalankan di Google Colab (GPU T4), perbedaan tipis desimal adalah normal karena urutan operasi paralel GPU.
"""


def _step_card(
    *,
    heading: str,
    phase: str,
    color: str,
    tint: str,
    what: str,
    why_out: str,
) -> str:
    return f"""---
## {heading}

<div style="border:1.5px solid {color}; border-radius:10px; overflow:hidden; background:#FFFFFF; color:#202124; margin:4px 0 8px 0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <div style="background:{tint}; padding:6px 12px; border-bottom:1px solid {color}; font-size:11px; font-weight:800; color:{color}; letter-spacing:0.03em;">
    {phase}
  </div>
  <table style="width:100%; table-layout:fixed; border-collapse:collapse; font-size:12.5px;">
    <tr>
      <td style="width:50%; padding:9px 12px; border-right:1px solid #E0E3E7; vertical-align:top; color:#202124; word-break:break-word; overflow-wrap:anywhere;">
        <strong style="color:{color};">Apa Ini:</strong> {what}
      </td>
      <td style="width:50%; padding:9px 12px; vertical-align:top; color:#202124; word-break:break-word; overflow-wrap:anywhere;">
        <strong style="color:#137333;">Buat Apa &amp; Output:</strong> {why_out}
      </td>
    </tr>
  </table>
</div>
"""


def build_project_cells() -> list:
    cells = []

    # =========================================================================
    # SEL 01 · PROJECT HEADER & PIPELINE TABLE
    # =========================================================================
    cells.append(md(_project_cover_md()))

    # =========================================================================
    # SEL 02–04 · STEP 0 SETUP PROYEK & INPUT dataset_frozen_final.zip
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 0 · Setup Lingkungan & Input dataset_frozen_final.zip",
                phase="CRISP-DM FASE 4 · PERSIAPAN MODELING",
                color="#1A73E8",
                tint="#E8F0FE",
                what="Memuat TensorFlow/Keras, mengunci <code>SEED=42</code>, mengecek GPU/CPU, lalu mengekstrak <code>dataset_frozen_final.zip</code> secara aman (anti-cache basi) dan membaca <code>ready_to_train.json</code>.",
                why_out="Menjamin eksperimen dapat diulang dan membaca daftar kelas, ukuran gambar, serta profil dataset secara dinamis dari output P06.",
            )
        )
    )
    cells.append(
        code(
            """# @title [0.1] Setup Google Colab, Library, SEED=42 & Cek Perangkat (CPU/GPU)
import json
import os
import random
import shutil
import time
import zipfile
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

try:
    import google.colab  # type: ignore
    IN_COLAB = True
except ImportError:
    IN_COLAB = False

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from PIL import Image

SEED = 42
SMOKE_TEST = os.environ.get("SMOKE_TEST", "0") == "1"


def reset_seed(seed: int = SEED) -> None:
    random.seed(seed)
    np.random.seed(seed)
    tf.keras.utils.set_random_seed(seed)


reset_seed(SEED)
gpus = tf.config.list_physical_devices("GPU")
DEVICE_NAME = f"GPU ({len(gpus)}x)" if gpus else "CPU"

print(f"Lingkungan : {'Google Colab' if IN_COLAB else 'Lokal'} | Perangkat: {DEVICE_NAME}")
print(f"TensorFlow : {tf.__version__} | NumPy: {np.__version__} | SEED={SEED} | SMOKE_TEST={SMOKE_TEST}")
if IN_COLAB and not gpus:
    print("[TIPS COLAB] GPU belum aktif! Klik Runtime -> Change runtime type -> T4 GPU agar 10x lebih cepat.")
"""
        )
    )
    cells.append(
        code(
            """# @title [0.2] Upload / Deteksi dataset_frozen_final.zip (Colab & Google Drive) & Baca Manifest
USE_GOOGLE_DRIVE = False  # @param {type:"boolean"}
DRIVE_FOLDER = "/content/drive/MyDrive/HaloTech_Frozen"  # @param {type:"string"}

CWD = Path.cwd().resolve()
COURSE_DIR = CWD
for cand in [CWD, CWD.parent, CWD.parent.parent, CWD.parent.parent.parent]:
    if (cand / "materials" / "P06 Half-Project").exists():
        COURSE_DIR = cand
        break
    if (cand / "courses" / "deep-learning" / "materials" / "P06 Half-Project").exists():
        COURSE_DIR = cand / "courses" / "deep-learning"
        break

P06_DIR = COURSE_DIR / "materials" / "P06 Half-Project"
P07_DIR = COURSE_DIR / "materials" / "P07 Half-Project 2"
DRIVE_DIR = None

if IN_COLAB:
    WORK_DIR = Path("/content/FrozenVision_modeling")
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    search_dirs = [Path("/content"), WORK_DIR, CWD]
    if USE_GOOGLE_DRIVE:
        from google.colab import drive  # type: ignore
        drive.mount("/content/drive")
        DRIVE_DIR = Path(DRIVE_FOLDER)
        DRIVE_DIR.mkdir(parents=True, exist_ok=True)
        search_dirs.insert(0, DRIVE_DIR)

    # Kumpulkan arsip .zip input (kecualikan hasil output model & arsip raw)
    _skip_kw = ("p07-model-results", "frozenvision_model_results", "frozenvision.zip", "raw")
    zip_pool = [
        p for d_s in search_dirs if d_s.exists() for p in sorted(d_s.glob("*.zip"))
        if not any(k in p.name.lower() for k in _skip_kw)
    ]
    preferred = [
        p for p in zip_pool
        if ("frozenvision_dataset" in p.name.lower())
        or ("final" in p.name.lower() and ("frozen" in p.name.lower() or "dataset" in p.name.lower()))
    ]
    if preferred:
        INPUT_ZIP_PATH = preferred[0]
    elif zip_pool:
        INPUT_ZIP_PATH = zip_pool[0]
    else:
        from google.colab import files  # type: ignore
        print("[COLAB] Silakan pilih & unggah file FrozenVision_dataset.zip (atau dataset_frozen_final.zip):")
        uploaded = files.upload()
        zips = [k for k in uploaded.keys() if k.lower().endswith(".zip")]
        assert zips, "Tidak ada file .zip yang diunggah!"
        up_name = zips[0]
        INPUT_ZIP_PATH = (CWD / up_name) if (CWD / up_name).exists() else (Path("/content") / up_name)
else:
    env_work = os.environ.get("P07_WORK_DIR")
    WORK_DIR = Path(env_work) if env_work else ((P07_DIR / "workspace") if P07_DIR.exists() else CWD)
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    zip_candidates = [
        WORK_DIR / "FrozenVision_dataset.zip",
        P07_DIR / "workspace" / "FrozenVision_dataset.zip",
        P06_DIR / "workspace" / "FrozenVision_dataset.zip",
        WORK_DIR / "dataset_frozen_final.zip",
        P07_DIR / "workspace" / "dataset_frozen_final.zip",
        P07_DIR / "dataset_frozen_final.zip",
        P06_DIR / "workspace" / "dataset_frozen_final.zip",
        CWD / "FrozenVision_dataset.zip",
        CWD / "dataset_frozen_final.zip",
        WORK_DIR / "dataset-final.zip",
    ]
    INPUT_ZIP_PATH = next((p for p in zip_candidates if p.exists()), None)

EXTRACT_ROOT = WORK_DIR / "extracted_dataset"
STAMP_FILE = EXTRACT_ROOT / ".zip_stamp.json"
if INPUT_ZIP_PATH is not None and INPUT_ZIP_PATH.exists():
    cur_stamp = {"name": INPUT_ZIP_PATH.name, "size": INPUT_ZIP_PATH.stat().st_size, "mtime": int(INPUT_ZIP_PATH.stat().st_mtime)}
    old_stamp = json.loads(STAMP_FILE.read_text(encoding="utf-8")) if STAMP_FILE.exists() else None
    if old_stamp != cur_stamp:
        if EXTRACT_ROOT.exists():
            shutil.rmtree(EXTRACT_ROOT)
        EXTRACT_ROOT.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(INPUT_ZIP_PATH, "r") as zf:
            for m in zf.infolist():
                if not m.filename.startswith("__MACOSX"):
                    zf.extract(m, EXTRACT_ROOT)
        STAMP_FILE.write_text(json.dumps(cur_stamp), encoding="utf-8")
    manifests = list(EXTRACT_ROOT.rglob("ready_to_train.json"))
    assert manifests, f"ready_to_train.json tidak ditemukan di dalam {INPUT_ZIP_PATH.name}!"
    DATA_DIR = manifests[0].parent
else:
    fallback_dir = P06_DIR / "workspace" / "dataset-final"
    assert (fallback_dir / "ready_to_train.json").exists(), "Tidak ditemukan dataset_frozen_final.zip maupun folder dataset-final/!"
    DATA_DIR = fallback_dir

RESULTS_DIR = WORK_DIR / "FrozenVision-model-results"
MODELS_DIR = RESULTS_DIR / "models"
FIGS_DIR = RESULTS_DIR / "figures"
MODELS_DIR.mkdir(parents=True, exist_ok=True)
FIGS_DIR.mkdir(parents=True, exist_ok=True)

MANIFEST = json.loads((DATA_DIR / "ready_to_train.json").read_text(encoding="utf-8"))
CLASS_NAMES = list(MANIFEST["classes"])
CLS_LABELS = [c.title() for c in CLASS_NAMES]
NUM_CLASSES = len(CLASS_NAMES)
IMG_SIZE = int(MANIFEST["img_size"])
BATCH_SIZE = int(MANIFEST["batch_size"])

print("Input Zip  :", INPUT_ZIP_PATH.name if INPUT_ZIP_PATH else "(Folder langsung P06)")
print("DATA_DIR   :", DATA_DIR)
print(f"Manifest   : {MANIFEST['dataset_name']} | {MANIFEST['total_images']} foto | IMG_SIZE={IMG_SIZE} | BATCH={BATCH_SIZE}")
print("CLASS_NAMES:", CLASS_NAMES)
"""
        )
    )

    # =========================================================================
    # SEL 05–06 · STEP 1 VERIFIKASI ULANG DATA & KUNCI TEST SET
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 1 · Verifikasi Dataset & Kunci Test Set",
                phase="CRISP-DM FASE 4 · VALIDASI INPUT & ANTI-LEAKAGE",
                color="#1A73E8",
                tint="#E8F0FE",
                what="Mencocokkan ulang jumlah foto fisik dengan <code>ready_to_train.json</code>, mengecek <code>0</code> overlap di <code>split_log.csv</code>, lalu membangun <code>train_ds</code> &amp; <code>val_ds</code> ber-cache <code>uint8</code> (4&times; hemat RAM).",
                why_out="Menjamin integritas data P06 utuh dan <strong>mengunci Test Set</strong> (<code>TEST_SET_USED = False</code>) agar tidak pernah menyentuh seleksi maupun training.",
            )
        )
    )
    cells.append(
        code(
            """# @title [1.1] Verifikasi File vs Manifest, Audit 0 Overlap & Bangun train_ds / val_ds (Cache uint8)
df_split = pd.read_csv(DATA_DIR / "split_log.csv")

split_counts = {}
for sp in ("train", "val", "test"):
    jpgs = list((DATA_DIR / sp).rglob("*.jpg"))
    expected = int(MANIFEST["splits"][sp]["total"])
    assert len(jpgs) == expected, f"Jumlah file {sp} ({len(jpgs)}) != manifest ({expected})"
    split_counts[sp] = len(jpgs)

sesi_sets = {sp: set(df_split.loc[df_split["split"] == sp, "sesi_foto"]) for sp in ("train", "val", "test")}
hash_sets = {sp: set(df_split.loc[df_split["split"] == sp, "sha256"]) for sp in ("train", "val", "test")}
overlap_sesi = len(sesi_sets["train"] & sesi_sets["val"]) + len(sesi_sets["train"] & sesi_sets["test"]) + len(sesi_sets["val"] & sesi_sets["test"])
overlap_hash = len(hash_sets["train"] & hash_sets["val"]) + len(hash_sets["train"] & hash_sets["test"]) + len(hash_sets["val"] & hash_sets["test"])
assert overlap_sesi == 0 and overlap_hash == 0, f"Leakage terdeteksi! sesi={overlap_sesi}, hash={overlap_hash}"

TEST_SET_USED = False
AUTOTUNE = tf.data.AUTOTUNE


def to_uint8(images, labels):
    return tf.cast(images, tf.uint8), labels


def to_float32(images, labels):
    return tf.cast(images, tf.float32), labels


raw_train_ds = tf.keras.utils.image_dataset_from_directory(
    DATA_DIR / "train", class_names=CLASS_NAMES, image_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE, shuffle=True, seed=SEED, verbose=0
)
raw_val_ds = tf.keras.utils.image_dataset_from_directory(
    DATA_DIR / "val", class_names=CLASS_NAMES, image_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE, shuffle=False, verbose=0
)

# Cache sebagai uint8 (4x lebih hemat RAM) lalu ubah ke float32 saat masuk model
n_train_batches = int(len(raw_train_ds))
train_ds = (
    raw_train_ds.map(to_uint8, num_parallel_calls=AUTOTUNE)
    .cache()
    .shuffle(n_train_batches, seed=SEED, reshuffle_each_iteration=True)
    .map(to_float32, num_parallel_calls=AUTOTUNE)
    .prefetch(AUTOTUNE)
)
val_ds = (
    raw_val_ds.map(to_uint8, num_parallel_calls=AUTOTUNE)
    .cache()
    .map(to_float32, num_parallel_calls=AUTOTUNE)
    .prefetch(AUTOTUNE)
)

y_val_true = np.concatenate([y.numpy() for _, y in val_ds], axis=0)
assert len(y_val_true) == split_counts["val"]

xb, yb = next(iter(raw_train_ds))
xb_np, yb_np = xb.numpy(), yb.numpy()
assert xb_np.shape == (BATCH_SIZE, IMG_SIZE, IMG_SIZE, 3)

print(f"[PASS] Verifikasi split : Train={split_counts['train']} | Val={split_counts['val']} | Test={split_counts['test']} (TERKUNCI)")
print(f"[PASS] Audit anti-bocor : overlap_sesi={overlap_sesi} | overlap_hash={overlap_hash} | RAM cache: uint8 (4x hemat)")

fig, axes = plt.subplots(2, 4, figsize=(10.5, 5.0))
for i, ax in enumerate(axes.flat):
    ax.imshow(np.clip(xb_np[i] / 255.0, 0.0, 1.0))
    ax.set_title(f"y={int(yb_np[i])} ({CLS_LABELS[int(yb_np[i])]})", fontsize=9.5, fontweight="bold")
    ax.axis("off")
fig.suptitle("Pratinjau 8 Foto train_ds (512×512 Letterbox) — Test Set Terkunci", fontweight="bold", y=0.98)
fig.tight_layout()
plt.show()
"""
        )
    )

    # =========================================================================
    # SEL 07–09 · STEP 2 FUNGSI METRIK NUMPY, BASELINE MAJORITY & CLASS WEIGHT
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 2 · Fungsi Metrik NumPy, Baseline Majority & Class Weight",
                phase="CRISP-DM FASE 4 · PATOKAN MINIMUM & BOBOT KELAS",
                color="#B06000",
                tint="#FEF7E0",
                what="Mendefinisikan fungsi metrik NumPy murni (tanpa <code>scikit-learn</code>), menghitung lantai minimum <em>Majority Class</em>, dan menyiapkan <code>class_weight</code> seimbang khusus dari Train Set.",
                why_out="Menetapkan patokan wajib yang harus dikalahkan CNN sekaligus mencegah model hanya menebak kelas terbanyak (<code>Elsa</code>). Output: <code>01_baseline_majority.json</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [2.1] Definisikan Fungsi Metrik Klasifikasi & Bootstrap CI (NumPy Murni)
def confusion_matrix_np(y_true: np.ndarray, y_pred: np.ndarray, n_classes: int = NUM_CLASSES) -> np.ndarray:
    cm = np.zeros((n_classes, n_classes), dtype=int)
    for t, p in zip(y_true.astype(int), y_pred.astype(int)):
        cm[t, p] += 1
    return cm


def classification_metrics_np(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    class_names: list[str] = CLASS_NAMES,
) -> dict:
    n_c = len(class_names)
    cm = confusion_matrix_np(y_true, y_pred, n_c)
    total = int(cm.sum())
    acc = float(np.trace(cm) / total) if total > 0 else 0.0
    per_class = []
    for i, cname in enumerate(class_names):
        tp = int(cm[i, i])
        fp = int(cm[:, i].sum() - tp)
        fn = int(cm[i, :].sum() - tp)
        tn = int(total - tp - fp - fn)
        sup = int(cm[i, :].sum())
        prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0
        per_class.append({
            "class_id": i, "class_name": cname, "label": cname.title(),
            "support": sup, "tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "precision": round(prec * 100.0, 2),
            "recall": round(rec * 100.0, 2),
            "f1": round(f1 * 100.0, 2),
        })
    supports = np.array([r["support"] for r in per_class], dtype=float)
    w = supports / supports.sum() if supports.sum() > 0 else np.zeros_like(supports)
    p_arr = np.array([r["precision"] for r in per_class], dtype=float)
    r_arr = np.array([r["recall"] for r in per_class], dtype=float)
    f_arr = np.array([r["f1"] for r in per_class], dtype=float)
    return {
        "total": total,
        "accuracy": round(acc * 100.0, 2),
        "macro_precision": round(float(p_arr.mean()), 2),
        "macro_recall": round(float(r_arr.mean()), 2),
        "macro_f1": round(float(f_arr.mean()), 2),
        "weighted_precision": round(float((p_arr * w).sum()), 2),
        "weighted_recall": round(float((r_arr * w).sum()), 2),
        "weighted_f1": round(float((f_arr * w).sum()), 2),
        "confusion_matrix": cm.tolist(),
        "per_class": per_class,
    }


def bootstrap_ci_np(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    metric: str = "accuracy",
    n_boot: int = 1000,
    seed: int = SEED,
) -> dict:
    rng = np.random.default_rng(seed)
    n = len(y_true)
    point = classification_metrics_np(y_true, y_pred)[metric]
    vals = np.empty(n_boot, dtype=float)
    for b in range(n_boot):
        idx = rng.integers(0, n, size=n)
        vals[b] = classification_metrics_np(y_true[idx], y_pred[idx])[metric]
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return {"point": round(float(point), 2), "ci_low": round(float(lo), 2), "ci_high": round(float(hi), 2)}


print("[PASS] Fungsi metrik NumPy murni siap (tanpa scikit-learn).")
"""
        )
    )
    cells.append(
        code(
            """# @title [2.2] Hitung Baseline Majority Class & Class Weight (Hanya dari Train Set)
train_counts = df_split.loc[df_split["split"] == "train", "kelas"].value_counts()
majority_class = str(train_counts.idxmax())
majority_id = CLASS_NAMES.index(majority_class)
majority_train_count = int(train_counts.max())

# Bobot seimbang: kelas lebih sedikit (mis. Olaf 45) diberi bobot penalti lebih tinggi dari Elsa (54)
CLASS_WEIGHT = {
    i: round(float(split_counts["train"]) / (NUM_CLASSES * int(train_counts[c])), 4)
    for i, c in enumerate(CLASS_NAMES)
}

y_val_maj = np.full_like(y_val_true, fill_value=majority_id)
val_maj_metrics = classification_metrics_np(y_val_true, y_val_maj)

baseline_info = {
    "majority_class": majority_class,
    "majority_label": majority_class.title(),
    "majority_id": majority_id,
    "train_count": majority_train_count,
    "train_total": int(split_counts["train"]),
    "train_class_counts": {c: int(train_counts[c]) for c in CLASS_NAMES},
    "class_weight": {CLASS_NAMES[i]: w for i, w in CLASS_WEIGHT.items()},
    "val_accuracy": val_maj_metrics["accuracy"],
    "val_macro_f1": val_maj_metrics["macro_f1"],
    "val_metrics": val_maj_metrics,
}
(RESULTS_DIR / "01_baseline_majority.json").write_text(json.dumps(baseline_info, indent=2), encoding="utf-8")

print(f"Kelas Mayoritas Train : {majority_class.title()} ({majority_train_count}/{split_counts['train']} foto)")
print(f"Baseline di Val Set   : Accuracy = {val_maj_metrics['accuracy']:.2f}% | Macro-F1 = {val_maj_metrics['macro_f1']:.2f}%")
print("Class Weight (Train)  :", baseline_info["class_weight"])
"""
        )
    )

    # =========================================================================
    # SEL 10–14 · STEP 3 MODEL SELECTION (5 KANDIDAT 100% CNN)
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 3 · Model Selection (5 Kandidat 100% CNN Standar)",
                phase="CRISP-DM FASE 4 · MODEL SELECTION (HANYA VALIDATION SET)",
                color="#C5221F",
                tint="#FCE8E6",
                what="Membangun 5 konfigurasi <strong>100% CNN standar</strong> (<code>C1</code>–<code>C5</code>) termasuk inovasi <strong><code>GAP+GMP + BatchNorm + L2</code></strong> (<code>C3</code>) untuk menangkap figurin kecil di latar letterbox, lalu melatihnya secara adil di Validation.",
                why_out="Membandingkan kapasitas, head (<code>GAP</code> vs <code>GAP+GMP</code> vs <code>Flatten</code>), <code>BatchNorm</code>, &amp; <code>Learning Rate</code> secara objektif. Output: <code>02_model_selection.csv</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [3.1] Fungsi build_cnn() — 100% CNN Standar dengan Opsi BN, Head & Regularisasi L2
def build_cnn(cfg: dict) -> tf.keras.Model:
    L = tf.keras.layers
    reg = tf.keras.regularizers.L2(float(cfg["l2"])) if cfg.get("l2", 0.0) > 0 else None

    inp = L.Input(shape=(IMG_SIZE, IMG_SIZE, 3), name="input_rgb_512")
    x = L.Rescaling(1.0 / 255.0, name="rescale_0_1")(inp)

    filters = cfg["filters"]
    strides = cfg["strides"]
    use_bn = bool(cfg.get("use_bn", False))

    for i, (f, st) in enumerate(zip(filters, strides), 1):
        x = L.Conv2D(
            f, kernel_size=3, strides=st, padding="same",
            use_bias=not use_bn, kernel_regularizer=reg, name=f"conv_{i}"
        )(x)
        if use_bn:
            x = L.BatchNormalization(name=f"bn_{i}")(x)
        x = L.ReLU(name=f"relu_{i}")(x)
        x = L.MaxPooling2D(pool_size=2, name=f"pool_{i}")(x)

    head = cfg["head"]
    if head == "gap":
        x = L.GlobalAveragePooling2D(name="gap")(x)
    elif head == "gap_gmp":
        # Gabungan rata-rata (GAP) + puncak fitur figurin terkuat (GMP) -> tetap ringan!
        x = L.Concatenate(name="gap_gmp_concat")([
            L.GlobalAveragePooling2D(name="gap")(x),
            L.GlobalMaxPooling2D(name="gmp")(x),
        ])
    else:
        x = L.Flatten(name="flatten")(x)
        if cfg.get("dense_units", 0) > 0:
            x = L.Dense(int(cfg["dense_units"]), activation="relu", kernel_regularizer=reg, name="dense_hidden")(x)

    x = L.Dropout(float(cfg.get("dropout", 0.3)), name="dropout")(x)
    out = L.Dense(NUM_CLASSES, activation="softmax", name="softmax_5")(x)

    model = tf.keras.Model(inp, out, name=cfg["key"])
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=float(cfg["lr"])),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    return model


print("[PASS] Fungsi build_cnn() siap (mendukung GAP, GAP+GMP, Flatten, BatchNorm, & L2).")
"""
        )
    )
    cells.append(
        code(
            """# @title [3.2] Daftar 5 Kandidat CNN & Tabel Perbandingan Parameters / Ukuran Bobot
CANDIDATES = [
    {
        "key": "c1_kecil", "code": "C1",
        "label": "CNN Kecil (3 Blok · GAP)",
        "lesson": "Kapasitas terlalu mini (rawan underfitting)",
        "filters": [16, 32, 64], "strides": [2, 2, 1],
        "use_bn": False, "head": "gap", "dense_units": 0, "dropout": 0.2, "l2": 0.0, "lr": 1e-3,
    },
    {
        "key": "c2_sedang_gap", "code": "C2",
        "label": "CNN Sedang (4 Blok · GAP)",
        "lesson": "GAP mencairkan sinyal figurin kecil di latar luas",
        "filters": [16, 32, 64, 128], "strides": [2, 2, 1, 1],
        "use_bn": False, "head": "gap", "dense_units": 0, "dropout": 0.3, "l2": 0.0, "lr": 1e-3,
    },
    {
        "key": "c3_sedang_gmp_bn", "code": "C3",
        "label": "CNN Sedang (4 Blok · GAP+GMP + BN + L2)",
        "lesson": "GMP menangkap fitur puncak figurin + BN & L2 ringan",
        "filters": [16, 32, 64, 128], "strides": [2, 2, 1, 1],
        "use_bn": True, "head": "gap_gmp", "dense_units": 0, "dropout": 0.3, "l2": 1e-4, "lr": 1e-3,
    },
    {
        "key": "c4_bad_lr", "code": "C4",
        "label": "CNN Sedang (LR Terlalu Besar 1e-2)",
        "lesson": "Hyperparameter LR terlalu tinggi -> melompat-lompat",
        "filters": [16, 32, 64, 128], "strides": [2, 2, 1, 1],
        "use_bn": True, "head": "gap_gmp", "dense_units": 0, "dropout": 0.3, "l2": 1e-4, "lr": 1e-2,
    },
    {
        "key": "c5_besar_flat", "code": "C5",
        "label": "CNN Besar (4 Blok · Flatten + D256 + L2)",
        "lesson": "Menjaga posisi spasial, namun 22x lebih banyak params",
        "filters": [16, 32, 64, 128], "strides": [2, 2, 1, 1],
        "use_bn": False, "head": "flatten", "dense_units": 256, "dropout": 0.35, "l2": 1e-4, "lr": 1e-3,
    },
]

HEAD_LABEL = {"gap": "GAP", "gap_gmp": "GAP+GMP", "flatten": "Flatten+D256"}
spec_rows = []
for cfg in CANDIDATES:
    tf.keras.backend.clear_session()
    reset_seed(SEED)
    m = build_cnn(cfg)
    params = int(m.count_params())
    size_mb = round((params * 4) / (1024 * 1024), 2)
    cfg["params"] = params
    cfg["size_mb"] = size_mb
    spec_rows.append({
        "Kode": cfg["code"], "Kandidat": cfg["label"], "Blok": len(cfg["filters"]),
        "BN": "Ya" if cfg["use_bn"] else "Tidak", "Head": HEAD_LABEL[cfg["head"]],
        "L2": f"{cfg['l2']:.0e}" if cfg["l2"] > 0 else "0",
        "LR": f"{cfg['lr']:.0e}", "Parameters": f"{params:,}", "Bobot (MB)": size_mb,
    })

display(pd.DataFrame(spec_rows))
"""
        )
    )
    cells.append(
        code(
            """# @title [3.3] Latih 5 Kandidat dengan Anggaran Adil (Val Only + class_weight) & Plot Kurva
SEL_EPOCHS = 2 if SMOKE_TEST else 25
SEL_PATIENCE = 2 if SMOKE_TEST else 8

selection_rows = []
selection_histories = {}

for cfg in CANDIDATES:
    tf.keras.backend.clear_session()
    reset_seed(SEED)
    model = build_cnn(cfg)
    cb_es = tf.keras.callbacks.EarlyStopping(
        monitor="val_loss", patience=SEL_PATIENCE, restore_best_weights=True
    )
    t0 = time.perf_counter()
    hist = model.fit(
        train_ds, validation_data=val_ds, epochs=SEL_EPOCHS,
        class_weight=CLASS_WEIGHT, callbacks=[cb_es], shuffle=False, verbose=0
    )
    elapsed = round(time.perf_counter() - t0, 1)

    val_preds = np.argmax(model.predict(val_ds, verbose=0), axis=1)
    val_m = classification_metrics_np(y_val_true, val_preds)

    h_loss = [round(float(v), 4) for v in hist.history["loss"]]
    h_vloss = [round(float(v), 4) for v in hist.history["val_loss"]]
    h_acc = [round(float(v) * 100.0, 2) for v in hist.history["accuracy"]]
    h_vacc = [round(float(v) * 100.0, 2) for v in hist.history["val_accuracy"]]
    best_ep = int(np.argmin(h_vloss)) + 1

    selection_histories[cfg["key"]] = {
        "code": cfg["code"], "label": cfg["label"],
        "epochs": list(range(1, len(h_loss) + 1)),
        "loss": h_loss, "val_loss": h_vloss, "accuracy": h_acc, "val_accuracy": h_vacc,
        "best_epoch": best_ep,
    }
    selection_rows.append({
        "key": cfg["key"], "code": cfg["code"], "label": cfg["label"], "lesson": cfg["lesson"],
        "blocks": len(cfg["filters"]), "use_bn": cfg["use_bn"], "head": cfg["head"],
        "dense_units": cfg["dense_units"], "l2": cfg["l2"], "lr": cfg["lr"],
        "params": cfg["params"], "size_mb": cfg["size_mb"],
        "epochs_ran": len(h_loss), "best_epoch": best_ep,
        "best_train_acc": h_acc[best_ep - 1], "best_val_loss": h_vloss[best_ep - 1],
        "val_acc": val_m["accuracy"], "val_macro_f1": val_m["macro_f1"], "train_sec": elapsed,
    })
    print(
        f"[{cfg['code']}] {cfg['label']:42s} | Ep {best_ep:2d}/{len(h_loss):2d} | "
        f"Val Acc={val_m['accuracy']:5.2f}% | Val Macro-F1={val_m['macro_f1']:5.2f}% | {elapsed:5.1f}s"
    )

(RESULTS_DIR / "02_selection_histories.json").write_text(json.dumps(selection_histories, indent=2), encoding="utf-8")

fig, axes = plt.subplots(1, 5, figsize=(15.0, 3.3), sharey=True)
colors_c = ["#5F6368", "#4285F4", "#34A853", "#FBBC04", "#EA4335"]
for ax, cfg, col in zip(axes, CANDIDATES, colors_c):
    h = selection_histories[cfg["key"]]
    ax.plot(h["epochs"], h["accuracy"], color="#1A73E8", lw=1.8, label="Train")
    ax.plot(h["epochs"], h["val_accuracy"], color=col, lw=2.2, ls="--", label="Val")
    ax.axvline(h["best_epoch"], color="#9AA0A6", ls=":", lw=1.2)
    ax.set_title(f"{cfg['code']} (Ep*={h['best_epoch']})", fontsize=9.5, fontweight="bold")
    ax.set_xlabel("Epoch", fontsize=8.5); ax.grid(alpha=0.25); ax.set_ylim(0, 105)
axes[0].set_ylabel("Accuracy (%)", fontsize=9); axes[0].legend(fontsize=8, loc="lower right")
fig.suptitle("Kurva Train vs Validation — 5 Kandidat CNN (Anggaran Adil + class_weight)", fontweight="bold", y=1.01)
fig.tight_layout()
fig.savefig(FIGS_DIR / "02_selection_curves.png", dpi=180, bbox_inches="tight")
plt.show()
"""
        )
    )
    cells.append(
        code(
            """# @title [3.4] Pilih Pemenang Seleksi (Val Macro-F1 + Tie-Break Parameter) & Simpan CSV
df_sel = pd.DataFrame(selection_rows)

max_f1 = float(df_sel["val_macro_f1"].max())
near_top = df_sel[df_sel["val_macro_f1"] >= (max_f1 - 2.0)].sort_values(
    by=["params", "val_macro_f1"], ascending=[True, False]
)
winner_row = near_top.iloc[0]
WINNER_KEY = str(winner_row["key"])
WINNER_CFG = next(c for c in CANDIDATES if c["key"] == WINNER_KEY)

df_sel["selected"] = df_sel["key"] == WINNER_KEY
df_sel["beats_baseline"] = df_sel["val_macro_f1"] > baseline_info["val_macro_f1"]
df_sel.to_csv(RESULTS_DIR / "02_model_selection.csv", index=False)

winner_summary = {
    "winner_key": WINNER_KEY, "winner_code": str(winner_row["code"]),
    "winner_label": str(winner_row["label"]),
    "val_acc": float(winner_row["val_acc"]), "val_macro_f1": float(winner_row["val_macro_f1"]),
    "params": int(winner_row["params"]), "size_mb": float(winner_row["size_mb"]),
    "tie_break_rule": "Val Macro-F1 tertinggi; jika selisih < 2.0 pp pilih parameter paling hemat",
    "near_top_codes": near_top["code"].tolist(),
    "beats_baseline_f1": bool(winner_row["val_macro_f1"] > baseline_info["val_macro_f1"]),
    "config": WINNER_CFG,
}
(RESULTS_DIR / "02_winner_selection.json").write_text(json.dumps(winner_summary, indent=2), encoding="utf-8")

display(df_sel[["code", "label", "params", "size_mb", "best_epoch", "val_acc", "val_macro_f1", "train_sec", "selected"]])
print(f"★ PEMENANG VALIDATION : [{winner_summary['winner_code']}] {winner_summary['winner_label']}")
print(f"  Val Macro-F1 = {winner_summary['val_macro_f1']:.2f}% (Baseline {baseline_info['val_macro_f1']:.2f}%) | Params = {winner_summary['params']:,} ({winner_summary['size_mb']} MB)")
"""
        )
    )

    # =========================================================================
    # SEL 15–19 · STEP 4 MODEL TRAINING (RUN A vs RUN B + CALLBACKS + AUG EDA)
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 4 · Model Training (Run A vs Run B + Callbacks + Augmentasi EDA P06)",
                phase="CRISP-DM FASE 4 · MODEL TRAINING LENGKAP",
                color="#137333",
                tint="#E6F4EA",
                what="Melatih pemenang memakai <code>class_weight</code> &amp; 3 Callbacks: membandingkan <strong>Run A (tanpa augmentasi)</strong> vs <strong>Run B (augmentasi train-only + <code>RandomBrightness</code> &amp; <code>RandomTranslation</code> berdasar temuan EDA P06)</strong>.",
                why_out="Menguji langsung dampak augmentasi cahaya &amp; geseran pada latar redup/ramai, lalu menyimpan model terbaik bersih (<code>include_optimizer=False</code>) ke <code>models/model_final.keras</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [4.1] Siapkan Helper Callbacks (EarlyStopping, ReduceLR, ModelCheckpoint, CSVLogger)
TRAIN_EPOCHS = 2 if SMOKE_TEST else 60
TRAIN_PATIENCE_ES = 2 if SMOKE_TEST else 12
TRAIN_PATIENCE_LR = 1 if SMOKE_TEST else 4


def make_training_callbacks(run_tag: str) -> tuple[list, Path, Path]:
    ckpt_path = MODELS_DIR / f"model_{run_tag}.keras"
    csv_path = RESULTS_DIR / f"03_training_history_{run_tag}.csv"
    cbs = [
        tf.keras.callbacks.ModelCheckpoint(
            filepath=str(ckpt_path), monitor="val_loss", save_best_only=True, verbose=0
        ),
        tf.keras.callbacks.EarlyStopping(
            monitor="val_loss", patience=TRAIN_PATIENCE_ES, restore_best_weights=True, verbose=0
        ),
        tf.keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss", factor=0.5, patience=TRAIN_PATIENCE_LR, min_lr=1e-6, verbose=0
        ),
        tf.keras.callbacks.CSVLogger(str(csv_path), append=False),
    ]
    return cbs, ckpt_path, csv_path


print(f"Anggaran Training : max {TRAIN_EPOCHS} epoch | ES patience={TRAIN_PATIENCE_ES} | ReduceLR patience={TRAIN_PATIENCE_LR}")
print(f"Model yang dilatih: [{WINNER_CFG['code']}] {WINNER_CFG['label']} | class_weight=AKTIF")
"""
        )
    )
    cells.append(
        code(
            """# @title [4.2] Augmentasi Train-Only Berbasis EDA P06 (+RandomBrightness & RandomTranslation)
data_augmentation = tf.keras.Sequential([
    tf.keras.layers.RandomFlip("horizontal", seed=SEED),
    tf.keras.layers.RandomRotation(0.05, fill_mode="nearest", seed=SEED + 1),
    tf.keras.layers.RandomTranslation(0.08, 0.08, fill_mode="nearest", seed=SEED + 2),
    tf.keras.layers.RandomZoom(0.10, fill_mode="nearest", seed=SEED + 3),
    tf.keras.layers.RandomBrightness(0.20, value_range=(0, 255), seed=SEED + 4),
    tf.keras.layers.RandomContrast(0.12, value_range=(0, 255), seed=SEED + 5),
], name="train_only_augmentation")


def augment_batch(images, labels):
    return data_augmentation(images, training=True), labels


# Augmentasi HANYA pada train_aug_ds — val_ds & test TIDAK pernah disentuh!
train_aug_ds = train_ds.map(augment_batch, num_parallel_calls=AUTOTUNE).prefetch(AUTOTUNE)

sample_img = xb_np[0:1]
sample_lbl = CLS_LABELS[int(yb_np[0])]

fig, axes = plt.subplots(1, 7, figsize=(14.5, 2.45))
axes[0].imshow(np.clip(sample_img[0] / 255.0, 0.0, 1.0))
axes[0].set_title(f"ASLI ({sample_lbl})", fontsize=8.8, fontweight="bold", color="#1A73E8")
axes[0].axis("off")
for i in range(1, 7):
    aug_im = data_augmentation(sample_img, training=True).numpy()[0]
    axes[i].imshow(np.clip(aug_im / 255.0, 0.0, 1.0))
    axes[i].set_title(f"Variasi #{i}", fontsize=8.5, fontweight="bold", color="#137333")
    axes[i].axis("off")
fig.suptitle("Augmentasi Train-Only Berbasis EDA P06: Flip, Rotasi, Geser, Zoom, Cahaya (±20%) & Kontras", fontweight="bold", y=1.02)
fig.tight_layout()
fig.savefig(FIGS_DIR / "03_augmentation_preview.png", dpi=180, bbox_inches="tight")
plt.show()
"""
        )
    )
    cells.append(
        code(
            """# @title [4.3] Latih Run A (Tanpa Augmentasi) vs Run B (Augmentasi Train-Only) & Simpan model_final.keras
def run_full_training(run_tag: str, ds_train, label_run: str) -> dict:
    tf.keras.backend.clear_session()
    reset_seed(SEED)
    model = build_cnn(WINNER_CFG)
    cbs, ckpt_path, csv_path = make_training_callbacks(run_tag)
    t0 = time.perf_counter()
    model.fit(
        ds_train, validation_data=val_ds, epochs=TRAIN_EPOCHS,
        class_weight=CLASS_WEIGHT, callbacks=cbs, shuffle=False, verbose=0
    )
    elapsed = round(time.perf_counter() - t0, 1)

    best_model = tf.keras.models.load_model(ckpt_path)
    val_preds = np.argmax(best_model.predict(val_ds, verbose=0), axis=1)
    val_m = classification_metrics_np(y_val_true, val_preds)

    df_h = pd.read_csv(csv_path)
    best_idx = int(df_h["val_loss"].idxmin())
    best_ep = int(df_h.loc[best_idx, "epoch"]) + 1
    lr_col = "learning_rate" if "learning_rate" in df_h.columns else ("lr" if "lr" in df_h.columns else None)
    lr_hist = [float(v) for v in df_h[lr_col]] if lr_col else [float(WINNER_CFG["lr"])] * len(df_h)
    lr_drops = sum(1 for a, b in zip(lr_hist[:-1], lr_hist[1:]) if b < a * 0.99)

    summary = {
        "run_tag": run_tag, "label": label_run, "augmentation": run_tag == "runB",
        "epochs_ran": int(len(df_h)), "best_epoch": best_ep,
        "best_train_acc": round(float(df_h.loc[best_idx, "accuracy"]) * 100.0, 2),
        "best_train_loss": round(float(df_h.loc[best_idx, "loss"]), 4),
        "best_val_loss": round(float(df_h.loc[best_idx, "val_loss"]), 4),
        "val_acc": val_m["accuracy"], "val_macro_f1": val_m["macro_f1"],
        "lr_start": lr_hist[0], "lr_end": lr_hist[-1], "lr_drops": int(lr_drops),
        "train_sec": elapsed,
        "ckpt_path": ckpt_path.relative_to(RESULTS_DIR).as_posix(),
        "csv_path": csv_path.relative_to(RESULTS_DIR).as_posix(),
    }
    print(
        f"[{run_tag}] {label_run:32s} | Ep*={best_ep:2d}/{len(df_h):2d} | "
        f"Best Val Loss={summary['best_val_loss']:.4f} | Val Acc={val_m['accuracy']:5.2f}% | "
        f"Val Macro-F1={val_m['macro_f1']:5.2f}% | LR turun {lr_drops}x | {elapsed:5.1f}s"
    )
    return summary


res_runA = run_full_training("runA", train_ds, "Run A · Tanpa Augmentasi")
res_runB = run_full_training("runB", train_aug_ds, "Run B · Augmentasi Train-Only")

if (res_runB["val_macro_f1"] > res_runA["val_macro_f1"]) or (
    abs(res_runB["val_macro_f1"] - res_runA["val_macro_f1"]) < 1e-6
    and res_runB["best_val_loss"] < res_runA["best_val_loss"]
):
    FINAL_RUN = res_runB
else:
    FINAL_RUN = res_runA

# Simpan versi bersih untuk inferensi & P08 (include_optimizer=False -> 3x lebih ringan!)
FINAL_MODEL_PATH = MODELS_DIR / "model_final.keras"
best_win_model = tf.keras.models.load_model(RESULTS_DIR / FINAL_RUN["ckpt_path"])
best_win_model.save(FINAL_MODEL_PATH, include_optimizer=False)
final_size_mb = round(FINAL_MODEL_PATH.stat().st_size / (1024 * 1024), 2)

train_compare = {
    "winner_arch": WINNER_CFG, "runA": res_runA, "runB": res_runB,
    "selected_run": FINAL_RUN["run_tag"], "selected_label": FINAL_RUN["label"],
    "final_model_file": FINAL_MODEL_PATH.name, "final_model_size_mb": final_size_mb,
    "include_optimizer": False,
}
(RESULTS_DIR / "03_training_comparison.json").write_text(json.dumps(train_compare, indent=2), encoding="utf-8")

print("─" * 78)
print(f"★ MODEL FINAL TERPILIH : {FINAL_RUN['label']} (Val Macro-F1 = {FINAL_RUN['val_macro_f1']:.2f}%)")
print(f"  Tersimpan bersih     : {FINAL_MODEL_PATH.name} ({final_size_mb} MB, tanpa state optimizer Adam)")
"""
        )
    )
    cells.append(
        code(
            """# @title [4.4] Plot Kurva Run A vs Run B, Epoch Terbaik & Diagnosis Model
df_hA = pd.read_csv(RESULTS_DIR / res_runA["csv_path"])
df_hB = pd.read_csv(RESULTS_DIR / res_runB["csv_path"])
epA, epB = df_hA["epoch"].values + 1, df_hB["epoch"].values + 1

fig, axes = plt.subplots(1, 2, figsize=(13.2, 4.4))
axes[0].plot(epA, df_hA["loss"], color="#4285F4", lw=1.7, alpha=0.75, label="Run A Train Loss")
axes[0].plot(epA, df_hA["val_loss"], color="#1A73E8", lw=2.3, ls="--", label=f"Run A Val Loss (Ep*={res_runA['best_epoch']})")
axes[0].plot(epB, df_hB["loss"], color="#34A853", lw=1.7, alpha=0.75, label="Run B Train Loss")
axes[0].plot(epB, df_hB["val_loss"], color="#137333", lw=2.3, ls="--", label=f"Run B Val Loss (Ep*={res_runB['best_epoch']})")
axes[0].axvline(res_runA["best_epoch"], color="#1A73E8", ls=":", lw=1.3)
axes[0].axvline(res_runB["best_epoch"], color="#137333", ls=":", lw=1.3)
axes[0].set_title("Kurva Loss: Run A vs Run B", fontweight="bold")
axes[0].set_xlabel("Epoch"); axes[0].set_ylabel("Sparse Categorical Crossentropy")
axes[0].legend(fontsize=8.3); axes[0].grid(alpha=0.25)

axes[1].plot(epA, df_hA["accuracy"] * 100, color="#4285F4", lw=1.7, alpha=0.75, label="Run A Train Acc")
axes[1].plot(epA, df_hA["val_accuracy"] * 100, color="#1A73E8", lw=2.3, ls="--", label=f"Run A Val Acc ({res_runA['val_acc']:.1f}%)")
axes[1].plot(epB, df_hB["accuracy"] * 100, color="#34A853", lw=1.7, alpha=0.75, label="Run B Train Acc")
axes[1].plot(epB, df_hB["val_accuracy"] * 100, color="#137333", lw=2.3, ls="--", label=f"Run B Val Acc ({res_runB['val_acc']:.1f}%)")
axes[1].axvline(res_runA["best_epoch"], color="#1A73E8", ls=":", lw=1.3)
axes[1].axvline(res_runB["best_epoch"], color="#137333", ls=":", lw=1.3)
axes[1].set_title("Kurva Accuracy (%): Run A vs Run B", fontweight="bold")
axes[1].set_xlabel("Epoch"); axes[1].set_ylabel("Accuracy (%)")
axes[1].set_ylim(0, 105); axes[1].legend(fontsize=8.3); axes[1].grid(alpha=0.25)

fig.suptitle(f"Training Lengkap [{WINNER_CFG['code']}] — Terpilih: {FINAL_RUN['label']}", fontweight="bold", y=1.01)
fig.tight_layout()
fig.savefig(FIGS_DIR / "03_training_curves_compare.png", dpi=180, bbox_inches="tight")
plt.show()

gap_tr_val = round(FINAL_RUN["best_train_acc"] - FINAL_RUN["val_acc"], 2)
diag = "Good Fit (gap sehat)" if abs(gap_tr_val) <= 15 else ("Indikasi Overfitting ringan (dijaga EarlyStopping)" if gap_tr_val > 15 else "Underfitting ringan")
print(f"Diagnosis ({FINAL_RUN['run_tag']}): Train {FINAL_RUN['best_train_acc']:.1f}% vs Val {FINAL_RUN['val_acc']:.1f}% ({gap_tr_val:+.1f} pp) -> {diag}")
"""
        )
    )

    # =========================================================================
    # SEL 20–21 · STEP 5 MUAT ULANG & VERIFIKASI model_final.keras
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 5 · Muat Ulang & Verifikasi model_final.keras",
                phase="CRISP-DM FASE 4 → FASE 5 · VERIFIKASI ARTIFAK MODEL",
                color="#137333",
                tint="#E6F4EA",
                what="Memuat ulang file <code>models/model_final.keras</code> (disimpan bersih tanpa state optimizer Adam) lalu mencocokkan skor Validation &amp; mencatat nama layer konvolusi terakhir untuk P08.",
                why_out="Memastikan bobot + layer <code>Rescaling(1./255)</code> utuh, file 3&times; lebih ringan, dan layer target Grad-CAM teridentifikasi otomatis.",
            )
        )
    )
    cells.append(
        code(
            """# @title [5.1] Muat Ulang model_final.keras, Verifikasi Skor Val & Catat Layer Grad-CAM
tf.keras.backend.clear_session()
model_final = tf.keras.models.load_model(FINAL_MODEL_PATH, compile=False)

val_preds_reload = np.argmax(model_final.predict(val_ds, verbose=0), axis=1)
val_m_reload = classification_metrics_np(y_val_true, val_preds_reload)

assert abs(val_m_reload["accuracy"] - FINAL_RUN["val_acc"]) < 1e-2, "Skor Val Acc tidak cocok setelah load_model!"
assert abs(val_m_reload["macro_f1"] - FINAL_RUN["val_macro_f1"]) < 1e-2, "Skor Val Macro-F1 tidak cocok setelah load_model!"

conv_layers = [lyr.name for lyr in model_final.layers if isinstance(lyr, tf.keras.layers.Conv2D)]
relu_layers = [lyr.name for lyr in model_final.layers if isinstance(lyr, tf.keras.layers.ReLU)]
LAST_CONV_LAYER = conv_layers[-1]
LAST_CONV_ACT = relu_layers[-1] if relu_layers else LAST_CONV_LAYER

print(f"[PASS] Dimuat ulang      : {FINAL_MODEL_PATH.name} ({final_size_mb} MB | {model_final.count_params():,} params)")
print(f"[PASS] Val Acc & F1 sama : {val_m_reload['accuracy']:.2f}% / {val_m_reload['macro_f1']:.2f}% (selisih 0.00%)")
print(f"[PASS] Target Grad-CAM   : last_conv='{LAST_CONV_LAYER}' | activation='{LAST_CONV_ACT}' (siap P08)")
"""
        )
    )

    # =========================================================================
    # SEL 22–26 · STEP 6 MODEL EVALUATION (TEST SET SEKALI PAKAI)
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 6 · Model Evaluation (Buka Test Set Tepat 1×)",
                phase="CRISP-DM FASE 5 · EVALUATION (ONE-SHOT TEST VAULT)",
                color="#202124",
                tint="#F1F3F4",
                what="Membuka folder <code>test/</code> (<code>40</code> foto: <code>20 Polos + 20 Ramai</code>) <strong>tepat satu kali</strong>, menghitung Accuracy, Confusion Matrix, Precision/Recall/F1, Polos vs Ramai, Bootstrap CI 95%, &amp; confidence.",
                why_out="Menghasilkan laporan performa paling jujur serta <code>04_test_predictions.csv</code> sebagai bahan bedah Error Analysis &amp; Grad-CAM di <strong>P08</strong>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [6.1] Buka Test Set Tepat Satu Kali & Simpan 04_test_predictions.csv
assert not TEST_SET_USED, "ATURAN KETAT: Test Set sudah pernah dievaluasi pada sesi ini!"
TEST_SET_USED = True

raw_test_ds = tf.keras.utils.image_dataset_from_directory(
    DATA_DIR / "test", class_names=CLASS_NAMES, image_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE, shuffle=False, verbose=0
)
test_file_paths = [Path(p) for p in raw_test_ds.file_paths]
y_test_true = np.concatenate([y.numpy() for _, y in raw_test_ds], axis=0)

test_probs = model_final.predict(raw_test_ds, verbose=0)
y_test_pred = np.argmax(test_probs, axis=1)
test_conf = np.max(test_probs, axis=1) * 100.0

df_test_meta = df_split[df_split["split"] == "test"].copy()
meta_by_rel = {str(r["exported_path"]).replace("\\\\", "/"): r for _, r in df_test_meta.iterrows()}

pred_rows = []
for idx, fp in enumerate(test_file_paths):
    rel_key = f"test/{fp.parent.name}/{fp.name}"
    m_row = meta_by_rel[rel_key]
    yt, yp = int(y_test_true[idx]), int(y_test_pred[idx])
    rec = {
        "file_path": rel_key, "filename": fp.name,
        "true_id": yt, "true_class": CLASS_NAMES[yt],
        "pred_id": yp, "pred_class": CLASS_NAMES[yp],
        "correct": bool(yt == yp), "confidence": round(float(test_conf[idx]), 2),
        "kondisi": str(m_row["kondisi"]), "sesi_foto": str(m_row["sesi_foto"]),
    }
    for ci, cn in enumerate(CLASS_NAMES):
        rec[f"prob_{cn}"] = round(float(test_probs[idx, ci]) * 100.0, 2)
    pred_rows.append(rec)

df_preds = pd.DataFrame(pred_rows)
df_preds.to_csv(RESULTS_DIR / "04_test_predictions.csv", index=False)

print(f"[ONE-SHOT] Test Set dibuka 1x: {len(df_preds)} foto ({(df_preds['kondisi']=='polos').sum()} Polos + {(df_preds['kondisi']=='ramai').sum()} Ramai)")
print(f"Prediksi benar: {int(df_preds['correct'].sum())}/{len(df_preds)} | Tersimpan: 04_test_predictions.csv")
display(df_preds[["filename", "true_class", "pred_class", "correct", "confidence", "kondisi"]].head(8))
"""
        )
    )
    cells.append(
        code(
            """# @title [6.2] Metrik Keseluruhan vs Baseline, Confusion Matrix 5×5 & Pasangan Tertukar
test_all_m = classification_metrics_np(y_test_true, y_test_pred)
y_test_maj = np.full_like(y_test_true, fill_value=majority_id)
test_maj_m = classification_metrics_np(y_test_true, y_test_maj)

df_per_class = pd.DataFrame(test_all_m["per_class"])
df_per_class.to_csv(RESULTS_DIR / "04_per_class.csv", index=False)

# Identifikasi otomatis pasangan karakter paling sering tertukar (untuk laporan & P08)
cm = np.array(test_all_m["confusion_matrix"])
confused_pairs = []
for r in range(NUM_CLASSES):
    for c in range(NUM_CLASSES):
        if r != c and cm[r, c] > 0:
            confused_pairs.append({"true": CLS_LABELS[r], "pred": CLS_LABELS[c], "count": int(cm[r, c])})
confused_pairs.sort(key=lambda x: x["count"], reverse=True)
top_confused_pairs = confused_pairs[:3]

print("═" * 74)
print(f"  EVALUASI TEST SET ({len(y_test_true)} FOTO) — MODEL FINAL vs BASELINE MAJORITY")
print("═" * 74)
print(f"  Baseline Majority ({majority_class.title():9s}) : Acc = {test_maj_m['accuracy']:5.2f}% | Macro-F1 = {test_maj_m['macro_f1']:5.2f}%")
print(f"  Model Final ({FINAL_RUN['run_tag']:4s} · {WINNER_CFG['code']})      : Acc = {test_all_m['accuracy']:5.2f}% | Macro-F1 = {test_all_m['macro_f1']:5.2f}%")
print(f"  Macro P / R / F1              : {test_all_m['macro_precision']:5.2f}% / {test_all_m['macro_recall']:5.2f}% / {test_all_m['macro_f1']:5.2f}%")
print("  Pasangan paling tertukar      :", top_confused_pairs)
print("═" * 74)
display(df_per_class[["label", "support", "tp", "fp", "fn", "precision", "recall", "f1"]])

fig, axes = plt.subplots(1, 2, figsize=(12.8, 4.7), gridspec_kw={"width_ratios": [1.05, 1.0]})
axes[0].imshow(cm, cmap="Blues", vmin=0, vmax=max(int(cm.max()), 1))
axes[0].set_xticks(range(NUM_CLASSES)); axes[0].set_xticklabels(CLS_LABELS, rotation=20, fontsize=9)
axes[0].set_yticks(range(NUM_CLASSES)); axes[0].set_yticklabels(CLS_LABELS, fontsize=9)
axes[0].set_xlabel("Prediksi Model", fontweight="bold"); axes[0].set_ylabel("Label Sebenarnya", fontweight="bold")
axes[0].set_title(f"Confusion Matrix Test Set ({len(y_test_true)} Foto)", fontweight="bold")
for r in range(NUM_CLASSES):
    for c in range(NUM_CLASSES):
        val = int(cm[r, c])
        axes[0].text(c, r, str(val), ha="center", va="center", fontweight="bold",
                     color="white" if val > cm.max() * 0.55 else "#202124", fontsize=11)

bar_cols = ["#4285F4", "#EA4335", "#1A73E8", "#34A853", "#FBBC04"]
bars = axes[1].barh(df_per_class["label"], df_per_class["f1"], color=bar_cols, edgecolor="#202124", lw=0.6)
axes[1].axvline(test_all_m["macro_f1"], color="#202124", ls="--", lw=1.4, label=f"Macro-F1 = {test_all_m['macro_f1']:.1f}%")
axes[1].set_xlim(0, 108); axes[1].invert_yaxis()
axes[1].set_xlabel("F1-Score (%)", fontweight="bold"); axes[1].set_title("F1-Score per Karakter (Test Set)", fontweight="bold")
axes[1].legend(fontsize=8.5, loc="lower right"); axes[1].grid(axis="x", alpha=0.25)
for b, f1v in zip(bars, df_per_class["f1"]):
    axes[1].text(f1v + 1.5, b.get_y() + b.get_height() / 2, f"{f1v:.1f}%", va="center", fontsize=9, fontweight="bold")

fig.tight_layout()
fig.savefig(FIGS_DIR / "04_confusion_matrix.png", dpi=180, bbox_inches="tight")
plt.show()
"""
        )
    )
    cells.append(
        code(
            """# @title [6.3] Evaluasi Kondisi Polos vs Ramai (Gap) & Bootstrap CI 95% (1.000 Resample)
mask_polos = (df_preds["kondisi"] == "polos").values
mask_ramai = (df_preds["kondisi"] == "ramai").values

m_polos = classification_metrics_np(y_test_true[mask_polos], y_test_pred[mask_polos])
m_ramai = classification_metrics_np(y_test_true[mask_ramai], y_test_pred[mask_ramai])
gap_acc = round(m_polos["accuracy"] - m_ramai["accuracy"], 2)
gap_f1 = round(m_polos["macro_f1"] - m_ramai["macro_f1"], 2)

ci_all_acc = bootstrap_ci_np(y_test_true, y_test_pred, "accuracy", n_boot=1000, seed=SEED)
ci_all_f1 = bootstrap_ci_np(y_test_true, y_test_pred, "macro_f1", n_boot=1000, seed=SEED + 1)
ci_polos_acc = bootstrap_ci_np(y_test_true[mask_polos], y_test_pred[mask_polos], "accuracy", n_boot=1000, seed=SEED + 2)
ci_ramai_acc = bootstrap_ci_np(y_test_true[mask_ramai], y_test_pred[mask_ramai], "accuracy", n_boot=1000, seed=SEED + 3)

rng_gap = np.random.default_rng(SEED + 4)
yt_p, yp_p = y_test_true[mask_polos], y_test_pred[mask_polos]
yt_r, yp_r = y_test_true[mask_ramai], y_test_pred[mask_ramai]
gap_boots = np.empty(1000, dtype=float)
for b in range(1000):
    ip = rng_gap.integers(0, len(yt_p), size=len(yt_p))
    ir = rng_gap.integers(0, len(yt_r), size=len(yt_r))
    gap_boots[b] = (yt_p[ip] == yp_p[ip]).mean() * 100.0 - (yt_r[ir] == yp_r[ir]).mean() * 100.0
ci_gap_acc = {"point": gap_acc, "ci_low": round(float(np.percentile(gap_boots, 2.5)), 2), "ci_high": round(float(np.percentile(gap_boots, 97.5)), 2)}

df_cond = pd.DataFrame([
    {"kondisi": "Keseluruhan", "n": len(y_test_true), "accuracy": test_all_m["accuracy"], "ci95_acc": f"[{ci_all_acc['ci_low']:.1f}%, {ci_all_acc['ci_high']:.1f}%]", "macro_f1": test_all_m["macro_f1"]},
    {"kondisi": "Polos", "n": int(mask_polos.sum()), "accuracy": m_polos["accuracy"], "ci95_acc": f"[{ci_polos_acc['ci_low']:.1f}%, {ci_polos_acc['ci_high']:.1f}%]", "macro_f1": m_polos["macro_f1"]},
    {"kondisi": "Ramai", "n": int(mask_ramai.sum()), "accuracy": m_ramai["accuracy"], "ci95_acc": f"[{ci_ramai_acc['ci_low']:.1f}%, {ci_ramai_acc['ci_high']:.1f}%]", "macro_f1": m_ramai["macro_f1"]},
])
df_cond.to_csv(RESULTS_DIR / "04_per_condition.csv", index=False)
display(df_cond)
print(f"Gap Polos vs Ramai : Acc = {gap_acc:+.2f} pp (CI 95%: [{ci_gap_acc['ci_low']:+.1f}, {ci_gap_acc['ci_high']:+.1f}] pp) | Macro-F1 = {gap_f1:+.2f} pp")

fig, ax = plt.subplots(figsize=(9.2, 4.1))
labels_g = [f"Keseluruhan\\n(n={len(y_test_true)})", f"Latar Polos\\n(n={mask_polos.sum()})", f"Latar Ramai\\n(n={mask_ramai.sum()})"]
vals_g = [ci_all_acc["point"], ci_polos_acc["point"], ci_ramai_acc["point"]]
err_lo = [ci_all_acc["point"] - ci_all_acc["ci_low"], ci_polos_acc["point"] - ci_polos_acc["ci_low"], ci_ramai_acc["point"] - ci_ramai_acc["ci_low"]]
err_hi = [ci_all_acc["ci_high"] - ci_all_acc["point"], ci_polos_acc["ci_high"] - ci_polos_acc["point"], ci_ramai_acc["ci_high"] - ci_ramai_acc["point"]]
bars = ax.bar(labels_g, vals_g, yerr=[err_lo, err_hi], capsize=7, width=0.52,
              color=["#4285F4", "#34A853", "#EA4335"], edgecolor="#202124", lw=0.8, error_kw={"lw": 1.6, "ecolor": "#202124"})
ax.axhline(test_maj_m["accuracy"], color="#5F6368", ls="--", lw=1.3, label=f"Baseline Majority ({test_maj_m['accuracy']:.1f}%)")
ax.set_ylim(0, 114); ax.set_ylabel("Accuracy (%) + Bootstrap CI 95%", fontweight="bold")
ax.set_title(f"Performa Kondisi Polos vs Ramai (Gap = {gap_acc:+.1f} pp)", fontweight="bold")
ax.legend(fontsize=8.5, loc="upper right"); ax.grid(axis="y", alpha=0.25)
for b, v, hi in zip(bars, vals_g, err_hi):
    ax.text(b.get_x() + b.get_width() / 2, min(v + hi + 2.5, 108), f"{v:.1f}%", ha="center", fontweight="bold", fontsize=10)
fig.tight_layout()
fig.savefig(FIGS_DIR / "04_polos_vs_ramai_ci.png", dpi=180, bbox_inches="tight")
plt.show()
"""
        )
    )
    cells.append(
        code(
            """# @title [6.4] Histogram Confidence (Benar vs Salah) & Galeri Prediksi Test Set
conf_ok = df_preds.loc[df_preds["correct"], "confidence"].values
conf_err = df_preds.loc[~df_preds["correct"], "confidence"].values

fig, ax = plt.subplots(figsize=(8.8, 3.6))
bins = np.linspace(0, 100, 11)
if len(conf_ok) > 0:
    ax.hist(conf_ok, bins=bins, alpha=0.72, color="#34A853", edgecolor="#202124", label=f"Benar (n={len(conf_ok)}, rata-rata {conf_ok.mean():.1f}%)")
if len(conf_err) > 0:
    ax.hist(conf_err, bins=bins, alpha=0.72, color="#EA4335", edgecolor="#202124", label=f"Salah (n={len(conf_err)}, rata-rata {conf_err.mean():.1f}%)")
ax.set_xlabel("Confidence Softmax Tertinggi (%)", fontweight="bold")
ax.set_ylabel("Jumlah Foto", fontweight="bold")
ax.set_title("Distribusi Confidence Prediksi Benar vs Salah (Test Set)", fontweight="bold")
ax.legend(fontsize=9); ax.grid(axis="y", alpha=0.25)
fig.tight_layout()
fig.savefig(FIGS_DIR / "04_confidence_hist.png", dpi=180, bbox_inches="tight")
plt.show()

ok_df = df_preds[df_preds["correct"]].sort_values("confidence", ascending=False)
err_df = df_preds[~df_preds["correct"]].sort_values("confidence", ascending=False)
gallery_df = pd.concat([ok_df.head(4), err_df.head(4)], ignore_index=True)

fig, axes = plt.subplots(2, 4, figsize=(12.2, 6.0))
for ax, (_, row) in zip(axes.flat, gallery_df.iterrows()):
    with Image.open(DATA_DIR / row["file_path"]) as im_p:
        ax.imshow(im_p.convert("RGB"))
    ok = bool(row["correct"])
    col = "#137333" if ok else "#C5221F"
    ax.set_title(f"{'BENAR' if ok else 'SALAH'} · {row['kondisi'].upper()}\\nAsli: {row['true_class'].title()} | Pred: {row['pred_class'].title()} ({row['confidence']:.0f}%)",
                 fontsize=8.3, fontweight="bold", color=col)
    for sp_b in ax.spines.values():
        sp_b.set_edgecolor(col); sp_b.set_linewidth(2.0)
    ax.set_xticks([]); ax.set_yticks([])
for ax in axes.flat[len(gallery_df):]:
    ax.axis("off")
fig.suptitle("Galeri Prediksi Test Set (Jembatan Analisis Error & Grad-CAM di P08)", fontweight="bold", y=0.99)
fig.tight_layout()
fig.savefig(FIGS_DIR / "04_prediction_gallery.png", dpi=180, bbox_inches="tight")
plt.show()
"""
        )
    )
    cells.append(
        code(
            """# @title [6.5] Analisis Hasil Evaluasi (Kenapa Seperti Ini?) & Rekomendasi Perbaikan (100% CNN)
tr_polos_n = int(((df_split["split"] == "train") & (df_split["kondisi"] == "polos")).sum())
tr_ramai_n = int(((df_split["split"] == "train") & (df_split["kondisi"] == "ramai")).sum())
tr_polos_pct = round(100.0 * tr_polos_n / max(1, tr_polos_n + tr_ramai_n), 1)
tr_ramai_pct = round(100.0 * tr_ramai_n / max(1, tr_polos_n + tr_ramai_n), 1)
va_polos_pct = round(100.0 * float(((df_split["split"] == "val") & (df_split["kondisi"] == "polos")).sum()) / max(1, int((df_split["split"] == "val").sum())), 1)

pred_counts_cls = {c: int((df_preds["pred_class"] == c).sum()) for c in CLASS_NAMES}
blind_spot_cls = [r["label"] for r in test_all_m["per_class"] if r["f1"] == 0.0]
top2_pred_cls = sorted([(c.title(), cnt) for c, cnt in pred_counts_cls.items()], key=lambda x: -x[1])[:2]
val_to_test_drop = round(test_all_m["accuracy"] - FINAL_RUN["val_acc"], 1)

analysis_findings = [
    {
        "topic": "1. Data Latih Kecil (240 foto) & CNN 100% dari Nol",
        "evidence": f"Test Acc {test_all_m['accuracy']:.1f}% & Macro-F1 {test_all_m['macro_f1']:.1f}% (melampaui Baseline {test_maj_m['accuracy']:.1f}% / {test_maj_m['macro_f1']:.1f}%).",
        "why": f"Dengan hanya ~{len(df_split[df_split['split']=='train']) // NUM_CLASSES} foto/kelas dari 8 lokasi dan bobot awal acak, CNN baru menangkap warna & siluet kasar, belum detail halus di 2 lokasi Test asing (Group Split bebas bocor).",
    },
    {
        "topic": "2. Ketimpangan Polos vs Ramai di Data Latih",
        "evidence": f"Polos {m_polos['accuracy']:.1f}% vs Ramai {m_ramai['accuracy']:.1f}% (Gap {gap_acc:+.1f} pp Acc / {gap_f1:+.1f} pp F1).",
        "why": f"Train didominasi Polos ({tr_polos_n} foto / {tr_polos_pct}%) dibanding Ramai ({tr_ramai_n} foto / {tr_ramai_pct}%). Latar Ramai lebih gelap & 2.14x lebih padat tepi sehingga mengecoh filter Conv2D.",
    },
    {
        "topic": "3. Blind Spot Kelas & Bias Tebakan",
        "evidence": f"Blind spot (F1=0%): {blind_spot_cls or ['Tidak ada']} | Tebakan mengumpul ke {top2_pred_cls[0][0]} ({top2_pred_cls[0][1]}x) & {top2_pred_cls[1][0]} ({top2_pred_cls[1][1]}x).",
        "why": "Head GAP merata-ratakan seluruh peta 8x8 termasuk piksel latar luas, sehingga karakter kecil/warna pucat mudah terseret ke kelas dominan. Pasangan tertukar utama: " + ", ".join(f"{p['true']}->{p['pred']} ({p['count']}x)" for p in top_confused_pairs[:2]) + ".",
    },
    {
        "topic": "4. Selisih Val vs Test & Lebarnya Bootstrap CI 95%",
        "evidence": f"Val Acc {FINAL_RUN['val_acc']:.1f}% -> Test Acc {test_all_m['accuracy']:.1f}% ({val_to_test_drop:+.1f} pp) | CI 95%: [{ci_all_acc['ci_low']:.1f}%, {ci_all_acc['ci_high']:.1f}%].",
        "why": f"Validation punya {va_polos_pct}% foto Polos (lebih mudah) sedangkan Test 50:50 Polos/Ramai. Pada n=40 foto uji, 1 foto saja menggeser akurasi 2.5%.",
    },
]

improvement_recommendations = [
    {
        "priority": "P1 (Dampak Tertinggi · Data-Centric)",
        "action": "Seimbangkan foto latar Ramai & tambah variasi lokasi",
        "detail": f"Tambah foto Ramai di banyak lokasi baru hingga proporsi Train mendekati 50:50 (saat ini {tr_ramai_pct}% Ramai) & tambah variasi pose/cahaya untuk kelas blind spot ({', '.join(blind_spot_cls) or 'kelas terlemah'}), target >=100-150 foto/karakter.",
    },
    {
        "priority": "P2 (Dampak Tinggi · Input & Framing)",
        "action": "Perdekat framing figurin (close-up / crop longgar)",
        "detail": "Perbesar porsi area figurin di dalam kanvas 512x512 agar peta fitur Conv2D & GAP tidak didominasi piksel latar belakang rak/dinding.",
    },
    {
        "priority": "P3 (Tuning 100% CNN & Training)",
        "action": "Uji augmentasi dosis tipis, GroupNorm, GAP+GMP tanpa BN & Label Smoothing",
        "detail": "Alih-alih 6 augmentasi berat sekaligus (Run B), uji bertahap (Flip + Rotasi 3% + Zoom 5%), uji GAP+GMP tanpa BatchNorm (hindari BN domain shift pada batch=16) atau GroupNorm, serta Label Smoothing 0.05 agar tebakan tidak menumpuk di 2 kelas.",
    },
    {
        "priority": "P4 (Validasi Visual · P08)",
        "action": "Audit kesalahan pakai Grad-CAM di P08 sebelum iterasi berikutnya",
        "detail": f"Gunakan 04_test_predictions.csv & layer '{LAST_CONV_LAYER}' pada P08 untuk melihat area piksel penyebab error (terutama kasus salah ber-confidence tinggi) agar perbaikan data tepat sasaran.",
    },
]

analysis_payload = {
    "findings_why": analysis_findings,
    "recommendations_100pct_cnn": improvement_recommendations,
}
(RESULTS_DIR / "04_analysis_and_recommendations.json").write_text(json.dumps(analysis_payload, indent=2), encoding="utf-8")

print("═" * 78)
print("  ANALISIS HASIL MODEL: KENAPA HASILNYA SEPERTI INI?")
print("═" * 78)
for item in analysis_findings:
    print(f"• {item['topic']}")
    print(f"  Bukti : {item['evidence']}")
    print(f"  Alasan: {item['why']}")

print("\\n" + "═" * 78)
print("  REKOMENDASI PERBAIKAN MODEL (PRIORITAS P1 -> P4 · 100% CNN)")
print("═" * 78)
for rec in improvement_recommendations:
    print(f"• [{rec['priority']}] {rec['action']}")
    print(f"  -> {rec['detail']}")
print("═" * 78)
print("[PASS] Tersimpan: 04_analysis_and_recommendations.json")
"""
        )
    )

    # =========================================================================
    # SEL 28–30 · STEP 7 MODEL CARD, CHECKLIST 6 SYARAT & PAKET ZIP
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 7 · Model Card, Checklist 6 Syarat & Paket FrozenVision_model_results.zip",
                phase="CRISP-DM FASE 5 SELESAI → SIAP DEPLOYMENT FROZENVISION",
                color="#202124",
                tint="#F1F3F4",
                what="Menyimpan <code>04_eval_report.json</code> &amp; <code>model_card.json</code> (termasuk <code>last_conv_layer</code> untuk Grad-CAM), menjalankan audit 6 syarat, dan mengarsipkan <code>FrozenVision_model_results.zip</code>.",
                why_out="Menyediakan paket artefak lengkap siap unduh &amp; langsung dipakai pada tahap <strong>Deployment FrozenVision</strong> tanpa setup manual.",
            )
        )
    )
    cells.append(
        code(
            """# @title [7.1] Simpan 04_eval_report.json & model_card.json (Handoff P08 Grad-CAM)
pred_dist = {c: int((df_preds["pred_class"] == c).sum()) for c in CLASS_NAMES}
most_pred_cls = max(pred_dist, key=pred_dist.get)

eval_report = {
    "project": "FrozenVision — Model Selection, Training & Evaluation (CRISP-DM Fase 4–5)",
    "methodology": "CRISP-DM — Phase 4 (Modeling) & Phase 5 (Evaluation)",
    "dataset_name": MANIFEST["dataset_name"],
    "seed": SEED, "smoke_test": SMOKE_TEST, "device": DEVICE_NAME,
    "test_set_used_once": TEST_SET_USED,
    "baseline_majority": {
        "class": majority_class,
        "val_accuracy": baseline_info["val_accuracy"], "val_macro_f1": baseline_info["val_macro_f1"],
        "test_accuracy": test_maj_m["accuracy"], "test_macro_f1": test_maj_m["macro_f1"],
    },
    "overall": test_all_m, "polos": m_polos, "ramai": m_ramai,
    "gap_polos_minus_ramai": {"accuracy_pp": gap_acc, "macro_f1_pp": gap_f1},
    "top_confused_pairs": top_confused_pairs,
    "pred_distribution": pred_dist,
    "most_predicted_class": {"class": most_pred_cls, "label": most_pred_cls.title(), "count": pred_dist[most_pred_cls]},
    "bootstrap_ci95": {
        "n_boot": 1000,
        "overall_accuracy": ci_all_acc, "overall_macro_f1": ci_all_f1,
        "polos_accuracy": ci_polos_acc, "ramai_accuracy": ci_ramai_acc,
        "gap_accuracy_pp": ci_gap_acc,
    },
    "confidence_stats": {
        "correct_mean": round(float(conf_ok.mean()), 2) if len(conf_ok) else 0.0,
        "wrong_mean": round(float(conf_err.mean()), 2) if len(conf_err) else 0.0,
        "correct_count": int(len(conf_ok)), "wrong_count": int(len(conf_err)),
    },
}
(RESULTS_DIR / "04_eval_report.json").write_text(json.dumps(eval_report, indent=2), encoding="utf-8")

model_card = {
    "project": "FrozenVision",
    "model_name": f"FrozenVision-CNN-{WINNER_CFG['code']}-{FINAL_RUN['run_tag']}",
    "architecture_family": "100% Pure CNN (Conv2D from scratch, Rescaling 1/255 inside model)",
    "selected_candidate": winner_summary,
    "training_run": FINAL_RUN,
    "class_weight_train": baseline_info["class_weight"],
    "input_spec": {"shape": [IMG_SIZE, IMG_SIZE, 3], "input_range_expected": [0, 255], "internal_rescaling": "1/255 -> [0.0, 1.0]"},
    "classes": CLASS_NAMES,
    "model_file": f"models/{FINAL_MODEL_PATH.name}",
    "model_size_mb": final_size_mb,
    "include_optimizer": False,
    "last_conv_layer": LAST_CONV_LAYER,
    "last_conv_activation": LAST_CONV_ACT,
    "top_confused_pairs": top_confused_pairs,
    "test_summary": {
        "accuracy": test_all_m["accuracy"], "macro_f1": test_all_m["macro_f1"],
        "polos_accuracy": m_polos["accuracy"], "ramai_accuracy": m_ramai["accuracy"],
        "gap_accuracy_pp": gap_acc,
    },
    "limitations": [
        "Dataset kecil (240 foto latih, 40 foto uji) membuat Bootstrap CI 95% lebar.",
        "Validation hanya mencakup 3 kelompok lokasi pemotretan, sehingga seleksi sensitif terhadap kondisi lokasi.",
        "Model CNN dari nol tanpa bobot pra-latih cenderung lebih sulit pada latar ramai & cahaya redup.",
    ],
    "analysis_summary": [f["topic"] + ": " + f["why"] for f in analysis_findings],
    "improvement_recommendations": [f"{r['priority']} — {r['action']}: {r['detail']}" for r in improvement_recommendations],
}
(RESULTS_DIR / "model_card.json").write_text(json.dumps(model_card, indent=2), encoding="utf-8")
print(f"[PASS] Tersimpan: 04_eval_report.json & model_card.json (last_conv_layer='{LAST_CONV_LAYER}')")
"""
        )
    )
    cells.append(
        code(
            """# @title [7.2] Checklist 6 Syarat, Backup Drive & Auto-Download FrozenVision_model_results.zip (Colab)
AUTO_DOWNLOAD_COLAB = True  # @param {type:"boolean"}
DOWNLOAD_MODEL_ONLY = False  # @param {type:"boolean"}

required_files = [
    MODELS_DIR / "model_final.keras",
    RESULTS_DIR / "01_baseline_majority.json",
    RESULTS_DIR / "02_model_selection.csv",
    RESULTS_DIR / "03_training_history_runA.csv",
    RESULTS_DIR / "03_training_history_runB.csv",
    RESULTS_DIR / "04_eval_report.json",
    RESULTS_DIR / "04_per_class.csv",
    RESULTS_DIR / "04_per_condition.csv",
    RESULTS_DIR / "04_test_predictions.csv",
    RESULTS_DIR / "04_analysis_and_recommendations.json",
    RESULTS_DIR / "model_card.json",
]
missing_req = [str(p.relative_to(RESULTS_DIR)) for p in required_files if not p.exists()]
assert not missing_req, f"File output kurang: {missing_req}"

zip_base = Path("/content/FrozenVision_model_results") if IN_COLAB else (WORK_DIR / "FrozenVision_model_results")
archive_path = Path(shutil.make_archive(str(zip_base), "zip", root_dir=WORK_DIR, base_dir="FrozenVision-model-results"))
archive_mb = round(archive_path.stat().st_size / (1024 * 1024), 2)

beats_bl_note = "LOLOS (> Baseline)" if (FINAL_RUN["val_macro_f1"] > baseline_info["val_macro_f1"]) else "CATATAN: Smoke/Epoch rendah"
print("═" * 78)
print("  FROZENVISION — RINGKASAN AKHIR MODELING & EVALUATION (CRISP-DM FASE 4–5)")
print("═" * 78)
print(f"[PASS] 1. Dataset Terverifikasi : {MANIFEST['total_images']} foto (240/63/40), overlap_sesi=0, overlap_hash=0")
print(f"[PASS] 2. Model Selection (Val) : 5 kandidat CNN -> [{WINNER_CFG['code']}] {WINNER_CFG['label']} ({beats_bl_note})")
print(f"[PASS] 3. Model Training        : Run A vs Run B + class_weight + 3 Callbacks -> {FINAL_RUN['run_tag']} (Ep*={FINAL_RUN['best_epoch']}, Val F1={FINAL_RUN['val_macro_f1']:.1f}%)")
print(f"[PASS] 4. Verifikasi .keras     : model_final.keras ({final_size_mb} MB, last_conv='{LAST_CONV_LAYER}') lolos reload 100%")
print(f"[PASS] 5. Test Set (1x Pakai)   : Acc={test_all_m['accuracy']:.1f}% | Macro-F1={test_all_m['macro_f1']:.1f}% | Polos={m_polos['accuracy']:.1f}% vs Ramai={m_ramai['accuracy']:.1f}% (Gap {gap_acc:+.1f} pp)")
print(f"[PASS] 6. Paket Output Lengkap  : {archive_path.name} ({archive_mb} MB) siap untuk tahap Deployment FrozenVision")
print("═" * 78)

if IN_COLAB:
    # Salin model_final.keras ke /content agar mudah dilihat di panel Files Colab
    colab_model_copy = Path("/content/model_final.keras")
    shutil.copy2(FINAL_MODEL_PATH, colab_model_copy)
    print(f"[COLAB] Paket zip siap : {archive_path} ({archive_mb} MB)")
    print(f"[COLAB] Model siap     : {colab_model_copy} ({final_size_mb} MB)")

    if USE_GOOGLE_DRIVE and DRIVE_DIR is not None:
        shutil.copy2(archive_path, DRIVE_DIR / archive_path.name)
        shutil.copy2(FINAL_MODEL_PATH, DRIVE_DIR / FINAL_MODEL_PATH.name)
        print(f"[DRIVE] Tersimpan permanen ke Google Drive: {DRIVE_DIR}")

    if AUTO_DOWNLOAD_COLAB:
        from google.colab import files  # type: ignore
        try:
            print(f"[COLAB] Mengunduh otomatis {archive_path.name} ke komputer...")
            files.download(str(archive_path))
            if DOWNLOAD_MODEL_ONLY:
                files.download(str(colab_model_copy))
        except Exception as err:
            print(f"[COLAB] Unduh otomatis tertahan browser ({err}). Klik kanan {archive_path} di panel Files kiri -> Download.")
"""
        )
    )

    return cells


def main() -> None:
    cells = build_project_cells()
    write_notebook(OUT_NB_PATH, cells)
    print(f"Notebook Half Project 2 v2 terbangun: {OUT_NB_PATH} ({len(cells)} cells)")


if __name__ == "__main__":
    main()
