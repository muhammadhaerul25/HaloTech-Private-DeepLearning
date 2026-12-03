"""Naskah Penjelasan Detail per Slide (1..44) untuk P04: Arsitektur CNN & Transfer Learning.

Dipakai oleh:
1. `tools/core/exporter.py` -> Speaker Notes PPTX (100% slide)
2. `tools/core/exporter.py` -> `materials/P04/P04_presenter_script.pdf`

Mengikuti standar 3 bagian per slide dan membaca angka nyata secara dinamis dari `p04_data.json`.
"""

from __future__ import annotations

import json
from pathlib import Path

_ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
_P04_DATA_PATH = _ROOT_DIR / "materials" / "P04" / "assets" / "P04" / "p04_data.json"


def _load_p04() -> dict:
    if _P04_DATA_PATH.exists():
        return json.loads(_P04_DATA_PATH.read_text(encoding="utf-8"))
    return {
        "total_images": 143,
        "zeroshot": {"elsa": {"top3": [{"label": "Band_Aid", "prob": 11.7}]}},
        "transfer": {
            "splits": {"train": 103, "val": 20, "test": 20},
            "scratch": {"final_val_acc": 20.0},
            "feature_extraction": {"final_val_acc": 80.0, "trainable_params": 6405, "frozen_params": 2257984},
            "fine_tuning": {"final_val_acc": 90.0, "test_ramai_acc": 40.0, "wrong_scale_val_acc": 20.0, "lr": "2e-5"},
        },
        "benchmarks": [
            {"name": "MobileNetV2", "size_mb": 8.64, "total_params": 2264389, "latency_ms_8imgs": 2174.5},
            {"name": "ResNet50", "size_mb": 90.02, "total_params": 23597957, "latency_ms_8imgs": 3633.3},
            {"name": "EfficientNetB0", "size_mb": 15.47, "total_params": 4055976, "latency_ms_8imgs": 3898.7},
        ],
    }


_D = _load_p04()
_TOT = _D["total_images"]
_TL = _D["transfer"]
_SCR = _TL["scratch"]
_FE = _TL["feature_extraction"]
_FT = _TL["fine_tuning"]
_BM = {b["name"]: b for b in _D["benchmarks"]}
_MOB = _BM["MobileNetV2"]
_RES = _BM["ResNet50"]

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: [
        "Tujuan Slide (1.5 menit): Membuka P04 — Arsitektur CNN & Transfer Learning sebagai kunci mengolah dataset Frozen yang kecil.",
        f"Naskah Pengajar: Sorot lompatan hasil nyata di Frozen: From Scratch cuma {_SCR['final_val_acc']}%, sedangkan meminjam MobileNetV2 naik ke {_FE['final_val_acc']}% lalu {_FT['final_val_acc']}%!",
        "Transisi: Mari lihat peta 120 menit agar jelas langkah demi langkah hari ini.",
    ],
    2: [
        "Tujuan Slide (2.0 menit): Memperkenalkan agenda 4 bab teori, 4 simulator, istirahat 5 menit, praktik notebook, mini-challenge, & kuis.",
        "Naskah Pengajar: Tekankan 3 target belajar: evolusi & MobileNetV2, Transfer Learning 2 tahap, serta alasan ilmiah memilih MobileNetV2 di bab Metode.",
        "Transisi: Mari lihat bukti pertama mengapa bobot ImageNet asli tetap berharga meski labelnya meleset.",
    ],
    3: [
        "Tujuan Slide (1.5 menit): Menampilkan hasil Zero-Shot MobileNetV2 ImageNet pada 4 karakter Frozen.",
        f"Naskah Pengajar: Tunjukkan betapa lucunya tebakan mentah ImageNet (Elsa -> '{_D['zeroshot']['elsa']['top3'][0]['label']}') karena memang ImageNet berisi 1.000 benda umum, bukan Disney Frozen.",
        "Transisi: Uji pemahaman peserta di Tanya-Jawab #1.",
    ],
    4: [
        "Tujuan Slide (1.0 menit): Tanya-Jawab #1 mengapa Transfer Learning mengalahkan From Scratch pada 103 foto latih.",
        "Naskah Pengajar: Beri kesempatan peserta memilih opsi A/B/C. Pastikan mereka menangkap bahwa jutaan filter ImageNet sudah terlatih mendeteksi tepi, warna, dan bentuk dasar.",
        "Transisi: Masuk ke Bab 1 — Evolusi CNN & Rahasia MobileNetV2.",
    ],
    5: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 1 — Evolusi Arsitektur CNN.",
        "Naskah Pengajar: Sebelum meminjam MobileNetV2, mari pahami kenapa model ini lahir dan apa keunggulannya dibanding generasi terdahulu.",
        "Transisi: Mari lihat garis waktu 1998–2019 pada grafik berikut.",
    ],
    6: [
        "Tujuan Slide (2.0 menit): Garis waktu LeNet -> AlexNet -> VGG16 -> Inception -> ResNet50 -> MobileNetV2 -> EfficientNetB0.",
        "Naskah Pengajar: Tekankan tren penurunan parameter dari VGG16 (138 juta!) ke MobileNetV2 (3.5 juta penuh ImageNet), serta lahirnya Skip Connection (+x) di ResNet.",
        "Transisi: Apa rahasia teknis yang membuat MobileNetV2 jauh lebih ramping? Kita bedah 3 senjatanya.",
    ],
    7: [
        "Tujuan Slide (2.0 menit): Membedah 3 inovasi MobileNetV2 (Depthwise Separable Conv, Inverted Residual, Linear Bottleneck).",
        f"Naskah Pengajar: Jelaskan pakai analogi sederhana: memecah kerja filter menjadi Depthwise 3x3 + Pointwise 1x1 menghemat komputasi ~8-9x hingga bobot proyek cukup {_MOB['size_mb']} MB.",
        "Transisi: Sekarang mari inspeksi struktur nyata 3 model langsung di Simulator #1.",
    ],
    8: [
        "Tujuan Slide (3.0 menit): Demo Simulator #1 Inspeksi MobileNetV2 vs ResNet50 vs EfficientNetB0.",
        "Naskah Pengajar: Tekan Play Banding atau klik 3 tombol model. Tunjukkan selisih batang ukuran MB dan kecepatan CPU serta jumlah fitur GAP (1.280 vs 2.048).",
        "Transisi: Mari lihat grafik kuadran & tabel angka lengkap ketiga arsitektur.",
    ],
    9: [
        "Tujuan Slide (2.5 menit): Grafik kuadran ukuran MB vs latensi serta tabel angka Keras 3.",
        f"Naskah Pengajar: Soroti mengapa ResNet50 ({_RES['size_mb']} MB) ~10x lebih berat daripada MobileNetV2 ({_MOB['size_mb']} MB), sementara EfficientNetB0 akan menjadi pembanding di eksperimen lanjut.",
        "Transisi: Cek pemahaman inti Bab 1 di Tanya-Jawab #2.",
    ],
    10: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #2 teknik utama penghemat parameter MobileNetV2.",
        "Naskah Pengajar: Konfirmasi opsi B (Depthwise Separable Convolution).",
        "Transisi: Kini kita masuk Bab 2 — cara meminjam MobileNetV2 lewat Transfer Learning 2 Tahap.",
    ],
    11: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 2 — Transfer Learning.",
        "Naskah Pengajar: Mari pelajari bagaimana membuang kepala 1.000 kelas ImageNet dan menggantinya dengan kepala 5 karakter Frozen.",
        "Transisi: Lihat anatomi pemotongan dan penyambungan bloknya di Slide 12.",
    ],
    12: [
        "Tujuan Slide (2.0 menit): Anatomi Base Beku (`include_top=False`) + Head Baru (`GAP + Dropout + Dense 5`).",
        f"Naskah Pengajar: Tunjukkan bahwa di Tahap 1 hanya {_FE['trainable_params']:,} bobot Head (0.28% total!) yang dilatih dari nol, sedangkan {_FE['frozen_params']:,} bobot mata ImageNet dikunci.",
        "Transisi: Kapan kita berhenti di Base Beku dan kapan lanjut ke Fine-Tuning?",
    ],
    13: [
        "Tujuan Slide (2.5 menit): Perbedaan Feature Extraction (Tahap 1) vs Fine-Tuning (Tahap 2).",
        f"Naskah Pengajar: Tegaskan disiplin LR mini ({_FT['lr']}) saat membuka 25 layer teratas di Tahap 2 agar pengetahuan berharga ImageNet tidak hancur.",
        "Transisi: Mari lihat efeknya langsung di Simulator #2 pada data Frozen!",
    ],
    14: [
        "Tujuan Slide (3.0 menit): Demo Simulator #2 Lab Transfer Learning 2 Tahap.",
        "Naskah Pengajar: Klik Play 3 Mode untuk menunjukkan perbedaan peta layer dan lonjakan bar akurasi Polos (20% -> 80% -> 90%) dan Ramai (20% -> 35% -> 40%).",
        "Transisi: Mari lihat kurva epok-per-epok hasil pelatihan nyata TensorFlow di Slide 15.",
    ],
    15: [
        "Tujuan Slide (2.5 menit): Kurva nyata eksekusi TensorFlow di 103 foto Train Frozen.",
        f"Naskah Pengajar: Ajak peserta membaca 3 pelajaran kurva nyata serta menyadari gap akurasi latar Ramai ({_FT['test_ramai_acc']}%) yang akan ditangani dengan skenario lengkap & callbacks di P05-P08.",
        "Transisi: Jawab Tanya-Jawab #3 tentang alasan wajib 2 tahap & LR kecil.",
    ],
    16: [
        "Tujuan Slide (2.0 menit): Tanya-Jawab #3 bahaya Fine-Tuning langsung dari epoch ke-1 dengan LR besar.",
        "Naskah Pengajar: Pastikan peserta memahami istilah Catastrophic Forgetting sebelum masuk ke Bab 3.",
        "Transisi: Masuk ke Bab 3 — Dua Jebakan Kritis Kode Transfer Learning.",
    ],
    17: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 3 — Dua Jebakan Kritis.",
        "Naskah Pengajar: Banyak praktisi paham teorinya tapi tetap mendapat akurasi 20% akibat dua kesalahan baris kode ini.",
        "Transisi: Mari bedah Jebakan #1 tentang skala angka input (`preprocess_input`).",
    ],
    18: [
        f"Tujuan Slide (2.5 menit): Jebakan #1 `preprocess_input` (`[-1, +1]` vs `[0..255]`).",
        f"Naskah Pengajar: Tunjukkan bukti di Frozen: lupa memanggil preprocess_input membuat akurasi jatuh ke {_FT['wrong_scale_val_acc']}%! Juga beri peringatan tentang perbedaan EfficientNet & ResNet.",
        "Transisi: Uji kedua jebakan secara interaktif di Simulator #3.",
    ],
    19: [
        "Tujuan Slide (3.0 menit): Demo Simulator #3 Uji Jebakan Skala & BatchNorm `training=False`.",
        "Naskah Pengajar: Tekan Play Cek untuk beralih antara kondisi Benar (90%), Lupa Scale [0..255] (20%), dan BatchNorm training=True (goyang).",
        "Transisi: Mari bedah secara jelas mengapa `training=False` wajib dipakai di Keras 3.",
    ],
    20: [
        "Tujuan Slide (2.5 menit): Mekanisme internal `BatchNormalization` & sintaks `base_model(x, training=False)`.",
        "Naskah Pengajar: Jelaskan bahwa batch kecil 16 foto terlalu berisik untuk memperbarui running mean/var BatchNorm ImageNet, sehingga Base harus dipanggil dengan training=False.",
        "Transisi: Uji pemahaman kode kritis ini di Tanya-Jawab #4.",
    ],
    21: [
        "Tujuan Slide (2.0 menit): Tanya-Jawab #4 fungsi `base_model(inp, training=False)`.",
        "Naskah Pengajar: Konfirmasi opsi A sebelum masuk ke Bab 4.",
        "Transisi: Masuk ke Bab 4 — Menyusun Alasan Ilmiah Pemilihan Model untuk Bab Metode.",
    ],
    22: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 4 — Pemilihan Model Proyek.",
        "Naskah Pengajar: Peneliti yang baik tidak asal bilang 'karena populer', melainkan menimbang 6 kriteria objektif.",
        "Transisi: Mari simulasikan 6 kriteria tersebut di Simulator #4.",
    ],
    23: [
        "Tujuan Slide (2.5 menit): Demo Simulator #4 Matriks Keputusan Pemilihan Model.",
        "Naskah Pengajar: Bandingkan profil 'Proyek Frozen (Colab + 143 Foto)' (MobileNetV2 menang mutlak) dengan profil 'Server GPU Besar'.",
        "Transisi: Lihat contoh draf paragraf alasan pemilihan MobileNetV2 di Slide 24.",
    ],
    24: [
        "Tujuan Slide (2.0 menit): Draf paragraf ilmiah alasan memilih MobileNetV2 + jembatan menuju P05–P08.",
        "Naskah Pengajar: Tunjukkan kepada peserta bagaimana seluruh angka eksperimen notebook dapat dirangkai langsung ke bab Metode laporan akhir.",
        "Transisi: Kita ambil istirahat 5 menit sebelum praktik langsung di Colab!",
    ],
    25: [
        "Tujuan Slide (5.0 menit): Istirahat 5 menit.",
        "Naskah Pengajar: Arahkan peserta istirahat sejenak dan menyiapkan notebook P04_cnn_architectures_transfer_learning.ipynb.",
        "Transisi: Buka Slide 26 untuk peta 6 langkah Hands-On.",
    ],
    26: [
        "Tujuan Slide (1.5 menit): Cover Hands-On memetakan 6 langkah notebook (~50 menit).",
        "Naskah Pengajar: Minta peserta menjalankan 3 sel Setup & sel Alat Bantu lebih dulu.",
        "Transisi: Mulai Langkah 1/6 — Zero-Shot MobileNetV2 ImageNet.",
    ],
    27: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 1 (# TODO 1) Zero-Shot MobileNetV2 pada Elsa.",
        "Naskah Pengajar: Pandu peserta melengkapi preprocess_input sebelum predict() dan melihat Top-3 tebakan ImageNet.",
        "Transisi: Lanjut ke Langkah 2/6 — Bandingkan 3 model Keras.",
    ],
    28: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 2 (# TODO 2) hitung parameter & ukuran MB MobileNetV2 vs ResNet50 vs EfficientNetB0.",
        "Naskah Pengajar: Cek grafik batang ukuran MB dan konfirmasi MobileNetV2 sebagai model paling ringan.",
        "Transisi: Lanjut ke Langkah 3/6 — Verifikasi skala [-1, +1].",
    ],
    29: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 3 (# TODO 3) histogram & assertion rentang [-1, +1].",
        "Naskah Pengajar: Pastikan peserta memahami mengapa assert min >= -1.01 dan max <= 1.01 lolos.",
        "Transisi: Lanjut ke Langkah 4/6 — Rakit Base Beku + Head baru.",
    ],
    30: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 4 (# TODO 4A & 4B) mengunci base & memanggil base_model(x, training=False).",
        "Naskah Pengajar: Verifikasi assert parameter dilatih tepat 6,405.",
        "Transisi: Lanjut ke Langkah 5/6 — Latih Tahap 1 Feature Extraction.",
    ],
    31: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 5 (# TODO 5) melatih Head Tahap 1 & membandingkan kurvanya vs From Scratch.",
        "Naskah Pengajar: Amati grafik kurva naik dan simpan model Tahap 1.",
        "Transisi: Langkah terakhir 6/6 — Uji Fine-Tuning Tahap 2 & ekspor tabel.",
    ],
    32: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 6 (# TODO 6) mengunci BatchNorm, melatih 25 layer atas dengan LR=2e-5, & ekspor CSV.",
        "Naskah Pengajar: Pastikan results/p04_model_selection.csv terbentuk bersih.",
        "Transisi: Masuk ke Mini-Challenge Dokter Transfer Learning!",
    ],
    33: [
        "Tujuan Slide (6.5 menit): Mini-Challenge 4 Kasus Bug Transfer Learning.",
        "Naskah Pengajar: Ajak peserta mendiagnosis bug skala [0..255], LR terlalu besar, BatchNorm training=True, & VGG16+Flatten.",
        "Transisi: Masuk ke Evaluasi Kuis 5 Soal.",
    ],
    34: [
        "Tujuan Slide (0.5 menit): Cover Evaluasi Kuis 5 Soal.",
        "Naskah Pengajar: Ajak peserta menebak cepat 5 pertanyaan evaluasi.",
        "Transisi: Soal 1/5 — Residual Skip Connection.",
    ],
    35: [
        "Tujuan Slide (1.5 menit): Kuis 1/5 fungsi Skip Connection.",
        "Naskah Pengajar: Konfirmasi opsi B.",
        "Transisi: Soal 2/5 — Feature Extraction vs Fine-Tuning.",
    ],
    36: [
        "Tujuan Slide (1.5 menit): Kuis 2/5 perbedaan Tahap 1 dan Tahap 2 Transfer Learning.",
        "Naskah Pengajar: Konfirmasi opsi A.",
        "Transisi: Soal 3/5 — Alasan memilih MobileNetV2.",
    ],
    37: [
        "Tujuan Slide (1.5 menit): Kuis 3/5 MobileNetV2 vs ResNet50 di Colab.",
        "Naskah Pengajar: Konfirmasi opsi A.",
        "Transisi: Soal 4/5 — Skala preprocess_input MobileNetV2.",
    ],
    38: [
        "Tujuan Slide (1.5 menit): Kuis 4/5 rentang skala [-1.0, +1.0].",
        "Naskah Pengajar: Konfirmasi opsi B.",
        "Transisi: Soal 5/5 — Parameter training=False.",
    ],
    39: [
        "Tujuan Slide (1.5 menit): Kuis 5/5 kewajiban training=False saat memanggil Base Model.",
        "Naskah Pengajar: Konfirmasi opsi A.",
        "Transisi: Tinjau Kamus 14 Istilah Inti di Slide 40.",
    ],
    40: [
        "Tujuan Slide (2.5 menit): Kamus Istilah P04 beserta tombol lompat slide.",
        "Naskah Pengajar: Tunjukkan pencarian cepat istilah untuk belajar mandiri peserta.",
        "Transisi: Rangkum 3 Poin Utama di Slide 41.",
    ],
    41: [
        "Tujuan Slide (2.0 menit): 3 Poin Utama Hari Ini (MobileNetV2, 2 Tahap TL, & Aturan [-1,+1] + training=False).",
        "Naskah Pengajar: Rekap singkat hasil nyata proyek Frozen sebelum menutup Fase Fondasi.",
        "Transisi: Masuk ke Slide Closing.",
    ],
    42: [
        "Tujuan Slide (1.0 menit): Closing P04 & Jembatan ke Fase Eksperimen (P05).",
        "Naskah Pengajar: Beri apresiasi peserta telah menuntaskan Fase Fondasi P01–P04 dan bersiap masuk ke eksperimen sistematis P05–P08.",
        "Transisi: Opsional buka Slide 43–44 untuk tautan referensi resmi.",
    ],
    43: [
        "Tujuan Slide (0.0 menit): Referensi Resmi Bagian 1 (TensorFlow Transfer Learning & Paper MobileNetV2/ResNet).",
        "Naskah Pengajar: Tautan resmi siap diakses peserta untuk bacaan lanjutan.",
        "Transisi: Lanjut ke Slide 44.",
    ],
    44: [
        "Tujuan Slide (0.0 menit): Referensi Lanjutan Bagian 2 (Keras Applications, CS231n, Save/Load).",
        "Naskah Pengajar: Sesi P04 selesai.",
        "Transisi: Selesai.",
    ],
}
