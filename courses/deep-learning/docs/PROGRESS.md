# PROGRESS.md — Disney Deep Learning Course

## P01 — Understanding Images, Image Processing & EDA

### 1. Status Implementasi
- **Status:** **FINAL & SIAP DIGUNAKAN** untuk **P01** (pertemuan pembuka berdurasi 120 menit).
- **Aturan Sinkronisasi Utama (Single Source of Truth):** Ke-4 komponen utama per pertemuan berada dalam satu folder `materials/P01/`. File **HTML (`materials/P01/P01_understanding_images_processing_eda.html`) adalah sumber utama (main source)**. Setiap perubahan pada HTML wajib diikuti dengan pembaruan **PDF (`materials/P01/P01_understanding_images_processing_eda.pdf`)**, **Notebook (`materials/P01/P01_understanding_images_processing_eda.ipynb` & `solutions/`)**, dan **PPTX (`materials/P01/P01_understanding_images_processing_eda.pptx`)**.
- **Kebijakan Tampilan Waktu:** Seluruh materi (cover slide, PPTX, HTML interaktif, PDF, notebook, dan halaman web portal) bersifat *timeless* — **tidak mencantumkan tanggal, hari, maupun jam sesi (`datetime`)**.

### 2. Struktur & File Utama
- `docs/PLAN.md`, `docs/PROMPT_MASTER.md`, `docs/PROGRESS.md`, `docs/references/` — kurikulum, prompt master, catatan progres, dan referensi slide.
- `tools/slide_theme.py` — tema presentasi terinspirasi gaya konferensi Google I/O.
- `tools/make_sample_data.py` — generator dataset sintetis deterministik (`SEED=42`) di `data/sample/` (120 foto + `metadata.csv`) serta dataset asli **MNIST** di `data/mnist/` (`mnist.npz` penuh, 100 file `.png` asli `28×28` untuk kelas `0` s.d. `9`, 4 file `.png` variasi gaya tulisan tangan di `data/mnist/variants/`, `mnist_samples.json`, dan `metadata.csv`).
- `tools/build_slides_P01.py` — generator visualisasi Matplotlib/OpenCV (`materials/P01/assets/P01/`, termasuk `11_rgb_screen_display.png`, `12_color_channels_overview.png` & `mnist_grid_demo.png`) dan dek PPTX 29 slide (termasuk studi kasus asli MNIST `28×28`, visualisasi sub-pixel layar HP, pengantar visual Color Channels `1/3/4/5+`, 3 slide AI Fundamental, & 2 slide Referensi Belajar Mandiri).
- `tools/build_html_slides_P01.py` — generator dek presentasi web interaktif 59 slide (termasuk simulator Slide 08 default `Apel Merah + 1. Mata Manusia`, simulator interaktif 3 tahap layar HP Slide 09, Persistent Session Timer kanan atas slide, simulator interaktif MNIST `28×28` asli, 3 slide interaktif AI Fundamental di Bab 2 dengan pembanding variasi MNIST `'7'`, simulator interaktif Histogram Gelap/Silau Slide 33, simulator interaktif Brightness vs Contrast Slide 34, & 2 slide Referensi Video/Sumber Belajar) + PWA (`index.html`, `manifest.webmanifest`, `sw.js`).
- `tools/export_pdf_P01.py` — ekspor PDF vektor & gambar resolusi penuh via Chrome Headless (`80` halaman: `59` slide + ekspansi seluruh tab/kondisi interaktif AI Fundamental Slide 20–22 termasuk MNIST `'7'` + ekspansi 3 kondisi Histogram Slide 33 `Normal/Gelap/Silau` + ekspansi 4 kondisi Brightness/Contrast Slide 34 `Normal/Kontras Rendah/Kontras Tinggi/Gelap` + `9` pasang Q&A/kuis yang dipisah antara pertanyaan & jawaban).
- `tools/build_presenter_script_P01.py` — generator PDF Naskah & Poin Penjelasan Presentasi per Slide (`materials/P01/P01_presenter_script.pdf`), memecah seluruh `59` slide satu per satu lengkap dengan fokus utama, poin-poin penjelasan, panduan klik aksi interaktif/demo, kunci jawaban Q&A/kuis, serta kalimat transisi.
- `tools/build_notebooks_P01.py` — generator notebook peserta (`66` sel ramah pemula / *cell-by-cell breakdown* dengan komentar baris demi baris, 9 latihan `# TODO` terpisah + 9 sel `<details>` Hint & Jawaban + pengait Slide 08–13 + eksplorasi MNIST `28×28` + pembuktian kode AI Fundamental + daftar referensi belajar selaras Slide 50 & 58–59) dan notebook kunci jawaban (`57` sel).
- `tools/build_all.py` — orkestrator 1 perintah untuk menjalankan seluruh pipeline build P01.

### 3. Hasil Generasi Dataset Sampel (`data/sample/`)
- **Total file:** 120 file JPEG (5 kelas geometris: `lingkaran`, `persegi`, `segitiga`, `bintang`, `heksagon` × 2 kondisi: `polos`, `ramai` × 12 foto per kombinasi, ukuran `256 × 256`) + `metadata.csv`.
- **Kasus khusus terverifikasi:**
  - 1 file rusak (`segitiga/ramai/segitiga_ramai_12.jpg`, gagal `Image.verify()`).
  - 2 file duplikat identik SHA-256 (`lingkaran/polos/lingkaran_polos_01.jpg` dan `lingkaran/polos/lingkaran_polos_02.jpg`).
  - 2 file dengan tag EXIF `Orientation = 6` (`persegi/polos/persegi_polos_01.jpg` dan `bintang/ramai/bintang_ramai_01.jpg`).
- **Statistik terhitung dari 119 foto valid (Contoh data sampel):**
  - `polos` (n=60): rata-rata brightness = `228.11`, rata-rata contrast (std) = `45.21`, rata-rata edge density (Canny) = `0.0121`.
  - `ramai` (n=59): rata-rata brightness = `127.21`, rata-rata contrast (std) = `54.69`, rata-rata edge density (Canny) = `0.0853`.

### 4. Hasil Validasi Terakhir
- **HTML Slides (`materials/P01/P01_understanding_images_processing_eda.html`):** 59 slide (termasuk simulator Slide 08 default `Apel Merah + 1. Mata Manusia`, simulator interaktif 3 tahap layar HP Slide 09, simulator interaktif kerapatan pixel `4×4` s.d. `64×64` Slide 10, pengantar jenis Color Channels `1/3/4/5+` dengan ilustrasi contoh tiap channel di Slide 11, simulator interaktif MNIST `28×28` di Slide 13 dengan default angka `0` + mode `1. Gambar Tulisan`, fokus RGB di Slide 14–18, simulator AI Fundamental 1/3 Slide 20 default `1. Program Biasa` dengan pembeda visual tegas **Manusia vs Mesin (ML vs DL)**, AI Fundamental 2/3 Slide 21 default `1. Tengah` beserta MNIST `'7'`, AI Fundamental 3/3 Slide 22 berpanah ringkas, penomoran terarah **Issue #1–#3** pada Bab 3 EDA Slide 30–39 termasuk **simulator interaktif Histogram Gelap/Silau di Slide 33** dan **simulator interaktif Brightness vs Contrast + Boxplot 119 foto di Slide 34**, Persistent Session Timer di kanan atas slide, QA #3 di Slide 26, & 2 slide Referensi Belajar Mandiri), total speaker notes 120.0 menit, PWA cache `sw.js` (`dl-course-pwa-v5`).
- **PDF (`materials/P01/P01_understanding_images_processing_eda.pdf`):** 80 halaman (`16:9`), mencakup seluruh 59 slide + ekspansi seluruh state interaktif AI Fundamental (termasuk tab MNIST `'7'`), 3 state simulator Histogram Slide 33, 4 state simulator Brightness & Contrast Slide 34, + 9 pasang halaman Q&A/kuis terpisah.
- **PPTX (`materials/P01/P01_understanding_images_processing_eda.pptx`):** 80 slide (`16:9`, `2240×1260` 2× Retina HD, `16.11 MB`), diekspor langsung dari HTML sehingga **100% identik secara visual dan urutan halaman dengan HTML & PDF** (mencakup seluruh 59 slide + ekspansi tab AI Fundamental Slide 20–22, 3 state simulator Histogram Slide 33, 4 state simulator Brightness & Contrast Slide 34, serta 9 pasang halaman Q&A/Kuis), lengkap dengan *Speaker Notes* detail di seluruh 80 slide (`80/80`).
- **Notebook Kunci (`materials/P01/solutions/P01_understanding_images_processing_eda.ipynb`):** 59 sel (*cell-by-cell* ultra ramah awam, 5–15 baris per sel tanpa nested loop / merge rumit), seluruh 28 sel kode & `assert` lolos dieksekusi dengan `SMOKE_TEST=1` (termasuk Setup 3 tahap, Langkah 1 selaras Slide 08–13, eksplorasi dataset asli MNIST `28×28` selaras Slide 13, pemisahan RGB & Grayscale terpisah di Langkah 2, demo kode AI Fundamental & Letterbox `ImageOps.pad` + Normalization di Langkah 3 selaras Slide 20–29, 3 fungsi penyaring kamera HP terpisah di Langkah 4, EDA di Langkah 5, ekspor CSV/Boxplot & Mini-Challenge Slide 50 di Langkah 6, serta Referensi Slide 58–59).
- **Notebook Peserta (`materials/P01/P01_understanding_images_processing_eda.ipynb`):** 68 sel (*cell-by-cell* ultra ramah awam), 9 sel latihan `# TODO` terfokus (`1`, `2A`, `2B`, `3A`, `3B`, `4A`, `4B`, `4C`, `5`) + 9 `<details>` Hint & Jawaban, berjalan bersih 7 sel kode awal hingga sebelum sel `# TODO` pertama (`SMOKE_TEST=1`), selaras penuh dengan slide HTML/PDF/PPTX (`Slide 08–13`, `Slide 20–29`, `Slide 50`, `Slide 58–59`).

### 5. Catatan Font PPTX
- Font PPTX: `Poppins` (judul), `Roboto` (isi), `Roboto Mono` (kode/tag). Pasang ketiga font tersebut di komputer penyaji agar rendering PowerPoint/LibreOffice sesuai desain (tanpa fallback ke `Arial`).


---

## Standarisasi Arsitektur & Pipeline Materi (P01 → P02–P08)

### 1. Dokumen Standar & Penyelarasan Aturan
- **`docs/STANDAR_MATERI.md`** — SOP resmi penyusunan materi (HTML SSOT → PDF 16:9 + PPTX 16:9 HD 2× + Presenter Script PDF A4 + Notebook cell-by-cell + 6 Gerbang Validasi DoD + Registrasi Portal/PWA).
- **`AGENTS.md`** — Diselaraskan penuh dengan standar final P01 (penomoran aktif `P01–P08`, kebijakan *timeless*, HTML SSOT, `tools/core/`, `tools/build_session.py P{NN} --validate`).

### 2. Shared Engine Reusable (`tools/core/`) & CLI
- `tools/core/registry.py` — Registri metadata resmi sesi `P01–P08` (slug URL, slug file, fase, warna aksen, path output baku).
- `tools/core/html_shell.py` — Shell HTML5 standar (tema Google I/O, Slide Player Engine, keyboard shortcuts, Persistent Session Timer ber-namespace per sesi, Q&A/Quiz reveal, `@media print`, auto-numbering dinamis, serta helper pembatas bab & agenda).
- `tools/core/exporter.py` — Mesin ekspor generik berbasis Chrome Headless & Chrome CDP:
  - `export_pdf()` — PDF vektor `16:9` dengan dukungan kontrak deklaratif `window.SLIDE_PDF_EXPANDERS` + pemisahan otomatis Q&A/Kuis (Pertanyaan → Jawaban).
  - `export_pptx()` — PPTX `16:9` Retina HD (`2240×1260`) 100% identik PDF/HTML + Speaker Notes detail (`data-notes` + `SLIDE_EXPLANATIONS`).
  - `export_presenter_script()` — Naskah Pengajar A4 Portrait (1 slide dasar HTML = 1 halaman).
- `tools/core/notebook_builder.py` — Helper standar notebook *cell-by-cell* (Setup 3 tahap, Colab/Lokal, `SEED=42`, `SMOKE_TEST`, pasangan `# TODO` + `<details>` Hint & Jawaban).
- `tools/core/validator.py` — Validator 6 Gerbang DoD (HTML, Paritas PDF/PPTX, Presenter Script, Eksekusi Notebook Solusi & Peserta `SMOKE_TEST=1`, dan sinkronisasi Portal/PWA).
- `tools/build_session.py` — Orkestrator CLI tunggal (`python tools/build_session.py P{NN} --validate`).
- `tools/init_session.py` — Scaffolder otomatis kerangka sesi baru (`tools/sessions/P{NN}/` & `materials/P{NN}/`).

### 3. Uji Regresi P01 & Scaffold P02
- Perbaikan minor P01: angka counter `#page-jump` & judul HTML (`build_html_slides_P01.py`) kini otomatis sinkron dinamis (`59` slide, menggantikan sisa teks `60`).
- **Hasil Validasi 6 Gerbang P01 (`.venv\Scripts\python.exe tools/build_session.py P01 --validate-only`):** **PASSED 100%**
  - HTML: `59` slide, `28` aset lokal valid, `120.0` menit total `data-notes`, `timeless_ok = true`.
  - PDF & PPTX: `80` halaman PDF === `80` slide PPTX (`16:9`), Speaker Notes `80/80`.
  - Presenter Script: `59` halaman, `SLIDE_EXPLANATIONS` mencakup `59/59`.
  - Notebooks (`SMOKE_TEST=1`): Solusi (`59` sel) dieksekusi penuh **0 error**, Peserta (`68` sel, `9` `# TODO` === `9` `<details>` Hint) berjalan bersih hingga sebelum `# TODO` pertama.
  - Portal & PWA: `sessions.json`, `vercel.json`, dan `sw.js` terverifikasi sinkron.
- **Scaffold P02:** Kerangka `tools/sessions/P02/` (`build_assets.py`, `build_html.py`, `build_notebooks.py`, `presenter_notes.py`) dan folder `materials/P02/` telah dibuat dan siap diisi konten penuh P02 (*Teori Neural Network / ANN*).

### 4. Catatan Keputusan Arsitektur
- Kurikulum portal aktif tetap **P01–P08** (ekstensibel di `tools/core/registry.py` bila kelak ingin menambah slot P09 untuk Demo & Laporan).
- **PPTX HD Mirror dari HTML via Chrome CDP** ditetapkan sebagai standar permanen P02 dst.
- Skrip P01 eksisting dipertahankan agar tampilan final P01 tidak berubah, sambil terhubung penuh ke `tools/build_session.py` dan `tools/core/validator.py`.


---

## Dataset Proyek Utama (`data/frozen_v1/`) — Siap untuk P02–P08

- **Sumber Mentah (di-ignore Git via `data/*.zip`):** `data/dataset _frozen_v1.zip` (`166.63 MB`, 143 file `.HEIC` dari Apple iPhone 15 Pro Max di 1 folder datar `Frozen 1/`).
- **Skrip Konversi Deterministik:** `tools/prepare_frozen_dataset.py` (membutuhkan `pillow-heif`, sudah ditambahkan ke `requirements.txt`).
- **Hasil Konversi Siap Repo & Colab (`data/frozen_v1/`):**
  - **Total file:** `143` JPEG valid (`0` rusak, `0` duplikat SHA-256), ukuran total hanya **`9.66 MB`** (~17× lebih ringan dari arsip HEIC mentah), resolusi proporsional **`576 × 768`** (`3:4` portrait, EXIF terkoreksi).
  - **5 Kelas (`CLASS_NAMES`):** `anna` (`28`), `elsa` (`29`), `kristoff` (`28`), `olaf` (`28`), `sven` (`30`).
  - **2 Kondisi (`polos` vs `ramai`, 4 `sub_kondisi`, 7 `sesi_foto`):**
    - `polos` (`n = 102`, 71.3%): `mean_brightness = 143.44 ± 26.95`, `mean_contrast = 36.06`, `mean_edge_density = 0.0434` (`576×768`).
    - `ramai` (`n = 41`, 28.7%): `mean_brightness = 116.81 ± 27.04`, `mean_contrast = 45.92`, `mean_edge_density = 0.0535` (`576×768`).
  - **Artefak Metadata:** `data/frozen_v1/metadata.csv` & `data/frozen_v1/dataset_summary.json` (dibaca dinamis oleh seluruh slide & notebook mulai P02 dst. agar tetap aman saat foto ditambah di versi berikutnya).
- **Kebijakan Penggunaan Visual:** Disetujui peserta untuk di-commit ke repo dan dipakai langsung sebagai contoh gambar nyata di slide HTML/PDF/PPTX dan notebook P02–P08.


---

## P02 — Teori Neural Network (ANN)

### 1. Status Implementasi
- **Status:** **FINAL & SIAP DIGUNAKAN** untuk **P02** (dibangun 100% memakai arsitektur standar `tools/core/` + dataset proyek nyata `data/frozen_v1/`).
- **Transisi P01 → P02 → P03:** Dimulai dari titik akhir P01 (matriks piksel `0.0–1.0`) + perkenalan langsung galeri 5 karakter **Disney Frozen** (`anna, elsa, kristoff, olaf, sven`, `polos` vs `ramai`), naik bertahap dari 1 neuron → MLP `28×28` → eksperimen *Flatten* foto Frozen (`>19,2 juta` bobot di 1 layer) sebagai jembatan alami menuju **P03 (CNN Fundamentals)**.

### 2. Struktur File & Artefak P02
- **Kode Sumber Modular (`tools/sessions/P02/`):**
  - `build_assets.py` — menghasilkan 8 thumbnail foto Frozen nyata (`thumb_*.jpg`), 5 grafik Matplotlib (`01_frozen_gallery_5classes.png` s.d. `05_flatten_frozen_visual.png`), serta `p02_data.json` dinamis dari `data/frozen_v1/`.
  - `build_html.py` — dek HTML5 interaktif 59 slide memakai `tools/core/html_shell.py`, dengan **6 simulator interaktif** terdaftar di `window.SLIDE_PDF_EXPANDERS` (Kalkulator 1 Neuron Frozen dengan kondisi AKTIF Elsa & TIDAK AKTIF Anna, Lab Aktivasi `ReLU/Sigmoid/Tanh`, Simulator `Softmax` 5 Karakter Frozen, Simulasi `Gradient Descent` & `Learning Rate`, Evaluasi Kurva `Loss` Train vs Val, dan Kalkulator Ledakan Bobot `Flatten`).
  - `presenter_notes.py` — `SLIDE_EXPLANATIONS` lengkap & mendalam (4–5 poin terstruktur per slide: Tujuan, Naskah/Panduan Demo, Interaksi/Sorotan Visual, Transisi) untuk seluruh `59` slide.
  - `build_notebooks.py` — notebook peserta & kunci jawaban *cell-by-cell* memakai `tools/core/notebook_builder.py`.
- **Keluaran Tervalidasi (`materials/P02/`, Final — Istilah Asli + Penjelasan Sederhana + Audit 80 Halaman):**
  - `materials/P02/P02_neural_network_ann.html` — **59 slide** (`120.0` menit exact `data-notes`, `timeless_ok = true`, `29` aset lokal valid, istilah teknis asli dengan penjelasan sederhana, serta **Slide 58–59 Referensi Belajar Mandiri berisi 16 kartu video YouTube/dokumentasi klik-langsung terverifikasi + Rute Maraton ±2 Jam** setara P01).
  - `materials/P02/P02_neural_network_ann.pdf` — **80 halaman** (`16:9`, `9.54 MB`), ekspansi penuh 6 simulator + pemisahan Pertanyaan → Jawaban pada seluruh Q&A, Mini-Challenge, & Kuis; 0 tumpang-tindih teks/SVG/kanvas.
  - `materials/P02/P02_neural_network_ann.pptx` — **80 slide** (`16:9` Retina HD `2240×1260`, `13.74 MB`), 100% identik HTML/PDF + Speaker Notes detail di seluruh `80/80` slide.
  - `materials/P02/P02_presenter_script.pdf` — **59 halaman** A4 Portrait (`8.28 MB`), 1 slide = 1 halaman (`59/59` naskah pengajar detail tercakup).
  - `materials/P02/P02_neural_network_ann.ipynb` — Notebook peserta (`52` sel, `8` `# TODO` === `8` `<details>` Hint & Jawaban, seluruh rujukan nomor slide tersinkron penuh ke 59 slide termasuk Sel 50 → Slide 49).
  - `materials/P02/solutions/P02_neural_network_ann.ipynb` — Notebook kunci (`44` sel), lolos eksekusi nyata TensorFlow 2.21 / Keras 3.15 dengan `SMOKE_TEST=1` (termasuk training MLP pada `data/frozen_v1/` & ekspor `results/p02_lr_activation_compare.png` dan `results/p02_mlp_parameter_comparison.csv`).

### 3. Hasil Validasi 6 Gerbang DoD & Integrasi Portal/PWA
- **Perintah:** `.venv\Scripts\python.exe tools/build_session.py P02 --validate` → **PASSED 100%** (termasuk verifikasi visual lembar kontak seluruh slide terdampak & Presenter Script A4).
- **Aturan Gaya Baru (dicatat di `AGENTS.md` untuk P02–P08):** Selalu pakai istilah teknis asli (*Neuron, Layer, ReLU, Softmax, Conv2D, Feature Map*, dll.) tanpa julukan rekaan, lalu sederhanakan penjelasannya dengan bahasa Indonesia sehari-hari.
- **Portal & PWA:** `sessions.json` (`P02` berstatus `available` + 5 tautan lengkap), `vercel.json` (rewrite `/p2` & `/p02`), `sw.js` (`dl-course-pwa-v6` + precache HTML P02), dan `requirements.txt` (`tensorflow>=2.16.0`) telah diperbarui.


---

## Redesign P02 → Computer Vision 101 (Aktif)

### 1. Keputusan Redesign & Usulan Perubahan `docs/PLAN.md` (Tanpa Mengedit `PLAN.md`)
- **Alasan:** Menata ulang P02 menjadi **Computer Vision 101** dengan alur besar → kecil → membangun ulang dari bawah (*AI vs ML vs DL → 4 Task Computer Vision → Bedah Neural Network dari 1 Neuron sampai MLP, Forward Pass, & Intuisi Training → Teaser Arsitektur CV*).
- **Pengarsipan Materi Lama:** Kode sumber P02 lama (*Teori Neural Network / ANN*) diarsipkan di `tools/sessions/_archive_P02_ann/` agar detail aktivasi (`ReLU/Sigmoid/Tanh`), `Loss`, `Learning Rate`, dan `Overfitting` dapat dipakai ulang saat menyusun **P03**.
- **Usulan Perubahan Kurikulum (`PLAN.md` tidak diubah langsung):**
  - **P02** menjadi *Computer Vision 101* (`P02_computer_vision_101.*`), mencakup Bab 1 (AI/ML/DL), Bab 2 (Classification, Object Detection, Instance Segmentation + beda singkat Semantic, Object Tracking), Bab 3 (Neuron → Input Layer `H×W×C` → Output Layer → 1 Neuron Input ke 5 Output → Hidden Layer → Forward Pass 4 piksel nyata Elsa → Loss/Gradient Descent/Backprop intuitif), Bab 4 (Teaser MLP → CNN → ResNet → MobileNetV2), Bab 5 (Hands-On MLP kecil + Mini-Challenge + Kamus + Kuis 5 soal).
  - **P03** diusulkan menjadi *Training Neural Network & Konvolusi (CNN)* — fokus pada pendalaman training (aktivasi, loss, learning rate, overfitting) dan konvolusi 2D (kernel, stride, padding, pooling, feature map), tanpa mengulang Task CV yang sudah tuntas di P02. Deskripsi P03 di `sessions.json` dan `tools/core/registry.py` telah diselaraskan.

### 2. Artefak Terbangun (`materials/P02/` & `tools/sessions/P02/`)
- **Aset Visual & Data Nyata (`materials/P02/assets/P02/`):** 8 thumbnail foto Frozen nyata (`thumb_*.jpg`), 11 grafik deterministik (`01_frozen_gallery_5classes.png` s.d. `06_mlp_vs_cnn_preview.png`, termasuk siluet *mask* OpenCV Bab 2, `03a_one_pixel_one_neuron.png` zoom piksel `8×8` Elsa → 1 Neuron, serta `03_flatten_frozen_visual.png` dengan kapsul lingkaran Neuron `x₁..x₁₅₀₅₂₈`), dan `p02_data.json` dinamis dari `data/frozen_v1/` (`143` foto, `102` polos, `41` ramai, 9 piksel `3×3` Elsa untuk animasi Flatten, dan 4 piksel `2×2` Elsa untuk Forward Pass).
- **Dek HTML5 SSOT:** `materials/P02/P02_computer_vision_101.html` — **57 slide** (Cover kolase Bento 1+4 lima karakter asli Frozen, Slide 02 gabungan *Agenda & Learning Goals*, Bab 1 dilengkapi *AI vs Bukan AI* & *ML Klasik vs Deep Learning*, Bab 2 diperbarui menjadi peta 4-panel + *Semantic and Instance Segmentation* + visual nyata Elsa/Olaf + ekspansi Latihan Slide 17, Bab 3 dibuka dengan alur mulus **Slide 20 (1 Piksel → 1 Neuron) → Slide 21 (Animasi Motion 60fps Interaktif `Flatten` 9 piksel nyata Elsa dari kiri→kanan, atas→bawah → `Input Layer`) → Slide 22 (`Input Layer` RGB `H×W×C`) → Slide 23 (Skala Nyata `150.528` Neuron)**), `10` simulator/animasi interaktif (`8` terdaftar di `window.SLIDE_PDF_EXPANDERS`), `6` Q&A Reveal, `1` Kuis 5 Soal Reveal, total `data-notes` = **`120.0` menit**, `timeless_ok = true`, `39` aset lokal terverifikasi, seluruh tautan referensi berasal dari `docs/PLAN.md` (sumber belum diverifikasi berlabel `[CEK LINK]`).
- **Ekspor Sinkron:**
  - `materials/P02/P02_computer_vision_101.pdf` — **79 halaman** (`16:9`, `10.88 MB`, termasuk 2 frame animasi Flatten: *mid-flight* & *9/9 selesai*).
  - `materials/P02/P02_computer_vision_101.pptx` — **79 slide** (`16:9` Retina HD `2240×1260`, `15.53 MB`), Speaker Notes **`79/79`**.
  - `materials/P02/P02_presenter_script.pdf` — **57 halaman** A4 Portrait (`9.19 MB`), `SLIDE_EXPLANATIONS` mencakup **`57/57`**.
- **Notebook Hands-On:**
  - `materials/P02/P02_computer_vision_101.ipynb` — Peserta (`47` sel, `8` `# TODO` === `8` `<details>` Hint & Jawaban, rujukan slide tersinkron ke `57` slide).
  - `materials/P02/solutions/P02_computer_vision_101.ipynb` — Kunci (`39` sel, `0` `# TODO`, seluruh `17` sel kode lolos AST syntax check & sel NumPy/dataset Langkah 1–3 lolos seluruh `assert`).
- **Portal & PWA:** `tools/core/registry.py`, `sessions.json` (`P02` + deskripsi `P03`), `vercel.json` (`/p2` & `/p02`), dan `sw.js` (`dl-course-pwa-v7`) telah diperbarui dan terverifikasi sinkron. `tools/core/validator.py` diperbarui memakai `python -m nbconvert` agar tidak bergantung pada `jupyter-nbconvert.exe` di PATH Windows.

### 3. Status Validasi & Pembaruan Interaktif Bab 3 (56 Slide — Terverifikasi Penuh)
- **Peningkatan Visual & Animasi Interaktif Bab 3:**
  - **Slide 20 (1 Piksel → 1 Neuron):** Sorotan `8×8` dipindahkan ke piksel biru nyata pada gaun Elsa `(4, 2)` (`gray = 0.45`, `RGB [108, 112, 143]`).
  - **Slide 21 (Animasi `Flatten` 4×4):** Ditingkatkan ke `4×4` (`16` piksel warna asli gaun Elsa `thumb_elsa_flatten.jpg`), panah penghubung `Bagi 4×4 →` dari foto ke grid, dan penjajaran judul tanpa nomor.
  - **Slide 22 (`Input Layer: Tinggi × Lebar × Channel`):** Fokus penuh ke dataset Frozen (`64×64×1`, `64×64×3`, `224×224×3` + slider `H=W` & `Ch`), pita `03c_elsa_flatten_strip.png` nyata, serta **animasi 60fps per-piksel *zero-reflow*** (`8×8` grid piksel nyata Elsa, `▶ Putar`, `⏭ +1 Piksel`, `↺ Reset`, plus klik kotak piksel mana saja di Foto Elsa & lacak balik neuron Input Layer).
  - **Slide 23 (`Input Layer & Output Layer`):** Digabung menjadi 1 slide visual proporsi corong (*Input Layer* jauh lebih banyak dari *Output Layer*) + 4 kartu penjelasan bernomor + **animasi 60fps sangat detail** (*pixel-by-pixel → neuron-by-neuron → koneksi neuron-by-neuron `w` → Output Layer → Hasil Klasifikasi*, plus klik langsung piksel foto, neuron Input `x₁..x₁₅₀.₅₂₈`, dan neuron Output `y₁..y₅`).
  - **Proporsi Corong & Kerapian Global:** Proporsi *Input Layer* > *Output Layer* diselaraskan pada Slide 23, 25, & 28; kicker disederhanakan menjadi `BAB NN · <TOPIK>`; `tools/core/exporter.py` diperbaiki agar ekspor PPTX selalu 100% *opaque* (menonaktifkan animasi fade-in CSS saat tangkap CDP).
- **Lolos Penuh 6 Gerbang Validasi (`python tools/build_session.py P02 --validate`, termasuk `SMOKE_TEST=1` TensorFlow/Keras):**
  - HTML (`56` slide, `41` aset lokal, `120.0` menit, `timeless_ok = true`),
  - PDF & PPTX 16:9 (`79/79` halaman/slide cocok, `79/79` Speaker Notes),
  - Presenter Script (`56/56` halaman A4 Portrait),
  - Notebook (`47` sel peserta dengan `8` `# TODO` === `8` Hint, `39` sel solusi, `solution_smoke_executed = true`, `student_prefix_executed = true`),
  - Portal & PWA (`sessions.json`, `vercel.json`, `sw.js` versi `dl-course-pwa-v8`).

### 4. Pembaruan Fullscreen Engine, Animasi Slide 20, & Slide 24 Simulasi Training Matematis (57 Slide — Terverifikasi Penuh)
- **Optimasi Mode Fullscreen (`tools/core/html_shell.py`, `tools/core/exporter.py`, `sw.js` → `dl-course-pwa-v9`):**
  - Seluruh dek kini dirender di atas panggung kanonik `1152×648` (`16:9`) dalam `#stage-scaler` dengan penskalaan GPU `transform: scale(...)` (`fitStage()` pada `load`, `resize`, `fullscreenchange`, tombol `F`, dan `F11`) — mengisi 100% layar `1920×1080` proporsional tanpa distorsi; bar `#controls` terkunci 1 baris rapi di tengah bawah (`width: max-content; white-space: nowrap; opacity: 0.08`, hover `1.0`).
- **Peningkatan Visual & Interaktif P02:**
  - **Kicker Bab 2 & Penutup:** Dirapikan menjadi format seragam `BAB 02 · <TASK>` (`IMAGE CLASSIFICATION`, `OBJECT DETECTION`, `IMAGE SEGMENTATION`, `OBJECT TRACKING`), `BAB 05 · ISTIRAHAT & HANDS-ON`, dan `REFERENSI BELAJAR · BAGIAN 1/2`.
  - **Slide 20 (`Dimulai dari 1 Neuron`):** Diganti dari gambar statis menjadi **animasi interaktif 60fps 3 tahap** (`Zoom Piksel` → grid nyata `8×8` Elsa yang bisa diklik langsung → `Ambil 1 Piksel` → *morph* kotak ke lingkaran biru `3. 1 Neuron`, default piksel biru gaun Elsa `Baris 5, Kol 3 · 0.42`).
  - **Slide 23 (`Input Layer & Output Layer`):** Label pil kuning ditetapkan ke **`Kalkulasi probabilitas kelas`**, dilengkapi kotak **`Aturan Kunci (MLP · Klasifikasi Multi-Kelas)`** yang presisi secara ilmiah (`Ukuran piksel × channel (H×W×C)` → Input Layer; `Jumlah kelas gambar` → Output Layer, dengan catatan biner 1 neuron Sigmoid).
  - **Slide 24 (`Simulasi Training: Bagaimana Neural Network Mengenali Gambar?`):** Dilengkapi training Softmax Regression nyata ber-L2 (`l2 = 0.0005`) pada 5 foto figurin Frozen dengan **6 fitur piksel murni** (`Merah R, Hijau G, Biru B, Piksel Atas, Piksel Bawah, Kontras` > 5 neuron output agar proporsi corong *Input > Output* tetap terjaga, jembatan eksplisit dari `150.528` piksel), node **`+1 · Bias (b)`** terpisah bebas tabrakan, legenda warna hijau/merah *weight*, animasi 4 tahap + **`⏭ +1 Tahap Hitung`**, matematika 100% eksak bisa dicek kalkulator (`W` & `b` bulat 1 desimal + unshifted Softmax `e^z / Σe^z`), dan tampilan **`Target 100% vs Prediksi → Error`** pada Tahap 4!
  - **Trilogi Zoom-In Slide 24 → 25 → 26 → 27 & Penyeragaman Kontrol (`▶ Play` / `■ Stop` / `↺ Reset`):** Dek lengkap **`59` slide** (setara P01) dengan total `data-notes` tetap **`120.0` menit**. Ketiga slide setelah Slide 24 kini terhubung mulus lewat strip **`📍 Posisi di Slide 24`** dengan angka **100% identik Slide 24**: (1) **Slide 25** (*Zoom-In Tahap A: Weight + Bias* — diagram kabel & perkalian `× w = hasil` per karakter + 2 slider fokus *Weight Utama* & *Bias*), (2) **Slide 26** (*Zoom-In Tahap B: Activation Function* — diagram pipa `Hasil Tahap A (z) → Mesin ReLU / Sigmoid / Softmax → Output Akhir` + slider live `Geser z`), dan (3) **Slide 27** (*Zoom-In Output Akhir* — diagram 3 kolom `Hasil Tahap B (5 Probabilitas Softmax) → Argmax & Confidence vs Ambang Yakin → Evaluasi vs Label Asli (Error & Cross-Entropy Loss)` across mode `1. Terlatih`, `2. Ragu (Tipis)`, & `3. Acak (Belum Latih)`). Seluruh 8 simulator interaktif (Slide 20–27) memakai label tombol seragam **`▶ Play` / `■ Stop` / `↺ Reset`** dan terdaftar penuh di `window.SLIDE_PDF_EXPANDERS`.
  - **Ultimate Slide 29 (`Simulasi Full Neural Network End-to-End`), Slide 28 (`Siklus Belajar Utuh`), Hierarki `Tahap 1–5`, Motion `4×4` Slide 21, Sinkronisasi Kartu `.sync-card` (`Slide 20–29`), & Penyeragaman `150.528` Neuron + Triplet RGB Lengkap (`Slide 22–25`):**
    - Seluruh Bab 3 memiliki penomoran bertahap runtut di kicker & strip kontinuitas (**`Tahap 1` S20 → `Tahap 2.1` S21 → `Tahap 2.2` S22 → `Tahap 3` S23 → `Tahap 4` S24 → `Tahap 4.1` S25 → `Tahap 4.2` S26 → `Tahap 4.3` S27 → `Tahap 5` S28 → `Simulasi Full Neural Network End-to-End` S29**).
    - **Slide 20** dirapikan label `1–4` sejajar di atas + perbesaran 1:1 foto & grid `8×8` (`172×172px`); **Slide 21** memiliki foto `218×218px` sejajar 1:1 dengan grid `4×4` + motion 2-fase 60fps; **Slide 22–25** seragam penuh menampilkan triplet RGB lengkap pada piksel awal (`x₁..x₃`) maupun piksel akhir (`x₁₅₀.₅₂₆..x₁₅₀.₅₂₈`, elipsis **`+150.522`** neuron).
    - **Slide 20–29** dilengkapi koreografi kartu penjelasan aktif (`.sync-card`) yang otomatis terangkat, menyala sesuai warna tahap, dan menampilkan lencana `● AKTIF` mengikuti proses animasi.
    - **Ultimate Slide 29 (`Simulasi Full Neural Network: End-to-End Tahap 1–5` — Tanpa *Hidden Layer* + Mode `▶ Full 8 Epoch`):** menjalankan **model 1-layer nyata `150.528 → 5 Softmax` (`752.645` parameter)** terlatih langsung 8 epoch melewati kelima foto Frozen (`data/frozen_v1/` via SGD NumPy nyata), tanpa istilah *Hidden Layer* karena belum diperkenalkan di Bab 3. Dilengkapi tombol **`▶ Full 8 Epoch`** yang mensimulasikan **semua 5 karakter (`Anna → Elsa → Kristoff → Olaf → Sven`) secara bergantian selama 8 Epoch penuh** (`40` langkah training) dengan lencana status live `A E K O S`, kurva *Mean Loss* real-time (`1.70 → 0.21`), perubahan akurasi `0/5 → 1/5 → 3/5 → 4/5 → 5/5 Yakin (≥74%)`, gelombang merah *Backpropagation*, serta tombol **`▶ 1 Foto`**, **`⏭ +1 Tahap`**, dan slider `Epoch 1–8`.
    - **Pemindahan Bab 4 (`Arsitektur Neural Network untuk CV`) ke P03, Cover Evaluasi & Hands-On, Opsi Kuis Klik Hijau/Merah, & Penghapusan Mention Istirahat (`42` Slide):**
      - Sesuai permintaan pengguna, Bab 4 (*Arsitektur Neural Network untuk CV* — 5 slide) disembunyikan secara *reversible* (`HIDE_BAB4_ARCH = True` di `tools/sessions/p02_teori_neural_network/build_html.py`) dan dipindahkan ke **P03** (`Arsitektur Neural Network & Konvolusi (CNN)` di `tools/core/registry.py` & `sessions.json`).
      - Judul resmi, folder, dan seluruh file P02 diperbarui menjadi **`p02_teori_neural_network`** (`materials/p02_teori_neural_network/p02_teori_neural_network.*`, `p02_teori_neural_network_presenter_script.pdf`, dan kode sumber di `tools/sessions/p02_teori_neural_network/`), tersinkron penuh dengan `tools/core/registry.py`, `sessions.json`, `vercel.json` (`/p2`, `/p02`), dan `sw.js` (`dl-course-pwa-v10`).
      - Setelah **Bab 3 (Slide 19–29)** langsung masuk **Slide 30 (Cover kuning: `Kuis, Kamus Istilah & Referensi`)** → **Slide 31 (Kuis 5 Soal — Q5 tentang Backpropagation & Gradient Descent `1.70 → 0.21`)** → **Slide 32 (Kamus Istilah 12 kartu)** → **Slide 33–34 (Referensi Belajar Mandiri 1/2 & 2/2)** → **Slide 35 (Cover biru: `Hands-On: Praktik Neural Network`)** → **Slide 36–41 (Hands-On Langkah 1–6)** → **Slide 42 (3 Poin Utama — Penutup)**. Slide Mini-Challenge & Closing lama dihapus dari dek aktif, dan seluruh penyebutan *istirahat 5 menit* dihapus bersih (`0` kemunculan di HTML & `presenter_notes.py`).
      - Seluruh slide Tanya-Jawab pilihan ganda (**Slide 04, 10, 18**, standar di `tools/core/html_shell.py`) mendukung klik langsung opsi `A/B/C` dengan umpan balik hijau (`✓ Tepat!`) / merah (`✕ Belum tepat`) sebelum tombol *Lihat Jawaban & Penjelasan* diklik.
      - **Peningkatan Menyeluruh Slide 30–42 & Penyelarasan Penuh Model 1-Layer (`42` Slide Final):**
        - **Penghapusan Istilah Prematur:** Seluruh penyebutan *Hidden Layer*, *MLP*, `Dense(64)`, dan `19,27 juta parameter` dihapus total dari **Slide 02**, **Slide 30–42**, footer (`short_title` di `tools/core/registry.py`), `presenter_notes.py`, dan **`build_notebooks.py`** agar 100% sinkron dengan teori **Neural Network 1-Layer** Bab 1–3 (`61.445` param pada `64×64×3` dan `752.645` param pada `224×224×3`). Eksperimen opsional notebook (`# TODO 8`) diperbarui menjadi perbandingan **Learning Rate (`0.0001` vs `0.001` vs `0.01`)**.
        - **Slide 30 & 35 (Cover Evaluasi & Cover Hands-On):** Dilengkapi ilustrasi geometris halus, **3-Step Roadmap Strip** (Slide 30), serta **6-Step Pipeline Preview & Environment Badge** (Slide 35) dengan kontras tinggi.
        - **Slide 31–35 (5 Slide Kuis Terpisah Berilustrasi · 1 Soal/Slide):** Kuis 5 soal dipecah menjadi 5 slide penuh masing-masing berdurasi `1 menit` (`5.0 menit` total, dek menjadi **`46` slide**), dilengkapi stepper `Soal 1..5`, opsi klik `A/B/C` (langsung hijau/merah), penjelasan menyeluruh (mengapa jawaban tepat & mengapa pengecoh keliru), serta **ilustrasi visual khusus untuk pertanyaan & jawaban** (Diagram Venn AI⊃ML⊃DL + Frozen, Classification vs Detection nyata, Breakdown 3 Channel RGB `30.000` neuron, Bar Softmax 5 karakter Frozen `100%`, & Kurva Loss/Gradient Descent).
        - **Slide 36 (Kamus Istilah):** Diubah menjadi **2-Column Grouped Dictionary List** (Kiri: Bab 1 & Bab 2 · Kanan: Bab 3), dilengkapi **kotak cari cepat (`Cari istilah...`)**, tombol filter **`Semua / Bab 1 / Bab 2 / Bab 3`**, serta tombol lompat slide langsung (`S08 ↗`–`S29 ↗`).
        - **Slide 37–38 (Referensi Materi 1/2 & 2/2 — 100% Bab 1, Bab 2 & Bab 3):** Memakai istilah seragam **Referensi Materi**, grid `2×3` penuh tanpa ruang kosong di tengah (`minmax(0, 1fr)`), dan seluruh 12 tautan `docs/PLAN.md` disesuaikan khusus materi P02 (Bagian 1: Bab 1 AI/ML/DL & Bab 2 Tugas CV + Pillow; Bagian 2: Bab 3 Teori Neural Network, TensorFlow Playground, Keras Sequential & Adam) — tanpa kebocoran materi P03/P04 (CNN/ResNet/MobileNetV2).
        - **Hands-On Visual-First & Mikro-Task (`Tahap 0 → 5.4`, Slide 39–45 & Notebook):** Dirancang ulang khusus untuk pemula non-IT — kode plotting dipisah ke **Alat Visualisasi Siap Pakai** sehingga tiap sel kerja cuma **3–6 baris** tanpa `np.dot`/`for` loop rumit, dan setiap tahap langsung memunculkan visual nyata dari `data/frozen_v1/` (**Foto → Grid `8×8` Angka → Zoom Piksel `[4,2]` → Pita 1D Flatten → Timbangan Neuron/ReLU/Softmax → Model Bayi Epoch 0 → Kurva Loss/Akurasi 20 Epoch (`2.41 → 1.04`, `65.7%`) → Before vs After (`2/5 → 4/5`) & Peta Fokus Bobot `ΔW`**). Ke-6 slide Hands-On (Slide 40–45) menampilkan langsung gambar output nyata hasil `build_assets.py`.
        - **Slide 46 (Grand Finale 3 Poin Utama):** Dirapikan perataan atas pada 3 kartu gelap berpil bagian bawah + **Finale Banner** berisikan pengingat referensi Slide 37–38.
    - **Pelengkapan Topik Inti Bab 3 & Pembersihan Total Istilah *Hidden Layer*/*MLP* (`49` Slide Final):**
      - Sesuai audit Bab 3 & arahan pengguna (*Hidden Layer* & *MLP* resmi ditunda ke **P03**), seluruh penyebutan prematur `MLP` (Slide 23) dan `Hidden Layer` (Slide 27 HTML + SVG JS) dibersihkan hingga **0 kemunculan** di Bab 3 (`sessions.json` topik P02 ikut diperbarui ke `Dense & Softmax` dan `Backprop & Adam`).
      - Ditambahkan **3 slide inti Bab 3** beserta penyelarasan alokasi waktu tepat `120.0` menit:
        - **Slide 24 (`Dense / Fully Connected & Parameter W + b`):** dilengkapi **simulator interaktif penuh** (`▶ Play` / `■ Stop`, `⏭ +1 Langkah`, `↺ Reset`, klik langsung neuron `x₁..xₙ` untuk melihat 5 kabel keluar atau klik `y₁..y₅` untuk melihat seluruh kabel masuk + `+bᵢ`, koreografi `.sync-card` `● AKTIF` di 3 kartu kiri, terminal live `Keras: Dense(5, activation="softmax")`, serta pemilih skala **Mini `8×8` (`965`) / Hands-On `64×64` (`61.445`) / Penuh `224×224` (`752.645`)**) yang terdaftar di `window.SLIDE_PDF_EXPANDERS` (`x1` + `full64`).
        - **Slide 27 (`Activation Function`):** ditambah penjelasan ringkas **`Tanh`** (`−1 s/d +1`) berdampingan dengan `ReLU`, `Sigmoid`, & `Softmax`.
        - **Slide 30 (`Weight Initialization, Learning Rate & Optimizer SGD vs Adam`):** dilengkapi **simulator kanvas interaktif 60fps penuh** (`▶ Play` / `■ Stop`, `⏭ +1 Langkah`, `🎲 Acak Bobot` + klik langsung parabola untuk mengatur titik awal `w₀` Epoch 0, slider `LR` live `0.02–1.08`, 3 preset `Kecil/Ideal/Besar`, switcher **`SGD` / `Adam ★` / `Duel SGD vs Adam`** dengan koreografi `.sync-card` `● AKTIF` di 3 kartu kiri) yang otomatis terekspansi 4 halaman di PDF & PPTX (`small`, `ideal`, `large`, `duel`).
        - **Slide 31 (`Batch Size vs Step vs Epoch & Pengenalan Overfitting`):** dilengkapi **dua simulator interaktif berdampingan** — (Kiri) **Diagram Alur Visual 3 Tahap** (*Tumpukan 143 Foto Frozen → Mesin Neural Network + Meteran Beban RAM 18%/36%/64%/98% → Counter Koreksi Bobot `W & b` + Progress 1 Epoch*) dengan tombol `▶ Play 1 Epoch`, `⏭ +1 Batch`, strip klik langsung `B1..B9`, serta pilihan `Batch Size` **`8` / `16 ★` / `32` / `143`**; (Kanan) Simulator **`Underfit`**, **`Good Fit ✓`**, dan **`Overfit`** yang masing-masing punya kurva training & tombol **`▶ Play` (`Epoch 1→30`) mandiri** + reset `↺`, PLUS tab **`Semua`** (`Epoch 1→50` nyambung) — otomatis terekspansi 3 halaman di PDF & PPTX (`under`, `good`, `over`).
        - **Audit & Konsistensi Total Bab 3 (Slide 19–32):** Kicker diselaraskan sempurna (`Tahap 3.1/3.2` & `5.1/5.2/5.3`, peta lengkap di Cover Slide 19), seluruh rujukan nomor slide di `data-notes` (Slide 25–29 & 32) disinkronkan ke dek `49` slide, Slide 25 (`Simulasi Training`) langsung menyala menampilkan contoh **Foto Elsa (`77.7%`)** saat dibuka, dan 5 kotak proses di Slide 32 diubah menjadi **`Langkah 1–5`** agar tidak bentrok dengan penomoran `Tahap` Bab 3.
        - **Audit & Optimasi Pembuka (Slide 01–04):** Ikon diagram Cover Slide 01 diperbarui menjadi **1-Layer `W + b` (`Dense(5)`)** bebas *Hidden Layer*; Slide 02 (*Agenda & Learning Goals*) diselaraskan sejajar penuh tanpa *empty space* dengan rincian waktu aktual (`Bab 3 ~29,5m`, `Hands-On & Penutup ~58,5m`, ritme `61,5m → 58,5m`), `14 istilah kunci`, `Referensi Materi`, dan `5 tahap mikro-task`; Slide 03 (*Recap P01*) dilengkapi kartu visual nyata **Jembatan P01 → P02: 1 Piksel Gaun Elsa `[4, 2]` (`RGB [0.52, 0.53, 0.60]`)**; Slide 04 (*Tanya-Jawab #1*) bebas *spoiler* dengan pasangan foto nyata **Elsa Polos vs Rak Ramai** berdampingan.
        - **Audit & Optimasi Bab 1 (Slide 05–10):** Slide 07 (*Machine Learning*) diperkaya kartu **3 Paradigma Belajar ML** (*Supervised ★*, *Unsupervised*, *Reinforcement*) + **3 Penyebab Aturan Manual Gagal di Foto** serta alur pembukaan *Aturan Manual → Machine Learning*; Slide 08 (*Deep Learning*) dilengkapi petunjuk klik langsung lingkaran Venn `AI/ML/DL` + kotak **"Kenapa Disebut *Deep*?"**; Slide 10 (*Tanya-Jawab #2*) dilengkapi 5 karakter Frozen + diagram Venn besar bersih tanpa *empty space*.
        - **Audit & Optimasi Bab 2 (Slide 11–18):** Slide 13 (*Image Classification*) menampilkan lengkap 5 kelas Frozen (`88% + 5% + 3% + 2% + 2%`) + kartu **Binary vs Multi-Class ★**; Slide 14 (*Object Detection*) ditambah **Anatomi 1 Output Deteksi & Model Populer (`YOLO`, `Faster R-CNN`)**; Slide 15 (*Segmentation*) diperjelas 2 kartu legenda *Semantic* vs *Instance*; Slide 16 (*Object Tracking*) dilengkapi **pemutar frame video interaktif (`▶ Play Video`, `t=1/2/3`)** + kartu **Cara Kerja Singkat Tracking**; Slide 17 (*Latihan Interaktif*) bebas *spoiler* dengan **Skor `0/4` live**, tombol `✓ Buka Semua` / `↺ Reset`, dan baris penuh; Slide 18 (*Tanya-Jawab #3*) diisi 5 karakter Frozen + kartu pilihan 4 task tanpa *empty space*; *notes* Slide 19 disinkronkan ke `29.5` menit.
      - **Slide 40 (`Kamus Istilah`):** `14` istilah (`Bab 1: 2`, `Bab 2: 4`, `Bab 3: 8`) dengan lompat slide `S07 ↗`–`S32 ↗`; rujukan nomor slide di Kuis 5, Referensi Materi, Hands-On, `presenter_notes.py`, dan `build_notebooks.py` disinkronkan 100% ke dek `50` slide.
    - **Audit & Peningkatan Menyeluruh Bab 3 (`50` Slide Final · `120.0` Menit):**
      - **Sinkronisasi Data & Akurasi Teknis:** Slide 20 (`1 Neuron`) membaca nilai piksel gaun Elsa secara dinamis dari `p02_data.json` (`0.42` seragam antara kartu kiri, visual kanan, `data-notes`, & `presenter_notes.py`); Slide 23 (`Input & Output Layer`) memakai nilai nyata Piksel 2 (`grid[1]["norm"]`) pada `x₄..x₆` dan membersihkan sisa istilah `MLP` di `presenter_notes.py`; Slide 26 (`Simulasi Training`) memperbarui label pill ke **`Terlatih (752.645 param)`**; Slide 27 (`Weight & Bias`) menghasilkan ringkasan angka dinamis via `_wbOptNote(k)` dari `TRAINING_MATH` serta merapikan jarak pill SVG.
      - **Checkpoint Q&A #4 Bab 3 (Slide 25 · `1.0` menit):** Ditambahkan 1 slide **`Tanya-Jawab #4`** setelah `Dense Layer & Parameter` untuk menguji rumus `(100 × 5) + 5 Bias = 505 parameter`, melengkapi standar `3–5` Q&A di tengah teori (`Slide 04, 10, 18, 25`) sambil menjaga total Bab 3 tetap **`29.5` menit** dan total sesi tepat **`120.0` menit**.
      - **Peningkatan Simulator Interaktif & UX Resting State:**
        - **Resting state kartu `.sync-card` (Slide 24, 28, 30):** Seluruh kartu penjelasan kiri tampil terang penuh saat slide dibuka/di-reset dan hanya menyorot `● AKTIF` saat interaksi berlangsung.
        - **Slide 28 (`Activation Function`):** Ditambahkan tab interaktif **`3. Tanh`** (`tanh(z)` di rentang `−1 s/d +1` terpusat nol, terdaftar di `window.SLIDE_PDF_EXPANDERS` menjadi 4 tab: `ReLU`, `Sigmoid`, `Tanh`, `Softmax`) serta diperhalus penjelasan `ReLU` agar tidak menyiratkan adanya *Hidden Layer* di P02.
        - **Slide 31 (`Learning Rate & Optimizer`):** Mode `Duel SGD vs Adam` dipertahankan saat mengganti preset `LR Kecil/Ideal/Besar`, dan respon kurva `Adam` terhadap slider LR ditingkatkan.
        - **Slide 32 (`Batch Size & Overfitting`):** Penanda `Val` di `#fit-canvas` diperbaiki dari belah ketupat menjadi **bintang 5 sudut (`★`)** sesuai legenda, ditambahkan garis kisi + angka sumbu Loss (`0.0, 0.9, 1.8`), serta dibuat dinamis seluruh angka `total_imgs` dan sisa batch terakhir.
        - **Slide 33 (`Simulasi Full Neural Network`):** Pacing `▶ Full 8 Epoch` dikalibrasi ulang agar tuntas dalam ~18–20 detik (dari sebelumnya ~5 menit) untuk demo live kelas, dan tipografi `z = wx + b` diperjelas.
      - **Sinkronisasi Penuh `presenter_notes.py` & `build_notebooks.py`:** Seluruh alokasi waktu dan rujukan nomor slide `1..50` diselaraskan 100% antara HTML `data-notes`, `SLIDE_EXPLANATIONS`, dan notebook hands-on.
      - **Audit, Pembaruan & Penyelarasan Kuis, Kamus, & Referensi Materi (`Slide 34–42` · `50` Slide Final):**
        - **Cover Evaluasi (`Slide 34`) & Agenda (`Slide 02`):** Selaras menampilkan **Kuis Interaktif 5 Soal**, **Kamus 16 Istilah Kunci**, dan **12 Referensi Materi** (`120.0` menit).
        - **Kuis 1–5 (`Slide 35–39`):** Penjelasan & label diselaraskan ke pembaruan **Bab 1–3** — Kuis 1 menyambungkan *AI Klasik (Minimax/A\*)*, *Supervised Learning*, & *Feature Learning* (`Slide 6–9`); Kuis 2 menegaskan *Multi-Class Image Classification* (5 kelas Frozen) vs *Object Detection* (`[x, y, w, h] + label + yakin`, `YOLO`), *Segmentation*, & *Tracking* (`Slide 13–16`); Kuis 3 mengaitkan `150.528` neuron input ke `Dense(5) = 752.645` param (`Slide 21–24`); Kuis 4 membandingkan `ReLU`, `Sigmoid`, & **`Tanh`** terhadap `Softmax` (`Slide 28–29`); Kuis 5 mengaitkan `Backpropagation + Gradient Descent` ke *Learning Rate*, **`Adam`**, *Batch Size*, & *Epoch* (`Slide 30–33`).
        - **Kamus Istilah (`Slide 40`):** Diperbarui dari `14` menjadi **`16` istilah** simetris 2 kolom (**4 Bab 1 + 4 Bab 2 + 8 Bab 3**) mencakup `AI Klasik vs AI Modern` (`S06`), `Supervised Learning` (`S07`), `AI ⊃ ML ⊃ DL` (`S08`), `Feature Learning (ML vs DL)` (`S09`), 4 tugas CV terbarui (`S13–S16`), serta 8 konsep inti Bab 3 termasuk `Tanh`, `Forward Pass`, & `Optimizer (Adam)` (`S21–S32`) lengkap dengan filter Bab & tombol lompat `S06 ↗`–`S32 ↗`.
        - **Referensi Materi (`Slide 41–42`, `presenter_notes.py`, & `build_notebooks.py`):** Deskripsi, pil rujukan slide (`S03`, `S06–S09`, `S12–S16`, `S20–S33`, `S44`, `S47–S49`), rute belajar mandiri (*AI Klasik vs Modern, Binary/Multi-Class, Tanh, Adam, Overfitting*), dan bagian Referensi di notebook diselaraskan penuh tetap mengikuti daftar URL `docs/PLAN.md` + label `[CEK LINK]`.
      - **Audit, Pembaruan & Peningkatan Hands-On Visual-First (`Slide 43–49`, `build_assets.py`, `build_notebooks.py`, & `presenter_notes.py`):**
        - **Pelatihan Nyata 30 Epoch (`build_assets.py` & Notebook Tahap 5):** Meningkatkan training nyata Keras 1-Layer dari `20` menjadi **`30` Epoch** (`Adam lr=0.0005`, `batch_size=16 → 9 Step/Epoch`) sehingga **Loss turun di bawah `1.0`** (`3.03 → 0.89`), akurasi naik ke `76.9%`, dan seluruh **`5/5` karakter showcase polos (`Before 2/5 → After 5/5 ✓`)** tertebak benar pada `ho_step6_predict_and_weights.png`; posisi badge anotasi `ho_step5_loss_curve.png` dirapikan agar bebas bersinggungan dengan kurva.
        - **Aktivitas & Refleksi Sinkron Bab 3 (`build_notebooks.py`):** Menghapus sisa nilai hardcoded `0.60` pada instruksi `# TODO 2`, memperbaiki rujukan slide `# TODO 4` (`Slide 24 & 33`), menambahkan grafik perbandingan **`ReLU vs Tanh` berdampingan** (`Slide 28`), helper `muat_dataset_frozen` & `tampilkan_eksperimen_lr` sehingga sel kerja peserta ringkas `2–13` baris, mengaitkan eksplisit `W_awal` dengan *Weight Initialization* (`Slide 31`) dan `steps_per_ep` (`Batch=16 → 9 Step/Epoch`, `Slide 32`), memisahkan evaluasi visual **`X_5ramai` + `Polos vs Ramai`** (`5.3a/5.3b`), memperbarui **`tampilkan_peta_bobot`** menjadi overlay `|ΔW|` adaptif di atas foto grayscale, serta menambahkan ringkasan penutup `Slide 50–51`.
        - **Slide & Naskah Dinamis (`Slide 43–49` & `presenter_notes.py`):** Menyeragamkan ke-6 *roadmap chip* pada Cover Slide 43, membaca nilai biru piksel `[4, 2]` secara dinamis dari `p02_data.json` di Slide 44 & `presenter_notes.py`, menyelaraskan rujukan `Slide 21–24`, `Tanh (S28)`, `Batch 16 → 9 Step (S32)`, serta metrik nyata Epoch 30 & `polos vs ramai` di Slide `48–49` dan Naskah Pengajar.
      - **Optimasi Penutup (`Slide 50 · 3 Poin Utama` + `Slide 51 · Closing & Key Quote`, tema putih Google I/O) & Animasi Otomatis Slide `06, 07, 12–16`:**
        - Memisahkan **Slide 50 (`3 Poin Utama Hari Ini`, `2` menit)** dalam tema putih bersih Google I/O (3 kartu pilar terstruktur lengkap dengan 5 ikon karakter Frozen, alur 5 tahap Bab 3, metrik dinamis Hands-On 30 Epoch, & jembatan P03/P05) dan memulihkan **Slide 51 (`Closing & Key Quote`, `1` menit)** sebagai slide penutup putih Google I/O (*closing quote*, garisan gradien 4 warna, & apresiasi 30 Epoch), menjaga total sesi tepat **`120.0` menit**.
        - Menambahkan animasi CSS/SVG **infinite loop otomatis tanpa tombol Play** (lengkap proteksi `@media print`) pada Slide `06` (3 kartu AI), Slide `07` (Tab Aturan Manual vs ML), Slide `12` (4 panel CV + overlay RGBA siluet), dan Slide `13–16` (`Classification`, `Detection`, `Semantic/Instance Segm.`, & `Auto-Loop Video Tracking`).
- **Lolos Penuh 6 Gerbang Validasi (`python tools/build_session.py P02 --validate`):**
  - HTML (`51` slide aktif, `87` aset lokal, `120.0` menit, `timeless_ok = true`, `0` overflow & `0` console error pada seluruh dek di Chrome),
  - PDF & PPTX 16:9 (`82/82` halaman/slide cocok, `82/82` Speaker Notes termasuk ekspansi `4` tab `Activation Function`: `ReLU`, `Sigmoid`, `Tanh`, `Softmax`),
  - Presenter Script (`51/51` halaman A4 Portrait),
  - Notebook (`60` sel peserta dengan `8` `# TODO` === `8` Hint, `52` sel solusi, `solution_smoke_executed = true`, `student_prefix_executed = true`),
  - Portal & PWA (`materials/P02/p02_teori_neural_network.*`, `sessions.json`, `vercel.json`, `sw.js` versi `dl-course-pwa-v15`).


---

## P03 (Backup) — Arsitektur Neural Network (`MLP → CNN Klasik → ResNet → MobileNetV2 → EfficientNet`)

### 1. Status Implementasi & Pemindahan ke Backup
- **Status:** **DIPINDAHKAN KE BACKUP** (`courses/deep-learning/backup/P03_arsitektur_neural_network/`). Sesuai konfirmasi pengguna, slot resmi **P03** kini memakai **Data Preparation Pipeline**, sedangkan seluruh materi, skrip, dan hasil benchmark *Arsitektur Neural Network* sebelumnya diarsipkan ke folder backup tersebut.
- **Ringkasan Versi Backup (`52` slide, `120.0` menit, `66/66` PDF/PPTX):** Disimpan utuh di `backup/P03_arsitektur_neural_network/{materials,scripts,results}/` tanpa menghapus berkasnya.

---

## P03 — Data Preparation Pipeline (Resmi)

### 1. Catatan Kurikulum & Penataan Penamaan `P03`
- **Keputusan Pengguna vs `docs/PLAN.md`:** **P03** resmi menggunakan **Data Preparation Pipeline** dengan urutan 5 tahap: **1. Data Collection → 2. Data Splitting → 3. Data Annotation → 4. Data Processing → 5. Data Augmentation**.
- **Penataan Folder & Penamaan Resmi `P03`:**
  - Materi P03 sebelumnya (*Arsitektur Neural Network*) dipindahkan ke **`courses/deep-learning/backup/P03_arsitektur_neural_network/`** (`materials/`, `scripts/`, `results/`).
  - Kode dari `scripts/sessions/P03B/` dipindahkan ke **`courses/deep-learning/scripts/sessions/P03/`**, dan seluruh berkas dibangun bersih ke **`courses/deep-learning/materials/P03/`** (`P03_data_preparation_pipeline.html/.pdf/.pptx/.ipynb`, `solutions/P03_data_preparation_pipeline.ipynb`, `P03_presenter_script.pdf`, `assets/P03/p03_data.json`) serta `results/p03_split_log.csv` & `results/p03_pipeline_summary.csv`.
  - Entri `P03B` / `/p3b` dihapus dari `tools/core/registry.py`, `courses/deep-learning/sessions.json`, `vercel.json`, dan `sw.js` (`halotech-pwa-v23`). `docs/PLAN.md` tidak diubah; tumpang-tindih dengan `PLAN.md` bagian `P8–P9` (`P05–P06`) dicatat sebelum masuk ke `P05`.
- **Kebijakan Metodologi:**
  - Mengikuti urutan pengguna secara presisi sambil menekankan mengapa **Splitting (#2)** berada sebelum **Processing (#4)** & **Augmentation (#5)** demi mencegah *Data Leakage*.
  - **Data Annotation (#3)** difokuskan pada proyek utama **Disney Frozen Classification** (`folder-per-class` + `metadata.csv` 5 kelas kanonik) sembari memperkenalkan konsep **Bounding Box (`[x,y,w,h]`)** dan **Segmentation Mask** sebagai wawasan CV.

### 2. Hasil Eksekusi & Validasi (`P03` Resmi — Upgrade Standar Emas P02)
- **Dataset Dinamis (`data/frozen_v1/`, `SEED = 42`):** Dimigrasi ke **Roboflow `bildererkennung-von-frozen` v1** (`199` foto: `139 polos`, `60 ramai`, `9` sesi, kelas `anna/christoph/elsa/olaf/sven`, dengan koreksi visual `3` anotasi cacat `IMG_6849/7092/7177`; versi `143` foto sebelumnya di-backup ke `data/backup/frozen_v1_old/`); `0` rusak, `0` duplikat SHA-256; Group Split menghasilkan `135 Train / 23 Val / 41 Test` dengan **`0` irisan `sesi_foto`** (vs `8/9` sesi bocor pada *Naive Random Split*); `train_mean_rgb = [0.577, 0.541, 0.484]` vs `all_mean_rgb = [0.568, 0.53, 0.484]`.
- **Peningkatan Kualitas Standar P02 (`build_assets.py`, `build_html.py`, `presenter_notes.py`, `build_notebooks.py`):**
  - **Visual & Bug Fix:** Memperbaiki tumpang-tindih legend di `02_splitting_group_vs_naive.png`, akurasi BBox & GrabCut Segmentation Mask di `03_annotation_types_frozen.png` (bebas kebocoran jari & kepala utuh), kebocoran teks `(*burst*)` dan overflow SVG di Q&A #2, pembesaran SVG & `.mini-box.grow` bebas *vertical void*, serta merapikan blok kode `<pre>` di Sim #3 dan Mini-Challenge.
  - **Outline & Ilustrasi Kontinu:** Menambah slide *Running Example Hook* 1 foto Elsa mentah (`S03`), diagram alir SVG animatif (`@keyframes` ramah cetak `@media print`) di seluruh Tahap 1–5 (`SHA-256`, `Group Lock`, `Validator Kanonik`, `Geometri Letterbox + Prefetch`, `Sakelar training=True/False`), serta thumbnail Frozen di seluruh soal Kuis (`S41–S45`).
  - **Fitur Interaktif P02 Parity:** Seluruh simulator memakai kontrol `▶ Play / ⏭ +1 / ↺ Reset`, kartu sinkron `.sync-card`, pemilih 5 karakter Frozen **`.ds-chip`** (`Anna/Elsa/Kristoff/Olaf/Sven`), plus `<canvas>` 60fps *Audit Scanner* (`Sim #1`), `<canvas>` 60fps *Packet Flow Group Split vs Naive* (`Sim #2`), dan `<canvas>` *Leakage Flow Gauge* (`Sim #4`).
- **Peningkatan Komprehensif & Optimasi Ruang (`59` Slide · One-by-One Visual):**
  - **Audit Per-Halaman & Gaya Bahasa:** Menghapus seluruh analogi ujian/sekolah dan jargon yang tidak perlu, memperbaiki teks `<li>` Hands-On agar tidak meregang horizontal, serta mengisi seluruh panel Q&A/Kuis (`11` slide), grafik split (`split_log.csv` + sebaran polos/ramai), dan kartu One-by-One dengan ilustrasi foto nyata `data/frozen_v1/` (zero ruang kosong berlebih).
  - **Cakupan Materi Diperdalam:** Menambahkan slide alur & **4 sumber memperoleh data** + contoh sesi vs file rusak (`01b_collection_sessions_examples.png`); perbandingan **skema 2-way vs 3-way split** (`80:20`, `70:20:10`, `70:15:15`, `80:10:10`, `98:1:1`) beserta kondisi pemilihan + **5 metode splitting & tujuannya**; **cara menganotasi & kriteria tiap tugas** (*Klasifikasi, Tight BBox + IoU, Mask* + batas polos/ramai di `03b_annotation_criteria.png`); serta **slide terpisah satu-per-satu** untuk **4 jenis Data Processing** (`04a`–`04d`) dan **4 kelompok Data Augmentation** (`05a`–`05d`) lengkap dengan foto Before/After Frozen dan tujuan masing-masing.
- **Validasi 6 Gerbang DoD Terkini (`python tools/build_session.py P03 --validate`):**
  - **HTML:** `59` slide (`120.0` menit exact `data-notes`, `91` aset lokal valid, `timeless_ok = true`).
  - **PDF & PPTX:** `75/75` halaman/slide `16:9` (`17.96 MB` PDF, `25.44 MB` PPTX HD, `75/75` Speaker Notes).
  - **Presenter Script:** `59/59` halaman A4 Portrait (`15.58 MB`, `P03_presenter_script.pdf`).
  - **Notebooks:** Peserta (`46` sel, `8` `# TODO` === `8` Hint), Solusi (`38` sel), `17/17` code cells ter-eksekusi & lolos `SMOKE_TEST=1` + prefix check (rujukan nomor slide sinkron dengan HTML `59` slide).
  - **Portal & PWA:** `sessions.json` (`P03` berstatus `available`), `vercel.json` (`/p3`, `/p03`), & `sw.js` (`halotech-pwa-v23`) tersinkronisasi (`status: PASSED`).




---

## P04 — Arsitektur CNN dan Transfer Learning (Rebuild Standar Emas P02 · v2)

### 1. Keputusan Kurikulum & Catatan Penyimpangan dari `docs/PLAN.md` (Tanpa Mengubah `PLAN.md`)
- **Keputusan Pengguna:** P04 difokuskan 100% pada **CNN & Transfer Learning** — perbandingan multi-arsitektur (*timeline* LeNet/AlexNet/VGG/Inception/ResNet/EfficientNet, benchmark 3 model, dan tabel kriteria pemilihan model antar-arsitektur) **dibuang**. Model *pretrained* tetap memakai **MobileNetV2**, namun diperlakukan secara sederhana sebagai **"Pretrained CNN yang sudah belajar dari ImageNet"**.
- **Pengarsipan P04 Lama:** Kode sumber P04 v1 (`44` slide, commit `9c8e6ad`) diarsipkan utuh ke `tools/sessions/_archive_P04_v1/`.
- **Penyimpangan `docs/PLAN.md` yang Dicatat:**
  - Fondasi CNN (`PLAN.md` bagian P6: kernel, stride, padding, Feature Map, ReLU, pooling, parameter sharing) dibahas ulang secara utuh sebagai **Bab 1 (±15 menit)** dengan sudut pandang *"cara CNN melihat foto Frozen"* dan bukti batas CNN *from scratch*.
  - Output *Alasan Pemilihan MobileNetV2* disesuaikan menjadi **Alasan Memakai Transfer Learning (Pretrained CNN)** lengkap dengan tabel perbandingan nyata **CNN dari Nol vs Transfer Learning** (`results/p04_scratch_vs_transfer.csv`).
  - Mengikuti struktur standar P02: tanpa slide Istirahat terpisah; urutan blok menjadi Pembuka → Bab 1–4 → Evaluasi (Kuis 5 Soal, Kamus 16 Istilah, 2 Slide Referensi) → Hands-On 6 Langkah → 3 Poin Utama → Closing; Mini-Challenge dilebur ke Hands-On Langkah 6.
  - Strategi *fine-tuning* penuh beserta *callbacks* tetap dijaga agar tidak mendahului **P07**.
- **Kepatuhan Metodologi (Perbaikan Kritis dari v1):**
  - Seluruh eksperimen P04 hanya memakai **split sementara Train/Val** (`137` Train / `21` Val per `sesi_foto`, `SEED = 42`, split resmi dibangun di P05). **`41` foto Test dikunci rapat dan tidak pernah dievaluasi di P04** (hanya sekali di P08).
  - Model pembanding *from scratch* diselaraskan persis dengan **CNN Klasik Baseline #1 (`101.829` parameter)**.

### 2. Hasil Eksperimen Nyata pada `data/frozen_v1/` (`SEED = 42`, Roboflow v1 Dinamis `199` Foto)
- **E1 (Konvolusi Elsa):** Sobel Vertikal mentah menghasilkan nilai negatif yang dibersihkan ReLU; grid piksel nyata `16×16` Elsa menggerakkan **Sim #1**.
- **E2 (Parameter Sharing & CNN Klasik):** 1 layer `Conv2D(32, 3×3)` = `896` param vs `Dense(32)` = `4.816.928` param (**hemat `5.376×`**); CNN Klasik = `101.829` param (`~95×` lebih hemat dari MLP `9.636.101` param).
- **E3 & E4 (Pretrained CNN ImageNet):** MobileNetV2 base = `154` layer, `2.257.984` param (`8.61 MB`, `52` BatchNorm). Ekstraksi nyata **Feature Map 4 kedalaman × 5 karakter** (`Conv1_relu`, `block_6_expand_relu`, `block_13_expand_relu`, `out_relu`) serta Zero-Shot Top-3 (mis. Christoph → `hammer 19.4%`, Elsa Ramai → `table_lamp 16.4%`, Olaf Ramai → `altar 18.0%`).
- **E5 (Ruang Fitur PCA 2D — `0` Epoch Training):** Skor 1-NN leave-one-out melompat dari **`34.2%` (piksel mentah) → `80.9%` (fitur ImageNet `1.280-d`)** pada seluruh `199` foto tanpa training sama sekali!
- **E7 (Balapan Training Train/Val Sementara):**
  - **CNN Klasik (Dari Nol, `101.829` param):** Val Acc **`23.8%`** (`53.8 dtk`).
  - **Pretrained CNN Tahap 1 (Base Beku + Head `6.405` param):** Val Acc **`100.0%`** (`70.3 dtk`).
  - **Pretrained CNN Tahap 2 (Fine-Tuning 30 layer atas, `LR = 2e-5`, BN beku):** Val Acc **`100.0%`** (`55.3 dtk`).
- **E8 (Bukti Dua Jebakan Kritis):**
  - **Jebakan `preprocess_input`:** `[-1, +1]` Benar **`100.0%`** → `[0, +1]` Salah **`61.9%`** → `[0, 255]` Fatal **`23.8%`**.
  - **Jebakan BatchNorm (`training=False` saat base dibuka):** `training=False` **`100.0%`** → `training=True` (`bs=4`) jatuh ke **`23.8%`** (drift probabilitas `20.2 pp`) & (`bs=2`) **`14.3%`**.

### 3. Struktur Artefak & Validasi 6 Gerbang DoD (Standar P02)
- **Kode Modular (`scripts/sessions/P04/`):** `build_assets.py`, `build_html.py` (`_slides_teori.py`, `_slides_eval_ho.py`, `_sim_js.py`), `presenter_notes.py`, `build_notebooks.py`.
- **HTML5 SSOT:** `materials/P04/P04_cnn_architectures_transfer_learning.html` — **`54` slide**, tepat **`120.0` menit**, `51` aset lokal terverifikasi, `timeless_ok = true`, `9` simulator interaktif + **Ultimate End-to-End Simulator (S36)** + `10` expander PDF/PPTX, `0` console error & `0` slide overflow di audit Chrome Headless.
- **Ekspor Sinkron:**
  - `materials/P04/P04_cnn_architectures_transfer_learning.pdf` — **`72` halaman** (`16:9`),
  - `materials/P04/P04_cnn_architectures_transfer_learning.pptx` — **`72` slide** (`16:9` Retina HD `2240×1260`), Speaker Notes **`72/72`**,
  - `materials/P04/P04_presenter_script.pdf` — **`54` halaman** A4 Portrait (`SLIDE_EXPLANATIONS` **`54/54`** struktur 3-bagian P02).
- **Notebooks Hands-On (*Visual-First*):**
  - Peserta (`materials/P04/P04_cnn_architectures_transfer_learning.ipynb`): `49` sel, **`8` `# TODO` === `8` `<details>` Hint**, lolos eksekusi prefix sebelum `# TODO` pertama.
  - Solusi (`materials/P04/solutions/P04_cnn_architectures_transfer_learning.ipynb`): `41` sel, `0` `# TODO`, seluruh sel dieksekusi penuh (`SMOKE_TEST=0`) dengan output tersimpan & lolos validasi `SMOKE_TEST=1`.
- **Portal & PWA:** `sessions.json` (deskripsi & topik P04 diselaraskan), `vercel.json` (`/p4`, `/p04`), dan `sw.js` (`halotech-pwa-v22`).
- **Pembersihan Gaya Bahasa P04:** Seluruh analogi paksaan & istilah rekaan dibersihkan di slide, simulator JS, naskah pengajar, dan notebook, diganti penjelasan langsung memakai istilah teknis asli (`Base` / `Feature Extractor`, `Classifier Head`, `Pretrained Weights`).
- **Audit & Peningkatan Bab 1 (`S06–S14`):**
  - **S06 (Dense vs Conv2D):** Memasang pasangan ilustrasi visual langsung dari foto referensi Elsa yang sama (`00_dense_flatten_elsa.png` menunjukkan pemotongan & peletakan garis lurus *Flatten 1D* yang memutus tetangga `672 indeks` vs `00_conv2d_scan_elsa.png` menunjukkan sapuan jendela `3×3` pada gambar 2D utuh menghasilkan Feature Map nyata) serta jembatan eksplisit **1 channel (`3×3×1 = 9`) vs RGB (`3×3×3 + 1 = 28`)**.
  - **S07 (Sim #1 Konvolusi Live):** Memperjelas visual Elsa menjadi grid berwarna rapat **28×28 RGB** (*tight crop* bebas jari) → **Feature Map 26×26** dengan posisi awal tepi gaun nyata `(r=10, c=13)` (`Sobel V = +2.26`), menambahkan animasi geser kernel mulus berbasis `requestAnimationFrame` (`420ms` cubic ease-out), serta menyelaraskan preset S08 ke `Slide 07 (28→26)`.
  - **Tempo Seluruh Simulator Interaktif (Slow & Smooth):** Memperlambat jeda animasi di seluruh simulator (`Sim #1: 850ms`, `Sim #2: 1600ms`, `Sim #3: 2200ms`, `Sim #5 PCA morph: 1600ms / loop 3600ms`, `Sim #6 Surgery: 2000ms`, `Sim #8 Race: 700ms`, `Ultimate Sim: 1200ms`, transisi bar & node CSS `0.45s–0.55s`) agar nyaman diikuti langkah demi langkah.
  - **S08 (Stride & Padding):** Menambahkan **Visualizer Grid Kanvas Live (`#sp-vis-canvas`)** (menunjukkan bingkai `Padding 0` abu-abu, lompatan `Stride S`, dan ukuran `Feature Map` hijau), kartu *Kapan Dipakai di Proyek Frozen*, serta ekspansi PDF `Valid (16→14)` vs `Same S=2 (224→112)`.
  - **S09 (Banyak Filter & ReLU):** Memusatkan skala `coolwarm` di `0` pada `01_conv_filters_relu.png` serta melengkapi 3 kartu bawah dengan ilustrasi stack 32 peta, grafik kurva `ReLU`, dan dimensi Keras.
  - **S10 (Pooling):** Menambahkan aset nyata `01b_pooling_elsa.png` (*64×64 → MaxPool 32×32 → Geser 1px tetap utuh*) dan perbandingan `MaxPooling2D` vs `AveragePooling2D` vs `GAP`.
  - **S12–S14 (CNN Utuh, Sim #2, & Bukti Scratch):** Menambah bilah proporsi parameter Base (`91.6%`) vs Head (`8.4%`) di S12; memperbaiki warna target biru vs prediksi salah merah di Sim #2 + panel info tensor per tahap (`#cnn-stage-info`); serta memperbaiki skala sumbu Loss `02_cnn_scratch_limit.png` agar sejajar garis referensi tebak acak `ln(5) = 1.609` lengkap dengan kartu diagnosa **Underfitting Parah**.
- **Audit & Peningkatan Bab 2 (`S16–S21`):**
  - **S16 (ImageNet & Pretrained Weights):** Melengkapi 3 kolom dengan blok skala ImageNet (`>1,2 Juta Foto`, `1.000 Kelas`), perbandingan nyata `weights=None` vs `"imagenet"`, dan grid 4 metrik MobileNetV2 (`154 Layer`, `8.61 MB`, `17 DepthwiseConv`, `52 BatchNorm`).
  - **S17 (Sim #3 Feature Map 4 Kedalaman):** Merapatkan jarak kolom kiri, memperbesar aset `fmap_{cls}_{dkey}.png` (`150 dpi`), dan menambahkan strip interpretasi dinamis (`#fm-interp-txt`) per kedalaman (`d1..d4`).
  - **S18 (Sim #4 Uji Zero-Shot):** Menambahkan strip alur arsitektur, merapikan kolom kiri agar bebas ruang kosong, serta mendaftarkan ekspansi PDF/PPTX pembanding **Kristoff (Polos → `hammer`) vs Elsa (Latar Ramai → `table_lamp`)**.
  - **S19 (Sim #5 Ruang Fitur PCA 2D):** Menambahkan label sumbu `PC 1 / PC 2`, garis pemisah zona **`● Polos: Terpisah per Karakter | ▲ Ramai: Bergeser oleh Latar`**, 5 label pill klaster `Polos` bebas tumpang-tindih, serta angka varians PCA di kartu kiri.
  - **S20–S21 (Transferabilitas Fitur & Q&A #3):** Menyematkan preview Feature Map Elsa nyata (`s20_d1.png`, `s20_d2.png`, `s20_d4.png`) + perbandingan classifier lama vs baru di S20 serta ringkasan visual di `vis_a_html` S21.
- **Audit & Peningkatan Bab 3 (`S23–S31`):**
  - **S23 (Konsep Transfer Learning):** Menambahkan pill efisiensi bobot (`99,72%`), 3 kartu fitur tertransfer (*Tepi & Kontur*, *Tekstur & Warna*, *Bentuk Bagian*), dan merapikan daftar prasyarat di kartu kanan.
  - **S24 (Sim #6 Surgery Model):** Menambahkan strip alur dimensi (`224×224×3 → 7×7×1280 → 1280 → 5`) serta callout interpretasi dinamis (`#sg-interp`) di bawah tombol tahap.
  - **S25–S26 (Zoom-In GAP & Dropout):** Menambahkan bar proporsi Top-5 channel, stat `Min/Max` pada Channel `#425`, dan strip *Active vs Zero* pada S25; memperbesar dua diagram SVG (`viewBox="0 0 400 165"`) dengan label fitur (*Gaun*, *Tepi*, *Rambut*, *Wajah*, *Warna*) serta panduan `Dropout rate` pada S26.
  - **S27–S28 (Zoom-In Dense Softmax 5 & Q&A #4):** Memperbaiki bug indeks probabilitas Elsa dari `elsa_fe_probs[1]` (sebelumnya membaca skor `christoph` `1.3%`) menjadi `elsa_fe_probs[d["classes"].index("elsa")]` (**76.9%**), menambah rincian parameter per neuron (`1.280 W + 1 b = 1.281` per kelas), dan memperluas visual Q&A #4 dengan perbandingan `Base Beku 2.257.984` vs `GAP/Dropout 0 param` vs `Dense(8) 10.248`.
  - **S29–S30 (Sim #7 Fine-Tuning & Matriks Keputusan):** Membuat blok kode Keras `#ft-code-box` di Sim #7 beradaptasi dinamis (`FE N=0`, `FT Ideal N=20..50`, peringatan `N>50`), serta menambahkan chip *Alasan* & *Contoh* di keempat kuadran Matriks 2×2 pada S30.
  - **S31 (Sim #8 Hasil Uji Skenario Dataset):** Menghapus atribusi usang pada kartu `1. CNN Klasik (Dari Nol)`, membuat teks status Fine-Tuning dinamis (`ft_note`), dan merapikan penempatan pill `Mulai Fine-Tune (Ep 11)`, badge akurasi (`23.8%` / `100.0%`), serta label `Tebak Acak (5 Kelas = 20%)` di bawah garis `20%` agar bebas tumpang-tindih kurva.
- **Audit & Peningkatan Bab 4 (`S33–S36`), Evaluasi (`S37–S45`), Hands-On (`S46–S52`) & Keseragaman Lintas Slide (`S01–S54`):**
  - **Penyeragaman Kontrol Simulator (`S07, S08, S13, S17, S19, S24, S31, S33, S36`):** Menyeragamkan tombol aksi di seluruh simulator menjadi triplet identik **`▶ Play` ↔ `⏸ Pause`** (`btn-ui green`), **`⏭ Next`** (`btn-ui outline`), dan **`↺ Reset`** (`btn-ui outline`) dengan padding & ukuran font konsisten; menambahkan `Reset` pada S08 & S33 dan `Play / Next / Reset` pada S19 (`Sim #5 PCA`).
  - **S33–S35 (`Bab 4` Visual & Kepadatan Layout):** Menambahkan strip dinamis `#pr-scale-strip` (`Rentang Input`, `Titik Pusat Nol`, `Respon Filter ImageNet`) & tombol `Reset` pada S33; menambahkan grid 3-KPI eksperimen nyata (`Distorsi out_relu`, `Val Acc bs=4`, `Drift Probabilitas` vs `52 BN Terkunci`) pada kedua kartu S34; serta menambahkan bar proporsional *Val Acc* & kotak *3 Angka Wajib* pada S35 untuk menutup ruang kosong vertikal.
  - **Konsistensi Teks, Judul Bab & Data Lintas Sesi (`S01–S54`, Notes, Notebook):** Menjadikan seluruh judul & kicker Bab 1–4 langsung merujuk topik materi, menyelaraskan parameter MLP pada S03 & S12 agar memakai angka P02 (`752.645` param `Dense(5)` & `19,27 juta` / `19.268.357` param `Dense(128)` → `189× lebih hemat` vs CNN Klasik `101.829`), menyelaraskan split P04 (`build_assets.py` & `build_notebooks.py`) agar mengikuti split grup P03 (`135 train / 23 val / 41 locked_test_p08`), memperbaiki sisa angka statis `103` & `143`, serta menyeragamkan kicker Kamus S43 menjadi `KAMUS ISTILAH KUNCI`.
- **Pendalaman Bab 1 Bottom-Up Gaya P02 (`54 → 57` Slide · Tetap `120.0` Menit):**
  - Menambahkan 3 slide mikro berurutan sebelum Simulator #1 (`S06–S09`) agar konsep CNN dibedah dari unit paling kecil hingga membentuk 1 layer utuh, selaras alur `1 Neuron → 1 Layer → MLP` di P02:
    1. **`S06` (`1.1 Apa Itu CNN? · Dense vs Convolution`):** Menambahkan definisi eksplisit CNN berdampingan dengan perbandingan *Dense Flatten vs Conv2D*.
    2. **`S07` (`1.2 Bagian Terkecil CNN: Patch 3×3 & Kernel 3×3`):** Memperkenalkan *Receptive Field* (hanya `9` piksel tetangga vs `150.528` kabel Dense) dan 1 Kernel (`9` bobot + `1` bias = `10` parameter per channel; `28` untuk RGB) memakai piksel nyata gaun Elsa & Kernel Sobel Vertikal.
    3. **`S08` (`1.3 Apa Itu Konvolusi? · 1 Patch × 1 Kernel = 1 Neuron Output`):** Menjelaskan 3 langkah hitungan (*kali per posisi → jumlah + bias → ReLU*) dengan dua contoh nyata kontras pada foto Elsa (tepi gaun `r=10, c=13 → +2.26` vs tembok polos `r=2, c=2 → +0.02`).
    4. **`S09` (`1.4 Sliding Window, Parameter Sharing & Feature Map`):** Menunjukkan bagaimana `1` Kernel yang sama digeser melintasi `26×26 = 676` posisi untuk melahirkan `1` Feature Map (`10` parameter tetap, jauh lebih hemat dibanding Dense), sebagai jembatan langsung ke Simulator #1 (`S10`).
  - Menyelaraskan seluruh nomor slide, rujukan silang (`S02–S57`), Kamus (`S46`), Referensi (`S47–S48`), Hands-On (`S49–S55` · `51.0` menit), `presenter_notes.py`, dan notebook peserta/kunci (`P04_cnn_architectures_transfer_learning.ipynb`) sambil mempertahankan total alokasi tepat **`120.0 menit`**.


---

## Restrukturisasi Multi-Course Hub (`HaloTech/`)
- Proyek ditata ulang menjadi arsitektur **Multi-Course Hub**: root `HaloTech/` menampung mesin bersama (`tools/core/`, `tools/build_session.py`, `tools/init_session.py`, `tools/init_course.py`), SOP global (`docs/STANDAR_MATERI.md`), ikon PWA (`assets/`), katalog kursus (`courses.json`), dan portal multi-kursus (`index.html`).
- Seluruh aset, data, dokumentasi, hasil, dan skrip track Deep Learning dipindah rapi ke `courses/deep-learning/` (termasuk penyeragaman folder `scripts/sessions/P02..P04/`, pemindahan arsip ke `scripts/_archive/P04_v1/`, serta pembersihan file usang `p04_mobilenetv2_demo.keras` & `p04_model_selection.csv`).
- Uji regresi penuh pasca-restrukturisasi **PASSED 100%** di seluruh sesi aktif (`P01`, `P02`, `P03`, `P03B`, serta `P04` termasuk rebuild `build_html.py` & eksekusi notebook `SMOKE_TEST=1`).
