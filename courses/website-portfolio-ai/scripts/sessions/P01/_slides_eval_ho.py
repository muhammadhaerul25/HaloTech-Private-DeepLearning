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
    # S22 · COVER QUICK QUIZ — CEK PEMAHAMAN CEPAT (0.0m TRANSITION)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="QUICK QUIZ &middot; 3 SOAL (4.5 MENIT) &middot; PEMANASAN SEBELUM HANDS-ON",
            title="Quiz Time: Cek Pemahaman!",
            description="Uji 3 konsep kunci Bab 1 &amp; Bab 2 (Phase 1–7) secara santai sebelum masuk 75 menit Live Hands-On.",
            chips=[
                ("Q1", "HTML, CSS &amp; JS", "Bedakan peran 3 file inti website"),
                ("Q2", "Phase 1 &rarr; Phase 4", "Urutan wajib Design Wizard &amp; APPROVE"),
                ("Q3", "Vercel Static Deploy", "Setting anti-gagal agar 30 detik Live"),
            ],
            env_strip="&#9889; 3 Soal Pilihan Ganda (A/B/C/D) &nbsp;|&nbsp; &#128172; Jawab santai di chat / langsung &nbsp;|&nbsp; &#127919; Pemanasan menuju Live Hands-On!",
            footer_label=footer,
            data_title="Cover Quick Quiz — Cek Pemahaman Cepat (3 Soal)",
            notes="Alokasi waktu: 0.0 menit. Cover pembatas Quick Quiz: transisi cepat (~10 detik) dari akhir Bab 2 menuju 3 soal kuis ringan (4 opsi A/B/C/D) sebelum masuk 75 menit Live Hands-On.",
        )
    )

    # =========================================================================
    # S23–S25 · QUICK QUIZ 1–3 (4 OPTIONS EACH · 3 × 1.5m = 4.5m)
    # =========================================================================
    quizzes = [
        {
            "id": "quiz1", "idx": 1, "bar": "blue", "ok": "C",
            "kicker": "QUIZ 1/3 (4 OPTIONS) &middot; BAB 1: HTML, CSS &amp; JS",
            "title": 'Membedakan <span class="hl-blue">HTML, CSS &amp; JavaScript</span>',
            "q": "Kamu ingin menambahkan button <strong>'Copy Email'</strong> yang saat diklik memunculkan notif <em>'Email Copied!'</em> selama 2 detik. File mana yang menjalankan aksi klik tersebut?",
            "choices": [
                "A. index.html",
                "B. style.css",
                "C. script.js",
                "D. assets/foto.jpg",
            ],
            "ans": "<strong>Jawaban: C (<code>script.js</code>).</strong> HTML menyiapkan button-nya, CSS mengatur color &amp; styling-nya, sedangkan <strong>JavaScript (<code>script.js</code>)</strong> menjalankan aksi copy email &amp; notifikasinya saat diklik!",
            "vq": SVG_QUIZ1_JS + '<div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.6px; padding:10px;">Klik <code>Copy Email</code> &rarr; notif <strong>&ldquo;Email Copied!&rdquo;</strong><br/><span style="color:#5F6368; font-size:10.6px;">File mana yang bertugas?</span></div>',
            "va": SVG_QUIZ1_JS + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px;"><strong>&#10003; JavaScript (script.js)!</strong> Menangani semua interactions: Dark Mode toggle, Copy Email, &amp; project filter.</div>',
            "dt": "Quiz 1/3 — HTML, CSS & JavaScript",
        },
        {
            "id": "quiz2", "idx": 2, "bar": "red", "ok": "B",
            "kicker": "QUIZ 2/3 (4 OPTIONS) &middot; BAB 2: PHASE 1–4 (DESIGN WIZARD)",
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
            "kicker": "QUIZ 3/3 (4 OPTIONS) &middot; BAB 2: PHASE 5–7 (RESPONSIVE, PWA &amp; VERCEL LIVE)",
            "title": 'Setting Wajib <span class="hl-green">Vercel Static Deploy</span>',
            "q": "Setelah lolos uji <strong>Responsive Multi-Device</strong> (Laptop, iPad, Mobile <code>375px</code>) di <code>F12</code> dan upload ke GitHub, setting mana yang BENAR saat deploy ke <strong>Vercel (Phase 7)</strong>?",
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
    # S26 · COVER BAB 3 — LIVE HANDS-ON 7 PHASES (1.0m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="BAB 3 &middot; LIVE HANDS-ON SESSION &middot; 75 MENIT (+ PENUTUP)",
            title="Hands-On Time: 7-Phase End-to-End Build!",
            description="Siapkan 5 tools gratis lalu jalankan 7 langkah praktik sampai portfolio live di Vercel.",
            chips=[
                ("P1", "Design Selection (10m)", "Paste Master Prompt &rarr; pilih style, color &amp; layout"),
                ("P2", "Isi Data Asli A–D (10m)", "Isi Formulir 7 Sections &amp; foto di assets/"),
                ("P3", "APPROVE Gate (8m)", "Cek ringkasan desain &rarr; ketik APPROVE"),
                ("P4", "Static Build (12m)", "AI build HTML, CSS, &amp; JS + preview lokal"),
                ("P5", "Responsive, PWA &amp; Fix (12m)", "Laptop/iPad/Mobile, PWA &amp; 0 Console error"),
                ("6–7", "GitHub &rarr; Vercel (17m)", "Upload GitHub (9m) &rarr; Vercel Live (8m)"),
            ],
            grid_3x2=True,
            env_strip="&#128214; Guideline PDF &amp; Formulir MD &nbsp;|&nbsp; &#129302; ChatGPT / Gemini / Claude &nbsp;|&nbsp; &#9989; Target: Live HTTPS!",
            footer_label=footer,
            data_title="Cover Bab 3 — Live Hands-On 7 Phases",
            notes="Alokasi waktu: 1.0 menit. Masuk Bab 3 Live Hands-On! Sampaikan gambaran 75 menit praktik: mulai dari mengecek 5 tools gratis (termasuk Guideline PDF & Formulir Data Portfolio), lalu lanjut Step 1–7 (Phase 1 sampai Phase 7) sampai website portfolio live.",
        )
    )

    # =========================================================================
    # S27 · HANDS-ON PREP — 5 TOOLS & TECH STACK YANG KITA PAKAI (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Hands-On Persiapan — 5 Tools &amp; Tech Stack" data-notes="Alokasi waktu: 2.0 menit. Sebelum mulai Step 1, pastikan peserta sudah membuka 5 tools/bahan utama: (1) muhammadhaerul.tech sebagai referensi, (2) Guideline - Web Portfolio with AI.pdf &amp; Formulir - Data Portfolio.md, (3) salah satu Aplikasi Gen AI (ChatGPT, Gemini, atau Claude), (4) akun GitHub, dan (5) akun Vercel.">
      <div class="kicker">BAB 3 &middot; PERSIAPAN LIVE HANDS-ON (5 TOOLS &amp; TECH STACK)</div>
      <h2>5 Tools &amp; Tech Stack yang <span class="hl-green">Kita Pakai</span></h2>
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
              <strong>Fungsi:</strong> Contoh benchmark portfolio live (Hero 10 detik, <strong>7 Essential Sections</strong>, Dark Mode, &amp; responsive multi-device) sebagai acuan visual.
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
                <span class="pill green" style="font-size:8.6px; padding:1.5px 7px;">2. GUIDELINE &amp; FORMULIR</span>
                <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124; margin-top:3px;">Guideline &amp; Formulir</div>
              </div>
            </div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.45;">
              <strong>Fungsi:</strong> Sumber <strong>Master Prompt (Phase 1–7)</strong>, <code>Formulir - Data Portfolio.md</code> (A–D), 6 debugging prompts, &amp; Checklist Web Portfolio.
            </div>
            <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.1px; color:#137333; border-top:1px dashed #E0E3E7; padding-top:6px;">
              <span>Guideline PDF + Formulir MD</span>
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
              <strong>Fungsi:</strong> Menjalankan <strong>Interactive Design Wizard</strong> untuk memilih desain, membangun <code>HTML/CSS/JS</code> + PWA-ready, &amp; fix bug tanpa coding.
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
              <strong>Fungsi:</strong> Menyimpan <code>index.html</code>, <code>style.css</code>, <code>script.js</code>, &amp; <code>assets/</code> di root Public Repo (cukup drag-and-drop lewat web tanpa install Git!).
            </div>
            <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.4px; color:#3C4043; border-top:1px dashed #E0E3E7; padding-top:6px;">
              <span>Public Repo &middot; index.html di Root &middot; 0 Secrets</span>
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
              <strong>Fungsi:</strong> Mengubah repo GitHub menjadi link live <code>https://yourname.vercel.app</code> dalam 30 detik (Preset <code>Other</code>, Build kosong, Output <code>./</code>) + Auto-Deploy!
            </div>
            <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.4px; color:#137333; border-top:1px dashed #A8DAB5; padding-top:6px;">
              <span>Preset: Other &middot; Build Kosong &middot; Auto-Deploy</span>
              <span style="background:#E6F4EA; color:#137333; padding:1.5px 7px; border-radius:999px; font-weight:700;">Step 7 (Phase 7)</span>
            </div>
          </a>
        </div>

        <!-- BOTTOM QUICK PREP STRIP -->
        <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:9px;">
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11px; padding:6.5px 10px;"><strong style="color:#174EA6;">Cek 1 (#1 &amp; #2):</strong> Buka <code>muhammadhaerul.tech</code>, <code>Guideline PDF</code>, &amp; <code>Formulir MD</code>.</div>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11px; padding:6.5px 10px;"><strong style="color:#C5221F;">Cek 2 (#3):</strong> Login ke <strong>ChatGPT, Gemini, atau Claude</strong> pilihanmu.</div>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11px; padding:6.5px 10px;"><strong style="color:#137333;">Cek 3 (#4 &amp; #5):</strong> Login akun gratis <strong>GitHub</strong> &amp; <strong>Vercel</strong>.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S28–S34 · HANDS-ON STEPS 1–7 (EXACT 7 PHASES = 69.0m; + S26 1m + S27 2m = 72.0m!)
    # =========================================================================
    step_labels = ["P1 Design", "P2 Form", "P3 Approve", "P4 Build", "P5 PWA+QA", "P6 GitHub", "P7 Vercel"]
    pb_name = "Guideline - Web Portfolio with AI.pdf"

    ho_steps = [
        {
            "num": 1, "stage": "Step 1 (Phase 1)", "mins": 10.0, "color": "blue",
            "title": "Start Wizard &amp; Design Selection",
            "goal": "Mengaktifkan <strong>Interactive Design Wizard</strong> dan menjawab 3 kelompok pilihan desain bersama AI.",
            "bullets": (
                '<li><span class="ho-sub-tag">Folder</span><span>Buat folder baru <code>portfolio/</code> &amp; subfolder <code>assets/</code>, lalu buka aplikasi Gen AI pilihanmu (<strong>ChatGPT / Gemini / Claude</strong>).</span></li>'
                '<li><span class="ho-sub-tag">Paste</span><span>Copy seluruh <strong>Master Prompt (Phase 1–7)</strong> dari <code>Guideline - Web Portfolio with AI.pdf</code> (Hal. 2) dan kirim ke Gen AI.</span></li>'
                '<li><span class="ho-sub-tag">Pilih</span><span>Jawab 3 kelompok pertanyaan AI: (1) Style/Color/Font/Layout, (2) Card/Avatar/Hover Animation, &amp; (3) Theme/Language/Sticky Header.</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 12): Phase 1 Design Selection (3 Kelompok)",
            "check": "AI merespons secara interaktif (belum menulis file kode!) &middot; 3 kelompok desain selesai dipilih.",
            "callout": "<strong>Bingung pilih?</strong> Pakai preset benchmark <code>muhammadhaerul.tech</code>: <em>Clean Minimal + Ocean Blue + Modern Sans + Split Hero</em>!",
            "code": (
                "# Kirim Master Prompt (versi lengkap di Guideline PDF Hal. 2):\n"
                "AI PORTFOLIO BUILDER — INTERACTIVE DESIGN WIZARD (PHASE 1-7)\n"
                "ROLE: AI Web Designer, UI/UX Specialist & Frontend Dev (HTML/CSS/JS).\n"
                "ATURAN: Wajib urut Phase 1->7. DILARANG buat file sebelum APPROVE!\n"
                "--> Mulai sekarang dengan PHASE 1 (Style, Color Palette, Font, Layout)."
            ),
            "img": "assets/P01/ho_step1_wizard.png",
            "cap": "Target Step 1 (Phase 1): Semua pilihan desain (3 kelompok) terkumpul interaktif sebelum masuk Phase 2.",
        },
        {
            "num": 2, "stage": "Step 2 (Phase 2)", "mins": 10.0, "color": "red",
            "title": "Isi Formulir Data Portfolio (A–D)",
            "goal": "Mengirim <strong>data asli A–D untuk 7 Essential Sections</strong> agar AI tidak mengarang <em>Lorem Ipsum</em>.",
            "bullets": (
                '<li><span class="ho-sub-tag red">Foto</span><span>Simpan foto profil di <code>portfolio/assets/foto.jpg</code> (huruf kecil! Jika belum ada, pilih <em>Initial Avatar</em>).</span></li>'
                '<li><span class="ho-sub-tag red">Isi Form</span><span>Buka <code>Formulir - Data Portfolio.md</code>, isi <strong>A. Profile &amp; Educations</strong>, <strong>B. Experiences &amp; Skills</strong>, <strong>C. Projects</strong>, &amp; <strong>D. Awards &amp; Target</strong>.</span></li>'
                '<li><span class="ho-sub-tag red">Cek Aman</span><span>Pastikan 0 password/API key &amp; pakai data dummy untuk proyek kantor ber-NDA, lalu tempel ke chat AI!</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 13): Phase 2 Formulir Data Asli (Bagian A–D · 7 Sections)",
            "check": "Bagian A–D (7 Essential Sections) terkirim jujur &middot; 0 secrets &middot; Foto (jika ada) rapi di <code>assets/</code>.",
            "callout": "<strong>Ada contoh lengkap!</strong> Lihat referensi gaya isian profesional di bagian bawah <code>Formulir - Data Portfolio.md</code>.",
            "code": (
                "FORMULIR - DATA PORTFOLIO (Phase 2 · 7 Essential Sections)\n"
                "A. PROFILE & EDU : Nama, Role, Tagline, Bio, Kontak, Kampus/Jurusan\n"
                "B. EXP & SKILLS  : Timeline pengalaman (terbaru di atas) + Skills/kategori\n"
                "C. PROJECTS (2+) : Nama, Masalah, Solusi, Tech Stack, Hasil, Link/Dummy\n"
                "D. AWARDS & FOTO : Awards/Certs relevan, Target Audiens, assets/foto.jpg"
            ),
            "img": "assets/P01/ho_step2_form.png",
            "cap": "Target Step 2 (Phase 2): Bagian A–D untuk 7 Essential Sections terkumpul jujur sebagai sumber fakta utama.",
        },
        {
            "num": 3, "stage": "Step 3 (Phase 3)", "mins": 8.0, "color": "yellow",
            "title": "Cek Ringkasan Desain &amp; Ketik APPROVE",
            "goal": "Memeriksa <strong>ringkasan rancangan desain</strong> dari AI dan menyetujuinya lewat <code>APPROVE</code> sebelum coding.",
            "bullets": (
                '<li><span class="ho-sub-tag yellow">Cek Visual</span><span>Periksa <strong>Color Palette</strong>, background, &amp; pasangan <strong>Font</strong> yang diusulkan AI.</span></li>'
                '<li><span class="ho-sub-tag yellow">Cek 7 Sec</span><span>Pastikan urutan <strong>7 Essential Sections</strong> (Hero &rarr; Contact) &amp; Interactive Features (Dark Mode, Copy Email) pas.</span></li>'
                '<li><span class="ho-sub-tag yellow">Putuskan</span><span>Ingin ubah 1 poin? Ketik <code>REVISE: ...</code> (atau <code>RESET</code> untuk ulang). Jika semua pas, ketik <strong><code>APPROVE</code></strong>!</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 14): Phase 3 Persetujuan Desain (APPROVE / REVISE / RESET)",
            "check": "Ringkasan Color, Font, 7 Sections &amp; Data Asli lengkap &middot; Kamu sudah mengetik <code>APPROVE</code>!",
            "callout": "<strong>Kenapa gate ini penting?</strong> Mengubah color/layout di Phase 3 cuma butuh 10 detik &mdash; jauh lebih cepat daripada rombak kode!",
            "code": (
                "# Cek 4 hal di ringkasan Phase 3 dari AI:\n"
                "  Color & Font + Urutan 7 Sections + Interactive Features + 100% Data Asli\n\n"
                "# Balasan kamu ke AI:\n"
                "  REVISE: ganti primary color ke Emerald Green   (ubah 1 poin saja)\n"
                "  APPROVE                                        (buka Phase 4 Build!)"
            ),
            "img": "assets/P01/ho_step3_approve.png",
            "cap": "Target Step 3 (Phase 3): Color, Font, 7 Sections, & Interactive Features disepakati lewat APPROVE.",
        },
        {
            "num": 4, "stage": "Step 4 (Phase 4)", "mins": 12.0, "color": "blue",
            "title": "Pure Static Build &amp; Preview Lokal",
            "goal": "<strong>Gen AI</strong> menulis <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> murni sesuai rancangan Phase 1–3.",
            "bullets": (
                '<li><span class="ho-sub-tag">Simpan</span><span>Setelah <code>APPROVE</code>, klik <em>Download</em> di Canvas/Artifacts AI (atau Copy-Paste ke Notepad/VS Code) ke folder <code>portfolio/</code>.</span></li>'
                '<li><span class="ho-sub-tag">Cek File</span><span>Pastikan hanya <strong>HTML5 + CSS3 + Vanilla JS</strong> (0 <code>package.json</code>, 0 React/Next.js/Tailwind/npm!).</span></li>'
                '<li><span class="ho-sub-tag">Preview</span><span>Klik-ganda <code>index.html</code> di browser &mdash; pastikan semua 7 sections &amp; data aslimu tampil bersih (0 <em>Lorem Ipsum</em>)!</span></li>'
            ),
            "theory": "Sesuai Bab 1–2 (Slide 08 &amp; 15): Arsitektur Static Web &amp; Phase 4 Pure Static Build",
            "check": "File <code>index.html</code>, <code>style.css</code>, <code>script.js</code> terbentuk &middot; Website v1 terbuka normal di browser.",
            "callout": "<strong>Aha Moment:</strong> Dalam hitungan menit, website portfolio dengan desain pilihanmu &amp; 100% data aslimu sudah berdiri!",
            "code": (
                "# Verifikasi struktur folder hasil Phase 4:\n"
                "portfolio/\n"
                "├── index.html   (Struktur 7 Sections & 100% data asli Phase 2)\n"
                "├── style.css    (Color, font, & Responsive Laptop/iPad/Mobile)\n"
                "├── script.js    (Interactions: Dark Mode / Copy Email / Filter)\n"
                "└── assets/      (foto.jpg — huruf kecil semua!)"
            ),
            "img": "assets/P01/ho_step4_build.png",
            "cap": "Target Step 4 (Phase 4): Folder static bersih terbentuk & halaman v1 menyala langsung di browser lokal.",
        },
        {
            "num": 5, "stage": "Step 5 (Phase 5)", "mins": 12.0, "color": "green",
            "title": "Responsive, PWA &amp; Fix Bug",
            "goal": "Menguji <strong>Laptop (1280px), iPad (768px), &amp; Mobile (375px)</strong>, standar <strong>PWA</strong>, + Console (<code>F12</code>), lalu fix bug pakai <code>1 Prompt = 1 Fokus</code>.",
            "bullets": (
                '<li><span class="ho-sub-tag green">Uji F12</span><span>Tekan <code>F12</code> &rarr; cek tab <strong>Console</strong> (0 error merah) &rarr; uji berurutan <strong>1280px</strong>, <strong>768px</strong>, &amp; <strong>375px</strong> (0 horizontal overflow).</span></li>'
                '<li><span class="ho-sub-tag green">PWA+UI</span><span>Cek foto (<code>object-fit: cover</code>), kontras Light/Dark Mode, Copy Email, &amp; opsional <code>manifest.json</code> agar <strong>PWA-ready</strong>.</span></li>'
                '<li><span class="ho-sub-tag green">Revisi 1-1</span><span>Jika ada bug, kirim <strong>screenshot</strong> + fix prompt 1 fokus &amp; kunci bagian yang sudah rapi!</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 16–17): Phase 5 Responsive Multi-Device (PWA) &amp; Debugging Lab",
            "check": "Laptop, iPad &amp; Mobile 375px mulus (0 overflow) &middot; 0 Console error &middot; PWA-ready &amp; semua button aktif.",
            "callout": "<strong>Tips Cepat:</strong> Gunakan 6 Debugging &amp; Polish Prompts siap copy di <code>Guideline - Web Portfolio with AI.pdf</code> halaman 3!",
            "code": (
                "# Prompt Phase 5 Responsive Multi-Device, PWA & Polish:\n"
                "Tolong cek proyek ini:\n"
                "1) Laptop 1280px (3-col), iPad 768px (2-col), Mobile 375px (1-col, 0 overflow).\n"
                "2) Pastikan path CSS/JS/assets relatif & huruf kecil semua (0 Console error).\n"
                "3) Kontras Light/Dark Mode tajam (WCAG AA) + manifest.json agar PWA-ready.\n"
                "Jangan ubah Hero section dan color palette yang sudah disetujui."
            ),
            "img": "assets/P01/ho_step5_qa.png",
            "cap": "Target Step 5 (Phase 5): Lolos cek tampilan di Laptop, iPad, & Mobile 375px (0 error & PWA-ready).",
        },
        {
            "num": 6, "stage": "Step 6 (Phase 6)", "mins": 9.0, "color": "blue",
            "title": "Upload Aman ke GitHub",
            "goal": "Memastikan privasi/NDA aman lalu menyimpan seluruh file portfolio ke root <strong>Public Repo GitHub</strong>.",
            "bullets": (
                '<li><span class="ho-sub-tag">Cek Aman</span><span>Pastikan 0 password/API key/<code>.env</code>, proyek NDA pakai dummy, &amp; aset legal (foto sendiri / Unsplash / Lucide).</span></li>'
                '<li><span class="ho-sub-tag">Buat Repo</span><span>Buat <strong>Public Repo</strong> baru di <code>github.com</code> (mis. <code>portfolio</code>) &mdash; pastikan <code>index.html</code> langsung di root repo!</span></li>'
                '<li><span class="ho-sub-tag">Upload</span><span>Opsi 1 (Pemula): klik <em>Add file &rarr; Upload files</em> &rarr; drag-and-drop isi folder <code>portfolio/</code> (atau Opsi 2 via <code>git push</code>).</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 18–19): Privasi/NDA &amp; Phase 6 Upload GitHub",
            "check": "Public Repo GitHub terbentuk &middot; <code>index.html</code> terlihat langsung di root repo (bukan subfolder ganda!) &middot; 0 secrets.",
            "callout": "<strong>Anti Error 404:</strong> Benar: <code>github.com/yourname/portfolio/index.html</code> &mdash; jangan sampai ketumpuk jadi <code>portfolio/portfolio/index.html</code>!",
            "code": (
                "# Opsi 1 (Pemula): Drag & drop isi folder portfolio/ di web GitHub\n"
                "# Opsi 2 (Git CLI Opsional):\n"
                "git init && git status          # Pastikan 0 file rahasia!\n"
                "git add index.html style.css script.js assets/\n"
                "git commit -m \"Initial personal portfolio website\"\n"
                "git branch -M main && git push -u origin main"
            ),
            "img": "assets/P01/ho_step6_github.png",
            "cap": "Target Step 6 (Phase 6): Seluruh file website tersimpan aman dan rapi di root repositori GitHub.",
        },
        {
            "num": 7, "stage": "Step 7 (Phase 7)", "mins": 8.0, "color": "green",
            "title": "Vercel Live &amp; Checklist",
            "goal": "Meng-online-kan repo GitHub ke <strong>Vercel (HTTPS Gratis)</strong>, lolos <strong>Checklist Web Portfolio (6 Poin)</strong>, &amp; share link!",
            "bullets": (
                '<li><span class="ho-sub-tag green">Import</span><span>Login <code>vercel.com</code> (Continue with GitHub) &rarr; <em>Add New Project</em> &rarr; Import repo <code>portfolio</code> &amp; ubah <strong>Project Name</strong> jadi <code>yourname</code>.</span></li>'
                '<li><span class="ho-sub-tag green">Setting</span><span>Preset <strong><code>Other</code></strong>, kosongkan <strong>Build Command</strong>, Output Directory = <code>./</code> &rarr; klik <strong>Deploy</strong>!</span></li>'
                '<li><span class="ho-sub-tag green">Checklist</span><span>Buka <code>https://yourname.vercel.app</code> di Incognito HP &rarr; cek <strong>6 Poin Checklist Web Portfolio</strong> &rarr; share di chat!</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 20–21): Phase 7 Vercel Live &amp; Checklist Web Portfolio",
            "check": "URL <code>https://yourname.vercel.app</code> mulus di HP &middot; Checklist 6/6 lulus &middot; Siap taruh di CV &amp; LinkedIn!",
            "callout": "<strong>Congrats!</strong> Simpan link GitHub &amp; link live Vercel-mu, lalu tempel langsung di <strong>Header CV</strong>, <strong>LinkedIn Featured</strong>, &amp; <strong>Bio</strong>!",
            "code": (
                "# 3 Setting Wajib Phase 7 — Vercel Deployment:\n"
                "[v] Framework Preset : Other (Static HTML/CSS/JS)\n"
                "[v] Build Command    : (kosongkan / leave empty)\n"
                "[v] Output Directory : ./ (root berisi index.html)\n"
                "--> Deploy -> Cek 6 Poin di https://yourname.vercel.app -> LIVE!"
            ),
            "img": "assets/P01/ho_step7_vercel.png",
            "cap": "Target Step 7 (Phase 7): Website portfolio resmi online 24 jam via HTTPS & lolos Checklist Web Portfolio!",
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
    # S35 · 3 KEY TAKEAWAYS (WHITE GOOGLE I/O · 2.0m)
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P01",
            kicker="WORKSHOP RECAP &middot; BUILDING WEBSITE PORTFOLIO WITH AI",
            title_html='3 Poin Utama <span class="hl-green">Workshop Ini</span>',
            pillars=[
                {
                    "bar": "blue", "pill_cls": "blue", "badge": "PHASE 1–3 · DESIGN &amp; DATA",
                    "title": "Desain &amp; Data Dulu, Baru Coding",
                    "bullets": [
                        "Pilih <strong>Style, Color Palette, &amp; Layout</strong> lalu kirim <strong>Formulir A–D</strong> sebelum AI coding.",
                        "Sepakati rancangan lewat <strong><code>APPROVE / REVISE / RESET</code></strong>.",
                        "Menangkan <strong>10 detik pertama</strong> &amp; lengkapi <strong>7 Essential Sections</strong> (0 <em>Lorem Ipsum</em>).",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8;">Phase 1 (Design) &rarr; Phase 2 (Data A–D) &rarr; Phase 3 (APPROVE)</span>',
                    "foot_cls": "blue",
                    "foot_html": "<strong>Kunci:</strong> Kamu menentukan arah desain; data aslimu menjadi satu-satunya acuan isi.",
                },
                {
                    "bar": "red", "pill_cls": "red", "badge": "PHASE 4–5 · STATIC, PWA &amp; QA",
                    "title": "3 File Static + Responsive &amp; PWA",
                    "bullets": [
                        "Cukup <strong>HTML5 + CSS3 + Vanilla JS</strong> murni (tanpa framework rumit atau database).",
                        "Uji <strong>Laptop (1280px), iPad (768px), Mobile (375px)</strong> &amp; <strong>PWA</strong> + fix pakai <code>1 Prompt = 1 Fokus</code>.",
                        "Jaga <strong>privasi &amp; NDA</strong>: 0 data rahasia, pakai data dummy jika proyek kantor.",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#C5221F;">HTML/CSS/JS &rarr; Laptop/iPad/Mobile + PWA &rarr; 1 Fokus Fix</span>',
                    "foot_cls": "yellow",
                    "foot_html": "<strong>Kunci:</strong> Selalu cek sendiri di browser multi-device &amp; Console sebelum dibagikan!",
                },
                {
                    "bar": "green", "pill_cls": "green", "badge": "PHASE 6–7 · GITHUB &amp; VERCEL LIVE",
                    "title": "GitHub &rarr; Vercel HTTPS Live",
                    "bullets": [
                        "Upload aman ke root repo <strong>GitHub</strong> (0 password/API key, nama file huruf kecil semua).",
                        "Deploy gratis di <strong>Vercel</strong>: Preset <code>Other</code>, Build kosong, Output <code>./</code> &rarr; <code>yourname.vercel.app</code>.",
                        "Lulus <strong>Checklist Web Portfolio (6 Poin)</strong> &rarr; pasang langsung di CV &amp; LinkedIn!",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#137333;">GitHub Root &rarr; Vercel (Other) &rarr; Checklist 6/6 LIVE!</span>',
                    "foot_cls": "green",
                    "foot_html": "<strong>Kunci:</strong> Tiap selesai proyek baru, update GitHub &rarr; link Vercel otomatis ikut ter-update!",
                },
            ],
            banner_left_html='<strong>Next Action:</strong> Simpan <code>Guideline PDF</code> &amp; <code>Formulir Data Portfolio</code> &mdash; setiap selesai proyek baru, tinggal update GitHub &rarr; link Vercel otomatis ter-update!',
            banner_quote="Clear design &middot; Real proof &middot; Live HTTPS.",
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Rangkum 3 poin utama workshop (Phase 1–3, Phase 4–5 Responsive+PWA, Phase 6–7 GitHub+Vercel+Checklist) dan ingatkan peserta menyimpan Guideline PDF & Formulir Data Portfolio.",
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
