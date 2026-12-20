# Plan & Checkpoints — P08 Half-Project 3: Model Deployment (Simple Web & Dashboard · v2)

> **Status Dokumen:** `COMPLETED v2 · SELURUH CHECKPOINT (CP-0 s.d. CP-11) TERVERIFIKASI & PASSED 100%`
> **Status v1 Sebelumnya:** `CP-0 s.d. CP-6` (Dashboard 3-Tab Bahasa Indonesia) telah **SELESAI & PASSED 100%**.
> **Pembaruan v2 (Sesuai Permintaan Terbaru & Masukan Peserta):**
> 1. **Multi-Language Switcher (3 Bahasa — i18n):** Pilihan bahasa **🇮🇩 Indonesia (`ID`)**, **🇬🇧 English (`EN`)**, dan **🇩🇪 Deutsch (`DE`)** yang menerjemahkan seluruh UI, tab, sidebar, KPI, judul grafik, status guardrail, dan analisis secara dinamis.
> 2. **Arsitektur 4 Tab / 4 Halaman Lengkap:** **Homepage (Live Prediction)** · **Train** · **Validation** · **Test (Metrik Keseluruhan + Uji & Analisis Foto Test Set)**.
> 3. **Segmen Khusus Pertemuan Penutup (Request Peserta):** Menambahkan blok materi khusus berisi **(a) Tips & Trik Pengambilan Keputusan dalam Memilih Model** (4 kompas keputusan + kapan perbaiki data vs ganti model) serta **(b) Pesan & Bekal untuk Perjalanan Proyek Computer Science Selanjutnya** (5 prinsip CS *engineering mindset* + peta langkah lanjutan) — tetap *timeless* tanpa tanggal/hari maupun data pribadi.
>
> **Track:** Deep Learning (`courses/deep-learning/`) · **100% CNN Standar (`Conv2D`)**
> **Posisi CRISP-DM:** **Fase 6 — Deployment** (kelanjutan langsung `P06 Half-Project` [Fase 1–3] & `P07 Half-Project 2` [Fase 4–5])
> **Input Handoff:** `p07-model-results.zip` (`models/model_final.keras` `1.19 MB` / `98.085 params` + seluruh CSV/JSON Train, Validation, & Test) + `dataset_frozen_final.zip` (40 foto Test Set nyata = `1.57 MB`)

---

## 1. Keputusan Arsitektur Sesi (Sudah Final dari v1)

- **Penataan Sesi (Opsi A — Aktif):**
  - `P06 Half-Project` (CRISP-DM Fase 1–3: Data Prep) → `P07 Half-Project 2` (Fase 4–5: Selection, Training, Evaluation) → **`P08 Half-Project 3`** (**Fase 6: Model Deployment — Simple Web & Dashboard**, `/half-project-3`).
  - `P08 Final Project` sebelumnya diarsipkan aman di `courses/deep-learning/materials/_archive_P08_final_project/` & `courses/deep-learning/scripts/_archive/P08_final_project/`.
- **Aturan `AGENTS.md`:** `courses/deep-learning/docs/PLAN.md` tidak diubah langsung; catatan pembaruan dicatat di `courses/deep-learning/docs/PROGRESS.md`.

---

## 2. Stack & Platform Deployment ("Build Once, Deploy Anywhere")

Model hasil P07 (`Frozen-CNN-C2-runA`, `model_final.keras`) berukuran **`1.19 MB`** (`98.085` parameter, latency CPU **`28.5 ms/foto`** polos / **`75.2 ms/foto`** dengan Grad-CAM).

| Komponen | Pilihan Final | Alasan Utama |
|---|---|---|
| **Framework Web & Dashboard** | **Streamlit** (100% Python) | Paling ideal untuk **4-Tab Lifecycle Dashboard** (`Home`, `Train`, `Validation`, `Test`), mendukung selector bahasa 3 bahasa di sidebar, `st.camera_input`, grafik kurva epoch, dan filter interaktif Test Set. |
| **Hosting Utama (0 Docker, 0 Terminal)** | **Streamlit Community Cloud** (`share.streamlit.io`) | Upload folder lewat browser GitHub (`<25 MB`/file) → pilih **Python 3.11** → klik *Deploy*. Wajib pakai `tensorflow-cpu`, `@st.cache_resource`, `plt.close()`, & `gc.collect()` agar bebas OOM. |
| **Hosting Cadangan (16 GB RAM Gratis)** | **Hugging Face Spaces (Docker SDK)** | RAM **16 GB gratis** (anti-OOM 100%) memakai `Dockerfile` (`python:3.11-slim`, port `7860`) + header YAML di `README.md` yang otomatis dibuat notebook. |
| **Preview Kelas** | Lokal (`streamlit run app.py`) / Colab Tunnel | Untuk uji cepat sebelum upload permanen ke GitHub / HF Spaces. |

---

## 3. Rancangan Aplikasi Web & Dashboard v2 (`frozen-cnn-dashboard/`)

### 3.1 Sistem Multi-Bahasa (`i18n.py` — 🇮🇩 ID · 🇬🇧 EN · 🇩🇪 DE)

Seluruh teks antarmuka dipisahkan ke kamus terstruktur **`i18n.py`** (`TRANSLATIONS["id" | "en" | "de"]` + helper `t(lang, key, **kwargs)`):
- **Pemilih Bahasa di Sidebar (Paling Atas):** `🌐 Bahasa / Language / Sprache` → `🇮🇩 Bahasa Indonesia` | `🇬🇧 English` | `🇩🇪 Deutsch`.
- **Cakupan Terjemahan 100% UI:**
  - Judul hero, subtitle, nama 4 Tab, label sidebar, tooltip, & peringatan *Closed-Set*.
  - Status Guardrail dinamis: **`YAKIN` / `RAGU`** (`ID`) ↔ **`CONFIDENT` / `UNCERTAIN`** (`EN`) ↔ **`SICHER` / `UNSICHER`** (`DE`).
  - Seluruh judul grafik Matplotlib, label sumbu X/Y, legenda, kartu KPI, dan catatan disclaimer **Grad-CAM** (bukan bukti sebab-akibat / *not causal proof* / *kein kausaler Beweis*).
  - Pesan analisis otomatis pada Tab 4 (Test Set) dan keterbatasan/rekomendasi iterasi v2 (diterjemahkan rapi di 3 bahasa).

### 3.2 Struktur Folder Siap Deploy v2 (Mandiri & Portabel · Total ~3.6 MB)

```text
frozen-cnn-dashboard/
├── app.py                              # Aplikasi utama Streamlit (4 Tab + Sidebar + i18n ID/EN/DE)
├── i18n.py                             # Kamus terjemahan terpusat Bahasa Indonesia, English, Deutsch
├── inference_utils.py                  # Mesin inferensi anti Training-Serving Skew + Grad-CAM
├── requirements.txt                    # streamlit, tensorflow-cpu, numpy, pillow, matplotlib, pandas
├── .streamlit/
│   └── config.toml                     # Tema terang bergaya HaloTech/Google I/O (#4285F4)
├── Dockerfile                          # Template port 7860 untuk Hugging Face Spaces (Python 3.11-slim)
├── README.md                           # Header YAML HF Spaces + panduan lokal & deploy cloud
├── models/
│   └── model_final.keras               # Model 100% CNN P07 (1.19 MB, 98.085 params)
├── artifacts/                          # Seluruh hasil nyata P07 (~35 KB total)
│   ├── model_card.json                 # Kontrak kelas, class_weight, arsitektur, batas model
│   ├── 01_baseline_majority.json       # Baseline majority class pembanding
│   ├── 02_model_selection.csv          # Tabel 5 kandidat CNN (C1..C5)
│   ├── 02_selection_histories.json     # Riwayat kurva seleksi 5 kandidat
│   ├── 03_training_comparison.json     # Perbandingan Run A vs Run B (epoch, best loss, LR drops)
│   ├── 03_training_history_runA.csv    # Log 44 epoch Run A (accuracy, loss, val_acc, val_loss, lr)
│   ├── 03_training_history_runB.csv    # Log 21 epoch Run B (augmentasi train-only)
│   ├── 04_eval_report.json             # Metrik Test Set overall, polos, ramai, Bootstrap CI 95%
│   ├── 04_test_predictions.csv         # 40 baris prediksi Test Set + probabilitas 5 kelas
│   └── 04_analysis_and_recommendations.json
├── sample_images/                      # 5 foto contoh 1-klik untuk Homepage
│   ├── sample_anna.jpg
│   ├── sample_christoph.jpg
│   ├── sample_elsa.jpg
│   ├── sample_olaf.jpg
│   └── sample_sven.jpg
└── test_images/                        # 40 foto nyata Test Set P06/P07 (total hanya 1.57 MB!)
    ├── anna/       (8 foto)
    ├── christoph/  (8 foto)
    ├── elsa/       (8 foto)
    ├── olaf/       (8 foto)
    └── sven/       (8 foto)
```

> **Cek Batas GitHub Web Upload:** Total seluruh folder hanya `~3.6 MB` dan file terbesar tetap `model_final.keras` (**`1.19 MB`** << batas `25 MB` per file di GitHub web).

---

### 3.3 Rancangan 4 Halaman / 4 Tab Antarmuka

#### Sidebar Global (Tersedia di Semua Tab)
1. **🌐 Language Switcher (`ID` / `EN` / `DE`):** mengganti bahasa seluruh dashboard secara instan.
2. **Identitas Model Ringkas:** `Frozen-CNN-C2-runA` · `100% CNN` · `1.19 MB` · `98,085 params`.
3. **Kontrol Inferensi:**
   - Slider **Confidence Threshold (`30% – 85%`, default `50%`)** — langsung memengaruhi **Tab 1 (Homepage)** dan **Tab 4 (Test)**.
   - Toggle **Grad-CAM Overlay** (default `ON`) & Toggle **Letterbox 512×512 Preview**.
4. **Banner Peringatan *Closed-Set*:** mengingatkan bahwa model hanya mengenal 5 karakter Frozen (`Anna, Christoph, Elsa, Olaf, Sven`).

---

#### Tab 1 — `🏠 Homepage` (`Beranda` / `Home` / `Startseite`) — Live Character Prediction
Fokus: **pengguna menambahkan gambar untuk diprediksi apakah termasuk karakter 1..5**.
- **3 Mode Input Foto:**
  1. **Upload Foto Baru** (`.jpg/.jpeg/.png`, rasio bebas — otomatis EXIF transpose + Letterbox `512×512`).
  2. **Kamera HP / Laptop** (`st.camera_input` langsung foto figurin).
  3. **Contoh 1-Klik** (5 foto karakter di `sample_images/` agar langsung bisa dicoba pengunjung baru).
- **Panel Hasil Prediksi:**
  - Foto Asli + (opsional) Letterbox `512×512` + **Overlay Grad-CAM** (+ catatan ilmiah non-kausal dalam ID/EN/DE).
  - **Kartu Keputusan Besar:** menunjukkan karakter hasil klasifikasi (`Anna / Christoph / Elsa / Olaf / Sven`), skor persentase, status **Guardrail (`YAKIN/RAGU`)**, & kecepatan inferensi (`ms`).
  - **Grafik Bar Probabilitas 5 Karakter (Softmax)** lengkap dengan garis merah ambang threshold + tabel Top-3 probabilitas.

---

#### Tab 2 — `🏋️ Train` (`Training` / `Train` / `Training`) — Informasi Pelatihan, Epoch & Grafik
Fokus: **memahami proses pelatihan CNN dari awal hingga selesai**.
- **4 Kartu KPI Training:**
  - `Data Latih`: **240 foto** (`182` Polos / `58` Ramai · `8` lokasi pemotretan).
  - `Arsitektur Pemenang`: **C2 · 4 Blok Conv2D + GAP** (`98,085` params · `0.37 MB` bobot).
  - `Epoch Dijalankan (Run A)`: **44 Epoch** (`Best Epoch: 32`, `Best Train Acc: 48.8%`, `Best Train Loss: 1.0839`).
  - `Optimizer & LR`: **Adam** (`LR: 1e-3 → 2.5e-4`, `2× LR drops`, durasi `157 s`).
- **Visualisasi Interaktif Training:**
  - **Switcher Run:** `Run A (Tanpa Augmentasi ★ Terpilih)` | `Run B (Augmentasi Train-Only)` | `Bandingkan Run A vs Run B`.
  - **Grafik 2-Panel per Epoch:** (Kiri) **Train Loss per Epoch** & (Kanan) **Train Accuracy per Epoch** dengan garis vertikal putus-putus penanda **`Best Epoch`**.
  - **Grafik Jadwal Learning Rate (`ReduceLROnPlateau`):** memperlihatkan penurunan LR dari `0.001 → 0.0005 → 0.00025` saat loss mulai melandai.
- **Detail Konfigurasi Training & Bobot Kelas (`class_weight`):**
  - Tabel ringkas `class_weight` 5 karakter (`anna 1.00`, `christoph 1.02`, `elsa 0.89`, `olaf 1.07`, `sven 1.04`) & spesifikasi layer CNN (`Rescaling 1/255 → 4× Conv2D+ReLU+MaxPool → GAP → Dropout 0.3 → Dense 5 Softmax`).

---

#### Tab 3 — `✅ Validation` (`Validasi` / `Validation` / `Validierung`) — Analisis Performa Validasi
Fokus: **memahami performa model pada data validasi (63 foto dari 3 lokasi terpisah) dan alasan pemilihan model final**.
- **4 Kartu KPI Validation:**
  - `Data Validasi`: **63 foto** (`42` Polos / `21` Ramai · `3` lokasi terpisah, `0` kebocoran).
  - `Best Val Accuracy (Run A)`: **54.0%** (`+31.8 pp` di atas Baseline Majority `22.2%`).
  - `Best Val Macro-F1 (Run A)`: **49.5%** (`+42.2 pp` di atas Baseline `7.3%`).
  - `Best Val Loss`: **1.1973** (dikunci `EarlyStopping` pada Epoch 32).
- **Analisis Kurva Train vs Validation (Diagnosis Overfitting vs Good Fit):**
  - Grafik **Train Loss vs Val Loss** & **Train Acc vs Val Acc** berdampingan untuk `Run A` dan `Run B` (dengan penanda gap train–val & kotak diagnosis otomatis dalam ID/EN/DE: *mengapa Run A mencapai Good Fit sementara Run B mengalami underfitting karena 6 augmentasi berat terlalu keras bagi CNN mini 98K params*).
- **Perbandingan Model Selection pada Validation (`C1..C5`):**
  - Grafik batang **Val Macro-F1 vs Jumlah Parameter** dari `02_model_selection.csv` + tabel interaktif 5 kandidat (`C1` underfit, **`C2 ★` pemenang**, `C3` BatchNorm domain shift, `C4` LR `1e-2` meledak, `C5` Flatten `2.2M` params overfit) lengkap dengan penjelasan *"Kenapa C2 Menang?"*.

---

#### Tab 4 — `🧪 Test` (`Pengujian` / `Test` / `Test`) — Metrik Keseluruhan + Uji & Analisis Foto Test Set
Fokus: **evaluasi objektif 1× pada 40 foto Test Set (`20 Polos + 20 Ramai`) + mencoba prediksi & membedah output pada foto Test Set secara langsung**.
- **Bagian A · Metrik Performa Keseluruhan & Guardrail:**
  - **4 Kartu KPI Test Set:** `Test Accuracy (37.5%, CI 95% [25.0–52.5%])`, `Test Macro-F1 (30.9%, CI [18.4–41.7%])`, `Polos vs Ramai (50.0% vs 25.0%, Gap 25 pp)`, & `Mean Confidence (Benar 52.1% vs Salah 40.4%)`.
  - **Filter Kondisi (`Semua 40` / `Polos 20` / `Ramai 20`):** memperbarui **Confusion Matrix `5×5`** dan **F1-Score Per Karakter** secara langsung.
  - **Simulator Guardrail Threshold (sinkron Slider Sidebar):** menampilkan `Coverage`, `Akurasi Foto Terjawab`, jumlah foto dicegat (`RAGU`), dan kurva trade-off `30%–80%`.
- **Bagian B · Uji & Analisis Interaktif Foto Test Set (40 Foto Nyata):**
  - **Filter Pencarian Foto Test:** filter berdasarkan **Karakter Asli** (`Semua / Anna / Christoph / Elsa / Olaf / Sven`), **Kondisi Latar** (`Semua / Polos / Ramai`), & **Status Hasil** (`Semua / Benar / Salah / Overconfident Error ≥50%`).
  - **Pemilih Foto + Prediksi Live:** pilih 1 foto dari daftar hasil filter → sistem menjalankan `predict_with_guardrail()` live (termasuk **Grad-CAM**) lalu menampilkan:
    1. Foto Asli + Overlay Grad-CAM + label **Ground Truth (Asli)** vs **Prediksi Model** (`✓ BENAR` hijau / `✕ SALAH` merah).
    2. **Grafik Probabilitas 5 Karakter** (menyorot bar kelas asli & kelas prediksi + garis threshold).
    3. **Panel Analisis Output Otomatis (ID/EN/DE):**
       - Diagnosis tipe kasus: *Correct & Confident*, *Correct but Uncertain (tertangkap Guardrail)*, *Low-Confidence Error (aman dicegat Guardrail)*, atau *Overconfident Error (bahaya — perlu perhatian khusus!)*.
       - Margin keyakinan (`Top-1 − Top-2`), pengaruh kondisi latar (`Polos` vs `Ramai`), dan kaitan ke temuan pola salah P07 (mis. *Blind Spot Elsa/Sven*, pasangan tertukar `Sven → Olaf [7×]` atau `Christoph → Anna [5×]`).
- **Bagian C · Ringkasan Keterbatasan & Rekomendasi v2 (Expander ID/EN/DE):**
  - Menampilkan keterbatasan ilmiah & 4 prioritas perbaikan (`P1–P4`) dalam bahasa yang dipilih.

---

## 4. Penyesuaian Materi Slide & Notebook (`P08 Half-Project 3 v2`)

### 4.1 Penyesuaian Notebook (`half-code-project-3.ipynb`)
Tetap ringkas, terstruktur (`~24–25` sel, `0` TODO, siap `Runtime → Run all` Google Colab):
- **Step 4 (`Sel 14–16`) diperbarui:**
  - `Sel 14`: menyalin **seluruh artefak Train, Validation, & Test P07** (`01..04` CSV/JSON) + `sample_images/` (5 foto) + **`test_images/` (40 foto Test Set, `1.57 MB`)** ke `frozen-cnn-dashboard/`.
  - `Sel 15`: menulis modul **`i18n.py`** (kamus 3 bahasa `ID / EN / DE`) + **`app.py`** (4 Tab: `Homepage`, `Train`, `Validation`, `Test`).
  - `Sel 16`: menulis `.streamlit/config.toml`, `requirements.txt`, `Dockerfile`, `README.md`.
- **Step 5 (`Sel 18`) diperbarui:** menambah verifikasi `py_compile` untuk `i18n.py`, cek kelengkapan kunci terjemahan `ID == EN == DE` (0 missing key!), serta uji prediksi pada sampel `test_images/`.

### 4.2 Penyesuaian Dek Slide (`half-guideline-project-3.html` · Tetap `120.0` Menit · `~40` Slide)
Alokasi waktu diseimbangkan ulang agar tetap tepat **`120.0` menit** (*timeless*, `0` istilah non-CNN, `0` data pribadi):
- **Pembuka (`S01–S04`, `7.0 m`):** Cover, CRISP-DM Fase 6, Peta 5 Bagian & 24 Sel Notebook, Kontrak Input P07.
- **Bagian 1 (`S05–S12`, `21.0 m`):** Konsep Model Deployment, 4 Pola Deployment, Simulator Pilih Stack (`Streamlit Cloud` / `HF Spaces` / `Gradio` / `FastAPI`), RAM Gratis, *Training-Serving Skew*, *Guardrail & Closed-Set*, Q&A #1.
- **Bagian 2 (`S13–S19`, `21.0 m`):** Step 0–3: Setup Colab, `inference_utils.py` 5 tahap, Bukti Anti-Skew `10/10`, Simulator Threshold Guardrail, Benchmark CPU (`28.5 ms`), Q&A #2.
- **Bagian 3 (`S20–S28`, `29.0 m` — Diperbarui ke 4 Tab + Multi-Language i18n):**
  - **S21:** Anatomi Folder v2 (`i18n.py`, artefak Train/Val P07, `test_images/` 40 foto `1.57 MB` — tetap `<25 MB` aman GitHub web!).
  - **S22:** 3 Aturan Emas Anti-OOM + Pola **i18n (`i18n.py`)** untuk 3 Bahasa **🇮🇩 ID · 🇬🇧 EN · 🇩🇪 DE**.
  - **S23:** Bedah **Tab 1 — Homepage (Live Prediction)** + screenshot HD nyata (termasuk pemilih bahasa ID/EN/DE).
  - **S24:** Bedah **Tab 2 — Train (Kurva Epoch, Loss/Acc, LR & Konfigurasi)** + screenshot HD nyata.
  - **S25:** Bedah **Tab 3 — Validation (Train vs Val, EarlyStopping, Model Selection C1–C5 & Run A vs B)** + screenshot HD nyata.
  - **S26:** Bedah **Tab 4 — Test (Metrik Keseluruhan + Uji Interaktif 40 Foto Test Set & Analisis Output)** + screenshot HD nyata.
  - **S27:** Step 4–5 Smoke Test (cek paritas kunci `ID == EN == DE` + `app.py`) & Preview Lokal/Colab.
  - **S28:** Q&A #3 Cek Pemahaman (Anti-OOM & i18n).
- **Bagian 4 (`S29–S35`, `27.0 m`):** Step 6A Deploy Streamlit Cloud (5 langkah, Python 3.11), Step 6B HF Spaces Docker (16 GB RAM), Simulator Klinik 5 Error Deploy, Monitoring Data Drift & CRISP-DM v2, Step 7 Checklist 6 Syarat Production-Ready & `p08-deployment-app.zip`, Kamus Istilah (termasuk *i18n*).
- **Bagian 5 — Segmen Penutup Khusus (Request Peserta · `S36–S39`, `15.0 m`):**
  - **S36 — Tips & Trik Pengambilan Keputusan Memilih Model (4 Kompas Keputusan):**
    1. *Mulai dari Baseline & Data* (jangan langsung model raksasa; selalu bandingkan dengan baseline sederhana).
    2. *Evaluasi Jujur di Validation* (pakai `Macro-F1` / metrik sesuai masalah, bukan hanya `Accuracy`; jangan pernah memilih model lewat Test Set!).
    3. *Sesuaikan Kapasitas Model vs Ukuran Data* (pelajaran nyata `C2` 98K params mengalahkan `C5` 2,2M params yang overfit di 240 foto).
    4. *Hitung Ongkos Produksi & Interpretabilitas* (ukuran file, latency CPU, batas RAM cloud, kebutuhan Grad-CAM & Guardrail; gunakan *tie-break* pilih yang lebih ringan bila selisih `< 2 pp`).
  - **S37 — Kapan Perbaiki Data vs Kapan Ganti Model (*Decision Tree Praktis*):**
    - Panduan cepat (*Change One Thing at a Time*): kapan butuh tambah/seimbangkan data (*Data-Centric*, mis. latar ramai & blind spot Elsa/Sven), kapan atur hyperparameter (`LR`, `Dropout`, regularisasi), dan kapan baru perlu menambah kompleksitas arsitektur.
  - **S38 — Pesan & Bekal untuk Perjalanan Proyek Computer Science Selanjutnya:**
    - **5 Prinsip Emas CS Engineer:** *(1) Problem First, Code Second*, *(2) Reproducibility & Dokumentasi (`SEED`, `README`, `requirements.txt`, folder bersih)*, *(3) Jujur pada Data & Keterbatasan*, *(4) Bangun End-to-End v1 Dulu lalu Iterasi ke v2*, *(5) Tenang Membaca Error & Dokumentasi Resmi*.
    - **Peta Langkah Berikutnya di Computer Science:** Git & Software Engineering bersih → Data-Centric AI & Evaluasi Kritis → Sistem Produksi (Web/API/Monitoring) → Portofolio CS yang menceritakan *masalah → bukti → keterbatasan → demo live*.
  - **S39 — 3 Pesan Kunci & Closing P08 Half-Project 3** + **S40 — Referensi Resmi (`0.0 m`)**.

---

## 5. Rencana Eksekusi & Checkpoints

### Riwayat Checkpoint v1 (Selesai)
- [x] **`CP-0` s.d. `CP-6` (v1):** Arsitektur `P08 Half-Project 3`, aplikasi Streamlit 3-Tab awal, notebook 24 sel, dek 36 slide, validasi 6 Gerbang DoD, audit Playwright 0 overflow, & sinkronisasi portal/PWA (`PASSED 100%`).

---

### Checkpoint Upgrade v2 — Multi-Language (ID/EN/DE) & 4-Tab Dashboard (`CP-7` s.d. `CP-11`)

#### Checkpoint 7 — Bangun Modul `i18n.py` (ID / EN / DE) & Data Staging v2 (`CP-7`) ✅ DONE
- [x] Salin seluruh 13 artefak Train/Val/Test P07 ke `frozen-cnn-dashboard/artifacts/`.
- [x] Salin 40 foto nyata `dataset-final/test/<kelas>/*.jpg` (`1.57 MB`) ke `frozen-cnn-dashboard/test_images/`.
- [x] Tulis `frozen-cnn-dashboard/i18n.py` dengan 140 kunci terjemahan identik (`ID == EN == DE`) & lolos `verify_i18n_parity()`.

#### Checkpoint 8 — Upgrade `app.py` ke 4 Tab (`Home · Train · Validation · Test`) & Uji Live (`CP-8`) ✅ DONE
- [x] Perbarui `frozen-cnn-dashboard/app.py` menjadi 4 Tab + pemilih bahasa `ID / EN / DE` di sidebar:
  - [x] **Tab 1 (`Home`):** Upload / Kamera / 5 Contoh → Prediksi 5 karakter, Softmax bar, Guardrail, Letterbox, Grad-CAM.
  - [x] **Tab 2 (`Train`):** KPI Training, switcher Run A/B/Compare, kurva Train Loss/Acc per Epoch, jadwal LR, `class_weight`, & spesifikasi CNN.
  - [x] **Tab 3 (`Validation`):** KPI Validation, kurva Train vs Val Loss/Acc, diagnosis Good Fit vs Underfit, & perbandingan Model Selection `C1..C5` + Run A vs Run B.
  - [x] **Tab 4 (`Test`):** KPI keseluruhan + Bootstrap CI, Confusion Matrix & Per-Class F1 (filter Semua/Polos/Ramai), Simulator Threshold, & **Interactive Test Set Explorer (40 foto)** + Prediksi Live + Grad-CAM + Panel Analisis Output Otomatis.
- [x] Jalankan verifikasi Playwright live pada **ke-4 Tab** dan uji pergantian bahasa **`ID → EN → DE`** (`0` stException, `0` error konsol).
- [x] Tangkap screenshot HD terbaru (`ui_tab1_home.png`, `ui_tab2_train.png`, `ui_tab3_validation.png`, `ui_tab4_test.png`, `ui_tab4_explorer.png`, & `ui_lang_de.png`).

#### Checkpoint 9 — Sinkronisasi Notebook `half-code-project-3.ipynb` (`CP-9`) ✅ DONE
- [x] Perbarui `courses/deep-learning/scripts/sessions/P08/build_notebooks.py` agar mengemas `i18n.py`, `app.py` 4-Tab, seluruh 13 artefak Train/Val/Test P07, dan 40 foto `test_images/` ke `p08-deployment-app.zip`.
- [x] Eksekusi penuh `jupyter nbconvert --execute --inplace half-code-project-3.ipynb` (`exit 0`, paritas 140 kunci `ID == EN == DE` & batas GitHub `<25 MB` lulus).

#### Checkpoint 10 — Perbarui Aset & Dek Slide (`half-guideline-project-3.html`) (`CP-10`) ✅ DONE
- [x] Perbarui `_slides_part1.py`, `_slides_part2.py`, dan `presenter_notes.py` (40 slide · tepat `120.0` menit) agar 100% sinkron dengan:
  - [x] Arsitektur **4 Tab (`Home · Train · Validation · Test`)** & **3 Bahasa (`ID / EN / DE`)**.
  - [x] **Segmen Penutup Khusus (Request Peserta):** `S36` Tips & Trik Memilih Model, `S37` Data-Centric vs Ubah Model Decision Tree, & `S38` Pesan & Bekal Proyek Computer Science Selanjutnya (`timeless_ok = true`, `0` istilah non-CNN, `0` PII).

#### Checkpoint 11 — Rebuild Penuh, Audit Playwright & Sinkronisasi Portal (`CP-11`) ✅ DONE
- [x] Jalankan `python tools/build_session.py P08 --validate` hingga **`status: "PASSED"`** (`40` HTML / `47` PDF === `47` PPTX HD, `47/47` Speaker Notes).
- [x] Jalankan audit visual Playwright seluruh 40 slide (`0` overflow, `0` broken image, `0` JS error, `0` istilah non-CNN).
- [x] Perbarui `sessions.json`, `sw.js` (`halotech-pwa-v33`), `courses/deep-learning/README.md`, & `PROGRESS.md`.
