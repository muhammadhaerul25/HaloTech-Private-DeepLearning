"""Naskah Penjelasan Detail per Slide (1..49) untuk P03B: Data Preparation Pipeline.

Dipakai oleh:
1. `tools/core/exporter.py` -> Speaker Notes PPTX (100% slide)
2. `tools/core/exporter.py` -> `materials/P03_data_pipeline/P03B_data_preparation_pipeline_presenter_script.pdf`

Mengikuti standar 3 bagian per slide dan membaca angka nyata secara dinamis dari `p03b_data.json`.
"""

from __future__ import annotations

import json
from pathlib import Path

_ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
_P03B_DATA_PATH = (
    _ROOT_DIR / "materials" / "P03_data_pipeline" / "assets" / "P03B" / "p03b_data.json"
)


def _load_p03b() -> dict:
    if _P03B_DATA_PATH.exists():
        return json.loads(_P03B_DATA_PATH.read_text(encoding="utf-8"))
    return {
        "total_images": 143,
        "condition_counts": {"polos": 102, "ramai": 41},
        "split_summary": {
            "group_counts": {"train": 103, "val": 20, "test": 20},
            "group_shared_sessions": 0,
            "naive_shared_sessions": 7,
            "total_sessions": 7,
        },
        "processing_stats": {
            "train_mean_rgb": [0.5818, 0.5366, 0.4856],
            "all_mean_rgb": [0.5697, 0.5232, 0.4837],
        },
    }


_D = _load_p03b()
_TOT = _D["total_images"]
_POLOS = _D["condition_counts"]["polos"]
_RAMAI = _D["condition_counts"]["ramai"]
_SP = _D["split_summary"]
_GC = _SP["group_counts"]
_PS = _D["processing_stats"]

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: [
        "Tujuan Slide (1.5 menit): Membuka sesi P03B — Data Preparation Pipeline dengan fokus pada 5 tahap terurut sebelum model dilatih.",
        f"Naskah Pengajar: Perkenalkan galeri nyata {_TOT} foto Disney Frozen ({_POLOS} latar polos, {_RAMAI} latar ramai). Sampaikan bahwa kualitas pipeline data menentukan separuh keberhasilan akurasi MobileNetV2 nanti.",
        "Transisi: Mari lihat peta perjalanan 120 menit agar kita tahu alur kelas hari ini.",
    ],
    2: [
        "Tujuan Slide (2.0 menit): Memberi gambaran menyeluruh 5 bab teori, 5 simulator, istirahat 5 menit, praktik notebook 50 menit, dan 5 soal kuis.",
        "Naskah Pengajar: Sorot 3 target belajar utama di kartu kanan: bebas Data Leakage, label & ukuran piksel seragam, serta augmentasi aman hanya pada Train.",
        "Transisi: Kita mulai dengan pemanasan mengapa urutan 5 tahap ini tidak boleh dibolak-balik.",
    ],
    3: [
        "Tujuan Slide (1.5 menit): Menampilkan kelima tahap berurutan: 1. Collection -> 2. Splitting -> 3. Annotation -> 4. Processing -> 5. Augmentation.",
        f"Naskah Pengajar: Tekankan prinsip Garbage In Garbage Out. Tunjukkan mengapa Splitting berada di tahap ke-2 sebelum Processing (#4) & Augmentation (#5) pada {_TOT} foto Frozen.",
        "Transisi: Mari uji intuisi peserta dengan Tanya-Jawab #1.",
    ],
    4: [
        "Tujuan Slide (1.0 menit): Tanya-Jawab #1 tentang bahaya melakukan Augmentasi sebelum Split.",
        "Naskah Pengajar: Minta peserta menebak opsi A/B/C dulu sebelum membuka jawaban. Jika foto yang sudah diaugmentasi terpecah ke Train & Test, model tinggal menghafal foto kembarnya.",
        "Transisi: Masuk ke Bab 1 — Tahap #1 Data Collection.",
    ],
    5: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 1 — Tahap #1 Data Collection.",
        "Naskah Pengajar: Sampaikan bahwa langkah pertama bukan langsung menulis kode model, melainkan memastikan bahan baku foto sehat sejak pemotretan.",
        "Transisi: Apa saja protokol foto & pemeriksaan otomatisnya? Mari bedah di slide berikut.",
    ],
    6: [
        "Tujuan Slide (2.0 menit): Menjelaskan protokol koleksi (multi-sesi, polos vs ramai, penamaan bersih) dan 4 audit awal (verify, SHA-256, burst/EXIF, kondisi).",
        "Naskah Pengajar: Jelaskan mengapa foto iPhone beresolusi besar (HEIC 3024x4032) dikonversi aman menjadi JPG proporsional serta pentingnya membedakan dua file identik via sidik jari SHA-256.",
        "Transisi: Sekarang mari coba langsung di Simulator #1 untuk melihat efek tiap cacat koleksi.",
    ],
    7: [
        "Tujuan Slide (2.5 menit): Demo interaktif Simulator #1 Audit Koleksi.",
        "Naskah Pengajar: Klik 'Play Audit' atau klik tab 1 sampai 4 ('Multi-Sesi Sehat' -> 'Foto Burst/Duplikat' -> 'EXIF HP Terputar' -> 'Bias 100% Polos'). Ajak peserta membaca perubahan skor koleksi dan log CLI.",
        f"Transisi: Setelah tahu cara mengauditnya, mari lihat hasil audit nyata pada {_TOT} foto Frozen kita.",
    ],
    8: [
        f"Tujuan Slide (2.0 menit): Membaca grafik inventaris nyata data/frozen_v1/ ({_TOT} foto dari {_SP['total_sessions']} sesi).",
        f"Naskah Pengajar: Tunjukkan kelas seimbang (28-30 foto/kelas), tetapi kondisi latar masih berat ke polos ({_POLOS} polos vs {_RAMAI} ramai). File rusak=0 dan duplikat=0.",
        "Transisi: Mari jawab Tanya-Jawab #2 tentang kualitas vs kuantitas foto.",
    ],
    9: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #2 tentang 500 foto 1 sesi burst vs 120 foto multi-sesi.",
        "Naskah Pengajar: Pastikan peserta menangkap makna generalisasi: 500 foto latar dinding sama membuat model menghafal dinding (shortcut), bukan mengenali figur.",
        "Transisi: Masuk ke Bab 2 — Tahap #2 Data Splitting.",
    ],
    10: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 2 — Tahap #2 Data Splitting.",
        "Naskah Pengajar: Sekarang bahan baku foto sudah bersih. Sebelum menyentuh normalisasi atau augmentasi, kita wajib memagari wilayah ujiannya terlebih dahulu.",
        "Transisi: Mari samakan istilah Train, Validation, dan Test dengan analogi belajar.",
    ],
    11: [
        "Tujuan Slide (2.0 menit): Analogi Latihan PR (Train), Try Out (Val), dan Ujian Nasional 1x (Test) serta alasan Split berada di Tahap #2.",
        f"Naskah Pengajar: Jelaskan porsi Split Frozen ({_GC['train']} Train / {_GC['val']} Val / {_GC['test']} Test) dan mengapa statistik normalisasi & augmentasi dilarang menyentuh Val/Test.",
        "Transisi: Mari lihat perbedaan dramatis antara membagi acak (Naive) vs Group Split di Simulator #2.",
    ],
    12: [
        "Tujuan Slide (3.0 menit): Demo Simulator #2 Stratified Group Split vs Naive Random Split pada 7 sesi nyata Frozen.",
        "Naskah Pengajar: Klik tombol 'Naive Random (Bocor!)' lalu tekan 'Group Split per Sesi', kemudian klik 'Play Split'. Tunjukkan bagaimana Naive memecah ke-7 sesi ke Train & Test sekaligus.",
        "Transisi: Mari lihat hasil perbandingan grafis dan struktur file split_log.csv.",
    ],
    13: [
        "Tujuan Slide (2.5 menit): Grafik bukti 0 sesi bocor dan isi file split_log.csv.",
        "Naskah Pengajar: Jelaskan struktur folder split/train|val|test/<kelas>/ dan mengapa split_log.csv mencatat sesi_foto, split, seed=42, serta sha256.",
        "Transisi: Sebelum pindah ke Tahap #3, kita cek pemahaman lewat Tanya-Jawab #3.",
    ],
    14: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #3 mengenai larangan menyetel hyperparameter memakai Test Set.",
        "Naskah Pengajar: Tegaskan disiplin ilmiah: putaran eksperimen selalu memakai Validation Set; Test Set hanya dibuka 1x untuk rapor akhir.",
        "Transisi: Data sudah terbagi rapi. Masuk ke Bab 3 — Tahap #3 Data Annotation.",
    ],
    15: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 3 — Tahap #3 Data Annotation.",
        "Naskah Pengajar: Setiap foto di masing-masing split harus memiliki kunci jawaban (label) yang akurat dan seragam ejaannya.",
        "Transisi: Mari kenali format anotasi proyek Frozen kita beserta dua saudara populernya di Computer Vision.",
    ],
    16: [
        "Tujuan Slide (2.0 menit): Peta 3 jenis anotasi pada foto Elsa nyata (Classification folder+CSV vs Detection BBox vs Segmentation Mask).",
        "Naskah Pengajar: Jelaskan bahwa proyek Frozen kita memakai Classification (1 foto = 1 kelas) agar efisien, sambil mengenalkan BBox [x,y,w,h] dan Mask poligon secara konseptual.",
        "Transisi: Mari eksplorasi format label serta simulasi typo di Simulator #3.",
    ],
    17: [
        "Tujuan Slide (2.5 menit): Demo Simulator #3 Studio Anotasi & Audit Konsistensi Label.",
        "Naskah Pengajar: Jalankan mode 1 (Folder-per-Class), 2 (metadata.csv), 3 (BBox & Mask konsep), dan tekan tombol merah 'Simulasi Typo' untuk melihat bagaimana tulisan 'Elza' merusak jumlah kelas.",
        "Transisi: Mari rangkum 4 aturan menjaga kualitas label agar data kecil tidak terkontaminasi label noise.",
    ],
    18: [
        "Tujuan Slide (1.5 menit): 4 aturan emas kualitas anotasi (kanonik huruf kecil, panduan polos vs ramai, cross-check CSV vs folder, bahaya noise di data kecil).",
        f"Naskah Pengajar: Ingatkan bahwa pada {_TOT} foto (~28/kelas), salah memberi label 3 foto saja merusak >10% pembelajaran di kelas itu.",
        "Transisi: Cek pemahaman kasus nyata folder huruf besar di Tanya-Jawab #4.",
    ],
    19: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #4 mengenai bahaya nama folder 'Elsa/' vs 'elsa/' di Linux/Colab.",
        "Naskah Pengajar: Tekankan bahwa sistem Linux di Colab bersifat case-sensitive sehingga 'Elsa/' dibaca sebagai kelas ke-6!",
        "Transisi: Kini label sudah bersih. Masuk ke Bab 4 — Tahap #4 Data Processing.",
    ],
    20: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 4 — Tahap #4 Data Processing.",
        "Naskah Pengajar: Jaringan saraf membutuhkan array gambar berdimensi dan rentang angka seragam, tanpa bocoran statistik dari Test Set.",
        "Transisi: Mari bedah 4 langkah baku mengubah JPG kamera menjadi tensor siap latih.",
    ],
    21: [
        "Tujuan Slide (2.0 menit): Penjelasan EXIF Transpose, Decode RGB, Letterbox Pad 224x224 vs Stretch, dan Normalisasi Train-Only.",
        f"Naskah Pengajar: Tunjukkan bukti nyata pada Frozen v1 bahwa rata-rata RGB Train ({_PS['train_mean_rgb']}) berbeda dari All-Data ({_PS['all_mean_rgb']}).",
        "Transisi: Mari buktikan dampak distorsi Stretch dan perubahan matriks piksel di Simulator #4.",
    ],
    22: [
        "Tujuan Slide (3.0 menit): Demo Simulator #4 Lab Transformasi Piksel & Anti-Leakage Normalizer.",
        "Naskah Pengajar: Klik toggle Stretch vs Letterbox untuk melihat figur Elsa gepeng vs utuh, lalu klik skala [0..255], [0..1], [-1..+1], dan Z-Score Bocor agar peserta melihat perubahan nilai matriks 8x8.",
        "Transisi: Lihat versi resolusi penuh gambar Elsa serta cara menyalurkannya cepat lewat tf.data.",
    ],
    23: [
        "Tujuan Slide (2.0 menit): Gambar perbandingan nyata 576x768 -> Stretch vs Letterbox 224x224 dan alur pipa tf.data.",
        "Naskah Pengajar: Jelaskan secara sederhana peran .cache() (simpan RAM) dan .prefetch(AUTOTUNE) (CPU menyiapkan batch berikutnya sembari GPU melatih).",
        "Transisi: Uji konsep anti-leakage pada normalisasi di Tanya-Jawab #5.",
    ],
    24: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #5 alasan mean dan std wajib dihitung dari Train Set saja.",
        "Naskah Pengajar: Tegaskan bahwa parameter skala normalisasi dianggap informasi terlatih, sehingga Val dan Test hanya menerima transformasinya.",
        "Transisi: Masuk ke tahap terakhir sebelum training: Bab 5 — Tahap #5 Data Augmentation.",
    ],
    25: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 5 — Tahap #5 Data Augmentation.",
        "Naskah Pengajar: Jumlah foto kita terbatas. Di sinilah kita memperkaya variasi foto latih secara aman dan otomatis.",
        "Transisi: Apa saja aturan wajib agar augmentasi tidak merusak label dan tidak bocor ke evaluasi?",
    ],
    26: [
        "Tujuan Slide (2.0 menit): Penjelasan Augmentasi On-the-Fly Train Only (0% di Val/Test), variasi aman vs berbahaya, dan hubungannya dengan skenario S1/S2.",
        "Naskah Pengajar: Jelaskan mengapa RandomFlip/RandomRotation di Keras otomatis menyala saat training=True dan nonaktif total saat evaluasi.",
        "Transisi: Mari bereksperimen langsung memutar dan mencerahkan Elsa di Simulator #5.",
    ],
    27: [
        "Tujuan Slide (3.0 menit): Demo Simulator #5 Bengkel Augmentation Aman vs Berbahaya.",
        "Naskah Pengajar: Geser slider Rotasi & Cahaya pada '1. Train Aman', lalu klik '2. Ekstrem Berbahaya' (terbalik & invert gaun jadi oranye!), lalu klik '3. Mode Val/Test' untuk membuktikan ia terkunci 0%.",
        "Transisi: Mari lihat panel foto nyata hasil eksekusi Pillow/Keras serta checklist lengkap 5 tahap.",
    ],
    28: [
        "Tujuan Slide (2.0 menit): Visual nyata 3 variasi aman vs 2 variasi berbahaya pada foto Elsa serta ringkasan 5 tahap pipeline.",
        "Naskah Pengajar: Ajak peserta menyimak warna gaun Elsa saat di-invert (menjadi oranye mirip Anna!) sebagai bukti konkret mengapa hue/invert ekstrem dilarang.",
        "Transisi: Satu pertanyaan penutup teori di Tanya-Jawab #6 sebelum kita istirahat 5 menit.",
    ],
    29: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #6 mengapa Vertical Flip berbahaya bagi foto figurin berdiri.",
        "Naskah Pengajar: Pastikan peserta memahami kaidah domain realism: augmentasi harus mencerminkan kemungkinan nyata kamera di lapangan.",
        "Transisi: Kita ambil jeda istirahat 5 menit sebelum masuk praktikum coding di Notebook!",
    ],
    30: [
        "Tujuan Slide (5.0 menit): Istirahat 5 menit.",
        "Naskah Pengajar: Arahkan peserta istirahat sejenak dan menyiapkan tab Google Colab atau VS Code untuk menjalankan notebook P03B_data_preparation_pipeline.ipynb.",
        "Transisi: Setelah 5 menit, buka Slide 31 sebagai peta langkah Hands-On.",
    ],
    31: [
        "Tujuan Slide (1.5 menit): Cover Hands-On memetakan 6 langkah praktikum (~50 menit).",
        "Naskah Pengajar: Instruksikan peserta menjalankan 3 sel Setup awal dan sel Alat Visualisasi Siap Pakai dengan Shift+Enter lebih dulu.",
        "Transisi: Mulai Langkah 1/6 — Audit Koleksi & Hash SHA-256.",
    ],
    32: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 1 — Audit Koleksi (# TODO 1).",
        "Naskah Pengajar: Pandu peserta melengkapi fungsi hitung_sha256 dan memeriksa assertion 0 corrupt & 0 duplikat pada data/frozen_v1/.",
        "Transisi: Lanjut ke Langkah 2/6 — Group Split Anti-Leakage.",
    ],
    33: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 2 — Stratified Group Split (# TODO 2A & 2B).",
        "Naskah Pengajar: Bantu peserta memeriksa irisan sesi Train/Val/Test agar bernilai 0 dan melihat ekspor split_log.csv serta grafik perbandingannya.",
        "Transisi: Lanjut ke Langkah 3/6 — Validasi Anotasi & metadata.csv.",
    ],
    34: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 3 — Validasi Anotasi (# TODO 3).",
        "Naskah Pengajar: Pandu peserta membersihkan spasi/huruf kapital pada kolom kelas dan menampilkan heatmap 5 kelas x 2 kondisi.",
        "Transisi: Lanjut ke Langkah 4/6 — EXIF, Letterbox 224x224 & Statistik Train-Only.",
    ],
    35: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 4 — Processing (# TODO 4A & 4B).",
        "Naskah Pengajar: Pandu penggunaan ImageOps.pad serta pembuktian grafik beda mean RGB Train-Only vs All-Data.",
        "Transisi: Lanjut ke Langkah 5/6 — Membangun Blok Augmentasi Aman.",
    ],
    36: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 5 — Safe Augmentation (# TODO 5).",
        "Naskah Pengajar: Ajak peserta membuktikan assert np.allclose(batch_x, out_val) saat training=False bernilai True (Val/Test tetap steril).",
        "Transisi: Langkah terakhir 6/6 — Merakit Pipeline tf.data.",
    ],
    37: [
        "Tujuan Slide (8.0 menit): Hands-On Langkah 6 — Integrasi tf.data End-to-End (# TODO 6).",
        "Naskah Pengajar: Pandu inspeksi 1 batch train_ds (shape (B, 224, 224, 3), skala [-1, +1]) dan penyimpanan laporan ke folder results/.",
        "Transisi: Tantangan terakhir sebelum kuis: Mini-Challenge Detektif Pipeline!",
    ],
    38: [
        "Tujuan Slide (5.0 menit): Mini-Challenge — menemukan 4 cacat kebocoran data pada cuplikan kode.",
        "Naskah Pengajar: Minta peserta membedah Kasus #1 (Split tanpa grup), #2 (Mean global), #3 (Folder typo 'Elsa'), dan #4 (Augmentasi training=True di Val Set).",
        "Transisi: Masuk ke Evaluasi Kuis 5 Soal.",
    ],
    39: [
        "Tujuan Slide (0.5 menit): Cover Evaluasi Kuis 5 Soal.",
        "Naskah Pengajar: Ajak peserta menjawab cepat 5 pertanyaan untuk menguji retensi seluruh 5 tahap pipeline.",
        "Transisi: Soal 1/5 — Data Collection.",
    ],
    40: [
        "Tujuan Slide (1.0 menit): Kuis 1/5 — Deteksi duplikat identik dengan SHA-256.",
        "Naskah Pengajar: Biarkan peserta memilih A/B/C sebelum membuka jawaban B.",
        "Transisi: Soal 2/5 — Data Splitting.",
    ],
    41: [
        "Tujuan Slide (1.0 menit): Kuis 2/5 — Group Split per sesi_foto.",
        "Naskah Pengajar: Konfirmasi pemahaman anti-burst leakage (opsi A).",
        "Transisi: Soal 3/5 — Data Annotation.",
    ],
    42: [
        "Tujuan Slide (1.0 menit): Kuis 3/5 — Pemilihan format anotasi klasifikasi.",
        "Naskah Pengajar: Tegaskan opsi B (folder-per-class + metadata.csv).",
        "Transisi: Soal 4/5 — Data Processing.",
    ],
    43: [
        "Tujuan Slide (1.0 menit): Kuis 4/5 — Letterbox Padding vs Stretch.",
        "Naskah Pengajar: Tegaskan opsi A untuk menjaga rasio bentuk figur.",
        "Transisi: Soal 5/5 — Data Augmentation.",
    ],
    44: [
        "Tujuan Slide (1.0 menit): Kuis 5/5 — Kapan Augmentation aktif.",
        "Naskah Pengajar: Tegaskan opsi C (Train Only; Val & Test steril 0%).",
        "Transisi: Buka Kamus Istilah untuk rujukan istilah teknis sesi ini.",
    ],
    45: [
        "Tujuan Slide (2.0 menit): Kamus 15 Istilah Inti Data Preparation Pipeline.",
        "Naskah Pengajar: Tunjukkan fitur kotak pencarian istilah, filter bab, dan tombol SXX untuk melompat kembali ke slide penjelasan.",
        "Transisi: Tutup rangkuman inti di 3 Poin Utama.",
    ],
    46: [
        "Tujuan Slide (2.0 menit): 3 Poin Utama Hari Ini.",
        "Naskah Pengajar: Rekap 3 pilar: urutan 5 tahap anti-leakage, konsistensi label + Letterbox + Train stats, serta augmentasi aman hanya pada Train.",
        "Transisi: Masuk ke slide Closing.",
    ],
    47: [
        "Tujuan Slide (1.0 menit): Penutup sesi P03B — Data Preparation Pipeline.",
        "Naskah Pengajar: Berikan apresiasi atas kerja praktik peserta dan arahkan ke 2 slide Referensi Materi jika ingin memperdalam tutorial TensorFlow & scikit-learn.",
        "Transisi: Opsional buka Slide 48–49 untuk daftar tautan referensi.",
    ],
    48: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 1 (Splitting, Anti-Leakage, OpenCV, Pillow).",
        "Naskah Pengajar: Tautan resmi dapat diklik langsung oleh peserta sebagai bahan bacaan mandiri.",
        "Transisi: Lanjut ke Slide 49 untuk referensi tf.data & Augmentation.",
    ],
    49: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 2 (TensorFlow Data Augmentation, tf.data & Preprocessing Layers).",
        "Naskah Pengajar: Pastikan peserta tahu cara kembali ke portal utama atau mengunduh PDF/Notebook dari portal.",
        "Transisi: Sesi selesai.",
    ],
}
