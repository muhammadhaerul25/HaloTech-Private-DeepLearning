"""Generate participant documents synced with the finalized 36-slide P01 deck:
1. Guideline - Web Portfolio with AI.pdf  (Printable A4 11-page spacious pure-action SOP handbook:
                                           comfortable 10–10.5pt typography, generous spacing, clean page breaks,
                                           large copyable prompts, & full-width red-annotated screenshots)
2. Formulir - Data Portfolio.md           (Ready-to-fill Phase 2 form aligned with 7 Essential Sections)
"""

from __future__ import annotations

import html as html_lib
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.exporter import find_browser_bin  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P01", course="website-portfolio-ai")
MAT_DIR = SESSION.material_dir

FORMULIR_DATA_PORTFOLIO_MD = """# Formulir — Data Portfolio (Phase 2 · Sumber Data Asli)

Salin seluruh isi file ini, lalu ganti teks di dalam tanda `[...]` dengan **data aslimu** sebelum dikirim ke AI pada **Phase 2**.

> **Aturan Keamanan & Kejujuran Data:**
> - Field bertanda **(opsional)** boleh dikosongkan atau dihapus — AI **tidak boleh mengarang** data yang kosong (*0 Lorem Ipsum*).
> - **DILARANG** mengisi password, API key, token, NIK/KTM, alamat rumah lengkap, atau nomor pribadi yang tidak ingin dipublikasikan.
> - Untuk **proyek kantor / klien ber-NDA**, gunakan **data dummy / simulasi** dan tulis `Private / Sample Data` pada link demo.
> - Simpan foto profil & screenshot proyek di folder `portfolio/assets/` memakai **huruf kecil semua tanpa spasi** (contoh: `assets/foto.jpg`, `assets/project1.png`).

---

## A. PROFILE & EDUCATIONS (Section 1 Hero · Section 2 Profile · Section 3 Educations)

### 1. Identitas & Hero Section (Aturan 10 Detik Pertama)
- **Nama Lengkap:** `[Isi nama lengkapmu]`
- **Role / Target Karier:** `[Mis. Junior Data Analyst / AI Full-Stack Specialist / UI/UX Designer / Mahasiswa Informatika]`
- **Tagline (1 kalimat nilai jual):** `[Mis. I build data-driven solutions and interactive web applications for real-world use cases]`
- **Domisili (opsional):** `[Kota, Negara — mis. Makassar, Indonesia]`
- **Highlight Bukti Singkat (opsional, hanya fakta asli!):** `[Mis. 3+ Projects | 2+ Certifications | Cumlaude — kosongkan jika belum ada]`

### 2. Profile Summary (About)
- **Bio Singkat (2–3 kalimat profesional):** `[Ceritakan latar belakang, keahlian inti, fokus bidang, dan peluang karier yang sedang kamu tuju]`
- **Misi / Fokus Kerja (1 kalimat, opsional):** `[Mis. Membangun solusi digital yang praktis, rapi, dan berdampak nyata]`
- **Foto Profil (opsional):** `[assets/foto.jpg — atau tulis "Gunakan Initial Avatar"]`

### 3. Contact & Links (Section 7 Contact & CTA)
- **Email Profesional:** `[nama@email.com]`
- **LinkedIn:** `[https://www.linkedin.com/in/yourname]`
- **GitHub:** `[https://github.com/yourname]`
- **Media Sosial / Link Lain (opsional):** `[Instagram profesional / Medium / Behance / Kaggle]`

### 4. Educations (Riwayat Pendidikan)
- **Gelar / Jurusan:** `[Mis. Bachelor of Computer Science / S1 Sistem Informasi]`
- **Universitas / Institusi:** `[Nama Universitas / Sekolah / Bootcamp]`
- **Periode:** `[Bulan Tahun – Bulan Tahun / Sekarang]`
- **Spesialisasi / Fokus (opsional):** `[Mis. Artificial Intelligence & Data Science]`
- **Topik Skripsi / Tugas Akhir (opsional):** `[Judul tugas akhir atau capstone project]`
- **IPK / Prestasi Akademik (opsional):** `[Mis. GPA 3.85/4.00, Cumlaude — isi hanya jika kuat & ingin ditampilkan]`

---

## B. EXPERIENCES & CORE SKILLS (Section 4 Experiences · Section 5a Skills)

### 1. Experiences (Urutkan Terbaru di Atas — Kerja / Magang / Freelance / Organisasi)

#### Pengalaman 1
- **Peran / Jabatan:** `[Mis. Data Analyst Intern / Ketua Divisi Teknologi]`
- **Perusahaan / Organisasi:** `[Nama Instansi]`
- **Periode & Mode:** `[Bulan Tahun – Sekarang · Remote / Hybrid / Onsite · Kota]`
- **Dampak & Kontribusi Utama (2–3 poin singkat):**
  - `[Apa masalah yang kamu bantu selesaikan & hasil nyatanya?]`
  - `[Tools utama yang dipakai & skala kontribusi terverifikasi]`

#### Pengalaman 2 (opsional)
- **Peran / Jabatan:** `[...]`
- **Perusahaan / Organisasi:** `[...]`
- **Periode & Mode:** `[...]`
- **Dampak & Kontribusi Utama:**
  - `[...]`

### 2. Core Skills (Kelompokkan per Kategori — TANPA Bar Persentase %!)
- **Kategori 1 — `[Nama Kategori, mis. Programming / Design]`:** `[Skill 1, Skill 2, Skill 3]`
- **Kategori 2 — `[Nama Kategori, mis. Data & Analytics]`:** `[Skill 1, Skill 2, Skill 3]`
- **Kategori 3 — `[Nama Kategori, mis. Tools & Cloud / AI]`:** `[Skill 1, Skill 2, Skill 3]`
- **Soft Skills & Bahasa (opsional):** `[Mis. Problem Solving, Communication · Bahasa Indonesia, English]`

---

## C. FEATURED PROJECTS (Section 5b Projects · Minimal 2–3 Proyek Nyata)

### Project 1
- **Nama Project:** `[Judul project yang jelas]`
- **Periode:** `[Bulan Tahun]`
- **Masalah / Latar Belakang:** `[Masalah nyata apa yang ingin diselesaikan?]`
- **Solusi yang Dibangun:** `[Apa yang kamu rancang/bangun untuk menjawab masalah tersebut?]`
- **Tech Stack / Tools:** `[Mis. HTML5, CSS3, JavaScript, Python, SQL, Figma]`
- **Hasil / Dampak Nyata:** `[Hasil terverifikasi — jangan mengarang angka fiktif!]`
- **Link Demo / Preview (opsional):** `[https://... atau tulis "Private / Sample Data" jika NDA]`
- **Link Repository GitHub (opsional):** `[https://github.com/yourname/...]`
- **Screenshot / Thumbnail (opsional):** `[assets/project1.png — huruf kecil semua]`

### Project 2
- **Nama Project:** `[...]`
- **Periode:** `[...]`
- **Masalah / Latar Belakang:** `[...]`
- **Solusi yang Dibangun:** `[...]`
- **Tech Stack / Tools:** `[...]`
- **Hasil / Dampak Nyata:** `[...]`
- **Link Demo / Preview (opsional):** `[...]`
- **Link Repository GitHub (opsional):** `[...]`
- **Screenshot / Thumbnail (opsional):** `[assets/project2.png]`

### Project 3 (opsional)
- **Nama Project:** `[...]`
- **Periode:** `[...]`
- **Masalah / Latar Belakang:** `[...]`
- **Solusi yang Dibangun:** `[...]`
- **Tech Stack / Tools:** `[...]`
- **Hasil / Dampak Nyata:** `[...]`
- **Link Demo / Preview (opsional):** `[...]`
- **Link Repository GitHub (opsional):** `[...]`
- **Screenshot / Thumbnail (opsional):** `[assets/project3.png]`

---

## D. AWARDS, CERTIFICATIONS & TARGET PORTFOLIO (Section 6 Awards & Certs)

### 1. Awards / Penghargaan (opsional — kurasi yang paling relevan)
- **Award 1:** `[Nama Penghargaan] — [Penyelenggara] ([Tahun]) | Bukti/Link: [opsional]`
- **Award 2 (opsional):** `[Nama Penghargaan] — [Penyelenggara] ([Tahun]) | Bukti/Link: [opsional]`

### 2. Certifications (opsional — pilih yang paling kuat, jangan tempel 20 sertifikat webinar)
- **Certification 1:** `[Nama Sertifikasi] — [Lembaga Penerbit] ([Tahun]) | Link Verifikasi: [opsional]`
- **Certification 2 (opsional):** `[Nama Sertifikasi] — [Lembaga Penerbit] ([Tahun]) | Link Verifikasi: [opsional]`

### 3. Target Portfolio & Catatan Tambahan
- **Tujuan Portfolio:** `[Melamar kerja / Magang / Freelance / Personal branding]`
- **Target Audiens Utama:** `[HR / Recruiter / Hiring Manager / Client]`
- **Catatan Privasi / NDA:** `[Semua screenshot & studi kasus bebas data rahasia perusahaan dan data pribadi sensitif]`

---

## Contoh Singkat Isian (Referensi Gaya Profesional)

```text
A. Profile & Educations
   Nama / Role : Nadia Putri — Junior Data Analyst
   Tagline     : Mengubah data mentah menjadi dashboard & insight bisnis yang mudah dipahami.
   Campus      : S1 Sistem Informasi — Universitas Negeri (Cumlaude)
   Kontak      : nadia.putri@email.com | linkedin.com/in/nadiaputri | github.com/nadiaputri
   Foto        : assets/foto.jpg

B. Experiences & Core Skills
   Experience  : Data Analytics Intern — Retail Tech (Remote): membangun dashboard KPI harian
                 memakai SQL & Looker Studio sehingga pelaporan mingguan tim lebih cepat.
   Skills      : Data & BI (SQL, Looker Studio, Excel) | Programming (Python, HTML/CSS/JS)

C. Featured Projects
   Project 1   : Personal Website Portfolio (Static AI) — Membangun portfolio live responsif
                 HTML/CSS/JS + GitHub + Vercel dengan 7 essential sections & Dark Mode.
   Project 2   : Retail Sales Analytics Dashboard (Sample Data) — Konsolidasi data penjualan
                 dummy ke dashboard interaktif (SQL + Looker Studio) untuk pemantauan KPI.

D. Awards, Certs & Target
   Awards/Cert : Top 10 National Data Hackathon | Google Data Analytics Certificate
   Target      : Melamar posisi Junior Data Analyst (HR & Hiring Manager) · 0 Secrets OK
```
"""

WIZARD_PROMPT_FULL = """AI PORTFOLIO BUILDER — INTERACTIVE DESIGN WIZARD (STEP 1–7)
ROLE: Kamu adalah AI Web Designer, UI/UX Specialist, & Frontend Developer (HTML5, CSS3 native, Vanilla JS).
ATURAN WAJIB:
- Ikuti urutan Phase 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 secara interaktif.
- DILARANG membuat atau menulis kode sebelum Phase 1–2 selesai dan saya mengetik APPROVE di Phase 3.
- Gunakan HANYA data asli dari Formulir Phase 2 (0 Lorem Ipsum, 0 statistik karangan, 0 password/API key).

PHASE 1 (Design Selection): Tanyakan bertahap dalam 3 kelompok:
  1) Visual Style, Color Palette, Font, Layout (mis. Clean Minimal, Ocean Blue, Modern Sans, Split Hero)
  2) Card & Button style, Profile Avatar, Hover Animation
  3) Color Theme (Light/Dark/Both), Language (ID/EN/Bilingual), Sticky Header / Navbar
PHASE 2 (Data Collection): Minta saya mengirim Formulir - Data Portfolio.md (Bagian A–D untuk 7 Essential Sections:
  Hero, Profile, Educations, Experiences, Skills & Projects, Awards & Certifications, Contact & CTA).
PHASE 3 (Design Summary & APPROVE Gate): Tampilkan ringkasan Color & Font, Urutan 7 Sections, & Interactive Features.
  Tawarkan 3 pilihan: APPROVE (lanjut Phase 4) | REVISE (ubah 1 poin) | RESET (ulang Phase 1).
PHASE 4 (Pure Static Build): Bangun hanya index.html, style.css, script.js, & folder assets/ (tanpa React/Next.js/Tailwind/npm).
PHASE 5 (Responsive Multi-Device, PWA & QA): Rapi di Laptop 1280px (3-col), iPad 768px (2-col), & Mobile 375px (1-col,
  0 horizontal overflow, 0 Console error, contrast WCAG AA, + opsional manifest.json agar PWA-ready).
PHASE 6 (GitHub) & PHASE 7 (Vercel): Pandu upload ke root repo GitHub -> deploy Vercel (Preset: Other, Build kosong, Output: ./).

Mulai sekarang dengan PHASE 1 — tanyakan Kelompok 1 (Visual Style, Color Palette, Font, & Layout) terlebih dahulu!"""

# =============================================================================
# RED-ANNOTATED UI MOCKUP SVGs (Large, Crisp Typography)
# =============================================================================

SVG_SS_STEP1_CHAT = """
<svg viewBox="0 0 640 210" style="width:100%; height:auto; display:block;" role="img" aria-label="Mockup Screenshot Chat AI Step 1 dengan tanda merah">
  <defs>
    <marker id="ra1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#EA4335"/>
    </marker>
  </defs>
  <rect x="2" y="2" width="636" height="206" rx="11" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
  <rect x="2" y="2" width="636" height="28" rx="11" fill="#F1F3F4"/>
  <rect x="2" y="18" width="636" height="12" fill="#F1F3F4"/>
  <circle cx="18" cy="16" r="4.5" fill="#EA4335"/><circle cx="33" cy="16" r="4.5" fill="#FBBC04"/><circle cx="48" cy="16" r="4.5" fill="#34A853"/>
  <text x="68" y="20" font-family="Consolas, monospace" font-size="10.5" fill="#5F6368">ChatGPT / Gemini / Claude — New Chat (Step 1: Design Selection)</text>

  <!-- User Bubble -->
  <rect x="310" y="38" width="312" height="42" rx="9" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.3"/>
  <text x="324" y="55" font-family="Segoe UI, sans-serif" font-size="10.2" font-weight="700" fill="#174EA6">Kamu (Paste Master Prompt):</text>
  <text x="324" y="70" font-family="Consolas, monospace" font-size="9.2" fill="#202124">AI PORTFOLIO BUILDER — INTERACTIVE WIZARD...</text>

  <!-- AI Bubble -->
  <rect x="18" y="92" width="388" height="66" rx="9" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.3"/>
  <text x="32" y="110" font-family="Segoe UI, sans-serif" font-size="10.4" font-weight="700" fill="#137333">AI Assistant — PHASE 1 (Kelompok 1/3):</text>
  <text x="32" y="128" font-family="Segoe UI, sans-serif" font-size="9.8" fill="#3C4043">Halo! Sebelum menulis kode, pilih dulu Kelompok 1:</text>
  <text x="32" y="146" font-family="Consolas, monospace" font-size="9.4" fill="#174EA6">Style · Color Palette · Font · Layout</text>

  <!-- Bottom Input Bar -->
  <rect x="18" y="169" width="424" height="28" rx="14" fill="#FFFFFF" stroke="#BDC1C6" stroke-width="1.3"/>
  <text x="34" y="187" font-family="Segoe UI, sans-serif" font-size="9.8" fill="#202124">Pakai Clean Minimal + Ocean Blue + Modern Sans...</text>
  <rect x="450" y="169" width="64" height="28" rx="14" fill="#1A73E8"/>
  <text x="482" y="187" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">Kirim</text>

  <!-- RED CALLOUT 1 -->
  <rect x="307" y="35" width="318" height="48" rx="10" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="5 3"/>
  <rect x="18" y="46" width="236" height="26" rx="13" fill="#EA4335"/>
  <text x="136" y="62.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">1. Paste Master Prompt di sini</text>
  <path d="M 256 59 L 301 59" stroke="#EA4335" stroke-width="2.4" marker-end="url(#ra1)"/>

  <!-- RED CALLOUT 2 -->
  <rect x="15" y="89" width="394" height="72" rx="10" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="5 3"/>
  <rect x="428" y="102" width="196" height="44" rx="10" fill="#EA4335"/>
  <text x="526" y="120" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10" font-weight="700" fill="#FFFFFF">2. AI wajib bertanya dulu</text>
  <text x="526" y="136" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.2" fill="#FCE8E6">(BELUM menulis kode!)</text>
  <path d="M 426 124 L 414 124" stroke="#EA4335" stroke-width="2.4" marker-end="url(#ra1)"/>

  <!-- RED CALLOUT 3 -->
  <rect x="522" y="170" width="102" height="26" rx="13" fill="#EA4335"/>
  <text x="573" y="186.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="700" fill="#FFFFFF">3. Jawab Preset</text>
</svg>
"""

SVG_SS_STEP3_APPROVE = """
<svg viewBox="0 0 640 190" style="width:100%; height:auto; display:block;" role="img" aria-label="Mockup Screenshot Step 3 APPROVE Gate dengan tanda merah">
  <defs>
    <marker id="ra3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#EA4335"/>
    </marker>
  </defs>
  <rect x="2" y="2" width="636" height="186" rx="11" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
  <rect x="2" y="2" width="636" height="28" rx="11" fill="#F1F3F4"/>
  <rect x="2" y="18" width="636" height="12" fill="#F1F3F4"/>
  <circle cx="18" cy="16" r="4.5" fill="#EA4335"/><circle cx="33" cy="16" r="4.5" fill="#FBBC04"/><circle cx="48" cy="16" r="4.5" fill="#34A853"/>
  <text x="68" y="20" font-family="Consolas, monospace" font-size="10.2" fill="#5F6368">AI Chat — STEP 3: Design Summary &amp; Confirmation Gate</text>

  <!-- Summary Card -->
  <rect x="16" y="39" width="386" height="94" rx="9" fill="#F4FBF6" stroke="#A8DAB5" stroke-width="1.4"/>
  <text x="30" y="58" font-family="Segoe UI, sans-serif" font-size="10.6" font-weight="700" fill="#137333">Ringkasan Rancangan AI (Cek 4 Poin Wajib):</text>
  <text x="30" y="77" font-family="Segoe UI, sans-serif" font-size="9.8" fill="#202124">• Color &amp; Font: Ocean Blue (#1A73E8) · Modern Sans</text>
  <text x="30" y="96" font-family="Segoe UI, sans-serif" font-size="9.8" fill="#202124">• Urutan 7 Sections: Hero → Profile → Edu → Exp → Contact</text>
  <text x="30" y="115" font-family="Segoe UI, sans-serif" font-size="9.8" fill="#202124">• Features &amp; Data: Dark Mode + Copy Email + 100% Data Asli</text>

  <!-- Decision Pills -->
  <rect x="16" y="145" width="118" height="30" rx="8" fill="#1E8E3E"/>
  <text x="75" y="164" text-anchor="middle" font-family="Consolas, monospace" font-size="10.8" font-weight="700" fill="#FFFFFF">APPROVE ✓</text>
  <rect x="144" y="145" width="132" height="30" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.4"/>
  <text x="210" y="164" text-anchor="middle" font-family="Consolas, monospace" font-size="10.2" font-weight="700" fill="#B06000">REVISE: warna...</text>
  <rect x="286" y="145" width="116" height="30" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.4"/>
  <text x="344" y="164" text-anchor="middle" font-family="Consolas, monospace" font-size="10.2" font-weight="700" fill="#C5221F">RESET (Ulang)</text>

  <!-- RED CALLOUT 1 -->
  <rect x="13" y="36" width="392" height="100" rx="10" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="5 3"/>
  <rect x="432" y="56" width="194" height="46" rx="10" fill="#EA4335"/>
  <text x="529" y="75" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">1. Cek 4 hal ini dulu</text>
  <text x="529" y="92" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.2" fill="#FCE8E6">Color · 7 Sections · Fitur · Data</text>
  <path d="M 430 79 L 410 79" stroke="#EA4335" stroke-width="2.4" marker-end="url(#ra3)"/>

  <!-- RED CALLOUT 2 -->
  <rect x="13" y="142" width="124" height="36" rx="9" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2.5"/>
  <rect x="432" y="138" width="194" height="42" rx="10" fill="#EA4335"/>
  <text x="529" y="156" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">2. Ketik APPROVE!</text>
  <text x="529" y="171" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.1" fill="#FCE8E6">Membuka Step 4 (Build Kode)</text>
  <path d="M 430 160 L 408 160" stroke="#EA4335" stroke-width="2.4" marker-end="url(#ra3)"/>
</svg>
"""

SVG_SS_STEP4_FOLDER = """
<svg viewBox="0 0 640 212" style="width:100%; height:auto; display:block;" role="img" aria-label="Mockup Screenshot File Explorer portfolio dan Preview Lokal Step 4 dengan tanda merah">
  <defs>
    <marker id="ra4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#EA4335"/>
    </marker>
  </defs>
  <!-- Left: File Explorer -->
  <rect x="2" y="2" width="320" height="208" rx="11" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
  <rect x="2" y="2" width="320" height="28" rx="11" fill="#E8F0FE"/>
  <rect x="2" y="18" width="320" height="12" fill="#E8F0FE"/>
  <text x="16" y="20" font-family="Consolas, monospace" font-size="10.2" font-weight="700" fill="#174EA6">📁 File Explorer › portfolio/</text>

  <rect x="14" y="38" width="296" height="30" rx="7" fill="#E6F4EA" stroke="#34A853" stroke-width="1.4"/>
  <text x="26" y="57" font-family="Consolas, monospace" font-size="10.6" font-weight="700" fill="#137333">🌐 index.html</text>
  <text x="162" y="57" font-family="Segoe UI, sans-serif" font-size="9.4" fill="#137333">Klik-ganda preview!</text>

  <rect x="14" y="75" width="296" height="25" rx="6" fill="#F8F9FA" stroke="#E0E3E7"/>
  <text x="26" y="91.5" font-family="Consolas, monospace" font-size="10.2" fill="#202124">🎨 style.css</text>
  <text x="162" y="91.5" font-family="Segoe UI, sans-serif" font-size="9.2" fill="#5F6368">Color, font, responsive</text>

  <rect x="14" y="106" width="296" height="25" rx="6" fill="#F8F9FA" stroke="#E0E3E7"/>
  <text x="26" y="122.5" font-family="Consolas, monospace" font-size="10.2" fill="#202124">⚡ script.js</text>
  <text x="162" y="122.5" font-family="Segoe UI, sans-serif" font-size="9.2" fill="#5F6368">Dark Mode &amp; Copy Email</text>

  <rect x="14" y="138" width="296" height="29" rx="7" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.4"/>
  <text x="26" y="156.5" font-family="Consolas, monospace" font-size="10.2" font-weight="700" fill="#B06000">📁 assets/foto.jpg</text>
  <text x="172" y="156.5" font-family="Segoe UI, sans-serif" font-size="9.3" fill="#B06000">Huruf kecil semua!</text>

  <rect x="14" y="174" width="296" height="26" rx="6" fill="#FCE8E6" stroke="#F6AEA9"/>
  <text x="26" y="191" font-family="Segoe UI, sans-serif" font-size="9.4" font-weight="700" fill="#C5221F">✕ TANPA package.json / React / npm!</text>

  <!-- Right: Local Browser Preview -->
  <rect x="338" y="2" width="300" height="208" rx="11" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.5"/>
  <rect x="338" y="2" width="300" height="28" rx="11" fill="#F1F3F4"/>
  <rect x="338" y="18" width="300" height="12" fill="#F1F3F4"/>
  <circle cx="353" cy="16" r="4" fill="#EA4335"/><circle cx="366" cy="16" r="4" fill="#FBBC04"/><circle cx="379" cy="16" r="4" fill="#34A853"/>
  <rect x="392" y="7" width="234" height="18" rx="9" fill="#FFFFFF" stroke="#DADCE0"/>
  <text x="402" y="19" font-family="Consolas, monospace" font-size="9.2" fill="#174EA6">file:///.../portfolio/index.html</text>

  <!-- Mini Preview -->
  <rect x="352" y="40" width="272" height="68" rx="9" fill="#E8F0FE" stroke="#C6DAFC"/>
  <circle cx="380" cy="74" r="18" fill="#1A73E8"/>
  <text x="380" y="78" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="11.5" font-weight="700" fill="#FFFFFF">NP</text>
  <text x="408" y="64" font-family="Segoe UI, sans-serif" font-size="11.6" font-weight="700" fill="#202124">Nadia Putri — Data Analyst</text>
  <text x="408" y="80" font-family="Segoe UI, sans-serif" font-size="9.2" fill="#5F6368">100% Data Asli · 7 Essential Sections</text>
  <rect x="408" y="87" width="82" height="15" rx="7.5" fill="#1A73E8"/>
  <text x="449" y="97.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.4" font-weight="700" fill="#FFFFFF">View Projects</text>

  <rect x="352" y="116" width="85" height="48" rx="7" fill="#F8F9FA" stroke="#DADCE0"/>
  <text x="394" y="137" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.4" font-weight="700" fill="#202124">Project 1</text>
  <text x="394" y="152" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.4" fill="#5F6368">Real Data ✓</text>
  <rect x="445" y="116" width="85" height="48" rx="7" fill="#F8F9FA" stroke="#DADCE0"/>
  <text x="487" y="137" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.4" font-weight="700" fill="#202124">Project 2</text>
  <text x="487" y="152" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.4" fill="#5F6368">Sample NDA ✓</text>
  <rect x="538" y="116" width="86" height="48" rx="7" fill="#F8F9FA" stroke="#DADCE0"/>
  <text x="581" y="137" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.4" font-weight="700" fill="#202124">Contact</text>
  <text x="581" y="152" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.4" fill="#137333">Copy Email ✓</text>

  <!-- RED CALLOUTS -->
  <rect x="11" y="35" width="302" height="36" rx="8" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2.5"/>
  <circle cx="314" cy="35" r="10.5" fill="#EA4335"/><text x="314" y="39" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="700" fill="#FFFFFF">1</text>

  <rect x="11" y="135" width="302" height="35" rx="8" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2.5"/>
  <circle cx="314" cy="135" r="10.5" fill="#EA4335"/><text x="314" y="139" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="700" fill="#FFFFFF">2</text>

  <rect x="352" y="174" width="272" height="26" rx="13" fill="#EA4335"/>
  <text x="488" y="190.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.6" font-weight="700" fill="#FFFFFF">3. Cek 0 Lorem Ipsum &amp; foto tampil tajam!</text>
</svg>
"""

SVG_SS_STEP5_DEVTOOLS = """
<svg viewBox="0 0 640 205" style="width:100%; height:auto; display:block;" role="img" aria-label="Mockup Screenshot Chrome DevTools F12 Responsive dan Console Step 5 dengan tanda merah">
  <rect x="2" y="2" width="636" height="201" rx="11" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
  <!-- Left Top Bar -->
  <rect x="2" y="2" width="366" height="28" rx="11" fill="#F1F3F4"/>
  <rect x="2" y="18" width="366" height="12" fill="#F1F3F4"/>
  <text x="14" y="20" font-family="Consolas, monospace" font-size="9.5" fill="#202124">iPhone SE (375×667) ▾ | iPad 768 | Laptop 1280</text>

  <!-- Mobile Preview -->
  <rect x="118" y="38" width="166" height="154" rx="13" fill="#F8F9FA" stroke="#34A853" stroke-width="2"/>
  <rect x="128" y="48" width="146" height="22" rx="5" fill="#FFFFFF" stroke="#DADCE0"/>
  <text x="136" y="62.5" font-family="Segoe UI, sans-serif" font-size="9.2" font-weight="700" fill="#202124">Portfolio.dev</text>
  <text x="266" y="62.5" text-anchor="end" font-family="Segoe UI, sans-serif" font-size="10.5" font-weight="700" fill="#1A73E8">☰</text>
  <rect x="128" y="76" width="146" height="36" rx="6" fill="#E8F0FE"/>
  <text x="201" y="92" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.4" font-weight="700" fill="#174EA6">Hero 1-Column Rapi</text>
  <text x="201" y="105" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.4" fill="#3C4043">0 Horizontal Overflow!</text>
  <rect x="128" y="118" width="146" height="28" rx="6" fill="#FFFFFF" stroke="#DADCE0"/>
  <text x="201" y="135.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.2" fill="#202124">Project Card 1 (1-Col)</text>
  <rect x="128" y="152" width="146" height="30" rx="6" fill="#E6F4EA" stroke="#34A853"/>
  <text x="201" y="170.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.2" font-weight="700" fill="#137333">PWA Add to Home ✓</text>

  <!-- Right: DevTools Dark Panel -->
  <rect x="368" y="2" width="270" height="201" rx="9" fill="#202124"/>
  <rect x="368" y="2" width="270" height="28" rx="9" fill="#292A2D"/>
  <rect x="378" y="6" width="26" height="20" rx="5" fill="#1A73E8"/>
  <text x="391" y="20" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10" fill="#FFFFFF">📱</text>
  <text x="415" y="20" font-family="Segoe UI, sans-serif" font-size="9.6" fill="#9AA0A6">Elements</text>
  <text x="470" y="20" font-family="Segoe UI, sans-serif" font-size="9.8" font-weight="700" fill="#8AB4F8">Console</text>
  <line x1="468" y1="28" x2="514" y2="28" stroke="#8AB4F8" stroke-width="2.2"/>
  <text x="524" y="20" font-family="Segoe UI, sans-serif" font-size="9.4" fill="#9AA0A6">Application</text>

  <text x="384" y="56" font-family="Consolas, monospace" font-size="10.2" font-weight="700" fill="#81C995">✓ 0 Errors · 0 Warnings</text>
  <text x="384" y="80" font-family="Consolas, monospace" font-size="9.2" fill="#E8EAED">&gt; documentElement.scrollWidth</text>
  <text x="384" y="96" font-family="Consolas, monospace" font-size="9.4" fill="#FDE293">&lt; 375  (0px horizontal overflow!)</text>
  <rect x="382" y="112" width="242" height="42" rx="7" fill="#303134" stroke="#5F6368"/>
  <text x="394" y="130" font-family="Consolas, monospace" font-size="9.4" font-weight="700" fill="#A8DAB5">manifest.json: Detected ✓</text>
  <text x="394" y="145" font-family="Consolas, monospace" font-size="8.6" fill="#BDC1C6">Icons + theme_color + standalone</text>

  <!-- RED CALLOUTS -->
  <rect x="375" y="3" width="32" height="25" rx="6" fill="none" stroke="#EA4335" stroke-width="2.4"/>
  <rect x="12" y="42" width="96" height="56" rx="9" fill="#EA4335"/>
  <text x="60" y="61" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.6" font-weight="700" fill="#FFFFFF">1. Tekan F12</text>
  <text x="60" y="76" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.8" fill="#FCE8E6">Klik ikon 📱</text>
  <text x="60" y="89" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.8" fill="#FCE8E6">Device Mode</text>

  <rect x="8" y="3" width="354" height="25" rx="6" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2.5"/>
  <rect x="12" y="110" width="96" height="76" rx="9" fill="#EA4335"/>
  <text x="60" y="129" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.5" font-weight="700" fill="#FFFFFF">2. Uji 3 Layar:</text>
  <text x="60" y="146" text-anchor="middle" font-family="Consolas, monospace" font-size="8.8" fill="#FFFFFF">1280px Laptop</text>
  <text x="60" y="161" text-anchor="middle" font-family="Consolas, monospace" font-size="8.8" fill="#FFFFFF">768px  iPad</text>
  <text x="60" y="176" text-anchor="middle" font-family="Consolas, monospace" font-size="8.8" fill="#FFFFFF">375px  Mobile</text>

  <rect x="380" y="40" width="174" height="24" rx="6" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2"/>
  <rect x="382" y="166" width="242" height="26" rx="13" fill="#EA4335"/>
  <text x="503" y="182.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.4" font-weight="700" fill="#FFFFFF">3. Wajib 0 Error Merah di Console!</text>
</svg>
"""

SVG_SS_STEP6_GITHUB = """
<svg viewBox="0 0 640 202" style="width:100%; height:auto; display:block;" role="img" aria-label="Mockup Screenshot Halaman GitHub Repo dan Upload Files Step 6 dengan tanda merah">
  <defs>
    <marker id="ra6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#EA4335"/>
    </marker>
  </defs>
  <rect x="2" y="2" width="636" height="198" rx="11" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
  <!-- GitHub Top Bar -->
  <rect x="2" y="2" width="636" height="34" rx="11" fill="#24292F"/>
  <rect x="2" y="22" width="636" height="14" fill="#24292F"/>
  <text x="18" y="23" font-family="Segoe UI, sans-serif" font-size="11.6" font-weight="700" fill="#FFFFFF">github.com / yourname / portfolio</text>
  <rect x="242" y="10" width="52" height="18" rx="9" fill="#238636"/>
  <text x="268" y="22.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.4" font-weight="700" fill="#FFFFFF">Public</text>

  <!-- Repo Action Bar -->
  <rect x="18" y="45" width="84" height="26" rx="7" fill="#F6F8FA" stroke="#D0D7DE"/>
  <text x="60" y="61.5" text-anchor="middle" font-family="Consolas, monospace" font-size="9.8" font-weight="700" fill="#24292F">⎇ main ▾</text>
  <rect x="242" y="45" width="148" height="26" rx="7" fill="#F6F8FA" stroke="#D0D7DE"/>
  <text x="316" y="61.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.8" font-weight="700" fill="#24292F">Add file ▾ › Upload files</text>

  <!-- File List Table -->
  <rect x="18" y="80" width="372" height="108" rx="9" fill="#FFFFFF" stroke="#D0D7DE" stroke-width="1.3"/>
  <rect x="18" y="80" width="372" height="26" rx="9" fill="#F6F8FA"/>
  <text x="30" y="96.5" font-family="Segoe UI, sans-serif" font-size="9.6" font-weight="700" fill="#57606A">yourname — Initial portfolio commit (Root Repo)</text>
  <line x1="18" y1="106" x2="390" y2="106" stroke="#D0D7DE"/>
  <text x="30" y="123" font-family="Consolas, monospace" font-size="10" fill="#0969DA">📁 assets/</text>
  <text x="176" y="123" font-family="Segoe UI, sans-serif" font-size="9.2" fill="#57606A">foto.jpg (huruf kecil)</text>
  <line x1="18" y1="131" x2="390" y2="131" stroke="#EAECEF"/>
  <text x="30" y="148" font-family="Consolas, monospace" font-size="10.4" font-weight="700" fill="#137333">📄 index.html</text>
  <text x="176" y="148" font-family="Segoe UI, sans-serif" font-size="9.4" font-weight="700" fill="#137333">✓ Wajib langsung di root!</text>
  <line x1="18" y1="157" x2="390" y2="157" stroke="#EAECEF"/>
  <text x="30" y="174" font-family="Consolas, monospace" font-size="10" fill="#24292F">📄 style.css &nbsp;&amp;&nbsp; 📄 script.js</text>
  <text x="252" y="174" font-family="Segoe UI, sans-serif" font-size="9.2" fill="#57606A">0 secrets!</text>

  <!-- RED CALLOUTS -->
  <rect x="238" y="6" width="60" height="25" rx="11" fill="none" stroke="#EA4335" stroke-width="2.4"/>
  <rect x="239" y="42" width="154" height="32" rx="8" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2.5"/>
  <rect x="416" y="42" width="208" height="38" rx="9" fill="#EA4335"/>
  <text x="520" y="58" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.8" font-weight="700" fill="#FFFFFF">1. Klik Add file → Upload files</text>
  <text x="520" y="72" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.8" fill="#FCE8E6">Drag isi folder portfolio/ → Commit!</text>
  <path d="M 414 58 L 398 58" stroke="#EA4335" stroke-width="2.4" marker-end="url(#ra6)"/>

  <rect x="24" y="134" width="360" height="21" rx="5" fill="rgba(234,67,53,0.08)" stroke="#EA4335" stroke-width="2" stroke-dasharray="4 2"/>
  <rect x="416" y="96" width="208" height="52" rx="9" fill="#EA4335"/>
  <text x="520" y="114" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.8" font-weight="700" fill="#FFFFFF">2. Cek Root (Anti Error 404!)</text>
  <text x="520" y="129" text-anchor="middle" font-family="Consolas, monospace" font-size="8.8" fill="#FFFFFF">✓ portfolio/index.html</text>
  <text x="520" y="142" text-anchor="middle" font-family="Consolas, monospace" font-size="8.6" fill="#FDE293">✕ portfolio/portfolio/index.html</text>
  <path d="M 414 144 L 389 144" stroke="#EA4335" stroke-width="2.4" marker-end="url(#ra6)"/>

  <rect x="416" y="160" width="208" height="28" rx="9" fill="#E6F4EA" stroke="#34A853" stroke-width="1.3"/>
  <text x="520" y="178" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.4" font-weight="700" fill="#137333">✓ Public Repo + 0 Secrets</text>
</svg>
"""

SVG_SS_STEP7_VERCEL = """
<svg viewBox="0 0 640 202" style="width:100%; height:auto; display:block;" role="img" aria-label="Mockup Screenshot Halaman Vercel Configure Project Step 7 dengan tanda merah">
  <defs>
    <marker id="ra7" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#EA4335"/>
    </marker>
  </defs>
  <rect x="2" y="2" width="636" height="198" rx="11" fill="#111317" stroke="#3C4043" stroke-width="1.5"/>
  <text x="20" y="25" font-family="Segoe UI, sans-serif" font-size="11.4" font-weight="700" fill="#FFFFFF">▲ Vercel — Configure Project (Import: portfolio)</text>

  <!-- Form Fields -->
  <text x="20" y="48" font-family="Segoe UI, sans-serif" font-size="9.4" fill="#9AA0A6">Project Name (menjadi URL publik):</text>
  <rect x="20" y="54" width="356" height="26" rx="6" fill="#202124" stroke="#5F6368"/>
  <text x="32" y="71" font-family="Consolas, monospace" font-size="10.4" font-weight="700" fill="#8AB4F8">yourname</text>
  <text x="172" y="71" font-family="Consolas, monospace" font-size="9.4" fill="#81C995">→ https://yourname.vercel.app</text>

  <text x="20" y="98" font-family="Segoe UI, sans-serif" font-size="9.4" fill="#9AA0A6">Framework Preset:</text>
  <rect x="20" y="104" width="170" height="26" rx="6" fill="#202124" stroke="#34A853" stroke-width="1.5"/>
  <text x="32" y="121" font-family="Consolas, monospace" font-size="10.2" font-weight="700" fill="#81C995">Other (Static HTML)</text>

  <text x="202" y="98" font-family="Segoe UI, sans-serif" font-size="9.4" fill="#9AA0A6">Root Directory:</text>
  <rect x="202" y="104" width="174" height="26" rx="6" fill="#202124" stroke="#34A853" stroke-width="1.5"/>
  <text x="214" y="121" font-family="Consolas, monospace" font-size="10.2" font-weight="700" fill="#81C995">./  (berisi index.html)</text>

  <text x="20" y="148" font-family="Segoe UI, sans-serif" font-size="9.4" fill="#9AA0A6">Build Command &amp; Output Directory:</text>
  <rect x="20" y="154" width="170" height="26" rx="6" fill="#202124" stroke="#5F6368"/>
  <text x="32" y="171" font-family="Consolas, monospace" font-size="9.6" fill="#FDE293">(kosongkan / empty)</text>
  <rect x="202" y="154" width="70" height="26" rx="6" fill="#202124" stroke="#5F6368"/>
  <text x="216" y="171" font-family="Consolas, monospace" font-size="10.4" font-weight="700" fill="#81C995">./</text>
  <rect x="282" y="153" width="94" height="28" rx="7" fill="#FFFFFF"/>
  <text x="329" y="171" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.8" font-weight="800" fill="#111317">▲ Deploy</text>

  <!-- RED CALLOUTS -->
  <rect x="17" y="51" width="362" height="32" rx="7" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2.5"/>
  <rect x="410" y="48" width="214" height="38" rx="9" fill="#EA4335"/>
  <text x="517" y="64" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.8" font-weight="700" fill="#FFFFFF">1. Project Name = yourname</text>
  <text x="517" y="78" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="8.8" fill="#FCE8E6">Agar URL publik bersih &amp; rapi</text>
  <path d="M 408 67 L 384 67" stroke="#EA4335" stroke-width="2.4" marker-end="url(#ra7)"/>

  <rect x="17" y="101" width="362" height="82" rx="7" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2.5"/>
  <rect x="410" y="102" width="214" height="42" rx="9" fill="#EA4335"/>
  <text x="517" y="119" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.8" font-weight="700" fill="#FFFFFF">2. 3 Setting Wajib Anti Gagal</text>
  <text x="517" y="135" text-anchor="middle" font-family="Consolas, monospace" font-size="8.8" fill="#FFFFFF">Other · Build kosong · ./</text>
  <path d="M 408 122 L 384 122" stroke="#EA4335" stroke-width="2.4" marker-end="url(#ra7)"/>

  <rect x="410" y="154" width="214" height="30" rx="9" fill="#1E8E3E"/>
  <text x="517" y="173" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9.8" font-weight="700" fill="#FFFFFF">3. Klik Deploy → 30 Detik LIVE!</text>
  <path d="M 408 168 L 381 168" stroke="#34A853" stroke-width="2.4" marker-end="url(#ra7)"/>
</svg>
"""

GUIDELINE_HTML = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8" />
<title>Guideline — Langkah Praktik Web Portfolio with AI (Step 1–7)</title>
<style>
  @page {{ size: A4 portrait; margin: 13mm 14mm; }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: 'Segoe UI', Roboto, Arial, sans-serif;
    color: #202124;
    margin: 0;
    font-size: 10.2pt;
    line-height: 1.54;
    background: #FFFFFF;
  }}
  .page {{ page-break-after: always; }}
  .page:last-child {{ page-break-after: auto; }}

  /* Cover Hero */
  .hero {{
    background: linear-gradient(135deg, #202124 0%, #1A73E8 100%);
    color: #FFFFFF;
    border-radius: 14px;
    padding: 18px 22px;
    margin-bottom: 10px;
  }}
  .hero-kicker {{
    font-size: 8.2pt;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #A8DAB5;
    margin-bottom: 5px;
  }}
  .hero h1 {{
    margin: 0 0 6px;
    font-size: 18pt;
    line-height: 1.2;
    font-weight: 800;
  }}
  .hero p {{
    margin: 0;
    font-size: 9.6pt;
    line-height: 1.45;
    color: #E8F0FE;
  }}
  .spectrum {{
    height: 4.5px;
    border-radius: 99px;
    background: linear-gradient(90deg, #4285F4 0%, #EA4335 33%, #FBBC04 66%, #34A853 100%);
    margin: 8px 0 14px;
  }}

  /* Page Sub-header */
  .pg-head {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    border-bottom: 2.5px solid #E8F0FE;
    padding-bottom: 7px;
    margin-bottom: 13px;
  }}
  .pg-head .pg-title {{
    font-size: 13pt;
    font-weight: 800;
    color: #1A73E8;
    line-height: 1.22;
  }}
  .pg-head .pg-tag {{
    font-size: 8.4pt;
    font-weight: 700;
    color: #137333;
    background: #E6F4EA;
    border: 1px solid #A8DAB5;
    padding: 3.5px 11px;
    border-radius: 999px;
    white-space: nowrap;
    flex-shrink: 0;
  }}
  .pg-head .pg-tag.red {{ background: #FCE8E6; color: #C5221F; border-color: #F6AEA9; }}
  .pg-head .pg-tag.blue {{ background: #E8F0FE; color: #174EA6; border-color: #C6DAFC; }}
  .pg-head .pg-tag.yellow {{ background: #FEF7E0; color: #B06000; border-color: #FDE293; }}

  /* Section Titles */
  h2 {{
    font-size: 11.4pt;
    font-weight: 800;
    color: #202124;
    margin: 14px 0 8px;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .badge {{
    display: inline-block;
    font-size: 7.8pt;
    font-weight: 800;
    padding: 2.5px 9px;
    border-radius: 999px;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    white-space: nowrap;
  }}
  .b-blue {{ background: #E8F0FE; color: #174EA6; border: 1px solid #C6DAFC; }}
  .b-red {{ background: #FCE8E6; color: #C5221F; border: 1px solid #F6AEA9; }}
  .b-yellow {{ background: #FEF7E0; color: #B06000; border: 1px solid #FDE293; }}
  .b-green {{ background: #E6F4EA; color: #137333; border: 1px solid #A8DAB5; }}
  .b-dark {{ background: #202124; color: #FFFFFF; }}

  /* Grids & Cards */
  .g2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 11px; }}
  .g7 {{ display: grid; grid-template-columns: repeat(7, 1fr); gap: 6px; }}
  .card {{
    background: #F8F9FA;
    border: 1.2px solid #DADCE0;
    border-radius: 11px;
    padding: 12px 15px;
  }}
  .card.blue {{ background: #F4F8FF; border-color: #C6DAFC; border-top: 3.5px solid #4285F4; }}
  .card.red {{ background: #FFF8F7; border-color: #F6AEA9; border-top: 3.5px solid #EA4335; }}
  .card.yellow {{ background: #FFFDF5; border-color: #FDE293; border-top: 3.5px solid #FBBC04; }}
  .card.green {{ background: #F4FBF6; border-color: #A8DAB5; border-top: 3.5px solid #34A853; }}
  .ct {{ font-size: 10.6pt; font-weight: 800; color: #202124; margin-bottom: 6px; }}

  /* Step Roadmap Pills */
  .road-step {{
    background: #F8F9FA;
    border: 1.2px solid #DADCE0;
    border-radius: 8px;
    padding: 7px 4px;
    text-align: center;
  }}
  .road-step .rn {{ font-size: 7.6pt; font-weight: 800; color: #1A73E8; }}
  .road-step .rt {{ font-size: 8.2pt; font-weight: 700; color: #202124; line-height: 1.25; margin-top: 2px; }}

  /* Numbered Steps List */
  ol.steps {{ margin: 4px 0 0 18px; padding: 0; }}
  ol.steps li {{ margin-bottom: 6px; font-size: 9.8pt; color: #202124; line-height: 1.5; }}
  ol.steps li:last-child {{ margin-bottom: 0; }}
  ul {{ margin: 4px 0 0 18px; padding: 0; }}
  ul li {{ margin-bottom: 4px; font-size: 9.4pt; }}

  code {{
    font-family: Consolas, 'Courier New', monospace;
    font-size: 8.8pt;
    background: #F1F3F4;
    color: #C5221F;
    padding: 1px 5px;
    border-radius: 5px;
  }}

  /* Visual Frame & Annotated SS */
  .fig-box {{
    background: #FFFFFF;
    border: 1.3px solid #DADCE0;
    border-radius: 11px;
    padding: 10px 12px;
    margin-top: 8px;
  }}
  .fig-cap {{
    font-size: 8.6pt;
    color: #5F6368;
    margin-top: 7px;
    line-height: 1.42;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 8px;
  }}
  .fig-img {{
    width: 100%;
    height: auto;
    display: block;
    border-radius: 8px;
    border: 1px solid #E8EAED;
  }}

  /* Real Screenshot + Red Overlay */
  .ss-wrap {{
    position: relative;
    border: 1.6px solid #4285F4;
    border-radius: 9px;
    overflow: hidden;
    background: #FFFFFF;
  }}
  .ss-wrap img {{
    width: 100%;
    height: auto;
    display: block;
  }}
  .ss-wrap svg.overlay {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
  }}

  /* Code / Prompt Blocks */
  pre {{
    background: #202124;
    color: #E8EAED;
    border-radius: 10px;
    padding: 12px 14px;
    font-family: Consolas, 'Courier New', monospace;
    font-size: 8.5pt;
    line-height: 1.48;
    white-space: pre-wrap;
    margin: 6px 0 10px;
    border-left: 4.5px solid #34A853;
  }}
  .prompt-box {{
    background: #F8F9FA;
    border: 1.2px solid #DADCE0;
    border-left: 4px solid #4285F4;
    border-radius: 9px;
    padding: 10px 13px;
    margin-bottom: 10px;
  }}
  .prompt-box.green {{ border-left-color: #34A853; background: #F4FBF6; border-color: #A8DAB5; }}
  .prompt-box.red {{ border-left-color: #EA4335; background: #FFF8F7; border-color: #F6AEA9; }}
  .prompt-box .pt {{ font-size: 9.6pt; font-weight: 800; color: #174EA6; margin-bottom: 4px; }}
  .prompt-box.green .pt {{ color: #137333; }}
  .prompt-box.red .pt {{ color: #C5221F; }}
  .prompt-box .pc {{ font-family: Consolas, monospace; font-size: 8.6pt; color: #202124; line-height: 1.46; }}

  /* Tables */
  table {{ width: 100%; border-collapse: collapse; font-size: 9.2pt; margin-top: 6px; }}
  th {{
    background: #E8F0FE;
    color: #174EA6;
    text-align: left;
    padding: 7px 10px;
    border: 1px solid #C6DAFC;
    font-weight: 700;
  }}
  td {{
    padding: 6.5px 10px;
    border: 1px solid #E0E3E7;
    vertical-align: top;
    line-height: 1.44;
  }}
  tr:nth-child(even) td {{ background: #FAFBFD; }}

  /* Callouts */
  .callout {{
    background: #E8F0FE;
    border-left: 4.5px solid #4285F4;
    border-radius: 0 9px 9px 0;
    padding: 10px 13px;
    font-size: 9.5pt;
    line-height: 1.48;
    margin-top: 11px;
  }}
  .callout.green {{ background: #E6F4EA; border-left-color: #34A853; }}
  .callout.red {{ background: #FCE8E6; border-left-color: #EA4335; }}
  .callout.yellow {{ background: #FEF7E0; border-left-color: #FBBC04; }}

  /* Checklist */
  .chk-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 9px;
    margin-top: 6px;
  }}
  .chk-item {{
    background: #F4FBF6;
    border: 1.2px solid #A8DAB5;
    border-radius: 9px;
    padding: 9px 12px;
    font-size: 9.3pt;
    line-height: 1.45;
  }}

  .foot {{
    margin-top: 14px;
    padding-top: 6px;
    border-top: 1px solid #E0E3E7;
    display: flex;
    justify-content: space-between;
    font-size: 8.2pt;
    color: #5F6368;
  }}
</style>
</head>
<body>

<!-- ============================ PAGE 1: PERSIAPAN ============================ -->
<div class="page">
  <div class="hero">
    <div class="hero-kicker">HaloTech Learning Hub &middot; Panduan Eksekusi Praktik &middot; Zero Coding to Live</div>
    <h1>Guideline — Langkah Praktik Web Portfolio with AI</h1>
    <p>Panduan aksi berurutan dari persiapan hingga live di internet (Step 1–7): langkah konkret, prompt siap copy, &amp; screenshot bertanda merah &middot; Presented by Muhammad Haerul</p>
  </div>
  <div class="spectrum"></div>

  <h2 style="margin-top:8px;"><span class="badge b-blue">Peta Eksekusi</span> 7 Tahapan Praktik (Kerjakan Urut 1 &rarr; 7)</h2>
  <div class="g7" style="margin-bottom:12px;">
    <div class="road-step"><div class="rn">STEP 1</div><div class="rt">Hal. 2–3<br/>Desain</div></div>
    <div class="road-step"><div class="rn">STEP 2</div><div class="rt">Hal. 4<br/>Form A–D</div></div>
    <div class="road-step"><div class="rn">STEP 3</div><div class="rt">Hal. 5<br/>APPROVE</div></div>
    <div class="road-step"><div class="rn">STEP 4</div><div class="rt">Hal. 6<br/>Preview</div></div>
    <div class="road-step"><div class="rn">STEP 5</div><div class="rt">Hal. 7–8<br/>PWA &amp; Fix</div></div>
    <div class="road-step"><div class="rn">STEP 6</div><div class="rt">Hal. 9<br/>GitHub</div></div>
    <div class="road-step" style="background:#E6F4EA; border-color:#34A853;"><div class="rn" style="color:#137333;">STEP 7</div><div class="rt">Hal. 10–11<br/>Vercel!</div></div>
  </div>

  <h2><span class="badge b-green">Persiapan Wajib</span> Centang 5 Akun &amp; Bahan Ini Sebelum Mulai</h2>
  <div class="chk-grid">
    <div class="chk-item">&#9744; <strong>1. Buka Referensi:</strong> Buka tab browser ke <code>muhammadhaerul.tech</code> sebagai acuan tampilan.</div>
    <div class="chk-item">&#9744; <strong>4. Login GitHub:</strong> Buka <code>github.com</code> (daftar gratis jika belum punya) untuk Step 6.</div>
    <div class="chk-item">&#9744; <strong>2. Siapkan Formulir &amp; Foto:</strong> Buka <code>Formulir - Data Portfolio.md</code> &amp; siapkan foto profil (opsional).</div>
    <div class="chk-item">&#9744; <strong>5. Login Vercel:</strong> Buka <code>vercel.com</code> &rarr; pilih <em>Continue with GitHub</em> untuk Step 7.</div>
    <div class="chk-item" style="grid-column:1 / -1; background:#F4F8FF; border-color:#C6DAFC;">&#9744; <strong>3. Login 1 Gen AI + Buat Folder Laptop:</strong> Buka <strong>ChatGPT</strong>, <strong>Gemini</strong>, atau <strong>Claude</strong>, lalu buat folder <code>portfolio/</code> &amp; subfolder <code>portfolio/assets/</code> di laptopmu.</div>
  </div>

  <h2><span class="badge b-red">Target Hasil Akhir</span> Contoh Live (<code>muhammadhaerul.tech</code>) + 4 Area Cek Merah</h2>
  <div class="fig-box">
    <div class="ss-wrap" style="width:520px; height:238px; margin:0 auto;">
      <img src="assets/P01/ref_haerul_hero.png" alt="Screenshot Target Hasil Akhir muhammadhaerul.tech dengan 4 tanda merah" style="width:calc(100% + 12px); max-width:none; height:100%; object-fit:cover; object-position:left top; display:block;" />
      <svg class="overlay" viewBox="0 0 600 300" preserveAspectRatio="none">
        <defs>
          <marker id="r0" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M 0 1 L 9 5 L 0 9 z" fill="#EA4335"/>
          </marker>
        </defs>
        <rect x="244" y="64" width="118" height="19" rx="5" fill="rgba(234,67,53,0.10)" stroke="#EA4335" stroke-width="2" stroke-dasharray="4 2.5"/>
        <rect x="14" y="61" width="144" height="24" rx="12" fill="#EA4335"/>
        <text x="86" y="76.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">1. Role Spesifik</text>
        <path d="M 160 73 L 238 73" stroke="#EA4335" stroke-width="2.4" marker-end="url(#r0)"/>

        <rect x="132" y="89" width="344" height="94" rx="9" fill="rgba(234,67,53,0.05)" stroke="#EA4335" stroke-width="2" stroke-dasharray="5 3"/>
        <rect x="444" y="47" width="142" height="24" rx="12" fill="#EA4335"/>
        <text x="515" y="62.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">2. Tagline Kuat</text>
        <path d="M 498 72 Q 492 84 479 95" fill="none" stroke="#EA4335" stroke-width="2.4" marker-end="url(#r0)"/>

        <rect x="135" y="255" width="340" height="29" rx="14" fill="rgba(234,67,53,0.10)" stroke="#EA4335" stroke-width="2" stroke-dasharray="4 2.5"/>
        <rect x="14" y="214" width="118" height="24" rx="12" fill="#EA4335"/>
        <text x="73" y="229.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">3. Bukti Jujur</text>
        <path d="M 76 239 Q 84 268 130 269" fill="none" stroke="#EA4335" stroke-width="2.4" marker-end="url(#r0)"/>

        <rect x="255" y="193" width="98" height="54" rx="10" fill="rgba(234,67,53,0.10)" stroke="#EA4335" stroke-width="2" stroke-dasharray="4 2.5"/>
        <rect x="426" y="207" width="160" height="24" rx="12" fill="#EA4335"/>
        <text x="506" y="222.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">4. CTA Button + Links</text>
        <path d="M 424 219 L 358 219" stroke="#EA4335" stroke-width="2.4" marker-end="url(#r0)"/>
      </svg>
    </div>
    <div class="fig-cap"><span><strong>Target Akhir:</strong> Link live <code>https://yourname.vercel.app</code> dengan 7 sections lengkap (0 Lorem Ipsum &amp; 0 secrets).</span></div>
  </div>

  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 1 / 11 &middot; Persiapan</span></div>
</div>

<!-- ============================ PAGE 2: STEP 1A (AKSI & SS) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 1: Start Wizard &amp; Design Selection</span>
    <span class="pg-tag blue">Tahap 1 / 7 &middot; Aksi &amp; Tampilan</span>
  </div>

  <div class="card blue">
    <div class="ct">Aksi yang Harus Kamu Lakukan di Step 1</div>
    <ol class="steps">
      <li><strong>Buat Folder di Laptop:</strong> Buat folder baru bernama <code>portfolio</code>, lalu buat subfolder <code>assets</code> di dalamnya (<code>portfolio/assets/</code>).</li>
      <li><strong>Buka Aplikasi Gen AI:</strong> Login ke <strong>ChatGPT</strong>, <strong>Gemini</strong>, atau <strong>Claude</strong>, lalu klik <em>New Chat</em>.</li>
      <li><strong>Copy &amp; Kirim Master Prompt:</strong> Salin seluruh teks <strong>Master Prompt</strong> di <strong>Halaman 3</strong> lalu tempel ke chat AI. Pastikan AI mulai bertanya dan <strong>BELUM menulis kode</strong>!</li>
      <li><strong>Jawab 3 Kelompok Desain:</strong>
        <ul>
          <li><strong>Kelompok 1:</strong> Visual Style, Color Palette, Font, &amp; Layout.</li>
          <li><strong>Kelompok 2:</strong> Card &amp; Button style, Profile Avatar, &amp; Hover Animation.</li>
          <li><strong>Kelompok 3:</strong> Color Theme (Light/Dark), Language (ID/EN), &amp; Sticky Header.</li>
        </ul>
      </li>
    </ol>
  </div>

  <h2><span class="badge b-red">Screenshot Tahapan</span> Tampilan Chat AI Step 1 + Tanda Merah</h2>
  <div class="fig-box">
    {SVG_SS_STEP1_CHAT}
    <div class="fig-cap">
      <span><strong>Tanda Merah ①②③:</strong> ① Paste Master Prompt dari Hal. 3 &middot; ② AI wajib bertanya dulu (0 kode) &middot; ③ Jawab dengan pilihanmu / preset.</span>
    </div>
  </div>

  <h2><span class="badge b-blue">Ilustrasi Tahapan</span> 10 Dimensi Pilihan Desain (A–J)</h2>
  <div class="fig-box">
    <img src="assets/P01/ho_step1_wizard.png" alt="Ilustrasi 10 Dimensi Design Selection Step 1" class="fig-img" style="max-height:175px; object-fit:contain;" />
    <div class="fig-cap"><span>AI merangkum 10 dimensi di atas menjadi 3 kelompok pertanyaan santai — kamu tidak perlu menghafalnya!</span></div>
  </div>

  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 2 / 11 &middot; STEP 1 (Aksi)</span></div>
</div>

<!-- ============================ PAGE 3: STEP 1B (MASTER PROMPT) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 1 (Lanjutan): Master Prompt &amp; Preset Cepat</span>
    <span class="pg-tag blue">Tahap 1 / 7 &middot; Prompt Siap Copy</span>
  </div>

  <h2 style="margin-top:0;"><span class="badge b-dark">Prompt Utama Step 1</span> Copy Seluruh Kotak Ini ke Chat AI</h2>
  <pre>{html_lib.escape(WIZARD_PROMPT_FULL)}</pre>

  <h2><span class="badge b-green">Preset Cepat</span> Bingung Memilih Desain? Balas dengan Prompt Ini!</h2>
  <div class="prompt-box green">
    <div class="pt">Prompt Balasan Cepat Step 1 — Acuan Benchmark <code>muhammadhaerul.tech</code></div>
    <div class="pc">&ldquo;Untuk Phase 1 saya pilih preset profesional:<br/>
    1) Visual Style Clean Minimal, Color Palette Ocean Blue (#1A73E8) dengan latar bersih, Font Modern Sans (Poppins + Inter), Layout Split Hero.<br/>
    2) Rounded Card + Pill Button, Profile Avatar lingkaran (dengan fallback Initial Avatar), Subtle Hover Animation.<br/>
    3) Color Theme Light &amp; Dark Mode, bahasa Indonesia/English natural, dan Sticky Header Navbar.<br/>
    Silakan lanjut ke Phase 2!&rdquo;</div>
  </div>

  <div class="callout green">
    <strong>Cek Selesai Step 1 sebelum lanjut ke Halaman 4 (Step 2):</strong><br/>
    &#9744; Folder <code>portfolio/assets/</code> sudah dibuat di laptop.<br/>
    &#9744; 3 kelompok desain sudah dipilih &amp; dijawab di chat AI.<br/>
    &#9744; AI <strong>belum menulis kode</strong> dan sekarang meminta data asli Phase 2.
  </div>

  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 3 / 11 &middot; STEP 1 (Prompt)</span></div>
</div>

<!-- ============================ PAGE 4: STEP 2 (FORMULIR A-D) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 2: Foto &amp; Formulir Data Asli (A–D)</span>
    <span class="pg-tag red">Tahap 2 / 7 &middot; 0 Lorem Ipsum &middot; 0 Secrets</span>
  </div>

  <div class="card red">
    <div class="ct">Aksi yang Harus Kamu Lakukan di Step 2</div>
    <ol class="steps">
      <li><strong>Simpan Foto Profil:</strong> Taruh 1 foto profil tajam ke <code>portfolio/assets/foto.jpg</code> (wajib <strong>huruf kecil semua tanpa spasi</strong>!). Belum ada foto? Tulis <code>Gunakan Initial Avatar</code>.</li>
      <li><strong>Isi Formulir A–D:</strong> Buka file <code>Formulir - Data Portfolio.md</code>, lalu isi data aslimu di 4 bagian: <strong>A. Profile &amp; Educations</strong>, <strong>B. Experiences &amp; Skills</strong>, <strong>C. Projects (min. 2–3)</strong>, &amp; <strong>D. Awards, Certs &amp; Target</strong>.</li>
      <li><strong>Cek Privasi &amp; NDA:</strong> Pastikan <strong>0 password / API key / NIK</strong>, &amp; pakai <em>Sample / Dummy Data</em> untuk proyek kantor ber-NDA.</li>
      <li><strong>Kirim ke Chat AI:</strong> Tempel <strong>Prompt Pengantar Step 2</strong> di bawah beserta isi formulirmu ke chat AI.</li>
    </ol>
  </div>

  <h2><span class="badge b-dark">Prompt Step 2</span> Tempel Tepat di Atas Isi <code>Formulir - Data Portfolio.md</code></h2>
  <div class="prompt-box red">
    <div class="pc">&ldquo;Ini data asli saya untuk Phase 2 (Bagian A–D untuk 7 Essential Sections). Gunakan HANYA fakta di bawah ini &mdash; DILARANG mengarang angka atau Lorem Ipsum. Kosongkan field yang tidak saya isi. Jangan tulis kode dulu &mdash; tampilkan ringkasan Phase 3 agar saya cek!&rdquo;<br/><em>[Tempel seluruh isi Formulir - Data Portfolio.md kamu di sini]</em></div>
  </div>

  <h2><span class="badge b-red">Screenshot Target</span> Hasil Data Form B &amp; C di Website + Tanda Merah</h2>
  <div class="fig-box">
    <div class="g2" style="gap:10px; align-items:center;">
      <div class="ss-wrap" style="border-color:#34A853;">
        <img src="assets/P01/ref_haerul_projects.png" alt="Contoh Tampilan Data Proyek dari Formulir C" style="max-height:146px; object-fit:cover; object-position:top;" />
        <svg class="overlay" viewBox="0 0 320 140" preserveAspectRatio="none">
          <defs><marker id="rp2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="#EA4335"/></marker></defs>
          <rect x="24" y="106" width="272" height="30" rx="5" fill="rgba(234,67,53,0.08)" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2"/>
          <rect x="152" y="12" width="156" height="24" rx="12" fill="#EA4335"/>
          <text x="230" y="27.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9" font-weight="700" fill="#FFFFFF">Form C → Project Cards</text>
          <path d="M 230 38 L 230 101" stroke="#EA4335" stroke-width="2.2" marker-end="url(#rp2)"/>
        </svg>
      </div>
      <div class="ss-wrap" style="border-color:#4285F4;">
        <img src="assets/P01/ref_haerul_skills.png" alt="Contoh Tampilan Data Skills dari Formulir B" style="max-height:146px; object-fit:cover; object-position:top;" />
        <svg class="overlay" viewBox="0 0 320 140" preserveAspectRatio="none">
          <defs><marker id="rs2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M 0 1 L 9 5 L 0 9 z" fill="#EA4335"/></marker></defs>
          <rect x="24" y="96" width="272" height="40" rx="5" fill="rgba(234,67,53,0.08)" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4 2"/>
          <rect x="152" y="12" width="156" height="24" rx="12" fill="#EA4335"/>
          <text x="230" y="27.5" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="9" font-weight="700" fill="#FFFFFF">Form B → Skill Category</text>
          <path d="M 230 38 L 230 91" stroke="#EA4335" stroke-width="2.2" marker-end="url(#rs2)"/>
        </svg>
      </div>
    </div>
    <div class="fig-cap"><span><strong>Real Benchmark SS (Tanda Merah):</strong> Data Bagian B tampil jadi kartu kategori skill (tanpa bar %!) &amp; Bagian C tampil jadi kartu proyek.</span></div>
  </div>

  <div class="callout green">
    <strong>Cek Selesai Step 2:</strong> &#9744; Foto rapi di <code>assets/foto.jpg</code> (atau Initial Avatar) &nbsp;&middot;&nbsp; &#9744; Bagian A–D terkirim jujur (0 secrets) &nbsp;&middot;&nbsp; &#9744; AI menampilkan Ringkasan Rancangan Step 3.
  </div>
  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 4 / 11 &middot; STEP 2</span></div>
</div>

<!-- ============================ PAGE 5: STEP 3 (APPROVE GATE) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 3: Cek Ringkasan Rancangan &amp; Ketik APPROVE</span>
    <span class="pg-tag yellow">Tahap 3 / 7 &middot; Confirmation Gate</span>
  </div>

  <div class="card yellow">
    <div class="ct">Aksi yang Harus Kamu Lakukan di Step 3</div>
    <ol class="steps">
      <li><strong>Baca Ringkasan AI Sebelum Coding Dimulai:</strong> Periksa 4 poin wajib:
        <ul>
          <li><strong>Color &amp; Font:</strong> Warna utama, latar, &amp; font sudah sesuai pilihan Step 1?</li>
          <li><strong>Urutan 7 Essential Sections:</strong> Hero &rarr; Profile &rarr; Educations &rarr; Experiences &rarr; Skills &amp; Projects &rarr; Awards &amp; Certs &rarr; Contact?</li>
          <li><strong>Interactive Features:</strong> Dark/Light Mode toggle, Copy Email button, &amp; responsive layout sudah tercantum?</li>
          <li><strong>100% Data Asli:</strong> Semua biodata &amp; proyek cocok dengan Formulir Step 2 (0 data karangan)?</li>
        </ul>
      </li>
      <li><strong>Kirim 1 Kata Keputusan:</strong> Ketik <code>APPROVE</code> untuk mulai build di Step 4, ketik <code>REVISE: ...</code> jika ingin ubah 1 poin (cuma 10 detik!), atau <code>RESET</code> untuk mengulang Step 1.</li>
    </ol>
  </div>

  <h2><span class="badge b-red">Screenshot Tahapan</span> Tampilan Chat AI Step 3 + Tanda Merah</h2>
  <div class="fig-box">
    {SVG_SS_STEP3_APPROVE}
    <div class="fig-cap"><span><strong>Tanda Merah ①②:</strong> ① Periksa 4 poin di kotak ringkasan hijau &middot; ② Ketik <code>APPROVE</code> untuk membuka Step 4!</span></div>
  </div>

  <h2><span class="badge b-dark">3 Template Prompt Step 3</span> Pilih Salah Satu &amp; Kirim ke Chat AI</h2>
  <div class="prompt-box green">
    <div class="pt">1. Semua Sudah Cocok &rarr; Ketik <code>APPROVE</code> (Buka Step 4 Build!)</div>
    <div class="pc">&ldquo;APPROVE. Semua pilihan color palette, font, urutan 7 essential sections, fitur interaktif, dan data asli saya sudah sesuai. Lanjut ke Phase 4: bangun 3 file static murni (index.html, style.css, script.js) secara LENGKAP tanpa dipotong!&rdquo;</div>
  </div>
  <div class="prompt-box">
    <div class="pt">2. Ingin Ubah 1 Detail Kecil Dulu &rarr; Ketik <code>REVISE</code></div>
    <div class="pc">&ldquo;REVISE: ganti primary color menjadi Emerald Green (#137333) dan gunakan Initial Avatar karena foto belum siap. Tampilkan ulang ringkasan Phase 3 sebelum menulis kode.&rdquo;</div>
  </div>
  <div class="prompt-box red" style="margin-bottom:0;">
    <div class="pt">3. Ingin Ganti Total Konsep Desain &rarr; Ketik <code>RESET</code></div>
    <div class="pc">&ldquo;RESET. Ulangi dari Phase 1 (Design Selection) dari awal, tetap simpan data Formulir Phase 2 saya.&rdquo;</div>
  </div>

  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 5 / 11 &middot; STEP 3</span></div>
</div>

<!-- ============================ PAGE 6: STEP 4 (STATIC BUILD & PREVIEW) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 4: Simpan 3 File Static &amp; Preview Lokal</span>
    <span class="pg-tag blue">Tahap 4 / 7 &middot; HTML + CSS + JS</span>
  </div>

  <div class="card blue">
    <div class="ct">Aksi yang Harus Kamu Lakukan di Step 4</div>
    <ol class="steps">
      <li><strong>Tunggu AI Menulis 3 File Murni:</strong> Pastikan hanya ada <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> (<strong>0</strong> React, Next.js, Tailwind CLI, atau <code>package.json</code>).</li>
      <li><strong>Simpan ke Folder <code>portfolio/</code> (Pilih 1 Cara):</strong>
        <ul>
          <li><strong>Opsi A (Tercepat — Canvas/Artifacts AI):</strong> Klik tombol <em>Download / Copy</em> pada masing-masing file lalu pindahkan ke <code>portfolio/</code>.</li>
          <li><strong>Opsi B (Manual — Notepad / VS Code):</strong> Paste kode &rarr; <em>Save As</em> (<em>Save as type: All Files</em>) bernama persis <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code>.</li>
        </ul>
      </li>
      <li><strong>Cek Foto &amp; Preview 1-Klik:</strong> Pastikan foto di <code>assets/foto.jpg</code> (huruf kecil), lalu <strong>klik-ganda <code>index.html</code></strong> di File Explorer agar langsung terbuka di Chrome/Edge!</li>
    </ol>
  </div>

  <h2><span class="badge b-red">Screenshot Tahapan</span> Folder <code>portfolio/</code> &amp; Preview Lokal + Tanda Merah</h2>
  <div class="fig-box">
    {SVG_SS_STEP4_FOLDER}
    <div class="fig-cap"><span><strong>Tanda Merah ①②③:</strong> ① Wajib bernama <code>index.html</code> &middot; ② Foto huruf kecil di <code>assets/</code> &middot; ③ Pastikan 0 <em>Lorem Ipsum</em>!</span></div>
  </div>

  <h2><span class="badge b-dark">Prompt Troubleshoot Step 4</span> Jika Kode Terpotong / Salah Framework</h2>
  <div class="prompt-box">
    <div class="pt">1. Jika Kode AI Terpotong di Tengah Jalan</div>
    <div class="pc">&ldquo;Kode [index.html / style.css / script.js] tadi masih terpotong. Kirim ulang file tersebut secara LENGKAP dari baris pertama sampai terakhir tanpa menyingkat bagian mana pun (&lsquo;...&rsquo;), memakai 100% data asli saya.&rdquo;</div>
  </div>
  <div class="prompt-box red">
    <div class="pt">2. Jika AI Terlanjur Memakai React / Tailwind / npm</div>
    <div class="pc">&ldquo;Stop, jangan pakai React, Next.js, Tailwind CDN/CLI, atau npm. Ubah seluruh portfolio ini menjadi PURE STATIC 3 file saja: index.html, style.css (CSS native), dan script.js (Vanilla JS) agar langsung bisa dibuka klik-ganda.&rdquo;</div>
  </div>

  <div class="callout green" style="margin-top:8px;">
    <strong>Cek Selesai Step 4:</strong> &#9744; 3 file + folder <code>assets/</code> rapi di <code>portfolio/</code> &nbsp;&middot;&nbsp; &#9744; Klik-ganda <code>index.html</code> menampilkan 7 sections dengan data aslimu!
  </div>
  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 6 / 11 &middot; STEP 4</span></div>
</div>

<!-- ============================ PAGE 7: STEP 5A (DEVTOOLS & MULTI-DEVICE) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 5: Uji Responsive (Laptop, iPad, Mobile) &amp; PWA</span>
    <span class="pg-tag">Tahap 5 / 7 &middot; F12 DevTools</span>
  </div>

  <div class="card green">
    <div class="ct">Aksi yang Harus Kamu Lakukan di Step 5</div>
    <ol class="steps">
      <li><strong>Buka DevTools F12:</strong> Di tab Chrome/Edge tempat <code>index.html</code> terbuka, tekan <code>F12</code> &rarr; buka tab <strong>Console</strong> (target: <strong>0 error merah</strong>!).</li>
      <li><strong>Uji 3 Ukuran Perangkat:</strong> Klik ikon HP/Tablet (<em>Toggle Device Toolbar</em>) lalu cek berurutan:
        <ul>
          <li><strong>Laptop (<code>1280px</code>):</strong> 3-column project grid, navbar lengkap, Hero langsung terbaca.</li>
          <li><strong>iPad / Tablet (<code>768px</code>):</strong> 2-column grid adaptif, nyaman disentuh &amp; dibaca.</li>
          <li><strong>Mobile iPhone SE (<code>375px</code>):</strong> 1-column grid, <strong>0 horizontal overflow</strong> (tidak geser samping!).</li>
        </ul>
      </li>
      <li><strong>Cek Interaksi &amp; PWA:</strong> Coba klik Dark Mode toggle, Copy Email, &amp; link navigasi. Opsional: jalankan <strong>Prompt #6 (Hal. 8)</strong> untuk menambah <code>manifest.json</code> agar <strong>PWA-ready</strong> (bisa <em>Add to Home Screen</em>!).</li>
      <li><strong>Fix Bug Tanpa Coding (1 Prompt = 1 Fokus):</strong> Ambil <strong>screenshot</strong> 1 bagian yang salah &rarr; tempel ke chat AI &rarr; gunakan salah satu dari <strong>6 Prompt di Halaman 8</strong>!</li>
    </ol>
  </div>

  <h2><span class="badge b-red">Screenshot Tahapan</span> Chrome DevTools (<code>F12</code>) + Tanda Merah</h2>
  <div class="fig-box">
    {SVG_SS_STEP5_DEVTOOLS}
    <div class="fig-cap"><span><strong>Tanda Merah ①②③:</strong> ① Ikon Device Mode &middot; ② Uji berurutan 1280px, 768px, 375px &middot; ③ Wajib 0 Error Merah di Console!</span></div>
  </div>

  <h2><span class="badge b-blue">Target Multi-Device + PWA</span> Adaptasi Grid di 3 Ukuran Layar</h2>
  <div class="fig-box">
    <img src="assets/P01/ho_step5_qa.png" alt="Ilustrasi Laptop 1280px, iPad 768px, Mobile 375px dan PWA QA" class="fig-img" style="max-height:152px; object-fit:contain;" />
  </div>

  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 7 / 11 &middot; STEP 5 (Uji F12)</span></div>
</div>

<!-- ============================ PAGE 8: STEP 5B (6 DEBUGGING PROMPTS) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 5 (Lanjutan): 6 Prompt Debugging &amp; Polish</span>
    <span class="pg-tag">Tahap 5 / 7 &middot; 1 Prompt = 1 Fokus</span>
  </div>

  <div class="callout yellow" style="margin-top:0; margin-bottom:12px;">
    <strong>Aturan Emas Fix Bug:</strong> Selalu tempel <strong>screenshot</strong> bagian yang bermasalah ke chat AI, kirim <strong>1 prompt fokus di bawah</strong> (jangan gabung 5 perbaikan sekaligus!), dan akhiri dengan <em>&ldquo;Jangan ubah Hero &amp; color palette!&rdquo;</em>
  </div>

  <div class="prompt-box">
    <div class="pt">1. Fix Mobile Horizontal Overflow (375px) &amp; iPad Grid (768px) &nbsp;&bull;&nbsp; Target: <code>style.css</code></div>
    <div class="pc">&ldquo;Di layar Mobile 375px, project card &amp; navbar masih horizontal overflow. Perbaiki style.css agar Laptop 1280px = 3 kolom, iPad 768px = 2 kolom, dan Mobile 375px = 1 kolom rapi (padding 16px, 0 horizontal overflow). Jangan ubah Hero &amp; color palette.&rdquo;</div>
  </div>

  <div class="prompt-box">
    <div class="pt">2. Fix Profile Photo Gepeng / Tidak Muncul &nbsp;&bull;&nbsp; Target: <code>index.html</code> + <code>style.css</code></div>
    <div class="pc">&ldquo;Foto profil terlihat gepeng / tidak muncul. Gunakan path relatif &lsquo;assets/foto.jpg&rsquo; (huruf kecil semua), ukuran 220x220px, object-fit: cover, object-position: top, dan tambahkan fallback Initial Avatar jika gambar gagal dimuat.&rdquo;</div>
  </div>

  <div class="prompt-box">
    <div class="pt">3. Perbaiki Kontras Teks Light &amp; Dark Mode (WCAG AA) &nbsp;&bull;&nbsp; Target: <code>style.css</code></div>
    <div class="pc">&ldquo;Beberapa teks deskripsi dan button terasa pudar. Perbaiki color token teks di style.css agar kontrasnya tajam (min. 4.5:1) di Light maupun Dark Mode. Jangan ubah struktur HTML &amp; urutan 7 sections.&rdquo;</div>
  </div>

  <div class="prompt-box">
    <div class="pt">4. Tambah Dark / Light Mode Toggle Button &nbsp;&bull;&nbsp; Target: <code>script.js</code></div>
    <div class="pc">&ldquo;Tambahkan Dark/Light Mode toggle button di Header Navbar memakai CSS variables dan simpan pilihan di localStorage agar tidak reset saat halaman di-refresh.&rdquo;</div>
  </div>

  <div class="prompt-box">
    <div class="pt">5. Tambah Button Copy Email (1-Klik) &nbsp;&bull;&nbsp; Target: <code>script.js</code></div>
    <div class="pc">&ldquo;Tambahkan button &lsquo;Copy Email&rsquo; di section Contact memakai navigator.clipboard.writeText. Saat diklik, ubah label button menjadi &lsquo;Email Copied!&rsquo; selama 2 detik.&rdquo;</div>
  </div>

  <div class="prompt-box green">
    <div class="pt">6. Tab Title, Open Graph &amp; PWA Ready &nbsp;&bull;&nbsp; Target: <code>index.html</code> + <code>manifest.json</code></div>
    <div class="pc">&ldquo;Ubah &lt;title&gt; dengan nama &amp; role saya (bukan Document), tambahkan meta description, Open Graph tags (og:title, og:description), favicon SVG, serta manifest.json sederhana agar website portfolio ini PWA-ready (bisa Add to Home Screen di HP/iPad).&rdquo;</div>
  </div>

  <div class="callout green" style="margin-top:8px;">
    <strong>Cek Selesai Step 5:</strong> &#9744; 1280/768/375px mulus (0 overflow) &nbsp;&middot;&nbsp; &#9744; 0 Console error &nbsp;&middot;&nbsp; &#9744; Dark Mode, Copy Email, &amp; foto tajam.
  </div>
  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 8 / 11 &middot; STEP 5 (Prompts)</span></div>
</div>

<!-- ============================ PAGE 9: STEP 6 (GITHUB UPLOAD) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 6: Audit Privasi &amp; Upload Aman ke GitHub</span>
    <span class="pg-tag red">Tahap 6 / 7 &middot; Root Repo</span>
  </div>

  <h2 style="margin-top:0;"><span class="badge b-red">Cek Wajib Sebelum Upload</span> Audit Cepat 3 Hal Keamanan</h2>
  <table>
    <thead>
      <tr><th style="width:24%;">Aspek Cek</th><th style="width:37%;">&#10005; Hapus Sebelum Upload</th><th style="width:39%;">&#10003; Aman Dipublikasikan</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>1. Privasi &amp; Secrets</strong></td><td>Password, API key, <code>.env</code>, NIK, alamat rumah, WA pribadi.</td><td>Email kerja, LinkedIn, GitHub, &amp; nama kota saja.</td></tr>
      <tr><td><strong>2. NDA &amp; Fakta</strong></td><td>&ldquo;Sales PT X Rp 4,2 M&rdquo; / angka karangan AI.</td><td>&ldquo;Sales Dashboard (Sample Data)&rdquo; + hasil asli.</td></tr>
      <tr><td><strong>3. Hak Cipta Aset</strong></td><td>Foto acak Google ber-watermark.</td><td>Foto sendiri, <strong>Unsplash</strong>, <strong>Lucide</strong>, / <em>Initial Avatar</em>.</td></tr>
    </tbody>
  </table>

  <div class="card blue" style="margin-top:11px;">
    <div class="ct">Aksi yang Harus Kamu Lakukan di Step 6</div>
    <ol class="steps">
      <li><strong>Buat Public Repo Baru:</strong> Login <code>github.com</code> &rarr; klik <code>+</code> &rarr; <em>New repository</em> &rarr; nama <code>portfolio</code> &rarr; pilih <strong>Public</strong> &rarr; klik <strong>Create repository</strong>.</li>
      <li><strong>Upload File (Opsi 1 Pemula &#9733;):</strong> Klik <em>uploading an existing file</em> (atau <em>Add file &rarr; Upload files</em>) &rarr; blok <strong>isi folder <code>portfolio/</code></strong> (<code>index.html</code>, <code>style.css</code>, <code>script.js</code>, <code>assets/</code>) &rarr; drag ke browser &rarr; klik <strong>Commit changes</strong>.</li>
      <li><strong>Verifikasi Root Repo:</strong> Pastikan <code>index.html</code> tampil langsung di halaman depan repo (<code>github.com/yourname/portfolio/index.html</code>), bukan di dalam subfolder ganda!</li>
    </ol>
  </div>

  <h2><span class="badge b-red">Screenshot Tahapan</span> Halaman GitHub Repository + Tanda Merah</h2>
  <div class="fig-box">
    {SVG_SS_STEP6_GITHUB}
    <div class="fig-cap"><span><strong>Tanda Merah ①②:</strong> ① Upload lewat <em>Add file &rarr; Upload files</em> &middot; ② Cek <code>index.html</code> langsung di root repo (Anti 404)!</span></div>
  </div>

  <div class="g2" style="margin-top:10px;">
    <div class="prompt-box" style="margin-bottom:0;">
      <div class="pt">Prompt Audit Privasi (Kirim ke AI)</div>
      <div class="pc">&ldquo;Audit index.html, style.css, &amp; script.js sebelum upload GitHub: cek 0 API key, 0 password, 0 nomor pribadi, &amp; semua foto huruf kecil.&rdquo;</div>
    </div>
    <div class="prompt-box green" style="margin-bottom:0;">
      <div class="pt">Opsi 2 — Git CLI (Opsional)</div>
      <div class="pc">git init &amp;&amp; git status<br/>git add index.html style.css script.js assets/<br/>git commit -m &quot;Initial portfolio&quot;<br/>git branch -M main &amp;&amp; git push -u origin main</div>
    </div>
  </div>

  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 9 / 11 &middot; STEP 6</span></div>
</div>

<!-- ============================ PAGE 10: STEP 7A (VERCEL DEPLOY) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 7: Deploy Gratis ke Vercel (30 Detik Live!)</span>
    <span class="pg-tag">Tahap 7 / 7 &middot; HTTPS Gratis</span>
  </div>

  <div class="card green">
    <div class="ct">Aksi yang Harus Kamu Lakukan di Step 7</div>
    <ol class="steps">
      <li><strong>Login Vercel:</strong> Buka <code>vercel.com</code> &rarr; klik <em>Continue with GitHub</em> agar akunmu langsung tersambung.</li>
      <li><strong>Import Repository:</strong> Klik <strong>Add New &rarr; Project</strong> &rarr; cari repo <code>portfolio</code> &rarr; klik tombol <strong>Import</strong>.</li>
      <li><strong>Atur Project Name &amp; 3 Setting Wajib:</strong>
        <ul>
          <li>Ubah <strong>Project Name</strong> menjadi <code>yourname</code> &rarr; URL bersih: <code>https://yourname.vercel.app</code>.</li>
          <li>Pastikan <strong>Framework Preset: <code>Other</code></strong>, <strong>Build Command: <em>kosong</em></strong>, dan <strong>Output Directory: <code>./</code></strong>.</li>
        </ul>
      </li>
      <li><strong>Klik Deploy &amp; Uji di HP:</strong> Tunggu ~30 detik sampai muncul status <strong>LIVE!</strong> Lalu buka link-nya di mode <strong>Incognito HP sendiri</strong>!</li>
    </ol>
  </div>

  <h2><span class="badge b-red">Screenshot Tahapan</span> Halaman Vercel Configure Project + Tanda Merah</h2>
  <div class="fig-box">
    {SVG_SS_STEP7_VERCEL}
    <div class="fig-cap"><span><strong>Tanda Merah ①②③:</strong> ① Project Name = <code>yourname</code> &middot; ② Preset <code>Other</code>, Build kosong, Output <code>./</code> &middot; ③ Klik <strong>Deploy</strong>!</span></div>
  </div>

  <div class="callout red" style="margin-top:11px;">
    <strong>Anti Error 404 di Vercel (Linux Case-Sensitive):</strong> File utama wajib bernama <code>index.html</code> di root repo &amp; seluruh nama file foto wajib <strong>huruf kecil semua</strong> (<code>assets/foto.jpg</code>, bukan <code>Foto.JPG</code>)!
  </div>

  <div class="prompt-box red" style="margin-top:10px; margin-bottom:0;">
    <div class="pt">Prompt Troubleshoot Step 7 — Jika Muncul Error 404 / Foto Tidak Muncul Setelah Deploy</div>
    <div class="pc">&ldquo;Setelah deploy di Vercel, muncul Error 404 / foto profil tidak muncul. Tolong cek semua path href &amp; src di index.html dan style.css agar memakai path relatif huruf kecil semua (tanpa C:/ atau huruf kapital).&rdquo;</div>
  </div>

  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 10 / 11 &middot; STEP 7 (Deploy)</span></div>
</div>

<!-- ============================ PAGE 11: STEP 7B (CHECKLIST & NEXT ACTION) ============================ -->
<div class="page">
  <div class="pg-head">
    <span class="pg-title">STEP 7 (Penutup): Checklist Web Portfolio &amp; Next Action</span>
    <span class="pg-tag">Final Quality Check (6/6)</span>
  </div>

  <h2 style="margin-top:0;"><span class="badge b-green">Wajib Cek 6/6</span> Checklist Web Portfolio Sebelum Share Link</h2>
  <p style="margin:0 0 10px; font-size:9.8pt; color:#3C4043;">Buka link <code>https://yourname.vercel.app</code> di mode <strong>Incognito HP sendiri</strong>, lalu centang ke-6 poin wajib ini sebelum dibagikan ke HR / klien:</p>

  <div class="chk-grid" style="gap:11px;">
    <div class="chk-item" style="padding:12px 14px;">
      <strong>&#9744; 1. 10 Detik Pertama Jelas</strong><br/>
      Nama, role/target karier, tagline kuat, &amp; CTA button langsung terbaca di Hero Section tanpa perlu scroll.
    </div>
    <div class="chk-item" style="padding:12px 14px;">
      <strong>&#9744; 4. Visual &amp; Tab Title Rapi</strong><br/>
      Foto tajam (tidak gepeng), kontras Light &amp; Dark Mode aman, &amp; <code>&lt;title&gt;</code> tab browser sudah namamu (bukan <code>Document</code>).
    </div>
    <div class="chk-item" style="padding:12px 14px;">
      <strong>&#9744; 2. 100% Data Asli</strong><br/>
      Bersih dari <em>Lorem Ipsum</em> &amp; angka karangan; proyek kantor ber-NDA sudah memakai data dummy / simulasi.
    </div>
    <div class="chk-item" style="padding:12px 14px;">
      <strong>&#9744; 5. Mulus di Multi-Device (Incognito HP)</strong><br/>
      Dibuka langsung di Incognito HP sendiri &mdash; 0 horizontal overflow, layout rapi, &amp; 0 Console error.
    </div>
    <div class="chk-item" style="padding:12px 14px;">
      <strong>&#9744; 3. Aman untuk Publik</strong><br/>
      0 password, 0 API key, 0 file <code>.env</code>, &amp; 0 nomor/alamat rumah pribadi di GitHub maupun halaman live.
    </div>
    <div class="chk-item" style="padding:12px 14px;">
      <strong>&#9744; 6. Link Live &amp; Button Aktif</strong><br/>
      URL <code>https://yourname.vercel.app</code>, LinkedIn, GitHub, Dark Mode toggle, &amp; button Copy Email semua berfungsi!
    </div>
  </div>

  <div class="fig-box" style="margin-top:14px;">
    <img src="assets/P01/ho_step7_vercel.png" alt="Target Akhir Portfolio Officially Live di Vercel" class="fig-img" style="max-height:155px; object-fit:contain;" />
  </div>

  <h2><span class="badge b-blue">Next Action</span> Sudah Lulus 6/6? Lakukan 3 Hal Ini Sekarang!</h2>
  <div class="card blue">
    <ol class="steps">
      <li><strong>Pasang Link Live di 3 Tempat Strategis:</strong> Tempel <code>https://yourname.vercel.app</code> di <strong>Header CV</strong>, <strong>LinkedIn Featured Section</strong>, &amp; <strong>Bio media sosial profesional</strong>.</li>
      <li><strong>Simpan 2 Dokumen Pendamping Ini:</strong> Simpan <code>Guideline - Web Portfolio with AI.pdf</code> &amp; <code>Formulir - Data Portfolio.md</code> agar mudah update portfoliomu kapan saja.</li>
      <li><strong>Update Proyek Baru dalam 1 Menit (Auto-Deploy):</strong> Tiap selesai membuat proyek baru, minta AI menambahkan 1 kartu proyek di <code>index.html</code> &rarr; upload ke repo GitHub &rarr; link live Vercel otomatis ikut ter-update!</li>
    </ol>
  </div>

  <div class="foot"><span>Guideline Eksekusi Step 1–7 — Building Website Portfolio with AI</span><span>Halaman 11 / 11 &middot; Selesai &amp; LIVE!</span></div>
</div>

</body>
</html>
"""


def main() -> None:
    MAT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Formulir - Data Portfolio.md
    out_md = MAT_DIR / "Formulir - Data Portfolio.md"
    out_md.write_text(FORMULIR_DATA_PORTFOLIO_MD.strip() + "\n", encoding="utf-8")

    # 2. Guideline - Web Portfolio with AI.pdf (atomic export via Chrome Headless)
    tmp_html = MAT_DIR / "_tmp_guideline.html"
    tmp_pdf = MAT_DIR / "_tmp_Guideline - Web Portfolio with AI.pdf"
    out_pdf = MAT_DIR / "Guideline - Web Portfolio with AI.pdf"
    tmp_html.write_text(GUIDELINE_HTML, encoding="utf-8")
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

    print(f"Guideline & Formulir siap: {out_pdf.name}, {out_md.name}")


if __name__ == "__main__":
    main()
