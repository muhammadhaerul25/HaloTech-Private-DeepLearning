# Prompt Playbook — Building Website Portfolio with AI

Disusun oleh **Muhammad Haerul** (HaloTech Learning Hub) · Panduan siap salin untuk membangun, memoles, menguji responsif, dan mempublikasikan website portfolio profesional memakai AI Coding Agent (**Antigravity / Cursor / Claude / Gemini**).

> **Standar & Referensi Portfolio Live:** https://www.muhammadhaerul.tech/  
> Pelajari pola *Clean Pro*: latar `#F8F9FA`, tipografi `Sora + Inter`, Hero 6 detik + metrik kredibilitas, kartu Skills bertopi warna + filter kategori (tanpa `%` bar), Dark Mode, serta SEO Open Graph lengkap.

---

## 1. Template Brief Diri (Isi 6 Baris Sebelum Prompting!)

```text
1. Nama Lengkap   : [Nama Kamu]
2. Peran / Bidang : [Mis. Mahasiswa Sistem Informasi / Fresh Grad UI/UX / Digital Marketing]
3. Nilai Jual     : [1 kalimat: masalah apa yang bisa kamu bantu selesaikan?]
4. 3 Proyek Utama :
   - Proyek 1: [Judul] | Masalah: [...] | Aksi: [...] | Hasil: [...]
   - Proyek 2: [Judul] | Masalah: [...] | Aksi: [...] | Hasil: [...]
   - Proyek 3: [Judul] | Masalah: [...] | Aksi: [...] | Hasil: [...]
5. 5 Skill Inti   : [Skill 1, Skill 2, Skill 3, Skill 4, Skill 5]
6. Kontak         : [Email profesional, URL LinkedIn, URL GitHub/Behance/IG Kerja]
```

---

## 2. Prompt Master Formula R-C-S-D-C (Generate Versi Pertama)

```text
[ROLE]
Bertindaklah sebagai Senior UI/UX Designer sekaligus Frontend Web Developer.

[CONTEXT]
Buatkan website portfolio pribadi untuk saya:
- Nama: [Nama Kamu]
- Peran: [Peran Kamu]
- Ringkasan 1 kalimat: [Nilai jual kamu]
- Target audiens: HR perusahaan & klien potensial yang melihat halaman ini selama 6 detik pertama.

[STRUCTURE]
Susun 1 halaman modern dengan 6 seksi berurutan:
1. Navbar sticky + tombol kontak cepat
2. Hero Section: nama, peran jelas, kalimat nilai jual, 2 tombol CTA ("Lihat Proyek" & "Hubungi Saya"), dan foto profil di `assets/foto.jpg`
3. Tentang Saya singkat (maksimal 3 kalimat)
4. Daftar Skill dikelompokkan rapi (tag/badge)
5. 3 Kartu Proyek unggulan memakai format Masalah -> Tindakan -> Hasil (gunakan data proyek asli saya berikut: [tempel 3 proyekmu])
6. Seksi Kontak profesional + Footer ringkas

[DESIGN]
- Gaya visual: Clean Pro modern (terinspirasi standar `muhammadhaerul.tech`) — whitespace lega, sudut kartu membulat (14px), bayangan lembut, kartu bertopi garis warna aksen.
- Palet warna: Latar `#F8F9FA`, permukaan kartu `#FFFFFF`, teks gelap `#202124`, aksen utama `#1A73E8` (plus variasi `#34A853`, `#EA4335`, `#FBBC04` secara terkendali), tombol CTA pill gelap `#202124`.
- Font: Google Fonts `Sora` atau `Poppins` (judul) dan `Inter` (isi).

[CONSTRAINTS]
- Gunakan HTML, CSS, dan JavaScript murni saja (`index.html`, `style.css`, `script.js`) tanpa framework berat agar bisa langsung dibuka di browser dan di-deploy gratis ke Vercel / GitHub Pages.
- 100% responsif untuk layar HP (375px), tablet, dan desktop tanpa horizontal scroll.
- Dilarang memakai teks dummy "Lorem Ipsum" atau mengarang proyek palsu.
- Gunakan path gambar relatif (`assets/foto.jpg`) dengan `object-fit: cover`.
```

---

## 3. Variasi Gaya Desain (Tempel Menggantikan Bagian `[DESIGN]`)

- **Gaya A — Modern Dark Tech (Cocok IT / Data / Developer):**
  `Latar gelap #0F172A, kartu #1E293B, teks #F8FAFC, aksen cyan #38BDF8 & hijau #34D399, font Space Grotesk + Inter.`
- **Gaya B — Warm Editorial (Cocok Penulis / Bisnis / Marketing / Umum):**
  `Latar krem hangat #FAF7F2, kartu putih #FFFFFF, teks arang #1F2937, aksen terakota #C2410C, font Playfair Display + Plus Jakarta Sans.`
- **Gaya C — Fresh Academic (Cocok Mahasiswa / Beasiswa / Peneliti):**
  `Latar putih #FFFFFF, aksen biru navy #1E3A8A & emas lembut #D97706, tata letak super terstruktur menonjolkan publikasi & organisasi.`

---

## 4. 6 Prompt Iterasi & Debugging Tanpa Coding (1 Prompt = 1 Fokus!)

1. **Perbaiki Layout HP Berantakan:**
   `Pada lebar layar HP (375px), bagian Hero dan kartu proyek masih terlalu mepet / ada scroll ke samping. Perbaiki CSS media query agar di bawah 768px semua grid menjadi 1 kolom rapi dengan padding kiri-kanan 20px dan 0 horizontal overflow.`
2. **Foto Profil Tidak Muncul atau Gepeng:**
   `Foto profil di Hero belum tampil proporsional. Pastikan tag <img> memakai path relatif "assets/foto.jpg", ukuran 220x220px bulat/membulat, serta CSS object-fit: cover dan object-position: top agar wajah tidak terpotong.`
3. **Tingkatkan Kontras & Keterbacaan:**
   `Warna teks sekunder di beberapa kartu terasa terlalu pudar. Gelapkan warna teks isi minimal #3C4043 pada latar terang agar memenuhi rasio kontras aksesibel (WCAG AA) dan nyaman dibaca di layar HP.`
4. **Tambah Fitur Tombol "Salin Email" Interaktif:**
   `Tambahkan tombol "Salin Email" di seksi Kontak menggunakan JavaScript navigator.clipboard.writeText. Saat diklik, teks tombol berubah menjadi "Email Disalin!" selama 2 detik.`
5. **Tambah Fitur Dark Mode Switcher:**
   `Tambahkan tombol ganti tema Terang/Gelap di pojok kanan navbar memakai CSS variables dan simpan pilihan pengguna di localStorage agar tidak ter-reset saat halaman di-refresh.`
6. **Rapikan SEO, Judul Tab & Preview Link (Open Graph):**
   `Tambahkan tag <title>, <meta name="description">, favicon SVG sederhana, serta Open Graph tags (og:title, og:description) di dalam <head> index.html agar tautan terlihat profesional saat dibagikan di WhatsApp dan LinkedIn.`
