# Deep Learning Untuk Pemula (`courses/deep-learning/`)

Track **Deep Learning Untuk Pemula** (*Project: Klasifikasi Figur Karakter Disney Frozen dengan CNN*).

---

## Daftar Materi Siap Pakai (`materials/`)

| Sesi | Topik Utama | Slide Interaktif | Slide PDF | Notebook | Folder |
|---|---|---|---|---|---|
| **P01** | Understanding Images, Processing & EDA | [HTML](materials/P01/P01_understanding_images_processing_eda.html) | [PDF](materials/P01/P01_understanding_images_processing_eda.pdf) | [Notebook](materials/P01/P01_understanding_images_processing_eda.ipynb) | [`materials/P01/`](materials/P01/) |
| **P02** | Teori Neural Network | [HTML](materials/P02/p02_teori_neural_network.html) | [PDF](materials/P02/p02_teori_neural_network.pdf) | [Notebook](materials/P02/p02_teori_neural_network.ipynb) | [`materials/P02/`](materials/P02/) |
| **P03** | Data Preparation Pipeline | [HTML](materials/P03/P03_data_preparation_pipeline.html) | [PDF](materials/P03/P03_data_preparation_pipeline.pdf) | [Notebook](materials/P03/P03_data_preparation_pipeline.ipynb) | [`materials/P03/`](materials/P03/) |
| **P04** | Arsitektur CNN & Transfer Learning | [HTML](materials/P04/P04_cnn_architectures_transfer_learning.html) | [PDF](materials/P04/P04_cnn_architectures_transfer_learning.pdf) | [Notebook](materials/P04/P04_cnn_architectures_transfer_learning.ipynb) | [`materials/P04/`](materials/P04/) |
| **P05** | Model Selection, Training & Evaluation | [HTML](materials/P05/P05_model_selection_training_evaluation.html) | [PDF](materials/P05/P05_model_selection_training_evaluation.pdf) | [Notebook](materials/P05/P05_model_selection_training_evaluation.ipynb) | [`materials/P05/`](materials/P05/) |
| **P06 Half-Project** | FrozenVision — Data Preparation (CRISP-DM Fase 1–3) | [HTML](materials/P06%20Half-Project/half-guideline-project.html) | [PDF](materials/P06%20Half-Project/half-guideline-project.pdf) | [Colab Notebook](materials/P06%20Half-Project/half-code-project.ipynb) | [`materials/P06 Half-Project/`](materials/P06%20Half-Project/) |
| **P07 Half-Project 2** | FrozenVision — Modeling & Evaluation (CRISP-DM Fase 4–5) | [HTML](materials/P07%20Half-Project%202/half-guideline-project-2.html) | [PDF](materials/P07%20Half-Project%202/half-guideline-project-2.pdf) | [Colab Notebook](materials/P07%20Half-Project%202/half-code-project-2.ipynb) | [`materials/P07 Half-Project 2/`](materials/P07%20Half-Project%202/) |
| **P08 Half-Project 3** | FrozenVision — Model Deployment (CRISP-DM Fase 6) | [HTML](materials/P08%20Half-Project%203/half-guideline-project-3.html) | [PDF](materials/P08%20Half-Project%203/half-guideline-project-3.pdf) | [Colab Notebook](materials/P08%20Half-Project%203/half-code-project-3.ipynb) | [`materials/P08 Half-Project 3/`](materials/P08%20Half-Project%203/) |
| **Final Project** | **FrozenVision Master Reference End-to-End (Fase 1–6 + Checkpoints CP1–CP6)** | [Panduan PDF](materials/Final%20Project/00_README_PANDUAN.pdf) · [MD](materials/Final%20Project/00_README_PANDUAN.md) | [Executive PDF](materials/Final%20Project/03_outputs/EXECUTIVE_SUMMARY.pdf) | [Master Notebook](materials/Final%20Project/FrozenVision_Final_Project.ipynb) | [`materials/Final Project/`](materials/Final%20Project/) |

---

## Paket 3 Final Output `P06 Half-Project` (Siap Google Colab)
Di dalam [`materials/P06 Half-Project/`](materials/P06%20Half-Project/) tersedia langsung 3 file utama untuk dijalankan dari awal di Google Colab:
1. **Dataset Mentah (`.zip`):** [`dataset_frozen_raw.zip`](materials/P06%20Half-Project/dataset_frozen_raw.zip)
2. **Notebook Google Colab:** [`half-code-project.ipynb`](materials/P06%20Half-Project/half-code-project.ipynb)
3. **Slide Panduan:** [`half-guideline-project.pdf`](materials/P06%20Half-Project/half-guideline-project.pdf) · [`half-guideline-project.pptx`](materials/P06%20Half-Project/half-guideline-project.pptx)

*(Folder hasil uji coba lokal otomatis tersimpan rapi di `materials/P06 Half-Project/workspace/` agar folder utama tetap bersih.)*

## Paket Output `P07 Half-Project 2` (Input `FrozenVision_dataset.zip`)
Di dalam [`materials/P07 Half-Project 2/`](materials/P07%20Half-Project%202/) tersedia:
1. **Notebook Google Colab:** [`half-code-project-2.ipynb`](materials/P07%20Half-Project%202/half-code-project-2.ipynb) (menerima `FrozenVision_dataset.zip` &rarr; menghasilkan `FrozenVision_model_results.zip`)
2. **Slide Panduan:** [`half-guideline-project-2.pdf`](materials/P07%20Half-Project%202/half-guideline-project-2.pdf) · [`half-guideline-project-2.pptx`](materials/P07%20Half-Project%202/half-guideline-project-2.pptx)

## Paket Output `P08 Half-Project 3` (Input `FrozenVision_model_results.zip` + opsional `FrozenVision_dataset.zip`)
Di dalam [`materials/P08 Half-Project 3/`](materials/P08%20Half-Project%203/) tersedia:
1. **Aplikasi Web Siap Deploy (`FrozenVision` · 4-Tab · ID/EN/DE):** [`FrozenVision/`](materials/P08%20Half-Project%203/FrozenVision/) (`app.py` 4 Tab: Beranda · Training · Validasi · Pengujian, `i18n.py` 3 bahasa ID/EN/DE, `inference_utils.py`, `requirements.txt` ber-`tensorflow-cpu`, `.streamlit/config.toml`, `Dockerfile` port `7860`, `README.md`, `models/model_final.keras`, 13 artefak Train/Val/Test, `sample_images/`, & 40 foto `test_images/`)
2. **Notebook Google Colab:** [`half-code-project-3.ipynb`](materials/P08%20Half-Project%203/half-code-project-3.ipynb) (Anti-Skew `10/10`, Threshold Guardrail, Benchmark CPU, Auto-Build `FrozenVision/` & Auto-Download `FrozenVision.zip`)
3. **Slide Panduan:** [`half-guideline-project-3.pdf`](materials/P08%20Half-Project%203/half-guideline-project-3.pdf) · [`half-guideline-project-3.pptx`](materials/P08%20Half-Project%203/half-guideline-project-3.pptx)

## Paket Referensi Terintegrasi `Final Project/` (End-to-End CRISP-DM Fase 1–6)
Di dalam [`materials/Final Project/`](materials/Final%20Project/) seluruh tahapan P06 + P07 + Error Analysis/Grad-CAM + P08 disusun rapi berurutan (`00 → 04`):
1. **Panduan Cepat & Notebook Master (39 Sel · 0 TODO · Checkpoint `CP1–CP6`):** [`00_README_PANDUAN.md`](materials/Final%20Project/00_README_PANDUAN.md) · [`FrozenVision_Final_Project.ipynb`](materials/Final%20Project/FrozenVision_Final_Project.ipynb)
2. **Data Awal & 6 Checkpoint Terverifikasi:** `01_data_awal/FrozenVision_raw.zip`, `02_checkpoints/CP1..CP6/` + `CHECKPOINT_MANIFEST.json`
3. **Semua Output Final & Aplikasi Web Siap Deploy:** `03_outputs/` (`FrozenVision_dataset.zip`, `FrozenVision_model_results.zip`, `FrozenVision.zip`, [`EXECUTIVE_SUMMARY.md`](materials/Final%20Project/03_outputs/EXECUTIVE_SUMMARY.md)) & [`04_web_app/FrozenVision/`](materials/Final%20Project/04_web_app/FrozenVision/)

---

## Struktur Folder Track Ini
- `materials/` — Semua file ajar yang dibuka saat sesi (Slide HTML/PDF/PPTX, Notebook, Dataset `.zip`).
- `data/` — Dataset latihan bersama (`frozen_v1/`, `sample/`, `mnist/`, `raw/`, `backup/`).
- `docs/` — Rencana pembelajaran (`PLAN.md`), catatan progres (`PROGRESS.md`), & prompt master.
- `scripts/` — Skrip generator materi (untuk maintainer).
