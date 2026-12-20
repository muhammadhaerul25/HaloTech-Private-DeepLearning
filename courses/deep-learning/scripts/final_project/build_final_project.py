"""Build the complete `Final Project/` Master End-to-End FrozenVision Reference Package.

Clean numbered workflow layout (instant visual navigation in Explorer & VS Code):
- `00_README_PANDUAN.md`                 — Quick-Finder & Master Reference Handbook
- `FrozenVision_Final_Project.ipynb`     — 1 Unified End-to-End Master Notebook (39 cells, CP0 -> CP6)
- `01_data_awal/`                        — Raw initial archive (`FrozenVision_raw.zip`) + `README_DATA.md`
- `02_checkpoints/`                      — 6 Verified CRISP-DM Checkpoints (`CP1..CP6`) + `CHECKPOINT_MANIFEST.json`
- `03_outputs/`                          — Final `.zip` deliverables + `EXECUTIVE_SUMMARY.md`
- `04_web_app/FrozenVision/`             — Ready-to-run & deploy 4-Tab x 3-Language Streamlit Web App
- `_workspace_cache/`                    — Internal scratch/extraction cache (gitignored)
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[4]
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT_DIR / "tools"))
sys.path.insert(0, str(SCRIPT_DIR))

from core.notebook_builder import write_notebook  # noqa: E402
from _nb_part1_data_model import build_part1_cells  # noqa: E402
from _nb_part2_eval_deploy import build_part2_cells  # noqa: E402

COURSE_DIR = ROOT_DIR / "courses" / "deep-learning"
MAT_DIR = COURSE_DIR / "materials"
FINAL_DIR = MAT_DIR / "Final Project"
P06_DIR = MAT_DIR / "P06 Half-Project"
P07_DIR = MAT_DIR / "P07 Half-Project 2"

DATA_DIR = FINAL_DIR / "01_data_awal"
CKPT_DIR = FINAL_DIR / "02_checkpoints"
OUT_DIR = FINAL_DIR / "03_outputs"
APP_ROOT = FINAL_DIR / "04_web_app"
CACHE_DIR = FINAL_DIR / "_workspace_cache"


def _write_data_readme() -> None:
    txt = """# 01 · Data Awal — FrozenVision (`FrozenVision_raw.zip`)

Folder ini menyimpan arsip data mentah awal proyek **FrozenVision** (5 figur karakter Disney Frozen: `anna`, `christoph`, `elsa`, `olaf`, `sven`).

## Profil Arsip Mentah
- **Nama file lokal:** `FrozenVision_raw.zip` *(kompatibel penuh dengan nama lama `dataset_frozen_raw.zip`)*
- **Ukuran arsip:** ~507 MB *(file `.zip` otomatis diabaikan Git lewat `.gitignore` agar aman di bawah batas 100 MB GitHub)*
- **Isi di dalam arsip:**
  - `344` foto asli kamera HP berformat `.HEIC` (`343` foto valid 5 kelas + `1` foto dinding kosong `IMG_7030.HEIC` di `_quarantine/`).
  - `capture_registry.csv` — catatan resmi kondisi latar (`polos` vs `ramai`), `sub_kondisi`, dan `13` kelompok lokasi/sesi pemotretan (`sesi_foto`).
- **Cara pakai:**
  - **Lokal:** Notebook `FrozenVision_Final_Project.ipynb` otomatis mendeteksi `01_data_awal/FrozenVision_raw.zip`.
  - **Google Colab:** Unggah `FrozenVision_raw.zip` di **Sel 04**, atau taruh di Google Drive `MyDrive/FrozenVision_Final_Project/01_data_awal/FrozenVision_raw.zip`.
"""
    (DATA_DIR / "README_DATA.md").write_text(txt, encoding="utf-8")


def _write_master_readme() -> None:
    txt = """# FrozenVision — Final Project Master Reference (End-to-End CRISP-DM Fase 1–6)

Panduan cepat menemukan seluruh file proyek **FrozenVision** (*100% Pure CNN · 5 Karakter Disney Frozen*) dari data mentah hingga aplikasi web siap deploy.

---

## Cari File Cepat ("Mau ngapain? Klik di sini!")

| Kebutuhan Anda | Langsung Buka Folder / File Ini |
|---|---|
| **Menjalankan seluruh proyek dari awal sampai selesai (Colab / Lokal)** | `FrozenVision_Final_Project.ipynb` |
| **Melihat ringkasan skor & metrik akhir (1 halaman)** | `03_outputs/EXECUTIVE_SUMMARY.md` |
| **Mengambil data mentah awal (`.HEIC` + registry)** | `01_data_awal/FrozenVision_raw.zip` |
| **Melihat hasil, grafik & bukti per tahap (`CP1 → CP6`)** | `02_checkpoints/` *(cek status global di `CHECKPOINT_MANIFEST.json`)* |
| **Mengambil model CNN final (`1.19 MB`)** | `02_checkpoints/CP3_model_training/model_final.keras` |
| **Mengambil paket `.zip` siap unduh / upload Colab & Cloud** | `03_outputs/` (`FrozenVision_dataset.zip`, `FrozenVision_model_results.zip`, `FrozenVision.zip`) |
| **Menjalankan / men-deploy aplikasi web 4-Tab × 4-Bahasa (`ID/EN/DE/FR`)** | `04_web_app/FrozenVision/` (`streamlit run app.py`) |

---

## Struktur Folder Terurut (`00 → 04`)

```text
Final Project/
├── 00_README_PANDUAN.md                  # Panduan cepat ini
├── FrozenVision_Final_Project.ipynb      # ★ 1 Notebook Master End-to-End (39 sel · CP0 -> CP6 · 0 TODO)
│
├── 01_data_awal/                         # [INPUT] Data mentah awal
│   ├── FrozenVision_raw.zip              # 344 foto .HEIC + capture_registry.csv
│   └── README_DATA.md
│
├── 02_checkpoints/                       # [PROSES] 6 Checkpoint CRISP-DM terverifikasi
│   ├── CHECKPOINT_MANIFEST.json          # Status & metrik ringkas CP1 -> CP6
│   ├── CP1_data_preparation/             # Audit, anotasi, EDA, Group Split 70/20/10, Letterbox 512, grafik
│   ├── CP2_model_selection/              # Majority baseline, class_weight, seleksi 5 CNN (C1–C5), kurva
│   ├── CP3_model_training/               # model_final.keras (1.19 MB), log Run A vs B, kurva training
│   ├── CP4_model_evaluation/             # One-Shot Test Set, Confusion Matrix, CI 95%, model_card.json
│   ├── CP5_error_analysis_gradcam/       # Taksonomi error, Grad-CAM 40/40 foto (gradcam_40/), matriks 2×2
│   └── CP6_deployment_verification/      # Anti-Skew 10/10, Guardrail, Benchmark CPU, 6/6 Quality Gates
│
├── 03_outputs/                           # [HASIL FINAL] Semua bundel .zip & ringkasan eksekutif
│   ├── EXECUTIVE_SUMMARY.md              # Scorecard lengkap CP1 -> CP6
│   ├── FrozenVision_dataset.zip          # Output CP1: Dataset bersih 512×512 siap training
│   ├── FrozenVision_model_results.zip    # Output CP4: model_final.keras + laporan modeling & evaluasi
│   └── FrozenVision.zip                  # Output CP6: Paket web app siap upload GitHub / Cloud
│
├── 04_web_app/                           # [DEPLOY] Aplikasi Web FrozenVision siap jalan langsung
│   └── FrozenVision/                     # app.py (4 Tab), i18n.py (ID/EN/DE/FR), inference_utils.py, models/, ...
│
└── _workspace_cache/                     # [CACHE INTERNAL] Folder kerja sementara (otomatis diabaikan Git)
```

---

## Cara Menjalankan Notebook Master (`FrozenVision_Final_Project.ipynb`)

Atur kontrol di **Sel 03 (`Control Panel`)**:
1. **`RESUME_FROM_CHECKPOINT` *(Default — Cepat)*:** Otomatis melewati checkpoint yang sudah `PASSED` di `02_checkpoints/` dan hanya menjalankan tahap yang belum selesai. Ubah `FORCE_REBUILD_FROM` ke `"CP1"`..`"CP6"` jika ingin mengulang mulai tahap tertentu.
2. **`FULL`:** Menjalankan ulang semua 6 fase dari nol (`01_data_awal/FrozenVision_raw.zip` → `03_outputs/FrozenVision.zip`; ~3–4 menit di Google Colab **T4 GPU**).
3. **`FAST_DEMO`:** Uji cepat 1–2 epoch (~60–90 detik) untuk memastikan seluruh pipeline bebas error.

### Menjalankan Aplikasi Web Lokal
```bash
cd "04_web_app/FrozenVision"
pip install -r requirements.txt
streamlit run app.py
```

### Deploy Permanen Gratis
- **Streamlit Community Cloud (Utama · 0 Docker):** Upload seluruh isi `04_web_app/FrozenVision/` ke repo GitHub `FrozenVision` → hubungkan di `share.streamlit.io` → Main file: `app.py` → **Advanced settings → Python `3.11`** → **Deploy!**
- **Hugging Face Spaces (Cadangan · 16 GB RAM):** Buat Space SDK **Docker (Blank)** → upload isi `04_web_app/FrozenVision/` (sudah berisi `Dockerfile` port `7860` & YAML `README.md`).
"""
    (FINAL_DIR / "00_README_PANDUAN.md").write_text(txt, encoding="utf-8")


def _seed_verified_checkpoints() -> None:
    """Seed raw zip + verified deterministic SEED=42 CP2/CP3 checkpoints from P07 full run."""
    for d in (DATA_DIR, CKPT_DIR, OUT_DIR, APP_ROOT, CACHE_DIR):
        d.mkdir(parents=True, exist_ok=True)

    raw_dst = DATA_DIR / "FrozenVision_raw.zip"
    raw_src = P06_DIR / "dataset_frozen_raw.zip"
    if raw_src.exists() and (not raw_dst.exists() or raw_dst.stat().st_size != raw_src.stat().st_size):
        shutil.copy2(raw_src, raw_dst)
        print(f"✓ Copied raw data archive -> 01_data_awal/{raw_dst.name} ({raw_dst.stat().st_size/(1024*1024):.1f} MB)")

    p07_res = P07_DIR / "workspace" / "FrozenVision-model-results"
    if not p07_res.exists():
        p07_res = P07_DIR / "workspace" / "p07-model-results"
    assert (p07_res / "models" / "model_final.keras").exists(), f"Missing verified P07 model in {p07_res}"

    cp2_dir = CKPT_DIR / "CP2_model_selection"
    cp3_dir = CKPT_DIR / "CP3_model_training"
    for d in (cp2_dir / "figures", cp3_dir / "figures"):
        d.mkdir(parents=True, exist_ok=True)

    for fname in ("01_baseline_majority.json", "02_model_selection.csv", "02_selection_histories.json", "02_winner_selection.json"):
        shutil.copy2(p07_res / fname, cp2_dir / fname)
    if (p07_res / "figures" / "02_selection_curves.png").exists():
        shutil.copy2(p07_res / "figures" / "02_selection_curves.png", cp2_dir / "figures" / "02_selection_curves.png")

    win = json.loads((cp2_dir / "02_winner_selection.json").read_text(encoding="utf-8"))
    cp2_rcpt = {
        "checkpoint": "CP2",
        "title": "Model Selection (5 Kandidat 100% CNN)",
        "status": "PASSED",
        "run_mode": "FULL_SEED42",
        "seed": 42,
        "metrics": {"winner_code": win["winner_code"], "val_acc": win["val_acc"], "val_macro_f1": win["val_macro_f1"], "params": win["params"]},
        "verified_files": ["01_baseline_majority.json", "02_model_selection.csv", "02_selection_histories.json", "02_winner_selection.json"],
    }
    (cp2_dir / "_checkpoint.json").write_text(json.dumps(cp2_rcpt, indent=2, ensure_ascii=False), encoding="utf-8")

    shutil.copy2(p07_res / "models" / "model_final.keras", cp3_dir / "model_final.keras")
    for fname in ("03_training_comparison.json", "03_training_history_runA.csv", "03_training_history_runB.csv"):
        shutil.copy2(p07_res / fname, cp3_dir / fname)
    for fig_name in ("03_augmentation_preview.png", "03_training_curves_compare.png"):
        if (p07_res / "figures" / fig_name).exists():
            shutil.copy2(p07_res / "figures" / fig_name, cp3_dir / "figures" / fig_name)

    trc = json.loads((cp3_dir / "03_training_comparison.json").read_text(encoding="utf-8"))
    sel_run = trc[trc["selected_run"]]
    cp3_rcpt = {
        "checkpoint": "CP3",
        "title": "Model Training & Clean .keras Export",
        "status": "PASSED",
        "run_mode": "FULL_SEED42",
        "seed": 42,
        "metrics": {
            "selected_run": sel_run["run_tag"], "best_epoch": sel_run["best_epoch"],
            "val_acc": sel_run["val_acc"], "val_macro_f1": sel_run["val_macro_f1"],
            "model_size_mb": trc["final_model_size_mb"], "last_conv_layer": "conv_4", "last_conv_activation": "relu_4",
        },
        "verified_files": ["model_final.keras", "03_training_comparison.json", "03_training_history_runA.csv", "03_training_history_runB.csv"],
    }
    (cp3_dir / "_checkpoint.json").write_text(json.dumps(cp3_rcpt, indent=2, ensure_ascii=False), encoding="utf-8")

    manifest_p = CKPT_DIR / "CHECKPOINT_MANIFEST.json"
    manifest = json.loads(manifest_p.read_text(encoding="utf-8")) if manifest_p.exists() else {
        "project": "FrozenVision — Master End-to-End Final Project",
        "methodology": "CRISP-DM Phases 1-6 (100% Pure CNN)",
        "seed": 42,
        "checkpoints": {},
    }
    manifest["checkpoints"]["CP2"] = {"title": cp2_rcpt["title"], "status": "PASSED", "folder": cp2_dir.name, "metrics": cp2_rcpt["metrics"]}
    manifest["checkpoints"]["CP3"] = {"title": cp3_rcpt["title"], "status": "PASSED", "folder": cp3_dir.name, "metrics": cp3_rcpt["metrics"]}
    manifest_p.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print("✓ Seeded verified SEED=42 CP2 & CP3 checkpoints into 02_checkpoints/")


def main() -> None:
    for d in (DATA_DIR, CKPT_DIR, OUT_DIR, APP_ROOT, CACHE_DIR):
        d.mkdir(parents=True, exist_ok=True)
    _write_data_readme()
    _write_master_readme()
    _seed_verified_checkpoints()

    cells = build_part1_cells() + build_part2_cells()
    out_nb = FINAL_DIR / "FrozenVision_Final_Project.ipynb"
    write_notebook(out_nb, cells)
    print(f"✓ Built Master Final Project Notebook: {out_nb} ({len(cells)} cells)")

    # Generate human-friendly A4 PDF guides if checkpoints already exist
    if (CKPT_DIR / "CHECKPOINT_MANIFEST.json").exists() and (CKPT_DIR / "CP6_deployment_verification" / "06_deployment_benchmark.json").exists():
        import build_guide_pdfs
        build_guide_pdfs.main()


if __name__ == "__main__":
    main()
