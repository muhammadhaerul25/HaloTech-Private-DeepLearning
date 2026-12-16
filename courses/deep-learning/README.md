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
| **P06 Half-Project** | Persiapan Dataset Siap Latih CNN (CRISP-DM) | [HTML](materials/P06%20Half-Project/half-guideline-project.html) | [PDF](materials/P06%20Half-Project/half-guideline-project.pdf) | [Colab Notebook](materials/P06%20Half-Project/half-code-project.ipynb) | [`materials/P06 Half-Project/`](materials/P06%20Half-Project/) |
| **P07 Half-Project 2** | Model Selection, Training & Evaluation (CRISP-DM) | [HTML](materials/P07%20Half-Project%202/half-guideline-project-2.html) | [PDF](materials/P07%20Half-Project%202/half-guideline-project-2.pdf) | [Colab Notebook](materials/P07%20Half-Project%202/half-code-project-2.ipynb) | [`materials/P07 Half-Project 2/`](materials/P07%20Half-Project%202/) |
| **P08 Final Project** | Error Analysis, Grad-CAM & Model Deployment (CRISP-DM) | [HTML](materials/P08%20Final%20Project/final-guideline-project.html) | [PDF](materials/P08%20Final%20Project/final-guideline-project.pdf) | [Colab Notebook](materials/P08%20Final%20Project/final-code-project.ipynb) | [`materials/P08 Final Project/`](materials/P08%20Final%20Project/) |

---

## Paket 3 Final Output `P06 Half-Project` (Siap Google Colab)
Di dalam [`materials/P06 Half-Project/`](materials/P06%20Half-Project/) tersedia langsung 3 file utama untuk dijalankan dari awal di Google Colab:
1. **Dataset Mentah (`.zip`):** [`dataset_frozen_raw.zip`](materials/P06%20Half-Project/dataset_frozen_raw.zip)
2. **Notebook Google Colab:** [`half-code-project.ipynb`](materials/P06%20Half-Project/half-code-project.ipynb)
3. **Slide Panduan:** [`half-guideline-project.pdf`](materials/P06%20Half-Project/half-guideline-project.pdf) · [`half-guideline-project.pptx`](materials/P06%20Half-Project/half-guideline-project.pptx)

*(Folder hasil uji coba lokal otomatis tersimpan rapi di `materials/P06 Half-Project/workspace/` agar folder utama tetap bersih.)*

## Paket Output `P07 Half-Project 2` (Input `dataset_frozen_final.zip` dari P06)
Di dalam [`materials/P07 Half-Project 2/`](materials/P07%20Half-Project%202/) tersedia:
1. **Notebook Google Colab:** [`half-code-project-2.ipynb`](materials/P07%20Half-Project%202/half-code-project-2.ipynb) (menerima `dataset_frozen_final.zip` &rarr; menghasilkan `p07-model-results.zip`)
2. **Slide Panduan:** [`half-guideline-project-2.pdf`](materials/P07%20Half-Project%202/half-guideline-project-2.pdf) · [`half-guideline-project-2.pptx`](materials/P07%20Half-Project%202/half-guideline-project-2.pptx)

## Paket Output `P08 Final Project` (Input `dataset_frozen_final.zip` + `p07-model-results.zip`)
Di dalam [`materials/P08 Final Project/`](materials/P08%20Final%20Project/) tersedia:
1. **Notebook Google Colab:** [`final-code-project.ipynb`](materials/P08%20Final%20Project/final-code-project.ipynb) (Error Analysis, Grad-CAM `40/40` foto, Anti-Skew `inference_utils.py`, Threshold Guardrail, Gradio Web App `app_gradio.py` &rarr; menghasilkan `p08-final-deployment.zip`)
2. **Slide Panduan:** [`final-guideline-project.pdf`](materials/P08%20Final%20Project/final-guideline-project.pdf) · [`final-guideline-project.pptx`](materials/P08%20Final%20Project/final-guideline-project.pptx)

---

## Struktur Folder Track Ini
- `materials/` — Semua file ajar yang dibuka saat sesi (Slide HTML/PDF/PPTX, Notebook, Dataset `.zip`).
- `data/` — Dataset latihan bersama (`frozen_v1/`, `sample/`, `mnist/`, `raw/`, `backup/`).
- `docs/` — Rencana pembelajaran (`PLAN.md`), catatan progres (`PROGRESS.md`), & prompt master.
- `scripts/` — Skrip generator materi (untuk maintainer).
