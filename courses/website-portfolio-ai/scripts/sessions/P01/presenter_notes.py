"""Detailed 48-slide Presenter Notes (P02 3-Part Standard) for Building Website Portfolio with AI."""

from __future__ import annotations

SLIDE_EXPLANATIONS: dict[int, list[str]] = {
    1: [
        "Tujuan Slide (1.0 menit): Membuka workshop Building Website Portfolio with AI dengan janji konkret: dalam 120 menit peserta non-IT pun pulang membawa link portfolio HTTPS aktif.",
        "Naskah Pengajar: Tunjuk tangkapan layar live muhammadhaerul.tech di sisi kanan sebagai standar kualitas kita hari ini. Tekankan bahwa peserta tidak perlu bisa coding sebelumnya — kita membawa 8 simulator interaktif dan Prompt Playbook PDF siap salin.",
        "Transisi: Mari lihat peta perjalanan 120 menit dan 3 kemampuan inti yang akan kita kuasai hari ini.",
    ],
    2: [
        "Tujuan Slide (2.0 menit): Menjelaskan struktur workshop 120 menit — paruh pertama (60 menit) konsep visual + simulator + kuis, paruh kedua (60 menit) praktik langsung membangun dan mempublikasikan portfolio.",
        "Naskah Pengajar: Soroti 3 kartu tujuan di sisi kanan: pahami 3 lapisan web + 6 seksi portfolio, kuasai Formula Prompt R-C-S-D-C + iterasi HP, lalu deploy gratis dengan Checklist 10 Poin.",
        "Transisi: Sebelum menyentuh alat AI apa pun, mari luruskan dulu cara pandang paling penting di era AI.",
    ],
    3: [
        "Tujuan Slide (2.0 menit): Mengubah rasa takut terhadap coding menjadi percaya diri sebagai Creative Director yang mengarahkan AI.",
        "Naskah Pengajar: Bandingkan CV PDF statis (terbatas kertas & teks) vs Website Portfolio Live (etalase karya 24 jam). Jelaskan pembagian peran: manusia menyiapkan cerita asli & cek kualitas, AI menuliskan file kode dalam detik.",
        "Transisi: Mari pemanasan singkat dengan satu pertanyaan pemantik sebelum masuk Bab 1.",
    ],
    4: [
        "Tujuan Slide (1.0 menit): Menguji intuisi peserta soal prinsip Content First sebelum mulai prompting.",
        "Naskah Pengajar: Minta peserta menebak A, B, atau C. Setelah dibuka, tegaskan bahwa kesalahan terbesar pemula adalah langsung minta AI mendesain tanpa membawa bahan diri sehingga hasilnya penuh teks Lorem Ipsum dan proyek fiktif.",
        "Transisi: Sekarang kita masuk Bab 1 untuk mengenal 3 bahan dasar website dan 6 seksi pemikat perekrut.",
    ],
    5: [
        "Tujuan Slide (0.5 menit): Pembatas visual Bab 1 — Fondasi Website & Anatomi Portfolio (total 11.5 menit).",
        "Naskah Pengajar: Sampaikan bahwa di Bab 1 kita belajar kosakata secukupnya agar instruksi kita ke AI tajam dan tepat sasaran.",
        "Transisi: Mari mulai dari 3 bahan pembentuk setiap website di internet.",
    ],
    6: [
        "Tujuan Slide (1.5 menit): Memperkenalkan HTML, CSS, dan JavaScript lewat analogi rumah tanpa jargon teknis berat.",
        "Naskah Pengajar: Jelaskan: HTML = kerangka & isi teks, CSS = cat warna & tata letak, JavaScript = sakelar klik yang membuat tombol bereaksi. Tekankan alasan memilih HTML/CSS/JS murni: ringan, bisa klik-ganda langsung, dan gratis di-deploy.",
        "Transisi: Supaya tidak hanya membayangkan, mari lihat sendiri perubahannya di Simulator #1.",
    ],
    7: [
        "Tujuan Slide (2.5 menit): Demo interaktif Simulator #1 Sakelar Live HTML / CSS / JavaScript.",
        "Naskah Pengajar: Klik berurutan HTML Saja (tunjukkan tampilan hitam-putih polos), lalu +CSS (langsung berubah kartu modern), lalu +JS Lengkap — klik tombol Coba Dark Mode dan Salin Email secara live di layar!",
        "Transisi: Setelah tahu cara kerja 3 lapisan web, sekarang kita bahas isi halaman yang membuat perekrut berhenti membaca.",
    ],
    8: [
        "Tujuan Slide (1.5 menit): Menjelaskan Aturan 6 Detik Pertama (Above the Fold) pada bagian Hero Section.",
        "Naskah Pengajar: Bedah langsung tangkapan layar Hero muhammadhaerul.tech: peran spesifik (AI Full-Stack Specialist), 1 kalimat nilai jual tajam, tombol View my work + ikon sosial, dan baris metrik angka nyata. Lalu ajarkan cara peserta pemula meniru pola tersebut di kartu kanan.",
        "Transisi: Lalu seksi apa saja yang sebaiknya ada di bawah Hero? Mari bedah 6 seksi di Simulator #2.",
    ],
    9: [
        "Tujuan Slide (2.5 menit): Demo Simulator #2 Bedah 6 Seksi Portfolio Ideal pada wireframe klik-langsung.",
        "Naskah Pengajar: Klik satu per satu dari Hero sampai Kontak (atau tekan Play Tur). Tekankan dua hal penting: hindari progress bar persen di Skills, dan fokuskan kualitas di Seksi 4 (Proyek Pilihan).",
        "Transisi: Bagaimana cara menulis deskripsi proyek kuliah atau organisasi agar terdengar profesional?",
    ],
    10: [
        "Tujuan Slide (2.0 menit): Mengajarkan rumus copywriting proyek P -> A -> R (Problem, Action, Result).",
        "Naskah Pengajar: Bandingkan kartu merah (terlalu singkat) vs kartu hijau (P-A-R konkret). Tekankan bahwa tugas kuliah, kepanitiaan kampus, desain, maupun proyek UMKM semuanya bisa ditulis dengan rumus ini.",
        "Transisi: Mari kunci pemahaman Bab 1 dengan Tanya-Jawab #2.",
    ],
    11: [
        "Tujuan Slide (1.0 menit): Cek pemahaman peserta membedakan kapan harus meminta AI memperbaiki HTML, CSS, atau JavaScript.",
        "Naskah Pengajar: Ajak peserta memilih A/B/C lalu buka jawaban: warna gelap dan jarak tombol di HP adalah urusan CSS (style.css). Menyebut istilah ini membuat AI merevisi tepat sasaran.",
        "Transisi: Masuk Bab 2 — inti kekuatan workshop ini: seni menulis prompt website dengan Formula R-C-S-D-C!",
    ],
    12: [
        "Tujuan Slide (0.5 menit): Pembatas visual Bab 2 — Formula Prompt R-C-S-D-C (total 13 menit).",
        "Naskah Pengajar: Sampaikan bahwa perbedaan antara website AI yang pasaran dan website yang terlihat seperti buatan studio profesional terletak pada cara memberi instruksi.",
        "Transisi: Mari lihat dulu 3 jebakan yang membuat website buatan AI sering terlihat generik.",
    ],
    13: [
        "Tujuan Slide (1.5 menit): Mendiagnosis 3 kesalahan prompting pemula: prompt 1 kalimat, tanpa data asli, dan tanpa batasan teknis.",
        "Naskah Pengajar: Sorot Kesalahan #3 yang paling sering mengejutkan non-IT: tanpa batasan, AI sering memasang React/Next.js yang tidak bisa dibuka langsung dengan klik-ganda browser.",
        "Transisi: Untuk mengatasi ketiganya sekaligus, gunakan Formula Prompt Master 5 bagian di slide berikutnya.",
    ],
    14: [
        "Tujuan Slide (2.0 menit): Memperkenalkan Formula Prompt Master R-C-S-D-C (Role, Context, Structure, Design, Constraints).",
        "Naskah Pengajar: Jelaskan singkat fungsi tiap kartu dari kiri ke kanan. Sampaikan peserta tidak perlu menghafalnya — template siap pakai sudah tersedia di Prompt Playbook PDF.",
        "Transisi: Mari buktikan langsung bedanya prompt 1 kalimat vs R-C-S-D-C di Simulator #3.",
    ],
    15: [
        "Tujuan Slide (2.5 menit): Demo Simulator #3 Lab Prompt Lemah vs Prompt R-C-S-D-C.",
        "Naskah Pengajar: Klik Mode 1 (Output Lemah — skor 34/100, John Doe, Lorem Ipsum, gambar 404) lalu pindah ke Mode 2 (Output R-C-S-D-C — skor 94/100, konten asli & siap HP). Soroti lonjakan 4 KPI di bawah.",
        "Transisi: Sekarang mari rakit sendiri prompt khusus sesuai jurusan atau bidangmu di Simulator #4!",
    ],
    16: [
        "Tujuan Slide (3.0 menit): Demo interaktif Simulator #4 Interactive Prompt Builder siap salin.",
        "Naskah Pengajar: Tanyakan bidang salah satu peserta, tunjukkan preset Clean Pro ★ (terinspirasi standar muhammadhaerul.tech: #F8F9FA, Sora + Inter, kartu bertopi warna), lalu klik Salin Prompt untuk memperlihatkan teks lengkap siap tempel.",
        "Transisi: Ke mana prompt yang sudah kita salin itu ditempel? Mari bandingkan AI Coding Agent vs chat biasa.",
    ],
    17: [
        "Tujuan Slide (2.5 menit): Menjelaskan keunggulan AI Coding Agent (Antigravity / Cursor / Claude / Gemini) serta struktur folder standar 4 bagian.",
        "Naskah Pengajar: Tunjukkan pohon folder di kanan: index.html wajib tepat nama itu, style.css, script.js, dan folder assets/ berisi foto huruf kecil tanpa spasi. Jelaskan kenapa AI Agent jauh lebih aman daripada copy-paste manual.",
        "Transisi: Cek pemahaman Bab 2 lewat Tanya-Jawab #3.",
    ],
    18: [
        "Tujuan Slide (1.0 menit): Menguji pemahaman peserta mengenai fungsi blok Constraints dalam R-C-S-D-C.",
        "Naskah Pengajar: Ajak peserta memilih A/B/C lalu buka kunci: Constraints adalah pagar pengaman pemula agar kode tetap murni HTML/CSS/JS, responsif 375px, dan bebas Lorem Ipsum.",
        "Transisi: Setelah versi 1 jadi, bagaimana cara memolesnya seperti desainer profesional tanpa menulis kode? Masuk Bab 3!",
    ],
    19: [
        "Tujuan Slide (0.5 menit): Pembatas visual Bab 3 — Iterasi, Responsif & Debugging AI (total 13 menit).",
        "Naskah Pengajar: Tekankan realita industri: hasil pertama AI biasanya 80% bagus; 20% terakhir yang membuat tampilannya berkelas datang dari 3 sampai 5 putaran revisi presisi.",
        "Transisi: Berikut aturan emas saat meminta revisi kepada AI.",
    ],
    20: [
        "Tujuan Slide (2.0 menit): Mengajarkan Pola Kerja Iteratif 4 langkah (1 Prompt = 1 Fokus Perbaikan).",
        "Naskah Pengajar: Sorot Langkah 3 & 4 yang sangat ampuh: lampirkan screenshot bagian yang bermasalah ke AI, dan selalu tutup dengan kalimat pengunci agar AI tidak mengubah bagian yang sudah rapi.",
        "Transisi: Mari praktikkan pada 4 bug paling sering ditemui pemula di Simulator #5.",
    ],
    21: [
        "Tujuan Slide (3.0 menit): Demo Simulator #5 Lab Debugging Tanpa Coding untuk 4 kasus nyata.",
        "Naskah Pengajar: Klik keempat kasus (HP nabrak, foto gepeng/404, teks pudar, tambah Dark Mode & Salin Email). Tunjukkan kotak Before vs After serta tombol Salin Prompt Perbaikan Presisi.",
        "Transisi: Khusus kasus nomor 1 soal tampilan HP, mari lihat cara kerja Responsive Design di Simulator #6.",
    ],
    22: [
        "Tujuan Slide (2.5 menit): Demo Simulator #6 Uji Responsif Desktop (1280px), Tablet (768px), dan HP (375px).",
        "Naskah Pengajar: Klik ketiga tombol ukuran layar secara berurutan sambil menunjuk bagaimana grid 3 kolom berubah menjadi 2 kolom lalu 1 kolom. Ingatkan pintasan F12 -> ikon HP/Tablet di Chrome/Edge.",
        "Transisi: Jika tata letak HP sudah aman, 5 sentuhan kecil berikut langsung menaikkan kesan profesional portfoliomu.",
    ],
    23: [
        "Tujuan Slide (2.0 menit): Menyampaikan 5 micro-polish visual: whitespace lega, maksimal 2 font, aturan warna 60-30-10, object-fit: cover, serta title tab & favicon.",
        "Naskah Pengajar: Jelaskan bahwa desain terlihat mahal bukan karena ramai efek, melainkan karena rapi, konsisten, dan lega saat dibaca. Detail <title> dan Open Graph membuat link cantik saat dikirim ke WhatsApp/LinkedIn.",
        "Transisi: Sebelum mempublikasikan website ke internet, ada 3 aturan etika dan privasi yang wajib dipatuhi.",
    ],
    24: [
        "Tujuan Slide (2.0 menit): Membahas keamanan privasi data diri, kejujuran karya (bebas karangan AI), dan hak cipta aset gambar.",
        "Naskah Pengajar: Tekankan bahaya memajang alamat rumah lengkap, NIK/KTM, atau nomor WhatsApp pribadi di web publik. Ingatkan juga untuk menghapus testimoni/angka palsu yang sering dibuat AI otomatis.",
        "Transisi: Kunci pemahaman Bab 3 lewat Tanya-Jawab #4.",
    ],
    25: [
        "Tujuan Slide (1.0 menit): Cek pemahaman strategi revisi saat website sudah 90% bagus namun ada 1 kendala di tampilan HP.",
        "Naskah Pengajar: Tegaskan jawaban B: jangan hapus dari nol — minta perbaikan spesifik hanya pada CSS grid di bawah 768px sambil mengunci seksi lainnya.",
        "Transisi: Masuk Bab 4 — langkah paling seru: mempublikasikan website kita gratis ke internet dengan HTTPS!",
    ],
    26: [
        "Tujuan Slide (0.5 menit): Pembatas visual Bab 4 — Publish Gratis ke Internet (total 9 menit).",
        "Naskah Pengajar: Sampaikan bahwa dalam beberapa menit peserta akan melihat betapa mudahnya mengubah folder lokal menjadi URL publik gratis 24 jam.",
        "Transisi: Mari kenali 3 istilah penting hosting, domain, dan HTTPS dalam 1 menit.",
    ],
    27: [
        "Tujuan Slide (1.5 menit): Menjelaskan Hosting (server 24 jam), Domain (alamat link), dan HTTPS (gembok keamanan otomatis gratis).",
        "Naskah Pengajar: Tekankan bahwa Vercel dan GitHub Pages gratis permanen untuk website statis HTML/CSS/JS serta otomatis memberikan SSL HTTPS sehingga aman dibuka HR.",
        "Transisi: Mari simulasikan alur deploy 4 langkah dan jebakan paling sering terjadi di Simulator #7.",
    ],
    28: [
        "Tujuan Slide (2.5 menit): Demo Simulator #7 Alur Deploy Gratis Lokal -> Vercel / GitHub Pages.",
        "Naskah Pengajar: Tekan Play Deploy untuk menelusuri 4 tahap dari cek index.html hingga HTTPS Live. Beri penekanan khusus pada kotak peringatan merah: perbedaan huruf besar-kecil nama file antara Windows dan server Linux!",
        "Transisi: Setelah link online menyala, apa saja yang harus dicek sebelum dipasang di CV dan LinkedIn?",
    ],
    29: [
        "Tujuan Slide (2.0 menit): Memaparkan Checklist 10 Poin Quality Control (5 poin konten & kesan pertama, 5 poin visual & teknis).",
        "Naskah Pengajar: Tunjukkan bahwa file Checklist_Portfolio_10_Poin.md sudah tersedia untuk dicentang peserta pada langkah terakhir Hands-On nanti.",
        "Transisi: Sebelum masuk kuis dan praktik, mari rangkai seluruh perjalanan dari nol sampai online dalam Ultimate Simulator!",
    ],
    30: [
        "Tujuan Slide (2.5 menit): Demo Ultimate Simulator End-to-End Portfolio AI Studio (5 tahap: Brief -> R-C-S-D-C -> AI Agent -> Polish HP -> HTTPS Live).",
        "Naskah Pengajar: Tekan Play 5 Tahap agar peserta melihat gambaran besar yang menyambungkan Bab 1 sampai Bab 4 secara utuh sebelum langsung praktik.",
        "Transisi: Kita istirahat sejenak dari teori dengan Kuis 5 soal cepat dan Kamus Istilah sebelum masuk sesi Hands-On!",
    ],
    31: [
        "Tujuan Slide (0.5 menit): Cover blok Evaluasi & Referensi (7.5 menit total sebelum 57 menit praktik live).",
        "Naskah Pengajar: Ajak peserta bersiap menjawab 5 kuis singkat secara interaktif sebagai pemanasan sebelum membuka AI Coding Agent.",
        "Transisi: Mari mulai Kuis 1 dari 5.",
    ],
    32: [
        "Tujuan Slide (1.0 menit): Kuis 1/5 — Menguji pemahaman peran JavaScript untuk tombol Salin Email.",
        "Naskah Pengajar: Minta peserta memilih opsi lalu buka penjelasan: HTML membuat tombol, CSS mempercantik, JavaScript menjalankan aksi klik.",
        "Transisi: Lanjut Kuis 2/5 tentang penulisan kartu proyek.",
    ],
    33: [
        "Tujuan Slide (1.0 menit): Kuis 2/5 — Menguji pemahaman rumus Problem -> Action -> Result (P-A-R).",
        "Naskah Pengajar: Tekankan bahwa 3 kalimat P-A-R jauh lebih kuat daripada sekadar judul singkat atau makalah panjang.",
        "Transisi: Lanjut Kuis 3/5 mengenai Formula Prompt Master.",
    ],
    34: [
        "Tujuan Slide (1.0 menit): Kuis 3/5 — Menguji ingatan kepanjangan R-C-S-D-C.",
        "Naskah Pengajar: Konfirmasi jawaban A (Role, Context, Structure, Design, Constraints) yang akan langsung dipakai di Langkah 2 Hands-On.",
        "Transisi: Lanjut Kuis 4/5 tentang uji tampilan HP.",
    ],
    35: [
        "Tujuan Slide (1.0 menit): Kuis 4/5 — Menguji cara cepat mengecek layar HP 375px di browser laptop.",
        "Naskah Pengajar: Ingatkan pintasan F12 / Inspect -> Device Mode agar peserta terbiasa mengecek tampilan mobile sebelum deploy.",
        "Transisi: Terakhir, Kuis 5/5 tentang syarat wajib deploy bebas 404.",
    ],
    36: [
        "Tujuan Slide (1.0 menit): Kuis 5/5 — Menguji alasan nama file index.html dan path gambar relatif assets/foto.jpg.",
        "Naskah Pengajar: Pastikan semua peserta mengerti kenapa drive C: laptop lokal tidak terbaca oleh server internet.",
        "Transisi: Berikut Kamus 16 Istilah interaktif sebagai pegangan cepat selama praktik.",
    ],
    37: [
        "Tujuan Slide (2.0 menit): Memperkenalkan Kamus 16 Istilah Web & AI yang bisa dicari dan difilter per bab.",
        "Naskah Pengajar: Demo singkat mengetik kata kunci (mis. 'responsive' atau 'https') di kotak cari dan tombol lompat slide jika peserta lupa suatu istilah saat praktik.",
        "Transisi: Dua slide berikutnya memuat 12 tools & referensi gratis — kita simpan sebagai rujukan lalu langsung masuk Hands-On!",
    ],
    38: [
        "Tujuan Slide (0.0 menit): Referensi & Tools Gratis 1/2 — Fondasi Web & Desain (MDN, Google Fonts, Lucide Icons, WebAIM, Unsplash, Chrome DevTools).",
        "Naskah Pengajar: Slide rujukan mandiri (0 menit); peserta dapat mengklik tautan langsung dari dek HTML atau PDF saat membutuhkan font, ikon, atau foto gratis.",
        "Transisi: Slide berikutnya berisi daftar platform AI Coding Agent dan hosting gratis.",
    ],
    39: [
        "Tujuan Slide (0.0 menit): Referensi & Tools Gratis 2/2 — AI Coding & Deploy (Vercel, GitHub Pages, Cursor, Google AI Studio, Anthropic Prompt Guide, PageSpeed Insights).",
        "Naskah Pengajar: Slide rujukan mandiri (0 menit); tunjukkan PageSpeed Insights (#12) sebagai bonus cek skor setelah website online.",
        "Transisi: Saatnya paruh kedua workshop — 57 menit Hands-On Live membangun portfoliomu sendiri!",
    ],
    40: [
        "Tujuan Slide (1.0 menit): Cover Hands-On Live 6 Langkah menuju link HTTPS aktif.",
        "Naskah Pengajar: Minta seluruh peserta membuka Prompt_Playbook_Portfolio_AI.pdf, membuat folder baru portfolio-ku/ di laptop, dan membuka AI Coding Agent pilihan masing-masing.",
        "Transisi: Kita mulai Langkah 1: menyusun Brief Diri 6 Baris.",
    ],
    41: [
        "Tujuan Slide (7.0 menit): Hands-On Langkah 1 — Menyusun Brief Diri 6 Baris & menyiapkan 1 foto asli di assets/foto.jpg.",
        "Naskah Pengajar: Pantau peserta mengisi nama, peran, bio singkat, 5 skill, 2–3 proyek P-A-R, dan kontak. Bantu peserta yang masih ragu merumuskan proyek kuliah/organisasi mereka.",
        "Transisi: Brief asli sudah di tangan — sekarang kita panggil AI untuk melahirkan versi 1 di Langkah 2!",
    ],
    42: [
        "Tujuan Slide (11.0 menit): Hands-On Langkah 2 — Generate Portfolio v1 dengan Prompt Master R-C-S-D-C.",
        "Naskah Pengajar: Pandu peserta menyalin Prompt Master dari Playbook (atau Slide 16), menempel Brief Langkah 1, dan mengirimkannya ke AI Coding Agent hingga index.html, style.css, dan script.js terbentuk lalu terbuka di browser.",
        "Transisi: Versi 1 sudah menyala! Mari poles foto, jarak, dan konten aslinya di Langkah 3.",
    ],
    43: [
        "Tujuan Slide (10.0 menit): Hands-On Langkah 3 — Poles Visual, Foto & 3 Kartu Proyek (1 Prompt = 1 Fokus).",
        "Naskah Pengajar: Pastikan foto profil peserta tampil proporsional (object-fit: cover), nol teks Lorem Ipsum tersisa, dan peserta merasakan sendiri cepatnya revisi memakai screenshot.",
        "Transisi: Tampilan desktop sudah bersih — sekarang kita uji di ukuran HP 375px & tambahkan 1 fitur JS!",
    ],
    44: [
        "Tujuan Slide (10.0 menit): Hands-On Langkah 4 — Uji Responsif HP 375px (F12) & Tambah 1 Fitur Interaktif JS.",
        "Naskah Pengajar: Minta semua peserta menekan F12 -> Device Mode 375px untuk memastikan nol horizontal scroll, lalu tambahkan minimal 1 fitur JS (Salin Email atau Dark Mode).",
        "Transisi: Website sudah rapi di Laptop dan HP — saatnya momen puncak: Deploy Gratis ke internet di Langkah 5!",
    ],
    45: [
        "Tujuan Slide (11.0 menit): Hands-On Langkah 5 — Deploy Gratis ke Vercel atau GitHub Pages (HTTPS Live).",
        "Naskah Pengajar: Cek cepat checklist 30 detik (nama file index.html & path huruf kecil). Pandu peserta mengunggah folder ke GitHub lalu Import & Deploy di Vercel (atau aktifkan GitHub Pages) hingga URL https:// aktif!",
        "Transisi: Link publik sudah hidup! Mari audit dengan Checklist 10 Poin dan buka langsung di HP masing-masing di Langkah 6.",
    ],
    46: [
        "Tujuan Slide (7.0 menit): Hands-On Langkah 6 — Audit Checklist 10 Poin & Share Link Portfolio.",
        "Naskah Pengajar: Minta peserta mengirim link ke HP sendiri untuk mengecek preview dan tampilan mobile, mencentang Checklist_Portfolio_10_Poin.md, lalu berbagi link di grup kelas!",
        "Transisi: Selamat untuk semua link yang sudah live! Mari tutup dengan rangkuman 3 poin utama hari ini.",
    ],
    47: [
        "Tujuan Slide (2.0 menit): Rangkuman 3 Poin Utama Hari Ini (Content First & 3 Lapisan Web, R-C-S-D-C + Revisi 1 Fokus, Publish Gratis HTTPS).",
        "Naskah Pengajar: Review cepat ketiga pilar sambil mengingatkan peserta menyimpan Prompt_Playbook_Portfolio_AI.pdf agar bisa terus memperbarui portfolionya di masa depan.",
        "Transisi: Kita masuk ke slide penutup dan apresiasi bersama.",
    ],
    48: [
        "Tujuan Slide (1.0 menit): Closing — Apresiasi & pesan kunci penutup workshop.",
        "Naskah Pengajar: Bacakan pesan penutup dengan hangat: AI menulis kodenya dalam detik, namun cerita asli, rasa desain, dan keberanian mempublikasikan karya adalah milik peserta. Tutup sesi dengan foto bersama & saling kunjung link portfolio!",
        "Transisi: Selesai — seluruh peserta pulang membawa link portfolio HTTPS live dan Prompt Playbook PDF.",
    ],
}
