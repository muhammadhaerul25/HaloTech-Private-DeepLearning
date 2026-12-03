# HaloTech Learning Hub

Platform materi pembelajaran interaktif **HaloTech** oleh **Muhammad Haerul** — dirancang modular sebagai **Multi-Course Hub** agar beberapa program/materi berbagi satu mesin penyusun standar (**HTML5 SSOT → PDF 16:9 → PPTX 16:9 HD + Speaker Notes → Presenter Script A4 → Notebook Peserta & Kunci Jawaban**) serta satu portal web PWA terpadu.

## Struktur Proyek (`HaloTech/`)
```text
HaloTech/
├── index.html                           # Portal Multi-Course HaloTech + PWA entry
├── courses.json                         # Katalog utama seluruh program/materi HaloTech
├── manifest.webmanifest / sw.js         # Konfigurasi PWA (offline-ready)
├── vercel.json                          # Routing cepat (/p1..p8, /<course>/p1..)
├── assets/                              # Ikon PWA & aset brand bersama
├── docs/
│   └── STANDAR_MATERI.md                # SOP standar SSOT, tema Google I/O & 6 Gerbang DoD
├── tools/                               # Mesin build & validasi bersama (semua kursus)
│   ├── build_session.py                 # CLI: python tools/build_session.py P04 [--course deep-learning] --validate
│   ├── init_session.py                  # Scaffolder sesi baru di dalam kursus mana saja
│   ├── init_course.py                   # Scaffolder program/materi baru di courses/<slug>/
│   └── core/                            # html_shell, exporter, notebook_builder, validator, registry
└── courses/
    └── deep-learning/                   # Track 1: Deep Learning Untuk Pemula (P01–P08)
        ├── sessions.json                # Manifest sesi khusus kursus ini
        ├── docs/                        # PLAN.md, PROGRESS.md, PROMPT_MASTER.md, references/
        ├── data/                        # Dataset proyek (frozen_v1/, sample/, mnist/)
        ├── materials/                   # Paket rilis per pertemuan (P01, P02, P03, P03_data_pipeline, P04)
        ├── results/                     # Output CSV & grafik eksekusi notebook
        └── scripts/                     # Skrip pembangun khusus kursus (sessions/P02..P04, legacy_p01, _archive)
```

## Cara Menambah Materi / Program Baru
1. **Buat track/kursus baru** dalam 1 perintah:
   ```bash
   python tools/init_course.py <slug-materi> --title "Judul Program Baru" --subtitle "Deskripsi singkat" --sessions 6
   ```
2. **Scaffold pertemuan baru** di kursus tersebut:
   ```bash
   python tools/init_session.py P01 --course <slug-materi>
   ```
3. **Build & validasi penuh (6 Gerbang DoD):**
   ```bash
   python tools/build_session.py P01 --course <slug-materi> --validate
   ```

## Cara Rebuild / Validasi Track Deep Learning
```bash
pip install -r requirements.txt
python tools/build_session.py P04 --validate
python tools/build_session.py P01 --validate-only
```
