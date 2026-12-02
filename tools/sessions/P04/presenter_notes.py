"""Detailed 54-slide Presenter Notes (P02 3-Part Standard) for P04: CNN & Transfer Learning."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

_SESSION = get_session("P04")
_DATA_PATH = _SESSION.assets_dir / "p04_data.json"
_D = json.loads(_DATA_PATH.read_text(encoding="utf-8")) if _DATA_PATH.exists() else {}

_n = _D.get("total_images", 143)
_e1 = _D.get("e1_conv", {})
_e2 = _D.get("e2_arch", {})
_pre = _D.get("pretrained", {})
_e5 = _D.get("e5_pca", {})
_tl = _D.get("transfer", {})
_sp = _tl.get("splits", {"train": 103, "val": 20, "locked_test_p08": 20})
_scr = _tl.get("scratch", {"final_val_acc": 20.0, "params": 101829, "train_time_sec": 47.0})
_fe = _tl.get("feature_extraction", {"final_val_acc": 75.0, "trainable_params": 6405, "train_time_sec": 52.3})
_ft = _tl.get("fine_tuning", {"final_val_acc": 80.0, "trainable_params": 1532805, "train_time_sec": 48.2})
_prep = _D.get("traps", {}).get("preprocess", {"m11": {"val_acc": 75.0}, "01": {"val_acc": 65.0}, "255": {"val_acc": 20.0}})
_bn = _D.get("traps", {}).get("batchnorm", {"val_acc_training_false": 75.0, "val_acc_training_true_bs4": 25.0, "feature_rel_diff_bs4_pct": 132.8})

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: [
        "Tujuan Slide (1.0 menit): Membuka sesi P04 sebagai penutup Fase Fondasi dengan satu fokus tajam — CNN & Transfer Learning.",
        "Naskah Pengajar: Tunjukkan kolase 5 karakter Frozen di sisi kanan beserta angka nyata hasil eksperimen: melatih CNN dari nol pada dataset kecil mentok di "
        f"{_scr['final_val_acc']}%, sedangkan meminjam pengalaman Pretrained CNN langsung melompat ke {_fe['final_val_acc']}% lalu {_ft['final_val_acc']}%.",
        "Transisi: Mari lihat peta perjalanan 120 menit dan 3 kemampuan yang akan kita kuasai hari ini.",
    ],
    2: [
        "Tujuan Slide (2.0 menit): Menjelaskan alur 120 menit bergaya P02 — 64,5 menit teori visual + kuis/kamus, lalu 55,5 menit praktik notebook Visual-First & penutup.",
        "Naskah Pengajar: Tekankan bahwa kita hanya fokus memakai CNN (bukan membandingkan banyak arsitektur berbeda). MobileNetV2 di sesi ini diperlakukan sebagai Pretrained CNN ringan yang sudah belajar jutaan foto.",
        "Transisi: Sebelum masuk teori baru, mari sambungkan langsung dari hasil pertemuan P03.",
    ],
    3: [
        "Tujuan Slide (2.0 menit): Menjembatani P02–P03 ke masalah utama P04: hemat parameter saja belum cukup saat foto latih hanya sekitar 100 gambar.",
        "Naskah Pengajar: Sorot perbandingan angka nyata: MLP P03 tembus 9,64 juta param, CNN Klasik P03 jauh lebih hemat (101.829 param), tetapi saat dilatih dari bobot acak validasinya masih "
        f"{_scr['final_val_acc']}%. Ingatkan pula kebijakan metodologi: {_sp['locked_test_p08']} foto Test dikunci rapat sampai P08.",
        "Transisi: Mari uji intuisi peserta lewat pertanyaan pemantik pertama.",
    ],
    4: [
        "Tujuan Slide (1.0 menit): Memantik partisipasi aktif peserta lewat Q&A #1 sebelum masuk Bab 1.",
        "Naskah Pengajar: Ajak peserta mengklik opsi A/B/C langsung di layar. Jelaskan kenapa opsi A (memperbesar ke 4K) dan opsi C (500 epoch) tidak menambah keragaman pola, sedangkan opsi B (meminjam bobot CNN terlatih ImageNet) langsung memberi 'pengalaman melihat'.",
        "Transisi: Agar benar-benar paham apa yang dipinjam dari Pretrained CNN, mari bedah dulu cara CNN melihat foto di Bab 1.",
    ],
    5: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 1 (15 menit) — menguatkan fondasi CNN dari sudut pandang foto Frozen.",
        "Naskah Pengajar: Sampaikan bahwa Bab 1 menjawab 3 pertanyaan sederhana: mengapa bukan Dense, bagaimana Kernel/Stride/Padding/Pooling bekerja, dan kenapa CNN dari nol masih kesulitan di data kecil.",
        "Transisi: Mulai dari alasan pertama mengapa Dense gagal saat melihat foto.",
    ],
    6: [
        "Tujuan Slide (1.5 menit): Membandingkan secara tajam Dense Layer vs Conv2D pada ukuran foto nyata 224x224x3.",
        "Naskah Pengajar: Tunjukkan dua kelemahan Dense: Flatten memutus hubungan piksel bertetangga dan 1 layer Dense(32) langsung memakan "
        f"{_e2.get('single_dense32_params', 4816928):,} parameter. Bandingkan dengan Conv2D(32, 3x3) yang hanya butuh {_e2.get('single_conv32_params', 896):,} parameter — hemat {_e2.get('param_sharing_ratio', 5376):,.0f} kali berkat Parameter Sharing.",
        "Transisi: Bagaimana tepatnya jendela 3x3 ini menghitung angka? Mari coba langsung di Simulator #1.",
    ],
    7: [
        "Tujuan Slide (2.5 menit): Mendemonstrasikan operasi konvolusi 2D secara konkret pada grid piksel nyata 16x16 foto Elsa.",
        "Panduan Demo Interaktif: Klik tombol Play atau +1 Kotak; ganti kernel antara Sobel Vertikal, Sobel Horizontal, dan Pertajam; klik langsung beberapa sel di foto Elsa untuk melihat perkalian 9 angka masuk ke Feature Map + ReLU. Tekankan bahwa di CNN asli, angka kernel dipelajari otomatis oleh Backpropagation.",
        "Transisi: Perhatikan di simulator tadi input 16x16 menyusut jadi 14x14. Kenapa bisa menyusut? Mari zoom-in ke Stride dan Padding.",
    ],
    8: [
        "Tujuan Slide (1.5 menit): Zoom-In geometri konvolusi — mengatur ukuran Feature Map lewat Stride (S) dan Padding (P).",
        "Panduan Demo Interaktif: Klik preset Slide 07 (16->14), lalu pindah ke Same S=1 (224->224) dan Same S=2 (224->112). Tunjukkan bahwa rumus lantai (N - K + 2P)/S + 1 mudah dicek langsung lewat slider.",
        "Transisi: Satu kernel menghasilkan satu peta. Bagaimana jika kita ingin mendeteksi puluhan pola sekaligus?",
    ],
    9: [
        "Tujuan Slide (1.5 menit): Menjelaskan tumpukan banyak filter paralel dan peran ReLU pada foto Elsa nyata.",
        "Naskah Pengajar: Tunjuk gambar 01_conv_filters_relu.png: 1 filter menghasilkan 1 Feature Map, 32 filter menghasilkan 32 channel. Sorot hasil Sobel mentah yang mengandung "
        f"{_e1.get('sobel_v_neg_pct', 47.9)}% nilai negatif — ReLU mengubah nilai negatif jadi nol agar sinyal pola yang cocok tetap menonjol.",
        "Transisi: Setelah peta fitur terbentuk, bagaimana CNN meringkas ukuran peta agar cepat dan tahan geseran?",
    ],
    10: [
        "Tujuan Slide (1.5 menit): Memahami MaxPooling2D(2x2) sebagai perangkum spasial tanpa parameter baru.",
        "Naskah Pengajar: Arahkan perhatian ke diagram 4x4 -> 2x2: setiap blok 2x2 cukup diambil nilai terbesarnya, menghemat 75% jumlah sel dan tahan terhadap geseran kecil figurin. Jelaskan sekilas bedanya dengan GAP yang dipakai sekali di ujung CNN.",
        "Transisi: Mari cek pemahaman soal ukuran output konvolusi lewat Tanya-Jawab #2.",
    ],
    11: [
        "Tujuan Slide (1.0 menit): Checkpoint Q&A #2 sesuai bank soal PLAN mengenai efek Stride 2.",
        "Naskah Pengajar: Biarkan peserta menghitung dulu 224x224x3 -> Conv2D(32, K=3, S=2, Same). Pastikan peserta tidak terkecoh oleh opsi C (channel berubah mengikuti 32 filter, bukan tetap 3 RGB).",
        "Transisi: Sekarang kita gabungkan semua potongan tadi menjadi satu CNN utuh.",
    ],
    12: [
        "Tujuan Slide (2.0 menit): Memperkenalkan anatomi 2 bagian CNN: Badan (Ekstraktor Fitur) dan Kepala (Klasifikasi).",
        "Naskah Pengajar: Bacakan tabel nyata CNN Klasik P03 (101.829 param) dari atas ke bawah: tinggi & lebar menyusut (224 -> 112 -> 56 -> 28), sementara jumlah filter naik (32 -> 64 -> 128), lalu GAP dan Dense Softmax menebak 5 karakter. Tekankan struktur 2 bagian ini karena menjadi kunci Transfer Learning di Bab 3.",
        "Transisi: Mari lihat aliran satu foto Frozen melewati CNN Klasik ini di Simulator #2.",
    ],
    13: [
        "Tujuan Slide (2.0 menit): Simulator #2 — melacak aliran satu foto melewati CNN Klasik P03 yang dilatih dari nol.",
        "Panduan Demo Interaktif: Pilih beberapa karakter lewat chip di kiri, lalu klik Play / +1 Tahap. Sorot hasil probabilitas nyata di kanan: semua kelas masih berkerumun dekat 20% karena model baru lahir dengan data kecil.",
        "Transisi: Mari lihat bukti kurva training 12 epoch-nya di slide berikutnya.",
    ],
    14: [
        "Tujuan Slide (1.0 menit): Menutup Bab 1 dengan bukti empiris bahwa CNN dari nol mentok di data kecil.",
        "Naskah Pengajar: Tunjuk grafik 02_cnn_scratch_limit.png — Val Acc datar di "
        f"{_scr['final_val_acc']}% pada {_sp['train']} foto latih. Tekankan kalimat jembatan: CNN-nya tidak salah, ia hanya butuh pengalaman visual lebih banyak.",
        "Transisi: Dari mana kita mendapatkan CNN yang sudah berpengalaman? Mari masuk Bab 2!",
    ],
    15: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 2 (10 menit) — mengenal Pretrained CNN yang sudah lulus dari ImageNet.",
        "Naskah Pengajar: Sampaikan bahwa di Bab 2 kita akan 'mengintip' langsung isi bobot ImageNet pada foto Frozen sebelum melatih apa pun.",
        "Transisi: Apa sebenarnya ImageNet dan Pretrained Weights?",
    ],
    16: [
        "Tujuan Slide (2.0 menit): Menjelaskan ImageNet, arti file Pretrained Weights, dan peran MobileNetV2 sebagai Pretrained CNN proyek.",
        "Naskah Pengajar: Bedakan weights=None (bobot acak) vs weights='imagenet' (file angka W & b matang). Jelaskan cukup 1 kalimat bahwa MobileNetV2 adalah CNN 154 layer yang ringan ("
        f"{_pre.get('base_size_mb', 8.61)} MB) sehingga nyaman dijalankan di Google Colab gratis maupun laptop biasa.",
        "Transisi: Seperti apa 'penglihatan' bobot ImageNet saat melihat foto Elsa? Kita buka Simulator #3.",
    ],
    17: [
        "Tujuan Slide (2.5 menit): Simulator #3 — mengamati langsung Feature Map nyata MobileNetV2 ImageNet di 4 kedalaman.",
        "Panduan Demo Interaktif: Ganti karakter (Elsa, Olaf, Sven) dan klik Play atau geser dari Kedalaman 1 (Conv1_relu: bentuk tepi tajam) sampai Kedalaman 4 (out_relu 7x7x1280: konsep abstrak). Sebutkan bahwa out_relu inilah yang kelak dipakai Grad-CAM di P08.",
        "Transisi: Kalau fiturnya sejelas ini, bagaimana kalau kita langsung suruh menebak foto Frozen tanpa training?",
    ],
    18: [
        "Tujuan Slide (1.5 menit): Simulator #4 — uji Zero-Shot ImageNet untuk membangun motivasi kuat Transfer Learning.",
        "Panduan Demo Interaktif: Klik tiap karakter (termasuk Elsa & Olaf latar ramai). Tertawakan bersama label aneh seperti 'hammer' untuk Kristoff atau 'Band_Aid' untuk Elsa, lalu jelaskan penyebabnya: ImageNet tidak punya 5 kelas Frozen.",
        "Transisi: Lalu bagaimana kita yakin badan CNN-nya benar-benar pintar meski labelnya meleset? Lihat bukti PCA di slide berikut!",
    ],
    19: [
        "Tujuan Slide (1.5 menit): Simulator #5 — bukti visual memukau dari proyeksi PCA 2D seluruh foto Frozen.",
        "Panduan Demo Interaktif: Klik '1. Piksel Mentah' (titik bercampur, 1-NN "
        f"{_e5.get('raw_1nn_acc', 58.7)}%), lalu klik '2. Fitur ImageNet 1280-d' atau Play Transisi! Ajak peserta melihat seluruh {_n} titik foto terbang membentuk kelompok karakter sendiri dengan 1-NN melompat ke {_e5.get('feat_1nn_acc', 82.5)}% tanpa 1 epoch training pun!",
        "Transisi: Mengapa fitur ImageNet bisa begitu serbaguna pada foto mainan Frozen?",
    ],
    20: [
        "Tujuan Slide (1.0 menit): Menjelaskan prinsip fitur umum di layer awal vs fitur spesifik di layer akhir (Yosinski [CEK LINK]).",
        "Naskah Pengajar: Tunjukkan gradien 4 kotak dari kiri ke kanan: layer awal (tepi/warna) dan tengah (tekstur) sangat umum -> bekukan & simpan; layer atas boleh dipoles pelan nanti; kepala lama 1.000 kelas -> buang dan ganti 5 kelas Frozen.",
        "Transisi: Mari cek pemahaman Bab 2 lewat Tanya-Jawab #3.",
    ],
    21: [
        "Tujuan Slide (1.0 menit): Checkpoint Q&A #3 — membedakan kegagalan kepala 1.000 kelas vs kecerdasan badan Pretrained CNN.",
        "Naskah Pengajar: Minta peserta memilih A/B/C. Pastikan peserta bisa menjelaskan dengan kata sendiri bahwa kita menyimpan badan ekstraktor fitur dan hanya mengganti kepala klasifikasinya.",
        "Transisi: Kini saatnya membedah langkah demi langkah Transfer Learning di Bab 3!",
    ],
    22: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 3 (16,5 menit) — inti utama sesi: membangun Base Beku + Head Baru dan strategi 2 tahap.",
        "Naskah Pengajar: Sampaikan bahwa Bab 3 disusun mirip Bab 3 P02: satu simulasi besar, dilanjutkan 3 slide Zoom-In bagian head, lalu strategi Feature Extraction vs Fine-Tuning.",
        "Transisi: Mulai dari definisi lugas dan 3 syarat Transfer Learning efektif.",
    ],
    23: [
        "Tujuan Slide (1.5 menit): Menjelaskan definisi Transfer Learning, analogi sehari-hari, dan 3 syarat agar efektif.",
        "Naskah Pengajar: Gunakan analogi membaca buku resep baru tanpa belajar mengeja abjad dari nol. Tekankan syarat ke-3 (format input cocok) sebagai jembatan awal ke jebakan preprocess_input di Bab 4.",
        "Transisi: Sekarang mari lakukan 'operasi bedah kepala' CNN langkah demi langkah di Simulator #6.",
    ],
    24: [
        "Tujuan Slide (2.5 menit): Big Sim #6 — memvisualisasikan 4 tahap merakit model Transfer Learning (induk Zoom-In S25–S27).",
        "Panduan Demo Interaktif: Klik Play atau +1 Tahap dari Tahap 1 (Full 1.000 kelas) -> Tahap 2 (include_top=False) -> Tahap 3 (base.trainable=False, 2,26 juta bobot dikunci) -> Tahap 4 (pasang Head Baru, cuma 6.405 param yang dilatih!).",
        "Transisi: Mari zoom-in satu per satu ke 3 layer di dalam Head Baru: GAP, Dropout, dan Dense Softmax 5.",
    ],
    25: [
        "Tujuan Slide (1.5 menit): Zoom-In A (GAP) — menunjukkan angka nyata Channel terkuat foto Elsa berubah dari 7x7 menjadi 1 angka.",
        "Naskah Pengajar: Tunjuk grid 7x7 nyata Elsa dan rata-ratanya. Tekankan mengapa kita memakai GAP bukan Flatten: hemat 49x parameter di head (6.405 vs 313.605) sehingga jauh lebih aman dari overfitting.",
        "Transisi: Setelah 1.280 fitur diringkas oleh GAP, mengapa perlu ada Dropout(0.25)?",
    ],
    26: [
        "Tujuan Slide (1.0 menit): Zoom-In B (Dropout) — menjelaskan cara kerja Dropout saat training vs saat evaluasi.",
        "Naskah Pengajar: Tunjukkan diagram kiri (25% fitur dimatikan acak saat training agar model tidak curang menghafal 1 ciri saja) vs kanan (100% aktif otomatis saat evaluasi/prediksi, 0 param tambahan).",
        "Transisi: Terakhir, mari lihat ujung output Dense(5, softmax) di Zoom-In C.",
    ],
    27: [
        "Tujuan Slide (1.5 menit): Zoom-In C (Dense Softmax 5) — menyambungkan langsung ke ilmu P02 dengan probabilitas nyata Elsa.",
        "Naskah Pengajar: Tunjukkan rumus (1.280 x 5) + 5 = 6.405 param (hanya 0,28% dari total model!). Bandingkan bar probabilitas nyata Elsa yang sudah yakin tinggi dengan hasil CNN dari nol di Slide 13.",
        "Transisi: Mari latihan cepat menghitung trainable parameter di Tanya-Jawab #4.",
    ],
    28: [
        "Tujuan Slide (1.0 menit): Checkpoint Q&A #4 — memastikan peserta paham menghitung parameter head dan arti base beku.",
        "Naskah Pengajar: Beri waktu 20 detik untuk menghitung 8 kelas: (1.280 x 8) + 8 = 10.248. Sorot kenapa opsi C salah (base sedang beku).",
        "Transisi: Setelah Tahap 1 (Base Beku) selesai, bisakah kita meningkatkan akurasi sedikit lagi? Kenali Fine-Tuning di Simulator #7.",
    ],
    29: [
        "Tujuan Slide (2.5 menit): Simulator #7 — membandingkan Feature Extraction (N=0) vs Fine-Tuning (buka N layer teratas).",
        "Panduan Demo Interaktif: Klik preset FE (0) -> FT Ideal (30) -> Buka Semua (154) sambil menyorot bar warna, jumlah trainable parameter nyata, dan saran Learning Rate (1e-3 turun ke 2e-5). Ingatkan bahwa resep lengkap callbacks & fine-tuning akan dibahas penuh di P07.",
        "Transisi: Kapan strategi Feature Extraction cukup dan kapan perlu Fine-Tuning lebih dalam?",
    ],
    30: [
        "Tujuan Slide (2.0 menit): Menjelaskan Matriks 2x2 panduan strategi Transfer Learning berdasarkan ukuran data & kemiripan domain.",
        "Naskah Pengajar: Tunjuk kuadran kiri atas bertanda bintang sebagai posisi proyek Frozen kita (data kecil + foto kamera nyata -> Feature Extraction dulu, lalu Fine-Tuning tipis).",
        "Transisi: Mari buktikan semua teori Bab 3 dalam balapan kurva nyata pada dataset Frozen v1!",
    ],
    31: [
        "Tujuan Slide (2.5 menit): Simulator #8 — memutar balapan kurva validasi nyata CNN dari nol vs Feature Extraction vs Fine-Tuning.",
        "Panduan Demo Interaktif: Klik Play Balapan untuk menyaksikan Epoch 1–16 bergerak: kurva merah (Scratch) datar di "
        f"{_scr['final_val_acc']}%, kurva biru (Base Beku) melejit ke {_fe['final_val_acc']}%, lalu kurva hijau (Fine-Tuning) naik lagi ke {_ft['final_val_acc']}%. Ingatkan bahwa ini split sementara train/val.",
        "Transisi: Angka bagus ini bisa hancur seketika jika terkena 2 jebakan praktis. Mari masuk Bab 4!",
    ],
    32: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 4 (9,5 menit) — dua jebakan paling sering dialami praktisi + keputusan proyek + Ultimate Simulator.",
        "Naskah Pengajar: Sampaikan bahwa Bab 4 adalah 'asuransi' agar kode Transfer Learning di P06–P07 nanti selalu stabil dan bebas bug tersembunyi.",
        "Transisi: Lihat jebakan nomor 1 di Simulator #9.",
    ],
    33: [
        "Tujuan Slide (2.5 menit): Simulator #9 — membuktikan dampak lupa preprocess_input [-1, +1] secara langsung pada model terlatih.",
        "Panduan Demo Interaktif: Klik berturut-turut 3 kartu kiri: [-1,+1] benar ("
        f"{_prep['m11']['val_acc']}%), [0,+1] salah ({_prep['01']['val_acc']}%), dan [0,255] mentah ({_prep['255']['val_acc']}%). Tunjukkan pergeseran nilai min/mean/max dan tebakan Elsa yang ikut kacau.",
        "Transisi: Jebakan kedua lebih halus lagi — sering lolos tanpa error, tetapi menghancurkan akurasi saat Fine-Tuning!",
    ],
    34: [
        "Tujuan Slide (2.0 menit): Menjelaskan Jebakan #2 — BatchNormalization dan kewajiban memanggil base_model(x, training=False).",
        "Naskah Pengajar: Jelaskan MobileNetV2 memiliki 52 layer BatchNorm yang menyimpan statistik ImageNet. Tunjukkan bukti eksperimen nyata kita: lupa training=False saat base dibuka mendistorsi fitur "
        f"{_bn.get('feature_rel_diff_bs4_pct', 132.8)}% dan menjatuhkan Val Acc dari {_bn['val_acc_training_false']}% ke {_bn['val_acc_training_true_bs4']}%! Solusinya sederhana: selalu tulis base_model(x, training=False).",
        "Transisi: Dengan semua bukti nyata tadi, mari rangkum alasan pemilihan Transfer Learning untuk kandidat Bab Metode.",
    ],
    35: [
        "Tujuan Slide (2.0 menit): Menyajikan tabel bukti nyata dan kerangka paragraf (slot kosong) untuk kandidat Bab Metode peserta.",
        "Naskah Pengajar: Bacakan tabel 3 baris di kiri. Jelaskan bahwa kerangka di kanan bukan jawaban jadi — di Hands-On Langkah 6 peserta akan mengisinya dengan angka hasil eksekusinya sendiri.",
        "Transisi: Sebelum masuk Kuis & Hands-On, mari lihat seluruh alur P04 beraksi sekaligus di Ultimate Simulator!",
    ],
    36: [
        "Tujuan Slide (2.5 menit): Ultimate Simulator End-to-End (bergaya Slide 33 P02) — merangkai seluruh pipa Transfer Learning dari Epoch 0 sampai Epoch 16.",
        "Panduan Demo Interaktif: Klik 'Play Full 16 Epoch' untuk memperlihatkan ke-5 karakter bergantian belajar dari tebakan acak (Epoch 0) hingga skor showcase naik drastis di akhir Tahap 1 & Tahap 2, lengkap dengan kurva Val Acc & Val Loss nyata.",
        "Transisi: Seluruh teori Bab 1–4 sudah tuntas! Mari segarkan ingatan dengan 5 soal kuis singkat sebelum membuka notebook.",
    ],
    37: [
        "Tujuan Slide (0.5 menit): Cover Evaluasi — pengantar Kuis 5 Soal, Kamus 16 Istilah, dan 12 Referensi Materi.",
        "Naskah Pengajar: Beri semangat bahwa kuis ini santai dan interaktif untuk memastikan konsep inti sudah menempel sebelum praktik kode.",
        "Transisi: Masuk ke Kuis 1/5.",
    ],
    38: [
        "Tujuan Slide (1.0 menit): Kuis 1/5 — menghitung ukuran output Conv2D dengan Stride 2 dan Padding Same.",
        "Naskah Pengajar: Minta peserta klik jawaban A/B/C di layar (jawaban benar B: 32x32x16). Pastikan paham mengapa channel berubah dari 3 ke 16.",
        "Transisi: Lanjut ke Kuis 2/5 tentang Parameter Sharing.",
    ],
    39: [
        "Tujuan Slide (1.0 menit): Kuis 2/5 — alasan CNN jauh lebih hemat parameter dibanding Dense.",
        "Naskah Pengajar: Ajak peserta memilih jawaban (benar B: Parameter Sharing memakai ulang bobot 3x3 di seluruh foto). Hubungkan kembali dengan angka 896 vs 4,8 juta.",
        "Transisi: Lanjut ke Kuis 3/5 tentang Zero-Shot dan bobot ImageNet.",
    ],
    40: [
        "Tujuan Slide (1.0 menit): Kuis 3/5 — tindakan tepat saat label Zero-Shot ImageNet meleset.",
        "Naskah Pengajar: Konfirmasi jawaban B (include_top=False, bekukan base, pasang Head 5 kelas baru). Pastikan peserta tidak membuang bobot ImageNet hanya karena label awal salah.",
        "Transisi: Lanjut ke Kuis 4/5 tentang Feature Extraction vs Fine-Tuning.",
    ],
    41: [
        "Tujuan Slide (1.0 menit): Kuis 4/5 — membedakan Tahap 1 (Feature Extraction) dan Tahap 2 (Fine-Tuning).",
        "Naskah Pengajar: Konfirmasi jawaban A. Tekankan kembali mengapa Fine-Tuning memakai Learning Rate sangat kecil (~2e-5), bukan besar.",
        "Transisi: Soal terakhir, Kuis 5/5 tentang dua jebakan praktik.",
    ],
    42: [
        "Tujuan Slide (1.0 menit): Kuis 5/5 — mengunci ingatan tentang preprocess_input [-1,+1] dan training=False.",
        "Naskah Pengajar: Konfirmasi jawaban B. Ingatkan dua angka anjlok nyata (20% dan 25%) sebagai pengingat permanen saat ngoding nanti.",
        "Transisi: Mari lihat Kamus 16 Istilah sebagai contekan cepat selama praktikum.",
    ],
    43: [
        "Tujuan Slide (2.0 menit): Kamus 16 Istilah Kunci (4 Bab) — alat bantu peserta saat menemui istilah teknis di notebook.",
        "Panduan Demo Interaktif: Tunjukkan kotak pencarian cepat, filter Bab 1–4, serta klik salah satu tombol SXX untuk membuktikan peserta bisa langsung melompat ke slide penjelasannya.",
        "Transisi: Dua slide berikut adalah daftar Referensi Materi opsional untuk dipelajari di luar kelas, lalu kita langsung mulai Hands-On!",
    ],
    44: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 1/2 (Fondasi CNN) untuk bacaan mandiri opsional.",
        "Naskah Pengajar: Cukup sebutkan singkat (tidak perlu dibaca satu per satu di kelas): ada CNN Explainer interaktif dan Coursera Week 1. Seluruh tautan berasal dari docs/PLAN.md.",
        "Transisi: Lanjut sepintas ke Referensi Bagian 2/2.",
    ],
    45: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 2/2 (Transfer Learning) untuk bacaan mandiri opsional.",
        "Naskah Pengajar: Sorot kartu #7 (Tutorial Resmi TensorFlow berbahasa Indonesia) sebagai rujukan utama yang paling dekat dengan notebook kita hari ini.",
        "Transisi: Saatnya praktik langsung! Buka notebook P04.",
    ],
    46: [
        "Tujuan Slide (1.0 menit): Cover Hands-On — mengenalkan 6 langkah mikro Visual-First (8 # TODO) di notebook P04.",
        "Naskah Pengajar: Pastikan peserta sudah membuka P04_cnn_architectures_transfer_learning.ipynb dan menjalankan Setup 1/3, 2/3, 3/3 serta Tahap 0.2 Alat Visualisasi Siap Pakai hingga muncul tanda centang.",
        "Transisi: Mulai dari Hands-On Langkah 1 (Konvolusi & Conv2D).",
    ],
    47: [
        "Tujuan Slide (8.5 menit): Hands-On Langkah 1 — menghitung ukuran output (# TODO 1), melihat hasil Sobel + MaxPool nyata pada Elsa, dan membuktikan Parameter Sharing (# TODO 2).",
        "Naskah Pengajar: Dampingi peserta mengisi 1–2 baris TODO. Setelah gambar tepi Elsa muncul, ajak peserta membandingkan gambar Sobel Vertikal vs MaxPool 32x32.",
        "Transisi: Lanjut ke Langkah 2 untuk memuat Pretrained CNN ImageNet.",
    ],
    48: [
        "Tujuan Slide (8.5 menit): Hands-On Langkah 2 — memuat MobileNetV2 ImageNet (# TODO 3), mencetak model.summary(), dan menjalankan Zero-Shot pada 5 karakter Frozen.",
        "Naskah Pengajar: Ajak peserta mengamati galeri output 5 foto + 2 tebakan teratas ImageNet yang muncul langsung di bawah sel. Minta peserta menyebutkan 1 label paling lucu yang meleset.",
        "Transisi: Sekarang kita potong kepalanya dan intip isi 4 kedalaman Feature Map di Langkah 3.",
    ],
    49: [
        "Tujuan Slide (8.5 menit): Hands-On Langkah 3 — memuat base tanpa kepala (# TODO 4, include_top=False) dan memplot Feature Map Elsa di 4 kedalaman.",
        "Naskah Pengajar: Pastikan assert shape (None, 7, 7, 1280) lolos. Tunjukkan bagaimana peta 112x112 masih menyerupai Elsa, sedangkan 7x7 di out_relu sudah berupa blok aktivasi semantik.",
        "Transisi: Sebelum melatih model, kita pastikan skala piksel kita benar di Langkah 4.",
    ],
    50: [
        "Tujuan Slide (8.5 menit): Hands-On Langkah 4 — menerapkan preprocess_input (# TODO 5) dan memverifikasi histogram [-1, +1].",
        "Naskah Pengajar: Pastikan peserta melihat nilai negatif muncul di histogram hijau (rata-rata dekat nol) dan bandingkan sekilas dengan jebakan / 255.0.",
        "Transisi: Sekarang saat paling seru — merakit Base Beku + Head Baru dan melatihnya di Langkah 5!",
    ],
    51: [
        "Tujuan Slide (9.0 menit): Hands-On Langkah 5 — membekukan base & memasang training=False (# TODO 6), merakit Head Baru (# TODO 7), lalu menjalankan model.fit() Tahap 1.",
        "Naskah Pengajar: Periksa bersama bahwa trainable parameters tepat 6.405. Sambil menunggu beberapa epoch berjalan, tanyakan apakah kurva Val Acc langsung melompat di atas 20%.",
        "Transisi: Terakhir, kita adu dengan CNN dari nol dan ekspor tabel bukti ke results/ di Langkah 6.",
    ],
    52: [
        "Tujuan Slide (8.5 menit): Hands-On Langkah 6 — melatih pembanding CNN Klasik P03, mengekspor results/p04_scratch_vs_transfer.csv (# TODO 8), dan menulis 1 paragraf draf Bab Metode.",
        "Naskah Pengajar: Pastikan grafik perbandingan muncul dan file CSV benar-benar tersimpan di folder results/. Beri waktu 2–3 menit agar peserta menuliskan sendiri paragraf alasan Transfer Learning memakai angka dari notebooknya.",
        "Transisi: Mari tutup sesi dengan 3 Poin Utama hari ini.",
    ],
    53: [
        "Tujuan Slide (2.0 menit): Merangkum 3 pilar inti P04 dalam tampilan putih bersih Google I/O.",
        "Naskah Pengajar: Ulangi singkat 3 pesan: (1) CNN melihat lokal & hemat bobot, (2) Transfer Learning 2 tahap meminjam pengalaman ImageNet, (3) Disiplin preprocess_input [-1,+1], training=False, dan test set terkunci hingga P08.",
        "Transisi: Masuk ke slide penutup Fase Fondasi.",
    ],
    54: [
        "Tujuan Slide (1.0 menit): Menutup sesi P04 & merayakan tuntasnya seluruh Fase Fondasi (P01–P04).",
        "Naskah Pengajar: Berikan apresiasi atas seluruh praktik hari ini. Sampaikan pratinjau singkat P05 (Metodologi Data & Group Split resmi anti-leakage) sebagai pembuka Fase Eksperimen.",
        "Transisi: Sesi selesai — tanyakan apakah ada pertanyaan terakhir sebelum menutup kelas.",
    ],
}
