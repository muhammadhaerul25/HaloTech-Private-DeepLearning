"""Build clean, production-style CRISP-DM Half Project notebook (`half-code-project.ipynb`).

NO # TODO, NO hints, NO quizzes — pure step-by-step real-world project code:
- CRISP-DM Phase 1: Business Understanding (Project Charter & Success Criteria)
- CRISP-DM Phase 2: Data Understanding (Raw Zip Audit, Collection, Annotation, EDA)
- CRISP-DM Phase 3: Data Preparation (Anti-Leakage Split, Train-Only EDA, Letterbox Processing,
  Train-Only Augmentation, Physical Export `dataset-final/` + `tf.data` Batch Verification)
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


def build_project_cells() -> list:
    cells = []

    # =========================================================================
    # TITLE & CRISP-DM OVERVIEW
    # =========================================================================
    cells.append(
        md(
            """# Half Project — Klasifikasi Karakter Frozen (Metodologi CRISP-DM · Fase 1–3)

Notebook ini merupakan **implementasi kode proyek nyata (*end-to-end*)** untuk setengah pertama proyek **Klasifikasi 5 Karakter Disney Frozen** (*Anna, Christoph, Elsa, Olaf, Sven*) menggunakan **Dataset Frozen Final (`Frozen final -20261209T045057Z-1-001.zip`)** dengan standar metodologi **CRISP-DM (*Cross-Industry Standard Process for Data Mining*)**.

### Peta Eksekusi Notebook (CRISP-DM Fase 1 s.d. Fase 3)
| Fase CRISP-DM | Cakupan Tahap di Notebook Ini | Output Utama |
|---|---|---|
| **Fase 1 · Business Understanding** | Rumusan masalah, tujuan proyek, kriteria keberhasilan, risiko & mitigasi | `PROJECT_CHARTER` resmi |
| **Fase 2 · Data Understanding** | Inspeksi arsip mentah `.zip`, audit file & `SHA-256`, Annotation (`0..4` + karantina `IMG_7030.HEIC`), EDA deskriptif | `metadata_clean.csv` & profil dataset |
| **Fase 3 · Data Preparation** | *Stratified Group Split* anti-leakage, *Train-only EDA*, *Letterbox 224×224* & normalisasi, *Train-only Augmentation*, ekspor fisik **`dataset-final/`** & verifikasi batch **`tf.data`** | Folder **`dataset-final/`** (`train/val/test/`, `split_log.csv`, `ready_to_train.json`) siap `model.fit()` |

> **Ekspektasi 3 Artefak Half Project:**
> 1. **`dataset-final/`** — Folder dataset terstruktur siap latih (*Ready to Train*).
> 2. **`half-guideline-project.pdf`** — Dokumen slide panduan proyek langkah demi langkah berbasis CRISP-DM.
> 3. **`half-code-project.ipynb`** — Notebook eksekusi proyek penuh ini (siap dijalankan langsung *Run All*).
"""
        )
    )

    # =========================================================================
    # PHASE 0: ENVIRONMENT & CONFIGURATION
    # =========================================================================
    cells.append(
        md(
            """---
## 0. Setup Lingkungan & Konfigurasi Proyek
Mengimpor pustaka standar, mengunci `SEED = 42` agar seluruh hasil 100% *reproducible*, serta mendeteksi otomatis lokasi arsip mentah `Frozen final -20261209T045057Z-1-001.zip`, folder bersih `data/frozen_v1/`, dan direktori ekspor **`dataset-final/`**.
"""
        )
    )
    cells.append(
        code(
            """
import hashlib
import json
import os
import random
import shutil
import zipfile
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from PIL import Image, ImageFilter, ImageOps

# Kunci seed di seluruh lapisan (Python, NumPy, TensorFlow) untuk reproducibility 100%
SEED = 42
random.seed(SEED)
np.random.seed(SEED)
tf.random.set_seed(SEED)

# Deteksi lingkungan Colab vs Lokal
try:
    import google.colab  # type: ignore
    IN_COLAB = True
except ImportError:
    IN_COLAB = False

print("Lingkungan       :", "Google Colab" if IN_COLAB else "Lokal")
print("Versi NumPy      :", np.__version__)
print("Versi Pandas     :", pd.__version__)
print("Versi TensorFlow :", tf.__version__)
print("Seed terkunci    :", SEED)
"""
        )
    )

    cells.append(
        code(
            """
# Konfigurasi baku proyek (dinamis — tidak meng-hardcode jumlah foto)
IMG_SIZE = 224
BATCH_SIZE = 16
PAD_COLOR = (215, 215, 215)
CLASS_NAMES = ["anna", "christoph", "elsa", "olaf", "sven"]  # Urut alfabetis baku Keras
CLS_LABELS = [c.title() for c in CLASS_NAMES]
CLS_TO_ID = {c: i for i, c in enumerate(CLASS_NAMES)}

# Deteksi otomatis root proyek & folder kursus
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
RAW_ZIP_CANDIDATES = [
    REPO_ROOT / "Frozen final -20261209T045057Z-1-001.zip",
    COURSE_DIR / "data" / "Frozen final -20261209T045057Z-1-001.zip",
    CWD / "Frozen final -20261209T045057Z-1-001.zip",
]
RAW_ZIP_PATH = next((p for p in RAW_ZIP_CANDIDATES if p.exists()), None)
DATA_DIR = COURSE_DIR / "data" / "frozen_v1"

# Direktori output resmi artefak Half Project: dataset-final/
HALF_PROJECT_DIR = COURSE_DIR / "materials" / "Half-Project"
DATASET_FINAL_DIR = HALF_PROJECT_DIR / "dataset-final" if HALF_PROJECT_DIR.exists() else (CWD / "dataset-final")
RESULTS_DIR = COURSE_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

print("Arsip Mentah (.zip):", RAW_ZIP_PATH if RAW_ZIP_PATH else "Tidak ditemukan (memakai data/frozen_v1/)")
print("Dataset Bersih     :", DATA_DIR)
print("Output dataset-final:", DATASET_FINAL_DIR)
"""
        )
    )

    # =========================================================================
    # PHASE 1 CRISP-DM: BUSINESS UNDERSTANDING
    # =========================================================================
    cells.append(
        md(
            """---
## Fase 1 CRISP-DM: Business Understanding

Sebelum menyentuh piksel gambar, proyek Deep Learning harus memiliki definisi masalah, tujuan terukur, batasan, dan standar kualitas yang jelas:

- **Rumusan Masalah:** Membangun sistem *Multi-Class Image Classification* untuk mengenali **5 karakter figurin Disney Frozen** (`Anna, Christoph, Elsa, Olaf, Sven`) dari foto kamera pribadi pada dua kondisi nyata: latar belakang **Polos** (*controlled*) dan latar belakang **Ramai** (*real-world clutter*).
- **Ruang Lingkup Half Project (CRISP-DM Fase 1–3):** Menyiapkan fondasi data yang bersih, teranotasi rapi, bebas *Data Leakage*, terukur secara EDA, terstandarisasi (*Letterbox `224×224`*), dan mengalir lewat pipeline **`tf.data`** hingga terbentuk artefak fisik **`dataset-final/`** siap langsung dilatih di Fase 4 (*Modeling*).
- **Kriteria Keberhasilan Fase 1–3 (*Ready-to-Train Gates*):**
  1. `0` file gambar rusak (*corrupt*) dan `0` file duplikat persis (`SHA-256`).
  2. `0` kebocoran sesi pemotretan (`overlap_sesi == 0`) & `0` kebocoran hash (`overlap_hash == 0`) lintas `train / val / test`.
  3. Seluruh 5 karakter + kondisi `polos` & `ramai` terwakili di setiap split.
  4. Statistik normalisasi & *Data Augmentation* murni berasal/diterapkan pada **`Train Set`** saja (`0%` augmentasi pada `Val / Test`).
  5. Batch `tf.data` terverifikasi `shape=(16, 224, 224, 3)`, `dtype=float32`, rentang `[0.0, 1.0]`.
"""
        )
    )
    cells.append(
        code(
            """
PROJECT_CHARTER = {
    "project_name": "Klasifikasi Karakter Disney Frozen (Half Project)",
    "methodology": "CRISP-DM (Phase 1: Business Understanding -> Phase 2: Data Understanding -> Phase 3: Data Preparation)",
    "task_type": "Multi-Class Image Classification (5 Classes)",
    "classes": CLASS_NAMES,
    "conditions": ["polos", "ramai"],
    "source_archive": "Frozen final -20261209T045057Z-1-001.zip",
    "target_artifacts": [
        "dataset-final/ (train|val|test/<kelas>/ + metadata_clean.csv + split_log.csv + ready_to_train.json)",
        "half-guideline-project.pdf",
        "half-code-project.ipynb",
    ],
    "downstream_metrics_phase4_5": ["Macro F1-Score", "Per-Class Precision & Recall", "Polos vs Ramai Accuracy Gap"],
    "seed": SEED,
}
print(json.dumps(PROJECT_CHARTER, indent=2, ensure_ascii=False))
"""
        )
    )

    # =========================================================================
    # PHASE 2 CRISP-DM: DATA UNDERSTANDING
    # =========================================================================
    cells.append(
        md(
            """---
## Fase 2 CRISP-DM: Data Understanding

Fase ini membedah data mentah secara menyeluruh melalui 3 tahap berurutan:
1. **2.1 Data Collection & Ingestion:** Menginspeksi arsip mentah `Frozen final -20261209T045057Z-1-001.zip`, mengecek format kamera (`.HEIC → .JPG`), koreksi `EXIF`, integritas baca, & sidik jari `SHA-256`.
2. **2.2 Data Annotation & Label Audit:** Memetakan kelas ke `label_id (0..4)`, mengaudit kolom `kondisi` & `sesi_foto`, serta memverifikasi karantina foto tanpa objek (`IMG_7030.HEIC`).
3. **2.3 Exploratory Data Analysis (EDA Deskriptif):** Memetakan keseimbangan 5 karakter, proporsi Polos vs Ramai, dan 13 sesi pemotretan.
"""
        )
    )

    cells.append(
        md(
            """### 2.1 Data Collection & Audit Arsip Mentah (`Frozen final -20261209T045057Z-1-001.zip`)
Kita periksa isi arsip `.zip` sumber secara langsung, lalu mengaudit seluruh file hasil konversi bersih (`.HEIC → .JPG` berkoreksi EXIF) untuk memastikan **0 file korup** dan **0 duplikat `SHA-256`**.
"""
        )
    )
    cells.append(
        code(
            """
# 1) Inspeksi arsip mentah Frozen Final (.zip) jika tersedia di workspace
raw_zip_info = {"archive_found": False}
if RAW_ZIP_PATH and RAW_ZIP_PATH.exists():
    with zipfile.ZipFile(RAW_ZIP_PATH, "r") as zf:
        heic_members = [m for m in zf.namelist() if m.lower().endswith(".heic") and not m.startswith("__MACOSX")]
        raw_zip_info = {
            "archive_found": True,
            "archive_name": RAW_ZIP_PATH.name,
            "archive_size_mb": round(RAW_ZIP_PATH.stat().st_size / (1024 * 1024), 2),
            "raw_heic_count": len(heic_members),
            "sample_members": heic_members[:5],
            "contains_quarantined_IMG_7030": any("IMG_7030" in m for m in heic_members),
        }
    print(f"Arsip Mentah  : {raw_zip_info['archive_name']} ({raw_zip_info['archive_size_mb']} MB)")
    print(f"Total .HEIC   : {raw_zip_info['raw_heic_count']} file (termasuk IMG_7030.HEIC={raw_zip_info['contains_quarantined_IMG_7030']})")
else:
    print("Info: Arsip .zip mentah tidak di-mount; langsung membaca hasil konversi bersih data/frozen_v1/.")

# 2) Audit menyeluruh seluruh file gambar bersih pada DATA_DIR
df = pd.read_csv(DATA_DIR / "metadata.csv")
summary_path = DATA_DIR / "dataset_summary.json"
ds_summary = json.loads(summary_path.read_text(encoding="utf-8")) if summary_path.exists() else {}

def hitung_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

corrupt_files, disk_hashes, resolutions = [], [], set()
total_bytes = 0
for rel_f in df["file"]:
    p = DATA_DIR / rel_f
    total_bytes += p.stat().st_size
    disk_hashes.append(hitung_sha256(p))
    try:
        with Image.open(p) as im:
            im.verify()
        with Image.open(p) as im2:
            resolutions.add(f"{im2.size[0]}x{im2.size[1]}")
    except Exception:
        corrupt_files.append(rel_f)

df["disk_sha256"] = disk_hashes
duplicate_count = len(disk_hashes) - len(set(disk_hashes))

print(f"Total Foto Valid : {len(df)} file ({total_bytes / (1024*1024):.2f} MB)")
print(f"Resolusi Bersih  : {sorted(resolutions)} (EXIF terkoreksi)")
print(f"File Corrupt     : {len(corrupt_files)}")
print(f"Duplikat SHA-256 : {duplicate_count} (hash unik: {len(set(disk_hashes))})")
assert len(corrupt_files) == 0, f"Ditemukan file rusak: {corrupt_files}"
assert duplicate_count == 0, "Ditemukan foto duplikat identik!"
"""
        )
    )

    cells.append(
        md(
            """### Visualisasi Galeri Hasil Collection (5 Karakter Frozen)
Menampilkan 1 sampel foto bersih per kelas untuk memverifikasi orientasi tegak (EXIF terkoreksi) dan ketepatan visual tiap folder kelas.
"""
        )
    )
    cells.append(
        code(
            """
fig, axes = plt.subplots(1, len(CLASS_NAMES), figsize=(12.0, 2.7))
for ax, cls, lbl in zip(axes, CLASS_NAMES, CLS_LABELS):
    sub = df[(df["kelas"] == cls) & (df["kondisi"] == "polos")]
    row = sub.iloc[len(sub) // 2] if len(sub) else df[df["kelas"] == cls].iloc[0]
    with Image.open(DATA_DIR / row["file"]) as im:
        ax.imshow(ImageOps.exif_transpose(im).convert("RGB"))
    cnt_tot = int((df["kelas"] == cls).sum())
    ax.set_title(f"{lbl} (id={CLS_TO_ID[cls]})\\n{cnt_tot} foto", fontsize=9.5, fontweight="bold")
    ax.axis("off")
plt.suptitle(f"Fase 2.1 Collection — {len(df)} Foto Valid Dataset Frozen Final (0 Corrupt · 0 Duplikat)", fontweight="bold")
plt.tight_layout()
plt.show()
"""
        )
    )

    cells.append(
        md(
            """### 2.2 Data Annotation & Audit Kualitas Label (*Label Hygiene*)
Setiap foto dipetakan ke integer baku **`label_id (0..4)`** secara alfabetis (menyamai urutan otomatis Keras `image_dataset_from_directory`), diaudit agar tidak ada label kosong/typo, dan catatan **karantina `IMG_7030.HEIC`** (foto tembok kosong tanpa figurin) didokumentasikan secara eksplisit.
"""
        )
    )
    cells.append(
        code(
            """
# Standarisasi label integer baku (0..4) dan validasi kolom wajib
df["label_id"] = df["kelas"].map(CLS_TO_ID)
required_cols = ["file", "orig_file", "kelas", "label_id", "kondisi", "sub_kondisi", "sesi_foto", "disk_sha256"]
missing_vals = df[required_cols].isna().sum()
assert int(missing_vals.sum()) == 0, f"Ada nilai kosong pada metadata: {missing_vals.to_dict()}"
assert set(df["label_id"].unique()) == set(range(len(CLASS_NAMES)))

quarantined_files = ds_summary.get("excluded_files", {"IMG_7030.HEIC": "Foto dinding kosong tanpa karakter figurin"})
print("Mapping Baku kelas -> label_id :", CLS_TO_ID)
print("File Mentah Dikarantina        :", quarantined_files)
print("\\nTabel Distribusi Kelas x Kondisi:")
ct_ann = pd.crosstab(df["kelas"], df["kondisi"], margins=True)
display(ct_ann)
"""
        )
    )

    cells.append(
        md(
            """### 2.3 Exploratory Data Analysis (EDA Deskriptif Awal)
Melihat sebaran 13 `sesi_foto`, keseimbangan kelas (`65–76` foto per tokoh — sangat seimbang!), dan proporsi latar **Polos (71.1%) vs Ramai (28.9%)**.
"""
        )
    )
    cells.append(
        code(
            """
sesi_summary = (
    df.groupby(["sesi_foto", "kondisi"])
    .agg(jumlah_foto=("file", "count"), jumlah_kelas=("kelas", "nunique"))
    .reset_index()
    .sort_values("sesi_foto")
)
print(f"Total Sesi Pemotretan: {len(sesi_summary)} sesi")
display(sesi_summary)
"""
        )
    )

    # =========================================================================
    # PHASE 3 CRISP-DM: DATA PREPARATION (DATASET FINAL: READY TO TRAIN)
    # =========================================================================
    cells.append(
        md(
            """---
## Fase 3 CRISP-DM: Data Preparation (*Dataset Final: Ready to Train*)

Agar eksperimen bebas **Data Leakage**, urutan kerja di Fase 3 bersifat **mutlak**:
1. **3.1 Data Splitting DULU** (*Stratified Group Split* berbasis `sesi_foto`, `SEED=42`) &rarr; **Test Vault langsung dikunci**.
2. **3.2 Train-Only Data Analytics (EDA Mendalam)** &rarr; menganalisis Brightness, Contrast, & Canny Edge khusus `Train Set`.
3. **3.3 Data Processing** &rarr; *Letterbox Padding `224×224`*, skala `float32 [0, 1]`, & hitung RGB `mean/std` **dari Train Set saja**.
4. **3.4 Data Augmentation** &rarr; 5 transformasi aman khusus `Train Set` (`0%` di `Val / Test`).
5. **3.5 Ekspor Fisik `dataset-final/` & Verifikasi `tf.data`** &rarr; folder `train|val|test/`, CSV, JSON manifest, & uji 1 batch siap `model.fit()`.
"""
        )
    )

    cells.append(
        md(
            """### 3.1 Data Splitting Anti-Leakage (*Stratified Group Split* vs *Naive Random Split*)
Satu sesi pemotretan memiliki pencahayaan, sudut meja, dan latar rak yang hampir identik. Oleh karena itu, seluruh foto dalam 1 `sesi_foto` dikunci masuk ke **1 wadah saja** (`train`, `val`, atau `test`) sambil menjaga keseimbangan 5 karakter dan kondisi Polos/Ramai.
"""
        )
    )
    cells.append(
        code(
            """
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
    for _ in range(1500):
        sp_p, sp_r = list(sesi_p), list(sesi_r)
        rng.shuffle(sp_p); rng.shuffle(sp_r)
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

# Audit keras: 0 overlap sesi_foto & 0 overlap SHA-256
s_tr = set(df_split.loc[df_split["split"] == "train", "sesi_foto"])
s_va = set(df_split.loc[df_split["split"] == "val", "sesi_foto"])
s_te = set(df_split.loc[df_split["split"] == "test", "sesi_foto"])
overlap_sesi = len((s_tr & s_va) | (s_tr & s_te) | (s_va & s_te))

h_tr = set(df_split.loc[df_split["split"] == "train", "disk_sha256"])
h_va = set(df_split.loc[df_split["split"] == "val", "disk_sha256"])
h_te = set(df_split.loc[df_split["split"] == "test", "disk_sha256"])
overlap_hash = len((h_tr & h_va) | (h_tr & h_te) | (h_va & h_te))

# Simulasi pembanding Naive Random Split (untuk bukti bahaya Data Leakage)
rng_cmp = np.random.default_rng(SEED)
idx_r = np.arange(len(df)); rng_cmp.shuffle(idx_r)
n_tr_r, n_va_r = int(round(0.62 * len(df))), int(round(0.20 * len(df)))
sp_r = np.empty(len(df), dtype=object)
sp_r[idx_r[:n_tr_r]], sp_r[idx_r[n_tr_r:n_tr_r + n_va_r]], sp_r[idx_r[n_tr_r + n_va_r:]] = "train", "val", "test"
rs_tr, rs_va, rs_te = set(df.loc[sp_r == "train", "sesi_foto"]), set(df.loc[sp_r == "val", "sesi_foto"]), set(df.loc[sp_r == "test", "sesi_foto"])
random_leaked_sessions = len((rs_tr & rs_va) | (rs_tr & rs_te) | (rs_va & rs_te))

print(f"Stratified Group Split -> Overlap Sesi: {overlap_sesi} | Overlap Hash: {overlap_hash}")
print(f"Naive Random Split     -> {random_leaked_sessions}/{df['sesi_foto'].nunique()} sesi BOCOR ({100.0*random_leaked_sessions/df['sesi_foto'].nunique():.1f}%)!")
assert overlap_sesi == 0 and overlap_hash == 0, "Terdeteksi Data Leakage!"

display(pd.crosstab(df_split["split"], [df_split["kelas"], df_split["kondisi"]], margins=True))
"""
        )
    )

    cells.append(
        md(
            """### 3.2 Train-Only Data Analytics (EDA Mendalam Polos vs Ramai)
Karena `Test Vault` sudah dikunci di langkah 3.1, seluruh analisis mendalam untuk merancang strategi *Processing* dan *Augmentation* dilakukan **eksklusif pada `Train Set` (`df_train`)**.
"""
        )
    )
    cells.append(
        code(
            """
df_train = df_split[df_split["split"] == "train"].copy()
eda_train = df_train.groupby("kondisi")[["brightness", "contrast", "edge_density"]].agg(["count", "mean", "std"])
display(eda_train.round(4))

pol_tr = df_train[df_train["kondisi"] == "polos"]
ram_tr = df_train[df_train["kondisi"] == "ramai"]
bright_drop = float(pol_tr["brightness"].mean() - ram_tr["brightness"].mean())
edge_ratio = float(ram_tr["edge_density"].mean() / max(1e-6, pol_tr["edge_density"].mean()))
print(f"Temuan EDA Train Set (n={len(df_train)}): Ramai lebih gelap -{bright_drop:.1f} poin brightness & {edge_ratio:.2f}x lebih padat garis tepi!")

# Plot 3 Boxplot EDA khusus Train Set
fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.5))
for ax, col, ttl in zip(axes, ["brightness", "contrast", "edge_density"], ["Brightness (0–255)", "Contrast (Std Piksel)", "Canny Edge Density"]):
    bp = ax.boxplot([pol_tr[col], ram_tr[col]], tick_labels=[f"Polos\\n(n={len(pol_tr)})", f"Ramai\\n(n={len(ram_tr)})"], patch_artist=True, widths=0.45)
    bp["boxes"][0].set_facecolor("#D2E3FC"); bp["boxes"][1].set_facecolor("#FAD2CF")
    ax.set_title(ttl, fontweight="bold"); ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
plt.suptitle(f"Fase 3.2 Train-Only EDA (n={len(df_train)} Foto): Karakteristik Visual Polos vs Ramai", fontweight="bold")
plt.tight_layout()
plt.show()
"""
        )
    )

    cells.append(
        md(
            """### 3.3 Data Processing (*Letterbox `224×224`*, Normalisasi `[0, 1]`, & *Train-Only RGB Stats*)
Foto kamera HP berbentuk *portrait* `3:4` (`567×768`). Kita menggunakan **`ImageOps.pad`** (*Letterbox Padding* dengan warna netral `(215, 215, 215)`) agar proporsi figurin Frozen 100% utuh (tidak gepeng seperti *Stretch*), mengonversi piksel ke `float32 [0.0, 1.0]`, dan menghitung RGB `mean / std` **hanya dari Train Set**.
"""
        )
    )
    cells.append(
        code(
            """
def letterbox_224(path: Path) -> Image.Image:
    with Image.open(path) as im:
        rgb = ImageOps.exif_transpose(im).convert("RGB")
        return ImageOps.pad(rgb, (IMG_SIZE, IMG_SIZE), color=PAD_COLOR, method=Image.Resampling.LANCZOS)

# Hitung RGB Mean & Std eksklusif dari seluruh foto Train Set (skala [0.0, 1.0])
tr_sum = np.zeros(3, dtype=np.float64)
tr_sq = np.zeros(3, dtype=np.float64)
n_px = 0
for rel_f in df_train["file"]:
    arr = np.asarray(letterbox_224(DATA_DIR / rel_f), dtype=np.float64) / 255.0
    tr_sum += arr.sum(axis=(0, 1))
    tr_sq += (arr ** 2).sum(axis=(0, 1))
    n_px += IMG_SIZE * IMG_SIZE

train_mean = [round(float(v), 4) for v in (tr_sum / n_px)]
train_std = [round(float(v), 4) for v in np.sqrt(np.maximum(1e-9, (tr_sq / n_px) - (tr_sum / n_px) ** 2))]
print(f"Train-Only RGB Mean (n={len(df_train)}): {train_mean}")
print(f"Train-Only RGB Std  (n={len(df_train)}): {train_std}")

# Perbandingan visual nyata: Asli 3:4 vs Stretch 224x224 vs Letterbox 224x224
sample_row = df_train[(df_train["kelas"] == "elsa") & (df_train["kondisi"] == "polos")].iloc[0]
sample_path = DATA_DIR / sample_row["file"]
with Image.open(sample_path) as im_raw:
    rgb_raw = ImageOps.exif_transpose(im_raw).convert("RGB")
    stretch_im = rgb_raw.resize((IMG_SIZE, IMG_SIZE), Image.Resampling.BILINEAR)
    lb_im = letterbox_224(sample_path)

fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.1))
for ax, pic, ttl in zip(axes, [rgb_raw, stretch_im, lb_im], ["Asli (567x768 · 3:4)", "Stretch 224x224 (Gepeng)", "Letterbox 224x224 (Standar Proyek)"]):
    ax.imshow(pic); ax.set_title(ttl, fontsize=9.5, fontweight="bold"); ax.axis("off")
plt.suptitle("Fase 3.3 Data Processing: Bukti Visual Stretch vs Letterbox Padding", fontweight="bold")
plt.tight_layout()
plt.show()
"""
        )
    )

    cells.append(
        md(
            """### 3.4 Data Augmentation (Khusus Train Set — 0% pada Validation & Test)
Menindaklanjuti temuan EDA bahwa latar Ramai lebih gelap (`-53` brightness) & kontras lebih tajam, kita memasang **5 layer augmentasi aman** pada `keras.Sequential` (tanpa *Flip Vertikal* atau distorsi warna ekstrem agar identitas gaun Elsa/Anna tetap terjaga) dan memverifikasi bahwa saat **`training=False`** (Val/Test) output 100% identik dengan input.
"""
        )
    )
    cells.append(
        code(
            """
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

# Bukti matematis: saat training=False (Val & Test), tidak ada 1 piksel pun yang berubah
x_demo = tf.convert_to_tensor(np.asarray(lb_im, dtype=np.float32)[None, ...])
out_eval = data_augmentation(x_demo, training=False)
max_diff_eval = float(tf.reduce_max(tf.abs(out_eval - x_demo)))
assert max_diff_eval == 0.0, f"Val/Test tidak boleh berubah! max_diff={max_diff_eval}"
print(f"Verifikasi Val/Test (training=False): max_diff = {max_diff_eval} (0% augmentasi!)")

# Plot 1 foto asli + 5 variasi augmentasi Train Set
fig, axes = plt.subplots(1, 6, figsize=(12.2, 2.4))
axes[0].imshow(np.clip(x_demo[0].numpy() / 255.0, 0.0, 1.0))
axes[0].set_title("Asli Letterbox", fontsize=9, fontweight="bold"); axes[0].axis("off")
for i in range(1, 6):
    aug_v = data_augmentation(x_demo, training=True)[0].numpy()
    axes[i].imshow(np.clip(aug_v / 255.0, 0.0, 1.0))
    axes[i].set_title(f"Train Aug #{i}", fontsize=9); axes[i].axis("off")
plt.suptitle("Fase 3.4 Data Augmentation Aman (Khusus Train Set)", fontweight="bold")
plt.tight_layout()
plt.show()
"""
        )
    )

    cells.append(
        md(
            """### 3.5 Ekspor Fisik **`dataset-final/`** & Verifikasi Pipeline **`tf.data`** (*Ready to Train*)
Tahap penutup CRISP-DM Fase 3:
1. Mengekspor seluruh `343` foto Letterbox `224×224` ke folder fisik **`dataset-final/train|val|test/<kelas>/`**.
2. Menulis **`dataset-final/metadata_clean.csv`**, **`dataset-final/split_log.csv`**, dan manifest kontrak **`dataset-final/ready_to_train.json`**.
3. Memuat kembali `dataset-final/` menggunakan **`tf.data`** (`image_dataset_from_directory` + Train-only augmentation + `Rescaling(1./255)` + `cache()` + `prefetch(AUTOTUNE)`), memverifikasi 1 batch nyata, dan mencetak **6 CRISP-DM Ready-to-Train Quality Gates**!
"""
        )
    )
    cells.append(
        code(
            """
# 1) Ekspor fisik folder dataset-final/ (clean rebuild setiap eksekusi)
if DATASET_FINAL_DIR.exists():
    shutil.rmtree(DATASET_FINAL_DIR)
for sp_name in ("train", "val", "test"):
    for cls_name in CLASS_NAMES:
        (DATASET_FINAL_DIR / sp_name / cls_name).mkdir(parents=True, exist_ok=True)

split_log_rows = []
for _, row in df_split.iterrows():
    sp_name = str(row["split"])
    cls_name = str(row["kelas"])
    fname = Path(str(row["file"])).name
    dst = DATASET_FINAL_DIR / sp_name / cls_name / fname
    letterbox_224(DATA_DIR / row["file"]).save(dst, quality=92)
    split_log_rows.append({
        "file": str(row["file"]),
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

df_clean_out = df_split[["file", "orig_file", "kelas", "label_id", "kondisi", "sub_kondisi", "sesi_foto", "brightness", "contrast", "edge_density", "disk_sha256", "split"]].rename(columns={"disk_sha256": "sha256"})
df_clean_out.to_csv(DATASET_FINAL_DIR / "metadata_clean.csv", index=False)
pd.DataFrame(split_log_rows).to_csv(DATASET_FINAL_DIR / "split_log.csv", index=False)

exported_jpgs = list(DATASET_FINAL_DIR.rglob("*.jpg"))
export_mb = sum(p.stat().st_size for p in exported_jpgs) / (1024 * 1024)
assert len(exported_jpgs) == len(df_split), "Jumlah file ekspor tidak cocok!"
print(f"Ekspor fisik selesai: {len(exported_jpgs)} foto Letterbox 224x224 ({export_mb:.2f} MB) -> {DATASET_FINAL_DIR}")
"""
        )
    )

    cells.append(
        code(
            """
# 2) Muat kembali dataset-final/ ke pipeline tf.data & verifikasi 1 batch siap model.fit()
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

train_ds = (
    raw_train_ds.map(lambda x, y: (data_augmentation(x, training=True), y), num_parallel_calls=AUTOTUNE)
    .map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE)
    .prefetch(AUTOTUNE)
)
val_ds = raw_val_ds.map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE).cache().prefetch(AUTOTUNE)
test_ds = raw_test_ds.map(lambda x, y: (rescale(x), y), num_parallel_calls=AUTOTUNE).cache().prefetch(AUTOTUNE)

# Tarik 1 batch nyata & jalankan seluruh assert Ready-to-Train
imgs_b, lbls_b = next(iter(train_ds))
val_b, _ = next(iter(val_ds))
imgs_np, lbls_np = imgs_b.numpy(), lbls_b.numpy()

assert imgs_np.shape == (BATCH_SIZE, IMG_SIZE, IMG_SIZE, 3), f"Shape salah: {imgs_np.shape}"
assert imgs_np.dtype == np.float32
assert 0.0 <= float(imgs_np.min()) and float(imgs_np.max()) <= 1.0
assert lbls_np.shape == (BATCH_SIZE,) and set(lbls_np.tolist()).issubset(set(range(len(CLASS_NAMES))))
assert val_b.shape[1:] == (IMG_SIZE, IMG_SIZE, 3)

# Simpan manifest resmi ready_to_train.json (kontrak serah-terima ke Fase 4 CRISP-DM)
ready_manifest = {
    "project": PROJECT_CHARTER["project_name"],
    "methodology": "CRISP-DM (Phase 1-3 Completed)",
    "dataset_name": "Dataset Frozen Final",
    "source_archive": PROJECT_CHARTER["source_archive"],
    "seed": SEED,
    "img_size": IMG_SIZE,
    "batch_size": BATCH_SIZE,
    "classes": CLASS_NAMES,
    "total_images": int(len(df_split)),
    "dataset_final_size_mb": round(export_mb, 2),
    "quarantined_files": quarantined_files,
    "splits": {
        sp_n: {
            "total": int((df_split["split"] == sp_n).sum()),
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
(DATASET_FINAL_DIR / "ready_to_train.json").write_text(json.dumps(ready_manifest, indent=2), encoding="utf-8")

# Visualisasi 1 batch nyata (16 foto siap model.fit())
fig, axes = plt.subplots(2, 8, figsize=(12.6, 3.6))
for i, ax in enumerate(axes.flat):
    ax.imshow(np.clip(imgs_np[i], 0.0, 1.0))
    ax.set_title(f"y={int(lbls_np[i])} ({CLS_LABELS[int(lbls_np[i])]})", fontsize=8.2, fontweight="bold")
    ax.axis("off")
plt.suptitle(f"Dataset Final Ready to Train — 1 Batch tf.data: {tuple(imgs_np.shape)} | {imgs_np.dtype} [{imgs_np.min():.2f}, {imgs_np.max():.2f}]", fontweight="bold")
plt.tight_layout(h_pad=0.8)
plt.show()
"""
        )
    )

    cells.append(
        md(
            """---
## Ringkasan 6 Quality Gates & Serah-Terima ke Fase 4–6 CRISP-DM (*Modeling, Evaluation, Deployment*)
Sel penutup ini mencetak verifikasi resmi bahwa **`dataset-final/`** 100% lulus seluruh standar proyek dan siap langsung dipakai oleh kode training di paruh kedua proyek (*Modeling & Evaluation*).
"""
        )
    )
    cells.append(
        code(
            """
print("=" * 68)
print("  HALF PROJECT (CRISP-DM FASE 1–3) — READY TO TRAIN QUALITY GATES")
print("=" * 68)
print(f"[PASS] Gate 1 · Collection     : {len(df)} foto valid, 0 corrupt, 0 duplikat SHA-256")
print(f"[PASS] Gate 2 · Annotation     : 5 kelas baku (0..4), 0 NaN, karantina={list(quarantined_files.keys())}")
print(f"[PASS] Gate 3 · Anti-Leakage   : overlap_sesi={overlap_sesi}, overlap_hash={overlap_hash} (Train={ready_manifest['splits']['train']['total']}/Val={ready_manifest['splits']['val']['total']}/Test={ready_manifest['splits']['test']['total']})")
print(f"[PASS] Gate 4 · Train EDA      : Ramai -{bright_drop:.1f} brightness, {edge_ratio:.2f}x edge density")
print(f"[PASS] Gate 5 · Processing/Aug : Letterbox 224x224, Train RGB Mean={train_mean}, Val/Test 0% Aug")
print(f"[PASS] Gate 6 · dataset-final/ : {len(exported_jpgs)} JPG ({export_mb:.2f} MB) + CSV + JSON + Batch {tuple(imgs_np.shape)}")
print("=" * 68)
print("SIAP MASUK FASE 4 CRISP-DM (MODELING): model.fit(train_ds, validation_data=val_ds)")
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
