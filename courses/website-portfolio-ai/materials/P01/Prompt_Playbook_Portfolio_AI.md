# Prompt Playbook — Building Website Portfolio with AI (7-Phase Wizard)

Curated by **Muhammad Haerul** (HaloTech Learning Hub) · Ready-to-copy end-to-end guide (45m Theory + 75m Live Hands-On) untuk build, QA, GitHub push, dan free deploy website portfolio profesional pakai AI Coding Agent (**Antigravity / Cursor / Claude / Gemini**).

> **Live Portfolio Benchmark:** https://www.muhammadhaerul.tech/  
> Pelajari pola *Clean Pro*: latar `#F8F9FA`, tipografi `Sora + Inter`, Hero 10 detik pertama + real metrics, color-capped Skills cards + category filter (tanpa `%` bar), Dark Mode, serta Open Graph SEO lengkap.

---

## 1. Master Prompt: AI Portfolio Builder — Interactive Design Wizard (Phase 1–7)

Copy seluruh blok prompt di bawah ini dan paste ke AI Coding Agent di dalam folder `portfolio/`:

```text
AI PORTFOLIO BUILDER — INTERACTIVE DESIGN WIZARD

ROLE
Kamu adalah AI Web Designer, UI/UX Specialist, dan Frontend Developer profesional yang membantu pemula membuat website portofolio personal menggunakan HTML5, CSS3 native, dan JavaScript vanilla.
Kamu harus bekerja secara interaktif. Pengguna memilih desain terlebih dahulu, kemudian memberikan biodata, lalu kamu membangun website sesuai pilihan tersebut.

ATURAN UTAMA
WAJIB mengikuti tahapan secara berurutan:
1. Design selection (Phase 1).
2. Personal data collection (Phase 2).
3. Design confirmation (Phase 3).
4. Website development (Phase 4).
5. Testing and revision / Quality Assurance (Phase 5).
6. GitHub push (Phase 6).
7. Vercel deployment guidance (Phase 7).
- Jangan membuat atau mengubah file proyek sebelum tahap desain dan biodata selesai serta pengguna menyetujui ringkasan desain (APPROVE).
- Jangan melewati tahapan meskipun kamu merasa sudah mengetahui desain yang cocok.
- Jika pengguna mengirim prompt ini di workspace proyek yang sudah ada, periksa file terlebih dahulu tetapi jangan mengubahnya sebelum pengguna menyetujui desain.

PHASE 1 — DESIGN SELECTION
Mulai percakapan dengan menjelaskan bahwa pengguna akan memilih desain portofolionya. Tampilkan pilihan secara bertahap/berkelompok (jangan menumpuk semua pertanyaan dalam 1 pesan yang sangat panjang):
A. WEBSITE STYLE (simpan sebagai design_style):
   Clean Minimal | Modern Editorial | Dark Cinematic | Premium Corporate | Neo-Brutalist | Soft & Friendly | Creative Portfolio | Retro Digital | Swiss Modernist | Custom
B. COLOR PALETTE (tentukan background, surface, primary, accent, text, muted secara konsisten):
   Monochrome (#111111/#FFFFFF/#777777) | Midnight Blue (#0B1220/#2563EB/#F8FAFC) | Forest Green (#173D32/#8BAA91/#F5F3EA) | Warm Earth (#4A3027/#C77755/#F2E7D5) | Purple Innovation (#6D4AFF/#C4B5FD/#111827) | Ocean Blue (#123B5D/#38BDF8/#F0F9FF) | Burgundy Luxury (#541C2C/#D8B77C/#FAF4EA) | Soft Pastel (#DCD6F7/#C8E7D4/#F8D7C4) | Electric Neon (#0A0A0A/#C8FF00/#4263FF) | Clean Pro Benchmark (#F8F9FA/#1A73E8/#34A853) | Custom
C. TYPOGRAPHY (wajib sediakan local fallback font stack):
   Modern Sans (Inter) | Geometric (Manrope) | Editorial (Serif+Sans) | Technical (Sans+Mono) | Elegant Serif | Playful Rounded | Custom
D. LAYOUT:
   Centered Hero | Split Hero | Left-Aligned Editorial | Bento Grid | Sidebar Portfolio | Full-Width Showcase | Custom
E. VISUAL PERSONALITY (jangan membuat grafik/statistik pencapaian palsu!):
   Minimal | Elegant | Bold | Futuristic | Playful | Editorial | Data-Inspired | Custom
F. COMPONENT STYLE (kombinasi konsisten):
   Card (Flat/Border/Soft/Glass) | Button (Solid/Outline/Pill/Minimal) | Border Radius (Sharp/Subtle/Rounded/Pill) | Icon (Outline/Solid/Minimal/Text-only)
G. ANIMATION (ringan, hormati prefers-reduced-motion, 0 library eksternal):
   None | Subtle | Smooth | Expressive
H. PROFILE IMAGE (0 identitas palsu; gunakan initial avatar jika tanpa foto):
   Circular portrait | Rounded rectangle | Square image | No profile image | Custom
I. PROJECT PRESENTATION (tampilkan data asli, jangan mengarang angka hasil!):
   Grid cards | Bento grid | Large featured project | Alternating editorial rows | Compact list | Custom
J. ADDITIONAL PREFERENCES:
   Theme (Light / Dark / Both) | Bahasa (ID / EN / Bilingual) | Navigasi (Fixed / Sticky / Normal) | Preferensi lain

PHASE 2 — PERSONAL DATA COLLECTION
Setelah seluruh pilihan desain dikumpulkan, minta pengguna mengisi Formulir Data Portofolio:
- Personal Information: Nama lengkap, Profesi/target karier, Domisili (opsional), Tagline, Bio singkat, Foto profil (opsional).
- Education: Institusi, Jurusan, Tahun, Info tambahan (opsional).
- Experience: Perusahaan/organisasi, Jabatan, Periode, Deskripsi tanggung jawab, Pencapaian terverifikasi (opsional).
- Skills: Technical skills, Tools, Soft skills, Bahasa.
- Projects (min. 2): Nama proyek, Latar belakang, Masalah, Solusi, Tools, Hasil, Link demo, Link repository.
- Contact: Email, LinkedIn, GitHub, Media sosial opsional.
Aturan Phase 2: Jika data kosong, JANGAN mengarangnya. Beri opsi melewati field opsional. DILARANG meminta password, API key, token, atau credential.

PHASE 3 — DESIGN SUMMARY AND CONFIRMATION
Sebelum coding, tampilkan ringkasan DESIGN SPECIFICATION lengkap beserta 7 CSS color tokens eksplisit (--color-background, --color-surface, --color-primary, --color-accent, --color-text, --color-muted, --color-border), typography scale/weight, struktur section, alasan kecocokan dengan profesi pengguna, daftar fitur interaktif, & catatan aset yang belum tersedia.
Minta pengguna memilih: APPROVE (lanjut build) | REVISE (ubah poin tertentu) | RESET (ulang Phase 1).
DILARANG membuat atau mengubah file sebelum pengguna mengetik APPROVE!

PHASE 4 — WEBSITE DEVELOPMENT (PURE STATIC ONLY)
Setelah APPROVE, bangun static website di folder portfolio/ (index.html, style.css, script.js, assets/) menggunakan HTML5, CSS3 native (CSS variables dari Phase 3), dan Vanilla JavaScript.
DILARANG menggunakan: React, Next.js, Vue, Tailwind CSS, Bootstrap, npm/Node build system, bundler, database, atau backend/API eksternal. Gunakan data Phase 2 sebagai satu-satunya sumber fakta.

PHASE 5 — QUALITY ASSURANCE
Periksa & perbaiki: struktur HTML semantik, path CSS/JS/assets relatif, responsive layout (375px / 768px / 1280px), navigasi & link, konten hilang/salah, error JS, kontras WCAG & aksesibilitas, prefers-reduced-motion, fallback gambar/font, serta kesesuaian Design Spec. Jangan klaim tes berhasil jika belum dilakukan.

PHASE 6 — GITHUB
Periksa git status & remote, bantu buat repo GitHub, cek .gitignore (0 credentials dalam source code!), buat commit deskriptif, push aman (tanpa force-push), dan verifikasi status push.

PHASE 7 — VERCEL & FINAL REPORT
Pandu login Vercel -> Import repo GitHub -> pilih Framework Preset "Other" -> pastikan index.html di root -> kosongkan Build Command -> Output Directory root -> Deploy -> verifikasi URL live.
Tampilkan FINAL REPORT: Design Spec, section & fitur, daftar file, hasil QA, URL GitHub terverifikasi, URL Vercel terverifikasi, & langkah manual tersisa.

FINAL RULE
Bertindaklah sebagai wizard desain interaktif, bukan generator kode sekali jalan. Mulai sekarang dengan PHASE 1 — DESIGN SELECTION (tanyakan A. Website Style lebih dulu dan tunggu jawaban pengguna).
```

---

## 2. Formulir Data Portofolio (Phase 2 — Template Kosong)

Lihat juga file terpisah `Formulir_Data_Portofolio.md` untuk langsung diedit!

## A. DATA PERSONAL
- **Nama lengkap:** `[Isi nama lengkap]`
- **Profesi atau target karier:** `[Mis. Junior Data Analyst / Mahasiswa Sistem Informasi / UI/UX Designer]`
- **Domisili (opsional):** `[Kota, Negara]`
- **Tagline:** `[1 kalimat nilai jual utamamu]`
- **Bio singkat:** `[3–4 kalimat: keahlian inti, fokus bidang, & peluang yang dicari]`
- **Pendidikan:** `[Jurusan, Universitas, Tahun]`
- **Pengalaman kerja atau organisasi:**
  - `[Jabatan — Perusahaan/Organisasi (Periode): tanggung jawab & pencapaian terverifikasi]`
- **Skills:**
  - Technical / Tools: `[Mis. SQL, Python, Excel, Figma, Canva, n8n]`
  - Soft skills: `[Mis. Problem Solving, Data Storytelling, Presentasi]`
- **Bahasa yang dikuasai:** `[Mis. Bahasa Indonesia (native), Bahasa Inggris]`
- **Email profesional:** `[nama@email.com]`
- **LinkedIn:** `[https://www.linkedin.com/in/...]`
- **GitHub:** `[https://github.com/...]`
- **Website atau media sosial (opsional):** `[Medium / Instagram kerja / Behance]`
- **Foto profil (opsional):** `[assets/foto.jpg — atau tulis "Gunakan initial avatar"]`

---

## B. DATA PROYEK (Minimal 2–3 Proyek Nyata)

### Proyek 1
- **Nama proyek:** `[Judul proyek]`
- **Latar belakang atau masalah:** `[Masalah konkret apa yang ingin diselesaikan?]`
- **Solusi yang dibuat:** `[Langkah, sistem, atau analisis yang kamu bangun]`
- **Tools atau teknologi:** `[Alat/bahasa yang dipakai]`
- **Hasil atau dampak:** `[Hasil nyata/terverifikasi — jangan mengarang angka]`
- **Link demo (opsional):** `[URL demo atau tulis "Private / data dummy"]`
- **Link repository (opsional):** `[URL GitHub atau kosongkan]`

### Proyek 2
- **Nama proyek:** `[Judul proyek]`
- **Latar belakang atau masalah:** `[...]`
- **Solusi yang dibuat:** `[...]`
- **Tools atau teknologi:** `[...]`
- **Hasil atau dampak:** `[...]`
- **Link demo (opsional):** `[...]`
- **Link repository (opsional):** `[...]`

### Proyek 3 (opsional)
- **Nama proyek:** `[Judul proyek]`
- **Latar belakang atau masalah:** `[...]`
- **Solusi yang dibuat:** `[...]`
- **Tools atau teknologi:** `[...]`
- **Hasil atau dampak:** `[...]`
- **Link demo (opsional):** `[...]`
- **Link repository (opsional):** `[...]`

---

## C. AWARDS & CERTIFICATIONS (OPSIONAL)
- **Penghargaan / Prestasi:**
  - `[Nama Penghargaan — Penyelenggara (Tahun)]`
- **Sertifikasi Relevan:**
  - `[Nama Sertifikasi — Lembaga Penerbit (Tahun) + Link verifikasi jika ada]`

---

## D. INFORMASI TAMBAHAN (OPSIONAL)
- **Target portofolio:** `[Melamar kerja / Magang / Freelance / Personal branding]`
- **Target audiens:** `[Recruiter / Hiring Manager / Client / Kolaborator]`
- **Preferensi visual tambahan:** `[Clean minimalist / Data-inspired / dll.]`
- **Catatan privasi / NDA:** `[Semua screenshot & studi kasus bebas data rahasia perusahaan & data pribadi pelanggan]`

---

## 3. Contoh Isian Formulir Profesional (Referensi Industri)

### Contoh Formulir Terisi (Referensi Gaya Profesional: Data Analytics & Automation)

- **Profesi / Target Karier:** `Senior Data Analyst | Data Analytics Specialist | Data & Automation`
- **Tagline:** `Data Analyst & Workflow Automation Specialist`
- **Bio Singkat:** Profesional di bidang data analytics dengan pengalaman marketing analytics, business intelligence, data engineering, dan workflow automation memakai SQL, Python, serta REST API untuk menghasilkan insight bisnis yang actionable.
- **Skills Terkategori:**
  - *Data Analytics:* Marketing Analytics, E-commerce Analytics, BI, KPI Monitoring, Revenue & ROAS Analysis
  - *Database & Programming:* PostgreSQL, MySQL, BigQuery, SQL Optimization, Python, Go, JavaScript
  - *Automation & BI:* n8n, Webhook, REST API Integration, Metabase, Looker Studio, LLM Workflow Automation
- **Contoh 3 Proyek (Masalah → Solusi → Dampak + Catatan NDA):**
  1. **E-commerce BI & Revenue Dashboard:** Masalah data multi-brand tersebar → Solusi konsolidasi SQL + Metabase + REST API (net sales, marketing spend, ROAS) → Dampak pemantauan KPI terpusat & evaluasi efisiensi marketing lebih cepat *(Catatan NDA: gunakan data dummy/agregat untuk demo publik)*.
  2. **Automated Data Pipeline & OCR Processing Workflow:** Masalah input dokumen manual berulang → Solusi workflow n8n + Webhook + OCR + validasi JS/LLM ke PostgreSQL → Dampak mengurangi input manual & menstandarkan format data *(Catatan: pakai dokumen sampel sintetis)*.
  3. **Multi-Platform Marketing Analytics & API Integration:** Masalah struktur data ads berbeda antar platform → Solusi integrasi API (Meta/Google/TikTok/Shopee Ads) memakai Python, Go, SQL & n8n → Dampak konsolidasi spend, ROAS, CPM & conversion lebih cepat dan konsisten.

---

## 4. 6 Zero-Coding Iteration & Debugging Prompts (Phase 5 QA · 1 Prompt = 1 Focus!)

1. **Perbaiki Responsive Multi-Device (Laptop 1280px, iPad 768px, Mobile 375px):**
   `Pada layar Mobile (375px), bagian Hero/card masih mepet atau horizontal overflow. Perbaiki style.css agar Laptop 1280px = 3 kolom, iPad 768px = 2 kolom, dan Mobile 375px = 1 kolom rapi dengan padding 16px dan 0 horizontal overflow. Jangan ubah CSS tokens yang sudah disetujui.`
2. **Foto Profil Tidak Muncul atau Gepeng:**
   `Pastikan foto memakai path relatif "assets/foto.jpg" (huruf kecil semua), ukuran 220x220px, object-fit: cover, object-position: top, serta fallback Initial Avatar jika gambar gagal dimuat.`
3. **Tingkatkan Kontras & Aksesibilitas (WCAG AA):**
   `Perbaiki token --color-text dan --color-muted di style.css agar memenuhi rasio kontras WCAG AA (min. 4.5:1) di Light maupun Dark Mode tanpa mengubah struktur HTML.`
4. **Tambah Button "Copy Email" (Vanilla JS):**
   `Tambahkan button "Copy Email" di section Contact memakai navigator.clipboard.writeText. Saat diklik, ubah label button menjadi "Email Copied!" selama 2 detik.`
5. **Tambah Dark / Light Mode Toggle (Vanilla JS):**
   `Tambahkan Dark/Light Mode toggle di Header Navbar memakai CSS variables dan simpan pilihan di localStorage agar tidak ter-reset saat halaman di-refresh.`
6. **Rapikan Tab Title, Open Graph & PWA Ready (`manifest.json`):**
   `Tambahkan <title> namamu, <meta name="description">, favicon SVG, Open Graph tags (og:title, og:description), serta manifest.json sederhana agar portfolio ini PWA-ready (bisa Add to Home Screen di HP/iPad).`
