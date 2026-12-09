"""24-Slide Notes for CRISP-DM Half Project Guideline (`half-guideline-project`)."""

from __future__ import annotations

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: ["Cover Half Project — Panduan Proyek Klasifikasi Karakter Disney Frozen berbasis metodologi CRISP-DM (Fase 1–3) dengan 3 artefak utama: dataset-final/, half-guideline-project.pdf, dan half-code-project.ipynb."],
    2: ["Peta Metodologi CRISP-DM (6 Fase) — memisahkan ruang lingkup Half Project (Fase 1 Business Understanding, Fase 2 Data Understanding, Fase 3 Data Preparation) dari Part 2 (Fase 4–6 Modeling, Evaluation, Deployment)."],
    3: ["Arsitektur 3 Artefak Deliverables — spesifikasi detail dataset-final/, half-guideline-project.pdf, dan half-code-project.ipynb beserta sumber arsip mentah Frozen final .zip."],
    4: ["Pembatas Fase 1 CRISP-DM — Business Understanding."],
    5: ["Fase 1.1 Rumusan Masalah & Tujuan Proyek — klasifikasi 5 karakter Frozen pada kondisi Polos dan Ramai serta ruang lingkup teknis Half Project."],
    6: ["Fase 1.2 Kriteria Sukses & Mitigasi Risiko — 6 Quality Gates Fase 1–3, target evaluasi Fase 4–5 (Macro F1 & gap Polos vs Ramai), dan mitigasi 4 risiko utama."],
    7: ["Pembatas Fase 2 CRISP-DM — Data Understanding."],
    8: ["Fase 2.1 Data Collection & Ingestion — inspeksi arsip Frozen final .zip (344 .HEIC), koreksi EXIF Orientation, konversi ke 343 JPG valid (567x768), Image.verify() (0 corrupt), & SHA-256 (0 duplikat)."],
    9: ["Fase 2.2 Data Annotation & Label Hygiene — pemetaan alfabetis baku Keras (0..4), 6 kolom metadata_clean.csv, 13 sesi_foto, dan karantina resmi IMG_7030.HEIC (tembok kosong)."],
    10: ["Fase 2.3 Inventaris Dataset Bersih — galeri 5 karakter, KPI audit 343 foto valid, dan matriks distribusi kelas x kondisi (244 Polos / 99 Ramai)."],
    11: ["Fase 2.4 Data Analytics / EDA Kuantitatif — boxplot Brightness, Contrast, dan Canny Edge Density Polos vs Ramai khusus pada 221 foto Train Set."],
    12: ["Fase 2.5 Bukti Visual EDA — perbandingan foto asli & peta tepi Canny Edge Elsa Polos vs Ramai yang melahirkan hipotesis Letterbox & Augmentasi pencahayaan."],
    13: ["Pembatas Fase 3 CRISP-DM — Data Preparation: Ready to Train."],
    14: ["Fase 3.1 Arsitektur Urutan Anti-Leakage — urutan mutlak Group Split dulu sebelum Train-only EDA, Processing statistik, dan Augmentation."],
    15: ["Fase 3.2 Data Splitting — bukti 2 foto 1 sesi S01_ramai_terang & perbandingan Naive Random Split (13/13 sesi bocor = 100%) vs Stratified Group Split (0/13 bocor)."],
    16: ["Fase 3.3 Komposisi Resmi 3 Wadah Split — Train 221 (64.4%), Val 62 (18.1%), Test Vault 60 (17.5%), 0 overlap sesi & hash, tercatat di split_log.csv."],
    17: ["Fase 3.4 Data Processing (Dimensi) — bukti visual perbandingan Asli 3:4 vs Stretch 224x224 (gepeng) vs Letterbox Padding 224x224 (proporsi 100% utuh)."],
    18: ["Fase 3.5 Data Processing (Normalisasi) — konversi patch 3x3 uint8 -> float32 [0.0, 1.0] (+ opsi [-1, +1]) & statistik RGB Mean/Std eksklusif dari 221 foto Train Set."],
    19: ["Fase 3.6 Data Augmentation (Train-Only) — 5 layer Keras aman karakter Frozen (Flip, Rotate, Zoom, Contrast, Brightness), grid 6 variasi nyata, & larangan augmentasi ekstrem."],
    20: ["Fase 3.7 Kontrak Pemisahan Processing vs Augmentation — Processing deterministik untuk semua split; Augmentation aktif hanya pada Train Set (0% Val/Test, dibuktikan training=False == 0.0)."],
    21: ["Fase 3.8 Packaging Fisik dataset-final/ — pohon direktori train|val|test/<kelas>/, metadata_clean.csv, split_log.csv, dan kontrak resmi ready_to_train.json."],
    22: ["Fase 3.9 Pipeline tf.data & Verifikasi 1 Batch — alur image_dataset_from_directory -> Aug (Train) -> Rescaling -> cache + prefetch, bukti batch (16, 224, 224, 3) float32 [0,1], & 6 Quality Gates."],
    23: ["Panduan Eksekusi half-code-project.ipynb — peta 4 blok kode CRISP-DM siap Run All dan contoh serah-terima langsung ke model.fit() di Fase 4."],
    24: ["Penutup Half Project — verifikasi lengkap 3 artefak (dataset-final/, half-guideline-project.pdf, half-code-project.ipynb) & handoff ke Part 2 (CRISP-DM Fase 4–6)."],
}
