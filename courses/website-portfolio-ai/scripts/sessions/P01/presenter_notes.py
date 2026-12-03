"""Detailed 43-slide Presenter Notes (3-Part Standard) for Building Website Portfolio with AI (45m Chronological Theory + 75m Live Hands-On)."""

from __future__ import annotations

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: [
        "Tujuan Slide (1.0 menit): Opening workshop tunggal 2 jam Building Website Portfolio with AI — 45m core theory + 75m live hands-on memakai 7-Phase Interactive Design Wizard sampai peserta pulang bawa live HTTPS portfolio link.",
        "Naskah Pengajar: Tunjuk live showcase muhammadhaerul.tech di sisi kanan sebagai official benchmark kita. Tekankan zero coding required — kita punya 2 Architecture Blueprints, 6 high-impact simulators, Wizard Prompt lengkap, dan Formulir Data Portofolio.",
        "Transisi: Yuk lihat workshop roadmap 120 menit (45m materi + 75m hands-on) dan 3 learning goals hari ini.",
    ],
    2: [
        "Tujuan Slide (1.0 menit): Menjelaskan ritme 1 session (120 menit) — 45 menit pertama konsep end-to-end 7-Phase, 2 Architecture Blueprints, 6 simulator utama & 4 kuis 4 opsi; 75 menit kedua full live hands-on eksekusi Phase 1 sampai Phase 7.",
        "Naskah Pengajar: Soroti 3 kartu tujuan di sisi kanan: paham alur end-to-end 7 Phase, bisa mengarahkan AI lewat Design Wizard, dan berhasil publish live ke GitHub + Vercel.",
        "Transisi: Sebelum masuk detail teknis, mari lihat gambaran besar 7 Phase End-to-End sekaligus menyamakan mindset kita.",
    ],
    3: [
        "Tujuan Slide (2.0 menit): Menanamkan peran sebagai pengarah AI (desain, isi asli, kualitas) dan peta mental 7 Phase End-to-End (Design -> Form -> APPROVE -> Static Dev -> QA -> GitHub -> Vercel).",
        "Naskah Pengajar: Klik cepat beberapa kartu fase di atas untuk memperlihatkan alurnya, lalu bandingkan 2 diagram SVG di bawah: bahaya langsung suruh AI coding vs aturan emas Interactive Design Wizard (dilarang ubah file sebelum APPROVE!).",
        "Transisi: Sebelum bahas cara bikinnya, yuk diskusi singkat lewat pertanyaan pemanasan: mengapa kita perlu website portfolio?",
    ],
    4: [
        "Tujuan Slide (1.0 menit): Warm-Up WHY (4 opsi A/B/C/D) menggali alasan utama kita perlu memiliki website portfolio pribadi walaupun sudah punya CV PDF dan LinkedIn.",
        "Naskah Pengajar: Beri 20 detik agar peserta memilih A/B/C/D lalu buka kunci B: website portfolio melengkapi CV dengan bukti nyata karya (Show, Don't Just Tell) dalam 1 link interaktif 24 jam — relevan untuk semua bidang, bukan cuma IT!",
        "Transisi: Setelah jelas alasannya, yuk masuk Part 1 (12.0 menit) untuk membedah 3 lapisan web, arsitektur sistem, dan 6 seksi portfolio.",
    ],
    5: [
        "Tujuan Slide (0.5 menit): Pembatas visual Part 1 — Web Basics, System Architecture & Portfolio Anatomy (total 12.0 menit).",
        "Naskah Pengajar: Sampaikan bahwa di Part 1 kita membekali kosakata dasar, arsitektur static web, dan anatomi konten agar tahu bagian mana yang harus diarahkan ke AI.",
        "Transisi: Mari mulai dari 3 lapisan inti website statis.",
    ],
    6: [
        "Tujuan Slide (1.5 menit): Memperkenalkan fungsi langsung HTML5, CSS3, dan Vanilla JS lewat 3 diagram UI vektor, serta alasan memakai static web murni tanpa React/Next.js/npm/database.",
        "Naskah Pengajar: Jelaskan peran index.html (struktur & isi), style.css (warna, font, jarak, responsif HP 375px), dan script.js (aksi klik tombol). Sorot callout hijau: static web langsung bisa klik-ganda di browser lokal dan gratis deploy ke Vercel.",
        "Transisi: Bagaimana keempat bagian folder kita bekerja di dalam browser hingga tampil via HTTPS di Vercel? Ini diagram arsitekturnya!",
    ],
    7: [
        "Tujuan Slide (2.5 menit): Membedah secara tenang Technical Architecture Blueprint dari Pure Static Web Portfolio (Source Layer -> Browser Runtime -> Cloud Delivery).",
        "Naskah Pengajar: Telusuri diagram SVG dari kiri ke kanan: (1) Source Layer portfolio/ memisahkan HTML semantic, CSS tokens, Vanilla JS, dan assets/; (2) Browser Runtime langsung menggabungkan struktur HTML, aturan CSS, dan interaksi JS tanpa backend/database untuk layar 1280px/768px/375px; (3) GitHub push memicu auto-deploy ke Vercel CDN dengan SSL HTTPS gratis!",
        "Transisi: Supaya arsitektur ini langsung terasa bedanya, mari mainkan langsung tiap lapisannya di Simulator #1.",
    ],
    8: [
        "Tujuan Slide (2.0 menit): Demo interaktif Simulator #1 Live Toggle HTML / CSS / JavaScript.",
        "Naskah Pengajar: Klik berurutan HTML Only (hitam-putih polos), +CSS (modern card), lalu +JS Full — klik langsung tombol Try Dark Mode & Salin Email di layar agar audiens melihat efek JavaScript secara nyata!",
        "Transisi: Setelah paham arsitektur teknisnya, sekarang sisi konten: apa yang dilihat recruiter di 6 detik pertama?",
    ],
    9: [
        "Tujuan Slide (1.5 menit): Menjelaskan The 6-Second Rule (Above the Fold) memakai studi kasus nyata Hero muhammadhaerul.tech.",
        "Naskah Pengajar: Bedah 4 elemen kunci di layar pertama: peran spesifik, 1 kalimat kejelasan nilai yang ditawarkan, tombol CTA utama + ikon sosial, dan bukti nyata tanpa angka palsu.",
        "Transisi: Di bawah Hero, 6 seksi apa saja yang ideal ada dalam 1 halaman portfolio? Mari lihat di Simulator #2.",
    ],
    10: [
        "Tujuan Slide (2.0 menit): Demo Simulator #2 Breakdown 6 Essential Sections pada wireframe interaktif.",
        "Naskah Pengajar: Klik dari Hero sampai Contact CTA. Tekankan: kelompokkan Skills per kategori tanpa fake percentage bars (seperti muhammadhaerul.tech), dan fokuskan kualitas di Featured Projects.",
        "Transisi: Bagaimana cara menulis kartu proyek yang meyakinkan — termasuk kalau proyek kantor kita ber-NDA?",
    ],
    11: [
        "Tujuan Slide (2.0 menit): Mengajarkan cara menulis deskripsi proyek dengan rumus Problem -> Action -> Result (P-A-R) serta etika data dummy untuk proyek kantor yang bersifat confidential.",
        "Naskah Pengajar: Bandingkan mockup kartu lemah (kiri) vs kartu kuat BI & Revenue Dashboard (kanan) dengan label P/A/R dan badge NDA Dummy Data. Tegaskan: jangan pernah bocorkan data rahasia kantor atau mengarang angka dampak!",
        "Transisi: Selesai Part 1! Sekarang kita masuk Part 2 (12.5 menit) — arsitektur Design Thinking x Prompt & eksekusi berurutan Phase 1 sampai Phase 4.",
    ],
    12: [
        "Tujuan Slide (0.5 menit): Pembatas visual Part 2 — Design Thinking & 7-Phase Interactive Design Wizard (Phase 1 sampai Phase 4, total 12.5 menit).",
        "Naskah Pengajar: Sampaikan bahwa inilah cara kerja terstruktur yang bikin pemula non-IT bisa mengarahkan AI dengan hasil setara studio desain.",
        "Transisi: Mengapa 7-Phase Wizard kita sangat konsisten dibanding prompt 1 kalimat? Mari bedah arsitekturnya!",
    ],
    13: [
        "Tujuan Slide (2.5 menit): Membedah Architecture Blueprint Design Thinking x 5-Layer Prompt Engineering Stack.",
        "Naskah Pengajar: Telusuri dengan tenang Layer A (atas): 5 tahap Design Thinking (Empathize -> Define -> Ideate -> Prototype -> Test & Deploy + Iteration Loop) terpetakan langsung ke Phase 1–7 Wizard kita. Lalu tunjuk Layer B (bawah): 5 lapis arsitektur Prompt (System Role, Workflow Rules, Design Contract, Real User Data, QA & Deploy Spec) yang menjaga output AI tetap konsisten dan rapi.",
        "Transisi: Mari lihat bukti nyatanya secara live di Simulator #3: Weak 1-Line Prompt vs 7-Phase Design Wizard!",
    ],
    14: [
        "Tujuan Slide (1.5 menit): Demo Simulator #3 Prompt Lab — membandingkan langsung output Weak 1-Line Prompt vs 7-Phase Interactive Design Wizard.",
        "Naskah Pengajar: Tunjukkan Mode 1 (skor 34/100, Lorem Ipsum, 999+ fake clients, setup React rumit) lalu pindah ke Mode 2 (skor 96/100, CSS Tokens APPROVED, pure HTML/CSS/JS, 100% real data).",
        "Transisi: Sekarang mari ikuti urutannya dari awal — mulai dari Phase 1: memilih 10 dimensi desain (A–J).",
    ],
    15: [
        "Tujuan Slide (1.5 menit): Memperkenalkan 10 Dimensi Design Selection (A–J) pada Phase 1 tanpa membebani audiens.",
        "Naskah Pengajar: Jangan bacakan semua 10 kartu satu per satu — cukup sorot 3 dimensi paling menentukan (A. Website Style, B. Color Palette, D. Layout) lalu sampaikan bahwa 7 dimensi sisanya akan ditanyakan santai satu per satu oleh AI saat Hands-On Step 1!",
        "Transisi: Setelah 10 dimensi desain dipilih di Phase 1, kita lanjut ke Phase 2 (Formulir Data) dan Phase 3 (APPROVE Gate).",
    ],
    16: [
        "Tujuan Slide (2.5 menit): Menjelaskan Formulir Data Portofolio Phase 2 (A. Personal, B. Proyek, C. Tambahan) dan mendemokan secara live Confirmation Gate Phase 3 (APPROVE / REVISE / RESET).",
        "Naskah Pengajar: Tunjukkan banner Formulir_Data_Portofolio.md di kiri (0 secrets!). Lalu klik bergantian tombol REVISE, RESET, dan APPROVE di kartu kanan agar audiens paham persis bahwa REVISE hanya mengubah 1 poin (mis. warna), sedangkan APPROVE membuka Phase 4!",
        "Transisi: Seperti apa wujud asli ringkasan Design Specification & 7 CSS Tokens di Phase 3? Mari coba langsung di Simulator #4!",
    ],
    17: [
        "Tujuan Slide (2.5 menit): Demo Simulator #4 Interactive Design Spec & CSS Token Builder — simulasi nyata gabungan Phase 1 sampai Phase 3.",
        "Naskah Pengajar: Klik kombinasi Style (Clean Minimal / Dark Cinematic), Color Palette (Clean Pro ★ / Ocean Blue / Forest Green), & Layout — tunjukkan bagaimana 7 CSS Color Tokens langsung terbentuk siap di-APPROVE!",
        "Transisi: Begitu kamu mengetik APPROVE di Phase 3, apa persisnya yang dibangun AI di Phase 4?",
    ],
    18: [
        "Tujuan Slide (1.5 menit): Menjelaskan aturan Phase 4 Website Development: Pure Static Stack yang diizinkan vs teknologi yang tidak perlu, serta struktur folder portfolio/ bersih.",
        "Naskah Pengajar: Tunjuk strip Allowed (HTML5, CSS3, Vanilla JS) vs Not Needed (React, Next.js, Tailwind, npm, SQL DB) dan pohon file di kanan. Ingatkan Naming Rule: semua nama file huruf kecil tanpa spasi!",
        "Transisi: Phase 1–4 selesai! Sekarang masuk Part 3 (7.5 menit): Phase 5 Debugging tanpa coding, uji HP 375px, dan keamanan privasi/NDA.",
    ],
    19: [
        "Tujuan Slide (0.5 menit): Pembatas visual Part 3 — Phase 5 Debugging, Mobile 375px & Safety (total 7.5 menit).",
        "Naskah Pengajar: Tekankan prinsip praktis: website versi 1 pasti butuh polesan ringan — dan kamu bisa memperbaikinya 100% tanpa coding!",
        "Transisi: Berikut aturan emas saat melakukan revisi tampilan bersama AI.",
    ],
    20: [
        "Tujuan Slide (1.5 menit): Mengajarkan Golden Rule of Iteration (1 Prompt = 1 Focus) lewat 4 langkah berurutan.",
        "Naskah Pengajar: Telusuri alur panah 1 -> 2 -> 3 -> 4. Sorot Step 3 (tempel screenshot bagian bermasalah agar AI langsung paham) dan Step 4 (kunci bagian Hero & CSS tokens yang sudah rapi agar tidak ikut berubah).",
        "Transisi: Mari lihat 4 kasus bug paling sering ditemui pemula beserta fix prompt siap salin di Simulator #5.",
    ],
    21: [
        "Tujuan Slide (2.0 menit): Demo Simulator #5 Zero-Coding Debugging Lab (4 Kasus Nyata + Ready-to-Copy Fix Prompts).",
        "Naskah Pengajar: Klik 4 kasus tersering (HP overflow, foto gepeng/404 + initial avatar fallback, kontras pudar, tambah Dark Mode & Salin Email) dan tunjukkan tombol Copy Prompt.",
        "Transisi: Khusus uji layar HP 375px & cek 0 error Console, mari lihat langsung di Simulator #6.",
    ],
    22: [
        "Tujuan Slide (2.0 menit): Demo Simulator #6 Mobile-First Responsive Check (Desktop 1280px -> Tablet 768px -> HP 375px) + DevTools F12.",
        "Naskah Pengajar: Klik ketiga tombol viewport untuk menunjukkan perubahan 3 kolom -> 2 kolom -> 1 kolom. Tekankan 3-Second Check di kiri: tekan F12, cek tab Console (0 error merah!), lalu klik ikon HP/Tablet -> iPhone SE 375px!",
        "Transisi: Sebelum kode kita naik ke GitHub publik, mari kunci 3 aturan privasi, NDA, dan hak cipta aset.",
    ],
    23: [
        "Tujuan Slide (1.5 menit): Membahas Digital Safety, Privacy, NDA proyek kantor, dan Copyright aset sebelum repo dipublikasikan.",
        "Naskah Pengajar: Tunjuk 3 ilustrasi SVG di bawah kartu: (1) Blokir API key/password/NIK, (2) Ubah data kantor ber-NDA jadi tabel demo dummy, (3) Gunakan Unsplash, Lucide Icons, atau Initial Avatar bebas lisensi.",
        "Transisi: Masuk Part 4 (4.0 menit) — dua fase terakhir menuju URL online: Phase 6 GitHub & Phase 7 Vercel!",
    ],
    24: [
        "Tujuan Slide (0.5 menit): Pembatas visual Part 4 — Phase 6 GitHub & Phase 7 Vercel Deploy (total 4.0 menit).",
        "Naskah Pengajar: Sampaikan bahwa dua fase ini mengubah folder lokal di laptop menjadi link HTTPS resmi yang bisa langsung ditempel di CV & LinkedIn.",
        "Transisi: Ini dia panduan visual Phase 6 GitHub dan 4 setting anti-gagal di Phase 7 Vercel.",
    ],
    25: [
        "Tujuan Slide (2.0 menit): Menjelaskan alur Phase 6 GitHub Push (diagram lokal -> safe commit -> repo main), 4 setting wajib Vercel (Mockup UI), dan aturan anti-404 Case-Sensitive Linux.",
        "Naskah Pengajar: Tunjuk mockup Vercel di kanan: Framework Preset = Other, Build Command = kosong, Output Directory = ./, lalu klik Deploy! Ingatkan kotak merah di bawah: server Vercel berbasis Linux membedakan Foto.JPG vs foto.jpg, jadi semua huruf kecil & index.html wajib di root!",
        "Transisi: Begitu link Vercel menyala, verifikasi semuanya pakai 1 checklist tunggal 10 poin ini.",
    ],
    26: [
        "Tujuan Slide (1.5 menit): Memaparkan 10-Point Launch Checklist & Interactive Readiness Meter (gabungan QA Phase 5 + Verifikasi Live Phase 7) sebelum share ke CV & LinkedIn.",
        "Naskah Pengajar: Klik Reset / beberapa baris untuk memperlihatkan meteran interaktifnya. Ingatkan: selalu uji URL publiknya di HP sendiri (Incognito) dan simpan Final Report (link GitHub + link Vercel)!",
        "Transisi: Sebelum masuk 75 menit Live Hands-On, mari kunci 4 konsep inti lewat 4 Quick Quiz singkat (4 opsi, 1 menit/soal)!",
    ],
    27: [
        "Tujuan Slide (1.0 menit): Quick Quiz 1/4 (4 opsi) — menguji Part 1: peran script.js (Vanilla JavaScript) untuk tombol Salin Email.",
        "Naskah Pengajar: Ajak peserta memilih A/B/C/D lalu buka jawaban C dan tekankan pembagian tugas HTML/CSS/JS.",
        "Transisi: Lanjut Quiz 2/4 tentang alur Phase 1–4.",
    ],
    28: [
        "Tujuan Slide (1.0 menit): Quick Quiz 2/4 (4 opsi) — menguji Part 2: urutan wajib Phase 1 -> Phase 2 -> Phase 3 (APPROVE) sebelum Phase 4.",
        "Naskah Pengajar: Buka jawaban B dan tegaskan fungsi Confirmation Gate APPROVE / REVISE.",
        "Transisi: Lanjut Quiz 3/4 tentang Phase 5 QA & Mobile 375px.",
    ],
    29: [
        "Tujuan Slide (1.0 menit): Quick Quiz 3/4 (4 opsi) — menguji Part 3: cara tercepat cek layar HP 375px & 0 error JS lewat DevTools F12.",
        "Naskah Pengajar: Buka jawaban B (F12 -> Device Mode 375px + Console) dan ingatkan juga aturan data dummy untuk proyek NDA.",
        "Transisi: Terakhir, Quiz 4/4 tentang setting Vercel Static Deploy.",
    ],
    30: [
        "Tujuan Slide (1.0 menit): Quick Quiz 4/4 (4 opsi) — menguji Part 4: konfigurasi wajib Vercel Static Deploy (Preset Other, Build Command kosong, index.html di root).",
        "Naskah Pengajar: Buka jawaban A! Sebut singkat bahwa 3 slide berikutnya (Glossary 16 istilah & 12 Free Tools) adalah contekan mandiri selama Hands-On.",
        "Transisi: Teori 45 menit tuntas tepat waktu! Sekarang kita langsung lompat ke 75 menit Live Hands-On 7 Phases!",
    ],
    31: [
        "Tujuan Slide (0.0 menit · Self-Study): Quick Glossary 16 Web & AI Terms yang bisa dicari dan difilter peserta kapan saja selama Hands-On.",
        "Naskah Pengajar: Slide rujukan mandiri (0 menit) — tidak perlu dibacakan di kelas; peserta dapat mencari istilah dan melompat ke slide terkait sendiri.",
        "Transisi: Lanjut ke daftar 12 Free Tools & Resources.",
    ],
    32: [
        "Tujuan Slide (0.0 menit · Self-Study): Free Tools & Resources 1/2 — Benchmark muhammadhaerul.tech (#1 ★), Google Fonts, Lucide Icons, WebAIM, Unsplash, Chrome DevTools.",
        "Naskah Pengajar: Slide rujukan mandiri (0 menit); peserta dapat mengklik tautan kapan saja selama praktik.",
        "Transisi: Lanjut daftar AI Agent & Hosting gratis di slide berikutnya.",
    ],
    33: [
        "Tujuan Slide (0.0 menit · Self-Study): Free Tools & Resources 2/2 — Vercel, GitHub Pages, Cursor, Google AI Studio, Anthropic Prompt Guide, PageSpeed Insights.",
        "Naskah Pengajar: Slide rujukan mandiri (0 menit); rekomendasikan PageSpeed Insights sebagai bonus pasca-deploy.",
        "Transisi: Saatnya paruh utama workshop — 75 menit Live Hands-On mengeksekusi 7 Phase dari awal sampai live!",
    ],
    34: [
        "Tujuan Slide (1.0 menit): Cover Live Hands-On 7-Phase End-to-End Build (72 menit praktik + 3 menit closing = 75 menit).",
        "Naskah Pengajar: Minta semua peserta membuka folder baru portfolio/ di AI Coding Agent, membuka Prompt_Playbook_Portfolio_AI.pdf dan Formulir_Data_Portofolio.md.",
        "Transisi: Kita mulai Step 1 (Phase 1): paste Interactive Design Wizard Prompt & pilih 10 dimensi A–J (10 menit).",
    ],
    35: [
        "Tujuan Slide (10.0 menit): Hands-On Step 1 (Phase 1) — Mengaktifkan Interactive Design Wizard Prompt dan menjawab pilihan desain A–J secara interaktif.",
        "Naskah Pengajar: Pastikan AI Agent tidak langsung membuat file kode, melainkan bertanya bertahap mulai dari Website Style. Rekomendasikan preset Clean Pro / Clean Minimal bila peserta ragu.",
        "Transisi: 10 dimensi desain sudah terkumpul — lanjut Step 2 (Phase 2): isi dan kirim Formulir Data Portofolio (10 menit)!",
    ],
    36: [
        "Tujuan Slide (10.0 menit): Hands-On Step 2 (Phase 2) — Mengisi Formulir Data Portofolio (A Personal, B Min. 2–3 Proyek P-A-R, C Tambahan) dan menaruh foto di assets/.",
        "Naskah Pengajar: Ingatkan peserta memakai data asli, menggunakan data dummy untuk proyek kantor yang ber-NDA, dan 0 password/API key.",
        "Transisi: Desain + data asli sudah masuk — lanjut Step 3 (Phase 3): review Design Specification & ketik APPROVE (8 menit)!",
    ],
    37: [
        "Tujuan Slide (8.0 menit): Hands-On Step 3 (Phase 3) — Memeriksa ringkasan Design Specification & 7 CSS Color Tokens lalu mengetik APPROVE (atau REVISE jika perlu ubah 1 poin).",
        "Naskah Pengajar: Minta peserta mengecek apakah warna, font, dan urutan section sesuai selera sebelum mengetik APPROVE.",
        "Transisi: APPROVE sudah diberikan — masuk Step 4 (Phase 4): AI membangun pure static website kita (14 menit)!",
    ],
    38: [
        "Tujuan Slide (14.0 menit): Hands-On Step 4 (Phase 4) — AI Agent membangun index.html, style.css, script.js, dan assets/ murni lalu preview lokal di browser.",
        "Naskah Pengajar: Cek bersama bahwa tidak ada package.json/React/npm yang dibuat AI, dan klik-ganda index.html berhasil membuka portfolio versi 1 berisi 100% data asli peserta!",
        "Transisi: Versi 1 sudah menyala — lanjut Step 5 (Phase 5): Quality Assurance, uji HP 375px & poles visual (12 menit)!",
    ],
    39: [
        "Tujuan Slide (12.0 menit): Hands-On Step 5 (Phase 5) — Quality Assurance di F12 Device Mode 375px + Console (0 error), kontras WCAG, fallback, dan revisi 1 Prompt = 1 Focus.",
        "Naskah Pengajar: Pandu peserta memakai screenshot jika ada elemen mepet di HP dan memanfaatkan 6 Debugging Prompts di Playbook halaman 2.",
        "Transisi: Website sudah lolos QA di Laptop & HP — lanjut Step 6 (Phase 6): simpan & push aman ke GitHub (9 menit)!",
    ],
    40: [
        "Tujuan Slide (9.0 menit): Hands-On Step 6 (Phase 6) — Cek git status & .gitignore (0 credentials), buat repo GitHub, commit deskriptif, dan push ke main.",
        "Naskah Pengajar: Bantu peserta yang belum setup Git CLI agar menggunakan alternatif cepat Upload Files langsung di halaman repo GitHub, pastikan index.html ada di root repo.",
        "Transisi: Kode sudah aman di GitHub — momen puncak Step 7 (Phase 7): Deploy gratis ke Vercel & 10-Point Launch Audit (8 menit)!",
    ],
    41: [
        "Tujuan Slide (8.0 menit): Hands-On Step 7 (Phase 7) — Import repo di vercel.com (Preset Other, Build Command kosong, Output root) -> Deploy -> verifikasi URL HTTPS di HP sendiri + Final Report!",
        "Naskah Pengajar: Pastikan peserta membuka link live-nya di HP (mode Incognito), mencentang 10-Point Launch Checklist, dan membagikan link live mereka di chat kelas!",
        "Transisi: Selamat untuk semua link yang sudah live! Mari tutup dengan 3 Key Takeaways Today.",
    ],
    42: [
        "Tujuan Slide (2.0 menit): Rangkuman 3 Key Takeaways Today yang merangkum seluruh 7 Phase (Phase 1–3 Wizard & APPROVE, Phase 4–5 Pure Static & QA, Phase 6–7 GitHub & Vercel Live).",
        "Naskah Pengajar: Pastikan peserta menyimpan Prompt_Playbook_Portfolio_AI.pdf & Formulir_Data_Portofolio.md untuk terus meng-update portfolionya di masa depan.",
        "Transisi: Kita masuk slide penutup dan apresiasi bersama.",
    ],
    43: [
        "Tujuan Slide (1.0 menit): Closing — Apresiasi & key quote penutup workshop 1 session (2 jam).",
        "Naskah Pengajar: Bacakan pesan penutup dengan hangat: AI writes the code in seconds, tapi cerita asli, rasa desain, dan konsistensimu merilis karya yang bikin portfoliomu berkesan. Tutup sesi dengan foto bersama & saling kunjung link live!",
        "Transisi: Selesai — seluruh peserta pulang bawa live HTTPS portfolio link dan 7-Phase Design Wizard Playbook.",
    ],
}
