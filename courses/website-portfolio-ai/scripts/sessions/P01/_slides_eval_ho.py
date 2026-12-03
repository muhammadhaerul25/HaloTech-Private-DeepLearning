"""Slides 32-50 for Building Website Portfolio with AI: Quick Quiz (4 options), Glossary, 12 Tools + 7-Phase Live Hands-On + Closing."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from _svg_illustrations import (  # noqa: E402
    SVG_QUIZ1_JS,
    SVG_QUIZ2_ORDER,
    SVG_QUIZ3_STATIC,
    SVG_QUIZ4_MOBILE,
    SVG_QUIZ5_VERCEL,
)
from core.html_shell import (  # noqa: E402
    make_closing_slide,
    make_cover_roadmap_slide,
    make_glossary_slide,
    make_handson_step_slide,
    make_qa_slide,
    make_references_slide,
    make_summary_3pillars_slide,
)


def build_eval_and_ho_slides(footer: str) -> list[str]:
    slides: list[str] = []

    # =========================================================================
    # S32 · COVER EVALUASI (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="QUICK CHECK &amp; FREE RESOURCES &middot; RECAP KONSEP",
            title="Quick Quiz (4 Options), Glossary &amp; Free Tools",
            description="Cek pemahaman 7-Phase workflow dalam 5 menit sebelum masuk 75 menit full live hands-on membangun &amp; deploy portfoliomu sendiri!",
            chips=[
                ("1", "Quick Quiz (5 Soal &middot; 4 Opsi)", "2.5m &middot; Klik A/B/C/D langsung cek jawaban"),
                ("2", "16 Web &amp; AI Glossary", "2.0m &middot; Search, filter Part 1–4, &amp; jump slide"),
                ("3", "12 Free Tools &amp; Benchmark", "0.0m &middot; muhammadhaerul.tech, fonts, icons &amp; Vercel"),
            ],
            footer_label=footer,
            data_title="Cover — Quick Quiz, Glossary &amp; Free Tools",
            notes="Alokasi waktu: 0.5 menit. Transisi dari teori 7-Phase ke Quick Quiz 5 soal (4 opsi A/B/C/D) sebelum masuk 75 menit live hands-on & penutup.",
        )
    )

    # =========================================================================
    # S33–S37 · QUICK QUIZ 1–5 (4 OPTIONS EACH · 5 × 0.5m = 2.5m)
    # =========================================================================
    quizzes = [
        {
            "id": "quiz1", "idx": 1, "bar": "blue", "ok": "C",
            "kicker": "QUIZ 1/5 (4 OPTIONS) &middot; 3 CORE LAYERS",
            "title": 'Membedakan <span class="hl-blue">HTML5, CSS3 &amp; Vanilla JS</span>',
            "q": "Kamu ingin menambahkan tombol <strong>'Salin Email'</strong> yang saat diklik memunculkan notif <em>'Email Disalin!'</em> selama 2 detik. File mana yang menjalankan aksi klik tersebut?",
            "choices": [
                "A. index.html (struktur teks &amp; semantic tags)",
                "B. style.css (warna, font, &amp; media query HP)",
                "C. script.js (Vanilla JavaScript untuk interaksi klik)",
                "D. assets/foto.jpg (aset gambar profil)",
            ],
            "ans": "<strong>Jawaban: C (<code>script.js</code>).</strong> HTML menyiapkan tombolnya, CSS mengatur warnanya, sedangkan <strong>Vanilla JavaScript</strong> menjalankan aksi clipboard &amp; notifikasi saat tombol diklik!",
            "vq": SVG_QUIZ1_JS + '<div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.6px; padding:10px;">Klik <code>Salin Email</code> &rarr; notif <strong>&ldquo;Email Disalin!&rdquo;</strong><br/><span style="color:#5F6368; font-size:10.6px;">HTML, CSS, JS, atau assets?</span></div>',
            "va": SVG_QUIZ1_JS + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px;"><strong>&#10003; Vanilla JS (script.js)!</strong> Menangani semua aksi klik: Dark Mode, Salin Email, &amp; filter proyek.</div>',
            "dt": "Quiz 1/5 — HTML5, CSS3 &amp; Vanilla JS",
        },
        {
            "id": "quiz2", "idx": 2, "bar": "red", "ok": "B",
            "kicker": "QUIZ 2/5 (4 OPTIONS) &middot; 7-PHASE DESIGN WIZARD",
            "title": 'Urutan Wajib <span class="hl-red">Phase 1 &rarr; Phase 4</span>',
            "q": "Dalam <strong>Interactive Design Wizard</strong>, urutan tahapan yang BENAR sebelum AI mulai membangun kode website (Phase 4) adalah...",
            "choices": [
                "A. Langsung coding dulu &rarr; baru tanya warna &amp; biodata di akhir",
                "B. Design Selection (Phase 1) &rarr; Personal Data Form (Phase 2) &rarr; Design Spec + APPROVE (Phase 3)",
                "C. Deploy ke Vercel dulu &rarr; baru isi Formulir Data Portofolio",
                "D. Push ke GitHub kosong &rarr; lalu minta AI mengarang proyek fiktif",
            ],
            "ans": "<strong>Jawaban: B!</strong> Memilih 10 dimensi desain (Phase 1), mengisi data asli (Phase 2), dan mengetik <code>APPROVE</code> atas CSS tokens (Phase 3) mencegah hasil generik &amp; data karangan!",
            "vq": SVG_QUIZ2_ORDER + '<div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-family:var(--font-code); font-size:11.6px; font-weight:700; padding:10px;">Phase 1 &rarr; Phase 2 &rarr; Phase 3 &rarr; Phase 4</div>',
            "va": SVG_QUIZ2_ORDER + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px;"><strong>&#10003; Design &rarr; Data Form &rarr; APPROVE Gate!</strong> AI dilarang membuat/mengubah file sebelum kamu ketik <code>APPROVE</code>.</div>',
            "dt": "Quiz 2/5 — Urutan Phase 1 sampai Phase 4",
        },
        {
            "id": "quiz3", "idx": 3, "bar": "blue", "ok": "D",
            "kicker": "QUIZ 3/5 (4 OPTIONS) &middot; PHASE 4 PURE STATIC STACK",
            "title": 'Stack Wajib <span class="hl-blue">Static Website</span> Pemula',
            "q": "Manakah kombinasi teknologi yang <strong>DIIZINKAN</strong> pada Phase 4 Interactive Design Wizard agar website ringan, mudah dibuka lokal, dan gratis di-deploy?",
            "choices": [
                "A. React + Next.js + Tailwind CSS + PostgreSQL",
                "B. Vue.js + npm bundler + Express.js backend",
                "C. Bootstrap CDN + PHP + MySQL Database",
                "D. Pure static HTML5 + CSS3 native + Vanilla JavaScript (0 framework / 0 build system)",
            ],
            "ans": "<strong>Jawaban: D!</strong> Pure static <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> langsung berjalan di browser tanpa install npm/database dan siap deploy ke Vercel dalam 30 detik!",
            "vq": SVG_QUIZ3_STATIC + '<div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-family:var(--font-code); font-size:11.2px; padding:10px;">portfolio/ &rarr; index.html &middot; style.css &middot; script.js</div>',
            "va": SVG_QUIZ3_STATIC + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px;"><strong>&#10003; Pure HTML5 + CSS3 + Vanilla JS!</strong> Nol ribet build system, cepat, &amp; 100% static.</div>',
            "dt": "Quiz 3/5 — Pure Static Website Stack",
        },
        {
            "id": "quiz4", "idx": 4, "bar": "green", "ok": "B",
            "kicker": "QUIZ 4/5 (4 OPTIONS) &middot; PHASE 5 QUALITY ASSURANCE",
            "title": 'Uji Responsif <span class="hl-green">HP 375px</span> di Laptop',
            "q": "Pada Phase 5 (Quality Assurance), bagaimana cara tercepat menguji tampilan layar HP <code>375px</code> dan mengecek error JS langsung di browser laptop?",
            "choices": [
                "A. Meminjam 5 merek HP berbeda sebelum mencoba di laptop",
                "B. Tekan F12 (DevTools) &rarr; aktifkan Device Mode 375px &amp; cek tab Console",
                "C. Memperkecil zoom browser laptop menjadi 25%",
                "D. Langsung deploy saja tanpa cek mobile karena semua HR pakai desktop",
            ],
            "ans": "<strong>Jawaban: B (DevTools <code>F12</code>).</strong> Dalam 3 detik kita langsung tahu apakah ada horizontal overflow di <code>375px</code> maupun error JavaScript di tab Console!",
            "vq": SVG_QUIZ4_MOBILE + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.6px; padding:10px;">Phase 5 QA: Cek HP <code>375px</code> + <code>0 JS errors</code> di laptop?</div>',
            "va": SVG_QUIZ4_MOBILE + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px;"><strong>&#10003; F12 &rarr; Device Mode + Console!</strong> Pastikan 0 overflow sebelum lanjut Phase 6 GitHub.</div>',
            "dt": "Quiz 4/5 — Phase 5 QA &amp; Mobile DevTools",
        },
        {
            "id": "quiz5", "idx": 5, "bar": "yellow", "ok": "A",
            "kicker": "QUIZ 5/5 (4 OPTIONS) &middot; PHASE 6 GITHUB &amp; PHASE 7 VERCEL",
            "title": 'Setting Wajib <span class="hl-yellow">Vercel Static Deploy</span>',
            "q": "Saat mengimpor repo static portfolio dari GitHub ke <strong>Vercel (Phase 7)</strong>, konfigurasi mana yang BENAR agar website langsung online tanpa error?",
            "choices": [
                "A. Framework Preset: Other, Build Command: kosong, Output Directory: root (berisi index.html)",
                "B. Framework Preset: Next.js, Build Command: npm run build, ganti nama jadi home.html",
                "C. Upload foto memakai path C:\\Users\\Nama\\Foto.JPG tanpa folder assets/",
                "D. Simpan API key &amp; password GitHub di dalam index.html lalu force-push",
            ],
            "ans": "<strong>Jawaban: A!</strong> Untuk static website HTML/CSS/JS di Vercel: pilih preset <code>Other</code>, kosongkan Build Command, pastikan <code>index.html</code> di root, &amp; pakai path relatif huruf kecil!",
            "vq": SVG_QUIZ5_VERCEL + '<div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-family:var(--font-code); font-size:11px; padding:10px;">Vercel Import: Preset = ? | Build = ? | Root = ?</div>',
            "va": SVG_QUIZ5_VERCEL + '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px;"><strong>&#10003; Preset: Other &middot; Build: empty &middot; Root: index.html!</strong> 30 detik langsung Live HTTPS!</div>',
            "dt": "Quiz 5/5 — Vercel Static Deployment Settings",
        },
    ]

    for q in quizzes:
        slides.append(
            make_qa_slide(
                qa_id=q["id"], qa_num=q["idx"], kicker=q["kicker"], title_html=q["title"],
                question_html=q["q"], choices=q["choices"], correct_choice=q["ok"],
                answer_html=q["ans"], vis_q_html=q["vq"], vis_a_html=q["va"],
                footer_label=footer,
                notes=f"Alokasi waktu: 0.5 menit. Quick Quiz {q['idx']}/5 (4 opsi A/B/C/D): ajak peserta klik opsi lalu bahas kunci singkat.",
                bar_color=q["bar"], data_title=q["dt"], quiz_progress_idx=q["idx"], quiz_total=5,
            )
        )

    # =========================================================================
    # S38 · QUICK GLOSSARY: 16 WEB & AI TERMS (2.0m)
    # =========================================================================
    slides.append(
        make_glossary_slide(
            kicker="TECH GLOSSARY &middot; BUILDING WEBSITE PORTFOLIO WITH AI",
            title_html='Quick Glossary: <span class="hl-blue">16 Web &amp; AI Terms</span> untuk Pemula',
            groups=[
                {
                    "ch": "b1", "color": "b1", "label": "Part 1", "heading": "Part 1 &middot; Web Basics &amp; Anatomy",
                    "col": "left", "grow": True,
                    "items": [
                        ("HTML5 / CSS3 / JS", "3 lapisan pure static web: struktur (HTML), visual (CSS), &amp; aksi klik (JS).", 6, "html css javascript static"),
                        ("Static Architecture", "Alur Source Files (4 file) &rarr; Browser Rendering &rarr; GitHub &rarr; Vercel CDN.", 7, "architecture browser cdn"),
                        ("Above the Fold", "Area layar pertama (6 detik awal) yang langsung terlihat sebelum scroll.", 9, "above the fold hero 6 second"),
                        ("Rumus P-A-R", "Project storytelling: Problem (masalah) &rarr; Action (solusi) &rarr; Result (dampak).", 11, "par problem action result"),
                    ],
                },
                {
                    "ch": "b2", "color": "b2", "label": "Part 2", "heading": "Part 2 &middot; Design Thinking &amp; Wizard",
                    "col": "left", "grow": True,
                    "items": [
                        ("Design Thinking", "5 tahap (Empathize&rarr;Define&rarr;Ideate&rarr;Prototype&rarr;Test) dipetakan ke 7 Phase Wizard.", 15, "design thinking prompt architecture"),
                        ("CSS Tokens", "Variabel warna eksplisit (--color-primary, --color-surface) agar desain konsisten.", 19, "css tokens variables hex"),
                        ("Approval Gate", "Aturan wajib ketik APPROVE / REVISE / RESET di Phase 3 sebelum AI menulis file.", 19, "approve revise reset gate"),
                        ("Data Asli (Phase 2)", "Data Formulir Phase 2 menjadi satu-satunya sumber fakta (0 proyek/angka palsu).", 20, "data asli formulir dummy"),
                    ],
                },
                {
                    "ch": "b3", "color": "b3", "label": "Part 3", "heading": "Part 3 &middot; Phase 5 QA &amp; Mobile",
                    "col": "right", "grow": True,
                    "items": [
                        ("Responsive Design", "Layout otomatis menyesuaikan layar Desktop (1280px), Tablet (768px), &amp; HP (375px).", 25, "responsive mobile hp"),
                        ("DevTools (F12)", "Alat bawaan browser untuk Device Mode 375px &amp; cek 0 JS Console errors.", 25, "devtools inspect f12 console"),
                        ("Reduced Motion", "Aturan prefers-reduced-motion agar animasi ringan ramah aksesibilitas.", 26, "prefers reduced motion animation"),
                        ("NDA &amp; Dummy Data", "Pakai data sintetis/agregat untuk demo proyek kantor yang bersifat rahasia.", 27, "nda privacy dummy data"),
                    ],
                },
                {
                    "ch": "b4", "color": "b4", "label": "Part 4", "heading": "Part 4 &middot; GitHub &amp; Vercel",
                    "col": "right", "grow": True,
                    "items": [
                        (".gitignore", "Daftar file lokal yang tidak boleh ikut ter-push ke repositori GitHub.", 30, "gitignore github commit"),
                        ("Preset: Other", "Pilihan Framework Preset di Vercel untuk static website HTML/CSS/JS murni.", 30, "vercel preset other static"),
                        ("Case-Sensitive", "Server Linux (Vercel/GitHub) membedakan Foto.JPG vs foto.jpg — pakai huruf kecil!", 31, "case sensitive path relatif"),
                        ("Open Graph (OG)", "Meta tag di &lt;head&gt; agar preview link rapi saat dibagikan ke WA/LinkedIn.", 26, "open graph seo meta"),
                    ],
                },
            ],
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Tunjukkan kotak cari dan tombol lompat SXX sebagai contekan cepat selama 75 menit sesi Hands-On.",
            data_title="Quick Glossary (16 Web &amp; AI Terms)",
        )
    )

    # =========================================================================
    # S39–S40 · FREE TOOLS & RESOURCES 1/2 & 2/2 (0.0m)
    # =========================================================================
    slides.append(
        make_references_slide(
            kicker="FREE TOOLS &amp; RESOURCES &middot; PART 1/2 (BENCHMARK &amp; DESIGN)",
            title_html='Benchmark &amp; Design Tools <span class="hl-blue">100% Free</span>',
            cards=[
                {
                    "num": "1", "title": "Muhammad Haerul — Portfolio Benchmark",
                    "url": "https://www.muhammadhaerul.tech/",
                    "tag": "Standar Utama ★", "tag_cls": "must", "featured": True,
                    "desc": "Referensi live standar industri: Hero 6 detik + metrik nyata, filter Skills, Dark Mode, EN/ID &amp; SEO Open Graph.",
                    "ctx": "S01, S09, S18", "accent": "acc-blue",
                },
                {
                    "num": "2", "title": "Google Fonts — Tipografi Web Gratis",
                    "url": "https://fonts.google.com/",
                    "tag": "Tipografi", "tag_cls": "doc",
                    "desc": "Pasangan font modern gratis (Sora + Inter, Manrope, atau Poppins) siap dipakai di Phase 1C.",
                    "ctx": "Phase 1C (S16)", "accent": "acc-yellow",
                },
                {
                    "num": "3", "title": "Lucide Icons — Ikon SVG Ringan",
                    "url": "https://lucide.dev/",
                    "tag": "Aset Ikon", "tag_cls": "code",
                    "desc": "Ikon minimalis gratis (LinkedIn, Email, GitHub, Sun/Moon) untuk Phase 1F Component Style.",
                    "ctx": "Phase 1F (S16)", "accent": "acc-green",
                },
                {
                    "num": "4", "title": "WebAIM Contrast Checker",
                    "url": "https://webaim.org/resources/contrastchecker/",
                    "tag": "Phase 5 QA", "tag_cls": "doc",
                    "desc": "Cek cepat apakah rasio kontras teks &amp; background memenuhi standar WCAG AA.",
                    "ctx": "Phase 5 (S26)", "accent": "acc-red",
                },
                {
                    "num": "5", "title": "Unsplash — Foto Bebas Royalti",
                    "url": "https://unsplash.com/",
                    "tag": "Foto Gratis", "tag_cls": "code",
                    "desc": "Sumber foto latar &amp; visual proyek berkualitas tinggi bebas watermark.",
                    "ctx": "Phase 2 &amp; S27", "accent": "acc-blue",
                },
                {
                    "num": "6", "title": "Chrome DevTools — Device Mode Guide",
                    "url": "https://developer.chrome.com/docs/devtools/device-mode",
                    "tag": "Uji Mobile", "tag_cls": "doc",
                    "desc": "Panduan resmi menguji tampilan responsif HP 375px langsung di Chrome/Edge.",
                    "ctx": "Phase 5 (S25)", "accent": "acc-green",
                },
            ],
            route_title="&#127912; Quick Design Asset Route Sebelum Hands-On",
            route_steps=[
                ("#1A73E8", "1. Lihat Benchmark (#1):", "Buka muhammadhaerul.tech untuk referensi whitespace, tipografi, &amp; responsif HP."),
                ("#137333", "2. Pilih Font &amp; Ikon (#2/#3):", "Siapkan pilihan font (Phase 1C) &amp; aset gambar bebas lisensi (#5)."),
                ("#B06000", "3. Audit Phase 5 (#4/#6):", "Biasakan tekan F12 &rarr; 375px + cek kontras sebelum push ke GitHub!"),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Daftar benchmark & tools desain gratis terverifikasi dari PLAN.md.",
            data_title="Free Tools &amp; Resources (1/2)",
        )
    )

    slides.append(
        make_references_slide(
            kicker="FREE TOOLS &amp; RESOURCES &middot; PART 2/2 (AI AGENT &amp; DEPLOY)",
            title_html='AI Coding Agents &amp; <span class="hl-green">Free Hosting</span>',
            cards=[
                {
                    "num": "7", "title": "Vercel — Deploy Static Website Gratis",
                    "url": "https://vercel.com/docs/deployments/overview",
                    "tag": "Phase 7 Utama ★", "tag_cls": "must", "featured": True,
                    "desc": "Import repo GitHub &rarr; Preset Other, Build Command kosong &rarr; live HTTPS dalam ~30 detik!",
                    "ctx": "Phase 7 (S30, S50)", "accent": "acc-green",
                },
                {
                    "num": "8", "title": "GitHub Pages — Quickstart",
                    "url": "https://docs.github.com/en/pages/quickstart",
                    "tag": "Alternatif Gratis", "tag_cls": "code",
                    "desc": "Alternatif hosting statis gratis permanen beralamat username.github.io dari repositori GitHub.",
                    "ctx": "Phase 6–7", "accent": "acc-blue",
                },
                {
                    "num": "9", "title": "Cursor — AI Code Editor",
                    "url": "https://cursor.com/",
                    "tag": "AI Coding Agent", "tag_cls": "code",
                    "desc": "AI Coding Agent untuk menjalankan 7-Phase Interactive Design Wizard langsung di folder lokal.",
                    "ctx": "Hands-On S1–S7", "accent": "acc-blue",
                },
                {
                    "num": "10", "title": "Google AI Studio / Gemini",
                    "url": "https://aistudio.google.com/",
                    "tag": "AI Assistant", "tag_cls": "doc",
                    "desc": "Membantu merapikan penulisan biodata &amp; studi kasus proyek P-A-R.",
                    "ctx": "Phase 2 (S43)", "accent": "acc-yellow",
                },
                {
                    "num": "11", "title": "Anthropic — Prompt Engineering Overview",
                    "url": "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview",
                    "tag": "Teknik Prompt", "tag_cls": "doc",
                    "desc": "Best practices menyusun prompt terstruktur &amp; wizard interaktif untuk model AI.",
                    "ctx": "Part 2 (S13)", "accent": "acc-red",
                },
                {
                    "num": "12", "title": "Google PageSpeed Insights",
                    "url": "https://pagespeed.web.dev/",
                    "tag": "Audit Performa", "tag_cls": "code",
                    "desc": "Masukkan URL Vercel live-mu untuk cek skor kecepatan, aksesibilitas &amp; SEO!",
                    "ctx": "Step 7 Bonus", "accent": "acc-green",
                },
            ],
            route_title="&#128640; Phase 6–7 Deployment Route",
            route_steps=[
                ("#137333", "1. Run Wizard (#9):", "Paste Interactive Design Wizard Prompt di AI Coding Agent dalam folder portfolio/."),
                ("#1A73E8", "2. Deploy Live (#7/#8):", "Push ke GitHub (Phase 6) &rarr; Import ke Vercel Preset Other (Phase 7) &rarr; Live HTTPS!"),
                ("#B06000", "3. Bonus Audit (#12):", "Uji URL publikmu di PageSpeed Insights untuk memastikan web ngebut di HP!"),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Daftar platform AI & hosting gratis terverifikasi dari PLAN.md.",
            data_title="Free Tools &amp; Resources (2/2)",
        )
    )

    # =========================================================================
    # S41 · COVER LIVE HANDS-ON 7 PHASES (1.0m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="LIVE HANDS-ON SESSION &middot; 75 MINS TO BUILD &amp; PUBLISH (+ CLOSING)",
            title="Hands-On Time: 7-Phase End-to-End Build!",
            description="Kita eksekusi 7 Phase Interactive Design Wizard secara berurutan (72m build + 3m closing) — dari kosong sampai live HTTPS URL di Vercel!",
            chips=[
                ("P1", "Design Wizard (10m)", "Paste prompt &rarr; pilih 10 dimensi A–J"),
                ("P2", "Data Form (10m)", "Isi Formulir A–C &amp; taruh foto di assets/"),
                ("P3", "APPROVE Gate (8m)", "Cek Design Spec + CSS Tokens &rarr; APPROVE"),
                ("P4", "Static Build (14m)", "AI build HTML5, CSS3, &amp; Vanilla JS"),
                ("P5", "QA &amp; Mobile (12m)", "F12 375px, 0 error JS, kontras &amp; polish"),
                ("P6–7", "GitHub &rarr; Vercel (17m)", "Git push (9m) &rarr; Vercel Other + Audit (8m)"),
            ],
            grid_3x2=True,
            env_strip="&#128214; Prompt_Playbook_Portfolio_AI.pdf &nbsp;|&nbsp; &#128221; Formulir_Data_Portofolio.md &nbsp;|&nbsp; &#9989; Target: Live HTTPS!",
            footer_label=footer,
            data_title="Cover — Live Hands-On 7 Phases",
            notes="Alokasi waktu: 1.0 menit. Minta peserta membuka folder baru bernama portfolio/ di AI Coding Agent dan membuka Prompt_Playbook_Portfolio_AI.pdf + Formulir_Data_Portofolio.md.",
        )
    )

    # =========================================================================
    # S42–S48 · HANDS-ON STEPS 1–7 (EXACT 7 PHASES = 71.0m; + S41 1.0m = 72.0m!)
    # =========================================================================
    step_labels = ["P1 Design", "P2 Form", "P3 Gate", "P4 Build", "P5 QA", "P6 GitHub", "P7 Vercel"]
    pb_name = "Prompt_Playbook_Portfolio_AI.pdf"

    ho_steps = [
        {
            "num": 1, "stage": "Step 1 (Phase 1)", "mins": 10.0, "color": "blue",
            "title": "Start Design Wizard &amp; Pilih 10 Dimensi (A–J)",
            "goal": "Mengaktifkan <strong>AI Portfolio Builder — Interactive Design Wizard</strong> dan menjawab pilihan desain <code>A–J</code>.",
            "bullets": (
                '<li><span class="ho-sub-tag">Folder</span><span>Buat folder baru <code>portfolio/</code> &amp; subfolder <code>assets/</code>, lalu buka di AI Coding Agent (Antigravity / Cursor).</span></li>'
                '<li><span class="ho-sub-tag">Paste</span><span>Copy seluruh <strong>Interactive Design Wizard Prompt</strong> dari Playbook (bagian 1) dan kirim ke AI Agent.</span></li>'
                '<li><span class="ho-sub-tag">Pilih A–J</span><span>Jawab pertanyaan AI satu per satu: Style, Palette, Font, Layout, Personality, Card/Button, Animasi, Foto, Proyek, &amp; Mode.</span></li>'
            ),
            "theory": "Sesuai Part 2 (Slide 15–16 &amp; 18): Design Thinking &times; Prompt &amp; 10 Dimensi A–J",
            "check": "AI merespons secara interaktif (belum menulis file kode!) &middot; 10 dimensi desain A–J selesai dipilih.",
            "callout": "<strong>Bingung pilih?</strong> Pakai preset benchmark <code>muhammadhaerul.tech</code>: <em>Clean Minimal + Clean Pro / Ocean Blue + Modern Sans + Split Hero</em>!",
            "code": (
                "# Kirim Master Wizard Prompt (versi lengkap di Playbook PDF):\n"
                "AI PORTFOLIO BUILDER — INTERACTIVE DESIGN WIZARD\n"
                "ROLE: AI Web Designer, UI/UX Specialist & Frontend Dev (HTML/CSS/JS).\n"
                "ATURAN: Wajib urut Phase 1->7. DILARANG buat file sebelum APPROVE!\n"
                "--> Mulai sekarang dengan PHASE 1 — DESIGN SELECTION (A. Style)."
            ),
            "img": "assets/P01/ho_step1_wizard.png",
            "cap": "Target Step 1 (Phase 1): Semua 10 dimensi desain (A–J) terkumpul secara interaktif sebelum lanjut ke data.",
        },
        {
            "num": 2, "stage": "Step 2 (Phase 2)", "mins": 10.0, "color": "red",
            "title": "Isi Formulir Data Portofolio (A–C)",
            "goal": "Mengirim <strong>data asli dari Formulir</strong> (biodata &amp; proyek) agar AI tidak mengarang <em>Lorem Ipsum</em>.",
            "bullets": (
                '<li><span class="ho-sub-tag red">Foto</span><span>Masukkan foto profil ke <code>portfolio/assets/foto.jpg</code> (huruf kecil! Jika belum ada, pilih <em>initial avatar</em>).</span></li>'
                '<li><span class="ho-sub-tag red">Isi Form</span><span>Buka <code>Formulir_Data_Portofolio.md</code>, isi <strong>A. Personal</strong>, <strong>B. Min 2–3 Proyek (P-A-R)</strong>, &amp; <strong>C. Target</strong>.</span></li>'
                '<li><span class="ho-sub-tag red">Cek Aman</span><span>Pastikan 0 password/API key &amp; pakai data dummy untuk proyek kantor yang ber-NDA, lalu kirim ke AI!</span></li>'
            ),
            "theory": "Sesuai Part 1–2 (Slide 11 &amp; 19): Rumus P-A-R &amp; Formulir Data Portofolio",
            "check": "Seluruh data A–C terkirim jujur &middot; 0 field sensitif/credential &middot; Foto (jika ada) rapi di <code>assets/</code>.",
            "callout": "<strong>Ada contoh lengkap!</strong> Cek contoh terisi (<em>Data Analyst &amp; Automation</em>) di <code>Prompt_Playbook_Portfolio_AI.md</code> sebagai panduan detail.",
            "code": (
                "FORMULIR DATA PORTOFOLIO (Phase 2)\n"
                "A. PERSONAL : Nama | Profesi/Target | Tagline | Bio | Edu | Exp | Skills\n"
                "   KONTAK   : Email | LinkedIn | GitHub | Foto: assets/foto.jpg\n"
                "B. PROYEK 1 : Nama | Masalah | Solusi | Tools | Hasil | Link Demo/Repo\n"
                "   PROYEK 2 : Nama | Masalah | Solusi | Tools | Hasil | (Data dummy jika NDA)\n"
                "C. TAMBAHAN : Target portofolio & target audiens (HR / klien)"
            ),
            "img": "assets/P01/ho_step2_form.png",
            "cap": "Target Step 2 (Phase 2): Biodata personal, 2–3 proyek P-A-R, & target audiens terkumpul sebagai sumber fakta tunggal.",
        },
        {
            "num": 3, "stage": "Step 3 (Phase 3)", "mins": 8.0, "color": "yellow",
            "title": "Review Design Spec &amp; Ketik APPROVE",
            "goal": "Memeriksa <strong>Design Specification + CSS Color Tokens</strong> dari AI dan menyetujuinya sebelum coding.",
            "bullets": (
                '<li><span class="ho-sub-tag yellow">Cek Token</span><span>Periksa 7 token warna eksplisit (<code>--color-background</code> s.d. <code>--color-border</code>) &amp; pasangan font-nya.</span></li>'
                '<li><span class="ho-sub-tag yellow">Cek Seksi</span><span>Pastikan struktur section, alasan kecocokan dengan profesimu, dan fitur interaktif sudah pas.</span></li>'
                '<li><span class="ho-sub-tag yellow">Putuskan</span><span>Jika ada 1 detail kurang cocok ketik <code>REVISE: ...</code>; jika semua pas ketik <strong><code>APPROVE</code></strong>!</span></li>'
            ),
            "theory": "Sesuai Part 2 (Slide 19): Phase 3 Design Summary &amp; Approval Gate",
            "check": "Ringkasan Design Specification lengkap tampil &middot; Kamu sudah mengetik <code>APPROVE</code> untuk membuka Phase 4!",
            "callout": "<strong>Kenapa Gate ini penting?</strong> Mengubah warna atau layout di Phase 3 cuma butuh 10 detik &mdash; jauh lebih cepat daripada rombak kode nanti!",
            "code": (
                "# Cek ringkasan Phase 3 dari AI:\n"
                "  --color-background, --color-surface, --color-primary, --color-accent\n"
                "  Typography scale + Section structure + Interactive features\n\n"
                "# Balasan kamu ke AI:\n"
                "  REVISE: ganti --color-primary ke #1A73E8   (jika ingin revisi kecil)\n"
                "  APPROVE                                    (jika siap lanjut Phase 4!)"
            ),
            "img": "assets/P01/ho_step3_approve.png",
            "cap": "Target Step 3 (Phase 3): Seluruh token warna, font, & section disepakati lewat perintah APPROVE.",
        },
        {
            "num": 4, "stage": "Step 4 (Phase 4)", "mins": 14.0, "color": "blue",
            "title": "Build Pure Static Website &amp; Local Preview",
            "goal": "AI Coding Agent menulis <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> murni sesuai Design Spec.",
            "bullets": (
                '<li><span class="ho-sub-tag">Generate</span><span>Setelah <code>APPROVE</code>, biarkan AI Agent membangun struktur folder <code>portfolio/</code> secara otomatis.</span></li>'
                '<li><span class="ho-sub-tag">Cek Stack</span><span>Pastikan hanya <strong>HTML5 + CSS3 + Vanilla JS</strong> (0 <code>package.json</code>, 0 React/Tailwind/npm!).</span></li>'
                '<li><span class="ho-sub-tag">Preview</span><span>Klik-ganda <code>index.html</code> di browser &mdash; pastikan semua data aslimu muncul &amp; 0 <em>Lorem Ipsum</em>!</span></li>'
            ),
            "theory": "Sesuai Part 1–2 (Slide 07 &amp; 20): Static Architecture &amp; Phase 4 Rules",
            "check": "File <code>index.html</code>, <code>style.css</code>, <code>script.js</code> terbentuk &middot; Website v1 terbuka normal di browser.",
            "callout": "<strong>Aha Moment:</strong> Dalam hitungan menit, website portfolio dengan token desain pilihanmu &amp; konten aslimu sudah berdiri!",
            "code": (
                "# Verifikasi struktur folder hasil Phase 4:\n"
                "portfolio/\n"
                "├── index.html   (Semantic HTML5, data 100% dari Phase 2)\n"
                "├── style.css    (CSS Variables dari token Phase 3 + responsive)\n"
                "├── script.js    (Vanilla JS murni: Dark Mode / Copy Email / Filter)\n"
                "└── assets/      (foto.jpg huruf kecil, object-fit: cover)"
            ),
            "img": "assets/P01/ho_step4_build.png",
            "cap": "Target Step 4 (Phase 4): Folder static bersih terbentuk & halaman v1 menyala langsung di browser lokal.",
        },
        {
            "num": 5, "stage": "Step 5 (Phase 5)", "mins": 12.0, "color": "green",
            "title": "Quality Assurance, Mobile 375px &amp; Polish",
            "goal": "Menjalankan audit Phase 5 (HP <code>375px</code>, 0 error JS, kontras, fallback) &amp; revisi <code>1 Prompt = 1 Focus</code>.",
            "bullets": (
                '<li><span class="ho-sub-tag green">Uji F12</span><span>Tekan <code>F12</code> &rarr; <strong>Device Mode 375px</strong> (cek 0 horizontal scroll) &amp; buka tab <strong>Console</strong> (0 error merah).</span></li>'
                '<li><span class="ho-sub-tag green">Polish</span><span>Cek foto (<code>object-fit: cover</code>), kontras teks terang/gelap, <code>prefers-reduced-motion</code>, &amp; tombol JS.</span></li>'
                '<li><span class="ho-sub-tag green">Revisi 1-1</span><span>Jika ada bug, ambil <strong>screenshot</strong> &rarr; kirim fix prompt 1 fokus + kunci bagian yang sudah rapi!</span></li>'
            ),
            "theory": "Sesuai Part 3 (Slide 23–26): Golden Rule, Debugging Lab &amp; Phase 5 QA Audit",
            "check": "Desktop &amp; HP 375px mulus (0 overflow) &middot; 0 Console error &middot; Semua tombol &amp; link berfungsi normal.",
            "callout": "<strong>Tips Cepat:</strong> Gunakan 6 Debugging Prompts siap copy di <code>Prompt_Playbook_Portfolio_AI.pdf</code> halaman 2!",
            "code": (
                "# Prompt Phase 5 QA + Polish Presisi:\n"
                "Jalankan PHASE 5 — QUALITY ASSURANCE pada proyek ini:\n"
                "1) Cek semantic HTML, path CSS/JS/assets relatif & huruf kecil.\n"
                "2) Pastikan pada @media (max-width: 768px) 0 horizontal scroll.\n"
                "3) Cek kontras WCAG AA, fallback font/foto, & prefers-reduced-motion.\n"
                "Laporkan temuan dan perbaiki tanpa mengubah Design Spec yang disetujui."
            ),
            "img": "assets/P01/ho_step5_qa.png",
            "cap": "Target Step 5 (Phase 5): Lolos audit visual & teknis di Desktop 1280px sekaligus Mobile 375px (0 error).",
        },
        {
            "num": 6, "stage": "Step 6 (Phase 6)", "mins": 9.0, "color": "blue",
            "title": "GitHub Push (Safe Commit &amp; Repo)",
            "goal": "Menyimpan seluruh file static portfolio secara aman ke repositori <strong>GitHub</strong>.",
            "bullets": (
                '<li><span class="ho-sub-tag">Cek Aman</span><span>Periksa <code>git status</code> &amp; <code>.gitignore</code> &mdash; pastikan 0 file rahasia/credentials ikut masuk commit!</span></li>'
                '<li><span class="ho-sub-tag">Buat Repo</span><span>Buat repo publik baru di <code>github.com</code> (mis. <code>my-portfolio</code>), atau minta AI pandu via GitHub CLI/Web Upload.</span></li>'
                '<li><span class="ho-sub-tag">Push</span><span>Buat commit deskriptif &rarr; <code>git push -u origin main</code> (tanpa force-push!) &rarr; cek file muncul di GitHub.</span></li>'
            ),
            "theory": "Sesuai Part 4 (Slide 30–31): Phase 6 GitHub Workflow &amp; Keamanan Repo",
            "check": "Repo GitHub publik terbentuk &middot; <code>index.html</code>, <code>style.css</code>, <code>script.js</code>, &amp; <code>assets/</code> terlihat di root repo.",
            "callout": "<strong>Belum install Git di laptop?</strong> Alternatif 1 menit: buka repo baru di <code>github.com</code> &rarr; klik <em>uploading an existing file</em> &rarr; drag folder &rarr; Commit!",
            "code": (
                "# Perintah Git standar Phase 6 (atau minta AI Agent memandu):\n"
                "git init\n"
                "git status                      # Pastikan 0 file rahasia!\n"
                "git add index.html style.css script.js assets/\n"
                "git commit -m \"Initial personal portfolio website\"\n"
                "git branch -M main && git push -u origin main"
            ),
            "img": "assets/P01/ho_step6_github.png",
            "cap": "Target Step 6 (Phase 6): Source code static portfolio tersimpan aman dan terverifikasi di repositori GitHub.",
        },
        {
            "num": 7, "stage": "Step 7 (Phase 7)", "mins": 8.0, "color": "green",
            "title": "Vercel Free Deploy &amp; 10-Point Launch Audit",
            "goal": "Men-deploy repo GitHub ke <strong>Vercel (HTTPS Live)</strong>, menguji di HP sendiri, &amp; menyelesaikan Final Report!",
            "bullets": (
                '<li><span class="ho-sub-tag green">Import</span><span>Login <code>vercel.com</code> (Continue with GitHub) &rarr; <em>Add New Project</em> &rarr; Import repo portfoliomu.</span></li>'
                '<li><span class="ho-sub-tag green">Setting</span><span>Pilih Preset <strong><code>Other</code></strong>, kosongkan <strong>Build Command</strong>, pastikan <strong>Output Directory</strong> = root (<code>index.html</code>) &rarr; <strong>Deploy</strong>!</span></li>'
                '<li><span class="ho-sub-tag green">Verify</span><span>Buka URL <code>https://...vercel.app</code> di HP sendiri (Incognito) &rarr; centang 10-Point Checklist &rarr; share di chat kelas!</span></li>'
            ),
            "theory": "Sesuai Part 4 (Slide 30–32): Phase 7 Vercel Settings &amp; 10-Point Launch Checklist",
            "check": "URL publik <code>https://...vercel.app</code> terverifikasi 200 OK di HP &middot; 10/10 Checklist lulus &middot; Siap taruh di CV/LinkedIn!",
            "callout": "<strong>Congrats!</strong> Minta AI membuat <strong>Final Report</strong> (Design Spec, URL GitHub, &amp; URL Vercel Live) untuk dokumentasi pribadimu!",
            "code": (
                "# Checklist Phase 7 — Vercel Deployment:\n"
                "[v] Framework Preset : Other (Static Website)\n"
                "[v] Build Command    : (kosongkan / empty)\n"
                "[v] Output Directory : ./ (folder berisi index.html)\n"
                "--> Klik Deploy -> Buka https://namamu.vercel.app di HP -> LIVE!\n"
                "--> Bonus: Uji performa di https://pagespeed.web.dev/"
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
                code_hint="Copy to AI Agent",
                highlight_code=False,
            )
        )

    # =========================================================================
    # S49 · 3 KEY TAKEAWAYS TODAY (WHITE GOOGLE I/O · 2.0m)
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P01",
            kicker="WORKSHOP RECAP &middot; BUILDING WEBSITE PORTFOLIO WITH AI",
            title_html='3 Key Takeaways <span class="hl-green">Today</span>',
            pillars=[
                {
                    "bar": "blue", "pill_cls": "blue", "badge": "PHASE 1–3 · DESIGN &amp; DATA",
                    "title": "Wizard First, Code Later",
                    "bullets": [
                        "Pilih <strong>10 dimensi desain (A–J)</strong> &amp; isi <strong>Formulir Data Asli</strong> sebelum coding.",
                        "Kunci CSS tokens lewat Confirmation Gate <strong><code>APPROVE / REVISE / RESET</code></strong>.",
                        "Menangkan <strong>6 detik pertama</strong> &amp; tulis proyek dengan rumus <strong>P-A-R</strong>.",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8;">Phase 1 (A–J) &rarr; Phase 2 (Form) &rarr; Phase 3 (APPROVE)</span>',
                    "foot_cls": "blue",
                    "foot_html": "<strong>Key:</strong> Kamu menentukan arah desain; data aslimu menjadi satu-satunya acuan konten.",
                },
                {
                    "bar": "red", "pill_cls": "red", "badge": "PHASE 4–5 · STATIC &amp; QA",
                    "title": "Pure Static + 10-Point QA",
                    "bullets": [
                        "Bangun <strong>HTML5 + CSS3 + Vanilla JS</strong> murni (tanpa React/npm/database).",
                        "Iterasi presisi <strong>1 Prompt = 1 Focus</strong> + screenshot + uji HP <strong>375px</strong> (<code>F12</code>).",
                        "Jaga <strong>privasi &amp; NDA</strong>: 0 credentials, 0 angka palsu, pakai dummy data jika kantor.",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#C5221F;">HTML/CSS/JS &rarr; F12 375px &rarr; WCAG &rarr; Reduced Motion</span>',
                    "foot_cls": "yellow",
                    "foot_html": "<strong>Key:</strong> Selalu verifikasi langsung di browser — jangan percaya klaim tanpa tes!",
                },
                {
                    "bar": "green", "pill_cls": "green", "badge": "PHASE 6–7 · DEPLOY LIVE",
                    "title": "GitHub &rarr; Vercel HTTPS Live",
                    "bullets": [
                        "Push aman ke <strong>GitHub</strong> (<code>.gitignore</code> bersih, commit deskriptif, 0 force-push).",
                        "Deploy gratis di <strong>Vercel</strong>: Preset <code>Other</code>, Build Command kosong, <code>index.html</code> di root.",
                        "Lulus <strong>10-Point Launch Checklist</strong> &amp; simpan Final Report sebelum taruh di CV/LinkedIn!",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#137333;">GitHub Push &rarr; Vercel (Other) &rarr; HTTPS Live 24/7!</span>',
                    "foot_cls": "green",
                    "foot_html": "<strong>Take-Home:</strong> <code>Prompt_Playbook_Portfolio_AI.pdf</code> + <code>Formulir_Data_Portofolio.md</code>!",
                },
            ],
            banner_left_html="<strong>Quick Reference:</strong> Tech Glossary (<strong>Slide 40</strong>) &middot; Benchmark <code>muhammadhaerul.tech</code> &amp; Tools (<strong>Slide 41–42</strong>).",
            banner_quote="&ldquo;Portfoliomu yang live hari ini lebih berharga daripada ide sempurna yang tak pernah rilis.&rdquo;",
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Rangkum 3 pilar 7-Phase End-to-End dan pastikan peserta sudah menyimpan Prompt Playbook PDF, Formulir Data, serta link live masing-masing.",
        )
    )

    # =========================================================================
    # S50 · CLOSING & KEY QUOTE (WHITE GOOGLE I/O · 1.0m)
    # =========================================================================
    slides.append(
        make_closing_slide(
            session_id="HALOTECH",
            status_badge="&#10003; 7 Phases Complete &middot; Officially Live!",
            headline_html='AI writes the code in seconds &mdash; tapi <span class="hl-green">cerita asli, rasa desain, dan konsistensimu merilis karya</span> yang bikin portfoliomu berkesan.',
            subtext_html='Thank you sudah join workshop <strong style="color:#202124;">Building Website Portfolio with AI</strong>! Keep updating proyek barumu di GitHub &rarr; Vercel setiap kali kamu menyelesaikan karya baru.',
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Berikan apresiasi kepada peserta yang berhasil menuntaskan 7 Phase hingga URL HTTPS live, lalu tutup dengan foto bersama & saling kunjung link portfolio!",
        )
    )

    return slides
