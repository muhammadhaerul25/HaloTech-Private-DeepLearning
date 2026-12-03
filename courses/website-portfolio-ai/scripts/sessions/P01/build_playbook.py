"""Generate Prompt_Playbook_Portfolio_AI (.md & printable A4 .pdf) and Checklist_Portfolio_10_Poin.md."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.exporter import find_browser_bin  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P01", course="website-portfolio-ai")
MAT_DIR = SESSION.material_dir

PLAYBOOK_MD = """# Prompt Playbook — Building Website Portfolio with AI

Curated by **Muhammad Haerul** (HaloTech Learning Hub) · Ready-to-copy guide untuk build, polish, mobile-check, dan free deploy website portfolio profesional pakai AI Coding Agent (**Antigravity / Cursor / Claude / Gemini**).

> **Live Portfolio Benchmark:** https://www.muhammadhaerul.tech/  
> Pelajari pola *Clean Pro*: latar `#F8F9FA`, tipografi `Sora + Inter`, 6-second Hero + real metrics, color-capped Skills cards + category filter (tanpa `%` bar), Dark Mode, serta Open Graph SEO lengkap.

---

## 1. Personal Brief Template (Isi 6 Baris Sebelum Prompting!)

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

## 2. Master Prompt Framework: R-C-S-D-C (Generate Portfolio v1)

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

## 3. Design Style Presets (Tempel Menggantikan Bagian `[DESIGN]`)

- **Gaya A — Modern Dark Tech (Cocok IT / Data / Developer):**
  `Latar gelap #0F172A, kartu #1E293B, teks #F8FAFC, aksen cyan #38BDF8 & hijau #34D399, font Space Grotesk + Inter.`
- **Gaya B — Warm Editorial (Cocok Penulis / Bisnis / Marketing / Umum):**
  `Latar krem hangat #FAF7F2, kartu putih #FFFFFF, teks arang #1F2937, aksen terakota #C2410C, font Playfair Display + Plus Jakarta Sans.`
- **Gaya C — Fresh Academic (Cocok Mahasiswa / Beasiswa / Peneliti):**
  `Latar putih #FFFFFF, aksen biru navy #1E3A8A & emas lembut #D97706, tata letak super terstruktur menonjolkan publikasi & organisasi.`

---

## 4. 6 Zero-Coding Iteration & Debugging Prompts (1 Prompt = 1 Focus!)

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
"""

CHECKLIST_MD = """# 10-Point Launch Checklist — Before Sharing Your Portfolio Link

Pakai daftar ini buat quick audit portfolio website kamu sebelum ditaruh di **CV, LinkedIn, atau Bio**:

- [ ] **1. Link HTTPS Aktif:** URL `https://...vercel.app` atau `https://...github.io` terbuka normal di mode *Incognito* tanpa error 404.
- [ ] **2. Aturan 6 Detik Terpenuhi:** Begitu halaman terbuka (*Above the Fold*), nama, peran spesifik, 1 kalimat nilai jual, dan tombol CTA langsung terlihat tanpa perlu scroll.
- [ ] **3. Nol Teks Palsu:** Tidak ada *Lorem Ipsum*, nama contoh, atau proyek fiktif hasil karangan AI yang tertinggal.
- [ ] **4. Semua Gambar Tampil Tajam:** Foto profil dan gambar proyek memakai path relatif (`assets/...`), nama file persis huruf besar-kecilnya, dan tidak gepeng (`object-fit: cover`).
- [ ] **5. Responsif di HP Sendiri:** Dibuka langsung di layar HP — teks terbaca nyaman, menu tidak bertumpuk, dan **0 scroll ke samping**.
- [ ] **6. Proyek Memakai Format P-A-R:** Minimal 2–3 proyek menjelaskan *Masalah → Tindakan → Hasil nyata* (bukan cuma judul proyek).
- [ ] **7. Semua Tautan & Tombol Berfungsi:** Klik satu per satu tombol proyek, LinkedIn, GitHub, dan tombol kontak/salin email.
- [ ] **8. Kontras & Tipografi Rapi:** Teks terbaca jelas baik di mode terang maupun gelap, maksimal 2 jenis font, jarak antar-kartu lega.
- [ ] **9. Judul Tab & Preview Link Rapi:** Judul tab browser sudah bertuliskan namamu (bukan `Document` atau `Untitled`).
- [ ] **10. Aman Secara Privasi:** Tidak memajang nomor HP pribadi, alamat rumah lengkap, atau data sensitif — cukup email profesional & tautan akun kerja.
"""

PLAYBOOK_HTML = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8" />
<title>Prompt Playbook &amp; Checklist — Building Website Portfolio with AI</title>
<style>
  @page { size: A4 portrait; margin: 14mm 15mm; }
  * { box-sizing: border-box; }
  body { font-family: 'Segoe UI', Arial, sans-serif; color: #202124; margin: 0; font-size: 10.2pt; line-height: 1.48; }
  .banner { background: linear-gradient(135deg, #202124 0%, #1A73E8 100%); color: #FFF; padding: 16px 20px; border-radius: 12px; margin-bottom: 14px; }
  .banner h1 { margin: 0 0 4px; font-size: 18pt; }
  .banner p { margin: 0; font-size: 9.8pt; opacity: 0.92; }
  .spectrum { height: 4px; border-radius: 99px; background: linear-gradient(90deg, #4285F4, #EA4335, #FBBC04, #34A853); margin: 10px 0 14px; }
  h2 { font-size: 12.2pt; color: #1A73E8; border-bottom: 1.5px solid #E8F0FE; padding-bottom: 4px; margin: 14px 0 8px; }
  pre { background: #F8F9FA; border: 1px solid #DADCE0; border-left: 4px solid #34A853; border-radius: 8px; padding: 10px 12px; font-family: Consolas, monospace; font-size: 8.6pt; white-space: pre-wrap; line-height: 1.44; margin: 6px 0 10px; }
  .card-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 6px 0 10px; }
  .mini { background: #F8F9FA; border: 1px solid #DADCE0; border-radius: 8px; padding: 8px 10px; font-size: 9pt; }
  .mini strong { color: #137333; display: block; margin-bottom: 2px; }
  .chk { display: grid; grid-template-columns: 1fr 1fr; gap: 6px 12px; background: #E6F4EA; border: 1px solid #A8DAB5; border-radius: 10px; padding: 10px 13px; font-size: 9.1pt; }
  .pb { page-break-before: always; }
</style>
</head>
<body>
  <div class="banner">
    <h1>Prompt Playbook &amp; Launch Checklist</h1>
    <p>HaloTech Learning Hub · Building Website Portfolio with AI (45m Theory + 75m Hands-On) · Benchmark: muhammadhaerul.tech</p>
  </div>
  <div class="spectrum"></div>

  <h2>1. Personal Brief Template (Isi 6 Baris Sebelum Prompting!)</h2>
  <pre>1. Nama Lengkap   : [Nama Kamu]
2. Peran / Bidang : [Mis. Mahasiswa Sistem Informasi / Fresh Grad UI/UX / Digital Marketing]
3. Nilai Jual     : [1 kalimat: masalah apa yang bisa kamu bantu selesaikan?]
4. 3 Proyek Utama : [Judul | Masalah -> Tindakan -> Hasil nyata] (ulangi untuk 3 proyek)
5. 5 Skill Inti   : [Skill 1, Skill 2, Skill 3, Skill 4, Skill 5]
6. Kontak         : [Email profesional, URL LinkedIn, URL GitHub/Behance]</pre>

  <h2>2. Master Prompt Framework: R-C-S-D-C (Generate Portfolio v1)</h2>
  <pre>[ROLE]
Bertindaklah sebagai Senior UI/UX Designer sekaligus Frontend Web Developer.

[CONTEXT]
Buatkan website portfolio pribadi untuk saya:
- Nama: [Nama Kamu] | Peran: [Peran Kamu] | Nilai Jual: [1 kalimat]
- Audiens: HR &amp; klien potensial yang memindai halaman dalam 6 detik pertama.

[STRUCTURE]
1 halaman modern berisi 6 seksi: (1) Navbar sticky, (2) Hero + 2 tombol CTA + foto `assets/foto.jpg`,
(3) Tentang Saya maks. 3 kalimat, (4) Daftar Skill bertag, (5) 3 Kartu Proyek format Masalah-&gt;Tindakan-&gt;Hasil,
(6) Kontak profesional + Footer.

[DESIGN]
Clean Pro modern (referensi muhammadhaerul.tech): latar #F8F9FA, kartu putih #FFFFFF bertopi garis warna aksen,
teks #202124, tombol CTA pill gelap, Google Fonts Sora / Poppins (judul) &amp; Inter (isi), whitespace lega.

[CONSTRAINTS]
- HTML, CSS, &amp; JavaScript murni (`index.html`, `style.css`, `script.js`) agar siap deploy gratis ke Vercel/GitHub Pages.
- 100% responsif HP (375px) tanpa horizontal scroll; dilarang memakai teks Lorem Ipsum / proyek palsu.</pre>

  <h2>3. Extra Design Presets (Opsional Ganti Bagian [DESIGN])</h2>
  <div class="card-grid">
    <div class="mini"><strong>A. Modern Dark Tech (IT / Data)</strong>Latar #0F172A, kartu #1E293B, teks #F8FAFC, aksen cyan #38BDF8 &amp; hijau #34D399, font Space Grotesk + Inter.</div>
    <div class="mini"><strong>B. Warm Editorial (Bisnis / Kreatif)</strong>Latar krem #FAF7F2, kartu putih, teks #1F2937, aksen terakota #C2410C, font Playfair Display + Plus Jakarta Sans.</div>
  </div>

  <div class="pb"></div>
  <h2>4. 6 Zero-Coding Iteration &amp; Debugging Prompts (1 Prompt = 1 Focus)</h2>
  <pre>1. PERBAIKI TAMPILAN HP:
   "Pada layar HP (375px), bagian Hero/kartu masih mepet atau scroll ke samping. Perbaiki CSS media query
    di bawah 768px agar semua grid jadi 1 kolom rapi dengan padding 20px dan 0 horizontal overflow."

2. PERBAIKI FOTO PROFIL:
   "Pastikan foto memakai path relatif assets/foto.jpg, ukuran 220x220px, object-fit: cover, object-position: top."

3. TINGKATKAN KONTRAS TEKS:
   "Gelapkan teks sekunder minimal #3C4043 di latar terang agar memenuhi kontras WCAG AA &amp; nyaman dibaca di HP."

4. TAMBAH TOMBOL SALIN EMAIL:
   "Tambahkan tombol Salin Email memakai navigator.clipboard.writeText; ubah teks jadi 'Email Disalin!' selama 2 detik."

5. TAMBAH DARK MODE SWITCHER:
   "Tambahkan toggle tema Terang/Gelap di navbar memakai CSS variables dan simpan pilihan di localStorage."

6. RAPIKAN SEO &amp; PREVIEW LINK:
   "Tambahkan &lt;title&gt;, meta description, favicon SVG, serta og:title &amp; og:description di &lt;head&gt; index.html."</pre>

  <h2>5. 10-Point Launch Checklist Before Sharing on CV &amp; LinkedIn</h2>
  <div class="chk">
    <div>&#9744; <strong>1. HTTPS Aktif:</strong> Terbuka mulus di Incognito (0 error 404).</div>
    <div>&#9744; <strong>2. Aturan 6 Detik:</strong> Nama, peran, nilai jual &amp; CTA langsung terlihat.</div>
    <div>&#9744; <strong>3. Nol Teks Palsu:</strong> Tidak ada Lorem Ipsum / proyek karangan.</div>
    <div>&#9744; <strong>4. Gambar Tajam:</strong> Path relatif benar (peka huruf besar-kecil).</div>
    <div>&#9744; <strong>5. Responsif HP:</strong> Dicek di HP sendiri, 0 scroll samping.</div>
    <div>&#9744; <strong>6. Format P-A-R:</strong> 2–3 proyek jelaskan Masalah → Aksi → Hasil.</div>
    <div>&#9744; <strong>7. Link Berfungsi:</strong> Semua tautan proyek, LinkedIn &amp; email diuji.</div>
    <div>&#9744; <strong>8. Kontras Nyaman:</strong> Maks. 2 font, jarak kartu lega.</div>
    <div>&#9744; <strong>9. Tab &amp; Preview:</strong> Judul tab bertuliskan namamu (bukan Untitled).</div>
    <div>&#9744; <strong>10. Aman Privasi:</strong> Tanpa alamat rumah / data sensitif pribadi.</div>
  </div>
</body>
</html>
"""


def main() -> None:
    MAT_DIR.mkdir(parents=True, exist_ok=True)
    pb_md = MAT_DIR / "Prompt_Playbook_Portfolio_AI.md"
    ck_md = MAT_DIR / "Checklist_Portfolio_10_Poin.md"
    pb_md.write_text(PLAYBOOK_MD.strip() + "\n", encoding="utf-8")
    ck_md.write_text(CHECKLIST_MD.strip() + "\n", encoding="utf-8")

    # Export printable A4 PDF atomically via Chrome Headless
    tmp_html = MAT_DIR / "_tmp_playbook.html"
    tmp_pdf = MAT_DIR / "_tmp_Prompt_Playbook_Portfolio_AI.pdf"
    out_pdf = MAT_DIR / "Prompt_Playbook_Portfolio_AI.pdf"
    tmp_html.write_text(PLAYBOOK_HTML, encoding="utf-8")
    try:
        browser = find_browser_bin()
        subprocess.run(
            [
                browser,
                "--headless=new",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={tmp_pdf.resolve()}",
                tmp_html.resolve().as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        tmp_pdf.replace(out_pdf)
    finally:
        tmp_html.unlink(missing_ok=True)
        tmp_pdf.unlink(missing_ok=True)

    print(f"Playbook & Checklist siap: {pb_md.name}, {out_pdf.name}, {ck_md.name}")


if __name__ == "__main__":
    main()
