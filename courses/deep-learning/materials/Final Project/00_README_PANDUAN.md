# FrozenVision — Final Project Master Reference (End-to-End CRISP-DM Fase 1–6)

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
