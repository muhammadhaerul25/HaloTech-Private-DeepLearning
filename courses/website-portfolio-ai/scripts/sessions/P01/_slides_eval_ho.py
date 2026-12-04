"""Slides 21-34 for Building Website Portfolio with AI: 3 Quick Quizzes (4 options · 1.5m each = 4.5m), 6 Essential Free Tools (0.0m), 7-Phase Live Hands-On & Closing (75.0m)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from _svg_illustrations import (  # noqa: E402
    SVG_LOGO_BENCHMARK,
    SVG_LOGO_GENAI_ROW,
    SVG_LOGO_GITHUB,
    SVG_LOGO_PLAYBOOK,
    SVG_LOGO_VERCEL,
    SVG_QUIZ1_JS,
    SVG_QUIZ2_ORDER,
    SVG_QUIZ2_ORDER_Q,
    SVG_QUIZ3_DEPLOY,
    SVG_QUIZ3_DEPLOY_Q,
)
from core.html_shell import (  # noqa: E402
    make_closing_slide,
    make_cover_roadmap_slide,
    make_handson_step_slide,
    make_qa_slide,
    make_summary_3pillars_slide,
)


def build_eval_and_ho_slides(footer: str) -> list[str]:
    slides: list[str] = []

    # =========================================================================
    # S21–S23 · QUICK QUIZ 1–3 (4 OPTIONS EACH · 3 × 1.5m = 4.5m)
    # =========================================================================
    quizzes = [
        {
            "id": "quiz1", "idx": 1, "bar": "blue", "ok": "C",
            "kicker": "QUIZ 1/3 (4 OPTIONS) &middot; BAB 1: HTML, CSS &amp; JS",
            "title": 'Membedakan <span class="hl-blue">HTML, CSS &amp; JavaScript</span>',
            "q": "Kamu ingin menambahkan tombol <strong>'Salin Email'</strong> yang saat diklik memunculkan notif <em>'Email Disalin!'</em> selama 2 detik. File mana yang menjalankan aksi klik tersebut?",
            "choices": [
                "A. index.html",
                "B. style.css",
                "C. script.js",
                "D. assets/foto.jpg",
            ],
            "ans": "<strong>Jawaban: C (<code>script.js</code>).</strong> HTML menyiapkan tombolnya, CSS mengatur warna &amp; bentuknya, sedangkan <strong>JavaScript (<code>script.js</code>)</strong> menjalankan aksi salin email &amp; notifikasinya saat diklik!",
            "vq": SVG_QUIZ1_JS + '<div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.6px; padding:10px;">Klik <code>Salin Email</code> &rarr; notif <strong>&ldquo;Email Disalin!&rdquo;</strong><br/><span style="color:#5F6368; font-size:10.6px;">File mana yang bertugas?</span></div>',
            "va": SVG_QUIZ1_JS + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px;"><strong>&#10003; JavaScript (script.js)!</strong> Menangani semua aksi klik: Dark Mode, Salin Email, &amp; filter proyek.</div>',
            "dt": "Quiz 1/3 — HTML, CSS & JavaScript",
        },
        {
            "id": "quiz2", "idx": 2, "bar": "red", "ok": "B",
            "kicker": "QUIZ 2/3 (4 OPTIONS) &middot; BAB 2: DESIGN WIZARD",
            "title": 'Urutan Wajib <span class="hl-red">Phase 1 &rarr; Phase 4</span>',
            "q": "Dalam <strong>Interactive Design Wizard</strong>, urutan yang BENAR sebelum AI mulai membuat file website (Phase 4) adalah...",
            "choices": [
                "A. Langsung coding dulu &rarr; baru pilih warna &amp; isi biodata di akhir",
                "B. Pilih Desain (Phase 1) &rarr; Isi Data Asli (Phase 2) &rarr; Cek Ringkasan &amp; ketik APPROVE (Phase 3)",
                "C. Isi Data Asli dulu &rarr; langsung publish ke Vercel &rarr; baru pilih gaya desain",
                "D. Minta AI mengarang biodata &amp; membangun website tanpa tahap persetujuan",
            ],
            "ans": "<strong>Jawaban: B!</strong> Memilih desain dulu (Phase 1), mengirim data asli (Phase 2), dan menyetujui ringkasan dengan <code>APPROVE</code> (Phase 3) mencegah hasil acak &amp; teks <em>Lorem Ipsum</em>!",
            "vq": SVG_QUIZ2_ORDER_Q + '<div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-family:var(--font-code); font-size:11.6px; font-weight:700; padding:10px;">Phase 1 (?) &rarr; Phase 2 (?) &rarr; Phase 3 (?) &rarr; Build</div>',
            "va": SVG_QUIZ2_ORDER + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px;"><strong>&#10003; Desain &rarr; Data Asli &rarr; APPROVE!</strong> Kalau mau ganti warna saja di Phase 3, cukup ketik <code>REVISE</code>.</div>',
            "dt": "Quiz 2/3 — Urutan Phase 1 sampai Phase 4",
        },
        {
            "id": "quiz3", "idx": 3, "bar": "green", "ok": "A",
            "kicker": "QUIZ 3/3 (4 OPTIONS) &middot; BAB 3: CEK HP &amp; VERCEL LIVE",
            "title": 'Setting Wajib <span class="hl-green">Vercel Static Deploy</span>',
            "q": "Setelah lolos uji HP <code>375px</code> (<code>F12</code>) dan upload ke GitHub, setting mana yang BENAR saat deploy ke <strong>Vercel (Phase 7)</strong>?",
            "choices": [
                "A. Framework Preset: Other, Build Command: kosong, Output Directory: ./ (berisi index.html)",
                "B. Framework Preset: Next.js, Build Command: npm run build, Output Directory: .next",
                "C. Framework Preset: Other, tetapi file halaman utama dinamai home.html",
                "D. Framework Preset: Vite, Build Command: vite build, Output Directory: dist/",
            ],
            "ans": "<strong>Jawaban: A!</strong> Untuk static website HTML/CSS/JS di Vercel: pilih preset <code>Other</code>, kosongkan Build Command, pastikan <code>index.html</code> di root (<code>./</code>), &amp; pakai nama file huruf kecil semua!",
            "vq": SVG_QUIZ3_DEPLOY_Q + '<div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-family:var(--font-code); font-size:11px; padding:10px;">Vercel Import: Preset = ? | Build = ? | Output = ?</div>',
            "va": SVG_QUIZ3_DEPLOY + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px;"><strong>&#10003; Preset: Other &middot; Build: kosong &middot; Output: ./ (index.html)!</strong> 30 detik langsung Live HTTPS!</div>',
            "dt": "Quiz 3/3 — Setting Wajib Vercel Static Deploy",
        },
    ]

    for q in quizzes:
        slides.append(
            make_qa_slide(
                qa_id=q["id"], qa_num=q["idx"], kicker=q["kicker"], title_html=q["title"],
                question_html=q["q"], choices=q["choices"], correct_choice=q["ok"],
                answer_html=q["ans"], vis_q_html=q["vq"], vis_a_html=q["va"],
                footer_label=footer,
                notes=f"Alokasi waktu: 1.5 menit. Quick Quiz {q['idx']}/3 (4 opsi A/B/C/D): beri waktu peserta memilih opsi lalu bahas kunci singkat dengan santai.",
                bar_color=q["bar"], data_title=q["dt"], quiz_progress_idx=q["idx"], quiz_total=3,
            )
        )

    # =========================================================================
    # S27 · COVER BAB 4 — LIVE HANDS-ON 7 PHASES (1.0m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="BAB 4 &middot; LIVE HANDS-ON SESSION &middot; 75 MENIT (+ PENUTUP)",
            title="Hands-On Time: 7-Phase End-to-End Build!",
            description="Saatnya praktik! Kita siapkan 5 tools gratisnya lalu eksekusi 7 langkah berurutan (72m praktik + 3m closing) sampai link HTTPS aktif di Vercel!",
            chips=[
                ("P1", "Pilih Desain (10m)", "Paste prompt &rarr; pilih gaya, warna &amp; layout"),
                ("P2", "Isi Data Asli (10m)", "Isi Formulir A–C &amp; taruh foto di assets/"),
                ("P3", "APPROVE (8m)", "Cek ringkasan desain &rarr; ketik APPROVE"),
                ("P4", "Static Build (12m)", "AI build HTML, CSS, &amp; JS + preview lokal"),
                ("P5", "Cek HP &amp; Fix (12m)", "F12 375px, 0 error Console &amp; poles rapi"),
                ("6–7", "GitHub &rarr; Vercel (17m)", "Upload GitHub (9m) &rarr; Vercel Live (8m)"),
            ],
            grid_3x2=True,
            env_strip="&#128214; Prompt_Playbook_Portfolio_AI.pdf &nbsp;|&nbsp; &#129302; ChatGPT / Gemini / Claude &nbsp;|&nbsp; &#9989; Target: Live HTTPS!",
            footer_label=footer,
            data_title="Cover Bab 4 — Live Hands-On 7 Phases",
            notes="Alokasi waktu: 1.0 menit. Masuk Bab 4 Live Hands-On! Sampaikan gambaran 75 menit praktik: mulai dari mengecek 5 tools gratis di slide berikutnya, lalu lanjut Step 1–7 sampai website portfolio live.",
        )
    )

    # =========================================================================
    # S28 · HANDS-ON PREP — 5 TOOLS & TECH STACK YANG KITA PAKAI (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Hands-On Persiapan — 5 Tools &amp; Tech Stack" data-notes="Alokasi waktu: 2.0 menit. Sebelum mulai Step 1, pastikan peserta sudah membuka 5 tools/bahan utama: (1) muhammadhaerul.tech sebagai referensi, (2) Prompt Playbook, (3) salah satu Aplikasi Gen AI (ChatGPT, Gemini, atau Claude), (4) akun GitHub, dan (5) akun Vercel.">
      <div class="kicker">BAB 4 &middot; PERSIAPAN LIVE HANDS-ON (5 TOOLS &amp; TECH STACK)</div>
      <h2>5 Tools &amp; Tech Stack yang <span class="hl-green">Kita Pakai Hari Ini</span></h2>
      <p class="subtitle">Semua gratis &amp; bisa langsung dibuka lewat browser &mdash; pastikan <strong>5 alat ini siap</strong> sebelum masuk Step 1:</p>

      <div style="display:flex; flex-direction:column; gap:10px; flex:1; min-height:0;">
        <!-- ROW 1: 3 CARDS -->
        <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:11px; flex:1;">
          <a href="https://www.muhammadhaerul.tech/" target="_blank" rel="noopener" class="card surface" style="padding:13px 14px; justify-content:space-between; gap:8px; text-decoration:none; color:inherit; border-top:4px solid #1A73E8; background:#FFFDF5; border-color:#FBBC04;">
            <div style="display:flex; align-items:center; gap:10px;">
              {SVG_LOGO_BENCHMARK}
              <div style="min-width:0;">
                <span class="pill yellow" style="font-size:8.6px; padding:1.5px 7px;">1. REFERENSI UTAMA ★</span>
                <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124; margin-top:3px;">muhammadhaerul.tech</div>
              </div>
            </div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.45;">
              <strong>Fungsi:</strong> Contoh benchmark portfolio live (Hero 10 detik pertama jelas, kategori Skills rapi, Dark Mode, &amp; tampilan HP mulus) sebagai acuan desain.
            </div>
            <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.6px; color:#1A73E8; border-top:1px dashed #E0E3E7; padding-top:6px;">
              <span>www.muhammadhaerul.tech &#8599;</span>
              <span style="background:#FEF7E0; color:#B06000; padding:1.5px 7px; border-radius:999px; font-weight:700;">Acuan Visual</span>
            </div>
          </a>

          <div class="card surface" style="padding:13px 14px; justify-content:space-between; gap:8px; border-top:4px solid #34A853;">
            <div style="display:flex; align-items:center; gap:10px;">
              {SVG_LOGO_PLAYBOOK}
              <div style="min-width:0;">
                <span class="pill green" style="font-size:8.6px; padding:1.5px 7px;">2. PANDUAN PROMPT</span>
                <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124; margin-top:3px;">Prompt Playbook</div>
              </div>
            </div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.45;">
              <strong>Fungsi:</strong> Sumber <strong>Master Wizard Prompt (Phase 1–7)</strong> siap salin, Formulir Data Portofolio, 6 prompt perbaikan bug, &amp; checklist rilis.
            </div>
            <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.4px; color:#137333; border-top:1px dashed #E0E3E7; padding-top:6px;">
              <span>Prompt_Playbook_Portfolio_AI.pdf</span>
              <span style="background:#E6F4EA; color:#137333; padding:1.5px 7px; border-radius:999px; font-weight:700;">Step 1–7</span>
            </div>
          </div>

          <div class="card surface" style="padding:13px 14px; justify-content:space-between; gap:8px; border-top:4px solid #EA4335;">
            <div style="display:flex; flex-direction:column; gap:7px;">
              <div style="display:flex; align-items:center; justify-content:space-between; gap:6px;">
                <span class="pill red" style="font-size:8.6px; padding:1.5px 7px;">3. APLIKASI GEN AI</span>
                <span style="font-family:var(--font-code); font-size:9px; color:#5F6368; font-weight:700;">Pilih salah 1</span>
              </div>
              <div style="display:flex; align-items:center; justify-content:space-between; gap:8px;">
                {SVG_LOGO_GENAI_ROW}
                <div style="font-family:var(--font-title); font-size:12.6px; font-weight:700; color:#202124; line-height:1.25;">ChatGPT, Gemini<br/>&amp; Claude</div>
              </div>
            </div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.45;">
              <strong>Fungsi:</strong> Menjalankan <strong>Interactive Design Wizard</strong> untuk memilih desain, membuat kode <code>HTML/CSS/JS</code> bersih, &amp; merapikan bug tanpa coding.
            </div>
            <div style="display:flex; gap:5px; flex-wrap:wrap; border-top:1px dashed #E0E3E7; padding-top:6px; font-family:var(--font-code); font-size:9.2px;">
              <span style="background:#E6F4EA; color:#137333; padding:1.5px 7px; border-radius:999px; font-weight:700;">ChatGPT</span>
              <span style="background:#E8F0FE; color:#174EA6; padding:1.5px 7px; border-radius:999px; font-weight:700;">Gemini</span>
              <span style="background:#FCE8E6; color:#C5221F; padding:1.5px 7px; border-radius:999px; font-weight:700;">Claude</span>
              <span style="margin-left:auto; color:#5F6368; font-weight:700;">Step 1–5</span>
            </div>
          </div>
        </div>

        <!-- ROW 2: 2 WIDE BALANCED CARDS (GITHUB & VERCEL) -->
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:11px; flex:0.9;">
          <a href="https://github.com/" target="_blank" rel="noopener" class="card surface" style="padding:13px 16px; justify-content:space-between; gap:8px; text-decoration:none; color:inherit; border-top:4px solid #202124;">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
              <div style="display:flex; align-items:center; gap:11px;">
                {SVG_LOGO_GITHUB}
                <div>
                  <span class="pill dark" style="font-size:8.6px; padding:1.5px 7px;">4. PENYIMPANAN KODE GRATIS</span>
                  <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#202124; margin-top:2px;">GitHub</div>
                </div>
              </div>
              <span style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8; font-weight:700;">github.com &#8599;</span>
            </div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.45;">
              <strong>Fungsi:</strong> Menyimpan folder <code>index.html</code>, <code>style.css</code>, <code>script.js</code>, &amp; <code>assets/</code> secara aman di cloud (bisa upload langsung lewat browser tanpa install Git!).
            </div>
            <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.4px; color:#3C4043; border-top:1px dashed #E0E3E7; padding-top:6px;">
              <span>Public Repo &middot; 0 Password / API Key</span>
              <span style="background:#E8EAED; color:#202124; padding:1.5px 7px; border-radius:999px; font-weight:700;">Step 6 (Phase 6)</span>
            </div>
          </a>

          <a href="https://vercel.com/" target="_blank" rel="noopener" class="card surface" style="padding:13px 16px; justify-content:space-between; gap:8px; text-decoration:none; color:inherit; border-top:4px solid #34A853; background:#F7FBF8;">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
              <div style="display:flex; align-items:center; gap:11px;">
                {SVG_LOGO_VERCEL}
                <div>
                  <span class="pill green" style="font-size:8.6px; padding:1.5px 7px;">5. HOSTING HTTPS GRATIS ★</span>
                  <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#137333; margin-top:2px;">Vercel</div>
                </div>
              </div>
              <span style="font-family:var(--font-code); font-size:9.8px; color:#137333; font-weight:700;">vercel.com &#8599;</span>
            </div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.45;">
              <strong>Fungsi:</strong> Mengubah repo GitHub menjadi link live <code>https://namamu.vercel.app</code> dalam 30 detik (Preset <code>Other</code>, Build kosong) &amp; otomatis update tiap ada proyek baru!
            </div>
            <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.4px; color:#137333; border-top:1px dashed #A8DAB5; padding-top:6px;">
              <span>Preset: Other &middot; Build Kosong &middot; Auto-Deploy</span>
              <span style="background:#E6F4EA; color:#137333; padding:1.5px 7px; border-radius:999px; font-weight:700;">Step 7 (Phase 7)</span>
            </div>
          </a>
        </div>

        <!-- BOTTOM QUICK PREP STRIP -->
        <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:9px;">
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11px; padding:6.5px 10px;"><strong style="color:#174EA6;">Cek 1 (#1 &amp; #2):</strong> Buka <code>muhammadhaerul.tech</code> &amp; file <code>Prompt Playbook</code>.</div>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11px; padding:6.5px 10px;"><strong style="color:#C5221F;">Cek 2 (#3):</strong> Login ke <strong>ChatGPT, Gemini, atau Claude</strong> pilihanmu.</div>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11px; padding:6.5px 10px;"><strong style="color:#137333;">Cek 3 (#4 &amp; #5):</strong> Login akun gratis <strong>GitHub</strong> &amp; <strong>Vercel</strong>.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S29–S35 · HANDS-ON STEPS 1–7 (EXACT 7 PHASES = 69.0m; + S27 1m + S28 2m = 72.0m!)
    # =========================================================================
    step_labels = ["P1 Design", "P2 Form", "P3 Approve", "P4 Build", "P5 QA", "P6 GitHub", "P7 Vercel"]
    pb_name = "Prompt_Playbook_Portfolio_AI.pdf"

    ho_steps = [
        {
            "num": 1, "stage": "Step 1 (Phase 1)", "mins": 10.0, "color": "blue",
            "title": "Start Wizard &amp; Pilih Desain",
            "goal": "Mengaktifkan <strong>Interactive Design Wizard</strong> dan menjawab pilihan desain bersama AI.",
            "bullets": (
                '<li><span class="ho-sub-tag">Folder</span><span>Buat folder baru <code>portfolio/</code> &amp; subfolder <code>assets/</code>, lalu buka aplikasi Gen AI pilihanmu (<strong>ChatGPT / Gemini / Claude</strong>).</span></li>'
                '<li><span class="ho-sub-tag">Paste</span><span>Copy seluruh <strong>Interactive Design Wizard Prompt</strong> dari <code>Prompt Playbook</code> (bagian 1) dan kirim ke Gen AI.</span></li>'
                '<li><span class="ho-sub-tag">Pilih</span><span>Jawab pertanyaan AI satu per satu (Gaya, Warna, Font, Layout, Kartu/Foto, &amp; Mode/Bahasa).</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 13–15): Design Thinking &times; Wizard &amp; 3 Kelompok Desain",
            "check": "AI merespons secara interaktif (belum menulis file kode!) &middot; Pilihan desain selesai ditentukan.",
            "callout": "<strong>Bingung pilih?</strong> Pakai preset benchmark <code>muhammadhaerul.tech</code>: <em>Clean Minimal + Ocean Blue + Modern Sans + Split Hero</em>!",
            "code": (
                "# Kirim Master Wizard Prompt (versi lengkap di Playbook PDF):\n"
                "AI PORTFOLIO BUILDER — INTERACTIVE DESIGN WIZARD\n"
                "ROLE: AI Web Designer, UI/UX Specialist & Frontend Dev (HTML/CSS/JS).\n"
                "ATURAN: Wajib urut Phase 1->7. DILARANG buat file sebelum APPROVE!\n"
                "--> Mulai sekarang dengan PHASE 1 — DESIGN SELECTION (A. Style)."
            ),
            "img": "assets/P01/ho_step1_wizard.png",
            "cap": "Target Step 1 (Phase 1): Semua pilihan desain terkumpul secara interaktif sebelum lanjut ke data.",
        },
        {
            "num": 2, "stage": "Step 2 (Phase 2)", "mins": 10.0, "color": "red",
            "title": "Isi Formulir Data Portofolio (A–C)",
            "goal": "Mengirim <strong>data asli dari Formulir</strong> (biodata &amp; proyek) agar AI tidak mengarang <em>Lorem Ipsum</em>.",
            "bullets": (
                '<li><span class="ho-sub-tag red">Foto</span><span>Masukkan foto profil ke <code>portfolio/assets/foto.jpg</code> (huruf kecil! Jika belum ada, pilih <em>initial avatar</em>).</span></li>'
                '<li><span class="ho-sub-tag red">Isi Form</span><span>Buka <code>Formulir_Data_Portofolio.md</code>, isi <strong>A. Personal</strong>, <strong>B. Min 2–3 Proyek (P-A-R)</strong>, &amp; <strong>C. Target</strong>.</span></li>'
                '<li><span class="ho-sub-tag red">Cek Aman</span><span>Pastikan 0 password/API key &amp; pakai data dummy untuk proyek kantor ber-NDA, lalu kirim ke AI!</span></li>'
            ),
            "theory": "Sesuai Bab 1–2 (Slide 11 &amp; 16): Rumus P-A-R &amp; Formulir Data Asli",
            "check": "Seluruh data A–C terkirim jujur &middot; 0 field sensitif &middot; Foto (jika ada) rapi di <code>assets/</code>.",
            "callout": "<strong>Ada contoh lengkap!</strong> Cek contoh terisi di <code>Prompt_Playbook_Portfolio_AI.md</code> sebagai panduan.",
            "code": (
                "FORMULIR DATA PORTOFOLIO (Phase 2)\n"
                "A. PERSONAL : Nama | Profesi/Target | Tagline | Bio | Edu | Exp | Skills\n"
                "   KONTAK   : Email | LinkedIn | GitHub | Foto: assets/foto.jpg\n"
                "B. PROYEK 1 : Nama | Masalah | Solusi | Tools | Hasil | Link Demo/Repo\n"
                "   PROYEK 2 : Nama | Masalah | Solusi | Tools | Hasil | (Data dummy jika NDA)\n"
                "C. TAMBAHAN : Target portofolio & target audiens (HR / klien)"
            ),
            "img": "assets/P01/ho_step2_form.png",
            "cap": "Target Step 2 (Phase 2): Biodata personal, 2–3 proyek P-A-R, & target audiens terkumpul sebagai sumber fakta utama.",
        },
        {
            "num": 3, "stage": "Step 3 (Phase 3)", "mins": 8.0, "color": "yellow",
            "title": "Review Ringkasan Desain &amp; Ketik APPROVE",
            "goal": "Memeriksa <strong>ringkasan rancangan desain</strong> dari AI dan menyetujuinya sebelum mulai coding.",
            "bullets": (
                '<li><span class="ho-sub-tag yellow">Cek Warna</span><span>Periksa kombinasi warna utama, latar, &amp; pasangan font yang diusulkan AI.</span></li>'
                '<li><span class="ho-sub-tag yellow">Cek Seksi</span><span>Pastikan urutan seksi (Hero &rarr; Contact) &amp; fitur tombol interaktif sudah pas.</span></li>'
                '<li><span class="ho-sub-tag yellow">Putuskan</span><span>Jika ada 1 detail kurang cocok ketik <code>REVISE: ...</code>; jika semua pas ketik <strong><code>APPROVE</code></strong>!</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 16): Phase 3 Persetujuan Desain (APPROVE / REVISE / RESET)",
            "check": "Ringkasan desain lengkap tampil &middot; Kamu sudah mengetik <code>APPROVE</code> untuk membuka Phase 4!",
            "callout": "<strong>Kenapa langkah ini penting?</strong> Mengubah warna di Phase 3 cuma butuh 10 detik &mdash; jauh lebih cepat daripada rombak kode!",
            "code": (
                "# Cek ringkasan Phase 3 dari AI:\n"
                "  Warna & Font + Urutan Seksi + Fitur Tombol Interaktif\n\n"
                "# Balasan kamu ke AI:\n"
                "  REVISE: ganti warna utama ke hijau hutan   (jika ingin revisi kecil)\n"
                "  APPROVE                                    (jika siap lanjut Phase 4!)"
            ),
            "img": "assets/P01/ho_step3_approve.png",
            "cap": "Target Step 3 (Phase 3): Seluruh warna, font, & urutan seksi disepakati lewat perintah APPROVE.",
        },
        {
            "num": 4, "stage": "Step 4 (Phase 4)", "mins": 12.0, "color": "blue",
            "title": "Build Static &amp; Preview Lokal",
            "goal": "<strong>Gen AI (ChatGPT / Gemini / Claude)</strong> menulis <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> murni sesuai rancangan.",
            "bullets": (
                '<li><span class="ho-sub-tag">Generate</span><span>Setelah <code>APPROVE</code>, biarkan Gen AI menulis 3 file lalu simpan ke dalam folder <code>portfolio/</code>.</span></li>'
                '<li><span class="ho-sub-tag">Cek File</span><span>Pastikan hanya <strong>HTML + CSS + JS</strong> (0 <code>package.json</code>, 0 React/Tailwind/npm!).</span></li>'
                '<li><span class="ho-sub-tag">Preview</span><span>Klik-ganda <code>index.html</code> di browser &mdash; pastikan semua data aslimu muncul &amp; 0 <em>Lorem Ipsum</em>!</span></li>'
            ),
            "theory": "Sesuai Bab 1–2 (Slide 08 &amp; 17): Arsitektur Web &amp; Phase 4 Static Build",
            "check": "File <code>index.html</code>, <code>style.css</code>, <code>script.js</code> terbentuk &middot; Website v1 terbuka normal di browser.",
            "callout": "<strong>Aha Moment:</strong> Dalam hitungan menit, website portfolio dengan desain pilihanmu &amp; konten aslimu sudah berdiri!",
            "code": (
                "# Verifikasi struktur folder hasil Phase 4:\n"
                "portfolio/\n"
                "├── index.html   (Struktur & 100% data asli dari Phase 2)\n"
                "├── style.css    (Warna, font, & layout responsif HP)\n"
                "├── script.js    (Interaksi: Dark Mode / Salin Email / Filter)\n"
                "└── assets/      (foto.jpg huruf kecil)"
            ),
            "img": "assets/P01/ho_step4_build.png",
            "cap": "Target Step 4 (Phase 4): Folder static bersih terbentuk & halaman v1 menyala langsung di browser lokal.",
        },
        {
            "num": 5, "stage": "Step 5 (Phase 5)", "mins": 12.0, "color": "green",
            "title": "Cek HP 375px, Fix Bug &amp; Poles Visual",
            "goal": "Menguji layar HP <code>375px</code> + Console (<code>F12</code>) &amp; memperbaiki bug pakai aturan <code>1 Prompt = 1 Fokus</code>.",
            "bullets": (
                '<li><span class="ho-sub-tag green">Uji F12</span><span>Tekan <code>F12</code> &rarr; <strong>Device Mode 375px</strong> (0 geser samping) &amp; cek tab <strong>Console</strong> (0 error merah).</span></li>'
                '<li><span class="ho-sub-tag green">Polish</span><span>Cek foto (tidak gepeng), kontras teks terang/gelap, &amp; semua tombol JS berfungsi.</span></li>'
                '<li><span class="ho-sub-tag green">Revisi 1-1</span><span>Jika ada bug, ambil <strong>screenshot</strong> &rarr; kirim fix prompt 1 fokus + kunci bagian yang sudah rapi!</span></li>'
            ),
            "theory": "Sesuai Bab 3 (Slide 19–20): Debugging Lab Tanpa Coding &amp; Cek HP 375px",
            "check": "Desktop &amp; HP 375px mulus (0 overflow) &middot; 0 Console error &middot; Semua tombol &amp; link berjalan normal.",
            "callout": "<strong>Tips Cepat:</strong> Gunakan 6 Debugging Prompts siap copy di <code>Prompt_Playbook_Portfolio_AI.pdf</code> halaman 2!",
            "code": (
                "# Prompt Phase 5 Cek & Perbaikan:\n"
                "Tolong cek proyek ini:\n"
                "1) Pastikan link CSS/JS/assets relatif & huruf kecil semua.\n"
                "2) Pada layar HP 375px semua kartu jadi 1 kolom (0 geser samping).\n"
                "3) Pastikan kontras teks terbaca jelas & foto pakai object-fit: cover.\n"
                "Jangan ubah Hero section dan warna yang sudah disetujui."
            ),
            "img": "assets/P01/ho_step5_qa.png",
            "cap": "Target Step 5 (Phase 5): Lolos cek tampilan di Laptop sekaligus HP 375px (0 error).",
        },
        {
            "num": 6, "stage": "Step 6 (Phase 6)", "mins": 9.0, "color": "blue",
            "title": "Upload Aman ke GitHub",
            "goal": "Menyimpan seluruh file static portfolio secara aman ke repositori <strong>GitHub</strong>.",
            "bullets": (
                '<li><span class="ho-sub-tag">Cek Aman</span><span>Pastikan 0 file rahasia/password/API key ikut masuk folder proyek.</span></li>'
                '<li><span class="ho-sub-tag">Buat Repo</span><span>Buat repo publik baru di <code>github.com</code> (mis. <code>my-portfolio</code>).</span></li>'
                '<li><span class="ho-sub-tag">Upload</span><span>Cara tercepat: klik <em>Add file &rarr; Upload files</em> di web GitHub lalu drag isi folder <code>portfolio/</code> (atau via <code>git push</code>).</span></li>'
            ),
            "theory": "Sesuai Bab 3 (Slide 21–22): Keamanan Privasi &amp; Phase 6 GitHub Push",
            "check": "Repo GitHub publik terbentuk &middot; <code>index.html</code>, <code>style.css</code>, <code>script.js</code>, &amp; <code>assets/</code> terlihat di root repo.",
            "callout": "<strong>Belum install Git di laptop?</strong> Alternatif 1 menit: buka repo baru di <code>github.com</code> &rarr; klik <em>uploading an existing file</em> &rarr; drag folder &rarr; Commit!",
            "code": (
                "# Perintah Git standar Phase 6 (atau upload langsung di web GitHub):\n"
                "git init\n"
                "git status                      # Pastikan 0 file rahasia!\n"
                "git add index.html style.css script.js assets/\n"
                "git commit -m \"Initial personal portfolio website\"\n"
                "git branch -M main && git push -u origin main"
            ),
            "img": "assets/P01/ho_step6_github.png",
            "cap": "Target Step 6 (Phase 6): Seluruh file website tersimpan aman dan rapi di repositori GitHub.",
        },
        {
            "num": 7, "stage": "Step 7 (Phase 7)", "mins": 8.0, "color": "green",
            "title": "Vercel Deploy &amp; Cek Akhir",
            "goal": "Meng-online-kan repo GitHub ke <strong>Vercel (HTTPS Gratis)</strong>, cek langsung di HP sendiri, &amp; share link!",
            "bullets": (
                '<li><span class="ho-sub-tag green">Import</span><span>Login <code>vercel.com</code> (Continue with GitHub) &rarr; <em>Add New Project</em> &rarr; Import repo portfoliomu.</span></li>'
                '<li><span class="ho-sub-tag green">Setting</span><span>Pilih Preset <strong><code>Other</code></strong>, kosongkan <strong>Build Command</strong>, Output Directory = <code>./</code> &rarr; klik <strong>Deploy</strong>!</span></li>'
                '<li><span class="ho-sub-tag green">Verify</span><span>Buka URL <code>https://...vercel.app</code> di HP sendiri &rarr; cek <strong>6 Poin Wajib</strong> (atau 10-Point Playbook) &rarr; share link!</span></li>'
            ),
            "theory": "Sesuai Bab 3 (Slide 22–23): Phase 7 Vercel Settings &amp; 6 Poin Wajib Cek",
            "check": "URL publik <code>https://...vercel.app</code> terbuka mulus di HP &middot; Checklist lulus &middot; Siap taruh di CV/LinkedIn!",
            "callout": "<strong>Congrats!</strong> Simpan link GitHub &amp; link live Vercel-mu, lalu tempel langsung di bagian profil LinkedIn &amp; CV!",
            "code": (
                "# Checklist Phase 7 — Vercel Deployment:\n"
                "[v] Framework Preset : Other (Static Website)\n"
                "[v] Build Command    : (kosongkan / empty)\n"
                "[v] Output Directory : ./ (folder berisi index.html)\n"
                "--> Klik Deploy -> Buka https://namamu.vercel.app di HP -> LIVE!"
            ),
            "img": "assets/P01/ho_step7_vercel.png",
            "cap": "Target Step 7 (Phase 7): Website portfolio resmi online 24 jam via HTTPS & siap dipajang di CV & LinkedIn!",
        },
    ]

    for st in ho_steps:
        slides.append(
            make_handson_step_slide(
                step_num=st["num"], step_labels=step_labels, stage_badge=st["stage"],
                title=st["title"], kicker=f"LIVE HANDS-ON &middot; STEP {st['num']}/7",
                notebook_name=pb_name, goal_html=st["goal"], bullets_html=st["bullets"],
                code_snippet=st["code"], callout_html=st["callout"], color=st["color"],
                footer_label=footer,
                notes=f"Alokasi waktu: {st['mins']} menit. Pandu peserta menjalankan Hands-On {st['stage']} ({st['title']}), bantu troubleshoot cepat jika ada kendala.",
                theory_ref=st["theory"], output_img=st["img"], output_caption=st["cap"],
                checklist_html=st["check"], session_badge="WIZARD",
                output_badge="● VISUAL TARGET PHASE INI",
                output_sub="Expected output preview",
                code_hint="Copy to Gen AI",
                highlight_code=False,
            )
        )

    # =========================================================================
    # S33 · 3 KEY TAKEAWAYS TODAY (WHITE GOOGLE I/O · 2.0m)
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P01",
            kicker="WORKSHOP RECAP &middot; BUILDING WEBSITE PORTFOLIO WITH AI",
            title_html='3 Poin Utama <span class="hl-green">Hari Ini</span>',
            pillars=[
                {
                    "bar": "blue", "pill_cls": "blue", "badge": "PHASE 1–3 · DESAIN &amp; DATA",
                    "title": "Desain &amp; Data Dulu, Baru Coding",
                    "bullets": [
                        "Pilih <strong>gaya, warna, &amp; layout</strong> lalu kirim <strong>data asli</strong> sebelum AI mulai coding.",
                        "Sepakati rancangan lewat <strong><code>APPROVE / REVISE / RESET</code></strong>.",
                        "Menangkan <strong>10 detik pertama</strong> &amp; tulis proyek dengan rumus <strong>P-A-R</strong>.",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8;">Phase 1 (Desain) &rarr; Phase 2 (Data) &rarr; Phase 3 (APPROVE)</span>',
                    "foot_cls": "blue",
                    "foot_html": "<strong>Kunci:</strong> Kamu menentukan arah desain; data aslimu menjadi satu-satunya acuan isi.",
                },
                {
                    "bar": "red", "pill_cls": "red", "badge": "PHASE 4–5 · STATIC &amp; CEK HP",
                    "title": "3 File Static + Cek HP 375px",
                    "bullets": [
                        "Cukup <strong>HTML + CSS + JS</strong> murni (tanpa framework rumit atau database).",
                        "Perbaiki bug dengan <strong>1 Prompt = 1 Fokus</strong> + screenshot + uji HP <strong>375px</strong> (<code>F12</code>).",
                        "Jaga <strong>privasi &amp; NDA</strong>: 0 data rahasia, pakai data dummy jika proyek kantor.",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#C5221F;">HTML/CSS/JS &rarr; F12 375px &rarr; Screenshot Fix</span>',
                    "foot_cls": "yellow",
                    "foot_html": "<strong>Kunci:</strong> Selalu cek sendiri di browser &amp; HP sebelum dibagikan!",
                },
                {
                    "bar": "green", "pill_cls": "green", "badge": "PHASE 6–7 · ONLINE GRATIS",
                    "title": "GitHub &rarr; Vercel HTTPS Live",
                    "bullets": [
                        "Simpan file dengan aman di <strong>GitHub</strong> (0 password/API key, nama file huruf kecil).",
                        "Deploy gratis di <strong>Vercel</strong>: Preset <code>Other</code>, Build kosong, <code>index.html</code> di root.",
                        "Lulus <strong>6 Poin Wajib Cek</strong> &rarr; pasang langsung di CV &amp; LinkedIn!",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#137333;">GitHub Repo &rarr; Vercel (Other) &rarr; HTTPS Live!</span>',
                    "foot_cls": "green",
                    "foot_html": "<strong>Kunci:</strong> Terus tambahkan proyek barumu ke GitHub &rarr; link otomatis ikut ter-update!",
                },
            ],
            banner_left_html='<strong>Next Action:</strong> Simpan Playbook &amp; Formulir ini — setiap kali selesai membuat proyek baru, tinggal update GitHub &rarr; link Vercel otomatis ikut ter-update!',
            banner_quote="Clear design &middot; Real proof &middot; Live HTTPS.",
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Rangkum 3 poin utama hari ini dan pastikan peserta menyimpan Playbook & Formulir untuk update portfolionya ke depan.",
        )
    )

    # =========================================================================
    # S34 · CLOSING & KEY QUOTE (WHITE GOOGLE I/O · 1.0m)
    # =========================================================================
    slides.append(
        make_closing_slide(
            session_id="P01",
            status_badge="&#10003; 7 Phases Complete &middot; Officially Live!",
            headline_html='AI writes the code in seconds &mdash; tapi <span style="color:#137333;">cerita asli, rasa desain, dan konsistensimu merilis karya</span> yang bikin portfoliomu berkesan.',
            subtext_html="Thank you sudah join workshop <strong>Building Website Portfolio with AI</strong>! Keep updating proyek barumu di GitHub &rarr; Vercel setiap kali kamu menyelesaikan karya baru.",
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Penutup hangat, apresiasi peserta yang sudah live HTTPS, foto bersama & saling kunjung link portfolio!",
        )
    )

    return slides
