"""Naskah Penjelasan Detail per Slide (1..59) untuk P03B: Data Preparation Pipeline.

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
            "train_mean_rgb": [0.582, 0.537, 0.486],
            "all_mean_rgb": [0.57, 0.523, 0.484],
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
        "Tujuan Slide (1.0 menit): Membuka sesi P03B — Data Preparation Pipeline dengan fokus pada 5 tahap terurut sebelum model dilatih.",
        f"Naskah Pengajar: Perkenalkan galeri nyata {_TOT} foto Disney Frozen ({_POLOS} polos, {_RAMAI} ramai) dan strip alur 5 tahap. Pipeline data yang rapi menentukan keberhasilan akurasi model berikutnya.",
        "Transisi: Mari lihat peta perjalanan 120 menit dan 3 tujuan utama hari ini.",
    ],
    2: [
        "Tujuan Slide (1.5 menit): Memberi gambaran menyeluruh 5 tahap teori satu per satu, 5 simulator interaktif, istirahat 5 menit, praktik notebook, dan kuis.",
        "Naskah Pengajar: Sorot 3 target belajar utama: sumber & pemisahan data bebas leakage, keseragaman anotasi & Letterbox, serta augmentasi realistis pada Train.",
        "Transisi: Sebelum bahas kode, mari amati 1 foto Elsa mentah langsung dari kamera HP.",
    ],
    3: [
        "Tujuan Slide (1.5 menit): Running Example Hook — membedah 1 foto nyata elsa_polos_01.jpg langsung dari kamera HP.",
        "Naskah Pengajar: Foto kamera (576x768) masih berbentuk [0..255] dan rasio 3:4. Jelaskan 3 bahaya bila langsung dimasukkan ke model.fit(): pecahnya foto beruntun, distorsi gepeng, dan typo label.",
        "Transisi: Bagaimana urutan 5 langkah untuk membereskan seluruh masalah itu tanpa Data Leakage?",
    ],
    4: [
        "Tujuan Slide (1.5 menit): Memperkenalkan urutan baku 5 tahap: Collection -> Splitting -> Annotation -> Processing -> Augmentation.",
        "Naskah Pengajar: Bandingkan Jalur Benar (Split di Tahap #2 sebelum Processing & Augmentation) vs Jalur Bocor. Tekankan bahwa urutan inilah yang menjaga evaluasi objektif.",
        "Transisi: Uji intuisi peserta dulu lewat Tanya-Jawab #1.",
    ],
    5: [
        "Tujuan Slide (1.0 menit): Tanya-Jawab #1 tentang urutan terbalik (Augment & Normalize dulu, baru Split).",
        "Naskah Pengajar: Minta peserta memilih A/B/C sebelum membuka jawaban: membagi setelah augmentasi menyebabkan variasi dari satu foto yang sama tersebar ke Train dan Test sekaligus.",
        "Transisi: Sekarang kita bedah Tahap #1: Data Collection.",
    ],
    6: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 1 (Tahap #1 Data Collection).",
        "Naskah Pengajar: Di tahap ini kita membahas dari mana dataset gambar diperoleh, bagaimana standar pemotretan multi-sesi, dan cara menyaring file rusak atau duplikat.",
        "Transisi: Mari lihat 4 sumber utama memperoleh dataset gambar.",
    ],
    7: [
        "Tujuan Slide (2.0 menit): Menjelaskan alur Data Collection dan 4 cara memperoleh dataset gambar.",
        "Naskah Pengajar: Bedah kelebihan serta risiko tiap sumber: (1) pemotretan langsung seperti proyek Frozen kita, (2) dataset publik Kaggle/Roboflow/HuggingFace, (3) API/ekstraksi terkontrol dengan izin, dan (4) data sintetik untuk kelas langka.",
        "Transisi: Seperti apa contoh foto multi-sesi yang sehat vs file rusak dan duplikat di koleksi kita?",
    ],
    8: [
        "Tujuan Slide (2.0 menit): Menunjukkan contoh foto nyata S01 polos, S02 ramai, S04 redup vs file truncated, serta cara kerja SHA-256.",
        "Naskah Pengajar: Jelaskan mengapa penamaan bersih + Image.verify() + sidik jari byte SHA-256 wajib dijalankan: dua file dengan nama berbeda tetap terdeteksi kembar jika byte-nya identik.",
        "Transisi: Mari coba Simulator #1 untuk menginspeksi koleksi setiap karakter Frozen.",
    ],
    9: [
        "Tujuan Slide (2.5 menit): Simulator #1 (Pemeriksaan Koleksi & Deteksi Jebakan Data).",
        "Naskah Pengajar: Pilih karakter lewat tombol di atas, ubah mode antara Multi-Sesi Sehat, Duplikat SHA-256, EXIF Miring, dan Bias Semua Polos, lalu tunjukkan hasil pemeriksaan otomatisnya.",
        "Transisi: Setelah disimulasikan, berapa angka nyata dari dataset proyek Frozen kita?",
    ],
    10: [
        f"Tujuan Slide (2.0 menit): Menampilkan hasil pemeriksaan riil pada data/frozen_v1/ ({_TOT} foto dari {_SP['total_sessions']} sesi).",
        f"Naskah Pengajar: Perhatikan foto sampel polos vs ramai, seimbangnya jumlah antar-karakter (28-30 foto), ketimpangan latar ({_POLOS} polos vs {_RAMAI} ramai), serta 0 file rusak/duplikat.",
        "Transisi: Uji pemahaman tentang keragaman vs kuantitas di Tanya-Jawab #2.",
    ],
    11: [
        "Tujuan Slide (1.0 menit): Tanya-Jawab #2 — 500 foto beruntun dari 1 sesi vs 120 foto dari 6 sesi berbeda.",
        "Naskah Pengajar: Tegaskan bahwa foto beruntun dari satu lokasi hanya membuat model menghafal latar dinding. Keragaman kondisi jauh lebih berharga.",
        "Transisi: Masuk ke Tahap #2: Data Splitting & Anti-Leakage.",
    ],
    12: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 2 (Tahap #2 Data Splitting).",
        "Naskah Pengajar: Pembagian dataset harus dilakukan sebelum normalisasi statistik dan augmentasi agar data evaluasi tetap murni 100%.",
        "Transisi: Kapan kita membagi data jadi 2 bagian vs 3 bagian, dan berapa rasionya?",
    ],
    13: [
        "Tujuan Slide (2.0 menit): Membahas skema 2 bagian (Train/Test 80:20) vs 3 bagian (Train/Val/Test) serta variasi rasio (70:20:10, 70:15:15, 80:10:10, 98:1:1).",
        "Naskah Pengajar: Jelaskan kondisi pemilihannya: skema 2 bagian hanya untuk baseline cepat tanpa tuning berulang atau bersama K-Fold CV; skema 3 bagian wajib saat menyetel hyperparameter & model deep learning. Rasio 98:1:1 dipakai pada jutaan data karena 1% sudah ribuan foto.",
        "Transisi: Selain rasio, metode apa yang dipakai saat memilih foto mana masuk ke split mana?",
    ],
    14: [
        "Tujuan Slide (2.0 menit): Menjelaskan 5 metode splitting dataset dan tujuannya masing-masing.",
        "Naskah Pengajar: Bandingkan Random Split, Stratified Split (jaga proporsi kelas), Group Split (kunci 1 sesi foto utuh agar tak bocor), Time-Based Split (data urut waktu), dan K-Fold Cross-Validation. Di proyek Frozen, kita menggabungkan Stratified + Group Split.",
        "Transisi: Mari perjelas fungsi masing-masing wilayah Train, Validation, dan Test Set.",
    ],
    15: [
        "Tujuan Slide (1.5 menit): Menegaskan fungsi Train Set, Validation Set, dan Test Set serta alasan posisinya di Tahap #2.",
        f"Naskah Pengajar: Train ({_GC['train']} foto) mengubah bobot & sumber statistik; Validation ({_GC['val']} foto) untuk pemantauan & tuning epoch; Test ({_GC['test']} foto) disimpan terpisah untuk evaluasi akhir 1 kali.",
        "Transisi: Amati langsung aliran foto 7 sesi Frozen di Simulator #2.",
    ],
    16: [
        "Tujuan Slide (2.5 menit): Simulator #2 — Aliran 60fps Naive Random vs Stratified Group Split.",
        "Naskah Pengajar: Jalankan animasi Naive Random dulu untuk menunjukkan seluruh sesi pecah bocor ke Train/Val/Test sekaligus, lalu pindah ke Group Split untuk melihat 1 sesi terkunci utuh.",
        "Transisi: Mari lihat bukti grafik eksperimen nyatanya di dataset Frozen dan isi split_log.csv.",
    ],
    17: [
        "Tujuan Slide (2.0 menit): Bukti pembagian nyata Frozen & cuplikan tabel split_log.csv.",
        f"Naskah Pengajar: Tunjukkan perbandingan 7/7 sesi bocor (Naive) vs {_SP['group_shared_sessions']} sesi bocor (Group Split) dan contoh baris split_log.csv agar split bisa diulang identik (SEED=42).",
        "Transisi: Apa risikonya jika skor Test Set dipakai berkali-kali untuk menyetel parameter model?",
    ],
    18: [
        "Tujuan Slide (1.0 menit): Tanya-Jawab #3 mengenai bahaya Test-Set Overfitting.",
        "Naskah Pengajar: Penyetelan learning rate dan augmentasi wajib dilakukan melihat Validation Set. Test Set hanya boleh dibuka 1 kali di evaluasi akhir.",
        "Transisi: Data sudah terbagi aman; mari lanjut ke Tahap #3: Data Annotation.",
    ],
    19: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 3 (Tahap #3 Data Annotation).",
        "Naskah Pengajar: Kita akan mempelajari cara menganotasi berbagai jenis tugas visi komputer beserta kriteria ketatnya dan pencegahan salah ejaan label.",
        "Transisi: Seperti apa cara menganotasi Klasifikasi, Bounding Box, dan Segmentation Mask pada foto Elsa?",
    ],
    20: [
        "Tujuan Slide (2.5 menit): Cara menganotasi & kriteria untuk Classification, Object Detection (Bounding Box), dan Segmentation Mask.",
        "Naskah Pengajar: Jelaskan teknis & kriteria tiap tugas: Classification cukup folder + metadata.csv yang konsisten; Bounding Box [x,y,w,h] wajib rapat (tight) dengan IoU >= 0.7 serta flag truncated bila terhalang; Segmentation Mask mengikuti kontur objek tanpa mengenai jari pemegang.",
        "Transisi: Mari uji format label & tangkap bug typo lewat Simulator #3.",
    ],
    21: [
        "Tujuan Slide (2.5 menit): Simulator #3 — Cek Format Label & Deteksi Salah Ketik.",
        "Naskah Pengajar: Uji keempat tab (Folder per Kelas, Tabel metadata.csv, Bounding Box & Mask, dan Uji Salah Ketik) across 5 karakter Frozen untuk melihat dampaknya terhadap output kelas Keras.",
        "Transisi: Mari lihat contoh visual kriteria kotak rapat vs longgar serta batas latar polos vs ramai.",
    ],
    22: [
        "Tujuan Slide (2.0 menit): Kriteria kualitas anotasi nyata (Tight vs Loose BBox, Batas Polos vs Ramai) dan 4 aturan bebas typo.",
        "Naskah Pengajar: Sorot bahwa di dataset kecil (~28 foto/kelas), salah label 3 foto saja merusak >10% sinyal belajar kelas tersebut. Pastikan folder dan CSV 100% huruf kecil kanonik.",
        "Transisi: Cek kasus klasik typo folder di Linux/Google Colab melalui Tanya-Jawab #4.",
    ],
    23: [
        "Tujuan Slide (1.0 menit): Tanya-Jawab #4 tentang folder Elsa/ vs elsa/ yang case-sensitive.",
        "Naskah Pengajar: Tegaskan bahwa di Linux/Colab, perbedaan huruf kapital membuat image_dataset_from_directory() membaca 6 kelas yang bentrok dengan Dense(5).",
        "Transisi: Label sudah bersih; saatnya mengubah file .jpg menjadi tensor siap hitung di Tahap #4 Data Processing!",
    ],
    24: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 4 (Tahap #4 Data Processing).",
        "Naskah Pengajar: Kita akan membahas 4 jenis pengolahan data secara satu per satu lengkap dengan contoh foto Before/After nyata dan tujuannya.",
        "Transisi: Mari lihat peta alur 4 langkah Data Processing pasca-Split.",
    ],
    25: [
        "Tujuan Slide (1.5 menit): Overview 4 langkah Data Processing (EXIF/RGB -> Resize/Letterbox -> Rescaling/Norm -> Batch tf.data).",
        "Naskah Pengajar: Perlihatkan perubahan dimensi foto Elsa dari 576x768 uint8 menjadi batch 4D (16, 224, 224, 3) float32 [-1, +1] serta pengingat statistik Z-Score harus pasca-Split.",
        "Transisi: Mari bedah Processing #1: Orientasi EXIF & Ruang Warna RGB.",
    ],
    26: [
        "Tujuan Slide (1.5 menit): Processing #1 (One-by-One) — Orientasi EXIF & Ruang Warna RGB vs BGR.",
        "Naskah Pengajar: Tunjukkan contoh foto nyata Elsa: miring 90 derajat jika lupa exif_transpose(), dan gaun biru menjadi oranye saat OpenCV BGR lupa diubah ke RGB. Tujuannya menjaga arah & kanal warna sesuai bobot CNN.",
        "Transisi: Lanjut ke Processing #2: Menyamakan ukuran gambar tanpa membuat figur gepeng atau terpotong.",
    ],
    27: [
        "Tujuan Slide (2.0 menit): Processing #2 (One-by-One) — Resize: Asli vs Stretch vs Center Crop vs Letterbox 224x224.",
        "Naskah Pengajar: Tunjukkan perbandingan 4 panel foto Elsa: Stretch membuat figur melebar, Center Crop ketat memotong kepala, sedangkan Letterbox Padding 224x224 menjaga rasio tubuh utuh. Tujuannya memenuhi dimensi input tetap CNN.",
        "Transisi: Setelah bentuk pikselnya 224x224, sekarang kita olah rentang angkanya di Processing #3.",
    ],
    28: [
        "Tujuan Slide (2.0 menit): Processing #3 (One-by-One) — Rescaling ([0..1], [-1..+1]) & Z-Score Standardization (Train-Only).",
        f"Naskah Pengajar: Tunjukkan histogram distribusi piksel Elsa yang bergeser simetris di sekitar 0 pada [-1,+1], serta bukti nyata train_mean={_PS['train_mean_rgb']} berbeda dari all_mean={_PS['all_mean_rgb']}. Tujuannya menstabilkan gradien backpropagation tanpa Data Leakage.",
        "Transisi: Ayo eksperimen langsung mengubah bentuk & skala di Simulator #4.",
    ],
    29: [
        "Tujuan Slide (2.5 menit): Simulator #4 — Lab Resize (Stretch vs Letterbox) & Skala Normalisasi (Matriks Piksel 8x8).",
        "Naskah Pengajar: Pilih karakter Frozen, ganti antara Stretch vs Letterbox, coba skala [0..255], [0..1], [-1..+1], dan klik Z-Score Bocor untuk mengamati indikator Data Leakage serta angka piksel 8x8 nyata.",
        "Transisi: Terakhir di Data Processing, mari lihat Processing #4 tentang penyusunan batch & tf.data.",
    ],
    30: [
        "Tujuan Slide (1.5 menit): Processing #4 (One-by-One) — Penyusunan Batch Tensor & Pipa Cepat tf.data.",
        "Naskah Pengajar: Tunjukkan visual 1 batch berisi 5 figur Frozen (224,224,3) serta diagram overlap CPU prefetch dan GPU training agar GPU tidak menganggur menunggu baca disk.",
        "Transisi: Uji pemahaman anti-leakage pada normalisasi melalui Tanya-Jawab #5.",
    ],
    31: [
        "Tujuan Slide (1.0 menit): Tanya-Jawab #5 tentang larangan menghitung mean/std sebelum Split.",
        "Naskah Pengajar: Ingatkan peserta bahwa statistik normalisasi selalu dianggap parameter yang hanya dipelajari dari Train Set.",
        "Transisi: Sekarang masuk ke tahap terakhir sebelum training: Tahap #5 Data Augmentation.",
    ],
    32: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 5 (Tahap #5 Data Augmentation).",
        "Naskah Pengajar: Kita akan membedah variasi data satu per satu beserta foto Before/After nyata, tujuannya untuk ketangguhan model, serta batas amannya agar ciri karakter tidak rusak.",
        "Transisi: Pertama, pahami prinsip on-the-fly pada training=True vs training=False.",
    ],
    33: [
        "Tujuan Slide (1.5 menit): Prinsip Data Augmentation — On-the-Fly di RAM & kapan ia efektif vs tidak membantu.",
        "Naskah Pengajar: Jelaskan mekanisme Keras: variasi dibuat otomatis di memori saat training=True dan mati total (0% berubah) saat training=False pada Val/Test.",
        "Transisi: Mari bedah Augmentation #1: Horizontal Flip vs bahaya Vertical Flip.",
    ],
    34: [
        "Tujuan Slide (1.5 menit): Augmentation #1 (One-by-One) — Geometric Flip (Horizontal vs Vertical).",
        "Naskah Pengajar: Tunjukkan foto Anna: Flip Horizontal membantu model mengenali figur dari kiri/kanan, sedangkan Flip Vertikal membalik figur terbalik (hanya layak di citra mikroskop/satelit, dilarang di figur berdiri).",
        "Transisi: Lanjut ke Augmentation #2: Rotasi, Zoom, dan Geser posisi.",
    ],
    35: [
        "Tujuan Slide (1.5 menit): Augmentation #2 (One-by-One) — Geometric Rotation, Zoom & Translation.",
        "Naskah Pengajar: Tunjukkan foto Olaf: rotasi ringan +-12 derajat dan zoom/geser +-12% melatih ketahanan terhadap kemiringan kamera HP & jarak, namun sudut/crop ekstrem memotong kepala figur!",
        "Transisi: Berikutnya variasi pencahayaan ruangan pada Augmentation #3.",
    ],
    36: [
        "Tujuan Slide (1.5 menit): Augmentation #3 (One-by-One) — Photometric Brightness & Contrast.",
        "Naskah Pengajar: Tunjukkan foto Elsa S01 terang yang disimulasikan redup (-32%) dan kontras (+22%). Tujuannya menjembatani sesi kamar terang dan redup, asal tidak overexpose +85% hingga detail wajah hilang.",
        "Transisi: Terakhir di teori, mari lihat pengaruh Hue Warna, Blur, dan Cutout di Augmentation #4.",
    ],
    37: [
        "Tujuan Slide (1.5 menit): Augmentation #4 (One-by-One) — Blur Ringan & Cutout Oklusi vs Bahaya Geser Hue Ekstrem.",
        "Naskah Pengajar: Jelaskan mengapa Gaussian Blur ringan & Cutout sangat membantu pada foto latar ramai saat figur terhalang sebagian, sedangkan geser Hue ekstrem merusak identitas gaun biru Elsa menjadi oranye!",
        "Transisi: Uji kombinasi aman vs berbahaya secara langsung di Simulator #5.",
    ],
    38: [
        "Tujuan Slide (2.5 menit): Simulator #5 — Uji Coba Data Augmentation Aman vs Merusak Ciri Karakter.",
        "Naskah Pengajar: Pilih 5 karakter, gerakkan slider Rotasi & Cahaya, lalu bandingkan tombol Train Aman, Ekstrem Berbahaya (Flip Vertikal + Invert warna), dan Mode Val/Test (0%).",
        "Transisi: Uji konsep batas aman augmentasi dengan Tanya-Jawab #6.",
    ],
    39: [
        "Tujuan Slide (1.0 menit): Tanya-Jawab #6 tentang Domain Realism dalam memilih augmentasi gambar.",
        "Naskah Pengajar: Pastikan peserta menangkap aturan utama: hanya gunakan transformasi yang masih mungkin muncul pada foto kamera pengujian sebenarnya.",
        "Transisi: Sebelum masuk praktikum notebook, kita istirahat sejenak 5 menit.",
    ],
    40: [
        "Tujuan Slide (5.0 menit): Jeda istirahat 5 menit.",
        "Naskah Pengajar: Persilakan peserta rehat sejenak, lalu pastikan link/file notebook P03B sudah siap dijalankan.",
        "Transisi: Selamat datang kembali — mari buka bagian Hands-On.",
    ],
    41: [
        "Tujuan Slide (1.0 menit): Cover Bab 6 — Hands-On Pipeline Data End-to-End (6 Langkah, 8 # TODO).",
        "Naskah Pengajar: Pastikan peserta menjalankan Setup 3 tahap serta sel Alat Visualisasi Siap Pakai terlebih dulu agar sel kerja berikutnya singkat dan selalu mencetak gambar nyata.",
        "Transisi: Masuk ke Langkah 1/6 — Audit Koleksi.",
    ],
    42: [
        "Tujuan Slide (6.5 menit): Hands-On Langkah 1/6 (Data Collection — # TODO 1).",
        "Naskah Pengajar: Pandu peserta melengkapi fungsi hitung_sha256() pada notebook. Verifikasi output grafik 5 kelas dan pesan 0 file rusak & 0 duplikat.",
        "Transisi: Lanjut ke Langkah 2/6 — Group Split Anti-Leakage.",
    ],
    43: [
        "Tujuan Slide (6.5 menit): Hands-On Langkah 2/6 (Data Splitting — # TODO 2A & 2B).",
        "Naskah Pengajar: Bimbing pengisian pemetaan sesi_foto dan verifikasi irisan himpunan sesi harus bernilai 0 sebelum menyimpan split_log.csv.",
        "Transisi: Lanjut ke Langkah 3/6 — Validasi Konsistensi Anotasi.",
    ],
    44: [
        "Tujuan Slide (6.5 menit): Hands-On Langkah 3/6 (Data Annotation — # TODO 3).",
        "Naskah Pengajar: Arahkan normalisasi teks .str.strip().str.lower(), cek assert terhadap CLASS_NAMES, dan amati heatmap 5 kelas x 2 kondisi (polos vs ramai).",
        "Transisi: Lanjut ke Langkah 4/6 — Letterbox & Statistik Train-Only.",
    ],
    45: [
        "Tujuan Slide (7.0 menit): Hands-On Langkah 4/6 (Data Processing — # TODO 4A & 4B).",
        "Naskah Pengajar: Bimbing penerapan ImageOps.pad(..., (IMG_SIZE, IMG_SIZE)) dan perhitungan mean RGB khusus dari train saja. Bandingkan bar hijau Train Only vs merah All Data.",
        "Transisi: Lanjut ke Langkah 5/6 — Blok Augmentasi Aman.",
    ],
    46: [
        "Tujuan Slide (6.5 menit): Hands-On Langkah 5/6 (Data Augmentation — # TODO 5).",
        "Naskah Pengajar: Pastikan peserta melihat gambar berubah saat training=True dan tetap identik 100% (assert np.allclose) saat training=False.",
        "Transisi: Langkah terakhir — merakit tf.data siap masuk training.",
    ],
    47: [
        "Tujuan Slide (7.0 menit): Hands-On Langkah 6/6 (Integrasi End-to-End tf.data — # TODO 6).",
        "Naskah Pengajar: Verifikasi shape batch (B, 224, 224, 3), cek ekspor results/p03b_pipeline_summary.csv, dan pastikan notebook berjalan bersih tanpa error.",
        "Transisi: Sekarang uji ketelitian peserta membaca kode lewat Tantangan Detektif 4 Bug.",
    ],
    48: [
        "Tujuan Slide (3.5 menit): Mini-Challenge — Temukan 4 Kesalahan Berbahaya dalam Kode Pipeline Data.",
        "Naskah Pengajar: Minta peserta menebak kesalahan dan baris perbaikannya pada keempat kartu (acak tanpa grup, mean global, typo huruf besar 'Elsa', dan training=True di Validasi) sebelum mengklik Lihat Semua Jawaban.",
        "Transisi: Masuk ke Evaluasi Akhir 5 Soal Kuis.",
    ],
    49: [
        "Tujuan Slide (0.5 menit): Cover Evaluasi — Uji Pemahaman 5 Tahap Data Pipeline.",
        "Naskah Pengajar: Jelaskan format 5 soal kilat interaktif (1 soal per tahap pipeline).",
        "Transisi: Mulai Kuis 1/5.",
    ],
    50: [
        "Tujuan Slide (1.0 menit): Kuis 1/5 — Data Collection (SHA-256 Hash).",
        "Naskah Pengajar: Minta peserta memilih A/B/C; konfirmasi jawaban B bahwa hash memeriksa isi byte file walau nama file diganti.",
        "Transisi: Lanjut ke Kuis 2/5.",
    ],
    51: [
        "Tujuan Slide (1.0 menit): Kuis 2/5 — Data Splitting (Group Split per sesi_foto).",
        "Naskah Pengajar: Konfirmasi jawaban A untuk mencegah foto beruntun dari sesi sama berbagi tempat di Train & Test.",
        "Transisi: Lanjut ke Kuis 3/5.",
    ],
    52: [
        "Tujuan Slide (1.0 menit): Kuis 3/5 — Data Annotation (Image Classification).",
        "Naskah Pengajar: Konfirmasi jawaban B bahwa klasifikasi 1 objek per foto cukup menggunakan folder per kelas + metadata.csv tanpa biaya BBox/Mask.",
        "Transisi: Lanjut ke Kuis 4/5.",
    ],
    53: [
        "Tujuan Slide (1.0 menit): Kuis 4/5 — Data Processing (Letterbox Padding).",
        "Naskah Pengajar: Konfirmasi jawaban A bahwa Letterbox menjaga rasio asli figurin dibanding Stretch yang melebarkan objek.",
        "Transisi: Lanjut ke Kuis 5/5.",
    ],
    54: [
        "Tujuan Slide (1.0 menit): Kuis 5/5 — Data Augmentation (Train Only).",
        "Naskah Pengajar: Konfirmasi jawaban C bahwa Data Augmentation hanya aktif pada Train Set agar evaluasi Validation/Test tetap jujur.",
        "Transisi: Mari lihat rangkuman istilah inti pada Kamus Istilah.",
    ],
    55: [
        "Tujuan Slide (1.5 menit): Kamus 18 Istilah Inti Data Preparation Pipeline.",
        "Naskah Pengajar: Tunjukkan peserta dapat mengetik kata kunci atau memfilter per bab dan melompat langsung ke nomor slide terkait.",
        "Transisi: Masuk ke 3 Poin Utama hari ini.",
    ],
    56: [
        "Tujuan Slide (2.0 menit): 3 Poin Utama Data Preparation Pipeline.",
        "Naskah Pengajar: Rekap 3 pilar: urutan 5 tahap anti-leakage (termasuk pilihan skema 2 vs 3 split & Group Split), konsistensi label + Processing satu per satu, serta Augmentasi realistis khusus di Train.",
        "Transisi: Masuk ke slide Closing.",
    ],
    57: [
        "Tujuan Slide (1.0 menit): Penutup sesi P03B — Data Preparation Pipeline.",
        "Naskah Pengajar: Berikan apresiasi atas kerja praktik peserta; seluruh pipeline Frozen kini siap dilanjutkan ke pemodelan CNN/MobileNetV2.",
        "Transisi: Opsional buka Slide 58–59 untuk tautan referensi resmi.",
    ],
    58: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 1 (Splitting, Anti-Leakage, OpenCV, Pillow).",
        "Naskah Pengajar: Tautan dapat diklik langsung oleh peserta untuk belajar mandiri.",
        "Transisi: Lanjut ke Slide 59 untuk referensi tf.data & Augmentation.",
    ],
    59: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 2 (TensorFlow Data Augmentation, tf.data & Preprocessing Layers).",
        "Naskah Pengajar: Pastikan peserta tahu cara kembali ke portal utama atau mengunduh PDF/Notebook.",
        "Transisi: Sesi selesai.",
    ],
}
