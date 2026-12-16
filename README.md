# HaloTech Learning Hub

Pusat materi pembelajaran interaktif oleh **Muhammad Haerul** — disusun agar rapi, mudah dinavigasi, dan mendukung **banyak program materi sekaligus** (*Multi-Course*).

---

## Cara Paling Mudah Membuka Materi
1. **Lewat Portal Web:** Buka [`index.html`](index.html) di browser untuk memilih program dan pertemuan dalam tampilan visual.
2. **Langsung ke Folder Materi:** Buka folder [`courses/`](courses/README.md), pilih program yang ingin dibuka, lalu masuk ke subfolder **`materials/`**.

---

## Daftar Program Materi (`courses/`)

| Program / Track | Folder Materi | Jumlah Sesi Aktif | Link Cepat |
|---|---|---|---|
| **1. Deep Learning Untuk Pemula** | [`courses/deep-learning/`](courses/deep-learning/README.md) | `P01` – `P06 Half-Project` | [Buka Daftar Sesi Deep Learning](courses/deep-learning/README.md) |
| **2. Building Website Portfolio with AI** | [`courses/website-portfolio-ai/`](courses/website-portfolio-ai/README.md) | `P01` (Workshop 120m) | [Buka Materi Portfolio AI](courses/website-portfolio-ai/README.md) |

---

## Peta Folder Utama (Ringkas & Rapi)

```text
HaloTech/
├── index.html                  # Portal web utama untuk memilih materi
├── courses.json                # Katalog program materi yang tampil di portal
├── courses/                    # SELURUH PROGRAM MATERI ADA DI SINI
│   ├── deep-learning/          # Track Deep Learning (materi/, data/, docs/, scripts/)
│   └── website-portfolio-ai/   # Track Website Portfolio with AI
├── docs/                       # Standar penyusunan materi
└── tools/                      # Alat bantu pembuatan slide & notebook baru
```

---

## Cara Menambah Program / Materi Baru
Setiap program baru berdiri mandiri di dalam `courses/<nama-program>/` dan otomatis terdaftar di portal:

```bash
# 1. Buat folder program baru (lengkap dengan README, docs/, materials/, sessions.json)
python tools/init_course.py <nama-program> --title "Judul Program" --subtitle "Ringkasan" --sessions 6

# 2. Tambah & bangun materi pertemuan pertama
python tools/init_session.py P01 --course <nama-program>
python tools/build_session.py P01 --course <nama-program> --validate
```
