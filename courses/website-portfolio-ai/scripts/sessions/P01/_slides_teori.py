"""Slides 01-30 for Building Website Portfolio with AI: Pembuka + Bab 1-4 (with 8 interactive simulators)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import make_agenda_goals_slide, make_divider_slide, make_qa_slide  # noqa: E402


def build_teori_slides(footer: str) -> list[str]:
    slides: list[str] = []

    # =========================================================================
    # S01 · COVER (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Cover — Building Website Portfolio with AI" data-notes="Alokasi waktu: 1.0 menit. Sambut peserta workshop Building Website Portfolio with AI. Sampaikan target konkret: 120 menit dari nol coding hingga website portfolio pribadi live HTTPS gratis di internet.">
      <svg viewBox="0 0 960 540" style="position:absolute; inset:0; width:100%; height:100%; pointer-events:none; z-index:0;">
        <circle cx="892" cy="74" r="24" fill="#E6F4EA" stroke="#34A853" stroke-width="2" opacity="0.82"/>
        <circle cx="58" cy="462" r="15" fill="#E8F0FE" stroke="#4285F4" stroke-width="2" opacity="0.8"/>
        <polygon points="894,442 908,468 880,468" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2" opacity="0.84"/>
        <rect x="74" y="54" width="16" height="16" rx="5" transform="rotate(16 82 62)" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.8" opacity="0.72"/>
      </svg>
      <div style="position:relative; z-index:1; display:grid; grid-template-columns:1.15fr 0.85fr; gap:24px; align-items:center; flex:1; min-height:0;">
        <div style="display:flex; flex-direction:column; gap:13px;">
          <div style="display:inline-flex; align-items:center; gap:8px; background:#E6F4EA; border:1px solid #A8DAB5; color:#137333; font-family:var(--font-title); font-size:11px; font-weight:700; letter-spacing:0.8px; padding:5px 12px; border-radius:999px; width:fit-content;">
            <span>HALOTECH WORKSHOP &middot; WEB &amp; AI TRACK &middot; 120 MENIT</span>
          </div>
          <h1 style="font-size:clamp(28px,3.1vw,38px); line-height:1.15; letter-spacing:-0.6px; margin:0; color:#202124;">
            <span style="background:linear-gradient(90deg,#1A73E8 0%,#34A853 55%,#B06000 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">Building Website Portfolio</span><br/>with AI (Zero Coding to Live!)
          </h1>
          <div style="height:4px; width:190px; border-radius:999px; background:linear-gradient(90deg,#4285F4 0%,#EA4335 35%,#FBBC04 70%,#34A853 100%);"></div>
          <p style="font-size:14.2px; color:#3C4043; line-height:1.52; margin:0; max-width:540px;">
            Panduan praktis bagi pemula &amp; non-IT membangun <strong>website portfolio profesional</strong> memakai <strong>AI Coding Agent</strong> (Antigravity / Cursor / Gemini / Claude) hingga <strong>publish gratis HTTPS</strong> di Vercel atau GitHub Pages!
          </p>
          <div style="display:flex; align-items:center; gap:10px; margin-top:4px; flex-wrap:wrap;">
            <div style="display:inline-flex; align-items:center; gap:9px; background:#F8F9FA; border:1.4px solid #DADCE0; border-radius:999px; padding:5px 14px 5px 6px;">
              <span style="width:26px; height:26px; border-radius:50%; background:#137333; color:#FFF; font-family:var(--font-title); font-size:11px; font-weight:700; display:grid; place-items:center;">MH</span>
              <span style="font-size:12px; font-weight:600; color:#202124;">Presented by <strong>Muhammad Haerul</strong></span>
            </div>
            <span class="pill blue" style="font-size:10.5px;">8 Simulator Interaktif</span>
            <span class="pill green" style="font-size:10.5px;">+ Prompt Playbook PDF</span>
          </div>
        </div>

        <div class="card surface" style="padding:13px; gap:8px; border-top:5px solid #34A853;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124;">Standar Referensi Portfolio Live</span>
            <span class="pill green" style="font-size:9.5px; padding:2px 8px;">Benchmark Resmi</span>
          </div>
          <div style="background:#FFF; border:1.5px solid #DADCE0; border-radius:11px; overflow:hidden;">
            <div style="background:#F1F3F4; padding:4.5px 10px; display:flex; align-items:center; gap:5px; border-bottom:1px solid #E0E3E7;">
              <span style="width:8px; height:8px; border-radius:50%; background:#EA4335;"></span>
              <span style="width:8px; height:8px; border-radius:50%; background:#FBBC04;"></span>
              <span style="width:8px; height:8px; border-radius:50%; background:#34A853;"></span>
              <span style="font-family:var(--font-code); font-size:9.5px; color:#137333; margin-left:6px; font-weight:700;">&#128274; https://www.muhammadhaerul.tech</span>
            </div>
            <img src="assets/P01/ref_haerul_hero.png" alt="Referensi Portfolio Live muhammadhaerul.tech" style="width:100%; height:205px; object-fit:cover; object-position:top center; display:block;" />
          </div>
          <div style="font-family:var(--font-code); font-size:9.5px; color:#202124; background:#FFF; border:1px solid #E0E3E7; border-radius:8px; padding:6px 9px; text-align:center;">
            Clean Light <code>#F8F9FA</code> &middot; Hero 6 Detik &middot; Filter Skills &middot; <strong style="color:#137333;">Live HTTPS!</strong>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S02 · AGENDA & LEARNING GOALS (2.0m)
    # =========================================================================
    slides.append(
        make_agenda_goals_slide(
            footer_label=footer,
            notes="Alokasi waktu: 1.5 menit. Paparkan peta 120 menit (1 pertemuan tunggal): 45 menit pertama materi visual + simulator + kuis cepat; 75 menit kedua full praktik Hands-On live membangun & mempublikasikan website portfolio masing-masing.",
            steps=[
                ("0", "blue", "Pembuka & Mindset AI", "4.5m", "Peran baru: dari pengetik kode menjadi Creative Director untuk AI."),
                ("1", "blue", "Bab 1: Fondasi Web & 6 Seksi Portfolio", "9.0m", "HTML/CSS/JS tanpa coding, bedah muhammadhaerul.tech, & rumus P-A-R."),
                ("2", "red", "Bab 2: Formula Prompt R-C-S-D-C", "9.5m", "Prompt Lab + Prompt Builder Clean Pro siap salin ke AI Coding Agent."),
                ("3", "green", "Bab 3: Iterasi, Responsif & Debugging", "9.5m", "Memperbaiki bug tampilan HP tanpa coding + etika privasi konten."),
                ("4", "yellow", "Bab 4: Publish Gratis + Kuis Cepat", "12.5m", "Deploy HTTPS Vercel/GitHub Pages, Ultimate Studio, Kuis & Kamus."),
                ("5", "green", "Hands-On Live 6 Langkah & Penutup", "75.0m", "72m praktik bangun & deploy portfoliomu sendiri + 3m penutup!"),
            ],
            goals=[
                ("Anatomi Website & Portfolio", "Memahami peran HTML/CSS/JS dan 6 seksi pemikat HR/klien tanpa hafal sintaks."),
                ("Prompting R-C-S-D-C & Iterasi", "Mengarahkan AI Coding Agent menghasilkan desain modern, bersih, dan responsif HP."),
                ("Publish Gratis ke Internet", "Men-deploy website ke URL HTTPS publik dan mengauditnya dengan Checklist 10 Poin."),
            ],
            rhythm_callout="<strong>Ritme 1 Pertemuan (120 Menit):</strong> <strong>45 menit</strong> materi visual + simulator + kuis &rarr; <strong>75 menit</strong> praktik Hands-On live sampai pulang bawa <strong>link portfolio aktif</strong>!",
        )
    )

    # =========================================================================
    # S03 · KENAPA WEBSITE PORTFOLIO & PERAN BARU DENGAN AI (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Pembuka — Kenapa Portfolio Website &amp; Peran Baru dengan AI" data-notes="Alokasi waktu: 1.5 menit. Bandingkan CV PDF statis vs Website Portfolio interaktif, lalu luruskan mindset: dengan AI kita bukan lagi pengetik kode, melainkan Creative Director / Product Manager.">
      <div class="kicker">PEMBUKA &middot; MINDSET BARU ERA AI</div>
      <h2>Kamu Bukan Pengetik Kode &mdash; Kamu <span class="hl-green">Creative Director</span></h2>
      <p class="subtitle">Dulu membuat website butuh berbulan-bulan belajar coding. Kini AI menulis kodenya; tugas kita adalah memberi <strong>arah, isi asli, dan standar kualitas</strong>.</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card surface">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">CV PDF SAJA (STATIS)</span>
          <div class="card-title" style="font-size:15px;">Terbatas 1 Halaman Kertas</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li>Hanya daftar teks &mdash; perekrut sulit melihat bukti nyata hasil kerjamu.</li>
              <li>Sulit dibagikan cepat di bio LinkedIn, Instagram, atau WhatsApp.</li>
            </ul>
          </div>
        </div>
        <div class="card tint-blue">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">WEBSITE PORTFOLIO LIVE</span>
          <div class="card-title" style="font-size:15px;">Etalase Karya 24 Jam Nonstop</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li>Satu link <code>https://</code> menampilkan profil, foto proyek, demo klik-langsung, &amp; tombol kontak.</li>
              <li>Langsung menunjukkan inisiatif &amp; melek teknologi di mata HR/klien!</li>
            </ul>
          </div>
        </div>
        <div class="card tint-green">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">CARA KERJA BERSAMA AI</span>
          <div class="card-title" style="font-size:15px;">Manusia Memimpin, AI Mengeksekusi</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li><strong>Tugas Kamu:</strong> Menyiapkan cerita asli, memilih gaya, mengecek hasil di HP, &amp; revisi.</li>
              <li><strong>Tugas AI Agent:</strong> Menulis <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> dalam hitungan detik.</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="callout" style="margin-top:12px;">
        <strong>Kabar Baik untuk Non-IT:</strong> Kamu tidak perlu menghafal satu baris kode pun hari ini &mdash; cukup pahami <em>apa yang harus diminta</em> dan <em>bagaimana mengecek hasilnya</em>.
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S04 · TANYA-JAWAB #1 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa1",
            qa_num=1,
            kicker="PEMBUKA &middot; TANYA-JAWAB #1",
            title_html='Pemantik: Apa yang Wajib Disiapkan <span class="hl-blue">Pertama Kali</span>?',
            question_html="Sebelum membuka AI Coding Agent dan mengetik prompt pertama untuk website portfoliomu, apa hal PALING penting yang wajib disiapkan lebih dulu?",
            choices=[
                "A. Efek animasi 3D dan musik latar otomatis agar terlihat keren",
                "B. Brief konten asli (nama, peran, 2–3 proyek nyata, skill, &amp; kontak)",
                "C. Membeli domain .com berbayar sebelum website-nya jadi",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B (Content First!).</strong> AI tidak tahu siapa dirimu dan proyek apa yang pernah kamu kerjakan. Tanpa bahan asli, AI hanya mengisi halaman dengan teks palsu (<em>Lorem Ipsum</em>) dan proyek karangan. Domain gratis Vercel/GitHub Pages sudah sangat cukup untuk mulai!",
            vis_q_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124; margin-bottom:10px;">Langkah #0 Sebelum Prompting</div>
              <div style="display:flex; flex-direction:column; gap:8px;">
                <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;"><strong>Tanpa Bahan Asli:</strong> AI mengarang nama &amp; proyek fiktif!</div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;"><strong>Pertanyaan:</strong> Mana prioritas utama kita di 10 menit pertama?</div>
              </div>
            """,
            vis_a_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Prinsip Content First!</div>
              <div style="display:flex; flex-direction:column; gap:7px; text-align:left; font-size:12px;">
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;"><strong>1. Bahan Asli:</strong> Nama, peran, bio singkat, 3 proyek nyata, foto &amp; link kontak.</div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;"><strong>2. Desain &amp; Kode:</strong> AI mengubah bahanmu menjadi tampilan bersih dalam hitungan detik.</div>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 0.5 menit. Minta peserta memilih A/B/C. Tekankan prinsip Content First — kesalahan paling sering pemula adalah langsung minta desain tanpa membawa bahan isi.",
            bar_color="blue",
            data_title="Tanya-Jawab #1 — Prinsip Content First",
        )
    )

    # =========================================================================
    # S05 · DIVIDER BAB 1 (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-blue",
            kicker="BAB 1 &middot; FONDASI WEBSITE &amp; ANATOMI PORTFOLIO",
            title="Kenali 3 Lapisan Web &amp; 6 Seksi Portfolio",
            description="Memahami peran HTML, CSS, dan JavaScript tanpa perlu menghafal kode, plus membedah apa yang dicari perekrut dalam 6 detik pertama.",
            footer_label=footer,
            data_title="Bab 1 — Fondasi Website &amp; Anatomi Portfolio",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 1 (9.0 menit): bekal bahasa yang tepat supaya kita bisa memberi instruksi jitu kepada AI.",
        )
    )

    # =========================================================================
    # S06 · 3 BAHAN PEMBENTUK WEBSITE (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.1 3 Bahan Pembentuk Website (HTML, CSS, JS)" data-notes="Alokasi waktu: 1.5 menit. Jelaskan analogi rumah sederhana untuk HTML (kerangka & isi), CSS (cat, warna, tata letak), dan JavaScript (sakelar interaktif).">
      <div class="kicker">BAB 1 &middot; TAHAP 1.1 &middot; BAHASA DASAR WEB UNTUK NON-IT</div>
      <h2>Tiga Bahan Pembentuk Website: <span class="hl-blue">HTML</span>, <span class="hl-red">CSS</span>, &amp; <span class="hl-yellow">JavaScript</span></h2>
      <p class="subtitle">Kamu tidak harus menulis kodenya &mdash; cukup tahu tugas masing-masing agar tahu bagian mana yang harus diminta AI perbaiki!</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-blue">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">1. HTML (index.html)</span>
          <div class="card-title">Kerangka &amp; Isi Halaman</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li><strong>Analogi:</strong> Tembok, pintu, &amp; perabotan rumah.</li>
              <li>Menentukan <em>apa yang ada</em> di halaman: judul nama, paragraf bio, foto, tombol, dan link.</li>
              <li><strong>Kapan disebut ke AI:</strong> Saat ingin menambah/mengubah teks, seksi, atau tautan.</li>
            </ul>
          </div>
        </div>
        <div class="card tint-red">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">2. CSS (style.css)</span>
          <div class="card-title">Tampilan, Warna &amp; Tata Letak</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li><strong>Analogi:</strong> Cat dinding, pencahayaan, &amp; dekorasi ruangan.</li>
              <li>Mengatur <em>bagaimana bentuknya</em>: warna, jenis font, ukuran kartu, jarak, &amp; tampilan rapi di HP.</li>
              <li><strong>Kapan disebut ke AI:</strong> Saat warna kurang kontras, jarak sempit, atau layout HP berantakan.</li>
            </ul>
          </div>
        </div>
        <div class="card tint-yellow">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">3. JavaScript (script.js)</span>
          <div class="card-title">Interaksi &amp; Aksi Klik</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li><strong>Analogi:</strong> Sakelar lampu &amp; bel pintu yang merespons sentuhan.</li>
              <li>Mengatur <em>apa yang terjadi saat diklik</em>: ganti Dark Mode, tombol Salin Email, filter proyek, atau popup detail.</li>
              <li><strong>Kapan disebut ke AI:</strong> Saat ingin tombol bereaksi atau menampilkan pesan.</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="callout green" style="margin-top:12px;">
        <strong>Kenapa Cukup HTML/CSS/JS Murni?</strong> Ringan, bisa langsung dibuka dengan klik-ganda <code>index.html</code> di laptop mana saja, dan 100% gratis di-deploy ke Vercel maupun GitHub Pages!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S07 · SIM #1 SAKELAR LIVE HTML / CSS / JS (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-web-slide" data-title="1.2 Simulator #1 — Sakelar Live HTML / CSS / JS" data-notes="Alokasi waktu: 1.5 menit. Simulator #1: mainkan sakelar HTML, CSS, dan JS secara live pada kartu portfolio di kanan. Tunjukkan bedanya HTML polos (hitam putih mentah) -> +CSS (modern rapi) -> +JS (tombol Dark Mode & Salin Email aktif!).">
      <div class="kicker">BAB 1 &middot; TAHAP 1.2 &middot; SIMULATOR #1 INTERAKTIF</div>
      <h2>Lihat Sendiri Efek <span class="hl-blue">HTML</span> + <span class="hl-red">CSS</span> + <span class="hl-yellow">JavaScript</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="card surface sync-card" id="sc-w-html" onclick="setWebMode('html')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">1. HTML Saja (Kerangka Mentah)</div>
            <div style="font-size:11.4px; color:#3C4043;">Semua teks &amp; tombol ada, tetapi tampil hitam-putih polos tanpa warna dan tata letak.</div>
          </div>
          <div class="card surface sync-card" id="sc-w-css" onclick="setWebMode('css')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F;">2. HTML + CSS (Tampilan Modern)</div>
            <div style="font-size:11.4px; color:#3C4043;">Langsung berubah jadi kartu profesional dengan font Poppins, warna rapi, &amp; jarak lega!</div>
          </div>
          <div class="card surface sync-card" id="sc-w-js" onclick="setWebMode('js')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">3. HTML + CSS + JS (Hidup &amp; Interaktif!)</div>
            <div style="font-size:11.4px; color:#3C4043;">Coba klik tombol <strong>Dark Mode</strong> dan <strong>Salin Email</strong> di pratinjau kanan &mdash; sekarang bereaksi!</div>
          </div>
          <div class="sim-bar">
            <button type="button" class="btn-ui outline" id="wb-btn-html" onclick="setWebMode('html')" style="padding:5px 10px; font-size:11px;">HTML Saja</button>
            <button type="button" class="btn-ui outline" id="wb-btn-css" onclick="setWebMode('css')" style="padding:5px 10px; font-size:11px;">+ CSS</button>
            <button type="button" class="btn-ui green" id="wb-btn-js" onclick="setWebMode('js')" style="padding:5px 10px; font-size:11px;">+ JS Lengkap</button>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Pratinjau Live Kartu Portfolio</span>
            <span id="wb-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Aktif: HTML + CSS + JS</span>
          </div>
          <div id="wb-preview" style="flex:1; border:1.5px solid #DADCE0; border-radius:12px; padding:18px; background:#FFFFFF; transition:all 0.25s; display:flex; flex-direction:column; justify-content:center;"></div>
          <div id="wb-note" class="callout green" style="font-size:11.6px; padding:7px 11px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S08 · ATURAN 6 DETIK PEREKRUT (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.3 Aturan 6 Detik Perekrut (Above the Fold)" data-notes="Alokasi waktu: 1.5 menit. Jelaskan konsep Above the Fold (layar pertama sebelum scroll): perekrut/klien hanya memindai beberapa detik, jadi 4 elemen wajib langsung terlihat jelas.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.3 &middot; PSIKOLOGI PEMBACA PORTFOLIO</div>
      <h2>Aturan <span class="hl-blue">6 Detik Pertama</span> (<em>Above the Fold</em>)</h2>
      <p class="subtitle">Pengunjung memutuskan lanjut scroll atau menutup tab dalam beberapa detik pertama. Pastikan <strong>4 hal ini</strong> langsung terbaca di layar pertama!</p>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="card surface" style="padding:13px 16px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">Studi Kasus Nyata: Hero <code>muhammadhaerul.tech</code></span>
            <span class="pill green" style="font-size:9.5px; padding:2px 8px;">4/4 Kriteria Lolos</span>
          </div>
          <div style="border:1.5px solid #4285F4; border-radius:11px; overflow:hidden; background:#FFF;">
            <img src="assets/P01/ref_haerul_hero.png" alt="Contoh Hero Section muhammadhaerul.tech" style="width:100%; height:228px; object-fit:cover; object-position:top center; display:block;" />
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:7px; font-size:11.2px;">
            <div class="mini-box" style="padding:6px 9px; background:#E8F0FE; border-color:#C6DAFC;"><strong>1. Peran &amp; Nilai Jual:</strong> <em>AI Full-Stack Specialist</em> + 1 kalimat aksi konkret.</div>
            <div class="mini-box" style="padding:6px 9px; background:#E6F4EA; border-color:#A8DAB5;"><strong>2. CTA + Bukti Angka:</strong> <code>View my work</code>, ikon sosial, &amp; metrik nyata.</div>
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">CARA MENIRU POLA INI UNTUK PEMULA</span>
          <div style="display:flex; flex-direction:column; gap:8px; flex:1; justify-content:center;">
            <div class="mini-box"><strong>1. Peran Spesifik:</strong> Belum kerja? Tulis fokusmu (mis. <em>Mahasiswa Manajemen &amp; Data Enthusiast</em>).</div>
            <div class="mini-box"><strong>2. Headline Kuat:</strong> Hindari <em>&ldquo;Selamat datang di web saya&rdquo;</em> &mdash; langsung tulis apa yang kamu bangun/bantu!</div>
            <div class="mini-box"><strong>3. Bukti Ringkas:</strong> Cantumkan 3–4 angka jujur (mis. <code>3 Proyek</code>, <code>2 Organisasi</code>, <code>IPK / Sertifikat</code>).</div>
            <div class="mini-box"><strong>4. Satu CTA Utama:</strong> Tombol <code>Lihat Proyek</code> + ikon LinkedIn/Email 1-klik.</div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S09 · SIM #2 BEDAH 6 SEKSI PORTFOLIO IDEAL (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-sec-slide" data-title="1.4 Simulator #2 — Bedah 6 Seksi Portfolio Ideal" data-notes="Alokasi waktu: 2.0 menit. Simulator #2: klik tiap blok pada peta wireframe portfolio (1. Hero, 2. About, 3. Skills, 4. Projects, 5. Prestasi/Sertifikat, 6. Contact CTA) untuk melihat tips isi dan contoh konkretnya.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.4 &middot; SIMULATOR #2 INTERAKTIF</div>
      <h2>Bedah <span class="hl-blue">6 Seksi Wajib</span> dalam 1 Halaman Portfolio</h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div class="card surface" style="padding:11px 13px; gap:6px; justify-content:space-between;">
          <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#5F6368;">KLIK SEKSI DI WIREFRAME UNTUK MEMBEDAH:</div>
          <div style="display:flex; flex-direction:column; gap:6px; flex:1;" id="sec-wireframe">
            <button type="button" class="wf-btn active" id="wf-0" onclick="setSecIdx(0)"><span>1. Hero Section</span><span class="wf-tag">6 detik awal</span></button>
            <button type="button" class="wf-btn" id="wf-1" onclick="setSecIdx(1)"><span>2. Tentang Saya (About)</span><span class="wf-tag">Maks 3 kalimat</span></button>
            <button type="button" class="wf-btn" id="wf-2" onclick="setSecIdx(2)"><span>3. Keahlian (Skills)</span><span class="wf-tag">Badge rapi</span></button>
            <button type="button" class="wf-btn" id="wf-3" onclick="setSecIdx(3)"><span>4. Proyek Pilihan (Projects)</span><span class="wf-tag">Paling penting ★</span></button>
            <button type="button" class="wf-btn" id="wf-4" onclick="setSecIdx(4)"><span>5. Prestasi &amp; Sertifikat</span><span class="wf-tag">Bukti kredibel</span></button>
            <button type="button" class="wf-btn" id="wf-5" onclick="setSecIdx(5)"><span>6. Kontak &amp; CTA Penutup</span><span class="wf-tag">Aksi lanjut</span></button>
          </div>
          <div style="display:flex; gap:6px;">
            <button type="button" class="btn-ui green" id="sec-play-btn" onclick="toggleSecPlay()" style="padding:5px 10px; font-size:11px;">&#9654; Play Tur</button>
            <button type="button" class="btn-ui outline" onclick="stepSec()" style="padding:5px 10px; font-size:11px;">&#9197; +1 Seksi</button>
          </div>
        </div>
        <div class="card surface" style="padding:14px 18px; gap:11px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span id="sec-title" style="font-family:var(--font-title); font-size:17px; font-weight:700; color:#1A73E8;">1. Hero Section</span>
            <span id="sec-pill" class="pill blue" style="font-size:10px; padding:2px 9px;">Seksi 1 / 6</span>
          </div>
          <div id="sec-why" class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:12.6px;"></div>
          <div id="sec-do" class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:12.4px;"></div>
          <div id="sec-avoid" class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:12.4px;"></div>
          <div id="sec-example" class="callout" style="font-size:12px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S10 · RUMUS MENULIS PROYEK P-A-R (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.5 Menulis Kartu Proyek dengan Rumus P-A-R" data-notes="Alokasi waktu: 1.5 menit. Ajarkan rumus Problem -> Action -> Result agar proyek kuliah, organisasi, atau tugas pribadi terdengar bernilai di mata HR/klien.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.5 &middot; COPYWRITING PROYEK</div>
      <h2>Cara Menulis Proyek yang Menjual: Rumus <span class="hl-green">P &rarr; A &rarr; R</span></h2>
      <p class="subtitle">Jangan cuma menulis judul proyek! Gunakan 3 kalimat pendek: <strong>Problem</strong> (masalah), <strong>Action</strong> (tindakanmu), &amp; <strong>Result</strong> (hasil nyata).</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-red" style="padding:15px 18px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">&#10005; CONTOH LEMAH (TERLALU SINGKAT)</span>
          <div class="mini-box" style="background:#FFF; border-color:#F6AEA9; padding:14px;">
            <div style="font-family:var(--font-title); font-size:15px; font-weight:700; color:#202124;">Dashboard Penjualan Excel</div>
            <p style="font-size:12.5px; color:#5F6368; margin-top:6px;">&ldquo;Saya membuat dashboard penjualan memakai Excel untuk tugas kuliah semester 5.&rdquo;</p>
          </div>
          <div class="card-body" style="font-size:12.5px;">
            <strong>Kenapa kurang kuat?</strong> Perekrut tidak tahu seberapa rumit masalahnya, alat apa yang dipakai, dan apa dampak kerjamu.
          </div>
        </div>
        <div class="card tint-green" style="padding:15px 18px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">&#10003; CONTOH KUAT (FORMAT P &rarr; A &rarr; R)</span>
          <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:14px;">
            <div style="font-family:var(--font-title); font-size:15px; font-weight:700; color:#137333;">Otomasi Dashboard Penjualan UMKM</div>
            <div style="font-size:12.2px; color:#3C4043; margin-top:6px; line-height:1.5;">
              <strong>Problem:</strong> Pemilik toko rekap nota manual 5 jam/pekan.<br/>
              <strong>Action:</strong> Merancang template Excel + Pivot otomatis &amp; grafik tren.<br/>
              <strong>Result:</strong> Waktu rekap turun jadi <strong>30 menit</strong> &amp; produk terlaris langsung terlihat!
            </div>
          </div>
          <div class="callout green" style="font-size:11.8px;">
            <strong>Contoh Standar Pro (<code>muhammadhaerul.tech</code>):</strong> <em>RoadInspecX</em> &mdash; 45.000+ foto jalan rusak &rarr; model YOLOv8 &rarr; <strong>akurasi 78%</strong> + ringkasan otomatis! Berlaku untuk semua bidang &amp; tugas kuliah.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S11 · TANYA-JAWAB #2 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa2",
            qa_num=2,
            kicker="BAB 1 &middot; TANYA-JAWAB #2",
            title_html='Cek Paham: Memilih Lapisan <span class="hl-blue">HTML / CSS / JS</span>',
            question_html="Setelah AI membuat website portfoliomu, ternyata warna latar kartu terlalu gelap dan jarak antar-tombol terlalu mepet di layar HP. Lapisan mana yang sebenarnya perlu diperbaiki AI?",
            choices=[
                "A. HTML (struktur teksnya)",
                "B. CSS (tampilan, warna, &amp; tata letak)",
                "C. JavaScript (logika tombol klik)",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B (CSS).</strong> Warna, ukuran font, jarak antar-elemen (<em>padding/margin</em>), dan tata letak responsif di HP adalah tugas <code>style.css</code>. Menyebutkan istilah ini membuat AI langsung mengedit bagian yang tepat tanpa merusak isi teks!",
            vis_q_html="""
              <div style="display:flex; flex-direction:column; gap:8px;">
                <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;"><strong>Masalah:</strong> Warna terlalu gelap &amp; jarak tombol mepet di HP.</div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-family:var(--font-code); font-size:12px;">index.html &nbsp;|&nbsp; style.css &nbsp;|&nbsp; script.js</div>
              </div>
            """,
            vis_a_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Tunjuk style.css!</div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:12px;">
                &bull; <strong>HTML:</strong> Isi &amp; teks.<br/>
                &bull; <strong>CSS:</strong> Warna, jarak, font, responsif.<br/>
                &bull; <strong>JS:</strong> Reaksi saat tombol diklik.
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 0.5 menit. Pastikan peserta membedakan kapan harus menyebut HTML, CSS, dan JavaScript saat memberi arahan ke AI.",
            bar_color="blue",
            data_title="Tanya-Jawab #2 — Peran CSS",
        )
    )

    # =========================================================================
    # S12 · DIVIDER BAB 2 (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-red",
            kicker="BAB 2 &middot; SENI PROMPTING UNTUK WEBSITE",
            title="Formula Prompt R-C-S-D-C",
            description="Mengubah perintah generik 1 kalimat menjadi spesifikasi produk yang membuat AI Coding Agent menghasilkan website bersih, asli, dan siap pakai.",
            footer_label=footer,
            data_title="Bab 2 — Formula Prompt R-C-S-D-C",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 2 (9.5 menit): inti seni mengarahkan AI agar hasilnya tidak terlihat pasaran.",
        )
    )

    # =========================================================================
    # S13 · KENAPA WEBSITE AI SERING GENERIK (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.1 Kenapa Website Buatan AI Sering Terlihat Generik?" data-notes="Alokasi waktu: 1.0 menit. Bedah 3 jebakan prompting pemula yang membuat website AI langsung ketahuan 'buatan AI mentah' (prompt terlalu pendek, teks Lorem Ipsum, dan tidak ada batasan teknis).">
      <div class="kicker">BAB 2 &middot; TAHAP 2.1 &middot; DIAGNOSIS MASALAH</div>
      <h2>Kenapa Website AI Sering Terlihat <span class="hl-red">&ldquo;Generik&rdquo;</span>?</h2>
      <p class="subtitle">AI sebenarnya mampu membuat desain sangat rapi &mdash; tetapi jika perintah kita kabur, AI akan menebak semuanya secara rata-rata!</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-red">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">KESALAHAN #1</span>
          <div class="card-title">Prompt Cuma 1 Kalimat</div>
          <div class="mini-box" style="font-family:var(--font-code); font-size:11px;">&ldquo;Buatin website portfolio dong yang keren.&rdquo;</div>
          <div class="card-body" style="font-size:12.4px;">Kata <em>&ldquo;keren&rdquo;</em> terlalu abstrak. AI bingung memilih warna, struktur, gaya, maupun audiensmu.</div>
        </div>
        <div class="card tint-yellow">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">KESALAHAN #2</span>
          <div class="card-title">Tidak Memberi Data Asli</div>
          <div class="mini-box" style="font-family:var(--font-code); font-size:11px;">&ldquo;John Doe &middot; Lorem ipsum dolor sit amet...&rdquo;</div>
          <div class="card-body" style="font-size:12.4px;">Karena tidak diberi brief diri, AI mengisi nama &amp; proyek karangan yang merepotkan untuk diedit satu per satu nanti.</div>
        </div>
        <div class="card tint-blue">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">KESALAHAN #3</span>
          <div class="card-title">Tanpa Batasan Teknis</div>
          <div class="mini-box" style="font-family:var(--font-code); font-size:11px;">AI malah install React/Next.js rumit!</div>
          <div class="card-body" style="font-size:12.4px;">Pemula non-IT langsung bingung saat kode tidak bisa dibuka langsung di browser karena butuh proses build rumit.</div>
        </div>
      </div>
      <div class="callout green" style="margin-top:12px;">
        <strong>Solusinya:</strong> Berikan AI sebuah <strong>Brief Terstruktur 5 Bagian (R-C-S-D-C)</strong> sehingga versi pertama yang keluar sudah 80% siap publish!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S14 · FORMULA PROMPT R-C-S-D-C (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.2 Formula Prompt Master: R-C-S-D-C" data-notes="Alokasi waktu: 1.5 menit. Perkenalkan Formula R-C-S-D-C (Role, Context, Structure, Design, Constraints) sebagai kerangka wajib setiap kali meminta AI membangun halaman web.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.2 &middot; KERANGKA PROMPT MASTER</div>
      <h2>Formula Prompt Master: <span class="hl-red">R &middot; C &middot; S &middot; D &middot; C</span></h2>
      <p class="subtitle">Cukup isi 5 blok ini satu kali (sudah tersedia di <em>Prompt Playbook PDF</em>), dan AI akan bekerja seperti tim desainer + programmer profesional.</p>
      <div style="display:grid; grid-template-columns:repeat(5, minmax(0,1fr)); gap:10px; flex:1; min-height:0;">
        <div class="card tint-blue" style="padding:13px 12px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div class="big-num" style="color:#1A73E8; font-size:30px;">R</div>
          <div class="card-title" style="font-size:14px;">Role<br/><span style="font-size:11px; color:#5F6368; font-weight:500;">Peran AI</span></div>
          <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">&ldquo;Bertindaklah sebagai Senior UI/UX Designer &amp; Frontend Developer.&rdquo;</div>
        </div>
        <div class="card tint-red" style="padding:13px 12px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <div class="big-num" style="color:#C5221F; font-size:30px;">C</div>
          <div class="card-title" style="font-size:14px;">Context<br/><span style="font-size:11px; color:#5F6368; font-weight:500;">Profil &amp; Audiens</span></div>
          <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">Tempel Brief 6 Barismu: nama, peran, 3 proyek P-A-R, skill, &amp; target HR/klien.</div>
        </div>
        <div class="card tint-yellow" style="padding:13px 12px; justify-content:space-between;">
          <div class="card-top-bar bar-yellow"></div>
          <div class="big-num" style="color:#B06000; font-size:30px;">S</div>
          <div class="card-title" style="font-size:14px;">Structure<br/><span style="font-size:11px; color:#5F6368; font-weight:500;">6 Seksi Wajib</span></div>
          <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">Sebutkan urut: Navbar &rarr; Hero &rarr; About &rarr; Skills &rarr; 3 Proyek &rarr; Kontak.</div>
        </div>
        <div class="card tint-green" style="padding:13px 12px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div class="big-num" style="color:#137333; font-size:30px;">D</div>
          <div class="card-title" style="font-size:14px;">Design<br/><span style="font-size:11px; color:#5F6368; font-weight:500;">Gaya &amp; Warna</span></div>
          <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">Tentukan gaya (Clean Light / Dark Tech), warna aksen, font Google, &amp; jarak lega.</div>
        </div>
        <div class="card surface" style="padding:13px 12px; justify-content:space-between; border:1.6px solid #202124;">
          <div class="card-top-bar" style="background:#202124;"></div>
          <div class="big-num" style="color:#202124; font-size:30px;">C</div>
          <div class="card-title" style="font-size:14px;">Constraints<br/><span style="font-size:11px; color:#5F6368; font-weight:500;">Batasan Wajib</span></div>
          <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">HTML/CSS/JS murni, 100% responsif HP, <strong>nol Lorem Ipsum</strong>, path gambar relatif.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S15 · SIM #3 LAB PROMPT LEMAH VS PROMPT R-C-S-D-C (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-prompt-slide" data-title="2.3 Simulator #3 — Prompt Lemah vs Prompt R-C-S-D-C" data-notes="Alokasi waktu: 2.0 menit. Simulator #3: bandingkan langsung output AI dari prompt 1 kalimat vs Prompt R-C-S-D-C pada pratinjau visual dan skor 4 indikator kualitas.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.3 &middot; SIMULATOR #3 INTERAKTIF</div>
      <h2>Lab Prompting: <span class="hl-red">Prompt Lemah</span> vs <span class="hl-green">Prompt R-C-S-D-C</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:9px;">
          <div class="card tint-red sync-card" id="sc-pr-weak" onclick="setPromptLab('weak')" style="padding:11px 14px; gap:5px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F;">&#10005; Mode 1: Prompt Lemah</div>
            <div style="font-family:var(--font-code); font-size:10.5px; background:#FFF; border:1px solid #FAD2CF; border-radius:7px; padding:7px 9px; color:#202124;">&ldquo;Buatin website portfolio dong buat aku.&rdquo;</div>
            <div style="font-size:11.2px; color:#3C4043;">Tanpa profil, tanpa proyek asli, tanpa gaya visual &amp; tanpa batas responsif HP.</div>
          </div>
          <div class="card tint-green sync-card" id="sc-pr-strong" onclick="setPromptLab('strong')" style="padding:11px 14px; gap:5px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">&#10003; Mode 2: Prompt R-C-S-D-C</div>
            <div style="font-family:var(--font-code); font-size:10.2px; background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:7px 9px; color:#202124;">[Role] UI/UX Dev · [Context] Nadia, 3 Proyek P-A-R · [Structure] 6 Seksi · [Design] Clean Light #1A73E8 · [Constraints] HTML/CSS/JS murni, responsif 375px</div>
          </div>
          <div class="sim-bar">
            <button type="button" class="btn-ui outline" id="pl-btn-weak" onclick="setPromptLab('weak')" style="padding:5px 11px; font-size:11px;">1. Lihat Output Lemah</button>
            <button type="button" class="btn-ui green" id="pl-btn-strong" onclick="setPromptLab('strong')" style="padding:5px 11px; font-size:11px;">2. Lihat Output R-C-S-D-C</button>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Perbandingan Hasil Output AI</span>
            <span id="pl-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Skor Kualitas: 94 / 100</span>
          </div>
          <div id="pl-preview" style="flex:1; background:#FFF; border:1.5px solid #DADCE0; border-radius:11px; padding:14px; display:flex; flex-direction:column; justify-content:center; gap:9px;"></div>
          <div class="kpi-strip" style="grid-template-columns:repeat(4,1fr);">
            <div class="kpi-mini"><div class="k-num" id="pl-k1" style="font-size:14px;">95%</div><div class="k-lbl">Keaslian Isi</div></div>
            <div class="kpi-mini"><div class="k-num" id="pl-k2" style="font-size:14px;">94%</div><div class="k-lbl">Kerapian UI</div></div>
            <div class="kpi-mini"><div class="k-num" id="pl-k3" style="font-size:14px;">96%</div><div class="k-lbl">Siap HP</div></div>
            <div class="kpi-mini"><div class="k-num" id="pl-k4" style="font-size:14px;">92%</div><div class="k-lbl">Siap Deploy</div></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S16 · SIM #4 INTERACTIVE PROMPT BUILDER (3.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-builder-slide" data-title="2.4 Simulator #4 — Interactive Prompt Builder Siap Salin" data-notes="Alokasi waktu: 2.0 menit. Simulator #4: ajak peserta memilih profil jurusan, gaya visual Clean Pro (muhammadhaerul.tech), dan fitur JS secara live untuk menghasilkan Prompt Master R-C-S-D-C lengkap yang bisa langsung disalin!">
      <div class="kicker">BAB 2 &middot; TAHAP 2.4 &middot; SIMULATOR #4 INTERAKTIF (SIAP SALIN!)</div>
      <h2>Interactive <span class="hl-blue">Prompt Builder</span> untuk Portfoliomu</h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div class="card surface" style="padding:13px 15px; gap:11px; justify-content:space-between;">
          <div>
            <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#1A73E8; margin-bottom:5px;">1. PILIH PROFIL / BIDANG:</div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px;">
              <button type="button" class="pb-opt active" data-group="role" data-val="student" onclick="setBuilderOpt('role','student',this)">Mahasiswa / Umum</button>
              <button type="button" class="pb-opt" data-group="role" data-val="design" onclick="setBuilderOpt('role','design',this)">Desain &amp; Kreatif</button>
              <button type="button" class="pb-opt" data-group="role" data-val="tech" onclick="setBuilderOpt('role','tech',this)">Data / Tech</button>
              <button type="button" class="pb-opt" data-group="role" data-val="biz" onclick="setBuilderOpt('role','biz',this)">Bisnis &amp; Marketing</button>
            </div>
          </div>
          <div>
            <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#137333; margin-bottom:5px;">2. PILIH GAYA VISUAL:</div>
            <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:6px;">
              <button type="button" class="pb-opt active" data-group="style" data-val="haerul" onclick="setBuilderOpt('style','haerul',this)">Clean Pro ★</button>
              <button type="button" class="pb-opt" data-group="style" data-val="dark" onclick="setBuilderOpt('style','dark',this)">Dark Tech</button>
              <button type="button" class="pb-opt" data-group="style" data-val="warm" onclick="setBuilderOpt('style','warm',this)">Warm Editorial</button>
            </div>
          </div>
          <div>
            <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#B06000; margin-bottom:5px;">3. PILIH FITUR BONUS JS:</div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px;">
              <button type="button" class="pb-opt active" data-group="feat" data-val="copy" onclick="setBuilderOpt('feat','copy',this)">Salin Email + Dark Mode</button>
              <button type="button" class="pb-opt" data-group="feat" data-val="filter" onclick="setBuilderOpt('feat','filter',this)">Filter Kategori Proyek</button>
            </div>
          </div>
          <div class="callout" style="font-size:11.4px; padding:7px 10px;">
            <strong>Tips:</strong> Klik <strong>Salin Prompt</strong> di kanan, tempel ke AI Coding Agent, lalu ganti teks di dalam tanda <code>[...]</code> dengan data aslimu!
          </div>
        </div>
        <div class="card ho-code-card" style="padding:12px 15px !important; gap:9px; flex:1; justify-content:space-between !important;">
          <div class="ho-win-bar">
            <div style="display:flex; align-items:center;">
              <span class="ho-dots"><span style="background:#EA4335;"></span><span style="background:#FBBC04;"></span><span style="background:#34A853;"></span></span>
              <span class="pill dark" style="font-size:10px; padding:2px 9px;">Prompt Master R-C-S-D-C (Live)</span>
            </div>
            <button type="button" class="ho-copy-btn" onclick="copyBuilderPrompt(this)">&#128203; Salin Prompt</button>
          </div>
          <pre class="code" id="pb-output" style="flex:1; margin:0; font-size:10.8px; line-height:1.48; background:transparent; border:none; padding:2px; overflow-y:auto;"></pre>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S17 · AI CODING AGENT & STRUKTUR FOLDER RAPI (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.5 AI Coding Agent vs Chat Biasa &amp; Struktur Folder" data-notes="Alokasi waktu: 2.0 menit. Jelaskan beda AI Coding Agent (Antigravity, Cursor, Claude Code) yang langsung menulis file di folder lokal vs copy-paste manual dari chat biasa, serta struktur folder standar 4 file.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.5 &middot; ALAT KERJA &amp; FOLDER PROYEK</div>
      <h2>AI Coding Agent vs Chat Biasa &amp; <span class="hl-blue">Struktur Folder Rapi</span></h2>
      <div class="split-60-40" style="align-items:stretch;">
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card surface" style="padding:13px 16px; gap:6px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-yellow"></div>
            <div class="card-title" style="font-size:14.5px;">Cara Lama: Chat AI di Browser (Copy-Paste Manual)</div>
            <div class="card-body" style="font-size:12.4px;">Kita harus menyalin kode potongan demi potongan ke file sendiri &mdash; pemula sering salah simpan ekstensi (mis. <code>index.html.txt</code>) atau tertukar tempat file.</div>
          </div>
          <div class="card tint-green" style="padding:13px 16px; gap:6px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14.5px;">Cara Baru: AI Coding Agent (Antigravity / Cursor / Claude / Gemini)</div>
            <div class="card-body" style="font-size:12.4px;">AI langsung membaca isi folder, <strong>membuat <code>index.html</code>, <code>style.css</code>, <code>script.js</code> otomatis</strong>, lalu bisa langsung memperbaiki file spesifik ketika kita minta revisi!</div>
          </div>
        </div>
        <div class="card surface" style="padding:14px 16px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">STRUKTUR FOLDER STANDAR</span>
          <pre class="code" style="font-size:11.6px; margin:0; flex:1; display:flex; align-items:center;">portfolio-ku/
├── index.html      &larr; WAJIB nama ini!
├── style.css       &larr; Warna &amp; responsif
├── script.js       &larr; Fitur interaktif
└── assets/
    ├── foto.jpg    &larr; Huruf kecil semua!
    ├── proyek1.jpg
    └── proyek2.jpg</pre>
          <div class="callout yellow" style="font-size:11.5px; padding:7px 10px;">
            <strong>Aturan Nama File:</strong> Hindari spasi &amp; huruf kapital acak! Pakai <code>foto-profil.jpg</code> (bukan <code>Foto Profil (1).JPG</code>).
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S18 · TANYA-JAWAB #3 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa3",
            qa_num=3,
            kicker="BAB 2 &middot; TANYA-JAWAB #3",
            title_html='Cek Paham: Pentingnya Bagian <span class="hl-red">Constraints</span>',
            question_html="Di dalam Formula R-C-S-D-C, mengapa bagian terakhir (<strong>Constraints / Batasan</strong>) sangat krusial bagi peserta pemula?",
            choices=[
                "A. Agar prompt terlihat panjang dan rumit saja",
                "B. Agar AI memakai HTML/CSS/JS murni, responsif HP, dan tidak mengarang teks palsu",
                "C. Agar AI menambahkan sebanyak mungkin animasi berat di halaman",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B.</strong> Tanpa <em>Constraints</em>, AI sering memilih framework berat yang sulit di-deploy pemula, lupa mengatur layar HP 375px, atau menyisipkan teks <em>Lorem Ipsum</em> &amp; link gambar rusak.",
            vis_q_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124; margin-bottom:8px;">5 Pilar Prompt R-C-S-D-C</div>
              <div class="mini-box" style="font-family:var(--font-code); font-size:12px; background:#FCE8E6; border-color:#F6AEA9;">R &rarr; C &rarr; S &rarr; D &rarr; <strong>[ C: Constraints ]</strong></div>
              <div style="font-size:11.6px; color:#5F6368; margin-top:8px;">Apa fungsi "pagar pengaman" terakhir ini?</div>
            """,
            vis_a_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Pagar Pengaman Pemula</div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:12px;">
                1. HTML/CSS/JS murni (bisa langsung dibuka)<br/>
                2. Responsif HP 375px (0 scroll samping)<br/>
                3. Nol Lorem Ipsum &amp; path gambar relatif!
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 0.5 menit. Kunci pemahaman tentang bagian Constraints dalam R-C-S-D-C.",
            bar_color="red",
            data_title="Tanya-Jawab #3 — Peran Constraints",
        )
    )

    # =========================================================================
    # S19 · DIVIDER BAB 3 (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-green",
            kicker="BAB 3 &middot; ITERASI, RESPONSIF &amp; DEBUGGING AI",
            title="Memoles Hasil AI Tanpa Coding",
            description="Rahasia website yang terlihat profesional bukan prompt pertama yang ajaib — melainkan 3–5 putaran revisi presisi, cek tampilan HP, & disiplin privasi.",
            footer_label=footer,
            data_title="Bab 3 — Iterasi, Responsif &amp; Debugging AI",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 3 (9.5 menit): cara memperbaiki bug tampilan dan memoles hasil AI seperti seorang desainer.",
        )
    )

    # =========================================================================
    # S20 · POLA KERJA ITERATIF (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.1 Pola Kerja Iteratif: 1 Prompt = 1 Fokus" data-notes="Alokasi waktu: 1.5 menit. Ajarkan aturan emas revisi dengan AI: jangan minta 10 perubahan sekaligus atau minta 'buat ulang dari nol', melainkan 1 prompt = 1 fokus spesifik.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.1 &middot; ATURAN EMAS REVISI AI</div>
      <h2>Aturan Emas Iterasi: <span class="hl-green">1 Prompt = 1 Fokus Perbaikan</span></h2>
      <p class="subtitle">Jika ada 1 bagian kurang pas, jangan suruh AI membuat ulang seluruh website! Tunjuk bagian spesifiknya seperti memberi catatan ke desainer.</p>
      <div style="display:grid; grid-template-columns:repeat(4, minmax(0,1fr)); gap:11px; flex:1; min-height:0;">
        <div class="card tint-blue" style="padding:14px 13px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">LANGKAH 1</span>
          <div class="card-title" style="font-size:15px;">Amati di Browser</div>
          <div style="font-size:12px; color:#3C4043; line-height:1.45;">Buka <code>index.html</code> di Chrome/Edge. Cek 1 seksi dari atas ke bawah: mana yang terlalu rapat, pudar, atau kepotong?</div>
        </div>
        <div class="card tint-yellow" style="padding:14px 13px; justify-content:space-between;">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">LANGKAH 2</span>
          <div class="card-title" style="font-size:15px;">Tunjuk Bagian Spesifik</div>
          <div style="font-size:12px; color:#3C4043; line-height:1.45;">Sebutkan persis: <em>&ldquo;Di kartu Proyek bagian deskripsi...&rdquo;</em> atau <em>&ldquo;Di Navbar mode HP...&rdquo;</em>.</div>
        </div>
        <div class="card tint-green" style="padding:14px 13px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">LANGKAH 3</span>
          <div class="card-title" style="font-size:15px;">Lampirkan Screenshot!</div>
          <div style="font-size:12px; color:#3C4043; line-height:1.45;">AI modern bisa <strong>melihat gambar</strong>! Tempel screenshot bagian yang berantakan agar AI paham 100% tanpa salah tebak.</div>
        </div>
        <div class="card surface" style="padding:14px 13px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">LANGKAH 4</span>
          <div class="card-title" style="font-size:15px;">Kunci Bagian yang Bagus</div>
          <div style="font-size:12px; color:#3C4043; line-height:1.45;">Tambahkan kalimat: <em>&ldquo;Jangan ubah seksi Hero dan warna utama yang sudah rapi.&rdquo;</em></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S21 · SIM #5 LAB DEBUGGING TANPA CODING (3.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-dbg-slide" data-title="3.2 Simulator #5 — Lab Debugging 4 Kasus Nyata" data-notes="Alokasi waktu: 2.0 menit. Simulator #5: klik 4 masalah paling sering muncul saat bikin portfolio dengan AI (layout HP pecah, foto tidak muncul, kontras pudar, tambah Dark Mode) untuk melihat Prompt Perbaikan Presisi + hasil Before vs After.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.2 &middot; SIMULATOR #5 INTERAKTIF</div>
      <h2>Lab Debugging Tanpa Coding: <span class="hl-green">4 Kasus Paling Sering</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:7px;">
          <div class="card surface sync-card" id="sc-db-0" onclick="setDbgCase(0)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#C5221F;">Kasus 1: Teks &amp; Kartu Nabrak di HP</div>
            <div style="font-size:10.9px; color:#3C4043;">Layar HP harus digeser ke kanan-kiri (horizontal scroll).</div>
          </div>
          <div class="card surface sync-card" id="sc-db-1" onclick="setDbgCase(1)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#B06000;">Kasus 2: Foto Profil Gepeng / Tidak Muncul</div>
            <div style="font-size:10.9px; color:#3C4043;">Gambar ikon pecah atau wajah terpotong aneh.</div>
          </div>
          <div class="card surface sync-card" id="sc-db-2" onclick="setDbgCase(2)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#1A73E8;">Kasus 3: Teks Pudar Sulit Dibaca</div>
            <div style="font-size:10.9px; color:#3C4043;">Warna abu-abu tipis di atas latar terang/kuning.</div>
          </div>
          <div class="card surface sync-card" id="sc-db-3" onclick="setDbgCase(3)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#137333;">Kasus 4: Tambah Dark Mode &amp; Copy Email</div>
            <div style="font-size:10.9px; color:#3C4043;">Menambah sentuhan interaktif tanpa merusak layout!</div>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span id="dbg-title" style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Kasus 1: Layout HP Berantakan</span>
            <span class="pill green" style="font-size:10px; padding:2px 9px;">Prompt Perbaikan Siap Pakai</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
            <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;">
              <strong style="color:#C5221F; font-size:11px;">&#10005; SEBELUM (MASALAH):</strong>
              <div id="dbg-before" style="font-size:11.6px; margin-top:4px;"></div>
            </div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;">
              <strong style="color:#137333; font-size:11px;">&#10003; SESUDAH (PERBAIKAN):</strong>
              <div id="dbg-after" style="font-size:11.6px; margin-top:4px;"></div>
            </div>
          </div>
          <div class="card ho-code-card" style="padding:10px 13px !important; gap:6px;">
            <div class="ho-win-bar">
              <span style="font-family:var(--font-title); font-size:10.2px; font-weight:700; color:#FDD663;">PROMPT PERBAIKAN PRESISI</span>
              <button type="button" class="ho-copy-btn" onclick="copyTextById('dbg-prompt', this)">Salin</button>
            </div>
            <pre class="code" id="dbg-prompt" style="margin:0; font-size:10.8px; padding:2px; border:none; background:transparent;"></pre>
          </div>
          <div id="dbg-tip" class="callout" style="font-size:11.5px; padding:7px 10px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S22 · SIM #6 SIMULATOR RESPONSIF DESKTOP / TABLET / HP (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-resp-slide" data-title="3.3 Simulator #6 — Uji Responsif Desktop, Tablet &amp; HP" data-notes="Alokasi waktu: 2.0 menit. Simulator #6: klik Desktop (1280px), Tablet (768px), dan HP (375px) untuk memperlihatkan bagaimana grid 3 kolom otomatis menyusun ulang jadi 2 dan 1 kolom tanpa horizontal scroll.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.3 &middot; SIMULATOR #6 INTERAKTIF</div>
      <h2>Wajib Cek di HP: <span class="hl-blue">Responsive Design</span> (Desktop &rarr; Mobile)</h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:9px;">
          <div class="card tint-blue" style="padding:12px 15px; gap:5px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:14px;">Kenapa Wajib Cek Mode HP?</div>
            <div class="card-body" style="font-size:12.2px;">Mayoritas HR &amp; klien membuka link pertama kali dari <strong>HP (WhatsApp / LinkedIn)</strong>! Coba buka <code>muhammadhaerul.tech</code> di HP vs laptop untuk melihat contoh responsif yang rapi.</div>
          </div>
          <div class="card surface" style="padding:12px 15px; gap:5px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14px;">Cara Cek di Laptop (3 Detik!)</div>
            <div class="card-body" style="font-size:12.2px;">
              1. Buka <code>index.html</code> di Chrome/Edge.<br/>
              2. Tekan <code>F12</code> (atau Klik Kanan &rarr; <strong>Inspect</strong>).<br/>
              3. Klik ikon <strong>HP/Tablet</strong> di pojok kiri atas &rarr; pilih <code>iPhone SE (375px)</code>!
            </div>
          </div>
          <div class="sim-bar">
            <button type="button" class="btn-ui" id="rp-btn-desk" onclick="setRespMode('desk')" style="padding:5px 10px; font-size:11px;">Desktop 1280px</button>
            <button type="button" class="btn-ui outline" id="rp-btn-tab" onclick="setRespMode('tab')" style="padding:5px 10px; font-size:11px;">Tablet 768px</button>
            <button type="button" class="btn-ui outline" id="rp-btn-mob" onclick="setRespMode('mob')" style="padding:5px 10px; font-size:11px;">HP 375px</button>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:8px; align-items:center; justify-content:space-between;">
          <div style="width:100%; display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Simulasi Layar Responsif</span>
            <span id="rp-pill" class="pill blue" style="font-size:10px; padding:2px 9px;">Desktop · 1280px (Grid 3 Kolom)</span>
          </div>
          <div style="flex:1; width:100%; display:flex; align-items:center; justify-content:center; background:#EDF0F5; border-radius:11px; padding:12px;">
            <div id="rp-frame" style="width:100%; max-width:520px; background:#FFF; border:2px solid #202124; border-radius:12px; padding:12px; transition:max-width 0.3s ease; box-shadow:0 6px 18px rgba(0,0,0,0.08);">
              <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #E8EAED; padding-bottom:7px; margin-bottom:9px;">
                <strong style="font-family:var(--font-title); font-size:12px;">Nadia.dev</strong>
                <span id="rp-nav" style="font-size:10px; color:#5F6368;">Tentang &middot; Proyek &middot; Kontak</span>
              </div>
              <div style="background:#E8F0FE; border-radius:8px; padding:9px 11px; margin-bottom:9px;">
                <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">Halo, Saya Nadia Putri</div>
                <div style="font-size:10px; color:#3C4043;">Junior Data Analyst &middot; Dashboard &amp; Visualisasi</div>
              </div>
              <div id="rp-grid" style="display:grid; grid-template-columns:repeat(3,1fr); gap:7px;">
                <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:8px; font-size:10px;"><strong>Proyek 1</strong><br/>UMKM Excel</div>
                <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:8px; font-size:10px;"><strong>Proyek 2</strong><br/>Riset Pasar</div>
                <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:8px; font-size:10px;"><strong>Proyek 3</strong><br/>Web Katalog</div>
              </div>
            </div>
          </div>
          <div id="rp-note" style="font-size:11.2px; color:#137333; font-weight:600;">&#10003; Di layar 1280px, 3 kartu proyek berjajar lapang 3 kolom.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S23 · 5 MICRO-POLISH VISUAL (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.4 5 Sentuhan Kecil yang Membuat Web Terlihat Mahal" data-notes="Alokasi waktu: 1.5 menit. Berikan 5 rahasia micro-polish yang bisa diminta ke AI dalam 1-2 menit: whitespace lega, maksimal 2 font, kontras teks, proporsi foto object-fit: cover, dan favicon + title tab.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.4 &middot; SENTUHAN DESAIN PROFESIONAL</div>
      <h2>5 Sentuhan Kecil yang Membuat Website Terlihat <span class="hl-green">Profesional</span></h2>
      <p class="subtitle">Desain bagus bukan yang paling ramai warna &mdash; melainkan yang paling rapi, lega, dan nyaman dibaca.</p>
      <div style="display:grid; grid-template-columns:repeat(5, minmax(0,1fr)); gap:10px; flex:1; min-height:0;">
        <div class="card surface" style="padding:13px 12px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">1. RUANG NAPAS</span>
          <div class="card-title" style="font-size:14px;">Whitespace Lega</div>
          <div style="font-size:11.6px; color:#3C4043;">Beri jarak antar-seksi (<code>60–80px</code>) dan padding dalam kartu agar mata pembaca tidak lelah.</div>
        </div>
        <div class="card surface" style="padding:13px 12px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">2. TIPOGRAFI</span>
          <div class="card-title" style="font-size:14px;">Maksimal 2 Font</div>
          <div style="font-size:11.6px; color:#3C4043;">1 font judul (<code>Sora</code> / <code>Poppins</code>) + 1 font isi (<code>Inter</code>) seperti di <code>muhammadhaerul.tech</code>.</div>
        </div>
        <div class="card surface" style="padding:13px 12px; justify-content:space-between;">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">3. WARNA</span>
          <div class="card-title" style="font-size:14px;">Aturan 60-30-10</div>
          <div style="font-size:11.6px; color:#3C4043;">60% latar netral, 30% permukaan kartu, 10% satu warna aksen utama untuk tombol penting.</div>
        </div>
        <div class="card surface" style="padding:13px 12px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">4. GAMBAR</span>
          <div class="card-title" style="font-size:14px;">Foto Tajam &amp; Rapi</div>
          <div style="font-size:11.6px; color:#3C4043;">Selalu minta <code>object-fit: cover</code> agar foto profil dan thumbnail proyek tidak penyet/gepeng.</div>
        </div>
        <div class="card surface" style="padding:13px 12px; justify-content:space-between;">
          <div class="card-top-bar" style="background:#202124;"></div>
          <span class="pill dark">5. DETAIL TAB</span>
          <div class="card-title" style="font-size:14px;">Title &amp; Favicon</div>
          <div style="font-size:11.6px; color:#3C4043;">Ganti <code>&lt;title&gt;</code> dengan namamu + pasang meta deskripsi agar link rapi saat dikirim ke WA/LinkedIn!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S24 · ETIKA, PRIVASI & KEASLIAN KONTEN AI (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.5 Etika, Privasi &amp; Keaslian Konten Portfolio" data-notes="Alokasi waktu: 1.5 menit. Ingatkan 3 aturan etika & keamanan penting sebelum mempublikasikan website ke internet publik: privasi data diri, kejujuran isi (jangan klaim proyek palsu), dan hak cipta aset gambar.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.5 &middot; KEAMANAN &amp; ETIKA DIGITAL</div>
      <h2>Sebelum Online: Jaga <span class="hl-red">Privasi</span> &amp; <span class="hl-green">Keaslian</span></h2>
      <p class="subtitle">Website portfolio bersifat <strong>publik</strong> &mdash; siapa saja di internet bisa membukanya. Pastikan 3 hal ini aman!</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-red">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">1. PRIVASI DATA PRIBADI</span>
          <div class="card-title" style="font-size:15px;">Jangan Pajang Data Sensitif</div>
          <div class="card-body" style="font-size:12.4px;">
            <ul>
              <li><strong>Jangan tulis:</strong> Alamat rumah lengkap, NIK/KTM, atau nomor WhatsApp pribadi yang rawan spam.</li>
              <li><strong>Gunakan:</strong> Email profesional, LinkedIn, GitHub, atau tautan form kontak.</li>
            </ul>
          </div>
        </div>
        <div class="card tint-yellow">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">2. KEJUJURAN KARYA</span>
          <div class="card-title" style="font-size:15px;">Hapus Proyek Karangan AI</div>
          <div class="card-body" style="font-size:12.4px;">
            <ul>
              <li>AI sering menambahkan testimoni palsu atau angka pencapaian fiktif.</li>
              <li>Pastikan setiap proyek &amp; angka di portfoliomu bisa kamu jelaskan saat wawancara!</li>
            </ul>
          </div>
        </div>
        <div class="card tint-green">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">3. HAK CIPTA ASET</span>
          <div class="card-title" style="font-size:15px;">Pakai Gambar &amp; Ikon Bebas</div>
          <div class="card-body" style="font-size:12.4px;">
            <ul>
              <li>Gunakan foto karyamu sendiri, <strong>Unsplash</strong> (bebas royalti), atau ikon gratis seperti <strong>Lucide Icons</strong>.</li>
              <li>Hindari mencomot gambar ber-watermark dari mesin pencari.</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S25 · TANYA-JAWAB #4 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa4",
            qa_num=4,
            kicker="BAB 3 &middot; TANYA-JAWAB #4",
            title_html='Cek Paham: Cara Revisi <span class="hl-green">Paling Efektif</span>',
            question_html="Website portfoliomu sudah 90% bagus, hanya saja 3 kartu proyek di layar HP masih saling berdempetan ke samping. Apa langkah terbaik?",
            choices=[
                "A. Hapus semua file dan suruh AI buat ulang website dari nol",
                "B. Minta AI memperbaiki CSS khusus grid kartu proyek di bawah lebar 768px jadi 1 kolom tanpa mengubah seksi lain",
                "C. Biarkan saja karena semua orang pasti membukanya di laptop",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B.</strong> Pola kerja <em>1 Prompt = 1 Fokus</em> plus mengunci bagian yang sudah bagus membuat perbaikan cepat dan aman tanpa merusak 90% tampilan yang sudah cocok.",
            vis_q_html="""
              <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:12.5px; padding:14px;">
                <strong>Situasi:</strong> 90% website sudah rapi, cuma kartu proyek di layar HP <code>375px</code> masih mepet.
              </div>
              <div style="font-size:11.6px; color:#5F6368; margin-top:8px;">Ulang dari nol, biarkan, atau revisi presisi?</div>
            """,
            vis_a_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Revisi Presisi!</div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:12px;">
                Tunjuk <strong>bagian spesifik</strong> (kartu proyek, &lt;768px &rarr; 1 kolom) + kunci bagian lain agar tetap utuh!
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 0.5 menit. Pastikan peserta tidak panik menghapus proyek saat menemui bug tampilan kecil.",
            bar_color="green",
            data_title="Tanya-Jawab #4 — Revisi Presisi",
        )
    )

    # =========================================================================
    # S26 · DIVIDER BAB 4 (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-yellow",
            kicker="BAB 4 &middot; PUBLISH GRATIS KE INTERNET",
            title="Dari Folder Lokal Menjadi Link HTTPS!",
            description="Mengenal Hosting, Domain &amp; HTTPS dengan bahasa sederhana, alur deploy gratis ke Vercel &amp; GitHub Pages, serta simulasi lengkap End-to-End.",
            footer_label=footer,
            data_title="Bab 4 — Publish Gratis ke Internet",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 4 (7.5 menit): langkah terakhir yang mengubah file di laptop menjadi website hidup yang bisa dibuka siapa saja.",
        )
    )

    # =========================================================================
    # S27 · HOSTING, DOMAIN & HTTPS (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="4.1 Mengenal Hosting, Domain &amp; HTTPS" data-notes="Alokasi waktu: 1.5 menit. Jelaskan Hosting (server tempat menaruh file), Domain (alamat URL), dan HTTPS (gembok keamanan gratis otomatis di Vercel/GitHub Pages).">
      <div class="kicker">BAB 4 &middot; TAHAP 4.1 &middot; CARA WEBSITE ONLINE</div>
      <h2>Hosting, Domain &amp; <span class="hl-green">HTTPS</span> dalam 1 Menit</h2>
      <p class="subtitle">Selama file <code>index.html</code> masih di laptopmu, hanya kamu yang bisa membukanya. Agar bisa dibuka orang lain, kita perlu 3 hal ini &mdash; semuanya <strong>GRATIS</strong>!</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-blue">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">1. HOSTING (SERVER)</span>
          <div class="card-title">Komputer Online 24 Jam</div>
          <div class="card-body" style="font-size:12.6px;">Tempat menyimpan folder <code>index.html</code>, <code>style.css</code>, dan <code>assets/</code> agar selalu bisa diakses dari mana saja. Kita pakai <strong>Vercel</strong> atau <strong>GitHub Pages</strong> (gratis permanen untuk web statis!).</div>
        </div>
        <div class="card tint-yellow">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">2. DOMAIN (ALAMAT URL)</span>
          <div class="card-title">Alamat Link yang Dibagikan</div>
          <div class="card-body" style="font-size:12.6px;">Contoh gratis: <code>namamu.vercel.app</code> atau <code>username.github.io</code>. Sudah sangat profesional untuk CV &amp; LinkedIn (nanti kapan saja bisa disambungkan ke domain <code>.com/.tech</code>).</div>
        </div>
        <div class="card tint-green">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">3. HTTPS (&#128274; AMAN)</span>
          <div class="card-title">Gembok Keamanan Otomatis</div>
          <div class="card-body" style="font-size:12.6px;">Vercel &amp; GitHub Pages otomatis memberi sertifikat SSL <code>https://</code> gratis sehingga browser perekrut tidak memunculkan peringatan <em>&ldquo;Not Secure&rdquo;</em>.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S28 · SIM #7 SIMULATOR DEPLOY GRATIS (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-dep-slide" data-title="4.2 Simulator #7 — Alur Deploy Gratis (Vercel &amp; GitHub Pages)" data-notes="Alokasi waktu: 2.0 menit. Simulator #7: putar alur 4 langkah deploy dari folder lokal sampai URL HTTPS aktif, plus sorot 2 jebakan fatal (nama file wajib index.html & huruf besar-kecil nama gambar di server Linux!).">
      <div class="kicker">BAB 4 &middot; TAHAP 4.2 &middot; SIMULATOR #7 INTERAKTIF</div>
      <h2>Simulator Deploy Gratis: <span class="hl-green">Lokal &rarr; Vercel / GitHub Pages</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:7px;">
          <div class="card surface sync-card" id="sc-dp-0" onclick="setDepStep(0)" style="padding:8.5px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:11.8px; font-weight:700; color:#1A73E8;">1. Cek Nama File Wajib <code>index.html</code></div>
            <div style="font-size:10.8px; color:#3C4043;">Server otomatis membuka <code>index.html</code> sebagai halaman depan!</div>
          </div>
          <div class="card surface sync-card" id="sc-dp-1" onclick="setDepStep(1)" style="padding:8.5px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:11.8px; font-weight:700; color:#B06000;">2. Cek Path Gambar Relatif &amp; Huruf Kecil</div>
            <div style="font-size:10.8px; color:#3C4043;">Gunakan <code>assets/foto.jpg</code> (bukan <code>C:\\Users\\...</code>!) &amp; cocok huruf besar-kecilnya.</div>
          </div>
          <div class="card surface sync-card" id="sc-dp-2" onclick="setDepStep(2)" style="padding:8.5px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:11.8px; font-weight:700; color:#C5221F;">3. Upload ke GitHub / Import ke Vercel</div>
            <div style="font-size:10.8px; color:#3C4043;">Buat repo publik di GitHub &rarr; Upload file &rarr; Import di <code>vercel.com</code> (atau aktifkan Pages).</div>
          </div>
          <div class="card surface sync-card" id="sc-dp-3" onclick="setDepStep(3)" style="padding:8.5px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:11.8px; font-weight:700; color:#137333;">4. Live HTTPS dalam ~30 Detik!</div>
            <div style="font-size:10.8px; color:#3C4043;">Setiap kali ada revisi baru, cukup update file &rarr; web otomatis ikut terbarui!</div>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:10px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui green" id="dp-play-btn" onclick="toggleDepPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play Deploy</button>
              <button type="button" class="btn-ui outline" onclick="stepDep()" style="padding:5px 10px; font-size:11.5px;">&#9197; +1 Langkah</button>
              <button type="button" class="btn-ui outline" onclick="resetDep()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="dp-pill" class="pill green" style="font-size:10px; padding:3px 9px;">Langkah 4/4 &middot; LIVE!</span>
          </div>
          <div style="display:grid; grid-template-columns:repeat(4, minmax(0,1fr)); gap:7px;">
            <div class="pipe-node" id="dp-n0"><div class="pn-ttl">1. index.html</div><div class="pn-shp">Root Folder</div></div>
            <div class="pipe-node" id="dp-n1"><div class="pn-ttl">2. assets/</div><div class="pn-shp">Path Relatif</div></div>
            <div class="pipe-node" id="dp-n2"><div class="pn-ttl">3. GitHub/Vercel</div><div class="pn-shp">Deploy Gratis</div></div>
            <div class="pipe-node" id="dp-n3"><div class="pn-ttl">4. HTTPS Live</div><div class="pn-shp">Siap Share!</div></div>
          </div>
          <div id="dp-status-card" class="mini-box" style="flex:1; display:flex; flex-direction:column; justify-content:center; gap:8px; padding:14px;"></div>
          <div class="callout red" style="font-size:11.4px; padding:7px 10px;">
            <strong>Jebakan #1 di Windows vs Server:</strong> Windows menganggap <code>Foto.JPG</code> = <code>foto.jpg</code>, tetapi server Vercel/GitHub (Linux) membedakannya! Samakan persis huruf kecil semua.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S29 · CHECKLIST 10 POIN SEBELUM BAGIKAN LINK (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="4.3 Checklist 10 Poin Sebelum Membagikan Link" data-notes="Alokasi waktu: 1.5 menit. Tunjukkan 10 poin audit cepat sebelum link portfolio ditaruh di CV dan LinkedIn (file lengkap tersedia di Checklist_Portfolio_10_Poin.md).">
      <div class="kicker">BAB 4 &middot; TAHAP 4.3 &middot; QUALITY CONTROL</div>
      <h2>Checklist <span class="hl-green">10 Poin</span> Sebelum Taruh di CV &amp; LinkedIn</h2>
      <p class="subtitle">Luangkan 3 menit mengecek daftar ini (tersedia juga di <code>Checklist_Portfolio_10_Poin.md</code>) agar kesan pertamamu sempurna!</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card surface" style="padding:14px 18px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div class="card-title" style="font-size:14.5px; color:#1A73E8;">A. Konten &amp; Kesan Pertama (1–5)</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li><strong>1. HTTPS Aktif:</strong> Terbuka mulus di mode <em>Incognito</em> (0 error 404).</li>
              <li><strong>2. Aturan 6 Detik:</strong> Nama, peran, nilai jual &amp; CTA langsung terlihat.</li>
              <li><strong>3. Nol Teks Palsu:</strong> Bersih dari <em>Lorem Ipsum</em> &amp; nama contoh.</li>
              <li><strong>4. Format P-A-R:</strong> 2–3 proyek jelaskan <em>Masalah &rarr; Aksi &rarr; Hasil</em>.</li>
              <li><strong>5. Privasi Aman:</strong> Tidak memajang nomor pribadi / alamat rumah.</li>
            </ul>
          </div>
        </div>
        <div class="card surface" style="padding:14px 18px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div class="card-title" style="font-size:14.5px; color:#137333;">B. Visual, HP &amp; Teknis (6–10)</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li><strong>6. Semua Gambar Muncul:</strong> Path relatif tepat &amp; tidak gepeng.</li>
              <li><strong>7. Responsif HP:</strong> Cek langsung di HP sendiri (0 scroll samping).</li>
              <li><strong>8. Semua Link Hidup:</strong> Uji klik LinkedIn, GitHub, demo, &amp; email.</li>
              <li><strong>9. Kontras Nyaman:</strong> Teks terbaca jelas di mode terang &amp; gelap.</li>
              <li><strong>10. Judul Tab Rapi:</strong> Tab browser bertuliskan namamu (bukan <code>Document</code>).</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S30 · ULTIMATE SIMULATOR: END-TO-END PORTFOLIO AI STUDIO (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-studio-slide" data-title="4.4 Ultimate — End-to-End Portfolio AI Studio" data-notes="Alokasi waktu: 2.0 menit. Ultimate Simulator: putar perjalanan lengkap 5 tahap membangun website portfolio dari Brief Kosong sampai Link HTTPS Live agar peserta punya gambaran utuh sebelum Hands-On.">
      <div class="kicker">BAB 4 &middot; ULTIMATE SIMULATOR &middot; ALUR END-TO-END</div>
      <h2>End-to-End Portfolio Studio: <span class="hl-green">Brief &rarr; Live HTTPS</span></h2>
      <div style="display:flex; flex-direction:column; gap:10px; flex:1; min-height:0;">
        <div style="display:flex; justify-content:space-between; align-items:center; background:#F8F9FA; border:1px solid #DADCE0; border-radius:11px; padding:7px 12px;">
          <div style="display:flex; gap:6px;">
            <button type="button" class="btn-ui green" id="st-play-btn" onclick="toggleStudioPlay()" style="padding:5px 12px; font-size:11.5px;">&#9654; Play 5 Tahap</button>
            <button type="button" class="btn-ui outline" onclick="stepStudio()" style="padding:5px 10px; font-size:11.5px;">&#9197; +1 Tahap</button>
            <button type="button" class="btn-ui outline" onclick="resetStudio()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
          </div>
          <span id="st-pill" class="pill green" style="font-size:10.5px; padding:3px 10px;">Tahap 5/5 &middot; Portfolio Live di Internet!</span>
        </div>

        <div style="display:grid; grid-template-columns:repeat(5, minmax(0,1fr)); gap:7px;">
          <div class="pipe-node" id="st-n0" onclick="setStudioStep(0)" style="cursor:pointer;"><div class="pn-ttl">1. Brief Diri</div><div class="pn-shp">6 Baris Asli</div></div>
          <div class="pipe-node" id="st-n1" onclick="setStudioStep(1)" style="cursor:pointer;"><div class="pn-ttl">2. R-C-S-D-C</div><div class="pn-shp">Prompt Master</div></div>
          <div class="pipe-node" id="st-n2" onclick="setStudioStep(2)" style="cursor:pointer;"><div class="pn-ttl">3. AI Agent</div><div class="pn-shp">Generate v1</div></div>
          <div class="pipe-node" id="st-n3" onclick="setStudioStep(3)" style="cursor:pointer;"><div class="pn-ttl">4. Polish HP</div><div class="pn-shp">Iterasi &amp; JS</div></div>
          <div class="pipe-node" id="st-n4" onclick="setStudioStep(4)" style="cursor:pointer;"><div class="pn-ttl">5. Deploy</div><div class="pn-shp">HTTPS Live!</div></div>
        </div>

        <div style="display:grid; grid-template-columns:0.95fr 1.05fr; gap:14px; flex:1; min-height:0;">
          <div class="card surface" style="padding:13px 16px; justify-content:space-between;">
            <div>
              <span id="st-badge" class="pill green" style="font-size:10px;">TAHAP 5 · PUBLISH</span>
              <div id="st-ttl" class="card-title" style="margin-top:7px; font-size:15.5px;"></div>
            </div>
            <div id="st-desc" style="font-size:12.6px; color:#3C4043; line-height:1.5;"></div>
            <div id="st-out-pill" class="callout green" style="font-size:11.6px; padding:8px 11px;"></div>
          </div>
          <div class="card surface" style="padding:12px 14px; gap:8px; justify-content:space-between;">
            <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#5F6368;">TRANSFORMASI HALAMAN PORTFOLIO:</div>
            <div id="st-vis" style="flex:1; background:#FFF; border:1.5px solid #DADCE0; border-radius:11px; padding:14px; display:flex; flex-direction:column; justify-content:center; gap:8px;"></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    return slides
