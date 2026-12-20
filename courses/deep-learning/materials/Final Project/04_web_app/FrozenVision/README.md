---
title: FrozenVision
emoji: ❄️
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
---

# FrozenVision — 4-Tab Multi-Language AI Web & Dashboard (100% CNN)

**FrozenVision** adalah aplikasi web & dashboard klasifikasi 5 karakter figurin Frozen berbasis **100% Pure CNN** (`model_final.keras`, `1.19 MB`, `98.085` parameter), mendukung **4 bahasa (🇮🇩 Indonesia · 🇬🇧 English · 🇩🇪 Deutsch · 🇫🇷 Français)**.

## Fitur Utama (4 Halaman / 4 Tab)
1. **Tab 1 — Homepage (Live Classifier):** Upload foto, kamera HP (`st.camera_input`), atau pilih 5 foto contoh 1-klik → prediksi 5 karakter Frozen (`EXIF + Letterbox 512×512` anti *Training-Serving Skew*), **Confidence Threshold Guardrail**, & **Grad-CAM**.
2. **Tab 2 — Train:** Ringkasan data latih (`240` foto), arsitektur CNN, bobot kelas (`class_weight`), kurva **Train Loss & Accuracy per Epoch** (`Run A` vs `Run B`), dan jadwal penurunan **Learning Rate** (`ReduceLROnPlateau`).
3. **Tab 3 — Validation:** Ringkasan validasi (`63` foto), diagnosis **Train vs Validation Loss & Accuracy** (*Good Fit* vs *Underfitting*), serta perbandingan **Model Selection 5 Kandidat (`C1–C5`)**.
4. **Tab 4 — Test:** Metrik keseluruhan Test Set (`40` foto, Bootstrap CI 95%), Confusion Matrix & F1-Score, Simulator Guardrail, serta **Interactive Test Set Explorer (40 foto nyata)** lengkap dengan prediksi live, Grad-CAM, dan **Panel Analisis Output Otomatis**.

## 3 Cara Menjalankan & Deploy

### Opsi 1 — Preview Langsung di Google Colab (Tanpa Instal di Laptop)
- Jalankan notebook deployment di Google Colab, lalu centang `LAUNCH_COLAB_PREVIEW = True` pada **Sel 19**.
- Notebook otomatis menyalakan **FrozenVision** + Cloudflare Tunnel dan menampilkan tombol **`Buka FrozenVision Live ↗`** (`https://*.trycloudflare.com`).

### Opsi 2 — Menjalankan di Laptop Lokal (Windows / macOS)
```bash
cd FrozenVision
pip install -r requirements.txt
streamlit run app.py
```
*(File `requirements.txt` sudah memakai penanda OS otomatis: `tensorflow-cpu` di Windows/Linux dan `tensorflow` di macOS Apple Silicon.)*

### Opsi 3 — Deploy Permanen Gratis #1: Streamlit Community Cloud (Paling Mudah · 0 Docker · 0 Terminal)
1. Ekstrak **`FrozenVision.zip`** → buka isi folder **`FrozenVision/`** (`66` file, total `~3 MB`, file terbesar `1.19 MB` — aman upload browser GitHub `< 100` file & `< 25 MB`!).
2. Buat repositori publik baru di [GitHub](https://github.com/new) (mis. nama repo: **`FrozenVision`**) → klik **uploading an existing file** (`Add file → Upload files`) → drag seluruh isi di dalam `FrozenVision/` → klik **Commit changes**.
   - *(Tip: Jika menyeret foldernya utuh sehingga muncul `FrozenVision/app.py`, cukup tulis `FrozenVision/app.py` di kolom Main file path pada langkah 4.)*
3. Buka [share.streamlit.io](https://share.streamlit.io/) dan login dengan akun GitHub.
4. Klik **Create app** → pilih repositori **`FrozenVision`** → **Main file path:** `app.py` *(atau `FrozenVision/app.py`)*.
5. Klik **Advanced settings** → wajib pilih **Python version: `3.11`** (agar wheel `tensorflow-cpu` terpasang mulus!).
6. Klik **Deploy!** — tunggu 2–3 menit hingga URL permanen **`https://<nama-app>.streamlit.app`** aktif 24/7 dan bisa dibuka dari HP!

### Opsi 4 — Deploy Permanen Gratis #2: Hugging Face Spaces (Cadangan 16 GB RAM)
1. Buat Space baru di [huggingface.co/new-space](https://huggingface.co/new-space) dengan nama **`FrozenVision`**.
2. Pilih **SDK: Docker** (Blank) dan Hardware **CPU basic (2 vCPU · 16 GB RAM · Free)**.
3. Upload seluruh isi folder `FrozenVision/` (termasuk `Dockerfile` port `7860` & `README.md` ini).
4. Hugging Face otomatis membangun container dan menerbitkan URL publik **FrozenVision** Anda.
