"""Detailed 49-slide Presenter Notes (100% Pure CNN — Bottom-Up & Visual-First) for P05: Model Selection, Training & Evaluation."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

_SESSION = get_session("P05")
_DATA_PATH = _SESSION.assets_dir / "p05_data.json"
_D = json.loads(_DATA_PATH.read_text(encoding="utf-8")) if _DATA_PATH.exists() else {}

_n = _D.get("total_images", 343)
_cond = _D.get("condition_counts", {"polos": 244, "ramai": 99})
_sp = _D.get("splits", {"train": {"total": 213}, "val": {"total": 69}, "test": {"total": 61}})
_cands = {c["key"]: c for c in _D.get("candidates", [])}
_kcl = _cands.get("cnn_kecil", {"total_params": 5701, "size_mb": 0.02, "val_acc": 23.2})
_bad = _cands.get("cnn_bad_lr", {"total_params": 101829, "size_mb": 0.39, "val_acc": 23.2})
_gap_m = _cands.get("cnn_sedang_gap", {"total_params": 101829, "size_mb": 0.39, "val_acc": 31.9})
_rks = _cands.get("cnn_raksasa", {"total_params": 9533509, "size_mb": 36.37, "val_acc": 27.5})
_win = _D.get("winner", {"key": "cnn_sweet_flat", "label": "CNN 3 Blok · Flatten (LR=1e-3)", "val_acc": 42.0})
_h_win = _D.get("histories", {}).get(_win["key"], {"best_epoch": 6, "epochs": list(range(1, 15)), "val_loss": [1.61]*5 + [1.56] + [4.25]*8, "val_acc": [23.2]*5 + [42.0] + [43.5]*8})
_be = _h_win.get("best_epoch", 6)
_ep_last = _h_win.get("epochs", [14])[-1]
_vl_be = _h_win.get("val_loss", [1.56]*6)[_be - 1]
_vl_last = _h_win.get("val_loss", [4.25])[-1]
_ev = _D.get("test_eval", {})
_ev_all = _ev.get("all", {"count": 61, "accuracy": 37.7, "precision_macro": 24.6, "recall_macro": 39.5, "f1_macro": 29.9})
_ev_pol = _ev.get("polos", {"accuracy": 50.0, "f1_macro": 40.2})
_ev_ram = _ev.get("ramai", {"accuracy": 14.3, "f1_macro": 8.4})
_gap_pp = _ev.get("polos_ramai_gap_pp", 35.7)
_per_cls = _ev.get("per_class", [])
_chr_m = next((r for r in _per_cls if r["kelas"] == "christoph"), {"tp": 7, "fp": 7, "fn": 5, "precision": 50.0, "recall": 58.3, "f1_score": 53.8})
_olaf_m = next((r for r in _per_cls if r["kelas"] == "olaf"), {"tp": 8, "fp": 13, "fn": 3, "precision": 38.1, "recall": 72.7, "f1_score": 50.0})
_wk = _ev.get("weak_compare", {"label": "CNN Kecil (2 Blok · GAP)", "test_acc": 21.3, "test_f1_macro": 7.0, "cm": [[0, 12, 0, 0, 0]]})
_wk_cm = _wk.get("cm") or [[0, 12, 0, 0, 0]]
_wk_col = [sum(row[j] for row in _wk_cm) for j in range(len(_wk_cm[0]))]
_wk_dom_idx = max(range(len(_wk_col)), key=lambda i: _wk_col[i])
_wk_dom_cls = (_D.get("classes", ["anna", "elsa", "christoph", "olaf", "sven"])[_wk_dom_idx]).title()
_wk_dom_cnt = _wk_col[_wk_dom_idx]

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: [
        "Tujuan Slide (1.0 menit): Membuka sesi P05 yang 100% berfokus pada CNN biasa — tanpa arsitektur lain — untuk mempelajari Model Selection (dari 1 Kernel 28 param hingga 5 kandidat), Model Training (Train/Val/Test anti-leakage + Callbacks), dan Model Evaluation (TP/FP/FN/TN, Confusion Matrix, Accuracy, Precision, Recall, F1-Score).",
        "Naskah Pengajar: Perkenalkan Dataset Frozen Final (5 karakter: Elsa, Anna, Christoph, Olaf, Sven dalam kondisi Polos & Ramai) dan alur 3 tahap besar hari ini: Selection -> Training -> Evaluation memakai CNN biasa (from scratch).",
        "Transisi: Mari lihat peta 120 menit (60/60) dan 3 target belajar hari ini.",
    ],
    2: [
        "Tujuan Slide (2.0 menit): Menjelaskan alur 120 menit (S01–S40 60 menit teori bottom-up & kuis + S41–S49 60 menit praktik notebook & penutup).",
        "Naskah Pengajar: Tekankan ciri khas pembelajaran kita: tiap bab selalu dimulai dari unit paling kecil (1 Kernel, 2 Foto 1 Sesi, 4 Foto TP/FP/FN/TN) sebelum dirangkai jadi sistem utuh.",
        "Transisi: Mari ikuti perjalanan 1 foto Elsa melewati 3 tahap eksperimen P05.",
    ],
    3: [
        "Tujuan Slide (2.0 menit): Memperkenalkan running example 1 foto Frozen nyata yang melewati 3 keputusan besar P05: Model Selection, Model Training, dan Model Evaluation.",
        f"Naskah Pengajar: Sorot temuan nyata CNN Kecil yang mendapat Test Acc {_wk['test_acc']}% padahal Macro F1-nya cuma {_wk['test_f1_macro']}% karena menebak {_wk_dom_cnt}/{_sp['test']['total']} foto sebagai {_wk_dom_cls}.",
        "Transisi: Uji intuisi aturan eksperimen pertama lewat Tanya-Jawab #1.",
    ],
    4: [
        "Tujuan Slide (1.0 menit): Menanamkan aturan paling penting di eksperimen ML/DL — Test Set tidak boleh dipakai memilih konfigurasi CNN terbaik (Test Set Leakage).",
        "Naskah Pengajar: Tunjuk diagram di kanan: mengintip Test Set berkali-kali merusak objektivitas ujian akhir. Validation Set adalah juri seleksi; Test Vault dibuka 1x saja di akhir.",
        "Transisi: Mari masuk Bab 1 — dimulai dari unit paling kecil dalam CNN!",
    ],
    5: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 1 — Model Selection: Parameters & Hyperparameters (16.0 menit).",
        "Naskah Pengajar: Sampaikan tangga Bab 1: 1 Kernel (28 param) -> susunan Layer CNN -> GAP vs Flatten -> Parameters vs Hyperparameters -> Kapasitas -> Simulator #1 & Seleksi 5 Kandidat.",
        "Transisi: Mulai dari menghitung 1 buah Kernel 3x3x3 + 1 Bias pada foto Elsa.",
    ],
    6: [
        "Tujuan Slide (2.0 menit): Unit terkecil Parameters & Hyperparameters — membedah 1 Kernel 3x3 pada foto RGB Elsa (3x3x3 = 27 Weights + 1 Bias = 28 Parameters) sekaligus mendemokan kalkulator live Kernel & Filter.",
        "Panduan Demo Interaktif: Tunjuk patch nyata Elsa di kiri (angka kotak diubah otomatis mesin = Parameters), lalu klik tombol Kernel (3x3 vs 5x5) dan Filters (1 / 16 / 32 / 64) di kartu kanan untuk memperlihatkan secara live bagaimana 1 pilihan Hyperparameter langsung melipatgandakan jumlah Parameters (mis. 5x5 x 64 = 4.864 params)!",
        "Transisi: Sekarang kita rangkai seluruh layer penyusun arsitektur CNN beserta perubahan dimensi tensornya.",
    ],
    7: [
        "Tujuan Slide (2.0 menit): Mengulas ke-6 jenis layer arsitektur CNN (Resizing 224->96 & Rescaling, Conv2D + ReLU, MaxPooling2D, GAP/Flatten, Dropout, Dense + Softmax) beserta bentuk tensornya.",
        "Naskah Pengajar: Luruskan konsistensi ukuran: foto disiapkan 224x224x3 lalu layer Resizing(96,96) mengecilkannya di dalam model agar cepat dilatih, sehingga pasca 3 MaxPool ukurannya tepat 12x12x128 (= 18.432 angka).",
        "Transisi: Kenapa GAP vs Flatten (yang punya 0 parameter) justru menentukan apakah bobot tetap 101K atau meledak ke 9,53 juta?",
    ],
    8: [
        "Tujuan Slide (2.0 menit): Visualisasi anatomi di mana Parameters meledak — membandingkan 3 blok Conv2D (hanya 93.248 params karena Parameter Sharing) melawan 3 cabang Head dari kubus 12x12x128 (GAP vs Flatten+Dense 128 vs Flatten+Dense 512).",
        f"Naskah Pengajar: Tunjukkan rumus ukuran file (.keras = Total Params x 4 byte / 1024^2): GAP cuma {_gap_m['size_mb']} MB, Flatten(128) {_cands[_win['key']]['size_mb']} MB (pemenang), sedangkan Dense(512) langsung meledak ke {_rks['size_mb']} MB!",
        "Transisi: Mari tegaskan batas jelas antara Parameters vs Hyperparameters langsung di atas diagram CNN.",
    ],
    9: [
        "Tujuan Slide (1.5 menit): Peta visual Parameters (hijau: Kernel Weights & Dense Weights/Bias diubah otomatis mesin) vs Hyperparameters (kuning/merah: filter, GAP/Flatten, Dropout, LR, Batch yang disetel manusia).",
        f"Naskah Pengajar: Sorot bukti Dataset Frozen Final: pada jumlah Parameters yang persis sama ({_gap_m['total_params']:,}), mengganti 1 Hyperparameter LR=1e-2 ke 1e-3 menaikkan Val dari {_bad['val_acc']}% ke {_gap_m['val_acc']}%!",
        "Transisi: Lalu bagaimana memilih kapasitas CNN yang pas agar tidak Underfitting maupun Overfitting?",
    ],
    10: [
        "Tujuan Slide (1.5 menit): Konsep kapasitas model (Underfitting, Sweet Spot, Overfitting) dilengkapi 3 sketsa kurva fit visual dan angka nyata Dataset Frozen Final.",
        f"Naskah Pengajar: Hubungkan masing-masing sketsa kurva dengan kandidat nyata: CNN Kecil ({_kcl['val_acc']}%), CNN 3 Blok Flatten ({_win['val_acc']}%), dan CNN Raksasa ({_rks['val_acc']}%).",
        "Transisi: Mari uji kelima konfigurasi secara interaktif di Simulator #1.",
    ],
    11: [
        "Tujuan Slide (2.5 menit): Simulator #1 Lab Parameters & Hyperparameters CNN.",
        "Panduan Demo Interaktif: Klik kelima tombol kandidat untuk membandingkan Parameters, Hyperparameters, ukuran MB, Val Acc nyata, dan posisi pada kurva kapasitas.",
        "Transisi: Lihat rekap visual ke-5 kandidat CNN tersebut sekaligus 4 Prinsip Emas Model Selection.",
    ],
    12: [
        "Tujuan Slide (2.5 menit): Menampilkan 5 kartu anatomi hasil adu kandidat CNN di Validation Set (tanpa grafik batang yang tidak perlu) plus 4 Prinsip Emas Model Selection.",
        f"Naskah Pengajar: Sorot mengapa {_win['label']} ({_win['val_acc']}%, {_cands[_win['key']]['size_mb']} MB) terpilih sebagai pemenang tunggal sebelum menuju Test Vault.",
        "Transisi: Uji pemahaman Bab 1 dengan Tanya-Jawab #2.",
    ],
    13: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #2 membandingkan visual CNN Raksasa (Dense 512, 9.53M params, Train 80% vs Val 27.5%) melawan CNN 3 Blok Flatten (Dense 128, 2.45M params, Train 55% vs Val 42.0%).",
        "Naskah Pengajar: Tunjuk gap Train-Val >50 poin pada CNN Raksasa di diagram kanan sebagai bukti nyata overfitting.",
        "Transisi: Model pemenang sudah dipahami — sekarang bagaimana membagi data dan melatih CNN aman bebas bocor? Masuk Bab 2!",
    ],
    14: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 2 — Model Training: Train, Val & Test (14.5 menit).",
        "Naskah Pengajar: Sampaikan tangga Bab 2: mulai dari 2 foto asli 1 sesi yang sama -> 3 wadah split nyata -> Simulator #2 & kurva -> 3 Callbacks & protokol 5 langkah.",
        "Transisi: Lihat bukti visual paling konkret kenapa Random Split berbahaya.",
    ],
    15: [
        "Tujuan Slide (2.0 menit): Unit terkecil kebocoran data — menampilkan 2 foto ASLI dari 1 sesi_foto yang sama (latar & cahaya identik) yang bila terpecah ke Train dan Test menciptakan Data Leakage.",
        "Naskah Pengajar: Jelaskan 3 pagar solusi: Group per sesi_foto (0 overlap sesi), Stratified 2 arah (5 tokoh + Polos/Ramai), dan audit hash SHA-256 (0 duplikat).",
        "Transisi: Sekarang ke 3 ruang mana sesi-sesi foto tersebut dibagi?",
    ],
    16: [
        "Tujuan Slide (2.0 menit): Peran 3 wadah data: Train (Buku Latihan = ubah Weights + Augmentasi), Validation (Tryout Juri Hyperparameters & Callbacks), dan Test Vault (Ujian Nasional 1x buka).",
        "Naskah Pengajar: Tegaskan aturan keras: Augmentasi & hitung skala statistik hanya boleh dilakukan pada Train Set.",
        "Transisi: Lihat isi nyata ketiga wadah split pada 343 foto Dataset Frozen Final.",
    ],
    17: [
        f"Tujuan Slide (1.5 menit): Menampilkan isi nyata 3 wadah Train ({_sp['train']['total']}), Val ({_sp['val']['total']}), dan Test ({_sp['test']['total']}) memakai foto asli tiap sesi (Polos & Ramai) tanpa grafik batang perbandingan.",
        "Naskah Pengajar: Tunjuk nama sesi yang berbeda 100% di ketiga kartu serta audit Overlap Sesi = 0 dan Overlap Hash = 0.",
        "Transisi: Mari putar rekaman epoch training CNN di Simulator #2.",
    ],
    18: [
        "Tujuan Slide (2.0 menit): Simulator #2 Dinamika Training Epoch & Callbacks pada rekaman nyata 3 kandidat CNN.",
        f"Panduan Demo Interaktif: Putar Pemenang Flatten & sorot catatan penting: Epoch terakhir ({_ep_last}) bukan bobot yang disimpan karena Val Loss sudah melonjak ke {_vl_last:.2f}; EarlyStopping memulihkan Epoch {_be} (Val Loss {_vl_be:.2f}, Val Acc {_win['val_acc']}%)!",
        "Transisi: Mari bedah cara membaca kurva Train vs Validation pada slide berikut.",
    ],
    19: [
        "Tujuan Slide (2.0 menit): Membaca 3 pola sketsa kurva (Underfitting, Best Checkpoint, Overfitting) berdampingan dengan grafik nyata 03_training_curves_p05.png milik pemenang CNN.",
        f"Naskah Pengajar: Jujur pada data: tunjukkan zona merah overfitting setelah Epoch {_be} pada pemenang kita — membuktikan kenapa memasang Callbacks bukan sekadar opsional, melainkan wajib!",
        "Transisi: Bagaimana cara kerja 3 Callbacks tersebut di lini masa Epoch 1 sampai selesai?",
    ],
    20: [
        "Tujuan Slide (3.0 menit): Membedah 3 Callbacks Keras (ModelCheckpoint, EarlyStopping, ReduceLROnPlateau) memakai lini masa nyata Epoch 1-14 pemenang CNN sekaligus merangkum protokol 5 langkah sebelum Test Vault.",
        f"Naskah Pengajar: Ikuti garis waktu dari Ep 1 -> Ep {_be} (ModelCheckpoint menyimpan) -> Ep 9 (ReduceLR) -> Ep {_ep_last} (EarlyStopping berhenti & memulihkan Ep {_be}), lalu kunci protokol 5 langkah hingga Test Vault 1x.",
        "Transisi: Uji pemahaman Bab 2 lewat Tanya-Jawab #3.",
    ],
    21: [
        "Tujuan Slide (1.5 menit): Tanya-Jawab #3 tentang kasus Overfitting CNN Raksasa dilengkapi kurva visual mini Val Loss naik & penyelamatan EarlyStopping.",
        "Naskah Pengajar: Pastikan peserta memahami argumen restore_best_weights=True agar bobot tidak tertinggal di epoch terakhir yang rusak.",
        "Transisi: Setelah Test Vault dibuka tepat 1 kali, bagaimana cara mengukur kualitas model secara jujur? Masuk Bab 3!",
    ],
    22: [
        "Tujuan Slide (0.5 menit): Pembatas Bab 3 — Model Evaluation: Accuracy, Precision, Recall & F1 (16.5 menit).",
        "Naskah Pengajar: Sampaikan alur bottom-up Bab 3: mulai dari 4 foto uji nyata (TP/FP/FN/TN) -> Accuracy Paradox -> Confusion Matrix 5x5 -> 4 Metrik -> Simulator #3 -> Classification Report -> Audit foto Polos vs Ramai.",
        "Transisi: Mulai dari melihat langsung 4 foto uji nyata untuk kelas Christoph.",
    ],
    23: [
        "Tujuan Slide (2.0 menit): Unit terkecil evaluasi — menampilkan 4 foto ASLI Test Set beserta tebakan asli CNN pemenang untuk menjelaskan TP (tepat), FP (alarm palsu), FN (terlewat), dan TN (benar bukan Christoph).",
        "Naskah Pengajar: Tunjuk langsung wajah figur di tiap kotak: begitu peserta melihat foto Elsa dituduh Christoph (FP) dan foto Christoph ditebak Anna (FN), konsep Precision & Recall langsung terasa konkret!",
        "Transisi: Sekarang lihat kenapa menggabungkan semuanya jadi 1 angka Accuracy saja sering menipu.",
    ],
    24: [
        f"Tujuan Slide (1.5 menit): Accuracy Paradox memakai visual 100 titik (90 Anna vs 10 Olaf) dan bukti nyata 5 foto tokoh dari {_wk['label']} (Acc {_wk['test_acc']}% vs Macro F1 {_wk['test_f1_macro']}%).",
        "Naskah Pengajar: Tunjuk strip 5 tokoh di kanan: 4 tanda silang merah (0%) dan hanya 1 centang hijau membongkar seketika kenapa Macro F1 jauh lebih jujur daripada Accuracy.",
        "Transisi: Mari kumpulkan seluruh TP/FP/FN/TN ke dalam peta Confusion Matrix 5x5.",
    ],
    25: [
        f"Tujuan Slide (2.0 menit): Confusion Matrix 5x5 nyata ({_ev_all['count']} foto Test Set) dilengkapi kompas arah baca visual Baris (-> Recall) vs Kolom (v Precision).",
        f"Naskah Pengajar: Minta peserta mencocokkan angka Christoph TP={_chr_m['tp']}, FP={_chr_m['fp']}, FN={_chr_m['fn']} pada baris & kolom matriks.",
        "Transisi: Sekarang ubah angka-angka tersebut menjadi 4 rumus metrik evaluasi.",
    ],
    26: [
        "Tujuan Slide (2.0 menit): Intuisi sehari-hari + rumus singkat Accuracy, Precision, Recall, dan F1-Score disertai mini-matriks 2x2 yang menyorot tepat sel mana yang dipakai tiap metrik.",
        f"Naskah Pengajar: Cocokkan langsung angka Christoph: Precision {_chr_m['precision']}%, Recall {_chr_m['recall']}%, dan F1-Score {_chr_m['f1_score']}%.",
        "Transisi: Mari coba ubah sendiri nilai TP/FP/FN secara langsung di Simulator #3!",
    ],
    27: [
        "Tujuan Slide (2.0 menit): Simulator #3 Kalkulator Confusion Matrix 5x5 & Precision/Recall/F1 Live.",
        "Panduan Demo Interaktif: Klik kelima tombol tokoh (termasuk Elsa & Sven yang masih 0% pada CNN biasa ini!) lalu geser slider TP/FP/FN untuk mengamati reaksi F1-Score.",
        "Transisi: Lihat rekap lengkap kelima tokoh serta beda bobot Macro vs Weighted Average.",
    ],
    28: [
        f"Tujuan Slide (1.5 menit): Classification Report resmi {_ev_all['count']} foto Test Set serta ilustrasi bobot sama rata Macro Average (1/5) vs Weighted Average.",
        f"Naskah Pengajar: Sorot mengapa Macro F1 ({_ev_all['f1_macro']}%) langsung turun ketika ada kelas bernilai 0% seperti Elsa & Sven.",
        "Transisi: Sekarang lihat audit paling penting sebelum menutup Bab 3 — perbandingan foto nyata Polos vs Ramai!",
    ],
    29: [
        f"Tujuan Slide (2.0 menit): Audit foto uji nyata Test Set (tanpa bar chart perbandingan) — 3 foto Polos benar ({_ev_pol['accuracy']}%) berhadapan dengan 3 foto Ramai yang mengecoh CNN ({_ev_ram['accuracy']}%).",
        f"Naskah Pengajar: Biarkan peserta melihat langsung latar rak ramai pada foto kanan: gap -{_gap_pp} pp menjadi alasan ilmiah kuat mengapa di P06 kita butuh Data Augmentation!",
        "Transisi: Rangkai seluruh perjalanan Bab 1–3 pada Simulator #4 End-to-End.",
    ],
    30: [
        "Tujuan Slide (1.5 menit): Simulator #4 End-to-End Selection -> Training -> Evaluation untuk CNN Biasa.",
        f"Panduan Demo Interaktif: Jalankan Play 4 Tahap pada CNN Kecil lalu {_win['label']} untuk melihat benang merah utuh dari Parameters hingga Audit Polos/Ramai.",
        "Transisi: Tutup Bab 3 dengan Tanya-Jawab #4 sebelum masuk blok Kuis & Kamus.",
    ],
    31: [
        f"Tujuan Slide (1.5 menit): Tanya-Jawab #4 menguji interpretasi Recall tinggi {_olaf_m['recall']}% vs Precision rendah {_olaf_m['precision']}% pada Olaf memakai foto nyata Test Set (TP Olaf vs FP Elsa/Sven yang dituduh Olaf).",
        "Naskah Pengajar: Tunjuk foto-foto tokoh lain berbingkai merah di kanan — bukti visual konkret dari 13 False Positive Olaf.",
        "Transisi: Masuk blok Evaluasi Kuis 5 Soal bergambar, Kamus Istilah, & Referensi.",
    ],
    32: [
        "Tujuan Slide (0.5 menit): Cover Evaluasi (Kuis 5 Soal, Kamus 12 Istilah Esensial, Referensi).",
        "Naskah Pengajar: Ajak peserta menyelesaikan 5 pertanyaan kilat sebelum berpindah ke sesi praktik 60 menit.",
        "Transisi: Masuk Kuis 1/5.",
    ],
    33: [
        "Tujuan Slide (1.0 menit): Kuis 1/5 — membedakan Parameters (isi kotak Kernel) vs Hyperparameters (setelan LR) dengan diagram visual perbandingan.",
        f"Naskah Pengajar: Tunjuk bukti LR=1e-2 ({_bad['val_acc']}%) vs LR=1e-3 ({_gap_m['val_acc']}%) pada {_gap_m['total_params']:,} parameters identik.",
        "Transisi: Lanjut Kuis 2/5.",
    ],
    34: [
        "Tujuan Slide (1.0 menit): Kuis 2/5 — Stratified Group Split anti-leakage memakai pasangan foto nyata 1 sesi yang sama.",
        "Naskah Pengajar: Ingatkan bahaya memecah foto beruntun dari sesi yang sama ke Train dan Test.",
        "Transisi: Lanjut Kuis 3/5.",
    ],
    35: [
        "Tujuan Slide (1.0 menit): Kuis 3/5 — fungsi EarlyStopping & ModelCheckpoint dilengkapi kurva visual Val Loss CNN Raksasa.",
        "Naskah Pengajar: Pastikan peserta ingat kedua callback memantau val_loss di Validation Set, bukan Test Set.",
        "Transisi: Lanjut Kuis 4/5.",
    ],
    36: [
        f"Tujuan Slide (1.0 menit): Kuis 4/5 — latihan hitung langsung Precision & Recall Christoph (TP={_chr_m['tp']}, FP={_chr_m['fp']}, FN={_chr_m['fn']}) dengan matriks 2x2 visual.",
        f"Naskah Pengajar: Minta peserta menghitung manual {_chr_m['tp']}/{_chr_m['tp'] + _chr_m['fp']} dan {_chr_m['tp']}/{_chr_m['tp'] + _chr_m['fn']} sebelum membuka jawaban.",
        "Transisi: Lanjut Kuis 5/5.",
    ],
    37: [
        "Tujuan Slide (1.0 menit): Kuis 5/5 — membaca Accuracy Paradox (Macro F1) & audit Polos vs Ramai memakai foto uji nyata.",
        "Naskah Pengajar: Tegaskan kombinasi Confusion Matrix + Macro F1 + breakdown Polos/Ramai sebagai standar wajib laporan.",
        "Transisi: Mari lihat Kamus 12 Istilah Esensial sebagai pegangan cepat saat coding.",
    ],
    38: [
        "Tujuan Slide (1.5 menit): Kamus 12 Istilah Kunci dengan tombol lompat ke slide terkait yang sudah tersinkronisasi.",
        "Panduan Demo Interaktif: Tunjukkan filter Bab dan klik salah satu chip slide SXX sebagai rujukan cepat selama praktikum.",
        "Transisi: Dua slide berikut memuat daftar Referensi Materi opsional untuk belajar mandiri.",
    ],
    39: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 1/2 khusus CNN biasa, Parameters & Hyperparameters, Data Splits anti-leakage, dan Keras Callbacks.",
        "Naskah Pengajar: Tautan tambahan di luar bagian terverifikasi PLAN.md diberi label [CEK LINK].",
        "Transisi: Lanjut ke Referensi Bagian 2/2.",
    ],
    40: [
        "Tujuan Slide (0.0 menit): Referensi Materi Bagian 2/2 khusus Evaluasi Metrics & Layers CNN.",
        "Naskah Pengajar: Jelaskan bahwa rumus manual NumPy di notebook identik dengan dokumentasi Scikit-learn.",
        "Transisi: Blok Teori & Kuis 60 menit selesai! Sekarang buka notebook untuk 60 menit Hands-On & Penutup.",
    ],
    41: [
        "Tujuan Slide (1.0 menit): Cover Hands-On (56.0 menit praktik + 3.0 menit penutup = 60.0 menit).",
        "Naskah Pengajar: Pastikan peserta membuka P05_model_selection_training_evaluation.ipynb dan menjalankan Setup 1/3–3/3 + Tahap 0.2.",
        "Transisi: Mulai dari Langkah 1 (Inspect Parameters 5 Variasi CNN).",
    ],
    42: [
        "Tujuan Slide (9.0 menit): Hands-On Langkah 1 — menghitung MB ukuran bobot (# TODO 1) & merakit CNN 3 Blok Flatten 2.453.317 params (# TODO 2).",
        "Naskah Pengajar: Dampingi peserta membandingkan lompatan Parameters antara GAP dan Flatten sebelum training dimulai.",
        "Transisi: Lanjut ke Langkah 2.",
    ],
    43: [
        "Tujuan Slide (9.0 menit): Hands-On Langkah 2 — menjalankan Stratified Group Split Train/Val/Test dan mengaudit overlap SHA-256 & sesi_foto == 0 (# TODO 3).",
        "Naskah Pengajar: Pastikan ketiga split memuat seluruh 5 tokoh serta kondisi Polos dan Ramai.",
        "Transisi: Lanjut ke Langkah 3.",
    ],
    44: [
        "Tujuan Slide (10.0 menit): Hands-On Langkah 3 — memasang EarlyStopping (# TODO 4), melatih 5 variasi CNN Biasa, memilih pemenang di Validation (# TODO 5), & memplot kurva.",
        "Naskah Pengajar: Ingatkan bahwa Test Set tetap terkunci selama Langkah 3 berlangsung.",
        "Transisi: Lanjut ke Langkah 4 (membuka Test Vault sekali).",
    ],
    45: [
        "Tujuan Slide (10.0 menit): Hands-On Langkah 4 — memprediksi Test Set satu kali dan menyusun Confusion Matrix 5x5 (# TODO 6).",
        "Naskah Pengajar: Diskusikan tokoh mana yang paling akurat dan tokoh mana yang masih belum terdeteksi pada CNN biasa.",
        "Transisi: Lanjut ke Langkah 5.",
    ],
    46: [
        "Tujuan Slide (9.0 menit): Hands-On Langkah 5 — menghitung Precision, Recall, F1-Score Christoph (# TODO 7) dan semua kelas + memplot Classification Report.",
        "Naskah Pengajar: Cocokkan hitungan rumus TP/(TP+FP) dan TP/(TP+FN) pada tabel dengan output yang muncul.",
        "Transisi: Lanjut ke langkah terakhir, Langkah 6.",
    ],
    47: [
        "Tujuan Slide (9.0 menit): Hands-On Langkah 6 — memisahkan skor Polos vs Ramai (# TODO 8), mengekspor results/p05_eval_report.csv, & menulis 1 paragraf kesimpulan eksperimen.",
        "Naskah Pengajar: Pastikan file CSV tersimpan rapi di results/ sebelum menutup sesi.",
        "Transisi: Mari rangkum 3 poin utama hari ini!",
    ],
    48: [
        "Tujuan Slide (2.0 menit): 3 Poin Utama P05 — Selection Parameters & Hyperparameters CNN, Split Train/Val/Test bebas leakage + Callbacks, dan Evaluasi jujur via Confusion Matrix + P/R/F1 + Polos vs Ramai.",
        "Naskah Pengajar: Ulangi singkat perbedaan Parameters (mesin belajar) vs Hyperparameters (manusia setel).",
        "Transisi: Masuk slide penutup.",
    ],
    49: [
        f"Tujuan Slide (1.0 menit): Menutup sesi P05 dan memberi jembatan ke P06 (Data Pipeline & Augmentation) untuk mengangkat performa foto Ramai dari {_ev_ram['accuracy']}%.",
        "Naskah Pengajar: Beri apresiasi kepada peserta atas keberhasilan menjalankan eksperimen lengkap CNN biasa dari Model Selection hingga Evaluation Test Set.",
        "Transisi: Sesi P05 selesai.",
    ],
}
