"""Slides 31-48 for Building Website Portfolio with AI: Evaluasi (Kuis 5, Kamus 16, 2 Referensi) + Hands-On 6 Langkah + Penutup Putih."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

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
    # S31 · COVER EVALUASI (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="EVALUASI &amp; REFERENSI &middot; PEMANTAPAN KONSEP",
            title="Kuis 5 Soal, Kamus &amp; Tools Gratis",
            description="Kita cek pemahaman inti dengan cepat dalam 5 menit sebelum masuk 75 menit praktik live membangun &amp; mempublikasikan portfoliomu sendiri!",
            chips=[
                ("1", "Kuis Cepat 5 Soal", "2.5m &middot; Klik A/B/C langsung cek jawaban"),
                ("2", "Kamus 16 Istilah Web &amp; AI", "2.0m &middot; Cari, filter Bab 1–4, &amp; lompat slide"),
                ("3", "12 Tools &amp; Referensi Gratis", "0.0m &middot; Benchmark, font, ikon, AI &amp; hosting gratis"),
            ],
            footer_label=footer,
            data_title="Cover — Kuis, Kamus &amp; Referensi",
            notes="Alokasi waktu: 0.5 menit. Transisi dari teori Bab 1-4 ke kuis cepat 5 menit sebelum masuk 75 menit sesi Hands-On live & penutup.",
        )
    )

    # =========================================================================
    # S32–S36 · KUIS 1–5 (5 × 1.0m = 5.0m)
    # =========================================================================
    quizzes = [
        {
            "id": "quiz1", "idx": 1, "bar": "blue", "ok": "C",
            "kicker": "KUIS 1/5 &middot; 3 LAPISAN WEBSITE",
            "title": 'Membedakan <span class="hl-blue">HTML, CSS &amp; JavaScript</span>',
            "q": "Kamu ingin menambahkan fitur <strong>tombol 'Salin Email'</strong> yang saat diklik memunculkan pesan <em>'Email Disalin!'</em>. Lapisan mana yang bertugas menangani interaksi klik tersebut?",
            "choices": [
                "A. HTML (index.html)",
                "B. CSS (style.css)",
                "C. JavaScript (script.js)",
            ],
            "ans": "<strong>Jawaban: C (JavaScript).</strong> HTML menyiapkan tombolnya, CSS memberi warna &amp; bentuk tombolnya, sedangkan <strong>JavaScript</strong> yang menjalankan aksi saat tombol diklik!",
            "vq": '<div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:12.5px; padding:14px;">Klik tombol <code>Salin Email</code> &rarr; muncul notif <strong>&ldquo;Email Disalin!&rdquo;</strong><br/><span style="color:#5F6368; font-size:11px;">Tugas HTML, CSS, atau JavaScript?</span></div>',
            "va": '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:12px;"><strong>&#10003; JavaScript!</strong> Seperti sakelar lampu &mdash; menangani semua aksi klik, toggle Dark Mode, &amp; filter proyek.</div>',
            "dt": "Kuis 1/5 — HTML, CSS &amp; JavaScript",
        },
        {
            "id": "quiz2", "idx": 2, "bar": "blue", "ok": "B",
            "kicker": "KUIS 2/5 &middot; ANATOMI PORTFOLIO &amp; P-A-R",
            "title": 'Cara Menulis Proyek yang <span class="hl-green">Menarik HR</span>',
            "q": "Manakah cara paling kuat untuk menuliskan kartu proyek di halaman portfoliomu?",
            "choices": [
                "A. Cukup tulis judul proyek singkat saja tanpa penjelasan",
                "B. Jelaskan Masalah (Problem) &rarr; Tindakanmu (Action) &rarr; Hasil nyata (Result)",
                "C. Tempel seluruh laporan makalah 10 halaman ke dalam kartu proyek",
            ],
            "ans": "<strong>Jawaban: B (Rumus P-A-R).</strong> Perekrut memindai cepat: 3 kalimat ringkas <em>Problem &rarr; Action &rarr; Result</em> langsung memperlihatkan kemampuan pemecahan masalah dan dampak kerjamu!",
            "vq": '<div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:12.5px; padding:14px;">Kartu Proyek Portfolio<br/><span style="color:#5F6368; font-size:11px;">Judul saja, makalah 10 halaman, atau format P-A-R?</span></div>',
            "va": '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:12px;"><strong>&#10003; Problem &rarr; Action &rarr; Result!</strong> Ringkas, konkret, dan berlaku untuk tugas kuliah, organisasi, maupun kerja nyata.</div>',
            "dt": "Kuis 2/5 — Rumus Proyek P-A-R",
        },
        {
            "id": "quiz3", "idx": 3, "bar": "red", "ok": "A",
            "kicker": "KUIS 3/5 &middot; FORMULA PROMPT R-C-S-D-C",
            "title": 'Mengisi Komponen <span class="hl-red">R-C-S-D-C</span>',
            "q": "Dalam Formula Prompt <strong>R-C-S-D-C</strong>, huruf <strong>R, C, S, D, C</strong> secara berurutan berarti...",
            "choices": [
                "A. Role, Context, Structure, Design, Constraints",
                "B. React, Cloud, Server, Database, Code",
                "C. Random, Copy, Style, Deploy, Color",
            ],
            "ans": "<strong>Jawaban: A (Role, Context, Structure, Design, Constraints).</strong> Kelima bagian ini memberi AI peran, data dirimu, 6 seksi wajib, selera visual, serta pagar pengaman teknis.",
            "vq": '<div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-family:var(--font-code); font-size:14px; font-weight:700; padding:14px;">R &middot; C &middot; S &middot; D &middot; C = ?</div>',
            "va": '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:12px;"><strong>&#10003; Role &middot; Context &middot; Structure &middot; Design &middot; Constraints</strong> (tersedia siap salin di Prompt Playbook!).</div>',
            "dt": "Kuis 3/5 — Formula R-C-S-D-C",
        },
        {
            "id": "quiz4", "idx": 4, "bar": "green", "ok": "B",
            "kicker": "KUIS 4/5 &middot; ITERASI &amp; RESPONSIF HP",
            "title": 'Cara Cepat Menguji <span class="hl-green">Tampilan HP</span> di Laptop',
            "q": "Sebelum men-deploy website ke internet, bagaimana cara tercepat mengecek apakah portfoliomu rapi di layar HP <code>375px</code> langsung dari browser laptop?",
            "choices": [
                "A. Harus meminjam 5 jenis HP berbeda terlebih dulu",
                "B. Buka DevTools (F12 / Inspect) lalu aktifkan Device Mode (ikon HP/Tablet)",
                "C. Memperkecil zoom browser menjadi 25%",
            ],
            "ans": "<strong>Jawaban: B (Chrome/Edge DevTools Device Mode).</strong> Dalam 3 detik kita langsung tahu apakah ada teks kepotong atau scroll ke samping di layar <code>375px</code>!",
            "vq": '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:12.5px; padding:14px;">Bagaimana cek tampilan <code>375px</code> tanpa pindah perangkat dulu?</div>',
            "va": '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:12px;"><strong>&#10003; F12 &rarr; Toggle Device Mode!</strong> Pastikan 0 scroll samping sebelum lanjut ke tahap deploy.</div>',
            "dt": "Kuis 4/5 — Cek Responsif DevTools",
        },
        {
            "id": "quiz5", "idx": 5, "bar": "yellow", "ok": "A",
            "kicker": "KUIS 5/5 &middot; DEPLOY GRATIS &amp; JEBAKAN FILE",
            "title": 'Dua Aturan Wajib Saat <span class="hl-yellow">Deploy Gratis</span>',
            "q": "Mengapa halaman depan website wajib bernama <code>index.html</code> dan path foto memakai <code>assets/foto.jpg</code> (bukan <code>C:\\Users\\...</code>)?",
            "choices": [
                "A. Karena server otomatis mencari index.html &amp; server internet tidak bisa membaca drive C: di laptop pribadimu",
                "B. Hanya syarat dari browser Chrome saja",
                "C. Karena Vercel tidak mendukung folder assets/",
            ],
            "ans": "<strong>Jawaban: A.</strong> Server hosting selalu mencari <code>index.html</code> sebagai pintu masuk utama, dan path relatif (dengan huruf besar-kecil persis!) menjamin foto muncul di semua perangkat pengunjung.",
            "vq": '<div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-family:var(--font-code); font-size:11.5px; padding:14px;">index.html + assets/foto.jpg<br/>(bukan C:\\Users\\...)</div>',
            "va": '<div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:12px;"><strong>&#10003; Portabel &amp; Bebas 404!</strong> Nama file huruf kecil semua + path relatif menjamin deploy mulus di Vercel &amp; GitHub Pages.</div>',
            "dt": "Kuis 5/5 — Aturan Deploy &amp; Path Relatif",
        },
    ]

    for q in quizzes:
        slides.append(
            make_qa_slide(
                qa_id=q["id"], qa_num=q["idx"], kicker=q["kicker"], title_html=q["title"],
                question_html=q["q"], choices=q["choices"], correct_choice=q["ok"],
                answer_html=q["ans"], vis_q_html=q["vq"], vis_a_html=q["va"],
                footer_label=footer,
                notes=f"Alokasi waktu: 0.5 menit. Kuis cepat {q['idx']}/5: ajak peserta mengklik opsi A/B/C sebelum membuka penjelasan.",
                bar_color=q["bar"], data_title=q["dt"], quiz_progress_idx=q["idx"], quiz_total=5,
            )
        )

    # =========================================================================
    # S37 · KAMUS 16 ISTILAH WEB & AI (2.0m)
    # =========================================================================
    slides.append(
        make_glossary_slide(
            kicker="KAMUS ISTILAH SANTAI &middot; BUILDING WEBSITE PORTFOLIO WITH AI",
            title_html='Kamus <span class="hl-blue">16 Istilah Web &amp; AI</span> untuk Pemula',
            groups=[
                {
                    "ch": "b1", "color": "b1", "label": "Bab 1", "heading": "Bab 1 &middot; Fondasi Web &amp; Portfolio",
                    "col": "left", "grow": True,
                    "items": [
                        ("HTML / CSS / JS", "3 lapisan web: kerangka isi (HTML), desain warna (CSS), &amp; aksi klik (JS).", 6, "html css javascript"),
                        ("Above the Fold", "Area layar pertama yang langsung terlihat pengunjung sebelum menggulir.", 8, "above the fold hero"),
                        ("CTA (Call to Action)", "Tombol ajakan utama seperti 'Lihat Proyek' atau 'Hubungi Saya'.", 8, "cta tombol aksi"),
                        ("Rumus P-A-R", "Format menulis proyek: Problem (masalah) &rarr; Action (aksi) &rarr; Result (hasil).", 10, "par problem action result"),
                    ],
                },
                {
                    "ch": "b2", "color": "b2", "label": "Bab 2", "heading": "Bab 2 &middot; Prompting &amp; AI Agent",
                    "col": "left", "grow": True,
                    "items": [
                        ("R-C-S-D-C", "Kerangka prompt 5 bagian: Role, Context, Structure, Design, Constraints.", 14, "rcsdc prompt formula"),
                        ("AI Coding Agent", "Asisten AI (Antigravity/Cursor/Claude) yang langsung membuat &amp; mengedit file.", 17, "ai coding agent cursor antigravity"),
                        ("Lorem Ipsum", "Teks bahasa Latin palsu pengisi sementara &mdash; wajib dihapus sebelum online!", 13, "lorem ipsum dummy"),
                        ("Constraints", "Batasan wajib di prompt (mis. HTML/CSS/JS murni, responsif HP, tanpa teks palsu).", 14, "constraints batasan"),
                    ],
                },
                {
                    "ch": "b3", "color": "b3", "label": "Bab 3", "heading": "Bab 3 &middot; Iterasi &amp; Desain",
                    "col": "right", "grow": True,
                    "items": [
                        ("Responsive Design", "Tata letak web yang otomatis menyesuaikan ukuran layar Laptop, Tablet, &amp; HP.", 22, "responsive mobile hp"),
                        ("DevTools (F12)", "Alat bawaan browser Chrome/Edge untuk menguji tampilan ukuran HP 375px.", 22, "devtools inspect f12"),
                        ("Whitespace", "Ruang kosong lega di sekitar teks/kartu agar desain terasa bersih &amp; elegan.", 23, "whitespace jarak desain"),
                        ("object-fit: cover", "Aturan CSS agar foto profil &amp; proyek mengisi bingkai rapi tanpa gepeng.", 23, "object fit cover foto"),
                    ],
                },
                {
                    "ch": "b4", "color": "b4", "label": "Bab 4", "heading": "Bab 4 &middot; Deploy &amp; Publish",
                    "col": "right", "grow": True,
                    "items": [
                        ("Hosting &amp; Domain", "Hosting = server 24 jam penyimpan file; Domain = alamat link website-mu.", 27, "hosting domain server"),
                        ("HTTPS (SSL)", "Protokol gembok keamanan otomatis gratis di Vercel &amp; GitHub Pages.", 27, "https ssl aman"),
                        ("Path Relatif", "Alamat file lokal seperti assets/foto.jpg agar gambar tetap tampil saat online.", 28, "path relatif gambar"),
                        ("Open Graph (OG)", "Meta tag di &lt;head&gt; agar link terlihat rapi ber-preview saat dikirim ke WA/LinkedIn.", 23, "open graph seo meta"),
                    ],
                },
            ],
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Tunjukkan kotak cari dan tombol lompat SXX sebagai contekan cepat selama sesi praktik live.",
            data_title="Kamus Istilah Web &amp; AI (16 Istilah)",
        )
    )

    # =========================================================================
    # S38–S39 · REFERENSI & TOOLS GRATIS 1/2 & 2/2 (0.0m)
    # =========================================================================
    slides.append(
        make_references_slide(
            kicker="REFERENSI &amp; TOOLS GRATIS &middot; BAGIAN 1/2 (DESAIN &amp; FONDASI WEB)",
            title_html='Tools Desain &amp; Belajar Web <span class="hl-blue">100% Gratis</span>',
            cards=[
                {
                    "num": "1", "title": "Muhammad Haerul — Portfolio Benchmark",
                    "url": "https://www.muhammadhaerul.tech/",
                    "tag": "Standar Utama ★", "tag_cls": "must", "featured": True,
                    "desc": "Referensi live standar industri: Hero 6 detik + metrik nyata, filter Skills, Dark Mode, EN/ID & SEO Open Graph.",
                    "ctx": "Bab 1–3 (S01, S08, S16)", "accent": "acc-blue",
                },
                {
                    "num": "2", "title": "Google Fonts — Tipografi Web Gratis",
                    "url": "https://fonts.google.com/",
                    "tag": "Tipografi", "tag_cls": "doc",
                    "desc": "Pasangan font modern gratis (Sora + Inter atau Poppins + Roboto) siap disebut langsung di prompt AI.",
                    "ctx": "Bab 2 &amp; 3 (S14, S23)", "accent": "acc-yellow",
                },
                {
                    "num": "3", "title": "Lucide Icons — Ikon SVG Ringan",
                    "url": "https://lucide.dev/",
                    "tag": "Aset Ikon", "tag_cls": "code",
                    "desc": "Ikon minimalis gratis (LinkedIn, Email, GitHub, Sun/Moon) yang mudah dipasang AI.",
                    "ctx": "Bab 3 (S24)", "accent": "acc-green",
                },
                {
                    "num": "4", "title": "WebAIM Contrast Checker",
                    "url": "https://webaim.org/resources/contrastchecker/",
                    "tag": "Audit Warna", "tag_cls": "doc",
                    "desc": "Cek cepat apakah warna teks dan latar belakang portfoliomu sudah nyaman dibaca.",
                    "ctx": "Bab 3 (S21, S23)", "accent": "acc-red",
                },
                {
                    "num": "5", "title": "Unsplash — Foto Bebas Royalti",
                    "url": "https://unsplash.com/",
                    "tag": "Foto Gratis", "tag_cls": "code",
                    "desc": "Sumber foto latar &amp; ilustrasi proyek berkualitas tinggi bebas watermark.",
                    "ctx": "Bab 3 (S24)", "accent": "acc-blue",
                },
                {
                    "num": "6", "title": "Chrome DevTools — Device Mode Guide",
                    "url": "https://developer.chrome.com/docs/devtools/device-mode",
                    "tag": "Uji Mobile", "tag_cls": "doc",
                    "desc": "Panduan resmi menguji tampilan responsif layar HP langsung di browser Chrome/Edge.",
                    "ctx": "Bab 3 (S22)", "accent": "acc-green",
                },
            ],
            route_title="&#127912; Rute Cepat Aset Desain Sebelum Hands-On",
            route_steps=[
                ("#1A73E8", "1. Pilih Font (#2):", "Catat 1 pasangan font (mis. Poppins + Inter) untuk dimasukkan ke bagian [DESIGN]."),
                ("#137333", "2. Siapkan Gambar (#5):", "Pakai foto aslimu sendiri, atau ambil ilustrasi proyek bebas royalti di Unsplash."),
                ("#B06000", "3. Cek Mobile (#6):", "Biasakan tekan F12 &rarr; Device Mode setiap selesai 1 putaran revisi!"),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Daftar tools desain gratis terverifikasi dari PLAN.md.",
            data_title="Referensi &amp; Tools Gratis (1/2)",
        )
    )

    slides.append(
        make_references_slide(
            kicker="REFERENSI &amp; TOOLS GRATIS &middot; BAGIAN 2/2 (AI AGENT &amp; DEPLOY)",
            title_html='Platform AI Coding &amp; <span class="hl-green">Hosting Gratis</span>',
            cards=[
                {
                    "num": "7", "title": "Vercel — Deploy Website Statis Gratis",
                    "url": "https://vercel.com/docs/deployments/overview",
                    "tag": "Hosting Utama ★", "tag_cls": "must", "featured": True,
                    "desc": "Deploy dari GitHub dalam ~30 detik dengan HTTPS otomatis &amp; update instan tiap revisi.",
                    "ctx": "Bab 4 &amp; L5", "accent": "acc-green",
                },
                {
                    "num": "8", "title": "GitHub Pages — Quickstart",
                    "url": "https://docs.github.com/en/pages/quickstart",
                    "tag": "Alternatif Gratis", "tag_cls": "code",
                    "desc": "Alternatif hosting gratis permanen beralamat username.github.io langsung dari repositori GitHub.",
                    "ctx": "Bab 4 &amp; L5", "accent": "acc-blue",
                },
                {
                    "num": "9", "title": "Cursor — AI Code Editor",
                    "url": "https://cursor.com/",
                    "tag": "AI Coding Agent", "tag_cls": "code",
                    "desc": "Editor kode berbasis AI yang bisa membuat &amp; merevisi file HTML/CSS/JS langsung di folder lokal.",
                    "ctx": "Bab 2 &amp; L2", "accent": "acc-blue",
                },
                {
                    "num": "10", "title": "Google AI Studio / Gemini",
                    "url": "https://aistudio.google.com/",
                    "tag": "AI Assistant", "tag_cls": "doc",
                    "desc": "Membantu memoles copywriting bio &amp; menyusun deskripsi proyek format P-A-R.",
                    "ctx": "Bab 1 &amp; L1", "accent": "acc-yellow",
                },
                {
                    "num": "11", "title": "Anthropic — Prompt Engineering Overview",
                    "url": "https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview",
                    "tag": "Teknik Prompt", "tag_cls": "doc",
                    "desc": "Praktik terbaik menyusun instruksi terstruktur &amp; iterasi presisi untuk model AI.",
                    "ctx": "Bab 2 (S14)", "accent": "acc-red",
                },
                {
                    "num": "12", "title": "Google PageSpeed Insights",
                    "url": "https://pagespeed.web.dev/",
                    "tag": "Uji Performa", "tag_cls": "code",
                    "desc": "Masukkan URL portfoliomu yang sudah live untuk cek kecepatan muat &amp; skor SEO/Aksesibilitas!",
                    "ctx": "Hands-On L6", "accent": "acc-green",
                },
            ],
            route_title="&#128640; Rute Deploy &amp; Audit Publik",
            route_steps=[
                ("#137333", "1. Generate (#9/#10):", "Bangun folder portfolio-ku/ di AI Coding Agent pilihanmu."),
                ("#1A73E8", "2. Publish (#7/#8):", "Deploy gratis ke Vercel atau GitHub Pages sampai muncul URL https://."),
                ("#B06000", "3. Audit Skor (#12):", "Uji link live-mu di PageSpeed Insights untuk memastikan web kencang di HP!"),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Daftar platform AI & hosting gratis terverifikasi dari PLAN.md.",
            data_title="Referensi &amp; Tools Gratis (2/2)",
        )
    )

    # =========================================================================
    # S40 · COVER HANDS-ON LIVE (1.0m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="HANDS-ON LIVE PRAKTIK &middot; 75 MENIT MENUJU WEB LIVE (+ PENUTUP)",
            title="Saatnya Bangun Portfoliomu!",
            description="Ikuti 6 langkah mikro berurutan (72 menit praktik + 3 menit penutup) memakai Prompt Playbook &amp; AI Coding Agent — target akhir: 1 URL HTTPS aktif!",
            chips=[
                ("L1", "Isi Brief Diri (9m)", "6 baris konten asli + siapkan 1 foto"),
                ("L2", "Generate v1 (15m)", "Tempel Prompt Master R-C-S-D-C"),
                ("L3", "Poles Visual (14m)", "Foto rapi, warna tajam, 3 proyek P-A-R"),
                ("L4", "Cek HP &amp; JS (12m)", "DevTools 375px + Dark Mode / Copy Email"),
                ("L5", "Deploy Gratis (14m)", "Upload ke Vercel / GitHub Pages (HTTPS)"),
                ("L6", "Audit &amp; Share (7m)", "Checklist 10 Poin &rarr; pasang di LinkedIn!"),
            ],
            grid_3x2=True,
            env_strip="&#128214; Prompt_Playbook_Portfolio_AI.pdf &nbsp;|&nbsp; &#128193; portfolio-ku/ &nbsp;|&nbsp; &#9989; Target: Link HTTPS Live!",
            footer_label=footer,
            data_title="Cover — Hands-On Live 6 Langkah",
            notes="Alokasi waktu: 1.0 menit. Minta peserta membuka folder baru bernama portfolio-ku/ di AI Coding Agent (Antigravity / Cursor / VS Code) dan membuka Prompt_Playbook_Portfolio_AI.pdf.",
        )
    )

    # =========================================================================
    # S41–S46 · HANDS-ON LANGKAH 1–6 (56.0m)
    # =========================================================================
    step_labels = ["L1 Brief", "L2 Gen v1", "L3 Polish", "L4 HP+JS", "L5 Deploy", "L6 Audit"]
    pb_name = "Prompt_Playbook_Portfolio_AI.pdf"

    ho_steps = [
        {
            "num": 1, "stage": "Langkah 1", "mins": 9.0, "color": "blue",
            "title": "Susun Brief Diri &amp; Bahan Asli",
            "goal": "Mengisi 6 baris bahan asli agar AI tidak mengarang teks palsu (<em>Content First</em>).",
            "bullets": (
                '<li><span class="ho-sub-tag">Siapkan</span><span>Buat folder baru <code>portfolio-ku/</code> &amp; subfolder <code>assets/</code>, lalu masukkan 1 foto profil (<code>foto.jpg</code>).</span></li>'
                '<li><span class="ho-sub-tag">Isi Brief</span><span>Tulis nama, peran spesifik, 1 kalimat nilai jual, 5 skill, &amp; kontak profesional (email + LinkedIn).</span></li>'
                '<li><span class="ho-sub-tag">3 Proyek</span><span>Ringkas 2–3 proyek kuliah/organisasi/pribadi memakai format <code>Masalah &rarr; Aksi &rarr; Hasil</code>.</span></li>'
            ),
            "theory": "Sesuai Bab 1 (Slide 08–10): Aturan 6 Detik &amp; Rumus P-A-R",
            "check": "Folder <code>portfolio-ku/assets/foto.jpg</code> siap &middot; Brief 6 baris terisi data 100% asli.",
            "callout": "<strong>Tips Cepat:</strong> Buntu merangkai kalimat bio? Minta AI bantu memoles kalimatmu dari poin-poin kasarmu!",
            "code": (
                "# Contoh Brief 6 Baris (Salin & ganti dengan datamu):\n"
                "Nama   : Nadia Putri | Peran: Junior Data & UI Enthusiast\n"
                "Bio    : Mengubah data mentah jadi dashboard keputusan yang jelas.\n"
                "Proyek1: Dashboard UMKM | Manual 5 jam -> Pivot otomatis -> 30 mnt\n"
                "Skills : Excel, Figma, Python, Canva, Presentasi\n"
                "Kontak : nadia.putri@email.com | linkedin.com/in/nadiaputri"
            ),
            "img": "assets/P01/ho_step1_brief.png",
            "cap": "Target Langkah 1: 6 blok bahan asli siap dimasukkan ke Prompt Master R-C-S-D-C.",
        },
        {
            "num": 2, "stage": "Langkah 2", "mins": 15.0, "color": "red",
            "title": "Generate Portfolio v1 dengan R-C-S-D-C",
            "goal": "Menyuruh AI Coding Agent membuat <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> versi pertama.",
            "bullets": (
                '<li><span class="ho-sub-tag red">Salin</span><span>Ambil <strong>Prompt Master R-C-S-D-C</strong> dari Playbook (atau Slide 16 Prompt Builder), lalu tempel Brief 6 Barismu.</span></li>'
                '<li><span class="ho-sub-tag red">Jalankan</span><span>Kirim prompt ke AI Coding Agent di folder <code>portfolio-ku/</code> hingga ke-3 file selesai dibuat.</span></li>'
                '<li><span class="ho-sub-tag red">Buka Web</span><span>Klik ganda <code>index.html</code> (atau klik Live Preview) untuk melihat website pertamamu menyala!</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 14–17): Formula R-C-S-D-C &amp; Struktur Folder",
            "check": "File <code>index.html</code>, <code>style.css</code>, <code>script.js</code> terbentuk &middot; Halaman terbuka normal di browser.",
            "callout": "<strong>Momen Aha:</strong> Dalam kurang dari 2 menit, kerangka lengkap 6 seksi portfolio aslimu sudah berdiri!",
            "code": (
                "[ROLE] Senior UI/UX Designer & Frontend Developer\n"
                "[CONTEXT] Tempel Brief 6 Baris dari Langkah 1...\n"
                "[STRUCTURE] Navbar, Hero+CTA, About, Skills, 3 Proyek P-A-R, Kontak\n"
                "[DESIGN] Clean Light #FFFFFF, aksen #1A73E8, font Poppins & Inter\n"
                "[CONSTRAINTS] HTML/CSS/JS murni, responsif 375px, 0 Lorem Ipsum"
            ),
            "img": "assets/P01/ho_step2_generate.png",
            "cap": "Target Langkah 2: AI Agent membuat struktur folder rapi & halaman versi 1 terbuka di browser.",
        },
        {
            "num": 3, "stage": "Langkah 3", "mins": 14.0, "color": "yellow",
            "title": "Poles Visual, Foto &amp; 3 Kartu Proyek",
            "goal": "Melakukan 2–3 putaran revisi presisi (<em>1 Prompt = 1 Fokus</em>) agar tampilan bersih &amp; asli.",
            "bullets": (
                '<li><span class="ho-sub-tag yellow">Cek Foto</span><span>Pastikan foto profil di <code>assets/foto.jpg</code> tampil tajam &amp; proporsional (<code>object-fit: cover</code>).</span></li>'
                '<li><span class="ho-sub-tag yellow">Hapus Dummy</span><span>Periksa dari atas ke bawah: pastikan <strong>nol</strong> teks <em>Lorem Ipsum</em> atau angka fiktif tersisa.</span></li>'
                '<li><span class="ho-sub-tag yellow">Revisi 1-1</span><span>Minta AI merapikan jarak kartu, kontras teks, atau warna aksen sesuai seleramu (kunci bagian yang sudah bagus!).</span></li>'
            ),
            "theory": "Sesuai Bab 3 (Slide 20–21 &amp; 23): Iterasi 1 Fokus &amp; 5 Micro-Polish",
            "check": "Foto asli muncul rapi &middot; Seluruh 3 proyek memakai format P-A-R &middot; Kontras teks mudah dibaca.",
            "callout": "<strong>Ingat:</strong> Kirim <em>screenshot</em> ke AI jika ada elemen yang posisinya kurang pas — jauh lebih cepat daripada menjelaskan panjang lebar!",
            "code": (
                "# Contoh Prompt Iterasi Presisi (1 Prompt = 1 Fokus):\n"
                "Perbaiki bagian foto profil di Hero agar memakai 'assets/foto.jpg',\n"
                "ukuran 220x220px bulat dengan object-fit: cover & object-position: top.\n"
                "Perlega jarak antar kartu proyek jadi 24px.\n"
                "Jangan ubah warna utama dan teks proyek yang sudah ada."
            ),
            "img": "assets/P01/ho_step3_polish.png",
            "cap": "Target Langkah 3: Transformasi dari versi mentah menjadi tampilan lega, tajam, & bebas teks palsu.",
        },
        {
            "num": 4, "stage": "Langkah 4", "mins": 12.0, "color": "green",
            "title": "Uji Responsif HP &amp; Tambah 1 Fitur JS",
            "goal": "Memastikan 0 scroll samping di layar HP <code>375px</code> + menambahkan 1 sentuhan interaktif JavaScript.",
            "bullets": (
                '<li><span class="ho-sub-tag green">Uji F12</span><span>Tekan <code>F12</code> &rarr; klik ikon HP/Tablet &rarr; pilih <code>375px</code>. Cek apakah ada teks nabrak atau geser ke samping.</span></li>'
                '<li><span class="ho-sub-tag green">Perbaiki</span><span>Jika masih mepet, salin <strong>Prompt Perbaikan HP</strong> dari Playbook (halaman 2) dan refresh browser!</span></li>'
                '<li><span class="ho-sub-tag green">Fitur JS</span><span>Pilih 1 bonus interaktif: <strong>Tombol Salin Email</strong> (<em>&ldquo;Email Disalin!&rdquo;</em>) atau <strong>Dark Mode Switcher</strong>.</span></li>'
            ),
            "theory": "Sesuai Bab 3 (Slide 21–22): Lab Debugging &amp; Responsive Design",
            "check": "Mode HP 375px tampil 1 kolom rapi (0 scroll samping) &middot; 1 fitur JavaScript berjalan saat diklik.",
            "callout": "<strong>Nilai Plus Instan:</strong> Tombol <em>Salin Email</em> atau <em>Dark Mode</em> langsung membuat portfoliomu terasa hidup saat dibuka HR!",
            "code": (
                "# Prompt Tambah Fitur Interaktif + Kunci Mobile:\n"
                "1) Pastikan pada lebar <= 768px semua grid menjadi 1 kolom (0 overflow).\n"
                "2) Tambahkan tombol 'Salin Email' di seksi Kontak yang menyalin email\n"
                "   ke clipboard lalu mengubah teks tombol jadi 'Email Disalin!' (2 dtk)."
            ),
            "img": "assets/P01/ho_step4_responsive.png",
            "cap": "Target Langkah 4: Tampilan rapi di Desktop (3 kolom) sekaligus mulus di HP 375px (1 kolom).",
        },
        {
            "num": 5, "stage": "Langkah 5", "mins": 14.0, "color": "blue",
            "title": "Deploy Gratis ke Internet (HTTPS Live!)",
            "goal": "Mempublikasikan folder <code>portfolio-ku/</code> ke <strong>Vercel</strong> atau <strong>GitHub Pages</strong> secara gratis.",
            "bullets": (
                '<li><span class="ho-sub-tag">Cek File</span><span>Pastikan halaman utama tepat bernama <code>index.html</code> dan seluruh nama file gambar huruf kecil sama persis.</span></li>'
                '<li><span class="ho-sub-tag">Upload</span><span>Buat repo publik baru di <code>github.com</code> (mis. <code>portfolio</code>) &rarr; klik <em>Upload files</em> &rarr; Commit!</span></li>'
                '<li><span class="ho-sub-tag">Publish</span><span>Masuk <code>vercel.com</code> (Login with GitHub) &rarr; <em>Import Project</em> &rarr; <strong>Deploy</strong> (atau aktifkan GitHub Pages di Settings)!</span></li>'
            ),
            "theory": "Sesuai Bab 4 (Slide 27–28): Hosting, Domain, HTTPS &amp; Jebakan Nama File",
            "check": "Muncul URL publik <code>https://...vercel.app</code> (atau <code>github.io</code>) &middot; Terbuka lancar di tab Incognito!",
            "callout": "<strong>Selamat!</strong> Begitu link <code>https://</code> menyala, website portfoliomu resmi online 24 jam ke seluruh dunia secara gratis!",
            "code": (
                "# Checklist 30 Detik Sebelum Klik Deploy:\n"
                "[v] File utama di root folder bernama: index.html\n"
                "[v] Semua gambar di folder assets/ memakai path relatif\n"
                "[v] Nama file di HTML persis huruf besar-kecilnya (assets/foto.jpg)\n"
                "--> Import repo GitHub ke vercel.com -> Klik Deploy -> LIVE!"
            ),
            "img": "assets/P01/ho_step5_deploy.png",
            "cap": "Target Langkah 5: Folder lokal berubah menjadi URL publik HTTPS yang aktif 24 jam.",
        },
        {
            "num": 6, "stage": "Langkah 6", "mins": 7.0, "color": "green",
            "title": "Audit Checklist 10 Poin &amp; Share Link!",
            "goal": "Membuka link live langsung di HP sendiri, menyelesaikan audit 10 poin, lalu siap pasang di CV &amp; LinkedIn.",
            "bullets": (
                '<li><span class="ho-sub-tag green">Buka di HP</span><span>Kirim URL <code>https://</code> ke WhatsApp dirimu sendiri &rarr; buka di browser HP &rarr; cek preview judul &amp; semua gambar.</span></li>'
                '<li><span class="ho-sub-tag green">Audit 10</span><span>Centang seluruh 10 poin pada <code>Checklist_Portfolio_10_Poin.md</code> (perbaiki jika masih ada 1 link/typo).</span></li>'
                '<li><span class="ho-sub-tag green">Showcase</span><span>Bagikan link portfoliomu di chat kelas &amp; pasang di bagian <em>Website</em> profil LinkedIn / CV!</span></li>'
            ),
            "theory": "Sesuai Bab 4 (Slide 29): Quality Control 10 Poin &amp; Keamanan Privasi",
            "check": "10/10 poin checklist tercentang &middot; Link live terbuka mulus di HP &middot; Siap dipakai melamar kerja/magang!",
            "callout": "<strong>Bonus Setelah Kelas:</strong> Coba cek link live-mu di <code>pagespeed.web.dev</code> untuk melihat skor performa &amp; SEO!",
            "code": (
                "# Prompt Bonus SEO & Preview Cantik saat Dikirim ke WA/LinkedIn:\n"
                "Tambahkan <title>Nama Kamu - Portfolio</title>, meta description,\n"
                "favicon SVG sederhana, dan tag Open Graph (og:title, og:description)\n"
                "di dalam <head> index.html agar preview link rapi saat dibagikan!"
            ),
            "img": "assets/P01/ho_step6_checklist.png",
            "cap": "Target Langkah 6: Seluruh 10 poin audit lolos — portfolio resmi siap dipajang di CV & LinkedIn!",
        },
    ]

    for st in ho_steps:
        slides.append(
            make_handson_step_slide(
                step_num=st["num"], step_labels=step_labels, stage_badge=st["stage"],
                title=st["title"], kicker=f"HANDS-ON LANGKAH {st['num']}/6 &middot; LIVE PRAKTIK",
                notebook_name=pb_name, goal_html=st["goal"], bullets_html=st["bullets"],
                code_snippet=st["code"], callout_html=st["callout"], color=st["color"],
                footer_label=footer,
                notes=f"Alokasi waktu: {st['mins']} menit. Pandu peserta menjalankan Hands-On {st['stage']} ({st['title']}), bantu troubleshoot cepat jika ada kendala path gambar atau responsif.",
                theory_ref=st["theory"], output_img=st["img"], output_caption=st["cap"],
                checklist_html=st["check"], session_badge="PLAYBOOK",
                output_badge="● TARGET VISUAL LANGKAH INI",
                output_sub="Contoh hasil akhir langkah",
                code_hint="Salin ke AI Agent",
                highlight_code=False,
            )
        )

    # =========================================================================
    # S47 · 3 POIN UTAMA HARI INI (WHITE GOOGLE I/O · 2.0m)
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P01",
            kicker="RANGKUMAN WORKSHOP &middot; BUILDING WEBSITE PORTFOLIO WITH AI",
            title_html='3 Poin Utama <span class="hl-green">Hari Ini</span>',
            pillars=[
                {
                    "bar": "blue", "pill_cls": "blue", "badge": "BAB 1 · FONDASI",
                    "title": "Content First &amp; 3 Lapisan Web",
                    "bullets": [
                        "<strong>HTML</strong> (isi), <strong>CSS</strong> (desain), <strong>JS</strong> (interaksi) cukup dipahami perannya.",
                        "Menangkan <strong>6 detik pertama</strong> dengan nama, peran jelas, nilai jual &amp; CTA.",
                        "Tulis karya nyata memakai rumus <strong>Problem &rarr; Action &rarr; Result</strong>.",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8;">Brief 6 Baris &rarr; 6 Seksi Portfolio &rarr; Format P-A-R</span>',
                    "foot_cls": "blue",
                    "foot_html": "<strong>Kunci:</strong> Kamu adalah <em>Creative Director</em>; AI adalah eksekutor kode.",
                },
                {
                    "bar": "red", "pill_cls": "red", "badge": "BAB 2–3 · PROMPT &amp; ITERASI",
                    "title": "R-C-S-D-C + Revisi 1 Fokus",
                    "bullets": [
                        "Gunakan <strong>Role, Context, Structure, Design, Constraints</strong> agar bebas hasil generik.",
                        "Revisi bertahap <strong>1 Prompt = 1 Fokus</strong> sambil melampirkan screenshot.",
                        "Selalu uji mode HP <strong>375px</strong> (<code>F12</code>) &amp; jaga privasi data pribadi.",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#C5221F;">R-C-S-D-C &rarr; Gen v1 &rarr; Polish &rarr; Cek HP 375px</span>',
                    "foot_cls": "yellow",
                    "foot_html": "<strong>Kunci:</strong> Jangan ulang dari nol — poles bagian spesifik &amp; kunci yang bagus!",
                },
                {
                    "bar": "green", "pill_cls": "green", "badge": "BAB 4 · PUBLISH LIVE",
                    "title": "Gratis Online HTTPS 24 Jam",
                    "bullets": [
                        "Nama file wajib <code>index.html</code> + path relatif huruf kecil (<code>assets/foto.jpg</code>).",
                        "Deploy gratis ke <strong>Vercel</strong> atau <strong>GitHub Pages</strong> dalam hitungan detik.",
                        "Audit dengan <strong>Checklist 10 Poin</strong> sebelum pasang di CV &amp; LinkedIn!",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#137333;">index.html + assets/ &rarr; Vercel / Pages &rarr; HTTPS!</span>',
                    "foot_cls": "green",
                    "foot_html": "<strong>Bekal Pulang:</strong> <code>Prompt_Playbook_Portfolio_AI.pdf</code> &amp; Link Live!",
                },
            ],
            banner_left_html="<strong>Rujukan Cepat:</strong> Kamus 16 Istilah (<strong>Slide 37</strong>) &middot; 12 Tools Gratis (<strong>Slide 38–39</strong>) &middot; <code>Prompt_Playbook_Portfolio_AI.pdf</code>.",
            banner_quote="&ldquo;Portfoliomu yang live hari ini lebih berharga daripada ide sempurna yang tak pernah rilis.&rdquo;",
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Rangkum 3 pilar utama workshop dan pastikan peserta sudah menyimpan Prompt Playbook PDF serta link live masing-masing.",
        )
    )

    # =========================================================================
    # S48 · CLOSING & KEY QUOTE (WHITE GOOGLE I/O · 1.0m)
    # =========================================================================
    slides.append(
        make_closing_slide(
            session_id="HALOTECH",
            status_badge="&#10003; Portfolio Resmi Live!",
            headline_html='AI menulis kodenya dalam detik &mdash; tetapi <span class="hl-green">cerita asli, rasa desain, dan keberanianmu mempublikasikan karya</span> yang membuatnya berharga.',
            subtext_html='Terima kasih sudah mengikuti workshop <strong style="color:#202124;">Building Website Portfolio with AI</strong>! Terus perbarui proyek terbarumu di link <code>https://</code> tersebut setiap kali kamu menyelesaikan karya baru.',
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Berikan apresiasi kepada peserta yang berhasil mempublikasikan portfolionya hari ini dan tutup workshop dengan sesi foto / share link bersama.",
        )
    )

    return slides
