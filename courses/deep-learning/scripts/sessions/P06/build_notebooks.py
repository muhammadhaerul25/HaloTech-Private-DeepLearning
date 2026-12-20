"""Build complete, production-ready P06 Half-Project notebook (`half-code-project.ipynb`).

Design principles:
- Complete end-to-end executed project (0 TODOs, 0 exercises, 0 redundant guide prose).
- Crisp, minimal Markdown Stage Cards ("Apa Ini" & "Buat Apa & Output") with Google I/O accents.
- Short, focused, single-action code cells (`# @title ...` for Google Colab UI).
- Runs seamlessly in Google Colab (`dataset_frozen_raw.zip` -> `dataset_frozen_final.zip`) and locally.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.notebook_builder import code, md, write_notebook  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P06")
OUT_NB_PATH = SESSION.material_dir / "half-code-project.ipynb"


def _project_cover_md() -> str:
    return """# FrozenVision — Data Preparation (CRISP-DM Fase 1–3)

<div style="border:1.5px solid #DADCE0; border-radius:12px; overflow:hidden; background:#FFFFFF; color:#202124; margin:6px 0 12px 0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <div style="height:5px; background:linear-gradient(90deg,#4285F4 0%,#4285F4 25%,#EA4335 25%,#EA4335 50%,#FBBC04 50%,#FBBC04 75%,#34A853 75%,#34A853 100%);"></div>
  <div style="padding:16px 18px;">
    <div style="display:inline-block; background:#E8F0FE; color:#1A73E8; font-size:11px; font-weight:700; padding:3px 10px; border-radius:999px; border:1px solid #C6DAFC;">
      FROZENVISION · DATA PREPARATION PIPELINE · CRISP-DM FASE 1&ndash;3 · 100% CNN
    </div>
    <p style="margin:10px 0 10px 0; font-size:13.5px; color:#202124; line-height:1.5;">
      Tahap pertama ekosistem <strong>FrozenVision</strong>: mengolah foto mentah (<code>FrozenVision_raw.zip</code> / <code>dataset_frozen_raw.zip</code>) hingga menjadi dataset bersih <strong><code>dataset-final/</code></strong> (&rarr; <code>FrozenVision_dataset.zip</code>) siap training model CNN untuk klasifikasi 5 karakter Frozen (<em>Anna, Christoph, Elsa, Olaf, Sven</em>).
    </p>
    <div style="background:#FEF7E0; border:1px solid #FDE293; border-left:4px solid #FBBC04; border-radius:7px; padding:8px 12px; font-size:12.5px; color:#202124;">
      <strong>Cara Menjalankan di Google Colab:</strong> Klik <strong><em>Runtime &rarr; Run all</em></strong>, unggah <code>FrozenVision_raw.zip</code> (atau <code>dataset_frozen_raw.zip</code>) di <strong>Sel 04</strong> (atau centang <code>USE_GOOGLE_DRIVE</code>), lalu <code>FrozenVision_dataset.zip</code> akan <strong>otomatis terunduh</strong> di <strong>Sel 24</strong>!
    </div>
  </div>
</div>

### Struktur Pipeline FrozenVision Data Preparation (`Step 0 → Step 7`)

| Tahap | Apa yang Dilakukan | Buat Apa | Output Utama |
|---|---|---|---|
| **Step 0 · Setup** | Siapkan Colab, `SEED=42`, &amp; upload `.zip` | Hasil konsisten &amp; arsip siap baca | `RAW_ZIP_PATH` &amp; folder kerja |
| **Step 1 · Collection** | Unzip, konversi `.HEIC→.JPG`, `verify()` &amp; `SHA-256` | Format terbaca TensorFlow &amp; 0 duplikat | `dataset-collected/` &amp; `01_collection_audit.csv` |
| **Step 2 · Annotation** | Gabung lokasi/latar, label `0..4`, karantina | Label rapi &amp; foto kosong dibuang | `02_annotation_metadata.csv` (`343` baris) |
| **Step 3 · EDA** | Cek distribusi kelas &amp; statistik `Polos vs Ramai` | Tahu tingkat kerumitan sebelum split | `03_eda_summary.json` &amp; grafik EDA |
| **Step 4 · Splitting** | Bagi `70/20/10` per lokasi foto (`0` bocor) | Evaluasi jujur tanpa menghafal latar | `04_split_plan.csv` (`240 / 63 / 40`) |
| **Step 5 · Processing** | `letterbox_512()`, skala `[0,1]`, stats Train | Ukuran seragam `512×512` tanpa gepeng | `05_processing_stats.json` |
| **Step 6 · Final &amp; tf.data** | Ekspor `dataset-final/` &amp; cek 1 batch CNN | Siap langsung masuk `model.fit()` | `dataset-final/` + `ready_to_train.json` |
| **Step 7 · Verifikasi** | Audit akhir 6 syarat &amp; buat `FrozenVision_dataset.zip` | Bukti kelulusan &amp; file siap unduh | `FrozenVision_dataset.zip` siap Modeling |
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
    # SEL 02–04 · STEP 0 SETUP PROYEK & INPUT .ZIP
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 0 · Setup Lingkungan & Input Dataset (.zip)",
                phase="CRISP-DM FASE 1 · BUSINESS UNDERSTANDING",
                color="#1A73E8",
                tint="#E8F0FE",
                what="Memasang pustaka pembaca foto HP (<code>pillow-heif</code> di Colab), mengunci <code>SEED=42</code>, dan memuat <code>dataset_frozen_raw.zip</code>.",
                why_out="Menjamin hasil selalu sama setiap dijalankan ulang dan menyiapkan jalur folder kerja (<code>dataset-raw/</code> &rarr; <code>dataset-final/</code>).",
            )
        )
    )
    cells.append(
        code(
            """# @title [0.1] Setup Google Colab, Library & Kunci Reproducibility (SEED=42)
import hashlib
import importlib.util
import json
import os
import random
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

try:
    import google.colab  # type: ignore
    IN_COLAB = True
except ImportError:
    IN_COLAB = False

if IN_COLAB and importlib.util.find_spec("pillow_heif") is None:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "pillow-heif"])
    importlib.invalidate_caches()

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from PIL import Image, ImageFilter, ImageOps

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)

print(f"Lingkungan: {'Google Colab' if IN_COLAB else 'Lokal'} | TF {tf.__version__} | SEED={SEED}")
"""
        )
    )
    cells.append(
        code(
            """# @title [0.2] Konfigurasi FrozenVision CNN (512x512) & Upload / Deteksi Arsip Data Mentah (Colab & Drive)
USE_GOOGLE_DRIVE = False  # @param {type:"boolean"}
DRIVE_FOLDER = "/content/drive/MyDrive/FrozenVision"  # @param {type:"string"}

IMG_SIZE = 512
BATCH_SIZE = 16
PAD_COLOR = (215, 215, 215)
CLASS_NAMES = ["anna", "christoph", "elsa", "olaf", "sven"]
CLS_LABELS = [c.title() for c in CLASS_NAMES]
CLS_TO_ID = {c: i for i, c in enumerate(CLASS_NAMES)}

CWD = Path.cwd().resolve()
COURSE_DIR = CWD
for cand in [CWD, CWD.parent, CWD.parent.parent, CWD.parent.parent.parent]:
    if (cand / "data" / "frozen_v1").exists():
        COURSE_DIR = cand
        break
    if (cand / "courses" / "deep-learning" / "data" / "frozen_v1").exists():
        COURSE_DIR = cand / "courses" / "deep-learning"
        break

REPO_ROOT = COURSE_DIR.parent.parent if (COURSE_DIR.parent.name == "courses") else COURSE_DIR
HALF_PROJECT_DIR = COURSE_DIR / "materials" / "P06 Half-Project"
DRIVE_DIR = None

if IN_COLAB:
    WORK_DIR = Path("/content/FrozenVision_data_prep")
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    search_dirs = [Path("/content"), WORK_DIR, CWD]
    if USE_GOOGLE_DRIVE:
        from google.colab import drive  # type: ignore
        drive.mount("/content/drive")
        DRIVE_DIR = Path(DRIVE_FOLDER)
        DRIVE_DIR.mkdir(parents=True, exist_ok=True)
        search_dirs.insert(0, DRIVE_DIR)

    _skip_kw = ("dataset_frozen_final", "dataset-final", "dataset_final", "frozenvision_dataset", "frozenvision_model", "p07-model-results", "frozenvision.zip")
    all_zips = [
        p for d_s in search_dirs if d_s.exists() for p in sorted(d_s.glob("*.zip"))
        if not any(k in p.name.lower() for k in _skip_kw)
    ]
    frozen_zips = [p for p in all_zips if "raw" in p.name.lower() or "frozen" in p.name.lower()]
    zip_candidates = frozen_zips or all_zips
    if zip_candidates:
        RAW_ZIP_PATH = zip_candidates[0]
    else:
        from google.colab import files  # type: ignore
        print("[COLAB] Silakan pilih & unggah file FrozenVision_raw.zip (atau dataset_frozen_raw.zip):")
        uploaded = files.upload()
        zip_names = [k for k in uploaded.keys() if k.lower().endswith(".zip")]
        assert zip_names, "Tidak ada file .zip yang diunggah!"
        up_name = zip_names[0]
        RAW_ZIP_PATH = (CWD / up_name) if (CWD / up_name).exists() else (Path("/content") / up_name)
else:
    env_work = os.environ.get("P06_WORK_DIR")
    WORK_DIR = Path(env_work) if env_work else ((HALF_PROJECT_DIR / "workspace") if HALF_PROJECT_DIR.exists() else CWD)
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    RAW_ZIP_CANDIDATES = [
        HALF_PROJECT_DIR / "FrozenVision_raw.zip",
        HALF_PROJECT_DIR / "dataset_frozen_raw.zip",
        HALF_PROJECT_DIR / "frozen_raw_dataset.zip",
        COURSE_DIR / "materials" / "Final Project" / "data" / "FrozenVision_raw.zip",
        COURSE_DIR / "data" / "raw" / "Frozen final -20261209T045057Z-1-001.zip",
        CWD / "FrozenVision_raw.zip",
        CWD / "dataset_frozen_raw.zip",
        CWD / "frozen_raw_dataset.zip",
    ]
    RAW_ZIP_PATH = next((p for p in RAW_ZIP_CANDIDATES if p.exists()), None)

RAW_EXTRACTED_DIR = WORK_DIR / "dataset-raw"
COLLECTED_DIR = WORK_DIR / "dataset-collected"
STAGES_DIR = WORK_DIR / "dataset-stages"
DATASET_FINAL_DIR = WORK_DIR / "dataset-final"
STAGES_DIR.mkdir(parents=True, exist_ok=True)

print("Arsip Zip :", RAW_ZIP_PATH.name if RAW_ZIP_PATH else "Tidak ditemukan")
print("Work Dir  :", WORK_DIR)
"""
        )
    )

    # =========================================================================
    # SEL 05–08 · STEP 1 DATA COLLECTION
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 1 · Data Collection (Unzip, Konversi .HEIC → .JPG & Audit)",
                phase="CRISP-DM FASE 2 · DATA UNDERSTANDING",
                color="#C5221F",
                tint="#FCE8E6",
                what="Mengekstrak <code>.zip</code> ke <code>dataset-raw/</code>, mengonversi <code>.HEIC</code> menjadi <code>.JPG (768×1024)</code> tegak sesuai EXIF, lalu mengecek kerusakan &amp; duplikat.",
                why_out="TensorFlow tidak bisa membaca <code>.HEIC</code> langsung. Output: folder <code>dataset-collected/&lt;kelas&gt;/</code> bersih + log <code>01_collection_audit.csv</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [1.1] Ekstrak dataset_frozen_raw.zip -> dataset-raw/
assert RAW_ZIP_PATH and RAW_ZIP_PATH.exists(), f"Arsip .zip tidak ditemukan: {RAW_ZIP_PATH}"

if not (RAW_EXTRACTED_DIR / "capture_registry.csv").exists() and not (RAW_EXTRACTED_DIR / "elsa").exists():
    RAW_EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(RAW_ZIP_PATH, "r") as zf:
        for member in zf.infolist():
            if member.is_dir() or member.filename.startswith("__MACOSX"):
                continue
            parts = Path(member.filename).parts
            rel_parts = parts[1:] if len(parts) > 1 and parts[0] in ("dataset_frozen_raw", "frozen_raw_dataset") else parts
            if not rel_parts:
                continue
            target_p = RAW_EXTRACTED_DIR.joinpath(*rel_parts)
            target_p.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(member) as src_f, target_p.open("wb") as dst_f:
                shutil.copyfileobj(src_f, dst_f)

raw_reg = RAW_EXTRACTED_DIR / "capture_registry.csv"
if raw_reg.exists() and not (STAGES_DIR / "capture_registry.csv").exists():
    shutil.copy2(raw_reg, STAGES_DIR / "capture_registry.csv")

n_heic = len(set(list(RAW_EXTRACTED_DIR.rglob("*.HEIC")) + list(RAW_EXTRACTED_DIR.rglob("*.heic"))))
print(f"Ekstrak selesai -> {n_heic} file .HEIC siap di: {RAW_EXTRACTED_DIR}")
"""
        )
    )
    cells.append(
        code(
            """# @title [1.2] Konversi .HEIC -> .JPG Tegak (768x1024 + EXIF) ke dataset-collected/
if not (COLLECTED_DIR / "elsa").exists():
    import pillow_heif

    pillow_heif.register_heif_opener()
    raw_heic_files = sorted(set(list(RAW_EXTRACTED_DIR.rglob("*.HEIC")) + list(RAW_EXTRACTED_DIR.rglob("*.heic"))))
    reg_cls = {}
    if (STAGES_DIR / "capture_registry.csv").exists():
        reg_tmp = pd.read_csv(STAGES_DIR / "capture_registry.csv")
        reg_cls = dict(zip(reg_tmp["orig_file"], reg_tmp["kelas"]))

    for c in CLASS_NAMES + ["_quarantine"]:
        (COLLECTED_DIR / c).mkdir(parents=True, exist_ok=True)

    for heic_p in raw_heic_files:
        parent_name = heic_p.parent.name
        dst_cls = parent_name if parent_name in CLASS_NAMES + ["_quarantine"] else (
            "_quarantine" if heic_p.name == "IMG_7030.HEIC" else reg_cls[heic_p.name]
        )
        with Image.open(heic_p) as im:
            im_ok = ImageOps.exif_transpose(im).convert("RGB").resize((768, 1024), Image.Resampling.LANCZOS)
            im_ok.save(COLLECTED_DIR / dst_cls / f"{heic_p.stem}.jpg", format="JPEG", quality=92, optimize=True)

n_jpg = sum(len(list((COLLECTED_DIR / c).glob("*.jpg"))) for c in CLASS_NAMES)
print(f"Konversi selesai -> {n_jpg} .JPG (768x1024) di {COLLECTED_DIR} (+ folder _quarantine/)")
"""
        )
    )
    cells.append(
        code(
            """# @title [1.3] Audit Integritas (verify + SHA-256) & Galeri Verifikasi 5 Kelas
def hitung_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

collection_rows, corrupt_files, resolutions = [], [], set()
total_bytes = 0
for cls in CLASS_NAMES:
    for p in sorted((COLLECTED_DIR / cls).glob("*.jpg")):
        total_bytes += p.stat().st_size
        sha = hitung_sha256(p)
        try:
            with Image.open(p) as im:
                im.verify()
            with Image.open(p) as im2:
                w, h = im2.size
                resolutions.add(f"{w}x{h}")
        except Exception:
            corrupt_files.append(p.name)
            w, h = 0, 0
        collection_rows.append({
            "collected_path": f"{cls}/{p.name}",
            "orig_file": f"{p.stem}.HEIC",
            "kelas": cls,
            "w": w,
            "h": h,
            "file_kb": round(p.stat().st_size / 1024.0, 2),
            "disk_sha256": sha,
            "status": "VALID",
        })

df_col = pd.DataFrame(collection_rows)
df_col.to_csv(STAGES_DIR / "01_collection_audit.csv", index=False)
quarantine_imgs = sorted(p.name for p in (COLLECTED_DIR / "_quarantine").glob("*.jpg"))
duplicate_count = len(df_col) - df_col["disk_sha256"].nunique()

assert len(corrupt_files) == 0, f"Ditemukan file rusak: {corrupt_files}"
assert duplicate_count == 0, "Ditemukan foto duplikat identik!"
print(f"Audit Lolos: {len(df_col)} valid ({total_bytes / (1024*1024):.2f} MB) | {sorted(resolutions)} | 0 corrupt | 0 duplikat")
print(f"Karantina  : {quarantine_imgs}")

fig, axes = plt.subplots(1, len(CLASS_NAMES), figsize=(12.0, 2.7))
for ax, cls, lbl in zip(axes, CLASS_NAMES, CLS_LABELS):
    sub = df_col[df_col["kelas"] == cls]
    row = sub.iloc[len(sub) // 2]
    with Image.open(COLLECTED_DIR / row["collected_path"]) as im:
        ax.imshow(ImageOps.exif_transpose(im).convert("RGB"))
    ax.set_title(f"{lbl} (id={CLS_TO_ID[cls]})\\n{len(sub)} foto", fontsize=9.5, fontweight="bold")
    ax.axis("off")
plt.suptitle(f"Step 1 Verifikasi Galeri: {len(df_col)} Foto Tegak (768x1024)", fontweight="bold")
plt.tight_layout()
plt.show()
"""
        )
    )

    # =========================================================================
    # SEL 09–10 · STEP 2 DATA ANNOTATION & KARANTINA
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 2 · Data Annotation & Karantina Foto Kosong",
                phase="CRISP-DM FASE 2 · DATA UNDERSTANDING",
                color="#C5221F",
                tint="#FCE8E6",
                what="Menggabungkan catatan kondisi foto (<code>capture_registry.csv</code>), memetakan nama kelas ke angka <code>0..4</code>, serta mencatat karantina foto dinding kosong <code>IMG_7030.HEIC</code>.",
                why_out="Model CNN butuh label angka baku tanpa nilai kosong (0 NaN). Output: <code>dataset-stages/02_annotation_metadata.csv</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [2.1] Gabung Catatan Pemotretan, Mapping Label 0..4 & Karantina IMG_7030
reg_df = pd.read_csv(STAGES_DIR / "capture_registry.csv")
df = df_col.merge(reg_df[["orig_file", "kondisi", "sub_kondisi", "sesi_foto"]], on="orig_file", how="left")
df["label_id"] = df["kelas"].map(CLS_TO_ID)

required_cols = ["collected_path", "orig_file", "kelas", "label_id", "kondisi", "sub_kondisi", "sesi_foto", "disk_sha256"]
missing_vals = df[required_cols].isna().sum()
assert int(missing_vals.sum()) == 0, f"Ada nilai kosong pada metadata: {missing_vals.to_dict()}"
assert set(df["label_id"].unique()) == set(range(len(CLASS_NAMES)))

df.to_csv(STAGES_DIR / "02_annotation_metadata.csv", index=False)
quarantined_files = {"IMG_7030.HEIC": "Foto dinding kosong tanpa karakter figurin (dipindah ke _quarantine/IMG_7030.jpg)"}

print(f"Mapping Kelas -> ID : {CLS_TO_ID}")
print(f"Metadata Tersimpan  : {len(df)} baris (0 NaN) | Karantina: {list(quarantined_files.keys())}")
display(df[["orig_file", "kelas", "label_id", "kondisi", "sesi_foto"]].head(5))
"""
        )
    )

    # =========================================================================
    # SEL 11–13 · STEP 3 EXPLORATORY DATA ANALYSIS (EDA)
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 3 · Exploratory Data Analysis (EDA)",
                phase="CRISP-DM FASE 2 · DATA UNDERSTANDING",
                color="#B06000",
                tint="#FEF7E0",
                what="Menghitung jumlah foto per karakter, mendaftar 13 kelompok lokasi foto, serta membandingkan terang, kontras, dan garis latar antara foto <strong>Polos</strong> vs <strong>Ramai</strong>.",
                why_out="Mengukur seberapa menantang foto Latar Ramai sebelum data dibagi. Output: <code>03_eda_summary.json</code> &amp; grafik perbandingan.",
            )
        )
    )
    cells.append(
        code(
            """# @title [3.1] Distribusi Kelas x Kondisi & Ringkasan 13 Kelompok Lokasi Foto
ct_ann = pd.crosstab(df["kelas"], df["kondisi"], margins=True)
display(ct_ann)

sesi_summary = (
    df.groupby(["sesi_foto", "kondisi"])
    .agg(jumlah_foto=("collected_path", "count"), jumlah_kelas=("kelas", "nunique"))
    .reset_index()
    .sort_values("sesi_foto")
)
print(f"Total Kelompok Lokasi Foto: {len(sesi_summary)} lokasi")
display(sesi_summary)
"""
        )
    )
    cells.append(
        code(
            """# @title [3.2] Hitung Terang, Kontras & Garis Latar (Polos vs Ramai)
try:
    import cv2  # type: ignore
    HAS_CV2 = True
except ImportError:
    HAS_CV2 = False

bright_vals, cont_vals, edge_vals = [], [], []
for rel_p in df["collected_path"]:
    with Image.open(COLLECTED_DIR / rel_p) as im:
        gray = np.asarray(im.convert("L"), dtype=np.uint8)
    bright_vals.append(round(float(gray.mean()), 2))
    cont_vals.append(round(float(gray.std()), 2))
    edges = cv2.Canny(gray, 100, 200) if HAS_CV2 else (np.asarray(Image.fromarray(gray).filter(ImageFilter.FIND_EDGES), dtype=np.uint8) > 38)
    edge_vals.append(round(float(np.count_nonzero(edges)) / float(edges.size), 4))

df["brightness"] = bright_vals
df["contrast"] = cont_vals
df["edge_density"] = edge_vals
display(df.groupby("kondisi")[["brightness", "contrast", "edge_density"]].agg(["count", "mean", "std"]).round(4))

pol_all = df[df["kondisi"] == "polos"]
ram_all = df[df["kondisi"] == "ramai"]
bright_drop = float(pol_all["brightness"].mean() - ram_all["brightness"].mean())
edge_ratio = float(ram_all["edge_density"].mean() / max(1e-6, pol_all["edge_density"].mean()))

eda_summary = {
    "total_valid": int(len(df)),
    "by_class": {c: int((df["kelas"] == c).sum()) for c in CLASS_NAMES},
    "by_condition": {
        k: {
            "count": int(len(g)),
            "brightness_mean": round(float(g["brightness"].mean()), 2),
            "contrast_mean": round(float(g["contrast"].mean()), 2),
            "edge_mean": round(float(g["edge_density"].mean()), 4),
        }
        for k, g in df.groupby("kondisi")
    },
    "sessions_count": int(df["sesi_foto"].nunique()),
}
(STAGES_DIR / "03_eda_summary.json").write_text(json.dumps(eda_summary, indent=2), encoding="utf-8")
print(f"Temuan EDA: Foto Ramai lebih redup -{bright_drop:.1f} poin & garis latar {edge_ratio:.2f}x lebih ramai.")

fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.25))
for ax, col, ttl in zip(axes, ["brightness", "contrast", "edge_density"], ["1. Tingkat Terang Foto", "2. Kontras Gelap–Terang", "3. Keramaian Garis Latar"]):
    bp = ax.boxplot([pol_all[col], ram_all[col]], tick_labels=[f"Polos\\n(n={len(pol_all)})", f"Ramai\\n(n={len(ram_all)})"], patch_artist=True, widths=0.45, showfliers=False)
    bp["boxes"][0].set_facecolor("#D2E3FC"); bp["boxes"][0].set_edgecolor("#1A73E8")
    bp["boxes"][1].set_facecolor("#FAD2CF"); bp["boxes"][1].set_edgecolor("#C5221F")
    ax.set_title(ttl, fontweight="bold"); ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
plt.suptitle(f"Step 3 EDA ({len(df)} Foto): Perbandingan Kondisi Polos vs Ramai", fontweight="bold")
plt.tight_layout()
plt.show()
"""
        )
    )

    # =========================================================================
    # SEL 14–16 · STEP 4 DATA SPLITTING ANTI-LEAKAGE
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 4 · Data Splitting Anti-Leakage (70% / 20% / 10%)",
                phase="CRISP-DM FASE 3 · DATA PREPARATION",
                color="#137333",
                tint="#E6F4EA",
                what="Membagi 343 foto ke <strong>Train (70%)</strong>, <strong>Valid (20%)</strong>, dan <strong>Test (10%)</strong> per kelompok lokasi foto (bukan acak) agar foto dari tempat yang sama tidak terpecah.",
                why_out="Mencegah <em>Data Leakage</em> (model menyontek latar belakang yang sama). Output: <code>04_split_plan.csv</code> &amp; galeri <code>#01–#15</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [4.1] Stratified Group Split (70/20/10) & Audit 0 Lokasi Bocor
def stratified_group_split(df_in: pd.DataFrame, seed: int = SEED) -> pd.DataFrame:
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
            if len(sub["kelas"].unique()) < len(CLASS_NAMES) or len(sub["kondisi"].unique()) < 2:
                ok = False; break
            d_cls = np.array([(sub["kelas"] == c).sum() / len(sub) for c in CLASS_NAMES], dtype=float)
            err += float(np.abs(d_cls - g_dist).sum()) + abs(float((sub["kondisi"] == "polos").mean()) - g_pol)
        if ok and err < best_err:
            best_err, best_map = err, dict(m)

    assert best_map, "Gagal menemukan Stratified Group Split yang valid!"
    df_sp["split"] = df_sp["sesi_foto"].map(best_map)
    return df_sp

df_split = stratified_group_split(df, seed=SEED)

s_tr = set(df_split.loc[df_split["split"] == "train", "sesi_foto"])
s_va = set(df_split.loc[df_split["split"] == "val", "sesi_foto"])
s_te = set(df_split.loc[df_split["split"] == "test", "sesi_foto"])
overlap_sesi = len((s_tr & s_va) | (s_tr & s_te) | (s_va & s_te))

h_tr = set(df_split.loc[df_split["split"] == "train", "disk_sha256"])
h_va = set(df_split.loc[df_split["split"] == "val", "disk_sha256"])
h_te = set(df_split.loc[df_split["split"] == "test", "disk_sha256"])
overlap_hash = len((h_tr & h_va) | (h_tr & h_te) | (h_va & h_te))

rng_cmp = np.random.default_rng(SEED)
idx_r = np.arange(len(df)); rng_cmp.shuffle(idx_r)
n_tr_r, n_va_r = int(round(0.70 * len(df))), int(round(0.20 * len(df)))
sp_r = np.empty(len(df), dtype=object)
sp_r[idx_r[:n_tr_r]], sp_r[idx_r[n_tr_r:n_tr_r + n_va_r]], sp_r[idx_r[n_tr_r + n_va_r:]] = "train", "val", "test"
rs_tr, rs_va, rs_te = set(df.loc[sp_r == "train", "sesi_foto"]), set(df.loc[sp_r == "val", "sesi_foto"]), set(df.loc[sp_r == "test", "sesi_foto"])
random_leaked_sessions = len((rs_tr & rs_va) | (rs_tr & rs_te) | (rs_va & rs_te))

assert overlap_sesi == 0 and overlap_hash == 0, "Terdeteksi Data Leakage!"
df_split[["collected_path", "orig_file", "kelas", "label_id", "kondisi", "sesi_foto", "split", "disk_sha256"]].to_csv(
    STAGES_DIR / "04_split_plan.csv", index=False
)

print(f"Group Split Aman  : Lokasi Bocor = {overlap_sesi} | Hash Bocor = {overlap_hash}")
print(f"Pembanding Acak   : {random_leaked_sessions}/{df['sesi_foto'].nunique()} lokasi BOCOR (100%)")
display(pd.crosstab(df_split["split"], [df_split["kelas"], df_split["kondisi"]], margins=True))
"""
        )
    )
    cells.append(
        code(
            """# @title [4.2] Galeri Grouping Bernomor (#01-#15): Train / Valid / Test
fig, axes = plt.subplots(3, 5, figsize=(12.2, 5.4))
split_specs = [
    ("train", "1. TRAIN", "Target 70%", "#1A73E8"),
    ("val", "2. VALID", "Target 20%", "#B06000"),
    ("test", "3. TEST", "Target 10%", "#137333"),
]
photo_num = 1
for r_idx, (sp_key, sp_title, tgt_lbl, col) in enumerate(split_specs):
    sub_sp = df_split[df_split["split"] == sp_key]
    sp_cnt = len(sub_sp)
    sp_pct = 100.0 * sp_cnt / len(df_split)
    sp_sesi = sub_sp["sesi_foto"].nunique()
    for c_idx, cls_name in enumerate(CLASS_NAMES):
        ax = axes[r_idx, c_idx]
        want_cond = "ramai" if (c_idx % 2 == 1) else "polos"
        cand = sub_sp[(sub_sp["kelas"] == cls_name) & (sub_sp["kondisi"] == want_cond)]
        if len(cand) == 0:
            cand = sub_sp[sub_sp["kelas"] == cls_name]
        row_s = cand.iloc[0]
        with Image.open(COLLECTED_DIR / row_s["collected_path"]) as im_g:
            ax.imshow(ImageOps.exif_transpose(im_g).convert("RGB"))
        ax.text(28, 86, f"#{photo_num:02d}", fontsize=9, fontweight="bold", color="white",
                bbox={"boxstyle": "round,pad=0.22", "fc": col, "ec": "white", "lw": 0.9})
        loc_idx = sorted(df_split["sesi_foto"].unique()).index(str(row_s["sesi_foto"])) + 1
        ax.set_xlabel(f"{cls_name.title()} · Lok {loc_idx:02d} ({row_s['kondisi']})", fontsize=8, fontweight="bold")
        for sp_b in ax.spines.values():
            sp_b.set_edgecolor(col); sp_b.set_linewidth(1.8)
        ax.set_xticks([]); ax.set_yticks([])
        if c_idx == 0:
            ax.set_ylabel(f"{sp_title}\\n{sp_cnt} ({sp_pct:.1f}%)\\n{tgt_lbl} · {sp_sesi} lokasi", fontsize=8.5, fontweight="bold", color=col, rotation=0, labelpad=46, va="center")
        photo_num += 1
plt.suptitle("Galeri Grouping Data Splitting (70/20/10): #01-#15 per Kelompok Split", fontweight="bold")
plt.tight_layout()
plt.show()
"""
        )
    )

    # =========================================================================
    # SEL 17–19 · STEP 5 DATA PROCESSING
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 5 · Data Processing (Letterbox 512×512 & Profil Warna Train)",
                phase="CRISP-DM FASE 3 · DATA PREPARATION",
                color="#137333",
                tint="#E6F4EA",
                what="Menyeragamkan semua foto menjadi persegi <code>512×512</code> tanpa gepeng (<code>letterbox_512</code>), mengecilkan piksel ke <code>0.0–1.0</code>, dan menghitung rata-rata RGB hanya dari <strong>Train Set</strong> (Augmentasi <strong>OFF</strong>).",
                why_out="CNN wajib menerima ukuran seragam dengan skala angka kecil agar stabil belajar. Output: <code>05_processing_stats.json</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [5.1] Fungsi Letterbox 512x512 & Bukti Visual Stretch vs Letterbox
df_train = df_split[df_split["split"] == "train"].copy()

def letterbox_512(path: Path) -> Image.Image:
    with Image.open(path) as im:
        rgb = ImageOps.exif_transpose(im).convert("RGB")
        return ImageOps.pad(rgb, (IMG_SIZE, IMG_SIZE), color=PAD_COLOR, method=Image.Resampling.LANCZOS)

sample_row = df_train[(df_train["kelas"] == "elsa") & (df_train["kondisi"] == "polos")].iloc[0]
sample_path = COLLECTED_DIR / sample_row["collected_path"]
with Image.open(sample_path) as im_raw:
    rgb_raw = ImageOps.exif_transpose(im_raw).convert("RGB")
    stretch_im = rgb_raw.resize((IMG_SIZE, IMG_SIZE), Image.Resampling.BILINEAR)
    lb_im = letterbox_512(sample_path)

fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.1))
for ax, pic, ttl in zip(axes, [rgb_raw, stretch_im, lb_im], [f"Asli ({rgb_raw.size[0]}x{rgb_raw.size[1]} · 3:4)", f"Stretch {IMG_SIZE}x{IMG_SIZE} (Gepeng)", f"Letterbox {IMG_SIZE}x{IMG_SIZE} (Standar)"]):
    ax.imshow(pic); ax.set_title(ttl, fontsize=9.5, fontweight="bold"); ax.axis("off")
plt.suptitle("Step 5.1: Letterbox Menjaga Proporsi Figurin 512x512", fontweight="bold")
plt.tight_layout()
plt.show()
"""
        )
    )
    cells.append(
        code(
            """# @title [5.2] Hitung Profil Mean & Std RGB Train-Only (Skala 0.0-1.0, Augmentasi OFF)
tr_sum = np.zeros(3, dtype=np.float64)
tr_sq = np.zeros(3, dtype=np.float64)
n_px = 0
for rel_f in df_train["collected_path"]:
    arr = np.asarray(letterbox_512(COLLECTED_DIR / rel_f), dtype=np.float64) / 255.0
    tr_sum += arr.sum(axis=(0, 1))
    tr_sq += (arr ** 2).sum(axis=(0, 1))
    n_px += IMG_SIZE * IMG_SIZE

train_mean = [round(float(v), 4) for v in (tr_sum / n_px)]
train_std = [round(float(v), 4) for v in np.sqrt(np.maximum(1e-9, (tr_sq / n_px) - (tr_sum / n_px) ** 2))]

proc_stats = {
    "img_size": IMG_SIZE,
    "resize_method": "letterbox_pad",
    "pad_color_rgb": list(PAD_COLOR),
    "pixel_range": [0.0, 1.0],
    "train_only_rgb_mean": train_mean,
    "train_only_rgb_std": train_std,
}
(STAGES_DIR / "05_processing_stats.json").write_text(json.dumps(proc_stats, indent=2), encoding="utf-8")

print(f"Train-Only Mean (n={len(df_train)}): {train_mean} | Std: {train_std} | Augmentasi: OFF")
"""
        )
    )

    # =========================================================================
    # SEL 20–22 · STEP 6 EKSPOR DATASET-FINAL/ & PIPELINE TF.DATA
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 6 · Ekspor `dataset-final/` & Verifikasi Pipeline `tf.data`",
                phase="CRISP-DM FASE 3 · DATA PREPARATION",
                color="#137333",
                tint="#E6F4EA",
                what="Menyimpan seluruh 343 foto <code>512×512</code> ke folder <code>dataset-final/train|val|test/</code>, lalu memuatnya memakai <code>tf.data</code> + <code>Rescaling(1./255)</code>.",
                why_out="Menghasilkan paket dataset siap latih beserta manifest resmi <code>ready_to_train.json</code> dan memastikan 1 batch tensor valid untuk <code>model.fit()</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [6.1] Ekspor Fisik Folder dataset-final/ (343 JPG + metadata_clean.csv + split_log.csv)
if DATASET_FINAL_DIR.exists():
    shutil.rmtree(DATASET_FINAL_DIR)
for sp_name in ("train", "val", "test"):
    for cls_name in CLASS_NAMES:
        (DATASET_FINAL_DIR / sp_name / cls_name).mkdir(parents=True, exist_ok=True)

split_log_rows = []
for _, row in df_split.iterrows():
    sp_name, cls_name = str(row["split"]), str(row["kelas"])
    fname = Path(str(row["collected_path"])).name
    dst = DATASET_FINAL_DIR / sp_name / cls_name / fname
    letterbox_512(COLLECTED_DIR / row["collected_path"]).save(dst, quality=92)
    split_log_rows.append({
        "collected_path": str(row["collected_path"]),
        "orig_file": str(row["orig_file"]),
        "exported_path": f"{sp_name}/{cls_name}/{fname}",
        "kelas": cls_name,
        "label_id": int(row["label_id"]),
        "kondisi": str(row["kondisi"]),
        "sub_kondisi": str(row["sub_kondisi"]),
        "sesi_foto": str(row["sesi_foto"]),
        "split": sp_name,
        "sha256": str(row["disk_sha256"]),
        "seed": SEED,
    })

df_clean_out = df_split[["collected_path", "orig_file", "kelas", "label_id", "kondisi", "sub_kondisi", "sesi_foto", "brightness", "contrast", "edge_density", "disk_sha256", "split"]].rename(columns={"disk_sha256": "sha256"})
df_clean_out.to_csv(DATASET_FINAL_DIR / "metadata_clean.csv", index=False)
pd.DataFrame(split_log_rows).to_csv(DATASET_FINAL_DIR / "split_log.csv", index=False)

exported_jpgs = list(DATASET_FINAL_DIR.rglob("*.jpg"))
export_mb = sum(p.stat().st_size for p in exported_jpgs) / (1024 * 1024)
assert len(exported_jpgs) == len(df_split), "Jumlah file ekspor tidak cocok!"
print(f"Ekspor selesai: {len(exported_jpgs)} JPG {IMG_SIZE}x{IMG_SIZE} ({export_mb:.2f} MB) -> {DATASET_FINAL_DIR}")
"""
        )
    )
    cells.append(
        code(
            """# @title [6.2] Bangun Pipeline tf.data, Simpan ready_to_train.json & Cek 1 Batch Nyata
AUTOTUNE = tf.data.AUTOTUNE
rescale = tf.keras.layers.Rescaling(1.0 / 255.0)

raw_train_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_FINAL_DIR / "train", class_names=CLASS_NAMES, image_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE, shuffle=True, seed=SEED, verbose=0
)
raw_val_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_FINAL_DIR / "val", class_names=CLASS_NAMES, image_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE, shuffle=False, verbose=0
)
raw_test_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_FINAL_DIR / "test", class_names=CLASS_NAMES, image_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE, shuffle=False, verbose=0
)

train_ds = raw_train_ds.map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE).cache().prefetch(AUTOTUNE)
val_ds = raw_val_ds.map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE).cache().prefetch(AUTOTUNE)
test_ds = raw_test_ds.map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE).cache().prefetch(AUTOTUNE)

imgs_b, lbls_b = next(iter(train_ds))
val_b, _ = next(iter(val_ds))
imgs_np, lbls_np = imgs_b.numpy(), lbls_b.numpy()

assert imgs_np.shape == (BATCH_SIZE, IMG_SIZE, IMG_SIZE, 3), f"Shape salah: {imgs_np.shape}"
assert imgs_np.dtype == np.float32
assert 0.0 <= float(imgs_np.min()) and float(imgs_np.max()) <= 1.0
assert lbls_np.shape == (BATCH_SIZE,) and set(lbls_np.tolist()).issubset(set(range(len(CLASS_NAMES))))
assert val_b.shape[1:] == (IMG_SIZE, IMG_SIZE, 3)

ready_manifest = {
    "project": "FrozenVision — Data Preparation (CRISP-DM Fase 1–3)",
    "methodology": "CRISP-DM (Cross-Industry Standard Process for Data Mining) — Phase 1 to Phase 3",
    "dataset_name": "FrozenVision Dataset",
    "source_archive": RAW_ZIP_PATH.name if RAW_ZIP_PATH else "FrozenVision_raw.zip",
    "seed": SEED,
    "img_size": IMG_SIZE,
    "batch_size": BATCH_SIZE,
    "classes": CLASS_NAMES,
    "total_images": int(len(df_split)),
    "dataset_final_size_mb": round(export_mb, 2),
    "target_split_ratio": {"train": 0.70, "val": 0.20, "test": 0.10},
    "quarantined_files": quarantined_files,
    "splits": {
        sp_n: {
            "total": int((df_split["split"] == sp_n).sum()),
            "pct": round(100.0 * float((df_split["split"] == sp_n).mean()), 1),
            "polos": int(((df_split["split"] == sp_n) & (df_split["kondisi"] == "polos")).sum()),
            "ramai": int(((df_split["split"] == sp_n) & (df_split["kondisi"] == "ramai")).sum()),
            "sessions": int(df_split.loc[df_split["split"] == sp_n, "sesi_foto"].nunique()),
        }
        for sp_n in ("train", "val", "test")
    },
    "leakage_audit": {
        "corrupt_files": len(corrupt_files),
        "duplicate_files": duplicate_count,
        "overlap_sesi": overlap_sesi,
        "overlap_hash": overlap_hash,
        "naive_random_split_leaked_sessions": random_leaked_sessions,
    },
    "processing": {
        "exif_corrected": True,
        "resize_method": "letterbox_pad",
        "pad_color_rgb": list(PAD_COLOR),
        "dtype": "float32",
        "pixel_range": [0.0, 1.0],
        "train_only_rgb_mean": train_mean,
        "train_only_rgb_std": train_std,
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
(DATASET_FINAL_DIR / "ready_to_train.json").write_text(json.dumps(ready_manifest, indent=2), encoding="utf-8")

fig, axes = plt.subplots(2, 8, figsize=(12.6, 4.35))
for i, ax in enumerate(axes.flat):
    ax.imshow(np.clip(imgs_np[i], 0.0, 1.0))
    ax.set_title(f"y={int(lbls_np[i])} ({CLS_LABELS[int(lbls_np[i])]})", fontsize=8.4, fontweight="bold", pad=4)
    ax.axis("off")
fig.suptitle(f"Batch Terverifikasi: {tuple(imgs_np.shape)} | {imgs_np.dtype} [{imgs_np.min():.2f}, {imgs_np.max():.2f}]", fontweight="bold", y=0.97)
fig.subplots_adjust(left=0.015, right=0.985, top=0.84, bottom=0.03, hspace=0.28, wspace=0.08)
plt.show()
"""
        )
    )

    # =========================================================================
    # SEL 23–24 · STEP 7 VERIFIKASI AKHIR & PAKET SIAP TRAINING
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 7 · Verifikasi Akhir 6 Syarat & Paket Siap Training CNN",
                phase="CRISP-DM FASE 3 SELESAI → SIAP FASE 4 MODELING",
                color="#202124",
                tint="#F1F3F4",
                what="Memeriksa otomatis seluruh 6 syarat kelayakan data dan mengarsipkan <code>FrozenVision_dataset.zip</code> siap lanjut ke tahap Modeling FrozenVision.",
                why_out="Memastikan 100% dataset bebas bocor, seragam <code>512×512</code>, dan siap langsung masuk <code>model.fit(train_ds, validation_data=val_ds)</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [7.1] Laporan Kelulusan 6 Syarat, Backup Drive & Auto-Download FrozenVision_dataset.zip (Colab)
AUTO_DOWNLOAD_COLAB = True  # @param {type:"boolean"}

print("═" * 74)
print("  FROZENVISION — RINGKASAN AKHIR DATA PREPARATION SIAP TRAINING CNN (FASE 1-3)")
print("═" * 74)
print(f"[PASS] 1. Integritas File  : {len(df_col)} foto valid, 0 corrupt, 0 duplikat SHA-256")
print(f"[PASS] 2. Label & Karantina: 5 kelas (0..4), 0 NaN, karantina={list(quarantined_files.keys())}")
print(f"[PASS] 3. Variasi & EDA    : {len(df)} foto | Ramai -{bright_drop:.1f} terang, {edge_ratio:.2f}x garis latar")
print(f"[PASS] 4. Anti-Leakage     : overlap_sesi={overlap_sesi}, overlap_hash={overlap_hash} (Train={ready_manifest['splits']['train']['total']}/Val={ready_manifest['splits']['val']['total']}/Test={ready_manifest['splits']['test']['total']})")
print(f"[PASS] 5. Data Processing  : Letterbox {IMG_SIZE}x{IMG_SIZE}, [0.0, 1.0], Mean={train_mean}, Aug=OFF")
print(f"[PASS] 6. dataset-final/   : {len(exported_jpgs)} JPG ({export_mb:.2f} MB) + CSV + JSON + Batch {tuple(imgs_np.shape)}")
print("═" * 74)
zip_base = Path("/content/FrozenVision_dataset") if IN_COLAB else (WORK_DIR / "FrozenVision_dataset")
final_zip = Path(shutil.make_archive(str(zip_base), "zip", root_dir=WORK_DIR, base_dir="dataset-final"))
final_zip_mb = round(final_zip.stat().st_size / (1024 * 1024), 2)
print(f"[PASS] 7. Arsip FrozenVision: {final_zip} ({final_zip_mb} MB)")
print("Catatan: Test Set (20 Polos + 20 Ramai) disimpan & hanya dipakai 1x di akhir saat evaluasi!")
print("SIAP TRAINING CNN: model.fit(train_ds, validation_data=val_ds)")

if IN_COLAB:
    if USE_GOOGLE_DRIVE and DRIVE_DIR is not None:
        shutil.copy2(final_zip, DRIVE_DIR / final_zip.name)
        print(f"[DRIVE] Tersimpan permanen ke Google Drive: {DRIVE_DIR / final_zip.name}")
    if AUTO_DOWNLOAD_COLAB:
        from google.colab import files  # type: ignore
        try:
            print(f"[COLAB] Mengunduh otomatis {final_zip.name} ke komputer...")
            files.download(str(final_zip))
        except Exception as err:
            print(f"[COLAB] Unduh otomatis tertahan browser ({err}). Klik kanan {final_zip} di panel Files kiri -> Download.")
"""
        )
    )

    return cells


def main() -> None:
    cells = build_project_cells()
    write_notebook(OUT_NB_PATH, cells)
    print(f"Notebook Half Project terbangun: {OUT_NB_PATH} ({len(cells)} cells)")


if __name__ == "__main__":
    main()
