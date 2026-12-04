"""Detailed 37-slide Presenter Notes (3-Part Standard) for Building Website Portfolio with AI (45m Clear Theory + 4 Bab Dividers + 75m Live Hands-On)."""

from __future__ import annotations

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: [
        'Tujuan Slide (1.0 menit): Opening workshop 2 jam Building Website Portfolio with AI (45m materi inti + 75m praktik langsung sampai link live di internet).',
        'Naskah Pengajar: Tunjuk live showcase muhammadhaerul.tech di sisi kanan sebagai contoh standar kualitas kita. Tegaskan zero coding required — cukup pahami alurnya dan arahkan AI!',
        'Transisi: Mari lihat peta perjalanan 2 jam yang ringkas dan 3 target utama hari ini.',
    ],
    2: [
        'Tujuan Slide (1.0 menit): Menjelaskan alur 120 menit secara jernih: 45 menit pertama konsep berurutan (Pembukaan + Bab 1–3 + 3 kuis singkat), lalu 75 menit penuh praktik langsung hingga link live.',
        'Naskah Pengajar: Soroti 3 tujuan di kanan: paham alur awal-akhir, bisa mengarahkan AI lewat panduan prompt bertahap, dan pulang membawa link portfolio live gratis.',
        'Transisi: Sebelum bahas teknisnya, mari mulai Pembukaan dengan 1 pertanyaan pemanasan singkat.',
    ],
    3: [
        'Tujuan Slide (1.5 menit): Warm-Up WHY (4 opsi A/B/C/D) menggali alasan utama punya website portfolio pribadi sekaligus meluruskan 3 mitos umum pemula.',
        'Naskah Pengajar: Beri waktu 20–30 detik bagi peserta memilih A/B/C/D, lalu bahas singkat kenapa A (menggantikan CV), C (harus punya banyak proyek dulu), dan D (harus coding manual) adalah mitos — sebelum membuka jawaban B!',
        'Transisi: Setelah tahu alasannya, ini gambaran besar 7 langkah (Phase 1–7) yang akan kita jalani hari ini.',
    ],
    4: [
        'Tujuan Slide (2.0 menit): Menanamkan peta mental 7 langkah praktik (Phase 1–7) yang dibagi ke 3 kelompok besar (Desain & Data, Build & Cek HP, Publish Gratis).',
        'Naskah Pengajar: Klik beberapa kartu fase di atas untuk menjelaskan cepat alurnya, lalu bandingkan 2 diagram di bawah: bahaya langsung suruh AI coding vs aturan emas Design Wizard (harus APPROVE dulu di Phase 3).',
        'Transisi: Sekarang masuk Bab 1 — bagaimana cara kerja website dan apa saja isi portfolio yang menarik HR?',
    ],
    5: [
        'Tujuan Slide (0.0 menit — Cover Pembatas Bab 1): Penanda visual masuk Bab 1 (Web Fundamental & Isi Portfolio · 13 menit).',
        'Naskah Pengajar: Perkenalkan cepat 3 sub-topik Bab 1 selama ~10 detik: HTML/CSS/JS + Demo, Arsitektur Web 4-Kotak, serta Aturan 10 Detik Pertama, 6 Seksi, & Rumus P-A-R.',
        'Transisi: Mari mulai dari 3 komponen inti setiap website!',
    ],
    6: [
        'Tujuan Slide (2.0 menit): Mengenalkan fungsi 3 komponen inti website (HTML, CSS, JavaScript) tanpa perlu menghafal sintaks kodenya, lengkap dengan contoh perintah praktis ke AI.',
        "Naskah Pengajar: Tunjuk 3 diagram UI dan kotak 'Contoh ke AI' di tiap kartu: HTML = struktur & isi teks, CSS = warna, font, & layout HP, JavaScript = reaksi saat tombol diklik. Tekankan bahwa 3 file ini saja sudah cukup tanpa software rumit!",
        'Transisi: Biar langsung kebayang bedanya HTML, CSS, dan JS, yuk langsung mainkan demo interaktif pertama!',
    ],
    7: [
        'Tujuan Slide (2.5 menit): Demo Interaktif #1 — Live Toggle HTML / CSS / JavaScript langsung setelah pengenalan 3 file.',
        'Naskah Pengajar: Klik berurutan HTML Only (polos hitam-putih), +CSS (rapi modern), lalu +JS Full — klik langsung Try Dark Mode dan Salin Email agar audiens melihat interaksi nyata!',
        'Transisi: Nah, begitu 3 file ini jadi di laptopmu, bagaimana perjalanannya sampai bisa dibuka HR di internet?',
    ],
    8: [
        'Tujuan Slide (2.5 menit): Menjelaskan Arsitektur Web Portfolio secara sederhana dalam 4 kotak besar dari kiri ke kanan (File di Laptop -> Browser -> GitHub -> Vercel Live).',
        'Naskah Pengajar: Telusuri 4 kotak dengan tenang: (1) 4 elemen di laptop, (2) langsung dibuka di Chrome/Safari otomatis rapi di Laptop & HP tanpa server rumit, (3) disimpan gratis di GitHub dibantu AI Agent, (4) otomatis online via HTTPS di Vercel!',
        'Transisi: Cara kerja teknisnya sudah jelas — sekarang sisi isinya: apa yang dilihat HR dalam 10 detik pertama?',
    ],
    9: [
        'Tujuan Slide (2.0 menit): Menjelaskan Aturan 10 Detik Pertama memakai contoh nyata Hero muhammadhaerul.tech.',
        'Naskah Pengajar: Tunjuk 4 elemen wajib di kartu kanan: peran/target karier spesifik, tagline singkat yang jelas, bukti fakta asli (tanpa mengarang angka), dan tombol CTA + link kontak 1-klik.',
        'Transisi: Di bawah layar pembuka, 6 seksi apa saja yang ideal ada dalam 1 halaman portfolio?',
    ],
    10: [
        'Tujuan Slide (2.0 menit): Demo Interaktif #2 — 6 Seksi Penting di 1 Halaman Portfolio.',
        'Naskah Pengajar: Klik dari Hero sampai Contact CTA. Sorot dua hal: kelompokkan Skills per kategori tanpa bar persentase palsu, dan fokuskan kualitas di Featured Projects.',
        'Transisi: Bagaimana cara menulis kartu proyek yang kuat — termasuk kalau proyek kantor kita rahasia (NDA)?',
    ],
    11: [
        'Tujuan Slide (2.0 menit): Mengajarkan rumus menulis proyek P -> A -> R (Problem, Action, Result) + etika data dummy untuk proyek kantor ber-NDA.',
        'Naskah Pengajar: Bandingkan mockup kartu lemah (kiri) vs kartu kuat (kanan). Tekankan callout kuning: untuk proyek kantor rahasia, gunakan data dummy/simulasi tanpa membocorkan data asli!',
        'Transisi: Bab 1 tuntas! Sekarang masuk Bab 2: bagaimana cara mengarahkan AI dengan Design Thinking & Design Wizard.',
    ],
    12: [
        'Tujuan Slide (0.0 menit — Cover Pembatas Bab 2): Penanda visual masuk Bab 2 (Arahkan AI dengan Design Wizard · 11 menit).',
        'Naskah Pengajar: Perkenalkan cepat 3 sub-topik Bab 2 (~10 detik): Arsitektur Design Thinking × Prompt, Demo Prompt Asal vs Wizard, dan Phase 1–4 berurutan.',
        'Transisi: Kenapa prompt terstruktur hasilnya jauh lebih rapi daripada prompt 1 kalimat? Ini arsitekturnya!',
    ],
    13: [
        'Tujuan Slide (2.5 menit): Menjelaskan Arsitektur Design Thinking x 4 Blok Prompt Wizard secara sederhana dan mudah dipahami.',
        'Naskah Pengajar: Tunjuk baris atas (5 langkah Design Thinking manusia: Empathize -> Define -> Align -> Prototype -> Test & Live) yang langsung diterjemahkan ke 4 blok instruksi di bawah (Peran AI, Aturan Urut, Pilihan Desain, Data Asli) agar hasil AI selalu rapi!',
        'Transisi: Seperti apa bedanya hasil prompt 1 kalimat biasa dibanding metode Wizard ini? Mari lihat di Demo #3!',
    ],
    14: [
        'Tujuan Slide (2.0 menit): Demo Interaktif #3 — Perbandingan Prompt Asal (1 kalimat) vs Interactive Design Wizard.',
        'Naskah Pengajar: Tunjukkan Mode 1 (skor 34/100, Lorem Ipsum, angka palsu, sulit deploy) lalu klik Mode 2 (skor 96/100, 100% data asli, desain disetujui, siap online).',
        'Transisi: Yuk lihat alur Phase 1 sampai Phase 4 secara berurutan — mulai dari Phase 1 memilih desain!',
    ],
    15: [
        'Tujuan Slide (2.0 menit): Memperkenalkan Phase 1 (Memilih Desain Bareng AI) yang sudah diringkas jadi 3 kelompok mudah (Gaya & Warna, Kartu & Foto, Tema & Bahasa).',
        'Naskah Pengajar: Tenangkan peserta bahwa mereka tidak perlu menghafal 10 pilihan A–J — AI Wizard akan menanyakannya santai satu per satu saat praktik! Jika bingung, cukup pakai preset benchmark di kotak biru bawah.',
        'Transisi: Setelah memilih desain di Phase 1, kita lanjut ke Phase 2 (isi data asli) dan Phase 3 (persetujuan APPROVE).',
    ],
    16: [
        'Tujuan Slide (3.0 menit): Menjelaskan Formulir Data Portofolio Phase 2 (A Personal, B Proyek, C Target) dan mendemokan tombol interaktif Phase 3 (APPROVE / REVISE / RESET).',
        'Naskah Pengajar: Jelaskan 3 bagian Formulir di kiri (0 secrets!). Lalu klik bergantian tombol REVISE, RESET, dan APPROVE di kanan agar peserta paham: REVISE cukup ubah 1 poin saja, APPROVE baru membuka tahap coding!',
        'Transisi: Begitu kita mengetik APPROVE, apa persisnya hasil yang dibuat AI di Phase 4?',
    ],
    17: [
        'Tujuan Slide (1.5 menit): Menjelaskan Phase 4 Build Static Bersih — 3 file utama + folder assets/ tanpa framework rumit.',
        'Naskah Pengajar: Tunjuk strip Dipakai vs Tidak Perlu dan isi folder portfolio/ di kanan. Ingatkan aturan nama file: huruf kecil semua tanpa spasi!',
        'Transisi: Website versi 1 sudah jadi! Sekarang masuk Bab 3 (terakhir sebelum kuis): cara perbaiki bug tanpa coding, cek HP, & publish gratis!',
    ],
    18: [
        'Tujuan Slide (0.0 menit — Cover Pembatas Bab 3): Penanda visual masuk Bab 3 (Fix Bug, Cek HP & Publish Live · 11 menit).',
        'Naskah Pengajar: Perkenalkan cepat 3 sub-topik Bab 3 (~10 detik): Revisi 1 Fokus & Cek HP 375px, Privasi/NDA/Aset Legal, serta GitHub → Vercel + 6 Poin Wajib Cek.',
        'Transisi: Mari mulai dengan cara memperbaiki bug tanpa perlu jago coding!',
    ],
    19: [
        'Tujuan Slide (3.0 menit): Demo Interaktif #4 — Aturan 1 Prompt = 1 Fokus + 4 Kasus Debugging Tanpa Coding.',
        'Naskah Pengajar: Bacakan cepat 4 langkah di strip atas (Cek Browser -> Tunjuk 1 Bagian -> Tempel Screenshot -> Kunci Bagian Bagus), lalu klik 4 kasus bug tersering di kiri dan tunjukkan contoh prompt siap salin di kanan!',
        'Transisi: Khusus mengecek tampilan HP 375px di laptop, mari coba di Demo #5!',
    ],
    20: [
        'Tujuan Slide (2.0 menit): Demo Interaktif #5 — Uji Layar HP 375px & Tab Console lewat F12 di Chrome/Edge.',
        'Naskah Pengajar: Klik Desktop -> Tablet -> HP 375px untuk menunjukkan kartu berubah jadi 1 kolom rapi. Ingatkan 3 langkah di kiri: tekan F12, cek tab Console (0 error merah), lalu pilih iPhone SE (375px)!',
        'Transisi: Sebelum folder kita di-upload ke GitHub publik, pastikan 3 aturan keamanan ini aman!',
    ],
    21: [
        'Tujuan Slide (1.5 menit): Mengingatkan 3 pilar keamanan sebelum online: Privasi (0 password/API key/NIK), NDA (pakai data dummy untuk proyek kantor), & Aset Legal (Unsplash, Lucide, Initial Avatar).',
        'Naskah Pengajar: Tunjuk 3 ilustrasi di bagian bawah kartu sebagai pengingat visual yang cepat dicerna.',
        'Transisi: Kalau sudah aman, saatnya 2 langkah terakhir agar portfoliomu online 24 jam di internet!',
    ],
    22: [
        'Tujuan Slide (2.5 menit): Menjelaskan Phase 6 (Upload ke GitHub) dan Phase 7 (Deploy Gratis di Vercel) beserta aturan anti error 404.',
        'Naskah Pengajar: Tunjuk diagram GitHub di kiri dan mockup Vercel di kanan (Framework Preset: Other, Build Command: kosong, Output Directory: ./). Tekankan kotak merah bawah: file utama wajib index.html dan nama foto wajib huruf kecil!',
        'Transisi: Begitu link live menyala, lakukan 6 pengecekan cepat ini sebelum dipasang di CV & LinkedIn.',
    ],
    23: [
        'Tujuan Slide (2.0 menit): Memaparkan 6 Poin Wajib Cek Interaktif sebelum membagikan link portfolio ke publik.',
        'Naskah Pengajar: Klik beberapa baris untuk memperlihatkan progress bar kesiapannya. Tekankan poin 5 & 6: wajib buka sendiri di HP untuk memastikan semua tombol & link berjalan mulus!',
        'Transisi: Seluruh seluruh materi teori selesai! Yuk cek pemahaman cepat lewat 3 soal kuis ringan (4 opsi) sebelum masuk 75 menit praktik!',
    ],
    24: [
        'Tujuan Slide (1.5 menit): Quick Quiz 1/3 (4 opsi) — menguji pemahaman fungsi HTML, CSS, & JavaScript.',
        'Naskah Pengajar: Ajak peserta pilih A/B/C/D lalu buka jawaban C (script.js).',
        'Transisi: Lanjut Quiz 2/3 tentang urutan Design Wizard.',
    ],
    25: [
        'Tujuan Slide (1.5 menit): Quick Quiz 2/3 (4 opsi) — menguji urutan wajib Phase 1 -> Phase 2 -> Phase 3 APPROVE sebelum Phase 4.',
        'Naskah Pengajar: Buka jawaban B dan ingatkan fungsi REVISE bila hanya ingin mengganti 1 detail seperti warna.',
        'Transisi: Terakhir, Quiz 3/3 tentang setting deploy gratis di Vercel.',
    ],
    26: [
        'Tujuan Slide (1.5 menit): Quick Quiz 3/3 (4 opsi) — menguji konfigurasi wajib Vercel Static Deploy (Preset Other, Build Command kosong, index.html di root).',
        'Naskah Pengajar: Buka jawaban A! Selamat — seluruh materi teori 45 menit selesai tepat waktu!',
        'Transisi: Saatnya masuk Bab 4 (75 menit Live Hands-On) untuk langsung membangun dan meng-online-kan website portfoliomu!',
    ],
    27: [
        'Tujuan Slide (1.0 menit): Cover Bab 4 Live Hands-On 7 Langkah (persiapan 5 tools + 7 step praktik + 3m penutup = 75 menit).',
        'Naskah Pengajar: Bangkitkan semangat peserta — dalam 75 menit ke depan kita akan membangun website portfolio asli dari nol sampai live HTTPS gratis!',
        'Transisi: Sebelum masuk Step 1, mari cek dulu 5 tools & bahan utama yang kita pakai hari ini.',
    ],
    28: [
        'Tujuan Slide (2.0 menit): Memperkenalkan 5 Tools & Tech Stack Live Hands-On beserta fungsi masing-masing.',
        'Naskah Pengajar: Pastikan 5 tools ini sudah siap di layar peserta: (1) muhammadhaerul.tech untuk referensi visual, (2) Prompt Playbook, (3) pilih 1 Aplikasi Gen AI (ChatGPT, Gemini, atau Claude), (4) akun GitHub, dan (5) akun Vercel.',
        'Transisi: Kelima tools sudah siap? Yuk langsung eksekusi Step 1 — mulai Design Wizard (10 menit)!',
    ],
    29: [
        'Tujuan Slide (10.0 menit): Hands-On Step 1 (Phase 1) — Mengaktifkan Interactive Design Wizard dan menjawab pilihan desain.',
        'Naskah Pengajar: Pastikan AI bertanya bertahap (belum menulis file kode). Sarankan preset Clean Minimal + Ocean Blue jika peserta bingung.',
        'Transisi: Pilihan desain selesai — lanjut Step 2 (Phase 2): isi & kirim Formulir Data Portofolio (10 menit)!',
    ],
    30: [
        'Tujuan Slide (10.0 menit): Hands-On Step 2 (Phase 2) — Mengisi Formulir Data Portofolio (A Personal, B Proyek P-A-R, C Target) & menyiapkan foto di assets/.',
        'Naskah Pengajar: Ingatkan 0 password/API key dan pakai data dummy untuk proyek kantor ber-NDA.',
        'Transisi: Data asli terkirim — lanjut Step 3 (Phase 3): cek ringkasan desain & ketik APPROVE (8 menit)!',
    ],
    31: [
        'Tujuan Slide (8.0 menit): Hands-On Step 3 (Phase 3) — Mengecek ringkasan warna, font, & urutan seksi dari AI lalu mengetik APPROVE atau REVISE.',
        'Naskah Pengajar: Dampingi peserta mengecek ringkasan sebelum mengetik APPROVE.',
        'Transisi: APPROVE beres — masuk Step 4 (Phase 4): AI membangun 3 file static & preview lokal (12 menit)!',
    ],
    32: [
        'Tujuan Slide (14.0 menit): Hands-On Step 4 (Phase 4) — AI Agent membangun index.html, style.css, script.js, & assets/ lalu klik-ganda index.html di browser.',
        'Naskah Pengajar: Pastikan 0 framework rumit (tanpa package.json/React) dan semua biodata asli peserta tampil bersih.',
        'Transisi: Web v1 sudah menyala — lanjut Step 5 (Phase 5): uji HP 375px & poles tampilan (12 menit)!',
    ],
    33: [
        'Tujuan Slide (12.0 menit): Hands-On Step 5 (Phase 5) — Tekan F12 cek HP 375px + Console 0 error, lalu perbaiki bug dengan screenshot & 1 Prompt = 1 Fokus.',
        'Naskah Pengajar: Arahkan peserta memakai contoh prompt perbaikan di Playbook halaman 2 bila ada kendala.',
        'Transisi: Laptop & HP sudah mulus — lanjut Step 6 (Phase 6): upload aman ke GitHub (9 menit)!',
    ],
    34: [
        'Tujuan Slide (9.0 menit): Hands-On Step 6 (Phase 6) — Membuat repo publik GitHub dan meng-upload seluruh file (via Git CLI atau drag-and-drop web GitHub).',
        'Naskah Pengajar: Pastikan index.html berada langsung di folder utama repo dan 0 file rahasia ikut ter-upload.',
        'Transisi: Kode sudah aman di GitHub — langkah terakhir Step 7 (Phase 7): Deploy gratis ke Vercel & cek 6 poin akhir (8 menit)!',
    ],
    35: [
        'Tujuan Slide (8.0 menit): Hands-On Step 7 (Phase 7) — Import repo di vercel.com (Preset Other, Build Command kosong, Output ./) -> Deploy -> cek di HP sendiri & share di chat!',
        'Naskah Pengajar: Rayakan setiap link live yang masuk di chat kelas dan minta peserta cek langsung di HP masing-masing!',
        'Transisi: Selamat semuanya! Mari tutup dengan 3 Poin Utama Hari Ini.',
    ],
    36: [
        'Tujuan Slide (2.0 menit): Rangkuman 3 Poin Utama Hari Ini (Desain & Data dulu -> 3 File Static & Cek HP -> GitHub ke Vercel Live).',
        'Naskah Pengajar: Ingatkan peserta menyimpan Playbook & Formulir agar bisa terus meng-update proyek baru kapan saja.',
        'Transisi: Masuk slide penutup dan apresiasi bersama.',
    ],
    37: [
        'Tujuan Slide (1.0 menit): Closing — Pesan penutup hangat & sesi foto bersama.',
        'Naskah Pengajar: Bacakan pesan penutup: AI menulis kode dalam hitungan detik, tapi cerita asli, rasa desain, dan konsistensimu merilis karya yang bikin portfoliomu berkesan.',
        'Transisi: Selesai — seluruh peserta pulang membawa link website portfolio live!',
    ],
}
