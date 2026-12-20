"""Part 1 of FrozenVision Master End-to-End Notebook (CP0 -> CP3):
- CP0: Control Panel, Reproducibility (SEED=42), Checkpoint Engine & Raw Data Discovery
- CP1: CRISP-DM Phases 1-3 — Data Preparation (Collection, Annotation, EDA, Group Split, Letterbox 512, tf.data)
- CP2: CRISP-DM Phase 4A — Baseline Majority, class_weight & Fair-Budget Model Selection (5 Pure CNN Candidates)
- CP3: CRISP-DM Phase 4B — Full Model Training (Run A vs Run B, EDA Augmentation, 3 Callbacks) & Clean .keras Export
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.notebook_builder import code, md  # noqa: E402


def stage_card(
    *,
    cp_id: str,
    title: str,
    phase: str,
    color: str,
    tint: str,
    what: str,
    gate: str,
) -> str:
    return f"""---
## {cp_id} · {title}

<div style="border:1.5px solid {color}; border-radius:10px; overflow:hidden; background:#FFFFFF; color:#202124; margin:4px 0 10px 0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <div style="background:{tint}; padding:6px 12px; border-bottom:1px solid {color}; font-size:11px; font-weight:800; color:{color}; letter-spacing:0.03em;">
    {phase} &middot; CHECKPOINT {cp_id}
  </div>
  <table style="width:100%; table-layout:fixed; border-collapse:collapse; font-size:12.5px;">
    <tr>
      <td style="width:52%; padding:9px 12px; border-right:1px solid #E0E3E7; vertical-align:top; color:#202124; word-break:break-word;">
        <strong style="color:{color};">Proses Utama:</strong> {what}
      </td>
      <td style="width:48%; padding:9px 12px; vertical-align:top; color:#202124; word-break:break-word;">
        <strong style="color:#137333;">Checkpoint &amp; Gerbang Lulus:</strong> {gate}
      </td>
    </tr>
  </table>
</div>
"""


def build_part1_cells() -> list:
    cells = []

    # =========================================================================
    # SEL 01 · MASTER COVER & FULL CRISP-DM CHECKPOINT ROADMAP
    # =========================================================================
    cells.append(
        md(
            """# FrozenVision — Master End-to-End Deep Learning Project (CRISP-DM Fase 1–6)

<div style="border:1.5px solid #DADCE0; border-radius:14px; overflow:hidden; background:#FFFFFF; color:#202124; margin:6px 0 14px 0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <div style="height:6px; background:linear-gradient(90deg,#4285F4 0%,#4285F4 25%,#EA4335 25%,#EA4335 50%,#FBBC04 50%,#FBBC04 75%,#34A853 75%,#34A853 100%);"></div>
  <div style="padding:18px 20px;">
    <div style="display:inline-block; background:#E6F4EA; color:#137333; font-size:11px; font-weight:800; padding:4px 12px; border-radius:999px; border:1px solid #A8DAB5; letter-spacing:0.04em;">
      FINAL PROJECT MASTER REFERENCE &middot; CRISP-DM FASE 1&ndash;6 &middot; 100% PURE CNN &middot; CHECKPOINTED
    </div>
    <p style="margin:11px 0 10px 0; font-size:13.8px; color:#202124; line-height:1.55;">
      Notebook referensi <strong>end-to-end terintegrasi</strong> untuk proyek klasifikasi 5 figur karakter Disney Frozen (<em>Anna, Christoph, Elsa, Olaf, Sven</em>) menggunakan <strong>100% Convolutional Neural Network (CNN) standar</strong>. Menggabungkan seluruh rangkaian dari <strong>Data Mentah (.HEIC) &rarr; Data Preparation &rarr; Model Selection &rarr; Model Training &rarr; Honest Evaluation &rarr; Error Analysis &amp; Grad-CAM &rarr; Aplikasi Web 4-Tab &amp; 4-Bahasa (ID/EN/DE/FR) Siap Deploy</strong> dalam satu alur ber-<strong>Checkpoint (CP1&ndash;CP6)</strong>.
    </p>
    <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-left:4px solid #4285F4; border-radius:8px; padding:9px 13px; font-size:12.5px; color:#202124; line-height:1.5;">
      <strong>3 Mode Eksekusi Cerdas (atur di Sel 03):</strong><br/>
      &bull; <code>RESUME_FROM_CHECKPOINT</code> <em>(Default &mdash; Tercepat &amp; Aman)</em>: Otomatis melewati checkpoint yang sudah terverifikasi valid, lalu melanjutkan tahap berikutnya.<br/>
      &bull; <code>FULL</code>: Menjalankan seluruh 6 fase CRISP-DM dari awal (<code>FrozenVision_raw.zip</code> &rarr; <code>FrozenVision.zip</code>, ~3&ndash;4 menit di Colab T4 GPU).<br/>
      &bull; <code>FAST_DEMO</code>: Uji cepat end-to-end 1&ndash;2 epoch (~60&ndash;90 detik) untuk memastikan seluruh pipeline bebas error.
    </div>
  </div>
</div>

### Peta Lengkap 6 Checkpoint End-to-End (`CP0 → CP6`)

| Checkpoint | Fase CRISP-DM | Proses Utama | Output &amp; Artefak Kunci | Lokasi Simpan |
|---|---|---|---|---|
| **CP0** | Setup &amp; Kontrol | Kunci `SEED=42`, deteksi Colab/Lokal/Drive, mesin checkpoint, temukan `FrozenVision_raw.zip` | Lingkungan terverifikasi &amp; peta folder | `02_checkpoints/CHECKPOINT_MANIFEST.json` |
| **CP1** | Fase 1–3 · Data Preparation | Unzip `.HEIC→.JPG`, EXIF, `verify()`, `SHA-256`, Annotation, EDA Polos vs Ramai, Group Split `70/20/10`, Letterbox `512×512`, `tf.data` | `dataset-final/`, `split_log.csv`, `ready_to_train.json`, **`FrozenVision_dataset.zip`** | `02_checkpoints/CP1_data_preparation/` |
| **CP2** | Fase 4A · Model Selection | Verifikasi 0 leakage, kunci Test Vault, Baseline Majority, `class_weight`, adu adil 5 kandidat CNN (`C1–C5`) di Validation | `01_baseline_majority.json`, `02_model_selection.csv`, kurva 5 kandidat | `02_checkpoints/CP2_model_selection/` |
| **CP3** | Fase 4B · Model Training | Latih pemenang (`Run A` tanpa aug vs `Run B` aug Train-Only EDA) + 3 Callbacks, simpan &amp; reload bersih `.keras` | **`model_final.keras`** (`1.19 MB`, `0.00%` selisih reload), kurva training | `02_checkpoints/CP3_model_training/` |
| **CP4** | Fase 5A · Model Evaluation | Buka Test Vault **tepat 1×** (`40` foto), Confusion Matrix, Macro-F1, Polos vs Ramai, Bootstrap CI 95%, Diagnosis &amp; Rekomendasi P1–P4 | `04_eval_report.json`, `model_card.json`, **`FrozenVision_model_results.zip`** | `02_checkpoints/CP4_model_evaluation/` |
| **CP5** | Fase 5B · Error &amp; Grad-CAM | Taksonomi error, *Overconfident Errors* (`>=50%`), peta panas **Grad-CAM** nyata (`relu_4`), fokus Tengah vs Tepi &amp; keterbatasan ilmiah | `05_error_analysis.csv`, `05_gradcam_attention.csv`, `gradcam_40/`, matriks 2×2 | `02_checkpoints/CP5_error_analysis_gradcam/` |
| **CP6** | Fase 6 · Model Deployment | `inference_utils.py` anti-skew (`10/10`), Guardrail Threshold, benchmark CPU, rakit web app **FrozenVision** (4 Tab · ID/EN/DE/FR), smoke test &amp; preview | **`04_web_app/FrozenVision/`**, **`03_outputs/FrozenVision.zip`**, `EXECUTIVE_SUMMARY.md` | `02_checkpoints/CP6_deployment_verification/` |
"""
        )
    )

    # =========================================================================
    # SEL 02–04 · CP0 SETUP, CONTROL PANEL & CHECKPOINT ENGINE
    # =========================================================================
    cells.append(
        md(
            stage_card(
                cp_id="CP0",
                title="Setup Lingkungan, Control Panel & Mesin Checkpoint",
                phase="CRISP-DM FASE 1 · BUSINESS UNDERSTANDING & ENGINEERING SETUP",
                color="#1A73E8",
                tint="#E8F0FE",
                what="Mengatur mode eksekusi (<code>RESUME_FROM_CHECKPOINT</code> / <code>FULL</code> / <code>FAST_DEMO</code>), mengunci <code>SEED=42</code>, menyiapkan penyimpanan checkpoint (lokal atau Google Drive), dan mendeteksi <code>FrozenVision_raw.zip</code> secara otomatis.",
                gate="Lingkungan siap (Colab/Lokal), TensorFlow &amp; Pillow siap, fungsi <code>save_checkpoint()</code> / <code>is_checkpoint_done()</code> aktif, dan arsip data awal ditemukan.",
            )
        )
    )

    cells.append(
        code(
            """# @title [CP0.1] Control Panel Eksekusi, Library, SEED=42 & Cek Perangkat (CPU/GPU)
import gc
import hashlib
import importlib.util
import json
import os
import random
import shutil
import subprocess
import sys
import time
import zipfile
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
os.environ.setdefault("TF_ENABLE_ONEDNN_OPTS", "0")

# --- PANEL KONTROL GOOGLE COLAB / LOKAL ---
RUN_MODE = "RESUME_FROM_CHECKPOINT"  # @param ["RESUME_FROM_CHECKPOINT", "FULL", "FAST_DEMO"]
FORCE_REBUILD_FROM = "NONE"  # @param ["NONE", "CP1", "CP2", "CP3", "CP4", "CP5", "CP6"]
USE_GOOGLE_DRIVE = False  # @param {type:"boolean"}
DRIVE_FOLDER = "/content/drive/MyDrive/FrozenVision_Final_Project"  # @param {type:"string"}
LAUNCH_COLAB_PREVIEW = False  # @param {type:"boolean"}
AUTO_DOWNLOAD_COLAB = True  # @param {type:"boolean"}

# Override via environment variable (untuk otomasi/CI testing)
RUN_MODE = os.environ.get("FV_RUN_MODE", RUN_MODE).strip().upper()
FORCE_REBUILD_FROM = os.environ.get("FV_FORCE_FROM", FORCE_REBUILD_FROM).strip().upper()
SMOKE_TEST = (RUN_MODE == "FAST_DEMO") or (os.environ.get("SMOKE_TEST", "0") == "1")

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB and importlib.util.find_spec("pillow_heif") is None:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "pillow-heif"])

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from IPython.display import Image as IPImage, display
from PIL import Image, ImageFilter, ImageOps

SEED = 42
IMG_SIZE = 512
BATCH_SIZE = 16
PAD_COLOR = (215, 215, 215)
CLASS_NAMES = ["anna", "christoph", "elsa", "olaf", "sven"]
CLS_LABELS = [c.title() for c in CLASS_NAMES]
CLS_TO_ID = {c: i for i, c in enumerate(CLASS_NAMES)}
NUM_CLASSES = len(CLASS_NAMES)


def reset_seed(seed: int = SEED) -> None:
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    np.random.seed(seed)
    tf.keras.utils.set_random_seed(seed)


reset_seed(SEED)
plt.rcParams.update({
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "axes.edgecolor": "#DADCE0",
})

GPUS = tf.config.list_physical_devices("GPU")
DEVICE_NAME = f"GPU ({GPUS[0].name.split(':')[-1]})" if GPUS else "CPU"

print("=" * 76)
print("  FROZENVISION — MASTER END-TO-END PIPELINE (CRISP-DM FASE 1-6)")
print("=" * 76)
print(f"Lingkungan  : {'Google Colab' if IN_COLAB else 'Komputer Lokal'} | Perangkat: {DEVICE_NAME}")
print(f"RUN_MODE    : {RUN_MODE} | FORCE_REBUILD_FROM: {FORCE_REBUILD_FROM} | SMOKE_TEST={SMOKE_TEST}")
print(f"Versi       : Python {sys.version.split()[0]} | TF {tf.__version__} | NumPy {np.__version__}")
print(f"SEED & CNN  : SEED={SEED} | IMG_SIZE={IMG_SIZE}x{IMG_SIZE} | BATCH_SIZE={BATCH_SIZE} | 100% Pure CNN")
if IN_COLAB and not GPUS and RUN_MODE == "FULL":
    print("[TIPS COLAB] Runtime memakai CPU. Untuk mode FULL cepat (~3 menit), ubah ke T4 GPU!")
"""
        )
    )

    cells.append(
        code(
            """# @title [CP0.2] Mesin Checkpoint (CP1->CP6), Struktur Folder & Deteksi Data Awal
CWD = Path.cwd().resolve()
ENV_ROOT = os.environ.get("FV_PROJECT_ROOT", "").strip()

if ENV_ROOT:
    PROJECT_ROOT = Path(ENV_ROOT).resolve()
elif IN_COLAB:
    if USE_GOOGLE_DRIVE:
        from google.colab import drive  # type: ignore
        drive.mount("/content/drive")
        PROJECT_ROOT = Path(DRIVE_FOLDER)
    else:
        PROJECT_ROOT = Path("/content/FrozenVision_Final_Project")
else:
    if CWD.name == "Final Project":
        PROJECT_ROOT = CWD
    elif (CWD / "courses" / "deep-learning" / "materials" / "Final Project").exists():
        PROJECT_ROOT = CWD / "courses" / "deep-learning" / "materials" / "Final Project"
    elif (CWD / "materials" / "Final Project").exists():
        PROJECT_ROOT = CWD / "materials" / "Final Project"
    else:
        PROJECT_ROOT = CWD / "FrozenVision_Final_Project"

DATA_IN_DIR = PROJECT_ROOT / "01_data_awal"
CKPT_ROOT = PROJECT_ROOT / "02_checkpoints"
OUT_DIR = PROJECT_ROOT / "03_outputs"
APP_ROOT_DIR = PROJECT_ROOT / "04_web_app"
APP_DIR = APP_ROOT_DIR / "FrozenVision"
WORK_DIR = PROJECT_ROOT / "_workspace_cache"

for _d in (DATA_IN_DIR, CKPT_ROOT, OUT_DIR, APP_ROOT_DIR, APP_DIR, WORK_DIR):
    _d.mkdir(parents=True, exist_ok=True)

CP_ORDER = ["CP1", "CP2", "CP3", "CP4", "CP5", "CP6"]
CP_DIRS = {
    "CP1": CKPT_ROOT / "CP1_data_preparation",
    "CP2": CKPT_ROOT / "CP2_model_selection",
    "CP3": CKPT_ROOT / "CP3_model_training",
    "CP4": CKPT_ROOT / "CP4_model_evaluation",
    "CP5": CKPT_ROOT / "CP5_error_analysis_gradcam",
    "CP6": CKPT_ROOT / "CP6_deployment_verification",
}
for _p in CP_DIRS.values():
    _p.mkdir(parents=True, exist_ok=True)
    (_p / "figures").mkdir(parents=True, exist_ok=True)

# Invalidate downstream checkpoints jika mode FULL / FAST_DEMO / FORCE_REBUILD_FROM aktif
_invalidate_idx = 0 if RUN_MODE in ("FULL", "FAST_DEMO") else (
    CP_ORDER.index(FORCE_REBUILD_FROM) if FORCE_REBUILD_FROM in CP_ORDER else len(CP_ORDER)
)
for _i in range(_invalidate_idx, len(CP_ORDER)):
    _rcpt = CP_DIRS[CP_ORDER[_i]] / "_checkpoint.json"
    if _rcpt.exists():
        _rcpt.unlink()


def is_checkpoint_done(cp_id: str, required_rel_files: list[str]) -> bool:
    if RUN_MODE in ("FULL", "FAST_DEMO"):
        return False
    cp_dir = CP_DIRS[cp_id]
    rcpt = cp_dir / "_checkpoint.json"
    if not rcpt.exists():
        return False
    try:
        meta = json.loads(rcpt.read_text(encoding="utf-8"))
    except Exception:
        return False
    if meta.get("status") != "PASSED":
        return False
    return all((cp_dir / rel).exists() for rel in required_rel_files)


def save_checkpoint(cp_id: str, title: str, metrics: dict, required_rel_files: list[str]) -> dict:
    cp_dir = CP_DIRS[cp_id]
    missing = [rel for rel in required_rel_files if not (cp_dir / rel).exists()]
    assert not missing, f"[{cp_id}] File wajib belum lengkap: {missing}"
    receipt = {
        "checkpoint": cp_id,
        "title": title,
        "status": "PASSED",
        "run_mode": RUN_MODE,
        "seed": SEED,
        "metrics": metrics,
        "verified_files": required_rel_files,
    }
    (cp_dir / "_checkpoint.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False), encoding="utf-8")

    # Perbarui CHECKPOINT_MANIFEST.json global
    manifest_p = CKPT_ROOT / "CHECKPOINT_MANIFEST.json"
    manifest = json.loads(manifest_p.read_text(encoding="utf-8")) if manifest_p.exists() else {
        "project": "FrozenVision — Master End-to-End Final Project",
        "methodology": "CRISP-DM Phases 1-6 (100% Pure CNN)",
        "seed": SEED,
        "checkpoints": {},
    }
    manifest["checkpoints"][cp_id] = {
        "title": title,
        "status": "PASSED",
        "folder": cp_dir.name,
        "metrics": metrics,
    }
    manifest_p.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\\n{'=' * 74}")
    print(f"  [CHECKPOINT {cp_id} PASSED] {title}")
    print(f"  Lokasi: {cp_dir.relative_to(PROJECT_ROOT)} | File terverifikasi: {len(required_rel_files)}")
    print(f"{'=' * 74}")
    return receipt


# Smart Discovery untuk arsip data awal (FrozenVision_raw.zip atau dataset_frozen_raw.zip)
_course_materials = PROJECT_ROOT.parent
_raw_candidates = [
    DATA_IN_DIR / "FrozenVision_raw.zip",
    DATA_IN_DIR / "dataset_frozen_raw.zip",
    PROJECT_ROOT / "data" / "FrozenVision_raw.zip",
    _course_materials / "P06 Half-Project" / "dataset_frozen_raw.zip",
    _course_materials / "P06 Half-Project" / "FrozenVision_raw.zip",
    CWD / "FrozenVision_raw.zip",
    CWD / "dataset_frozen_raw.zip",
    Path("/content/FrozenVision_raw.zip"),
    Path("/content/dataset_frozen_raw.zip"),
]
RAW_ZIP_PATH = next((p for p in _raw_candidates if p.exists()), None)

if RAW_ZIP_PATH is None and IN_COLAB and not is_checkpoint_done("CP1", ["ready_to_train.json", "04_split_plan.csv"]):
    from google.colab import files  # type: ignore
    print("[COLAB] Unggah file data awal: FrozenVision_raw.zip (atau dataset_frozen_raw.zip):")
    uploaded = files.upload()
    zips = [k for k in uploaded.keys() if k.lower().endswith(".zip")]
    assert zips, "Tidak ada file .zip yang diunggah!"
    src_up = (CWD / zips[0]) if (CWD / zips[0]).exists() else (Path("/content") / zips[0])
    dst_up = DATA_IN_DIR / src_up.name
    if src_up.resolve() != dst_up.resolve():
        shutil.copy2(src_up, dst_up)
    RAW_ZIP_PATH = dst_up

print(f"PROJECT_ROOT : {PROJECT_ROOT}")
print(f"Data Awal    : {RAW_ZIP_PATH.name + f' ({RAW_ZIP_PATH.stat().st_size/(1024*1024):.1f} MB)' if RAW_ZIP_PATH else 'Memakai CP1 Checkpoint'}")
print("Status Awal Checkpoint:", {c: ("DONE" if (CP_DIRS[c] / "_checkpoint.json").exists() else "PENDING") for c in CP_ORDER})
"""
        )
    )

    # =========================================================================
    # SEL 05–09 · CP1 DATA PREPARATION (CRISP-DM FASE 1–3)
    # =========================================================================
    cells.append(
        md(
            stage_card(
                cp_id="CP1",
                title="Data Preparation End-to-End (Collection → Annotation → EDA → Split → Processing)",
                phase="CRISP-DM FASE 1–3 · DATA UNDERSTANDING & DATA PREPARATION",
                color="#EA4335",
                tint="#FCE8E6",
                what="Mengekstrak foto mentah <code>.HEIC</code>, mengonversi ke <code>.JPG</code> tegak (EXIF), mengecek <code>verify()</code> &amp; <code>SHA-256</code>, karantina <code>IMG_7030</code>, EDA <em>Polos vs Ramai</em>, <strong>Stratified Group Split 70/20/10</strong> (0 sesi bocor), dan <strong>Letterbox 512×512</strong>.",
                gate="<code>dataset-final/</code> (343 JPG, <code>240/63/40</code>), <code>overlap_sesi=0</code>, <code>overlap_hash=0</code>, batch <code>tf.data</code> terverifikasi, &amp; arsip <code>outputs/FrozenVision_dataset.zip</code> tersimpan.",
            )
        )
    )

    cells.append(
        code(
            """# @title [CP1.1] Data Collection: Unzip, Konversi .HEIC -> .JPG (EXIF), Audit & Galeri 5 Kelas
CP1_DIR = CP_DIRS["CP1"]
CP1_REQ = [
    "01_collection_audit.csv",
    "02_annotation_metadata.csv",
    "03_eda_summary.json",
    "04_split_plan.csv",
    "05_processing_stats.json",
    "ready_to_train.json",
]

RAW_EXTRACTED_DIR = WORK_DIR / "dataset-raw"
COLLECTED_DIR = WORK_DIR / "dataset-collected"
DATASET_FINAL_DIR = WORK_DIR / "dataset-final"

# Jika CP1 sudah valid dan dataset-final tersedia (atau bisa diekstrak dari outputs/FrozenVision_dataset.zip)
CP1_CACHED = is_checkpoint_done("CP1", CP1_REQ)
if CP1_CACHED and not (DATASET_FINAL_DIR / "ready_to_train.json").exists():
    _ds_zip = OUT_DIR / "FrozenVision_dataset.zip"
    if _ds_zip.exists():
        with zipfile.ZipFile(_ds_zip, "r") as zf:
            zf.extractall(WORK_DIR)
        _m = list(WORK_DIR.rglob("ready_to_train.json"))
        if _m:
            DATASET_FINAL_DIR = _m[0].parent
    else:
        _p6_final = PROJECT_ROOT.parent / "P06 Half-Project" / "workspace" / "dataset-final"
        if (_p6_final / "ready_to_train.json").exists():
            shutil.copytree(_p6_final, DATASET_FINAL_DIR, dirs_exist_ok=True)
        else:
            CP1_CACHED = False

if CP1_CACHED:
    df_col = pd.read_csv(CP1_DIR / "01_collection_audit.csv")
    print(f"[RESUME CP1.1] Memuat hasil Collection terverifikasi: {len(df_col)} foto valid (0 corrupt, 0 duplikat).")
    _fig_col = CP1_DIR / "figures" / "01_collection_gallery.png"
    if _fig_col.exists():
        display(IPImage(filename=str(_fig_col)))
else:
    assert RAW_ZIP_PATH and RAW_ZIP_PATH.exists(), "Arsip data awal FrozenVision_raw.zip belum ditemukan!"
    if not (RAW_EXTRACTED_DIR / "capture_registry.csv").exists() and not (RAW_EXTRACTED_DIR / "elsa").exists():
        RAW_EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(RAW_ZIP_PATH, "r") as zf:
            for member in zf.infolist():
                if member.is_dir() or member.filename.startswith("__MACOSX"):
                    continue
                parts = Path(member.filename).parts
                rel_parts = parts[1:] if len(parts) > 1 and parts[0] in ("dataset_frozen_raw", "frozen_raw_dataset", "FrozenVision_raw") else parts
                if not rel_parts:
                    continue
                target_p = RAW_EXTRACTED_DIR.joinpath(*rel_parts)
                target_p.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member) as src_f, target_p.open("wb") as dst_f:
                    shutil.copyfileobj(src_f, dst_f)

    raw_reg = RAW_EXTRACTED_DIR / "capture_registry.csv"
    if raw_reg.exists():
        shutil.copy2(raw_reg, CP1_DIR / "capture_registry.csv")

    if not (COLLECTED_DIR / "elsa").exists():
        import pillow_heif
        pillow_heif.register_heif_opener()
        raw_heic = sorted(set(list(RAW_EXTRACTED_DIR.rglob("*.HEIC")) + list(RAW_EXTRACTED_DIR.rglob("*.heic"))))
        reg_cls = {}
        if (CP1_DIR / "capture_registry.csv").exists():
            reg_tmp = pd.read_csv(CP1_DIR / "capture_registry.csv")
            reg_cls = dict(zip(reg_tmp["orig_file"], reg_tmp["kelas"]))
        for c in CLASS_NAMES + ["_quarantine"]:
            (COLLECTED_DIR / c).mkdir(parents=True, exist_ok=True)
        for heic_p in raw_heic:
            parent_name = heic_p.parent.name
            dst_cls = parent_name if parent_name in CLASS_NAMES + ["_quarantine"] else (
                "_quarantine" if heic_p.name == "IMG_7030.HEIC" else reg_cls[heic_p.name]
            )
            with Image.open(heic_p) as im:
                im_ok = ImageOps.exif_transpose(im).convert("RGB").resize((768, 1024), Image.Resampling.LANCZOS)
                im_ok.save(COLLECTED_DIR / dst_cls / f"{heic_p.stem}.jpg", format="JPEG", quality=92, optimize=True)

    def _sha256(path: Path) -> str:
        h = hashlib.sha256()
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(65536), b""):
                h.update(chunk)
        return h.hexdigest()

    rows, corrupt_files = [], []
    for cls in CLASS_NAMES:
        for p in sorted((COLLECTED_DIR / cls).glob("*.jpg")):
            sha = _sha256(p)
            try:
                with Image.open(p) as im:
                    im.verify()
                with Image.open(p) as im2:
                    w, h = im2.size
            except Exception:
                corrupt_files.append(p.name)
                w, h = 0, 0
            rows.append({
                "collected_path": f"{cls}/{p.name}", "orig_file": f"{p.stem}.HEIC",
                "kelas": cls, "w": w, "h": h,
                "file_kb": round(p.stat().st_size / 1024.0, 2),
                "disk_sha256": sha, "status": "VALID",
            })
    df_col = pd.DataFrame(rows)
    df_col.to_csv(CP1_DIR / "01_collection_audit.csv", index=False)
    dup_cnt = len(df_col) - df_col["disk_sha256"].nunique()
    assert len(corrupt_files) == 0 and dup_cnt == 0, f"Audit gagal: corrupt={len(corrupt_files)}, dup={dup_cnt}"

    fig, axes = plt.subplots(1, len(CLASS_NAMES), figsize=(11.8, 2.6))
    for ax, cls, lbl in zip(axes, CLASS_NAMES, CLS_LABELS):
        sub = df_col[df_col["kelas"] == cls]
        row = sub.iloc[len(sub) // 2]
        with Image.open(COLLECTED_DIR / row["collected_path"]) as im:
            ax.imshow(ImageOps.exif_transpose(im).convert("RGB"))
        ax.set_title(f"{lbl} (id={CLS_TO_ID[cls]})\\n{len(sub)} foto", fontsize=9.2, fontweight="bold")
        ax.axis("off")
    fig.suptitle(f"CP1.1 Verifikasi Galeri FrozenVision: {len(df_col)} Foto Tegak (768x1024)", fontweight="bold")
    fig.tight_layout()
    fig.savefig(CP1_DIR / "figures" / "01_collection_gallery.png", dpi=150, bbox_inches="tight")
    plt.show()
    print(f"[PASS] Collection selesai: {len(df_col)} foto valid | 0 corrupt | 0 duplikat SHA-256")
"""
        )
    )

    cells.append(
        code(
            """# @title [CP1.2] Data Annotation (Label 0..4 + Karantina) & EDA Polos vs Ramai
if CP1_CACHED:
    df_ann = pd.read_csv(CP1_DIR / "02_annotation_metadata.csv")
    eda_summary = json.loads((CP1_DIR / "03_eda_summary.json").read_text(encoding="utf-8"))
    print(f"[RESUME CP1.2] Annotation ({len(df_ann)} baris, 0 NaN) & EDA ({eda_summary['sessions_count']} lokasi) siap.")
    _fig_eda = CP1_DIR / "figures" / "03_eda_polos_vs_ramai.png"
    if _fig_eda.exists():
        display(IPImage(filename=str(_fig_eda)))
else:
    reg_df = pd.read_csv(CP1_DIR / "capture_registry.csv")
    df_ann = df_col.merge(reg_df[["orig_file", "kondisi", "sub_kondisi", "sesi_foto"]], on="orig_file", how="left")
    df_ann["label_id"] = df_ann["kelas"].map(CLS_TO_ID)
    req_cols = ["collected_path", "orig_file", "kelas", "label_id", "kondisi", "sub_kondisi", "sesi_foto", "disk_sha256"]
    assert int(df_ann[req_cols].isna().sum().sum()) == 0, "Ada NaN pada metadata anotasi!"
    df_ann.to_csv(CP1_DIR / "02_annotation_metadata.csv", index=False)

    try:
        import cv2  # type: ignore
        has_cv2 = True
    except ImportError:
        has_cv2 = False

    bright_vals, cont_vals, edge_vals = [], [], []
    for rel_p in df_ann["collected_path"]:
        with Image.open(COLLECTED_DIR / rel_p) as im:
            gray = np.asarray(im.convert("L"), dtype=np.uint8)
        bright_vals.append(round(float(gray.mean()), 2))
        cont_vals.append(round(float(gray.std()), 2))
        edges = cv2.Canny(gray, 100, 200) if has_cv2 else (np.asarray(Image.fromarray(gray).filter(ImageFilter.FIND_EDGES), dtype=np.uint8) > 38)
        edge_vals.append(round(float(np.count_nonzero(edges)) / float(edges.size), 4))

    df_ann["brightness"] = bright_vals
    df_ann["contrast"] = cont_vals
    df_ann["edge_density"] = edge_vals
    df_ann.to_csv(CP1_DIR / "02_annotation_metadata.csv", index=False)

    pol_all = df_ann[df_ann["kondisi"] == "polos"]
    ram_all = df_ann[df_ann["kondisi"] == "ramai"]
    bright_drop = float(pol_all["brightness"].mean() - ram_all["brightness"].mean())
    edge_ratio = float(ram_all["edge_density"].mean() / max(1e-6, pol_all["edge_density"].mean()))

    eda_summary = {
        "total_valid": int(len(df_ann)),
        "by_class": {c: int((df_ann["kelas"] == c).sum()) for c in CLASS_NAMES},
        "by_condition": {
            k: {
                "count": int(len(g)),
                "brightness_mean": round(float(g["brightness"].mean()), 2),
                "contrast_mean": round(float(g["contrast"].mean()), 2),
                "edge_mean": round(float(g["edge_density"].mean()), 4),
            }
            for k, g in df_ann.groupby("kondisi")
        },
        "sessions_count": int(df_ann["sesi_foto"].nunique()),
        "brightness_drop_ramai": round(bright_drop, 2),
        "edge_ratio_ramai_vs_polos": round(edge_ratio, 2),
    }
    (CP1_DIR / "03_eda_summary.json").write_text(json.dumps(eda_summary, indent=2), encoding="utf-8")

    display(pd.crosstab(df_ann["kelas"], df_ann["kondisi"], margins=True))
    print(f"Temuan EDA: Latar Ramai lebih redup -{bright_drop:.1f} poin & garis latar {edge_ratio:.2f}x lebih padat.")

    fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.2))
    for ax, col, ttl in zip(axes, ["brightness", "contrast", "edge_density"], ["1. Tingkat Terang", "2. Kontras", "3. Keramaian Garis Latar"]):
        bp = ax.boxplot([pol_all[col], ram_all[col]], tick_labels=[f"Polos\\n(n={len(pol_all)})", f"Ramai\\n(n={len(ram_all)})"], patch_artist=True, widths=0.45, showfliers=False)
        bp["boxes"][0].set_facecolor("#D2E3FC"); bp["boxes"][0].set_edgecolor("#1A73E8")
        bp["boxes"][1].set_facecolor("#FAD2CF"); bp["boxes"][1].set_edgecolor("#C5221F")
        ax.set_title(ttl, fontweight="bold"); ax.grid(axis="y", linestyle="--", alpha=0.35)
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.suptitle(f"CP1.2 EDA FrozenVision ({len(df_ann)} Foto): Polos vs Ramai", fontweight="bold")
    fig.tight_layout()
    fig.savefig(CP1_DIR / "figures" / "03_eda_polos_vs_ramai.png", dpi=150, bbox_inches="tight")
    plt.show()
"""
        )
    )

    cells.append(
        code(
            """# @title [CP1.3] Stratified Group Split Anti-Leakage (70/20/10) & Audit 0 Lokasi Bocor
if CP1_CACHED:
    df_split = pd.read_csv(DATASET_FINAL_DIR / "split_log.csv")
    print(f"[RESUME CP1.3] Split terverifikasi: {df_split['split'].value_counts().to_dict()} (0 sesi bocor).")
    _fig_sp = CP1_DIR / "figures" / "04_split_gallery.png"
    if _fig_sp.exists():
        display(IPImage(filename=str(_fig_sp)))
else:
    def _stratified_group_split(df_in: pd.DataFrame, seed: int = SEED) -> pd.DataFrame:
        df_sp = df_in.copy()
        sesi_list = sorted(df_sp["sesi_foto"].unique())
        n_tot = len(df_sp)
        rng = np.random.default_rng(seed)
        g_dist = np.array([(df_sp["kelas"] == c).sum() / n_tot for c in CLASS_NAMES], dtype=float)
        g_pol = float((df_sp["kondisi"] == "polos").mean())
        sesi_p = [s for s in sesi_list if (df_sp.loc[df_sp["sesi_foto"] == s, "kondisi"] == "polos").any()]
        sesi_r = [s for s in sesi_list if (df_sp.loc[df_sp["sesi_foto"] == s, "kondisi"] == "ramai").any()]

        best_map, best_err = {}, float("inf")
        for _ in range(5000):
            sp_p, sp_r = list(sesi_p), list(sesi_r)
            rng.shuffle(sp_p); rng.shuffle(sp_r)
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
                if len(sub["kelas"].unique()) < NUM_CLASSES or len(sub["kondisi"].unique()) < 2:
                    ok = False; break
                d_cls = np.array([(sub["kelas"] == c).sum() / len(sub) for c in CLASS_NAMES], dtype=float)
                err += float(np.abs(d_cls - g_dist).sum()) + abs(float((sub["kondisi"] == "polos").mean()) - g_pol)
            if ok and err < best_err:
                best_err, best_map = err, dict(m)
        assert best_map, "Gagal menemukan Stratified Group Split yang valid!"
        df_sp["split"] = df_sp["sesi_foto"].map(best_map)
        return df_sp

    df_split = _stratified_group_split(df_ann, seed=SEED)
    s_tr = set(df_split.loc[df_split["split"] == "train", "sesi_foto"])
    s_va = set(df_split.loc[df_split["split"] == "val", "sesi_foto"])
    s_te = set(df_split.loc[df_split["split"] == "test", "sesi_foto"])
    overlap_sesi = len((s_tr & s_va) | (s_tr & s_te) | (s_va & s_te))

    h_tr = set(df_split.loc[df_split["split"] == "train", "disk_sha256"])
    h_va = set(df_split.loc[df_split["split"] == "val", "disk_sha256"])
    h_te = set(df_split.loc[df_split["split"] == "test", "disk_sha256"])
    overlap_hash = len((h_tr & h_va) | (h_tr & h_te) | (h_va & h_te))
    assert overlap_sesi == 0 and overlap_hash == 0, "Terdeteksi Data Leakage!"

    df_split[["collected_path", "orig_file", "kelas", "label_id", "kondisi", "sesi_foto", "split", "disk_sha256"]].to_csv(
        CP1_DIR / "04_split_plan.csv", index=False
    )

    fig, axes = plt.subplots(3, 5, figsize=(12.0, 5.2))
    split_specs = [("train", "1. TRAIN (70%)", "#1A73E8"), ("val", "2. VALID (20%)", "#B06000"), ("test", "3. TEST (10%)", "#137333")]
    photo_num = 1
    for r_i, (sp_k, sp_lbl, col) in enumerate(split_specs):
        sub_sp = df_split[df_split["split"] == sp_k]
        for c_i, cls_n in enumerate(CLASS_NAMES):
            ax = axes[r_i, c_i]
            want = "ramai" if (c_i % 2 == 1) else "polos"
            cand = sub_sp[(sub_sp["kelas"] == cls_n) & (sub_sp["kondisi"] == want)]
            row_s = cand.iloc[0] if len(cand) else sub_sp[sub_sp["kelas"] == cls_n].iloc[0]
            with Image.open(COLLECTED_DIR / row_s["collected_path"]) as im_g:
                ax.imshow(ImageOps.exif_transpose(im_g).convert("RGB"))
            ax.set_xlabel(f"#{photo_num:02d} {cls_n.title()} ({row_s['kondisi']})", fontsize=8, fontweight="bold")
            for sp_b in ax.spines.values():
                sp_b.set_edgecolor(col); sp_b.set_linewidth(1.8)
            ax.set_xticks([]); ax.set_yticks([])
            if c_i == 0:
                ax.set_ylabel(f"{sp_lbl}\\n{len(sub_sp)} foto", fontsize=8.5, fontweight="bold", color=col, rotation=0, labelpad=44, va="center")
            photo_num += 1
    fig.suptitle("CP1.3 Galeri Stratified Group Split Anti-Leakage (0 Lokasi Bocor)", fontweight="bold", y=0.99)
    fig.tight_layout()
    fig.savefig(CP1_DIR / "figures" / "04_split_gallery.png", dpi=150, bbox_inches="tight")
    plt.show()
    print(f"[PASS] Group Split selesai: overlap_sesi={overlap_sesi} | overlap_hash={overlap_hash}")
"""
        )
    )

    cells.append(
        code(
            """# @title [CP1.4] Data Processing (Letterbox 512x512), Ekspor dataset-final/, Uji tf.data & Simpan CP1
def letterbox_512(im: Image.Image, size: int = IMG_SIZE, pad_color: tuple = PAD_COLOR) -> Image.Image:
    im = ImageOps.exif_transpose(im).convert("RGB")
    return ImageOps.pad(im, (size, size), color=pad_color, method=Image.Resampling.LANCZOS)


if CP1_CACHED:
    MANIFEST = json.loads((DATASET_FINAL_DIR / "ready_to_train.json").read_text(encoding="utf-8"))
    DATA_DIR = DATASET_FINAL_DIR
    print(f"[RESUME CP1.4] Dataset bersih siap: {MANIFEST['total_images']} foto ({MANIFEST['dataset_final_size_mb']} MB) di {DATA_DIR.name}/")
else:
    if DATASET_FINAL_DIR.exists():
        shutil.rmtree(DATASET_FINAL_DIR)
    for sp_n in ("train", "val", "test"):
        for c in CLASS_NAMES:
            (DATASET_FINAL_DIR / sp_n / c).mkdir(parents=True, exist_ok=True)

    tr_sum = np.zeros(3, dtype=np.float64)
    tr_sq = np.zeros(3, dtype=np.float64)
    tr_pix = 0
    exp_rows = []

    for _, row in df_split.iterrows():
        src_p = COLLECTED_DIR / row["collected_path"]
        rel_out = f"{row['split']}/{row['kelas']}/{Path(row['collected_path']).name}"
        dst_p = DATASET_FINAL_DIR / rel_out
        with Image.open(src_p) as im:
            im_lb = letterbox_512(im)
            im_lb.save(dst_p, format="JPEG", quality=92, optimize=True)
            if row["split"] == "train":
                arr01 = np.asarray(im_lb, dtype=np.float32) / 255.0
                tr_sum += arr01.reshape(-1, 3).sum(axis=0)
                tr_sq += (arr01.reshape(-1, 3) ** 2).sum(axis=0)
                tr_pix += arr01.shape[0] * arr01.shape[1]
        exp_rows.append({
            "exported_path": rel_out, "orig_file": row["orig_file"],
            "kelas": row["kelas"], "label_id": int(row["label_id"]),
            "kondisi": row["kondisi"], "sesi_foto": row["sesi_foto"],
            "split": row["split"], "sha256": row["disk_sha256"],
        })

    train_mean = [round(float(v), 4) for v in (tr_sum / tr_pix)]
    train_std = [round(float(v), 4) for v in np.sqrt(np.maximum(tr_sq / tr_pix - (tr_sum / tr_pix) ** 2, 1e-12))]

    df_export = pd.DataFrame(exp_rows)
    df_export.to_csv(DATASET_FINAL_DIR / "metadata_clean.csv", index=False)
    df_export.to_csv(DATASET_FINAL_DIR / "split_log.csv", index=False)
    df_split = df_export

    proc_stats = {
        "img_size": IMG_SIZE, "resize_method": "letterbox_pad", "pad_color_rgb": list(PAD_COLOR),
        "pixel_range": [0.0, 1.0], "train_only_rgb_mean": train_mean, "train_only_rgb_std": train_std,
    }
    (CP1_DIR / "05_processing_stats.json").write_text(json.dumps(proc_stats, indent=2), encoding="utf-8")

    exported_jpgs = list(DATASET_FINAL_DIR.rglob("*.jpg"))
    export_mb = round(sum(p.stat().st_size for p in exported_jpgs) / (1024 * 1024), 2)

    rescale_chk = tf.keras.layers.Rescaling(1.0 / 255.0)
    raw_tr_chk = tf.keras.utils.image_dataset_from_directory(
        DATASET_FINAL_DIR / "train", class_names=CLASS_NAMES, image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE, shuffle=True, seed=SEED, verbose=0
    )
    xb0, yb0 = next(iter(raw_tr_chk.map(lambda x, y: (rescale_chk(x), y))))
    xb0_np, yb0_np = xb0.numpy(), yb0.numpy()
    assert xb0_np.shape == (BATCH_SIZE, IMG_SIZE, IMG_SIZE, 3) and 0.0 <= float(xb0_np.min()) and float(xb0_np.max()) <= 1.0

    MANIFEST = {
        "project": "FrozenVision — Master End-to-End Project (CRISP-DM Fase 1-6)",
        "dataset_name": "FrozenVision Dataset",
        "source_archive": RAW_ZIP_PATH.name if RAW_ZIP_PATH else "FrozenVision_raw.zip",
        "seed": SEED, "img_size": IMG_SIZE, "batch_size": BATCH_SIZE,
        "classes": CLASS_NAMES, "total_images": int(len(df_export)),
        "dataset_final_size_mb": export_mb,
        "splits": {
            sp_n: {
                "total": int((df_export["split"] == sp_n).sum()),
                "pct": round(100.0 * float((df_export["split"] == sp_n).mean()), 1),
                "polos": int(((df_export["split"] == sp_n) & (df_export["kondisi"] == "polos")).sum()),
                "ramai": int(((df_export["split"] == sp_n) & (df_export["kondisi"] == "ramai")).sum()),
                "sessions": int(df_export.loc[df_export["split"] == sp_n, "sesi_foto"].nunique()),
            }
            for sp_n in ("train", "val", "test")
        },
        "leakage_audit": {"corrupt_files": 0, "duplicate_files": 0, "overlap_sesi": 0, "overlap_hash": 0},
        "processing": proc_stats,
        "ready_to_train": True,
    }
    (DATASET_FINAL_DIR / "ready_to_train.json").write_text(json.dumps(MANIFEST, indent=2), encoding="utf-8")
    shutil.copy2(DATASET_FINAL_DIR / "ready_to_train.json", CP1_DIR / "ready_to_train.json")
    shutil.copy2(DATASET_FINAL_DIR / "split_log.csv", CP1_DIR / "split_log.csv")

    ds_zip = Path(shutil.make_archive(str(OUT_DIR / "FrozenVision_dataset"), "zip", root_dir=WORK_DIR, base_dir="dataset-final"))
    DATA_DIR = DATASET_FINAL_DIR

    save_checkpoint(
        "CP1", "Data Preparation (CRISP-DM Fase 1-3)",
        {
            "total_images": MANIFEST["total_images"],
            "splits": {k: v["total"] for k, v in MANIFEST["splits"].items()},
            "overlap_sesi": 0, "overlap_hash": 0,
            "dataset_zip_mb": round(ds_zip.stat().st_size / (1024 * 1024), 2),
        },
        CP1_REQ,
    )
"""
        )
    )

    # =========================================================================
    # SEL 10–14 · CP2 BASELINE & MODEL SELECTION (CRISP-DM FASE 4A)
    # =========================================================================
    cells.append(
        md(
            stage_card(
                cp_id="CP2",
                title="Baseline Majority, Class Weight & Model Selection (5 Kandidat 100% CNN)",
                phase="CRISP-DM FASE 4A · MODELING — MODEL SELECTION (VALIDATION ONLY)",
                color="#B06000",
                tint="#FEF7E0",
                what="Mengunci Test Set Vault, membangun pipeline <code>tf.data</code> ber-cache <code>uint8</code> (4&times; hemat RAM), menghitung lantai <em>Majority Class</em> &amp; <code>class_weight</code> Train, lalu mengadu 5 kandidat 100% CNN (<code>C1&ndash;C5</code>) dengan anggaran adil di Validation.",
                gate="<code>01_baseline_majority.json</code>, <code>02_model_selection.csv</code>, <code>02_winner_selection.json</code>, &amp; kurva seleksi tersimpan; Test Set tetap terkunci.",
            )
        )
    )

    cells.append(
        code(
            """# @title [CP2.1] Verifikasi Ulang Dataset, Kunci Test Vault & Fungsi Metrik NumPy Murni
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
assert overlap_sesi == 0 and overlap_hash == 0, "Terdeteksi Data Leakage!"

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
n_train_batches = int(len(raw_train_ds))
train_ds = (
    raw_train_ds.map(to_uint8, num_parallel_calls=AUTOTUNE)
    .cache().shuffle(n_train_batches, seed=SEED, reshuffle_each_iteration=True)
    .map(to_float32, num_parallel_calls=AUTOTUNE).prefetch(AUTOTUNE)
)
val_ds = raw_val_ds.map(to_uint8, num_parallel_calls=AUTOTUNE).cache().map(to_float32, num_parallel_calls=AUTOTUNE).prefetch(AUTOTUNE)
y_val_true = np.concatenate([y.numpy() for _, y in val_ds], axis=0)


def confusion_matrix_np(y_true: np.ndarray, y_pred: np.ndarray, n_classes: int = NUM_CLASSES) -> np.ndarray:
    cm = np.zeros((n_classes, n_classes), dtype=int)
    for t, p in zip(y_true.astype(int), y_pred.astype(int)):
        cm[t, p] += 1
    return cm


def classification_metrics_np(y_true: np.ndarray, y_pred: np.ndarray, class_names: list[str] = CLASS_NAMES) -> dict:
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
            "precision": round(prec * 100.0, 2), "recall": round(rec * 100.0, 2), "f1": round(f1 * 100.0, 2),
        })
    supports = np.array([r["support"] for r in per_class], dtype=float)
    w = supports / supports.sum() if supports.sum() > 0 else np.zeros_like(supports)
    p_arr = np.array([r["precision"] for r in per_class], dtype=float)
    r_arr = np.array([r["recall"] for r in per_class], dtype=float)
    f_arr = np.array([r["f1"] for r in per_class], dtype=float)
    return {
        "total": total, "accuracy": round(acc * 100.0, 2),
        "macro_precision": round(float(p_arr.mean()), 2), "macro_recall": round(float(r_arr.mean()), 2), "macro_f1": round(float(f_arr.mean()), 2),
        "weighted_precision": round(float((p_arr * w).sum()), 2), "weighted_recall": round(float((r_arr * w).sum()), 2), "weighted_f1": round(float((f_arr * w).sum()), 2),
        "confusion_matrix": cm.tolist(), "per_class": per_class,
    }


def bootstrap_ci_np(y_true: np.ndarray, y_pred: np.ndarray, metric: str = "accuracy", n_boot: int = 1000, seed: int = SEED) -> dict:
    rng = np.random.default_rng(seed)
    n = len(y_true)
    point = classification_metrics_np(y_true, y_pred)[metric]
    vals = np.empty(n_boot, dtype=float)
    for b in range(n_boot):
        idx = rng.integers(0, n, size=n)
        vals[b] = classification_metrics_np(y_true[idx], y_pred[idx])[metric]
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return {"point": round(float(point), 2), "ci_low": round(float(lo), 2), "ci_high": round(float(hi), 2)}


print(f"[PASS] Pipeline tf.data siap: Train={split_counts['train']} | Val={split_counts['val']} | Test={split_counts['test']} (TERKUNCI)")
"""
        )
    )

    cells.append(
        code(
            """# @title [CP2.2] Hitung Baseline Majority Class & Class Weight (Train-Only)
CP2_DIR = CP_DIRS["CP2"]
train_counts = df_split.loc[df_split["split"] == "train", "kelas"].value_counts()
majority_class = str(train_counts.idxmax())
majority_id = CLASS_NAMES.index(majority_class)
CLASS_WEIGHT = {
    i: round(float(split_counts["train"]) / (NUM_CLASSES * int(train_counts[c])), 4)
    for i, c in enumerate(CLASS_NAMES)
}

y_val_maj = np.full_like(y_val_true, fill_value=majority_id)
val_maj_metrics = classification_metrics_np(y_val_true, y_val_maj)
baseline_info = {
    "majority_class": majority_class, "majority_label": majority_class.title(), "majority_id": majority_id,
    "train_count": int(train_counts.max()), "train_total": int(split_counts["train"]),
    "train_class_counts": {c: int(train_counts[c]) for c in CLASS_NAMES},
    "class_weight": {CLASS_NAMES[i]: w for i, w in CLASS_WEIGHT.items()},
    "val_accuracy": val_maj_metrics["accuracy"], "val_macro_f1": val_maj_metrics["macro_f1"],
    "val_metrics": val_maj_metrics,
}
(CP2_DIR / "01_baseline_majority.json").write_text(json.dumps(baseline_info, indent=2), encoding="utf-8")
print(f"Majority Baseline (Val) : {majority_class.title()} -> Acc={val_maj_metrics['accuracy']:.2f}% | Macro-F1={val_maj_metrics['macro_f1']:.2f}%")
print("Class Weight (Train)    :", baseline_info["class_weight"])
"""
        )
    )

    cells.append(
        code(
            """# @title [CP2.3] Arsitektur build_cnn() (100% Pure CNN) & Daftar 5 Kandidat (C1-C5)
def build_cnn(cfg: dict) -> tf.keras.Model:
    L = tf.keras.layers
    reg = tf.keras.regularizers.L2(float(cfg["l2"])) if cfg.get("l2", 0.0) > 0 else None
    inp = L.Input(shape=(IMG_SIZE, IMG_SIZE, 3), name="input_rgb_512")
    x = L.Rescaling(1.0 / 255.0, name="rescale_0_1")(inp)
    use_bn = bool(cfg.get("use_bn", False))

    for i, (f, st) in enumerate(zip(cfg["filters"], cfg["strides"]), 1):
        x = L.Conv2D(f, kernel_size=3, strides=st, padding="same", use_bias=not use_bn, kernel_regularizer=reg, name=f"conv_{i}")(x)
        if use_bn:
            x = L.BatchNormalization(name=f"bn_{i}")(x)
        x = L.ReLU(name=f"relu_{i}")(x)
        x = L.MaxPooling2D(pool_size=2, name=f"pool_{i}")(x)

    head = cfg["head"]
    if head == "gap":
        x = L.GlobalAveragePooling2D(name="gap")(x)
    elif head == "gap_gmp":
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
        loss="sparse_categorical_crossentropy", metrics=["accuracy"],
    )
    return model


CANDIDATES = [
    {"key": "c1_kecil", "code": "C1", "label": "CNN Kecil (3 Blok · GAP)", "lesson": "Kapasitas terlalu mini (rawan underfitting)",
     "filters": [16, 32, 64], "strides": [2, 2, 1], "use_bn": False, "head": "gap", "dense_units": 0, "dropout": 0.2, "l2": 0.0, "lr": 1e-3},
    {"key": "c2_sedang_gap", "code": "C2", "label": "CNN Sedang (4 Blok · GAP)", "lesson": "Seimbang & ringan untuk data kecil",
     "filters": [16, 32, 64, 128], "strides": [2, 2, 1, 1], "use_bn": False, "head": "gap", "dense_units": 0, "dropout": 0.3, "l2": 0.0, "lr": 1e-3},
    {"key": "c3_sedang_gmp_bn", "code": "C3", "label": "CNN Sedang (4 Blok · GAP+GMP + BN + L2)", "lesson": "Rawan BatchNorm domain shift pada batch kecil",
     "filters": [16, 32, 64, 128], "strides": [2, 2, 1, 1], "use_bn": True, "head": "gap_gmp", "dense_units": 0, "dropout": 0.3, "l2": 1e-4, "lr": 1e-3},
    {"key": "c4_bad_lr", "code": "C4", "label": "CNN Sedang (LR Terlalu Besar 1e-2)", "lesson": "Learning rate terlalu besar -> melompat-lompat",
     "filters": [16, 32, 64, 128], "strides": [2, 2, 1, 1], "use_bn": True, "head": "gap_gmp", "dense_units": 0, "dropout": 0.3, "l2": 1e-4, "lr": 1e-2},
    {"key": "c5_besar_flat", "code": "C5", "label": "CNN Besar (4 Blok · Flatten + D256 + L2)", "lesson": "22x lebih berat -> rawan overfit di data kecil",
     "filters": [16, 32, 64, 128], "strides": [2, 2, 1, 1], "use_bn": False, "head": "flatten", "dense_units": 256, "dropout": 0.35, "l2": 1e-4, "lr": 1e-3},
]

spec_rows = []
for cfg in CANDIDATES:
    tf.keras.backend.clear_session()
    reset_seed(SEED)
    m = build_cnn(cfg)
    cfg["params"] = int(m.count_params())
    cfg["size_mb"] = round((cfg["params"] * 4) / (1024 * 1024), 2)
    spec_rows.append({"Kode": cfg["code"], "Kandidat": cfg["label"], "LR": f"{cfg['lr']:.0e}", "Parameters": f"{cfg['params']:,}", "Bobot (MB)": cfg["size_mb"]})
display(pd.DataFrame(spec_rows))
"""
        )
    )

    cells.append(
        code(
            """# @title [CP2.4] Eksekusi / Muat Seleksi 5 Kandidat CNN (Val Only) & Simpan CP2
CP2_REQ = ["01_baseline_majority.json", "02_model_selection.csv", "02_selection_histories.json", "02_winner_selection.json"]

if is_checkpoint_done("CP2", CP2_REQ):
    df_sel = pd.read_csv(CP2_DIR / "02_model_selection.csv")
    selection_histories = json.loads((CP2_DIR / "02_selection_histories.json").read_text(encoding="utf-8"))
    winner_summary = json.loads((CP2_DIR / "02_winner_selection.json").read_text(encoding="utf-8"))
    WINNER_KEY = winner_summary["winner_key"]
    WINNER_CFG = next(c for c in CANDIDATES if c["key"] == WINNER_KEY)
    print(f"[RESUME CP2] Pemenang Validation terverifikasi: [{winner_summary['winner_code']}] {winner_summary['winner_label']} (Val F1={winner_summary['val_macro_f1']:.2f}%)")
    display(df_sel[["code", "label", "params", "best_epoch", "val_acc", "val_macro_f1", "selected"]])
    _fig_sel = CP2_DIR / "figures" / "02_selection_curves.png"
    if _fig_sel.exists():
        display(IPImage(filename=str(_fig_sel)))
else:
    SEL_EPOCHS = 2 if SMOKE_TEST else 25
    SEL_PATIENCE = 2 if SMOKE_TEST else 8
    selection_rows, selection_histories = [], {}

    for cfg in CANDIDATES:
        tf.keras.backend.clear_session()
        reset_seed(SEED)
        model = build_cnn(cfg)
        cb_es = tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=SEL_PATIENCE, restore_best_weights=True)
        t0 = time.perf_counter()
        hist = model.fit(train_ds, validation_data=val_ds, epochs=SEL_EPOCHS, class_weight=CLASS_WEIGHT, callbacks=[cb_es], shuffle=False, verbose=0)
        elapsed = round(time.perf_counter() - t0, 1)

        val_preds = np.argmax(model.predict(val_ds, verbose=0), axis=1)
        val_m = classification_metrics_np(y_val_true, val_preds)
        h_loss = [round(float(v), 4) for v in hist.history["loss"]]
        h_vloss = [round(float(v), 4) for v in hist.history["val_loss"]]
        h_acc = [round(float(v) * 100.0, 2) for v in hist.history["accuracy"]]
        h_vacc = [round(float(v) * 100.0, 2) for v in hist.history["val_accuracy"]]
        best_ep = int(np.argmin(h_vloss)) + 1

        selection_histories[cfg["key"]] = {
            "code": cfg["code"], "label": cfg["label"], "epochs": list(range(1, len(h_loss) + 1)),
            "loss": h_loss, "val_loss": h_vloss, "accuracy": h_acc, "val_accuracy": h_vacc, "best_epoch": best_ep,
        }
        selection_rows.append({
            "key": cfg["key"], "code": cfg["code"], "label": cfg["label"], "lesson": cfg["lesson"],
            "blocks": len(cfg["filters"]), "use_bn": cfg["use_bn"], "head": cfg["head"], "dense_units": cfg["dense_units"],
            "l2": cfg["l2"], "lr": cfg["lr"], "params": cfg["params"], "size_mb": cfg["size_mb"],
            "epochs_ran": len(h_loss), "best_epoch": best_ep, "best_train_acc": h_acc[best_ep - 1],
            "best_val_loss": h_vloss[best_ep - 1], "val_acc": val_m["accuracy"], "val_macro_f1": val_m["macro_f1"], "train_sec": elapsed,
        })
        print(f"[{cfg['code']}] {cfg['label']:40s} | Ep {best_ep:2d}/{len(h_loss):2d} | Val Acc={val_m['accuracy']:5.2f}% | Val F1={val_m['macro_f1']:5.2f}% | {elapsed:4.1f}s")

    df_sel = pd.DataFrame(selection_rows)
    max_f1 = float(df_sel["val_macro_f1"].max())
    near_top = df_sel[df_sel["val_macro_f1"] >= (max_f1 - 2.0)].sort_values(by=["params", "val_macro_f1"], ascending=[True, False])
    winner_row = near_top.iloc[0]
    WINNER_KEY = str(winner_row["key"])
    WINNER_CFG = next(c for c in CANDIDATES if c["key"] == WINNER_KEY)
    df_sel["selected"] = df_sel["key"] == WINNER_KEY
    df_sel["beats_baseline"] = df_sel["val_macro_f1"] > baseline_info["val_macro_f1"]
    df_sel.to_csv(CP2_DIR / "02_model_selection.csv", index=False)
    (CP2_DIR / "02_selection_histories.json").write_text(json.dumps(selection_histories, indent=2), encoding="utf-8")

    winner_summary = {
        "winner_key": WINNER_KEY, "winner_code": str(winner_row["code"]), "winner_label": str(winner_row["label"]),
        "val_acc": float(winner_row["val_acc"]), "val_macro_f1": float(winner_row["val_macro_f1"]),
        "params": int(winner_row["params"]), "size_mb": float(winner_row["size_mb"]),
        "tie_break_rule": "Val Macro-F1 tertinggi; jika selisih < 2.0 pp pilih parameter paling hemat",
        "near_top_codes": near_top["code"].tolist(),
        "beats_baseline_f1": bool(winner_row["val_macro_f1"] > baseline_info["val_macro_f1"]),
        "config": WINNER_CFG,
    }
    (CP2_DIR / "02_winner_selection.json").write_text(json.dumps(winner_summary, indent=2), encoding="utf-8")

    fig, axes = plt.subplots(1, 5, figsize=(14.8, 3.2), sharey=True)
    for ax, cfg, col in zip(axes, CANDIDATES, ["#5F6368", "#4285F4", "#34A853", "#FBBC04", "#EA4335"]):
        h = selection_histories[cfg["key"]]
        ax.plot(h["epochs"], h["accuracy"], color="#1A73E8", lw=1.7, label="Train")
        ax.plot(h["epochs"], h["val_accuracy"], color=col, lw=2.2, ls="--", label="Val")
        ax.axvline(h["best_epoch"], color="#9AA0A6", ls=":", lw=1.2)
        ax.set_title(f"{cfg['code']} (Ep*={h['best_epoch']})", fontsize=9.5, fontweight="bold")
        ax.set_xlabel("Epoch"); ax.grid(alpha=0.25); ax.set_ylim(0, 105)
    axes[0].set_ylabel("Accuracy (%)"); axes[0].legend(fontsize=8, loc="lower right")
    fig.suptitle("CP2.4 Kurva Seleksi 5 Kandidat CNN (Anggaran Adil + class_weight)", fontweight="bold", y=1.01)
    fig.tight_layout()
    fig.savefig(CP2_DIR / "figures" / "02_selection_curves.png", dpi=160, bbox_inches="tight")
    plt.show()

    save_checkpoint(
        "CP2", "Model Selection (5 Kandidat 100% CNN)",
        {"winner_code": winner_summary["winner_code"], "val_acc": winner_summary["val_acc"], "val_macro_f1": winner_summary["val_macro_f1"], "params": winner_summary["params"]},
        CP2_REQ,
    )
"""
        )
    )

    # =========================================================================
    # SEL 15–18 · CP3 MODEL TRAINING & CLEAN EXPORT (CRISP-DM FASE 4B)
    # =========================================================================
    cells.append(
        md(
            stage_card(
                cp_id="CP3",
                title="Model Training (Run A vs Run B + 3 Callbacks) & Ekspor Bersih model_final.keras",
                phase="CRISP-DM FASE 4B · MODELING — FULL TRAINING & RELOAD VERIFICATION",
                color="#137333",
                tint="#E6F4EA",
                what="Melatih pemenang <strong>Run A (tanpa augmentasi)</strong> vs <strong>Run B (augmentasi Train-Only berbasis EDA)</strong> dengan <code>ModelCheckpoint</code>, <code>EarlyStopping</code>, <code>ReduceLROnPlateau</code>, &amp; <code>CSVLogger</code>, lalu memverifikasi reload bersih <code>model_final.keras</code>.",
                gate="<code>model_final.keras</code> (<code>include_optimizer=False</code>), selisih skor reload <code>0.00%</code>, &amp; layer target Grad-CAM (<code>conv_4</code> / <code>relu_4</code>) teridentifikasi.",
            )
        )
    )

    cells.append(
        code(
            """# @title [CP3.1] Siapkan 3 Callbacks & Augmentasi Train-Only Berbasis EDA
CP3_DIR = CP_DIRS["CP3"]
CP3_REQ = ["model_final.keras", "03_training_comparison.json", "03_training_history_runA.csv", "03_training_history_runB.csv"]

TRAIN_EPOCHS = 2 if SMOKE_TEST else 60
TRAIN_PATIENCE_ES = 2 if SMOKE_TEST else 12
TRAIN_PATIENCE_LR = 1 if SMOKE_TEST else 4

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


train_aug_ds = train_ds.map(augment_batch, num_parallel_calls=AUTOTUNE).prefetch(AUTOTUNE)

_fig_aug = CP3_DIR / "figures" / "03_augmentation_preview.png"
if is_checkpoint_done("CP3", CP3_REQ) and _fig_aug.exists():
    print("[RESUME CP3.1] Pratinjau Augmentasi Train-Only siap.")
    display(IPImage(filename=str(_fig_aug)))
else:
    xb_aug, yb_aug = next(iter(raw_train_ds))
    sample_img = xb_aug.numpy()[0:1]
    sample_lbl = CLS_LABELS[int(yb_aug.numpy()[0])]
    fig, axes = plt.subplots(1, 7, figsize=(14.0, 2.4))
    axes[0].imshow(np.clip(sample_img[0] / 255.0, 0.0, 1.0))
    axes[0].set_title(f"ASLI ({sample_lbl})", fontsize=8.8, fontweight="bold", color="#1A73E8"); axes[0].axis("off")
    for i in range(1, 7):
        aug_im = data_augmentation(sample_img, training=True).numpy()[0]
        axes[i].imshow(np.clip(aug_im / 255.0, 0.0, 1.0))
        axes[i].set_title(f"Variasi #{i}", fontsize=8.5, fontweight="bold", color="#137333"); axes[i].axis("off")
    fig.suptitle("CP3.1 Augmentasi Train-Only Berbasis EDA (Val & Test Tidak Pernah Disentuh)", fontweight="bold", y=1.02)
    fig.tight_layout()
    fig.savefig(_fig_aug, dpi=150, bbox_inches="tight")
    plt.show()
"""
        )
    )

    cells.append(
        code(
            """# @title [CP3.2] Latih / Muat Run A vs Run B, Simpan model_final.keras & Plot Kurva
FINAL_MODEL_PATH = CP3_DIR / "model_final.keras"

if is_checkpoint_done("CP3", CP3_REQ):
    train_compare = json.loads((CP3_DIR / "03_training_comparison.json").read_text(encoding="utf-8"))
    res_runA = train_compare["runA"]
    res_runB = train_compare["runB"]
    FINAL_RUN = train_compare[train_compare["selected_run"]]
    final_size_mb = round(FINAL_MODEL_PATH.stat().st_size / (1024 * 1024), 2)
    print(f"[RESUME CP3.2] Model final terverifikasi: {FINAL_RUN['label']} (Ep*={FINAL_RUN['best_epoch']}, Val Acc={FINAL_RUN['val_acc']:.1f}%, Val F1={FINAL_RUN['val_macro_f1']:.1f}%, {final_size_mb} MB)")
    _fig_tr = CP3_DIR / "figures" / "03_training_curves_compare.png"
    if _fig_tr.exists():
        display(IPImage(filename=str(_fig_tr)))
else:
    def _run_full_training(run_tag: str, ds_tr, label_run: str) -> dict:
        tf.keras.backend.clear_session()
        reset_seed(SEED)
        model = build_cnn(WINNER_CFG)
        ckpt_p = WORK_DIR / f"model_{run_tag}.keras"
        csv_p = CP3_DIR / f"03_training_history_{run_tag}.csv"
        cbs = [
            tf.keras.callbacks.ModelCheckpoint(str(ckpt_p), monitor="val_loss", save_best_only=True, verbose=0),
            tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=TRAIN_PATIENCE_ES, restore_best_weights=True, verbose=0),
            tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=TRAIN_PATIENCE_LR, min_lr=1e-6, verbose=0),
            tf.keras.callbacks.CSVLogger(str(csv_p), append=False),
        ]
        t0 = time.perf_counter()
        model.fit(ds_tr, validation_data=val_ds, epochs=TRAIN_EPOCHS, class_weight=CLASS_WEIGHT, callbacks=cbs, shuffle=False, verbose=0)
        elapsed = round(time.perf_counter() - t0, 1)

        best_m = tf.keras.models.load_model(ckpt_p)
        val_preds = np.argmax(best_m.predict(val_ds, verbose=0), axis=1)
        val_m = classification_metrics_np(y_val_true, val_preds)

        df_h = pd.read_csv(csv_p)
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
            "train_sec": elapsed, "ckpt_path": f"models/model_{run_tag}.keras", "csv_path": f"03_training_history_{run_tag}.csv",
        }
        print(f"[{run_tag}] {label_run:30s} | Ep*={best_ep:2d}/{len(df_h):2d} | Val Loss={summary['best_val_loss']:.4f} | Val Acc={val_m['accuracy']:5.2f}% | Val F1={val_m['macro_f1']:5.2f}%")
        return summary

    res_runA = _run_full_training("runA", train_ds, "Run A · Tanpa Augmentasi")
    res_runB = _run_full_training("runB", train_aug_ds, "Run B · Augmentasi Train-Only")
    FINAL_RUN = res_runB if (res_runB["val_macro_f1"] > res_runA["val_macro_f1"] or (abs(res_runB["val_macro_f1"] - res_runA["val_macro_f1"]) < 1e-6 and res_runB["best_val_loss"] < res_runA["best_val_loss"])) else res_runA

    best_win = tf.keras.models.load_model(WORK_DIR / f"model_{FINAL_RUN['run_tag']}.keras")
    best_win.save(FINAL_MODEL_PATH, include_optimizer=False)
    final_size_mb = round(FINAL_MODEL_PATH.stat().st_size / (1024 * 1024), 2)

    train_compare = {
        "winner_arch": WINNER_CFG, "runA": res_runA, "runB": res_runB,
        "selected_run": FINAL_RUN["run_tag"], "selected_label": FINAL_RUN["label"],
        "final_model_file": FINAL_MODEL_PATH.name, "final_model_size_mb": final_size_mb, "include_optimizer": False,
    }
    (CP3_DIR / "03_training_comparison.json").write_text(json.dumps(train_compare, indent=2), encoding="utf-8")

    df_hA = pd.read_csv(CP3_DIR / "03_training_history_runA.csv")
    df_hB = pd.read_csv(CP3_DIR / "03_training_history_runB.csv")
    epA, epB = df_hA["epoch"].values + 1, df_hB["epoch"].values + 1
    fig, axes = plt.subplots(1, 2, figsize=(12.8, 4.2))
    axes[0].plot(epA, df_hA["loss"], color="#4285F4", lw=1.6, alpha=0.75, label="Run A Train")
    axes[0].plot(epA, df_hA["val_loss"], color="#1A73E8", lw=2.2, ls="--", label=f"Run A Val (Ep*={res_runA['best_epoch']})")
    axes[0].plot(epB, df_hB["loss"], color="#34A853", lw=1.6, alpha=0.75, label="Run B Train")
    axes[0].plot(epB, df_hB["val_loss"], color="#137333", lw=2.2, ls="--", label=f"Run B Val (Ep*={res_runB['best_epoch']})")
    axes[0].set_title("Kurva Loss: Run A vs Run B", fontweight="bold"); axes[0].set_xlabel("Epoch"); axes[0].legend(fontsize=8.2); axes[0].grid(alpha=0.25)

    axes[1].plot(epA, df_hA["accuracy"] * 100, color="#4285F4", lw=1.6, alpha=0.75, label="Run A Train")
    axes[1].plot(epA, df_hA["val_accuracy"] * 100, color="#1A73E8", lw=2.2, ls="--", label=f"Run A Val ({res_runA['val_acc']:.1f}%)")
    axes[1].plot(epB, df_hB["accuracy"] * 100, color="#34A853", lw=1.6, alpha=0.75, label="Run B Train")
    axes[1].plot(epB, df_hB["val_accuracy"] * 100, color="#137333", lw=2.2, ls="--", label=f"Run B Val ({res_runB['val_acc']:.1f}%)")
    axes[1].set_title("Kurva Accuracy (%): Run A vs Run B", fontweight="bold"); axes[1].set_xlabel("Epoch"); axes[1].set_ylim(0, 105); axes[1].legend(fontsize=8.2); axes[1].grid(alpha=0.25)
    fig.suptitle(f"CP3.2 Training Lengkap [{WINNER_CFG['code']}] — Terpilih: {FINAL_RUN['label']}", fontweight="bold", y=1.01)
    fig.tight_layout()
    fig.savefig(CP3_DIR / "figures" / "03_training_curves_compare.png", dpi=160, bbox_inches="tight")
    plt.show()
"""
        )
    )

    cells.append(
        code(
            """# @title [CP3.3] Verifikasi Reload Bersih model_final.keras, Target Grad-CAM & Simpan CP3
tf.keras.backend.clear_session()
model_final = tf.keras.models.load_model(FINAL_MODEL_PATH, compile=False)

val_preds_reload = np.argmax(model_final.predict(val_ds, verbose=0), axis=1)
val_m_reload = classification_metrics_np(y_val_true, val_preds_reload)
assert abs(val_m_reload["accuracy"] - FINAL_RUN["val_acc"]) < 1e-2, "Skor Val Acc tidak cocok setelah reload!"
assert abs(val_m_reload["macro_f1"] - FINAL_RUN["val_macro_f1"]) < 1e-2, "Skor Val Macro-F1 tidak cocok setelah reload!"

conv_layers = [lyr.name for lyr in model_final.layers if isinstance(lyr, tf.keras.layers.Conv2D)]
relu_layers = [lyr.name for lyr in model_final.layers if isinstance(lyr, tf.keras.layers.ReLU)]
LAST_CONV_LAYER = conv_layers[-1]
LAST_CONV_ACT = relu_layers[-1] if relu_layers else LAST_CONV_LAYER

print(f"[PASS] Reload bersih   : {FINAL_MODEL_PATH.name} ({final_size_mb} MB | {model_final.count_params():,} params)")
print(f"[PASS] Skor Val Identik: Acc={val_m_reload['accuracy']:.2f}% | Macro-F1={val_m_reload['macro_f1']:.2f}% (selisih 0.00%)")
print(f"[PASS] Target Grad-CAM : last_conv='{LAST_CONV_LAYER}' | activation='{LAST_CONV_ACT}'")

if not is_checkpoint_done("CP3", CP3_REQ):
    save_checkpoint(
        "CP3", "Model Training & Clean .keras Export",
        {
            "selected_run": FINAL_RUN["run_tag"], "best_epoch": FINAL_RUN["best_epoch"],
            "val_acc": FINAL_RUN["val_acc"], "val_macro_f1": FINAL_RUN["val_macro_f1"],
            "model_size_mb": final_size_mb, "last_conv_layer": LAST_CONV_LAYER, "last_conv_activation": LAST_CONV_ACT,
        },
        CP3_REQ,
    )
"""
        )
    )

    return cells
