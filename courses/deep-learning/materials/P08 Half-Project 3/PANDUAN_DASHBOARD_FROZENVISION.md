# ❄️ FrozenVision — Panduan Penggunaan Aplikasi Dashboard

> **Versi PDF cetak rapi (5 halaman A4 bergambar):** buka **`00_PANDUAN_DASHBOARD_FROZENVISION.pdf`** (atau salinannya di `04_web_app/PANDUAN_DASHBOARD_FROZENVISION.pdf`).

**FrozenVision** adalah aplikasi web & dashboard analitik berbasis **100% Pure CNN** (`1.19 MB`, `98,085` parameter) untuk mengklasifikasikan 5 figur karakter Frozen (*Anna, Christoph, Elsa, Olaf, Sven*) sekaligus menelusuri performa *Training*, *Validation*, dan *Test Set* dalam **4 bahasa (`🇮🇩 Indonesia · 🇬🇧 English · 🇩🇪 Deutsch · 🇫🇷 Français`)**.

---

## 1. Panel Kontrol Sidebar (Sisi Kiri)
| Kontrol | Fungsi | Default |
|---|---|---|
| **🌐 Bahasa** | Mengubah 100% teks UI, judul grafik, tabel, & label kondisi latar (`Polos/Ramai` ↔ `Plain/Busy` ↔ `Schlicht/Unruhig` ↔ `Uni/Chargé`). | 4 Bahasa (`184` kunci) |
| **Info Model** | Menampilkan identitas model aktif, ukuran file, dan jumlah parameter. | `FrozenVision-CNN-v1` (`1.19 MB`) |
| **Batas Yakin / Threshold** | Slider `30%–85%` untuk mengatur ambang minimal *Guardrail*. | `50%` |
| **Fokus Grad-CAM** | Menampilkan peta panas visual (`relu_4`) area piksel yang paling memengaruhi CNN. | Aktif (`ON`) |
| **Input Letterbox 512×512** | Menampilkan gambar persegi `512×512` berbingkai hitam yang diterima CNN (*anti-skew*). | Mati (`OFF`) |
| **Batasan Closed-Set** | Expander ringkas mengenai batas 5 kelas karakter Frozen. | Terlipat rapi |

---

## 2. Panduan 4 Halaman (Tab) Dashboard

### Tab 1 — 🏠 Beranda (Live Classifier)
1. **Pilih sumber foto:**
   - **Contoh 1-Klik:** klik tombol nama karakter (*Anna, Christoph, Elsa, Olaf, Sven*) di bawah galeri mini.
   - **Upload Foto:** unggah file `JPG / JPEG / PNG` dari perangkat.
   - **Kamera:** potret langsung menggunakan kamera HP atau webcam.
2. **Baca Kartu Keputusan Guardrail:**
   - **Hijau (`YAKIN · ≥ Threshold`):** prediksi melampaui batas kepercayaan.
   - **Kuning (`TIDAK YAKIN · < Threshold`):** model ragu dan menahan tebakan demi keamanan.
3. **Baca 3 Visual:**
   - **Grad-CAM (`relu_4`):** warna merah/kuning menunjukkan area fokus piksel CNN (*indikasi kasar, bukan bukti kausal*).
   - **Grafik Probabilitas Softmax:** batang di kanan garis merah putus-putus berarti lolos *Guardrail*. Buka expander **Top-3** untuk rincian skor.
   - **Input Letterbox 512×512:** memastikan input produksi identik dengan tahap latih (*anti Training-Serving Skew*).

### Tab 2 — 🏋️ Training
- **4 Kartu KPI:** `240` foto latih (`182` Polos, `58` Ramai), arsitektur `C2 · 4-Blok GAP`, `44` epoch (terbaik `Epoch 32`), dan optimizer `Adam 1e-3`.
- **Pilihan Run:** bandingkan **`Run A · Tanpa Aug (★)`**, **`Run B · Augmentasi`**, atau **`Bandingkan A vs B`**.
- **Grafik:** Kurva *Train Loss & Accuracy* (garis vertikal = *Best Epoch*), jadwal penurunan *Learning Rate* (`ReduceLROnPlateau`), tabel *Bobot Kelas* (`class_weight`), dan expander spesifikasi layer CNN.

### Tab 3 — ✅ Validasi
- **4 Kartu KPI:** `63` foto validasi, `Val Accuracy 54.0%`, `Val Macro-F1 49.5%`, dan `Best Val Loss 1.1973` (*EarlyStopping* di Epoch 32).
- **Kurva Train vs Val:** membuktikan **Run A** (*Good Fit*) unggul atas **Run B** (*Underfitting*).
- **Seleksi 5 Kandidat (`C1–C5`):** membandingkan 5 variasi CNN murni; kandidat **`C2`** (hijau) menang dengan keseimbangan akurasi dan ukuran paling ringan.

### Tab 4 — 🧪 Pengujian (2 Mode Analisis)
Menampilkan evaluasi jujur pada **`40` foto Test Set seimbang 5/5 karakter** (`8` foto per karakter = `4` Polos + `4` Ramai):
- **KPI Utama:** Test Accuracy `37.5%`, Macro-F1 `30.9%`, Polos `50%` vs Ramai `25%`, Confidence Benar `52.1%` vs Salah `40.4%`.
- **Mode 1 (`🔬 Eksplorasi 40 Foto Test`):** filter berdasarkan *Karakter Asli*, *Kondisi Latar*, dan *Status Hasil* + tombol `◀ Sebelumnya / Berikutnya ▶`, Grad-CAM live, dan **Ringkasan Analisis Otomatis**.
- **Mode 2 (`📊 Matrix, F1 & Guardrail`):** toggle `Semua (40) / Polos (20) / Ramai (20)`, **Confusion Matrix 5×5** (diagonal = benar), **F1-Score per Karakter**, **Simulator Guardrail**, serta expander tabel lengkap Precision/Recall/F1 & keterbatasan v1.

---

## 3. Cara Menjalankan & Deploy Link Permanen (Fixed)

### A. Preview Cepat di Google Colab *(Link Temporary)*
Jalankan notebook di Google Colab lalu aktifkan `LAUNCH_COLAB_PREVIEW = True`. URL `https://*.trycloudflare.com` hanya aktif selama sesi Colab berjalan.

### B. Menjalankan di Laptop Lokal
```bash
cd 04_web_app/FrozenVision
pip install -r requirements.txt
streamlit run app.py
```

### C. Deploy Permanen Gratis *(Link Fixed 24/7)*
1. **Streamlit Community Cloud (`https://<nama>.streamlit.app`):**
   - Ekstrak `03_outputs/FrozenVision.zip` dan unggah isi folder `FrozenVision/` ke repositori GitHub baru.
   - Buka [share.streamlit.io](https://share.streamlit.io/) → **Create app** → pilih repo & `app.py` → di **Advanced settings** wajib pilih **Python 3.11** → **Deploy**.
2. **Hugging Face Spaces (`https://huggingface.co/spaces/<user>/FrozenVision` · 16 GB RAM Gratis):**
   - Buat Space baru di [huggingface.co/new-space](https://huggingface.co/new-space) dengan **SDK: Docker**.
   - Unggah seluruh isi folder `FrozenVision/` (sudah lengkap dengan `Dockerfile` dan header `README.md`).

---

## 4. Tips Foto Terbaik & Troubleshooting Cepat
- **Latar polos terang & posisi figurin tegak di tengah** memberi peluang prediksi paling akurat (akurasi Polos `50%` vs Ramai `25%`).
- **Status `TIDAK YAKIN`:** probabilitas berada di bawah batas *Threshold* (default `50%`) — bukan error, melainkan mekanisme pengaman *Guardrail*.
- **Error instalasi TensorFlow di Streamlit Cloud:** pastikan versi Python di *Advanced settings* adalah **`3.11`**.
- **Aplikasi Cloud masuk mode sleep:** cukup klik tombol **Yes, get this app back up!**; URL permanen tidak pernah berubah.
