# P08 Half-Project 3 — Panduan Lokasi File & Tata Cara Lengkap (Model Deployment)

Panduan singkat ini menjelaskan **fungsi setiap file**, **lokasi input/output**, serta **tata cara menjalankan & men-deploy** dashboard 4-Tab (`Beranda · Training · Validasi · Pengujian`) dengan pilihan 3 bahasa (**🇮🇩 Indonesia · 🇬🇧 English · 🇩🇪 Deutsch**).

---

## 1. Peta Isi Folder `P08 Half-Project 3/`

| File / Folder | Fungsi Utama | Kapan Dipakai? |
|---|---|---|
| `half-guideline-project-3.html` | Slide presentasi interaktif (40 slide · 120 menit + 3 simulator & Q&A) | Dibuka di browser saat sesi kelas berlangsung. |
| `half-guideline-project-3.pdf` & `.pptx` | Ekspor statis 16:9 (`47` halaman/slide + Speaker Notes) | Untuk dibaca offline / bahan presentasi PowerPoint. |
| `half-code-project-3.ipynb` | Notebook Google Colab mandiri (`24` sel, `0` `# TODO`) | Diunggah & dijalankan di Google Colab (`Runtime → Run all`). |
| `FrozenVision/` | **Folder Web App FrozenVision Siap Deploy** (`66` file · `3.01 MB`) | Langsung dijalankan lokal atau di-upload ke GitHub / Hugging Face Spaces. |
| `workspace/FrozenVision.zip` | Arsip `.zip` hasil eksekusi notebook (`2.90 MB`, gitignored) | Paket siap ekstrak & dibagikan (isi sama dengan `FrozenVision/` + laporan benchmark). |
| `assets/P08/` | Grafik & screenshot HD untuk slide HTML | Aset internal slide (tidak perlu diubah). |

---

## 2. File Input yang Dibutuhkan di Google Colab (Asal & Lokasi)

Saat menjalankan `half-code-project-3.ipynb` di **Google Colab**, siapkan **2 file `.zip` berikut** (tidak perlu melatih ulang CNN!):

| File Input | Status | Asal File | Lokasi di Repo Lokal (jika memakai komputer ini) | Isi Penting yang Dipakai P08 |
|---|---|---|---|---|
| **`FrozenVision_model_results.zip`** *(atau `p07-model-results.zip`)* | **WAJIB** | Unduhan hasil akhir **P07 Half-Project 2** (`Sel 30`) | `courses/deep-learning/materials/P07 Half-Project 2/workspace/FrozenVision_model_results.zip` | `models/model_final.keras` (`1.19 MB`), `model_card.json`, log Train/Val (`02_model_selection.csv`, `03_training_history_runA/B.csv`), & laporan Test (`04_eval_report.json`, `04_test_predictions.csv`). |
| **`FrozenVision_dataset.zip`** *(atau `dataset_frozen_final.zip`)* | **Disarankan** *(Opsional)* | Unduhan hasil akhir **P06 Half-Project** | `courses/deep-learning/materials/P06 Half-Project/workspace/FrozenVision_dataset.zip` *(atau folder hasil P06 Anda)* | Menyediakan **5 foto contoh 1-klik** (Tab 1), **uji anti-skew 10/10** (`Sel 09`), dan **40 foto nyata Test Set Explorer** (Tab 4). *(Jika tidak diunggah, notebook tetap jalan tanpa error, namun Tab 4 tanpa pratinjau foto Test.)* |

> **Catatan Nama File Aman:** Notebook otomatis mengenali nama file baru maupun lama (`FrozenVision_model_results.zip` / `p07-model-results.zip` dan `FrozenVision_dataset.zip` / `dataset_frozen_final.zip`), termasuk jika browser menambahkan akhiran duplikat seperti `(1)`.

---

## 3. Tata Cara Menjalankan di Google Colab (Tanpa Instal Apa Pun di Laptop)

1. Buka [colab.research.google.com](https://colab.research.google.com/) → klik **File → Upload notebook** → pilih **`half-code-project-3.ipynb`**.
2. Pilih cara memasukkan file input (pilih **salah satu**):
   - **Cara A (Paling Mudah — Upload Langsung):** Biarkan `USE_GOOGLE_DRIVE = False` di **Sel 03** → klik **Runtime → Run all** → saat sampai di **Sel 04**, klik tombol **Choose Files** lalu pilih sekaligus **`FrozenVision_model_results.zip`** dan **`FrozenVision_dataset.zip`**.
   - **Cara B (Lewat Google Drive):** Unggah kedua file `.zip` tersebut ke Google Drive di dalam folder **`MyDrive/FrozenVision/`** → centang `USE_GOOGLE_DRIVE = True` di **Sel 03** → klik **Runtime → Run all**.
3. **(Opsional) Mencoba FrozenVision Live Langsung di Colab:**
   - Pada **Sel 19**, centang **`LAUNCH_COLAB_PREVIEW = True`** lalu jalankan sel tersebut.
   - Tunggu ~10–20 detik hingga muncul tombol biru **`Buka FrozenVision Live ↗`** (`https://*.trycloudflare.com`). Klik untuk mencoba 4 Tab + 3 bahasa (**ID / EN / DE**) langsung dari browser! *(Link ini aktif selama tab Colab masih menyala.)*
4. **Unduh Paket Final (`Sel 24`):**
   - Di akhir eksekusi, **`FrozenVision.zip`** otomatis terunduh ke komputer Anda (izinkan pop-up browser jika diminta; atau klik kanan file tersebut di panel *Files* kiri Colab → *Download*).

---

## 4. Tata Cara Menjalankan di Laptop Lokal (Windows / macOS)

Anda bisa memakai folder **`FrozenVision/`** yang sudah tersedia di folder ini, atau hasil ekstrak dari `FrozenVision.zip`:

```bash
# 1. Masuk ke folder aplikasi
cd FrozenVision

# 2. Pasang library (cukup sekali; otomatis tensorflow-cpu di Windows/Linux & tensorflow di macOS)
pip install -r requirements.txt

# 3. Jalankan aplikasi web Streamlit
streamlit run app.py
```
Browser otomatis membuka `http://localhost:8501`. Untuk menghentikan, tekan `Ctrl + C` di terminal.

---

## 5. Tata Cara Deploy Permanen Gratis ke Internet

### Jalur A (Utama · Paling Mudah · 0 Docker · 0 Terminal): **Streamlit Community Cloud**

1. **Siapkan folder `FrozenVision/`** (hasil ekstrak `FrozenVision.zip` atau langsung dari folder ini). Pastikan di dalamnya terlihat file `app.py`, `i18n.py`, `inference_utils.py`, `requirements.txt`, folder `models/`, `artifacts/`, `sample_images/`, `test_images/`, dan `.streamlit/`.
2. **Upload ke GitHub lewat Browser:**
   - Buka [github.com/new](https://github.com/new) → beri nama repo **`FrozenVision`** → pilih **Public** → klik **Create repository**.
   - Klik tautan **`uploading an existing file`** (atau tombol **Add file → Upload files**).
   - **Seret (drag-and-drop) seluruh isi di dalam `FrozenVision/`** ke kotak upload (`66` file, total `3.01 MB`, file terbesar `1.19 MB` — aman di bawah batas 100 file & 25 MB GitHub!).
   - Klik **Commit changes**.
   - *(Tip: Jika Anda menyeret folder `FrozenVision` utuh sehingga di GitHub path-nya menjadi `FrozenVision/app.py`, tidak masalah — cukup tuliskan `FrozenVision/app.py` pada langkah 3.)*
3. **Hubungkan di Streamlit Community Cloud:**
   - Buka [share.streamlit.io](https://share.streamlit.io/) → **Continue with GitHub**.
   - Klik **Create app** → pilih repositori `FrozenVision` → Branch `main` → **Main file path:** `app.py` *(atau `FrozenVision/app.py`)*.
4. **Wajib Atur Versi Python:**
   - Klik **`Advanced settings...`** → ubah **Python version** menjadi **`3.11`** *(sangat penting agar `tensorflow-cpu` terpasang mulus tanpa error)*.
5. **Klik `Deploy!`:**
   - Tunggu 2–3 menit sampai status berubah aktif → Anda langsung mendapatkan link permanen **`https://<nama-app>.streamlit.app`** yang bisa dibuka dari HP/laptop mana saja!

### Jalur B (Cadangan · 16 GB RAM Gratis · Anti-OOM): **Hugging Face Spaces (Docker SDK)**

Gunakan jalur ini jika ingin RAM super lega (**16 GB gratis**) atau portofolio di Hugging Face:
1. Buka [huggingface.co/new-space](https://huggingface.co/new-space) → isi nama Space **`FrozenVision`**.
2. Pilih **SDK: `Docker`** (template **Blank**) dan Hardware **`CPU basic · 2 vCPU · 16 GB RAM · Free`** → klik **Create Space**.
3. Buka tab **Files** → klik **+ Contribute → Upload files** → unggah seluruh isi di dalam `FrozenVision/` (termasuk **`Dockerfile`** port `7860` dan **`README.md`** yang sudah memiliki header YAML `sdk: docker`).
4. Klik **Commit changes to main** → tunggu tab *Logs* berubah `Building → Running` (3–5 menit) → Space **FrozenVision** live permanen!

---

## 6. Struktur Detail Isi `FrozenVision/` (`66` File · `3.01 MB`)

```text
FrozenVision/
├── app.py                     # Aplikasi utama Streamlit (4 Tab: Beranda, Training, Validasi, Pengujian)
├── i18n.py                    # Kamus 3 bahasa terpusat (140 kunci identik: ID / EN / DE)
├── inference_utils.py         # Preprocessing anti-skew (EXIF + Letterbox 512×512) + Grad-CAM
├── requirements.txt           # Daftar library lintas OS (streamlit>=1.50, tensorflow-cpu)
├── .streamlit/config.toml     # Tema visual terang HaloTech (#4285F4)
├── Dockerfile                 # Konfigurasi container Python 3.11 port 7860 (Hugging Face Spaces)
├── README.md                  # Header YAML Hugging Face + ringkasan cara jalan/deploy
├── models/
│   └── model_final.keras      # Model 100% CNN P07 (1.19 MB · 98.085 params)
├── artifacts/                 # 13 file laporan nyata P07 (Train, Validation, & Test)
├── sample_images/             # 5 foto contoh 1-klik untuk Tab 1 Beranda
└── test_images/               # 40 foto nyata Test Set (5 folder kelas · 1.57 MB) untuk Tab 4 Explorer
```
