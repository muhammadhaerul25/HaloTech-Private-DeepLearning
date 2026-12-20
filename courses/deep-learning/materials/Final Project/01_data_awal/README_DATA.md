# 01 · Data Awal — FrozenVision (`FrozenVision_raw.zip`)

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
