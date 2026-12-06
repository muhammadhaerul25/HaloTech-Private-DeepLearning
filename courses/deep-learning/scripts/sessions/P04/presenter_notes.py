"""Detailed 48-slide Presenter Notes (Beginner-Friendly P02 Standard) for P04: CNN & Transfer Learning."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

_SESSION = get_session("P04")
_DATA_PATH = _SESSION.assets_dir / "p04_data.json"
_D = json.loads(_DATA_PATH.read_text(encoding="utf-8")) if _DATA_PATH.exists() else {}

_n = _D.get("total_images", 199)
_zs_c = (_D.get("pretrained", {}).get("zeroshot", {}).get("christoph", {}).get("top3") or [{"label": "suit", "prob": 0.0}])[0]
_e1 = _D.get("e1_conv", {})
_e2 = _D.get("e2_arch", {})
_pre = _D.get("pretrained", {})
_tl = _D.get("transfer", {})
_sp = _tl.get("splits", {"train": 135, "val": 23, "locked_test_p08": 41})
_scr = _tl.get("scratch", {"final_val_acc": 52.2, "params": 101829, "train_time_sec": 54.0})
_fe = _tl.get("feature_extraction", {"final_val_acc": 91.3, "trainable_params": 6405, "train_time_sec": 58.0})
_ft = _tl.get("fine_tuning", {"final_val_acc": 91.3, "trainable_params": 1532805, "train_time_sec": 50.0})
_prep = _D.get("traps", {}).get("preprocess", {"m11": {"val_acc": 91.3}, "01": {"val_acc": 78.3}, "255": {"val_acc": 17.4}})
_bn = _D.get("traps", {}).get("batchnorm", {"val_acc_training_false": 91.3, "val_acc_training_true_bs4": 39.1})

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: [
        "Tujuan Slide (1.0 menit): Membuka sesi P04 sebagai penutup Fase Fondasi — Arsitektur CNN dan Transfer Learning.",
        "Naskah Pengajar: Tunjukkan kolase 5 karakter Frozen beserta angka nyata hasil eksperimen: melatih CNN from scratch pada dataset kecil mencapai "
        f"{_scr['final_val_acc']}%, sedangkan memakai Pretrained CNN dari ImageNet langsung melonjak ke {_fe['final_val_acc']}%.",
        "Transisi: Mari lihat peta perjalanan 120 menit dan 3 kemampuan inti hari ini.",
    ],
    2: [
        "Tujuan Slide (2.0 menit): Menjelaskan alur 120 menit proporsi 60/60 — 60 menit teori & kuis, lalu 60 menit praktik notebook & penutup.",
        "Naskah Pengajar: Tekankan bahwa kita hanya fokus membahas arsitektur CNN saja (MobileNetV2 digunakan sebagai Pretrained CNN ringan proyek).",
        "Transisi: Mari sambungkan langsung dari hasil P02 (Neural Network/Dense) dan P03 (Data Pipeline).",
    ],
    3: [
        f"Tujuan Slide (2.5 menit): Menjembatani P02–P03 ke masalah P04: hemat parameters saja belum cukup saat foto latih hanya {_sp['train']} gambar.",
        "Naskah Pengajar: Jelaskan singkat: Dense di P02 terlalu boros (jutaan weights); CNN jauh lebih hemat, tapi kalau dilatih from scratch di data sedikit hasilnya masih kurang ("
        f"{_scr['final_val_acc']}%). Ingatkan bahwa {_sp['locked_test_p08']} foto Test tetap dikunci rapat sampai P08.",
        "Transisi: Mari uji intuisi peserta lewat Tanya-Jawab #1.",
    ],
    4: [
        "Tujuan Slide (1.0 menit): Memantik partisipasi lewat Q&A #1 sebelum masuk Bab 1.",
        "Naskah Pengajar: Minta peserta klik A/B/C. Jelaskan kenapa memilih pretrained weights CNN dari ImageNet langsung memberi modal membaca garis dan bentuk.",
        "Transisi: Agar paham bagaimana CNN bekerja dari awal, mari mulai Bab 1 dengan langkah paling sederhana.",
    ],
    5: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 1 — Cara Kerja & Komponen CNN (18,0 menit).",
        "Naskah Pengajar: Putar video ilustrasi CNN langsung di panel kanan (Animasi Elsa otomatis berjalan offline; saat online dapat beralih ke Manim CNN YouTube atau klip TikTok Intro CNN).",
        "Transisi: Mulai dari pertanyaan dasar: mengapa foto perlu CNN, bukan Dense?",
    ],
    6: [
        "Tujuan Slide (2.0 menit): Mendefinisikan CNN dan membandingkan Flatten 1D vertikal vs Sliding Window 2D pada foto Elsa.",
        "Naskah Pengajar: Tunjuk gambar kiri: Flatten membentangkan gambar menjadi 1 kolom vertikal sehingga piksel atas-bawah berjauhan dan butuh jutaan weights. Gambar kanan: Conv2D menggeser sliding window 3x3 di atas gambar 2D utuh sehingga jauh lebih hemat — jelaskan juga sekilas bahwa Feature Map menampilkan skor pola (ungu gelap = 0, kuning terang = cocok), bukan warna foto asli.",
        "Transisi: Sekarang mari lihat komponen penyusun CNN satu per satu, dimulai dari Komponen #1!",
    ],
    7: [
        "Tujuan Slide (1.5 menit): Komponen #1 — Patch 3x3 (Receptive Field). Fokus tunggal pada area kecil yang dilihat CNN.",
        "Naskah Pengajar: Jelaskan bahwa CNN tidak melahap semua 150.528 piksel sekaligus, melainkan melihat Patch 3x3 piksel yang bertetangga sehingga hubungan garis dan sudut tetap terjaga.",
        "Transisi: Sudah tahu area fotonya (Patch), sekarang lihat alat pencari polanya di Komponen #2: Kernel!",
    ],
    8: [
        "Tujuan Slide (1.5 menit): Komponen #2 — Kernel / Filter 3x3. Fokus tunggal pada kernel weights pencari pola disertai video animasi 3 Kernel bekerja paralel langsung di slide (Animasi Elsa & Manim 3D Convolution).",
        "Naskah Pengajar: Samakan langsung dengan Weight di P02: Kernel adalah matriks kecil berisi weights yang awalnya random lalu diperbaiki otomatis lewat Backpropagation. Tunjukkan 3 contoh kartu bawah (Garis Tegak, Garis Mendatar, Detail Tajam) serta pemutar video animasi paralel di kanan atas.",
        "Transisi: Sekarang kita punya Patch dan Kernel. Bagaimana keduanya digabung? Lihat Komponen #3!",
    ],
    9: [
        "Tujuan Slide (1.5 menit): Menjelaskan Konvolusi, Sliding Window, Parameter Sharing, dan Feature Map secara intuitif tanpa hitungan baris yang berat.",
        "Naskah Pengajar: Tunjukkan di bagian atas: Patch x Kernel menghasilkan 1 skor kecocokan; saat Kernel yang sama digeser ke seluruh foto (Sliding Window & Parameter Sharing), kumpulan skornya membentuk 1 matriks baru bernama Feature Map (terang = cocok, gelap = tidak).",
        "Transisi: Mari lihat animasinya langsung pada foto Elsa di Simulator #1!",
    ],
    10: [
        "Tujuan Slide (2.5 menit): Simulator #1 — memutar animasi pelan konvolusi pada foto Elsa 28x28.",
        "Panduan Demo Interaktif: Klik Play / Next untuk melihat Patch merah meluncur halus di tubuh Elsa dan mengisi Feature Map. Tunjukkan tombol animasi visual Manim Convolution, 3Blue1Brown & web CNN Explainer di kanan bawah.",
        "Transisi: Sekarang mari coba langsung demo atribut CNN (Stride, Padding, Multiple Filters, ReLU) di Slide 11.",
    ],
    11: [
        "Tujuan Slide (2.0 menit): Demo Live Atribut CNN — Stride (S=1 vs S=2), Padding ('same' vs 'valid'), Multiple Filters paralel, dan ReLU (ON/OFF).",
        "Panduan Demo Interaktif: Klik tombol Pad: same/valid, S=1/S=2, dan ReLU: ON/OFF di panel kanan atas — atau tekan tombol Video untuk memutar animasi ilustrasi Padding/Stride/ReLU langsung di dalam slide (disertai ByteQuest Visual & Sesen Visualizer).",
        "Transisi: Setelah Feature Map terkumpul, bagaimana cara memperkecil ukurannya? Bandingkan Max, Min, dan Average Pooling di Slide 12!",
    ],
    12: [
        "Tujuan Slide (1.5 menit): Demo Live Pooling 2x2 — membandingkan Max Pooling, Min Pooling, dan Average Pooling pada Feature Map 4x4 & foto Elsa.",
        "Panduan Demo Interaktif: Klik Max Pooling, Min Pooling, dan Avg Pooling (atau Play) untuk melihat Output 2x2 & Pooled Elsa (13x13), lalu tekan tombol Video untuk memutar animasi ilustrasi perbandingan Max/Min/Avg Pooling langsung di slide.",
        "Transisi: Seluruh komponen Bab 1 sudah lengkap! Mari gabungkan semuanya di slide penggabungan berikut.",
    ],
    13: [
        "Tujuan Slide (1.5 menit): Slide Penggabungan Bab 1 — merangkai seluruh komponen menjadi Base Model (Feature Extractor) dan Classifier Head (plus tautan video animasi StatQuest).",
        "Naskah Pengajar: Bacakan strip resep 1 Conv Block di atas (Patch + Kernel/Stride/Pad -> Conv2D+ReLU -> Feature Map -> MaxPooling), lalu tunjukkan dua bagian utamanya: Base Model pengekstrak pola bertingkat dan Classifier Head penebak kelas. Tegaskan pembagian Base Model vs Classifier Head ini akan terus dipakai di Bab 2 & 3.",
        "Transisi: Mari lihat 1 foto Frozen mengalir melewati seluruh CNN utuh di Simulator #2!",
    ],
    14: [
        "Tujuan Slide (2.0 menit): Simulator #2 — Simulasi Full CNN (End-to-End Tahap 1–5) setara simulasi Full Neural Network P02.",
        "Panduan Demo Interaktif: Klik ▶ Full 8 Tahap untuk melihat CNN Klasik (101.829 params) melatih Anna, Elsa, Christoph, Olaf, dan Sven bergantian: Input 2D -> Conv2D+MaxPool (Feature Map nyata) -> GAP+Dense -> Softmax -> Loss & gelombang merah Backpropagation mengoreksi Kernel weights + Head weights hingga Mean Loss turun dan 5/5 foto contoh tepat!",
        "Transisi: Di 5 foto contoh ini CNN bisa hafal 5/5, tetapi apa jadinya saat diuji pada foto validasi baru dengan 135 foto latih? Lihat Slide 15.",
    ],
    15: [
        "Tujuan Slide (1.5 menit): Menutup Bab 1 dengan bukti kurva nyata CNN from Scratch pada dataset kecil.",
        "Naskah Pengajar: Tunjuk 02_cnn_scratch_limit.png: akurasi validasi mentok di "
        f"{_scr['final_val_acc']}% karena 135 foto latih tidak cukup agar random weights CNN mampu mengenali foto baru di luar hafalan (Underfitting). Solusinya ada di Bab 2: Pretrained CNN!",
        "Transisi: Masuk ke Bab 2 untuk berkenalan dengan Pretrained CNN.",
    ],
    16: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 2 — Mengenal Pretrained CNN & ImageNet (9,0 menit).",
        "Naskah Pengajar: Tunjukkan 3 chip roadmap: ImageNet & MobileNetV2 -> Isi Feature Map Nyata -> Uji Langsung Zero-Shot sebelum model dilatih ulang.",
        "Transisi: Apa itu ImageNet dan Pretrained Weights?",
    ],
    17: [
        "Tujuan Slide (2.0 menit): Menjelaskan ImageNet (>1 juta foto, 1.000 kategori benda), Pretrained Weights, dan MobileNetV2 sebagai CNN ringan proyek.",
        "Naskah Pengajar: Jelaskan perbedaan weights=None (kosong/acak) vs weights='imagenet' (sudah matang). Sorot kenapa MobileNetV2 cocok di kelas: ukurannya sangat ringan ("
        f"{_pre.get('base_size_mb', 8.61)} MB) dan siap dipakai di Google Colab.",
        "Transisi: Mari intip langsung Feature Map yang dihasilkan pretrained weights ImageNet pada foto Frozen di Simulator #3!",
    ],
    18: [
        "Tujuan Slide (2.5 menit): Simulator #3 — melihat Feature Map Pretrained CNN pada 4 kedalaman (Early -> Middle -> Deep -> Final Layer).",
        "Panduan Demo Interaktif: Pilih karakter (Elsa, Olaf, Sven) lalu klik Play / Next. Fokus pada perubahan visualnya: early layer menangkap garis tepi figurin, makin dalam makin fokus ke bentuk utuh dan latar meredup.",
        "Transisi: Kalau fitur matanya sudah setajam ini, bagaimana kalau langsung disuruh menebak foto Frozen tanpa latihan dulu?",
    ],
    19: [
        "Tujuan Slide (2.5 menit): Simulator #4 — uji Zero-Shot Inference pada foto polos & latar ramai.",
        f"Panduan Demo Interaktif: Klik Christoph (ditebak {_zs_c['label']}) lalu Elsa/Olaf Latar Ramai. Jelaskan sederhana: Base Model tidak rusak — Old Classifier Head saja yang masih berisi 1.000 benda umum ImageNet.",
        "Transisi: Mari cek pemahaman Bab 2 lewat Tanya-Jawab #2.",
    ],
    20: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #2 — mengunci kesimpulan Bab 2 sebelum masuk Transfer Learning.",
        "Naskah Pengajar: Minta peserta klik A/B/C (jawaban benar B). Pastikan peserta paham prinsip utamanya: Keep Base Model, Replace Classifier Head!",
        "Transisi: Sekarang saatnya mempraktikkan cara mengganti Classifier Head tersebut di Bab 3: Transfer Learning!",
    ],
    21: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 3 — Transfer Learning: Frozen Base & New Head (12,0 menit).",
        "Naskah Pengajar: Tunjukkan 4 chip roadmap: 3 Langkah Inti -> Simulasi Rakit Model -> 2 Tahap Pelatihan -> Bukti Akurasi Nyata pada Frozen v1.",
        "Transisi: Mulai dari 3 langkah inti Transfer Learning.",
    ],
    22: [
        "Tujuan Slide (1.5 menit): Menjelaskan definisi Transfer Learning dan 3 langkahnya (Remove Old Head via include_top=False -> Freeze Base via trainable=False -> Attach New Head GAP -> Dropout -> Dense(5)).",
        "Naskah Pengajar: Jelaskan tiap kartu secara berurutan: Remove Old Classifier Head 1.000 kelas -> Freeze Base Model agar pretrained weights ImageNet aman -> Attach New Classifier Head (GAP -> Dropout -> Dense 5) yang cuma melatih 6.405 trainable parameters.",
        "Transisi: Mari lihat ketiga langkah tadi berjalan langsung di Simulator #5!",
    ],
    23: [
        "Tujuan Slide (2.5 menit): Simulator #5 — simulasi 4 tahap merakit Frozen Base + New Head.",
        "Panduan Demo Interaktif: Klik Play atau Next dari Tahap 1 sampai Tahap 4. Arahkan perhatian ke KPI bawah: 2.257.984 weights di Base Model di-freeze dengan ikon gembok, sehingga hanya 6.405 trainable weights di New Classifier Head yang belajar.",
        "Transisi: Setelah model terpasang, ada 2 tahap cara melatihnya — mari lihat di slide berikutnya.",
    ],
    24: [
        "Tujuan Slide (2.5 menit): Membedakan Feature Extraction (Tahap 1) vs Fine-Tuning (Tahap 2) dengan bahasa yang jelas.",
        "Naskah Pengajar: Tekankan bahwa di Hands-On P04 kita memakai Tahap 1 (Feature Extraction: Frozen Base total, cepat & aman). Tahap 2 (Fine-Tuning: unfreeze Top Layers dengan Learning Rate kecil ~2e-5) cukup dikenal konsepnya sekarang dan akan didalami di P07.",
        "Transisi: Seberapa besar peningkatan akurasinya di dataset Frozen v1? Lihat bukti nyatanya di Simulator #6!",
    ],
    25: [
        "Tujuan Slide (3.5 menit): Simulator #6 — memutar balapan kurva validasi nyata CNN from Scratch vs Transfer Learning.",
        "Panduan Demo Interaktif: Klik Play untuk melihat Epoch 1–16 bergerak: kurva merah (CNN from Scratch) tertahan di "
        f"{_scr['final_val_acc']}%, sedangkan kurva biru/hijau (Transfer Learning) langsung melompat ke {_fe['final_val_acc']}% pada split sementara.",
        "Transisi: Mari cek pemahaman Bab 3 lewat Tanya-Jawab #3.",
    ],
    26: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #3 — memastikan peserta paham alasan melakukan Freeze Base di Tahap 1 sebelum Fine-Tuning.",
        "Naskah Pengajar: Minta peserta memilih jawaban (benar A). Jelaskan kenapa New Classifier Head yang masih memiliki random weights perlu dimatangkan lebih dulu.",
        "Transisi: Sebelum masuk kode Hands-On, ada 2 aturan praktis kecil yang wajib dijaga di Bab 4!",
    ],
    27: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 4 — Skala Input, BatchNorm & Alur End-to-End (7,5 menit).",
        "Naskah Pengajar: Tunjukkan 3 chip roadmap Bab 4: (1) Aturan Skala [-1, +1] preprocess_input, (2) Menjaga BatchNorm dengan training=False, dan (3) Alur Utuh End-to-End P04.",
        "Transisi: Mulai dari Aturan #1 tentang skala warna piksel.",
    ],
    28: [
        "Tujuan Slide (2.5 menit): Simulator #7 — membuktikan dampak skala input preprocess_input [-1, +1] secara langsung.",
        "Panduan Demo Interaktif: Klik berturut-turut 3 kartu di kiri: [-1, +1] benar ("
        f"{_prep['m11']['val_acc']}%), [0, +1] salah ({_prep['01']['val_acc']}%), dan [0, 255] mentah ({_prep['255']['val_acc']}%). Tunjukkan betapa fatalnya lupa preprocess_input.",
        "Transisi: Lanjut ke Aturan #2 saat memanggil Base Model di kode.",
    ],
    29: [
        "Tujuan Slide (2.0 menit): Menjelaskan Aturan #2 — selalu tulis base_model(x, training=False) agar BatchNorm running statistics bawaan ImageNet tidak ikut berubah.",
        "Naskah Pengajar: Jelaskan secara praktis: bila lupa training=False saat base di-unfreeze, akurasi validasi nyata anjlok dari "
        f"{_bn['val_acc_training_false']}% ke {_bn['val_acc_training_true_bs4']}%! Solusinya cukup pastikan selalu menulis training=False.",
        "Transisi: Terakhir, mari lihat rangkuman alur utuh P04 sebelum Kuis dan Hands-On.",
    ],
    30: [
        "Tujuan Slide (2.5 menit): Rangkuman alur lengkap P04 dari Input Foto -> preprocess_input [-1,+1] -> Frozen Base Model (training=False) -> New Classifier Head -> Prediksi 5 Karakter Frozen.",
        "Naskah Pengajar: Ajak peserta menelusuri 5 kotak alur dari kiri ke kanan, lalu tunjukkan 3 kartu hasil nyata di bawah sebagai pengingat motivasi memakai Transfer Learning.",
        "Transisi: Seluruh teori inti Bab 1–4 sudah selesai! Mari cek pemahaman dengan 5 soal kuis ringan.",
    ],
    31: [
        "Tujuan Slide (0.5 menit): Cover Evaluasi (7,0 menit) — pengantar Kuis 5 Soal, Kamus 12 Istilah Esensial, dan Referensi.",
        "Naskah Pengajar: Beri semangat bahwa kuis ini santai dan interaktif sebelum membuka notebook.",
        "Transisi: Masuk ke Kuis 1/5.",
    ],
    32: [
        "Tujuan Slide (1.0 menit): Kuis 1/5 — memprediksi ukuran output Conv2D dengan Stride 2 dan Padding Same.",
        "Naskah Pengajar: Minta peserta klik jawaban (benar B: 32x32x16). Ingatkan Stride 2 membelah tinggi/lebar separuh dan jumlah channel mengikuti jumlah filter (16).",
        "Transisi: Lanjut ke Kuis 2/5.",
    ],
    33: [
        "Tujuan Slide (1.0 menit): Kuis 2/5 — alasan CNN jauh lebih hemat parameter dibanding Dense.",
        "Naskah Pengajar: Konfirmasi jawaban B (Parameter Sharing memakai ulang kernel weights yang sama di seluruh foto).",
        "Transisi: Lanjut ke Kuis 3/5.",
    ],
    34: [
        "Tujuan Slide (1.0 menit): Kuis 3/5 — tindakan tepat saat label Zero-Shot ImageNet meleset.",
        "Naskah Pengajar: Konfirmasi jawaban B (lepas Old Classifier Head dengan include_top=False, freeze Base Model, pasang New Classifier Head 5 kelas).",
        "Transisi: Lanjut ke Kuis 4/5.",
    ],
    35: [
        "Tujuan Slide (1.0 menit): Kuis 4/5 — membedakan Feature Extraction (Tahap 1) dan Fine-Tuning (Tahap 2).",
        "Naskah Pengajar: Konfirmasi jawaban A. Ingatkan kembali mengapa Fine-Tuning memakai Learning Rate sangat kecil.",
        "Transisi: Masuk ke Kuis 5/5.",
    ],
    36: [
        "Tujuan Slide (1.0 menit): Kuis 5/5 — mengunci ingatan tentang preprocess_input [-1,+1] dan training=False.",
        "Naskah Pengajar: Konfirmasi jawaban B. Dua aturan ini langsung dipakai di Hands-On Langkah 4 & 5.",
        "Transisi: Mari lihat Kamus 12 Istilah Esensial sebagai rujukan cepat selama praktikum.",
    ],
    37: [
        "Tujuan Slide (1.5 menit): Kamus 12 Istilah Esensial (3 istilah inti per Bab) — alat bantu cepat selama mengerjakan notebook.",
        "Panduan Demo Interaktif: Tunjukkan kolom pencarian dan tombol SXX untuk melompat cepat ke slide materi terkait.",
        "Transisi: Dua slide berikut berisi daftar Referensi Materi opsional termasuk klip video simulasi CNN.",
    ],
    38: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 1/2 (Fondasi CNN) berisi klip visual inline/TikTok Pengantar CNN, animasi Manim visual (JS Verse, MyEncyclopedia, mathlive, ByteQuest, Learning with Rev, henrysdev, 3Blue1Brown), Coursera, dan CNN Explainer.",
        "Naskah Pengajar: Sebutkan bahwa seluruh sumber video difokuskan pada animasi ilustrasi visual tanpa ceramah panjang.",
        "Transisi: Lanjut ke Referensi Bagian 2/2.",
    ],
    39: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 2/2 (Transfer Learning) untuk bacaan mandiri opsional.",
        "Naskah Pengajar: Sorot tutorial resmi TensorFlow berbahasa Indonesia sebagai panduan utama dekat dengan notebook kita.",
        "Transisi: Sekarang saatnya praktik langsung! Buka notebook P04.",
    ],
    40: [
        "Tujuan Slide (1.0 menit): Cover Hands-On (56,0 menit praktik) — mengenalkan 6 langkah mikro Visual-First (8 # TODO) di notebook P04.",
        "Naskah Pengajar: Pastikan peserta membuka P04_cnn_architectures_transfer_learning.ipynb dan menjalankan sel Setup 1/3–3/3 + alat visualisasi.",
        "Transisi: Mulai dari Hands-On Langkah 1.",
    ],
    41: [
        "Tujuan Slide (9.0 menit): Hands-On Langkah 1 — memprediksi ukuran output saat Stride=2 (# TODO 1), melihat hasil filter Sobel + MaxPool pada foto Elsa, dan membandingkan parameter Conv2D vs Dense (# TODO 2).",
        "Naskah Pengajar: Dampingi peserta mengisi baris TODO pendek lalu amati garis tepi Elsa yang muncul jelas di gambar output.",
        "Transisi: Lanjut ke Langkah 2.",
    ],
    42: [
        "Tujuan Slide (9.0 menit): Hands-On Langkah 2 — memuat MobileNetV2 ImageNet (# TODO 3) dan menguji prediksi Zero-Shot pada 5 karakter Frozen.",
        "Naskah Pengajar: Ajak peserta mengamati label ImageNet yang meleset di galeri 5 foto dan bedakan jumlah parameters Base Model (2.257.984) vs Full beserta Old Classifier Head 1.000 kelas (3.538.984).",
        "Transisi: Lanjut ke Langkah 3.",
    ],
    43: [
        "Tujuan Slide (9.0 menit): Hands-On Langkah 3 — memuat Base Model tanpa Old Head (# TODO 4, include_top=False) dan memplot 4 kedalaman Slide 18 di kode MobileNetV2 (Conv1_relu, block_6, block_13, out_relu).",
        "Naskah Pengajar: Pastikan assert shape (None, 7, 7, 1280) lolos dan tunjukkan perubahan dari garis tepi tajam hingga bentuk abstrak.",
        "Transisi: Lanjut ke Langkah 4.",
    ],
    44: [
        "Tujuan Slide (9.0 menit): Hands-On Langkah 4 — menerapkan preprocess_input (# TODO 5) dan mengecek histogram skala [-1, +1].",
        "Naskah Pengajar: Pastikan muncul nilai negatif dan rata-rata mendekati 0 pada histogram hijau.",
        "Transisi: Lanjut ke Langkah 5 untuk melatih model Transfer Learning!",
    ],
    45: [
        "Tujuan Slide (10.0 menit): Hands-On Langkah 5 — freeze Base Model & pasang training=False (# TODO 6), pasang New Classifier Head (# TODO 7), lalu menjalankan training Tahap 1.",
        "Naskah Pengajar: Cek jumlah trainable parameters = 6.405 lalu amati kurva validasi melonjak jauh di atas tebakan acak.",
        "Transisi: Lanjut ke langkah terakhir, Langkah 6.",
    ],
    46: [
        "Tujuan Slide (10.0 menit): Hands-On Langkah 6 — melatih pembanding CNN from Scratch, mengekspor results/p04_scratch_vs_transfer.csv (# TODO 8), dan menulis 1 paragraf draf Bab Metode.",
        "Naskah Pengajar: Pastikan file CSV tersimpan dan beri waktu peserta menuliskan paragrafnya sendiri memakai angka asli hasil eksekusi.",
        "Transisi: Mari tutup sesi dengan 3 Poin Utama hari ini.",
    ],
    47: [
        "Tujuan Slide (2.0 menit): Merangkum 3 poin utama P04 dengan bahasa sederhana.",
        "Naskah Pengajar: Ulangi singkat: (1) CNN membaca lokal & hemat weights, (2) Transfer Learning memakai ulang Pretrained Base Model ImageNet, (3) Selalu jaga preprocess_input [-1,+1], training=False, dan Test set terkunci hingga P08.",
        "Transisi: Masuk ke slide penutup.",
    ],
    48: [
        "Tujuan Slide (1.0 menit): Menutup sesi P04 & menandai selesainya Fase Fondasi (P01–P04).",
        "Naskah Pengajar: Berikan apresiasi atas seluruh latihan hari ini dan kenalkan singkat P05 (Metodologi Data, Splitting & Desain Eksperimen).",
        "Transisi: Sesi selesai — beri kesempatan tanya jawab penutup.",
    ],
}
