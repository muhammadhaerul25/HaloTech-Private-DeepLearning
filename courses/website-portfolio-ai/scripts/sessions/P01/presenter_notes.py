"""Detailed 52-slide Presenter Notes (P02 3-Part Standard) for Building Website Portfolio with AI (7-Phase + 2 Architecture Blueprints · 45m + 75m)."""

from __future__ import annotations

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: [
        "Tujuan Slide (1.0 menit): Opening workshop tunggal 2 jam Building Website Portfolio with AI — 45m core theory + 75m live hands-on memakai 7-Phase Interactive Design Wizard sampai peserta pulang bawa live HTTPS portfolio link.",
        "Naskah Pengajar: Tunjuk live showcase muhammadhaerul.tech di sisi kanan sebagai official benchmark kita. Tekankan zero coding required — kita punya 2 Architecture Blueprints, 8 interactive simulators, Wizard Prompt lengkap, dan Formulir Data Portofolio.",
        "Transisi: Yuk lihat workshop roadmap 120 menit (45m materi + 75m hands-on) dan 3 learning goals hari ini.",
    ],
    2: [
        "Tujuan Slide (1.0 menit): Menjelaskan ritme 1 session (120 menit) — 45 menit pertama konsep end-to-end 7-Phase, 2 Architecture Blueprints, 8 simulator & kuis cepat 4 opsi; 75 menit kedua full live hands-on eksekusi Phase 1 sampai Phase 7.",
        "Naskah Pengajar: Soroti 3 kartu tujuan di sisi kanan: paham alur end-to-end 7 Phase, bisa mengarahkan AI lewat Design Wizard, dan berhasil publish live ke GitHub + Vercel.",
        "Transisi: Sebelum masuk detail teknis, mari lihat gambaran besar 7 Phase End-to-End sekaligus mengubah mindset kita.",
    ],
    3: [
        "Tujuan Slide (1.5 menit): Shift mindset menjadi Creative Director dan menanamkan peta mental 7 Phase End-to-End (Design -> Form -> APPROVE -> Static Dev -> QA -> GitHub -> Vercel).",
        "Naskah Pengajar: Jelaskan cepat 7 kartu dari kiri ke kanan. Tekankan aturan emas kotak hijau: AI dilarang membuat/mengubah file sebelum kamu selesai Phase 1–2 dan mengetik APPROVE di Phase 3!",
        "Transisi: Yuk cek cepat pemahaman aturan emas ini lewat Q&A #1 (4 opsi).",
    ],
    4: [
        "Tujuan Slide (0.5 menit): Warm-Up Q&A #1 (4 opsi A/B/C/D) menggali alasan utama (WHY) kita perlu memiliki website portfolio pribadi walaupun sudah punya CV PDF dan LinkedIn.",
        "Naskah Pengajar: Minta peserta pilih A/B/C/D cepat lalu buka kunci B: website portfolio melengkapi CV dengan bukti nyata karya (Show, Don't Just Tell) dalam 1 link interaktif 24 jam — relevan untuk semua bidang, bukan cuma programmer!",
        "Transisi: Setelah tahu alasannya, yuk masuk Part 1 (9.5 menit) untuk membedah 3 lapisan web, arsitektur sistem, dan 6 seksi portfolio.",
    ],
    5: [
        "Tujuan Slide (0.5 menit): Pembatas visual Part 1 — Web Basics, System Architecture & Portfolio Anatomy (total 9.5 menit).",
        "Naskah Pengajar: Sampaikan bahwa di Part 1 kita membekali kosakata dasar dan peta arsitektur sistem agar tahu bagaimana semua file saling terhubung.",
        "Transisi: Mari mulai dari 3 lapisan inti website statis.",
    ],
    6: [
        "Tujuan Slide (1.0 menit): Memperkenalkan fungsi langsung HTML5, CSS3, dan Vanilla JS secara lugas tanpa analogi berlebihan, serta alasan memakai static web murni tanpa React/Next.js/npm/database.",
        "Naskah Pengajar: Jelaskan peran index.html, style.css, script.js dan sorot callout hijau: static web langsung bisa klik-ganda di browser lokal dan 100% gratis deploy ke Vercel.",
        "Transisi: Bagaimana keempat bagian folder kita saling berkomunikasi di browser hingga tampil via HTTPS di Vercel? Ini dia diagram arsitekturnya!",
    ],
    7: [
        "Tujuan Slide (1.5 menit): Membedah Technical Architecture Blueprint dari Pure Static Web Portfolio (Source Layer -> Browser Runtime -> Cloud Delivery).",
        "Naskah Pengajar: Telusuri diagram SVG dari kiri ke kanan: (1) Source Layer portfolio/ memisahkan HTML semantic, CSS tokens, Vanilla JS, dan assets/; (2) Browser Runtime langsung menggabungkan struktur HTML, aturan CSS, dan interaksi JS tanpa backend/database untuk layar 1280px/768px/375px; (3) GitHub push memicu auto-deploy ke Vercel CDN dengan SSL HTTPS gratis!",
        "Transisi: Supaya arsitektur ini terasa nyata, mari coba langsung efek tiap lapisannya di Simulator #1.",
    ],
    8: [
        "Tujuan Slide (1.5 menit): Demo interaktif Simulator #1 Live Toggle HTML / CSS / JavaScript.",
        "Naskah Pengajar: Klik berurutan HTML Only (hitam-putih polos), +CSS (modern card), lalu +JS Full — klik Try Dark Mode & Salin Email secara live di layar!",
        "Transisi: Setelah paham arsitektur teknisnya, mari bedah studi kasus nyata Hero section di muhammadhaerul.tech.",
    ],
    9: [
        "Tujuan Slide (1.5 menit): Menjelaskan The 6-Second Rule (Above the Fold) memakai studi kasus nyata Hero muhammadhaerul.tech.",
        "Naskah Pengajar: Bedah 4 elemen kunci di layar pertama: peran spesifik, 1 kalimat kejelasan nilai yang ditawarkan, tombol CTA utama + ikon sosial, dan bukti nyata tanpa angka palsu.",
        "Transisi: Di bawah Hero, 6 seksi apa saja yang ideal ada? Mari bedah di Simulator #2.",
    ],
    10: [
        "Tujuan Slide (1.5 menit): Demo Simulator #2 Breakdown 6 Essential Sections pada wireframe interaktif.",
        "Naskah Pengajar: Klik cepat dari Hero sampai Contact CTA. Tekankan: kelompokkan Skills per kategori tanpa fake percentage bars (seperti muhammadhaerul.tech), dan fokuskan kualitas di Featured Projects.",
        "Transisi: Bagaimana cara menulis kartu proyek — termasuk jika proyek kantor kita ber-NDA?",
    ],
    11: [
        "Tujuan Slide (1.5 menit): Mengajarkan cara menulis deskripsi proyek dengan rumus Problem -> Action -> Result (P-A-R) serta etika data dummy untuk proyek kantor yang bersifat confidential.",
        "Naskah Pengajar: Bandingkan contoh lemah vs contoh kuat BI & Revenue Dashboard. Tegaskan callout kuning: proyek kantor tetap bisa dipajang dengan data dummy/agregat tanpa membocorkan rahasia perusahaan!",
        "Transisi: Mari kunci Part 1 lewat Q&A #2 (4 opsi).",
    ],
    12: [
        "Tujuan Slide (0.5 menit): Quick Q&A #2 (4 opsi A/B/C/D) membedakan tugas index.html, style.css, script.js, dan .gitignore.",
        "Naskah Pengajar: Buka kunci B (style.css) — teks pudar dan spacing HP adalah urusan CSS.",
        "Transisi: Masuk Part 2 (11.5 menit) — arsitektur Design Thinking x Prompt Engineering & 7-Phase Interactive Design Wizard!",
    ],
    13: [
        "Tujuan Slide (0.5 menit): Pembatas visual Part 2 — End-to-End Interactive Design Wizard (Phase 1 sampai Phase 4, total 11.5 menit).",
        "Naskah Pengajar: Sampaikan bahwa inilah framework yang membuat pemula non-IT sekalipun bisa mengarahkan AI dengan standar studio desain.",
        "Transisi: Mari lihat dulu kenapa One-Shot Prompt sering gagal dibanding Interactive Design Wizard.",
    ],
    14: [
        "Tujuan Slide (1.0 menit): Membandingkan One-Shot Prompt 1 kalimat (cara lama) vs 7-Phase Interactive Design Wizard.",
        "Naskah Pengajar: Soroti 3 keunggulan Wizard: AI bertanya bertahap, memakai Formulir Data sebagai satu-satunya acuan fakta, dan menunggu persetujuan APPROVE sebelum menulis kode.",
        "Transisi: Mengapa struktur Wizard Prompt ini sangat efektif? Mari bedah arsitektur Design Thinking x Prompt Engineering di balik layarnya!",
    ],
    15: [
        "Tujuan Slide (1.5 menit): Membedah Architecture Blueprint Design Thinking x 5-Layer Prompt Engineering Stack.",
        "Naskah Pengajar: Tunjuk Layer A (atas): 5 tahap Design Thinking (Empathize -> Define -> Ideate -> Prototype -> Test & Deploy + Iteration Loop) terpetakan 1-ke-1 ke Phase 1–7 Wizard kita! Lalu tunjuk Layer B (bawah): 5 lapis struktur Prompt (Role, Workflow Rules, Design Contract, Real User Data, QA & Deploy Spec) yang membuat output AI konsisten dan rapi.",
        "Transisi: Sekarang mari lihat detail 10 dimensi desain (A–J) yang akan kamu pilih di Phase 1.",
    ],
    16: [
        "Tujuan Slide (1.5 menit): Membedah 10 Dimensi Design Selection (A–J) pada Phase 1 agar peserta sudah punya bayangan pilihan sebelum mulai Hands-On.",
        "Naskah Pengajar: Sapu cepat dari A (10 Website Styles), B (10 Color Palettes), C (7 Typography), D (7 Layouts), E (Personality tanpa fake stats), F (Components), G (Animation + prefers-reduced-motion), H (Profile Image / initial avatar), I (Project View), hingga J (Dark/Light, ID/EN, Sticky Nav).",
        "Transisi: Mari bandingkan output AI dari Weak Prompt vs 7-Phase Design Wizard di Simulator #3.",
    ],
    17: [
        "Tujuan Slide (1.5 menit): Demo Simulator #3 Prompt Lab — Weak 1-Line Prompt vs Interactive Design Wizard.",
        "Naskah Pengajar: Tunjukkan Mode 1 (skor 34/100, Lorem Ipsum, 999+ fake clients, React rumit) lalu pindah ke Mode 2 (skor 96/100, CSS Tokens APPROVED, pure HTML/CSS/JS, 100% real data).",
        "Transisi: Sekarang mari simulasikan Phase 1 -> Phase 3 secara langsung di Simulator #4!",
    ],
    18: [
        "Tujuan Slide (2.0 menit): Demo Simulator #4 Interactive Design Spec & CSS Token Builder.",
        "Naskah Pengajar: Klik kombinasi Style, Color Palette (Clean Pro ★ / Ocean Blue / Forest Green), & Layout — tunjukkan bagaimana 7 CSS Color Tokens langsung terbentuk siap APPROVE dan disalin!",
        "Transisi: Setelah memilih desain di Phase 1, kita masuk detail Phase 2 (Formulir Data) dan Phase 3 (APPROVE Gate).",
    ],
    19: [
        "Tujuan Slide (1.5 menit): Menjelaskan struktur Formulir Data Portofolio Phase 2 (A. Personal, B. Proyek, C. Tambahan) dan 3 perintah Phase 3 (APPROVE / REVISE / RESET).",
        "Naskah Pengajar: Tunjukkan file Formulir_Data_Portofolio.md yang siap diisi peserta. Jelaskan perbedaan APPROVE (lanjut Phase 4), REVISE (ubah 1 poin), dan RESET (ulang dari awal).",
        "Transisi: Begitu kamu ketik APPROVE, apa persisnya yang dibangun AI di Phase 4?",
    ],
    20: [
        "Tujuan Slide (1.5 menit): Menjelaskan Implementation Rules & Forbidden Stack pada Phase 4 Website Development.",
        "Naskah Pengajar: Tunjuk pohon folder portfolio/ di kanan (index.html, style.css, script.js, assets/) dan daftar terlarang di kartu merah (NO React, Next.js, Vue, Tailwind, Bootstrap, npm, database).",
        "Transisi: Mari uji pemahaman Phase 3 lewat Q&A #3 (4 opsi).",
    ],
    21: [
        "Tujuan Slide (0.5 menit): Quick Q&A #3 (4 opsi A/B/C/D) menguji pilihan yang tepat saat ingin mengganti warna saja di Phase 3.",
        "Naskah Pengajar: Buka kunci B (REVISE) — ubah hanya token warna tanpa membuang pilihan Phase 1–2 yang sudah cocok.",
        "Transisi: Setelah Phase 4 selesai dibangun AI, kita masuk Part 3 (8.0 menit): Phase 5 Quality Assurance, Mobile Check & Privacy!",
    ],
    22: [
        "Tujuan Slide (0.5 menit): Pembatas visual Part 3 — Phase 5 Quality Assurance & Polishing (total 8.0 menit).",
        "Naskah Pengajar: Tekankan prinsip QA: jangan pernah percaya klaim selesai sebelum kita sendiri mengeceknya di browser Desktop dan HP!",
        "Transisi: Berikut aturan emas saat melakukan revisi tampilan bersama AI.",
    ],
    23: [
        "Tujuan Slide (1.0 menit): Mengajarkan Golden Rule of Iteration (1 Prompt = 1 Focus, Attach Screenshot, Lock Good Sections).",
        "Naskah Pengajar: Sorot Step 3 & 4: tempel screenshot bagian yang bermasalah ke AI, dan kunci bagian lain yang sudah sesuai Design Spec.",
        "Transisi: Mari lihat 4 kasus debugging paling sering ditemui pemula di Simulator #5.",
    ],
    24: [
        "Tujuan Slide (1.5 menit): Demo Simulator #5 Zero-Coding Debugging Lab (4 Kasus Nyata + Ready-to-Copy Fix Prompts).",
        "Naskah Pengajar: Klik cepat 4 kasus (HP overflow, foto pecah/gepeng + fallback avatar, kontras pudar, tambah Dark Mode & Salin Email) dan tunjukkan tombol Copy Prompt.",
        "Transisi: Khusus uji layar HP 375px, mari lihat simulasi Responsive Design di Simulator #6.",
    ],
    25: [
        "Tujuan Slide (1.5 menit): Demo Simulator #6 Mobile-First Responsive Check (Desktop 1280px -> Tablet 768px -> HP 375px).",
        "Naskah Pengajar: Klik ketiga viewport dan ingatkan pintasan 3 detik di Chrome/Edge: F12 -> ikon HP/Tablet -> iPhone SE 375px.",
        "Transisi: Selain responsif, apa saja 10 poin Quality Assurance lengkap di Phase 5?",
    ],
    26: [
        "Tujuan Slide (1.5 menit): Memaparkan 5 Technical QA Checks + 5 Visual Polish Checks sesuai Phase 5 Wizard.",
        "Naskah Pengajar: Sorot poin penting yang sering terlewat: 0 Console JS errors di F12, tampilan cadangan (fallback) saat font/gambar gagal muat, prefers-reduced-motion, WCAG contrast, & Open Graph tags.",
        "Transisi: Sebelum lanjut ke GitHub & Vercel, mari kunci 3 aturan privasi, NDA, dan hak cipta aset.",
    ],
    27: [
        "Tujuan Slide (1.5 menit): Membahas Digital Safety, Privacy, NDA proyek kantor, dan Copyright aset sebelum repo dipublikasikan.",
        "Naskah Pengajar: Tekankan: 0 password/API key/token, gunakan data dummy/sintetis untuk studi kasus kantor ber-NDA, 0 angka karangan AI, & pakai aset bebas lisensi atau initial avatar.",
        "Transisi: Cek paham Part 3 lewat Q&A #4 (4 opsi).",
    ],
    28: [
        "Tujuan Slide (0.5 menit): Quick Q&A #4 (4 opsi A/B/C/D) tentang cara profesional memajang proyek kantor yang ber-NDA.",
        "Naskah Pengajar: Buka kunci B: jelaskan arsitektur & dampaknya secara umum, lalu buat demo memakai data dummy / sintetis.",
        "Transisi: Masuk Part 4 (7.0 menit) — dua fase terakhir menuju URL online: Phase 6 GitHub & Phase 7 Vercel!",
    ],
    29: [
        "Tujuan Slide (0.5 menit): Pembatas visual Part 4 — Phase 6 GitHub & Phase 7 Vercel Deploy (total 7.0 menit).",
        "Naskah Pengajar: Sampaikan bahwa dua fase ini adalah jembatan terakhir yang membuat portfoliomu bisa dibuka HR di seluruh dunia.",
        "Transisi: Mari lihat checklist aman Phase 6 GitHub dan 4 setting wajib Phase 7 Vercel.",
    ],
    30: [
        "Tujuan Slide (1.5 menit): Menjelaskan detail Phase 6 (GitHub: status, .gitignore, commit deskriptif, push tanpa force-push) & Phase 7 (Vercel: Preset Other, Build Command kosong, Output root).",
        "Naskah Pengajar: Sorot 4 setting Vercel di kartu kanan — kesalahan paling umum pemula adalah salah memilih preset atau mengisi Build Command untuk web statis.",
        "Transisi: Mari jalankan simulasinya langkah demi langkah di Simulator #7.",
    ],
    31: [
        "Tujuan Slide (1.5 menit): Demo Simulator #7 Free Deploy Simulator (index.html -> case-sensitive assets/ -> Phase 6 GitHub -> Phase 7 Vercel Live).",
        "Naskah Pengajar: Tekan Play Deploy untuk menelusuri 4 langkah dan tekankan kotak merah Windows vs Linux case-sensitivity agar gambar tidak pecah 404 setelah online!",
        "Transisi: Begitu link Vercel menyala, lakukan verifikasi akhir lewat 10-Point Launch Checklist & Final Report.",
    ],
    32: [
        "Tujuan Slide (1.5 menit): Memaparkan 10-Point Launch Checklist & Final Report Verification sebelum membagikan URL di CV dan LinkedIn.",
        "Naskah Pengajar: Ingatkan aturan Phase 7: jangan klaim live sebelum membuka URL publiknya langsung di mode Incognito dan di HP sendiri!",
        "Transisi: Sebelum masuk Quick Quiz dan 75 menit Hands-On, mari lihat keseluruhan perjalanan 7 Phase di Ultimate Simulator!",
    ],
    33: [
        "Tujuan Slide (2.0 menit): Demo Ultimate Simulator 7-Phase End-to-End Portfolio AI Studio (Phase 1 sampai Phase 7).",
        "Naskah Pengajar: Tekan Play 7 Phases agar audiens melihat alur utuh yang nyambung mulus: P1 Design -> P2 Form -> P3 APPROVE -> P4 Build -> P5 QA -> P6 GitHub -> P7 Vercel Live!",
        "Transisi: Sekarang kita masuk Quick Quiz 5 soal (4 opsi A/B/C/D) selama 5 menit sebelum 75 menit full praktik live!",
    ],
    34: [
        "Tujuan Slide (0.5 menit): Cover blok Quick Check & Free Resources (total 5.0 menit sebelum 75 menit Hands-On & Closing).",
        "Naskah Pengajar: Ajak peserta bersiap menjawab 5 soal cepat berformat 4 opsi (A/B/C/D) untuk mengunci alur 7 Phase sebelum langsung praktik.",
        "Transisi: Mulai Quiz 1 dari 5.",
    ],
    35: [
        "Tujuan Slide (0.5 menit): Quick Quiz 1/5 (4 opsi) — Peran script.js (Vanilla JavaScript) untuk tombol Salin Email.",
        "Naskah Pengajar: Ajak pilih A/B/C/D lalu buka jawaban C.",
        "Transisi: Lanjut Quiz 2/5.",
    ],
    36: [
        "Tujuan Slide (0.5 menit): Quick Quiz 2/5 (4 opsi) — Urutan wajib Phase 1 -> Phase 2 -> Phase 3 (APPROVE) sebelum Phase 4.",
        "Naskah Pengajar: Buka jawaban B dan tegaskan kembali fungsi Hard Gate APPROVE.",
        "Transisi: Lanjut Quiz 3/5.",
    ],
    37: [
        "Tujuan Slide (0.5 menit): Quick Quiz 3/5 (4 opsi) — Stack yang diizinkan pada Phase 4 (Pure Static HTML5 + CSS3 + Vanilla JS).",
        "Naskah Pengajar: Buka jawaban D: nol React/Next.js/npm/database agar pemula cepat deploy.",
        "Transisi: Lanjut Quiz 4/5.",
    ],
    38: [
        "Tujuan Slide (0.5 menit): Quick Quiz 4/5 (4 opsi) — Uji responsif HP 375px & cek 0 JS errors di Phase 5 QA lewat DevTools F12.",
        "Naskah Pengajar: Buka jawaban B: F12 -> Device Mode 375px + tab Console.",
        "Transisi: Terakhir, Quiz 5/5.",
    ],
    39: [
        "Tujuan Slide (0.5 menit): Quick Quiz 5/5 (4 opsi) — Konfigurasi wajib Vercel Static Deploy (Preset Other, Build Command kosong, index.html di root).",
        "Naskah Pengajar: Buka jawaban A dan ingatkan untuk langsung menerapkannya di Step 7 Hands-On nanti.",
        "Transisi: Berikut Quick Glossary 16 istilah sebagai pegangan selama praktik.",
    ],
    40: [
        "Tujuan Slide (2.0 menit): Memperkenalkan Quick Glossary 16 Web & AI Terms yang bisa dicari dan difilter per Part.",
        "Naskah Pengajar: Demo cepat pencarian istilah (mis. 'architecture' atau 'tokens') dan tombol lompat SXX jika peserta lupa di tengah Hands-On.",
        "Transisi: Dua slide berikutnya memuat benchmark muhammadhaerul.tech & 11 tools gratis — sekarang kita langsung masuk 75 menit Live Hands-On 7 Phases!",
    ],
    41: [
        "Tujuan Slide (0.0 menit): Free Tools & Resources 1/2 — Benchmark muhammadhaerul.tech (#1 ★), Google Fonts, Lucide Icons, WebAIM, Unsplash, Chrome DevTools.",
        "Naskah Pengajar: Slide rujukan mandiri (0 menit); peserta dapat mengklik tautan kapan saja selama praktik.",
        "Transisi: Lanjut daftar AI Agent & Hosting gratis di slide berikutnya.",
    ],
    42: [
        "Tujuan Slide (0.0 menit): Free Tools & Resources 2/2 — Vercel, GitHub Pages, Cursor, Google AI Studio, Anthropic Prompt Guide, PageSpeed Insights.",
        "Naskah Pengajar: Slide rujukan mandiri (0 menit); rekomendasikan PageSpeed Insights sebagai bonus pasca-deploy.",
        "Transisi: Saatnya paruh utama workshop — 75 menit Live Hands-On mengeksekusi 7 Phase dari awal sampai live!",
    ],
    43: [
        "Tujuan Slide (1.0 menit): Cover Live Hands-On 7-Phase End-to-End Build (72 menit praktik + 3 menit closing = 75 menit).",
        "Naskah Pengajar: Minta semua peserta membuka folder baru portfolio/ di AI Coding Agent, membuka Prompt_Playbook_Portfolio_AI.pdf dan Formulir_Data_Portofolio.md.",
        "Transisi: Kita mulai Step 1 (Phase 1): paste Interactive Design Wizard Prompt & pilih 10 dimensi A–J (10 menit).",
    ],
    44: [
        "Tujuan Slide (10.0 menit): Hands-On Step 1 (Phase 1) — Mengaktifkan Interactive Design Wizard Prompt dan menjawab pilihan desain A–J secara interaktif.",
        "Naskah Pengajar: Pastikan AI Agent tidak langsung membuat file kode, melainkan bertanya bertahap mulai dari Website Style. Rekomendasikan preset Clean Pro / Clean Minimal bila peserta ragu.",
        "Transisi: 10 dimensi desain sudah terkumpul — lanjut Step 2 (Phase 2): isi dan kirim Formulir Data Portofolio (10 menit)!",
    ],
    45: [
        "Tujuan Slide (10.0 menit): Hands-On Step 2 (Phase 2) — Mengisi Formulir Data Portofolio (A Personal, B Min. 2–3 Proyek P-A-R, C Tambahan) dan menaruh foto di assets/.",
        "Naskah Pengajar: Ingatkan peserta memakai data asli, menggunakan data dummy untuk proyek kantor yang ber-NDA, dan 0 password/API key.",
        "Transisi: Desain + data asli sudah masuk — lanjut Step 3 (Phase 3): review Design Specification & ketik APPROVE (8 menit)!",
    ],
    46: [
        "Tujuan Slide (8.0 menit): Hands-On Step 3 (Phase 3) — Memeriksa ringkasan Design Specification & 7 CSS Color Tokens lalu mengetik APPROVE (atau REVISE jika perlu ubah 1 poin).",
        "Naskah Pengajar: Minta peserta mengecek apakah warna, font, dan urutan section sesuai selera sebelum mengetik APPROVE.",
        "Transisi: APPROVE sudah diberikan — masuk Step 4 (Phase 4): AI membangun pure static website kita (14 menit)!",
    ],
    47: [
        "Tujuan Slide (14.0 menit): Hands-On Step 4 (Phase 4) — AI Agent membangun index.html, style.css, script.js, dan assets/ murni lalu preview lokal di browser.",
        "Naskah Pengajar: Cek bersama bahwa tidak ada package.json/React/npm yang dibuat AI, dan klik-ganda index.html berhasil membuka portfolio versi 1 berisi 100% data asli peserta!",
        "Transisi: Versi 1 sudah menyala — lanjut Step 5 (Phase 5): Quality Assurance, uji HP 375px & poles visual (12 menit)!",
    ],
    48: [
        "Tujuan Slide (12.0 menit): Hands-On Step 5 (Phase 5) — Quality Assurance di F12 Device Mode 375px + Console (0 error), kontras WCAG, fallback, dan revisi 1 Prompt = 1 Focus.",
        "Naskah Pengajar: Pandu peserta memakai screenshot jika ada elemen mepet di HP dan memanfaatkan 6 Debugging Prompts di Playbook halaman 2.",
        "Transisi: Website sudah lolos QA di Laptop & HP — lanjut Step 6 (Phase 6): simpan & push aman ke GitHub (9 menit)!",
    ],
    49: [
        "Tujuan Slide (9.0 menit): Hands-On Step 6 (Phase 6) — Cek git status & .gitignore (0 credentials), buat repo GitHub, commit deskriptif, dan push ke main.",
        "Naskah Pengajar: Bantu peserta yang belum setup Git CLI agar menggunakan alternatif cepat Upload Files langsung di halaman repo GitHub, pastikan index.html ada di root repo.",
        "Transisi: Kode sudah aman di GitHub — momen puncak Step 7 (Phase 7): Deploy gratis ke Vercel & 10-Point Launch Audit (8 menit)!",
    ],
    50: [
        "Tujuan Slide (8.0 menit): Hands-On Step 7 (Phase 7) — Import repo di vercel.com (Preset Other, Build Command kosong, Output root) -> Deploy -> verifikasi URL HTTPS di HP sendiri + Final Report!",
        "Naskah Pengajar: Pastikan peserta membuka link live-nya di HP (mode Incognito), mencentang 10-Point Launch Checklist, dan membagikan link live mereka di chat kelas!",
        "Transisi: Selamat untuk semua link yang sudah live! Mari tutup dengan 3 Key Takeaways Today.",
    ],
    51: [
        "Tujuan Slide (2.0 menit): Rangkuman 3 Key Takeaways Today yang merangkum seluruh 7 Phase (Phase 1–3 Wizard & APPROVE, Phase 4–5 Pure Static & QA, Phase 6–7 GitHub & Vercel Live).",
        "Naskah Pengajar: Pastikan peserta menyimpan Prompt_Playbook_Portfolio_AI.pdf & Formulir_Data_Portofolio.md untuk terus meng-update portfolionya di masa depan.",
        "Transisi: Kita masuk slide penutup dan apresiasi bersama.",
    ],
    52: [
        "Tujuan Slide (1.0 menit): Closing — Apresiasi & key quote penutup workshop 1 session (2 jam).",
        "Naskah Pengajar: Bacakan pesan penutup dengan hangat: AI writes the code in seconds, tapi cerita asli, rasa desain, dan konsistensimu merilis karya yang bikin portfoliomu berkesan. Tutup sesi dengan foto bersama & saling kunjung link live!",
        "Transisi: Selesai — seluruh peserta pulang bawa live HTTPS portfolio link dan 7-Phase Design Wizard Playbook.",
    ],
}
