"""Slides 01-26 for Building Website Portfolio with AI: Intro + Parts 1-4 (Chronological 7-Phase Interactive Design Wizard, 2 Architecture Blueprints, 6 High-Impact Simulators · 41.0m)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from _svg_illustrations import (  # noqa: E402
    SVG_QA1_WHY,
    SVG_S03_CHAOS,
    SVG_S03_CONTROLLED,
    SVG_S06_CSS,
    SVG_S06_HTML,
    SVG_S06_JS,
    SVG_S11_STRONG_CARD,
    SVG_S11_WEAK_CARD,
    SVG_S16_THUMBS,
    SVG_S19_FORM_HEADER,
    SVG_S20_STACK_STRIP,
    SVG_S23_STEP1,
    SVG_S23_STEP2,
    SVG_S23_STEP3,
    SVG_S23_STEP4,
    SVG_S27_ASSETS,
    SVG_S27_NDA,
    SVG_S27_PRIVACY,
    SVG_S30_GITHUB,
    SVG_S30_VERCEL_UI,
)
from core.html_shell import make_agenda_goals_slide, make_divider_slide, make_qa_slide  # noqa: E402


def build_teori_slides(footer: str) -> list[str]:
    slides: list[str] = []

    # =========================================================================
    # S01 · COVER (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Cover — Building Website Portfolio with AI" data-notes="Alokasi waktu: 1.0 menit. Opening workshop tunggal 2 jam (45m core theory + 75m live hands-on) Building Website Portfolio with AI memakai alur 7-Phase Interactive Design Wizard hingga live HTTPS di Vercel.">
      <svg viewBox="0 0 960 540" style="position:absolute; inset:0; width:100%; height:100%; pointer-events:none; z-index:0;">
        <circle cx="892" cy="74" r="24" fill="#E6F4EA" stroke="#34A853" stroke-width="2" opacity="0.82"/>
        <circle cx="58" cy="462" r="15" fill="#E8F0FE" stroke="#4285F4" stroke-width="2" opacity="0.8"/>
        <polygon points="894,442 908,468 880,468" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2" opacity="0.84"/>
        <rect x="74" y="54" width="16" height="16" rx="5" transform="rotate(16 82 62)" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.8" opacity="0.72"/>
      </svg>
      <div style="position:relative; z-index:1; display:grid; grid-template-columns:1.15fr 0.85fr; gap:24px; align-items:center; flex:1; min-height:0;">
        <div style="display:flex; flex-direction:column; gap:13px;">
          <div style="display:inline-flex; align-items:center; gap:8px; background:#E6F4EA; border:1px solid #A8DAB5; color:#137333; font-family:var(--font-title); font-size:11px; font-weight:700; letter-spacing:0.8px; padding:5px 12px; border-radius:999px; width:fit-content;">
            <span>HALOTECH WORKSHOP &middot; 1 SESSION &middot; 45m THEORY + 75m HANDS-ON</span>
          </div>
          <h1 style="font-size:clamp(28px,3.1vw,38px); line-height:1.15; letter-spacing:-0.6px; margin:0; color:#202124;">
            <span style="background:linear-gradient(90deg,#1A73E8 0%,#34A853 55%,#B06000 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">Building Website Portfolio</span><br/>with AI (Zero Coding to Live!)
          </h1>
          <div style="height:4px; width:190px; border-radius:999px; background:linear-gradient(90deg,#4285F4 0%,#EA4335 35%,#FBBC04 70%,#34A853 100%);"></div>
          <p style="font-size:14.4px; color:#3C4043; line-height:1.55; margin:0; max-width:535px;">
            Practical workshop 2 jam untuk membangun <strong>website portfolio profesional</strong> pakai AI &mdash; mulai dari menentukan desain &amp; isi, merapikan tampilan di HP, sampai <strong>live gratis di internet</strong>!
          </p>
          <div style="display:flex; align-items:center; gap:10px; margin-top:4px; flex-wrap:wrap;">
            <div style="display:inline-flex; align-items:center; gap:9px; background:#F8F9FA; border:1.4px solid #DADCE0; border-radius:999px; padding:5px 14px 5px 6px;">
              <span style="width:26px; height:26px; border-radius:50%; background:#137333; color:#FFF; font-family:var(--font-title); font-size:11px; font-weight:700; display:grid; place-items:center;">MH</span>
              <span style="font-size:12px; font-weight:600; color:#202124;">Presented by <strong>Muhammad Haerul</strong></span>
            </div>
          </div>
        </div>

        <div class="card surface" style="padding:13px; gap:8px; border-top:5px solid #34A853;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124;">Standar Referensi Portfolio Live</span>
            <span class="pill green" style="font-size:9.5px; padding:2px 8px;">Official Benchmark</span>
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
          <div style="font-family:var(--font-code); font-size:9.4px; color:#202124; background:#FFF; border:1px solid #E0E3E7; border-radius:8px; padding:6px 9px; text-align:center;">
            Pilih Desain &rarr; Isi Data Asli &rarr; Build &amp; Cek HP &rarr; <strong style="color:#137333;">Live HTTPS!</strong>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S02 · AGENDA & LEARNING GOALS (1.5m)
    # =========================================================================
    slides.append(
        make_agenda_goals_slide(
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Paparkan peta 120 menit (1 session tunggal): 45 menit pertama konsep end-to-end 7-Phase Wizard + 2 Architecture Blueprints + 6 simulator utama + kuis 4 opsi; 75 menit kedua full live hands-on eksekusi Phase 1 sampai Phase 7 live HTTPS!",
            steps=[
                ("0", "blue", "Intro, 7-Phase Map & WHY", "5.0m", "Peran pengarah AI, gambaran utuh Phase 1–7, & alasan punya portfolio."),
                ("1", "blue", "Part 1: Web Architecture & 6 Sections", "12.0m", "Arsitektur HTML/CSS/JS -> Vercel, bedah muhammadhaerul.tech, & rumus P-A-R."),
                ("2", "red", "Part 2: Design Thinking & Wizard (P1–P4)", "12.5m", "Arsitektur Design Thinking x Prompt, Weak vs Wizard, 10 Dimensi, Form, APPROVE, & Static Build."),
                ("3", "green", "Part 3: Debug, Mobile 375px & Safety", "7.5m", "Aturan 1 Prompt = 1 Focus, 4 bug tersering, uji HP 375px (F12), & NDA."),
                ("4", "yellow", "Part 4: GitHub, Vercel & Quick Quiz", "8.0m", "Phase 6 GitHub -> Phase 7 Vercel -> 10-Point Checklist -> 4 Quick Quiz."),
                ("5", "green", "Live Hands-On 7 Phases & Wrap-Up", "75.0m", "72m build & deploy your own live portfolio + 3m closing!"),
            ],
            goals=[
                ("Paham Alur End-to-End (7 Phase)", "Terbayang jelas proses dari pilih desain, isi formulir, approve spec, QA, sampai live HTTPS."),
                ("Direct AI via Design Wizard", "Mengarahkan AI Coding Agent menghasilkan static web HTML/CSS/JS bersih tanpa framework rumit."),
                ("Publish Live ke GitHub + Vercel", "Push aman ke GitHub (0 credentials) & deploy gratis HTTPS di Vercel + 10-Point Audit."),
            ],
            rhythm_callout="<strong>Workshop Flow (1 Session &middot; 120m):</strong> <strong>45 mins</strong> core concepts + 6 high-impact simulators + 4-option quiz &rarr; <strong>75 mins</strong> live hands-on 7-Phase sampai pulang bawa <strong>live portfolio link</strong>!",
        )
    )

    # =========================================================================
    # S03 · AI-FIRST MINDSET + PETA 7 PHASE END-TO-END (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Intro — Creative Director Mindset &amp; 7-Phase End-to-End Map" data-notes="Alokasi waktu: 2.0 menit. Luruskan mindset Creative Director lalu klik &amp; jelaskan peta berurutan 7 Phase End-to-End sehingga audiens langsung kebayang seluruh proses dari awal sampai link live di internet.">
      <div class="kicker">INTRO &middot; AI-FIRST WORKFLOW &amp; END-TO-END PROCESS</div>
      <h2>Fokus ke Arah &amp; Kualitas &mdash; Pahami <span class="hl-green">7-Phase End-to-End Flow</span></h2>
      <p class="subtitle">AI membantu menulis kodenya; kamu memimpin <strong>desain, isi asli, dan standar kualitas</strong> lewat 7 tahapan berurutan ini:</p>
      <div style="display:grid; grid-template-columns:repeat(7, minmax(0,1fr)); gap:7px;">
        <div class="card tint-blue phase-step-card is-active" id="s03-p0" onclick="selectIntroPhase(0)" style="padding:8px 7px; gap:3px; text-align:center;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 1</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#174EA6;">Design Selection</div>
          <div style="font-size:9.4px; color:#3C4043;">Pilih 10 dimensi (A–J)</div>
        </div>
        <div class="card tint-red phase-step-card" id="s03-p1" onclick="selectIntroPhase(1)" style="padding:8px 7px; gap:3px; text-align:center;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 2</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#C5221F;">Data Collection</div>
          <div style="font-size:9.4px; color:#3C4043;">Isi Formulir A–C</div>
        </div>
        <div class="card tint-yellow phase-step-card" id="s03-p2" onclick="selectIntroPhase(2)" style="padding:8px 7px; gap:3px; text-align:center;">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 3</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#B06000;">APPROVE Gate</div>
          <div style="font-size:9.4px; color:#3C4043;">Cek Spec &amp; Token</div>
        </div>
        <div class="card tint-blue phase-step-card" id="s03-p3" onclick="selectIntroPhase(3)" style="padding:8px 7px; gap:3px; text-align:center;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 4</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#174EA6;">Static Dev</div>
          <div style="font-size:9.4px; color:#3C4043;">Build HTML/CSS/JS</div>
        </div>
        <div class="card tint-green phase-step-card" id="s03-p4" onclick="selectIntroPhase(4)" style="padding:8px 7px; gap:3px; text-align:center;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 5</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#137333;">QA &amp; Mobile</div>
          <div style="font-size:9.4px; color:#3C4043;">Test HP 375px</div>
        </div>
        <div class="card surface phase-step-card" id="s03-p5" onclick="selectIntroPhase(5)" style="padding:8px 7px; gap:3px; text-align:center; border:1.4px solid #5F6368;">
          <div class="card-top-bar" style="background:#202124;"></div>
          <span class="pill dark" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 6</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#202124;">GitHub Push</div>
          <div style="font-size:9.4px; color:#3C4043;">Commit &amp; Push</div>
        </div>
        <div class="card tint-green phase-step-card" id="s03-p6" onclick="selectIntroPhase(6)" style="padding:8px 7px; gap:3px; text-align:center; border:1.6px solid #34A853;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 7</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#137333;">Vercel Live!</div>
          <div style="font-size:9.4px; color:#3C4043;">Deploy HTTPS</div>
        </div>
      </div>

      <!-- Animated interactive phase flow strip -->
      <div style="display:flex; align-items:center; gap:10px; background:#F8FAFF; border:1.2px solid #C6DAFC; border-radius:9px; padding:6px 12px; margin-top:7px;">
        <span class="pill blue" style="font-size:9px; padding:2px 8px; flex-shrink:0;">KLIK FASE DI ATAS</span>
        <div id="s03-phase-tip" style="font-size:11.5px; color:#202124; line-height:1.35;"><strong>Phase 1 — Design Selection:</strong> AI menuntunmu memilih 10 dimensi desain (A–J) bertahap sebelum menulis kode.</div>
      </div>

      <div class="grid-2" style="margin-top:8px; align-items:stretch; flex:1; min-height:0;">
        <div class="card tint-red" style="padding:13px 16px; gap:14px; justify-content:center;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#C5221F;">&#10005; Kenapa Jangan Langsung Suruh AI Coding?</div>
            <div style="font-size:12px; color:#3C4043; margin-top:4px; line-height:1.45;">Tanpa Phase 1–3, AI menebak warna acak, mengarang proyek fiktif (<em>Lorem Ipsum</em>), atau install React/npm yang bikin pemula stuck!</div>
          </div>
          {SVG_S03_CHAOS}
        </div>
        <div class="card tint-green" style="padding:13px 16px; gap:14px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#137333;">&#10003; Aturan Emas Interactive Design Wizard</div>
            <div style="font-size:12px; color:#3C4043; margin-top:4px; line-height:1.45;">AI <strong>dilarang membuat/mengubah file</strong> sebelum kamu selesai memilih desain (Phase 1), mengisi formulir data (Phase 2), &amp; ketik <strong><code>APPROVE</code></strong> (Phase 3)!</div>
          </div>
          {SVG_S03_CONTROLLED}
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S04 · Q&A #1 (4 OPTIONS · 0.5m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa1",
            qa_num=1,
            kicker="INTRO &middot; QUICK Q&amp;A #1 (WHY PORTFOLIO?)",
            title_html='Warm-Up: Mengapa Kita Perlu <span class="hl-blue">Website Portfolio</span>?',
            question_html="Jika kita sudah punya CV PDF dan akun LinkedIn, mengapa memiliki <strong>Website Portfolio pribadi</strong> tetap sangat penting untuk karier?",
            choices=[
                "A. Hanya relevan untuk programmer atau web developer yang jago coding saja",
                "B. Menampilkan bukti nyata hasil karya, proyek, &amp; personal branding dalam 1 link interaktif 24 jam",
                "C. Untuk menggantikan ijazah dan dokumen lamaran resmi sepenuhnya",
                "D. Karena CV PDF sudah tidak lagi dibaca oleh perusahaan",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B!</strong> CV PDF hanya merangkum riwayat dalam teks singkat, sedangkan <strong>Website Portfolio</strong> menampilkan bukti nyata karyamu (proyek, hasil, visual, &amp; kontak) yang mudah dibuka HR/klien dalam 1 klik &mdash; berlaku untuk <em>semua bidang</em>, bukan cuma IT!",
            vis_q_html=f"""
              {SVG_QA1_WHY}
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124; margin-bottom:7px;">CV PDF vs Website Portfolio</div>
              <div style="display:flex; flex-direction:column; gap:7px;">
                <div class="mini-box" style="background:#F8F9FA; border-color:#DADCE0; font-size:11.6px;"><strong>CV PDF:</strong> Ringkasan teks riwayat &amp; pengalaman (statis 1–2 halaman).</div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.6px;"><strong>Website Portfolio (<code>https://</code>):</strong> Apa nilai tambah terbesarnya?</div>
              </div>
            """,
            vis_a_html=f"""
              {SVG_QA1_WHY}
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333; margin-bottom:7px;">&#10003; 3 Alasan Utama Punya Website Portfolio</div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:left; font-size:11.6px; line-height:1.48;">
                1. <strong>Show, Don&rsquo;t Just Tell:</strong> Bukti nyata proyek &amp; hasil kerja.<br/>
                2. <strong>1 Link Praktis:</strong> Mudah dipasang di CV, LinkedIn, &amp; bio.<br/>
                3. <strong>Untuk Semua Bidang:</strong> Data, Desain, Bisnis, Riset, &amp; Mahasiswa!
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Pemanasan WHY: ajak peserta memilih A/B/C/D lalu tekankan bahwa website portfolio melengkapi CV (Show, Don't Just Tell) dan bermanfaat untuk semua jurusan/bidang.",
            bar_color="blue",
            data_title="Q&A #1 — Mengapa Kita Perlu Website Portfolio",
        )
    )

    # =========================================================================
    # S05 · DIVIDER PART 1 (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-blue",
            kicker="PART 1 &middot; WEB BASICS &amp; PORTFOLIO ANATOMY",
            title="3 Core Layers of Web &amp; 6 Essential Sections",
            description="Paham peran HTML, CSS, dan JavaScript tanpa hafal syntax, plus bedah apa yang dilihat recruiter dalam 6 detik pertama.",
            footer_label=footer,
            data_title="Part 1 — Web Basics &amp; Portfolio Anatomy",
            notes="Alokasi waktu: 0.5 menit. Masuk Part 1 (12.0 menit): pahami 3 lapisan web, arsitektur utuh static portfolio, dan anatomi 6 seksi pemikat HR.",
        )
    )

    # =========================================================================
    # S06 · 3 CORE LAYERS OF A WEBSITE (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.1 3 Core Layers of a Website (HTML5, CSS3, Vanilla JS)" data-notes="Alokasi waktu: 1.5 menit. Jelaskan peran langsung HTML5, CSS3, dan Vanilla JS secara lugas lewat 3 diagram UI, serta kenapa static web murni paling ideal untuk pemula.">
      <div class="kicker">PART 1 &middot; 1.1 &middot; WEB BASICS FOR NON-IT</div>
      <h2>3 Core Layers of a Website: <span class="hl-blue">HTML5</span>, <span class="hl-red">CSS3</span>, &amp; <span class="hl-yellow">Vanilla JS</span></h2>
      <p class="subtitle">Kamu nggak harus hafal sintaks kodenya &mdash; cukup tahu fungsi masing-masing file agar tahu bagian mana yang harus diminta AI perbaiki.</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-blue" style="padding:13px 15px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <span class="pill blue">1. HTML5 (index.html)</span>
            <div class="card-title" style="margin-top:6px;">Structure &amp; Real Content</div>
            <div class="card-body" style="font-size:11.9px; margin-top:4px;">
              <ul>
                <li><strong>Fungsi Utama:</strong> Menyusun kerangka struktur &amp; seluruh konten halaman.</li>
                <li>Mengatur <em>apa yang tampil</em>: judul nama, bio, proyek, foto, &amp; link.</li>
                <li><strong>Sebut ke AI:</strong> Saat mau tambah/edit teks, section, atau tautan.</li>
              </ul>
            </div>
          </div>
          {SVG_S06_HTML}
        </div>
        <div class="card tint-red" style="padding:13px 15px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <span class="pill red">2. CSS3 (style.css)</span>
            <div class="card-title" style="margin-top:6px;">Visual, Tokens &amp; Responsive</div>
            <div class="card-body" style="font-size:11.9px; margin-top:4px;">
              <ul>
                <li><strong>Fungsi Utama:</strong> Mengatur seluruh tampilan visual &amp; tata letak responsif.</li>
                <li>Mengatur warna (CSS variables), font, jarak kartu, &amp; layout HP <code>375px</code>.</li>
                <li><strong>Sebut ke AI:</strong> Saat warna kurang kontras, rapat, atau mobile berantakan.</li>
              </ul>
            </div>
          </div>
          {SVG_S06_CSS}
        </div>
        <div class="card tint-yellow" style="padding:13px 15px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-yellow"></div>
          <div>
            <span class="pill yellow">3. Vanilla JS (script.js)</span>
            <div class="card-title" style="margin-top:6px;">Interaction &amp; Click Actions</div>
            <div class="card-body" style="font-size:11.9px; margin-top:4px;">
              <ul>
                <li><strong>Fungsi Utama:</strong> Menjalankan logika interaksi saat tombol/menu diklik.</li>
                <li>Mengatur Dark Mode, tombol Salin Email, filter proyek, &amp; mobile menu.</li>
                <li><strong>Sebut ke AI:</strong> Saat ingin tombol bereaksi atau menampilkan notifikasi.</li>
              </ul>
            </div>
          </div>
          {SVG_S06_JS}
        </div>
      </div>
      <div class="callout green" style="margin-top:11px;">
        <strong>Kenapa Pure Static (NO React / Next.js / npm / DB)?</strong> Ringan, 0 error install dependency, bisa langsung dibuka klik-ganda <code>index.html</code>, dan 100% gratis deploy ke Vercel!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S07 · SYSTEM ARCHITECTURE OF A PURE STATIC WEB PORTFOLIO (2.5m) ★
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.2 System Architecture — Pure Static Web Portfolio (HTML/CSS/JS to Vercel)" data-notes="Alokasi waktu: 2.5 menit. Bedah dengan tenang arsitektur lengkap static web portfolio dari kiri ke kanan: Source Files (index.html, style.css, script.js, assets/) -> Browser Rendering (HTML Structure + CSS Rules + JS Interactivity) -> Cloud Delivery (GitHub -> Vercel CDN -> Visitor HTTPS).">
      <div class="kicker">PART 1 &middot; 1.2 &middot; TECHNICAL ARCHITECTURE BLUEPRINT</div>
      <h2>System Architecture: <span class="hl-blue">HTML / CSS / JS</span> &rarr; <span class="hl-green">Live Cloud Delivery</span></h2>
      <p class="subtitle">Bagaimana 4 file sederhana di laptopmu bekerja di dalam browser dan terkirim cepat via HTTPS ke seluruh dunia &mdash; <strong>tanpa server rumit &amp; tanpa database!</strong></p>

      <div class="card surface" style="padding:11px 14px; flex:1; min-height:0; justify-content:center; background:#FFFFFF;">
        <svg viewBox="0 0 1060 325" style="width:100%; height:100%; max-height:315px; display:block;" role="img" aria-label="Arsitektur Pure Static Web Portfolio dari Source Files ke Browser hingga Vercel Cloud">
          <defs>
            <marker id="arr-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#1A73E8"/>
            </marker>
            <marker id="arr-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#137333"/>
            </marker>
            <marker id="arr-d" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#5F6368"/>
            </marker>
          </defs>

          <!-- ZONE 1: SOURCE LAYER -->
          <rect x="8" y="8" width="290" height="309" rx="14" fill="#F8FAFF" stroke="#C6DAFC" stroke-width="1.6"/>
          <rect x="8" y="8" width="290" height="32" rx="14" fill="#E8F0FE"/>
          <rect x="8" y="26" width="290" height="14" fill="#E8F0FE"/>
          <text x="153" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.5" font-weight="700" fill="#174EA6">1. SOURCE LAYER (portfolio/)</text>

          <!-- index.html -->
          <rect x="22" y="50" width="262" height="58" rx="10" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.8"/>
          <rect x="22" y="50" width="6" height="58" rx="3" fill="#4285F4"/>
          <text x="38" y="70" font-family="Roboto Mono, monospace" font-size="11.5" font-weight="700" fill="#1A73E8">index.html</text>
          <text x="272" y="70" text-anchor="end" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#174EA6">ENTRY POINT</text>
          <text x="38" y="86" font-family="Roboto, sans-serif" font-size="10" fill="#3C4043">Semantic HTML: &lt;header&gt;, &lt;main&gt;, &lt;section&gt;</text>
          <text x="38" y="100" font-family="Roboto, sans-serif" font-size="9.6" fill="#5F6368">SEO &lt;title&gt;, Open Graph meta, real user data</text>

          <!-- style.css -->
          <rect x="22" y="117" width="262" height="58" rx="10" fill="#FFFFFF" stroke="#EA4335" stroke-width="1.8"/>
          <rect x="22" y="117" width="6" height="58" rx="3" fill="#EA4335"/>
          <text x="38" y="137" font-family="Roboto Mono, monospace" font-size="11.5" font-weight="700" fill="#C5221F">style.css</text>
          <text x="272" y="137" text-anchor="end" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#C5221F">DESIGN TOKENS</text>
          <text x="38" y="153" font-family="Roboto, sans-serif" font-size="10" fill="#3C4043">:root (--color-*, fonts), Flexbox &amp; CSS Grid</text>
          <text x="38" y="167" font-family="Roboto, sans-serif" font-size="9.6" fill="#5F6368">@media (max-width: 768px) + reduced-motion</text>

          <!-- script.js -->
          <rect x="22" y="184" width="262" height="58" rx="10" fill="#FFFFFF" stroke="#FBBC04" stroke-width="1.8"/>
          <rect x="22" y="184" width="6" height="58" rx="3" fill="#FBBC04"/>
          <text x="38" y="204" font-family="Roboto Mono, monospace" font-size="11.5" font-weight="700" fill="#B06000">script.js</text>
          <text x="272" y="204" text-anchor="end" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#B06000">INTERACTIVITY</text>
          <text x="38" y="220" font-family="Roboto, sans-serif" font-size="10" fill="#3C4043">Vanilla JS: Dark Mode + localStorage state</text>
          <text x="38" y="234" font-family="Roboto, sans-serif" font-size="9.6" fill="#5F6368">Copy Email API, Project Filter, Mobile Nav</text>

          <!-- assets/ -->
          <rect x="22" y="251" width="262" height="54" rx="10" fill="#FFFFFF" stroke="#34A853" stroke-width="1.8"/>
          <rect x="22" y="251" width="6" height="54" rx="3" fill="#34A853"/>
          <text x="38" y="271" font-family="Roboto Mono, monospace" font-size="11.5" font-weight="700" fill="#137333">assets/</text>
          <text x="272" y="271" text-anchor="end" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#137333">STATIC MEDIA</text>
          <text x="38" y="287" font-family="Roboto, sans-serif" font-size="10" fill="#3C4043">Lowercase relative paths: foto.jpg, proyek.png</text>
          <text x="38" y="299" font-family="Roboto, sans-serif" font-size="9.5" fill="#5F6368">object-fit: cover + Initial Avatar fallback</text>

          <!-- ARROWS ZONE 1 -> ZONE 2 -->
          <path d="M 284 79 C 312 79, 314 108, 342 108" fill="none" stroke="#1A73E8" stroke-width="2" marker-end="url(#arr-b)"/>
          <path d="M 284 146 C 312 146, 314 134, 342 134" fill="none" stroke="#EA4335" stroke-width="2" marker-end="url(#arr-d)"/>
          <path d="M 284 213 C 312 213, 314 185, 342 185" fill="none" stroke="#B06000" stroke-width="2" marker-end="url(#arr-d)"/>
          <path d="M 284 278 C 312 278, 314 245, 342 245" fill="none" stroke="#137333" stroke-width="2" marker-end="url(#arr-g)"/>

          <!-- ZONE 2: BROWSER RENDERING ENGINE -->
          <rect x="344" y="8" width="332" height="309" rx="14" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.6"/>
          <rect x="344" y="8" width="332" height="32" rx="14" fill="#202124"/>
          <rect x="344" y="26" width="332" height="14" fill="#202124"/>
          <text x="510" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.5" font-weight="700" fill="#FFFFFF">2. BROWSER RUNTIME (ZERO SERVER!)</text>

          <!-- Parse & Combine Box -->
          <rect x="360" y="52" width="300" height="96" rx="10" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.5"/>
          <text x="374" y="72" font-family="Poppins, sans-serif" font-size="11" font-weight="700" fill="#202124">Page Rendering (Structure + Styling)</text>
          <rect x="374" y="81" width="128" height="26" rx="6" fill="#E8F0FE" stroke="#C6DAFC"/>
          <text x="438" y="98" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.6" font-weight="700" fill="#174EA6">HTML Structure</text>
          <text x="510" y="98" text-anchor="middle" font-family="Poppins, sans-serif" font-size="12" font-weight="700" fill="#5F6368">+</text>
          <rect x="520" y="81" width="128" height="26" rx="6" fill="#FCE8E6" stroke="#F6AEA9"/>
          <text x="584" y="98" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.6" font-weight="700" fill="#C5221F">CSS Style Rules</text>
          <text x="510" y="132" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.8" fill="#3C4043">Langsung di-render browser tanpa build / npm!</text>

          <!-- JS Interactivity -->
          <rect x="360" y="159" width="300" height="58" rx="10" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.5"/>
          <text x="374" y="179" font-family="Poppins, sans-serif" font-size="10.8" font-weight="700" fill="#B06000">Browser Interactivity (script.js)</text>
          <text x="374" y="196" font-family="Roboto, sans-serif" font-size="9.8" fill="#3C4043">Click Actions &rarr; Toggle Dark Mode / Copy Email / Filter</text>
          <text x="374" y="209" font-family="Roboto Mono, monospace" font-size="9.2" fill="#5F6368">Zero DB &middot; Zero API Key Exposure &middot; Instant Response</text>

          <!-- Adaptive Viewports -->
          <rect x="360" y="228" width="300" height="77" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
          <text x="374" y="248" font-family="Poppins, sans-serif" font-size="10.8" font-weight="700" fill="#137333">Adaptive Output (Responsive Viewports)</text>
          <rect x="374" y="257" width="84" height="38" rx="6" fill="#FFFFFF" stroke="#A8DAB5"/>
          <text x="416" y="274" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#202124">Desktop</text>
          <text x="416" y="287" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" fill="#1A73E8">1280px (3-Col)</text>
          <rect x="468" y="257" width="84" height="38" rx="6" fill="#FFFFFF" stroke="#A8DAB5"/>
          <text x="510" y="274" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#202124">Tablet</text>
          <text x="510" y="287" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" fill="#B06000">768px (2-Col)</text>
          <rect x="562" y="257" width="86" height="38" rx="6" fill="#FFFFFF" stroke="#34A853" stroke-width="1.4"/>
          <text x="605" y="274" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.5" font-weight="700" fill="#137333">Mobile ★</text>
          <text x="605" y="287" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" fill="#137333">375px (1-Col)</text>

          <!-- ARROW ZONE 2 -> ZONE 3 -->
          <line x1="676" y1="162" x2="722" y2="162" stroke="#137333" stroke-width="2.4" marker-end="url(#arr-g)"/>
          <text x="699" y="152" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#137333">DEPLOY</text>

          <!-- ZONE 3: CLOUD CI/CD DELIVERY -->
          <rect x="726" y="8" width="326" height="309" rx="14" fill="#F4FBF6" stroke="#A8DAB5" stroke-width="1.6"/>
          <rect x="726" y="8" width="326" height="32" rx="14" fill="#E6F4EA"/>
          <rect x="726" y="26" width="326" height="14" fill="#E6F4EA"/>
          <text x="889" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.5" font-weight="700" fill="#137333">3. CLOUD DELIVERY (PHASE 6 &rarr; 7)</text>

          <!-- GitHub -->
          <rect x="744" y="52" width="290" height="66" rx="10" fill="#FFFFFF" stroke="#202124" stroke-width="1.6"/>
          <text x="758" y="72" font-family="Poppins, sans-serif" font-size="11.2" font-weight="700" fill="#202124">Phase 6: GitHub Repository</text>
          <text x="758" y="89" font-family="Roboto Mono, monospace" font-size="9.6" fill="#1A73E8">git commit &rarr; git push origin main</text>
          <text x="758" y="105" font-family="Roboto, sans-serif" font-size="9.5" fill="#5F6368">Version control + .gitignore (0 secrets!)</text>

          <!-- Down arrow -->
          <line x1="889" y1="118" x2="889" y2="142" stroke="#1A73E8" stroke-width="2.2" marker-end="url(#arr-b)"/>
          <text x="900" y="134" font-family="Roboto Mono, monospace" font-size="8.8" font-weight="700" fill="#1A73E8">Auto-Deploy</text>

          <!-- Vercel Edge -->
          <rect x="744" y="146" width="290" height="72" rx="10" fill="#FFFFFF" stroke="#1A73E8" stroke-width="1.8"/>
          <text x="758" y="166" font-family="Poppins, sans-serif" font-size="11.2" font-weight="700" fill="#1A73E8">Phase 7: Vercel Global Edge CDN</text>
          <text x="758" y="183" font-family="Roboto Mono, monospace" font-size="9.5" fill="#137333">Preset: Other &middot; Build: empty &middot; Root: ./</text>
          <text x="758" y="199" font-family="Roboto, sans-serif" font-size="9.5" fill="#5F6368">Free SSL HTTPS + Global fast caching (~30s)</text>

          <!-- Down arrow -->
          <line x1="889" y1="218" x2="889" y2="240" stroke="#137333" stroke-width="2.2" marker-end="url(#arr-g)"/>

          <!-- Visitor / HR -->
          <rect x="744" y="244" width="290" height="61" rx="10" fill="#137333" stroke="#0D652D" stroke-width="1.5"/>
          <text x="889" y="266" text-anchor="middle" font-family="Poppins, sans-serif" font-size="11.5" font-weight="700" fill="#FFFFFF">&#128274; https://namamu.vercel.app</text>
          <text x="889" y="284" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.8" fill="#E6F4EA">Recruiter / Client buka 24/7 di HP &amp; Laptop!</text>
          <text x="889" y="297" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" fill="#A8DAB5">200 OK &middot; Fast Load &middot; Zero Hosting Cost</text>
        </svg>
      </div>

      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:9px;">
        <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.3px; padding:7px 10px;"><strong>Modular Structure:</strong> HTML (isi), CSS (tampilan), JS (aksi) terpisah &rarr; mudah direvisi AI!</div>
        <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:11.3px; padding:7px 10px;"><strong>Zero-Server Safety:</strong> Tidak ada backend/DB yang bisa jebol atau bayar server bulanan.</div>
        <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.3px; padding:7px 10px;"><strong>Auto-Update Loop:</strong> Edit lokal &rarr; <code>git push</code> &rarr; Vercel otomatis perbarui URL live dalam detik!</div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S08 · SIM #1 LIVE TOGGLE HTML / CSS / JS (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-web-slide" data-title="1.3 Simulator #1 — Live Toggle HTML / CSS / JS" data-notes="Alokasi waktu: 2.0 menit. Simulator #1: mainkan sakelar HTML, CSS, dan JS secara live. Klik Coba Dark Mode &amp; Salin Email di mode JS lengkap.">
      <div class="kicker">PART 1 &middot; 1.3 &middot; INTERACTIVE SIMULATOR #1</div>
      <h2>Live Toggle: Efek <span class="hl-blue">HTML</span> + <span class="hl-red">CSS</span> + <span class="hl-yellow">JavaScript</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="card surface sync-card" id="sc-w-html" onclick="setWebMode('html')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">1. HTML Only (Raw Structure)</div>
            <div style="font-size:11.4px; color:#3C4043;">Semua teks &amp; button ada, tapi tampil hitam-putih mentah tanpa layout.</div>
          </div>
          <div class="card surface sync-card" id="sc-w-css" onclick="setWebMode('css')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F;">2. HTML + CSS (Modern Styling)</div>
            <div style="font-size:11.4px; color:#3C4043;">Langsung berubah jadi clean card dengan font modern, warna rapi, &amp; spacing lega!</div>
          </div>
          <div class="card surface sync-card" id="sc-w-js" onclick="setWebMode('js')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">3. HTML + CSS + JS (Interactive!)</div>
            <div style="font-size:11.4px; color:#3C4043;">Klik <strong>Dark Mode</strong> dan <strong>Salin Email</strong> di preview kanan &mdash; langsung bereaksi!</div>
          </div>
          <div class="sim-bar">
            <button type="button" class="btn-ui outline" id="wb-btn-html" onclick="setWebMode('html')" style="padding:5px 10px; font-size:11px;">HTML Only</button>
            <button type="button" class="btn-ui outline" id="wb-btn-css" onclick="setWebMode('css')" style="padding:5px 10px; font-size:11px;">+ CSS</button>
            <button type="button" class="btn-ui green" id="wb-btn-js" onclick="setWebMode('js')" style="padding:5px 10px; font-size:11px;">+ JS Full</button>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Live Portfolio Card Preview</span>
            <span id="wb-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Active: HTML + CSS + JS</span>
          </div>
          <div id="wb-preview" style="flex:1; border:1.5px solid #DADCE0; border-radius:12px; padding:18px; background:#FFFFFF; transition:all 0.25s; display:flex; flex-direction:column; justify-content:center;"></div>
          <div id="wb-note" class="callout green" style="font-size:11.6px; padding:7px 11px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S09 · THE 6-SECOND RULE (muhammadhaerul.tech) (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.4 The 6-Second Rule (Above the Fold)" data-notes="Alokasi waktu: 1.5 menit. Bedah studi kasus nyata Hero muhammadhaerul.tech untuk menjelaskan 4 elemen wajib di layar pertama sebelum scroll.">
      <div class="kicker">PART 1 &middot; 1.4 &middot; RECRUITER FIRST IMPRESSION</div>
      <h2>The <span class="hl-blue">6-Second Rule</span> (<em>Above the Fold</em>)</h2>
      <p class="subtitle">Visitor memutuskan lanjut scroll atau close tab dalam beberapa detik awal. Pastikan <strong>4 core elements</strong> ini langsung kebaca di layar pertama!</p>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="card surface" style="padding:13px 16px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">Real Case Study: Hero <code>muhammadhaerul.tech</code></span>
            <span class="pill green" style="font-size:9.5px; padding:2px 8px;">4/4 Criteria Pass</span>
          </div>
          <div style="border:1.5px solid #4285F4; border-radius:11px; overflow:hidden; background:#FFF;">
            <img src="assets/P01/ref_haerul_hero.png" alt="Contoh Hero Section muhammadhaerul.tech" style="width:100%; height:228px; object-fit:cover; object-position:top center; display:block;" />
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:7px; font-size:11.2px;">
            <div class="mini-box" style="padding:6px 9px; background:#E8F0FE; border-color:#C6DAFC;"><strong>1. Role &amp; Positioning:</strong> <em>AI Full-Stack Specialist</em> + 1 kalimat aksi konkret.</div>
            <div class="mini-box" style="padding:6px 9px; background:#E6F4EA; border-color:#A8DAB5;"><strong>2. CTA + Real Proof:</strong> <code>View my work</code>, ikon sosial, &amp; metrik nyata.</div>
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">CARA MENIRU POLA INI UNTUK PEMULA</span>
          <div style="display:flex; flex-direction:column; gap:8px; flex:1; justify-content:center;">
            <div class="mini-box"><strong>1. Specific Role:</strong> Belum kerja? Tulis target karier / bidang fokusmu (mis. <em>Junior Data Analyst</em>).</div>
            <div class="mini-box"><strong>2. Strong Tagline:</strong> Hindari <em>&ldquo;Selamat datang di web saya&rdquo;</em> &mdash; tulis value yang kamu bawa!</div>
            <div class="mini-box"><strong>3. Honest Proof:</strong> Pakai fakta asli saja (<strong>jangan mengarang angka</strong> atau statistik palsu!).</div>
            <div class="mini-box"><strong>4. Clear Primary CTA:</strong> Tombol <code>View Projects</code> + link LinkedIn/GitHub/Email 1-klik.</div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S10 · SIM #2 BREAKDOWN 6 ESSENTIAL SECTIONS (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-sec-slide" data-title="1.5 Simulator #2 — Breakdown 6 Essential Sections" data-notes="Alokasi waktu: 2.0 menit. Simulator #2: klik tiap blok wireframe portfolio (Hero, About, Skills, Projects, Experience/Certs, Contact CTA) untuk membedah isi ideal dan referensinya di muhammadhaerul.tech.">
      <div class="kicker">PART 1 &middot; 1.5 &middot; INTERACTIVE SIMULATOR #2</div>
      <h2>Breakdown <span class="hl-blue">6 Essential Sections</span> in 1 Portfolio Page</h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div class="card surface" style="padding:11px 13px; gap:6px; justify-content:space-between;">
          <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#5F6368;">CLICK SECTION IN WIREFRAME TO INSPECT:</div>
          <div style="display:flex; flex-direction:column; gap:6px; flex:1;" id="sec-wireframe">
            <button type="button" class="wf-btn active" id="wf-0" onclick="setSecIdx(0)"><span>1. Hero Section</span><span class="wf-tag">6-sec scan</span></button>
            <button type="button" class="wf-btn" id="wf-1" onclick="setSecIdx(1)"><span>2. About / Profile</span><span class="wf-tag">Max 3 sentences</span></button>
            <button type="button" class="wf-btn" id="wf-2" onclick="setSecIdx(2)"><span>3. Core Skills</span><span class="wf-tag">Category badges</span></button>
            <button type="button" class="wf-btn" id="wf-3" onclick="setSecIdx(3)"><span>4. Featured Projects</span><span class="wf-tag">Core proof ★</span></button>
            <button type="button" class="wf-btn" id="wf-4" onclick="setSecIdx(4)"><span>5. Experience &amp; Certs</span><span class="wf-tag">Credibility</span></button>
            <button type="button" class="wf-btn" id="wf-5" onclick="setSecIdx(5)"><span>6. Contact &amp; CTA</span><span class="wf-tag">Next action</span></button>
          </div>
          <div style="display:flex; gap:6px;">
            <button type="button" class="btn-ui green" id="sec-play-btn" onclick="toggleSecPlay()" style="padding:5px 10px; font-size:11px;">&#9654; Play Tour</button>
            <button type="button" class="btn-ui outline" onclick="stepSec()" style="padding:5px 10px; font-size:11px;">&#9197; Next</button>
          </div>
        </div>
        <div class="card surface" style="padding:14px 18px; gap:11px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span id="sec-title" style="font-family:var(--font-title); font-size:17px; font-weight:700; color:#1A73E8;">1. Hero Section</span>
            <span id="sec-pill" class="pill blue" style="font-size:10px; padding:2px 9px;">Section 1 / 6</span>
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
    # S11 · PROJECT STORYTELLING P-A-R + NDA DUMMY DATA (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.6 Project Storytelling (P-A-R) &amp; Handling Private Work" data-notes="Alokasi waktu: 2.0 menit. Ajarkan rumus Problem -> Action -> Result lewat perbandingan kartu Before vs After serta aturan penting proyek kantor ber-NDA (pakai data dummy / agregat tanpa membocorkan rahasia perusahaan).">
      <div class="kicker">PART 1 &middot; 1.6 &middot; PROJECT STORYTELLING</div>
      <h2>Cara Menulis Proyek: Rumus <span class="hl-green">P &rarr; A &rarr; R</span></h2>
      <p class="subtitle">Jangan cuma taruh judul proyek! Pakai 3 kalimat ringkas: <strong>Problem</strong> (masalah), <strong>Action</strong> (solusi &amp; tools), &amp; <strong>Result</strong> (dampak nyata).</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-red" style="padding:15px 17px; gap:14px; justify-content:center;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">&#10005; WEAK EXAMPLE (TERLALU SINGKAT)</span>
          {SVG_S11_WEAK_CARD}
          <div class="mini-box" style="background:#FFF; border-color:#F6AEA9; font-size:12.2px; line-height:1.48; padding:11px 13px;">
            <strong style="color:#C5221F;">Kenapa kurang kuat?</strong> Recruiter tidak tahu seberapa kompleks masalahnya, arsitektur solusinya, maupun dampak bisnisnya &mdash; mudah dilewati dalam 2 detik!
          </div>
        </div>
        <div class="card tint-green" style="padding:15px 17px; gap:14px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">&#10003; STRONG EXAMPLE (FORMAT P &rarr; A &rarr; R)</span>
          {SVG_S11_STRONG_CARD}
          <div class="callout yellow" style="font-size:11.8px; padding:10px 12px; line-height:1.45;">
            <strong>Proyek Kantor / NDA?</strong> Tulis &ldquo;Link demo: private&rdquo; atau buat versi demo memakai <strong>data dummy / sintetis</strong> &mdash; jangan pernah bocorkan data rahasia atau mengarang angka dampak!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S12 · DIVIDER PART 2: 7-PHASE INTERACTIVE DESIGN WIZARD (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-red",
            kicker="PART 2 &middot; DESIGN THINKING &amp; 7-PHASE WIZARD (PHASE 1–4)",
            title="Phase 1 &rarr; Phase 4: Design, Data, Approve &amp; Build",
            description="Mengubah AI dari code generator sekali jalan menjadi Interactive Design Wizard yang menuntunmu memilih desain, mengisi formulir data, lalu menyetujui spesifikasi sebelum 1 baris kode pun ditulis!",
            footer_label=footer,
            data_title="Part 2 — Design Thinking &amp; 7-Phase Wizard (P1–P4)",
            notes="Alokasi waktu: 0.5 menit. Masuk Part 2 (12.5 menit): arsitektur Design Thinking x Prompt, bukti live Weak vs Wizard, Phase 1–3, Live Spec Builder, dan Phase 4 Static Build.",
        )
    )

    # =========================================================================
    # S13 · 2.1 DESIGN THINKING × PROMPT ARCHITECTURE (2.5m) ★
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.1 Architecture — Design Thinking &times; Prompt Engineering Stack" data-notes="Alokasi waktu: 2.5 menit. Bedah arsitektur dua lapis dengan tenang: (Atas) 5 tahap Design Thinking (Empathize, Define, Ideate, Prototype, Test) yang dipetakan 1-ke-1 ke 7 Phase Wizard, dan (Bawah) 5 lapis arsitektur Prompt (Role -> Workflow Rules -> Design Contract -> Real User Data -> QA &amp; Deploy Spec) yang bikin output AI konsisten.">
      <div class="kicker">PART 2 &middot; 2.1 &middot; DESIGN THINKING &times; PROMPT ARCHITECTURE</div>
      <h2>Architecture: <span class="hl-red">Design Thinking</span> &times; <span class="hl-blue">Prompt Engineering Stack</span></h2>
      <p class="subtitle">Kenapa 7-Phase Wizard kita sangat rapi? Karena ia menggabungkan <strong>alur Design Thinking manusia</strong> di atas dengan <strong>arsitektur Prompt 5 lapis</strong> di bawah!</p>

      <div class="card surface" style="padding:10px 14px; flex:1; min-height:0; justify-content:center; background:#FFFFFF;">
        <svg viewBox="0 0 1060 328" style="width:100%; height:100%; max-height:318px; display:block;" role="img" aria-label="Arsitektur Design Thinking dipetakan ke 7 Phase Wizard dan 5 Lapis Prompt Engineering">
          <defs>
            <marker id="dt-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#5F6368"/>
            </marker>
            <marker id="dt-arr-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#137333"/>
            </marker>
            <marker id="dt-arr-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
              <path d="M 0 1 L 10 5 L 0 9 z" fill="#EA4335"/>
            </marker>
          </defs>

          <!-- TOP BAND: DESIGN THINKING PIPELINE -->
          <rect x="8" y="6" width="1044" height="148" rx="13" fill="#F8FAFF" stroke="#C6DAFC" stroke-width="1.5"/>
          <text x="24" y="25" font-family="Poppins, sans-serif" font-size="10.8" font-weight="700" fill="#174EA6">LAYER A &middot; DESIGN THINKING LOOP (HUMAN-CENTERED WORKFLOW &harr; 7-PHASE WIZARD)</text>

          <!-- 5 Design Thinking Nodes -->
          <!-- 1. Empathize -->
          <rect x="24" y="36" width="184" height="82" rx="10" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.8"/>
          <rect x="24" y="36" width="184" height="22" rx="10" fill="#E8F0FE"/>
          <text x="116" y="51" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.2" font-weight="700" fill="#174EA6">1. EMPATHIZE</text>
          <text x="116" y="72" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.6" font-weight="700" fill="#202124">Target HR &amp; 6-Sec Scan</text>
          <text x="116" y="87" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.2" fill="#5F6368">Pahami kebutuhan audiens</text>
          <text x="116" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" font-weight="700" fill="#1A73E8">&rarr; Phase 2: Data Form</text>

          <line x1="208" y1="77" x2="229" y2="77" stroke="#5F6368" stroke-width="1.8" marker-end="url(#dt-arr)"/>

          <!-- 2. Define -->
          <rect x="232" y="36" width="184" height="82" rx="10" fill="#FFFFFF" stroke="#EA4335" stroke-width="1.8"/>
          <rect x="232" y="36" width="184" height="22" rx="10" fill="#FCE8E6"/>
          <text x="324" y="51" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.2" font-weight="700" fill="#C5221F">2. DEFINE</text>
          <text x="324" y="72" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.6" font-weight="700" fill="#202124">Style, Palette &amp; Tokens</text>
          <text x="324" y="87" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.2" fill="#5F6368">Kunci 10 dimensi A–J</text>
          <text x="324" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" font-weight="700" fill="#C5221F">&rarr; Phase 1: Design A–J</text>

          <line x1="416" y1="77" x2="437" y2="77" stroke="#5F6368" stroke-width="1.8" marker-end="url(#dt-arr)"/>

          <!-- 3. Ideate -->
          <rect x="440" y="36" width="184" height="82" rx="10" fill="#FFFFFF" stroke="#FBBC04" stroke-width="1.8"/>
          <rect x="440" y="36" width="184" height="22" rx="10" fill="#FEF7E0"/>
          <text x="532" y="51" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.2" font-weight="700" fill="#B06000">3. IDEATE &amp; ALIGN</text>
          <text x="532" y="72" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.6" font-weight="700" fill="#202124">Spec &amp; REVISE Loop</text>
          <text x="532" y="87" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.2" fill="#5F6368">Cek 7 CSS tokens + layout</text>
          <text x="532" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" font-weight="700" fill="#B06000">&rarr; Phase 3: APPROVE Gate</text>

          <line x1="624" y1="77" x2="645" y2="77" stroke="#5F6368" stroke-width="1.8" marker-end="url(#dt-arr)"/>

          <!-- 4. Prototype -->
          <rect x="648" y="36" width="184" height="82" rx="10" fill="#FFFFFF" stroke="#4285F4" stroke-width="1.8"/>
          <rect x="648" y="36" width="184" height="22" rx="10" fill="#E8F0FE"/>
          <text x="740" y="51" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.2" font-weight="700" fill="#174EA6">4. PROTOTYPE</text>
          <text x="740" y="72" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.6" font-weight="700" fill="#202124">Pure Static Build v1</text>
          <text x="740" y="87" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.2" fill="#5F6368">HTML5 + CSS3 + Vanilla JS</text>
          <text x="740" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" font-weight="700" fill="#1A73E8">&rarr; Phase 4: Static Dev</text>

          <line x1="832" y1="77" x2="853" y2="77" stroke="#137333" stroke-width="1.8" marker-end="url(#dt-arr-g)"/>

          <!-- 5. Test & Ship -->
          <rect x="856" y="36" width="180" height="82" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
          <rect x="856" y="36" width="180" height="22" rx="10" fill="#34A853"/>
          <text x="946" y="51" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">5. TEST &amp; DEPLOY</text>
          <text x="946" y="72" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.6" font-weight="700" fill="#137333">QA 375px &rarr; Live HTTPS</text>
          <text x="946" y="87" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.2" fill="#202124">WCAG, Console, Deploy</text>
          <text x="946" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" font-weight="700" fill="#137333">&rarr; Phase 5, 6 &amp; 7 Live!</text>

          <!-- Feedback Iteration Loop Arrow -->
          <path d="M 946 118 L 946 139 L 532 139 L 532 121" fill="none" stroke="#EA4335" stroke-width="1.6" stroke-dasharray="5,3" marker-end="url(#dt-arr-r)"/>
          <rect x="652" y="129" width="210" height="17" rx="8" fill="#FCE8E6" stroke="#F6AEA9"/>
          <text x="757" y="141" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" font-weight="700" fill="#C5221F">Iteration Loop: 1 Prompt = 1 Focus</text>

          <!-- BOTTOM BAND: 5-LAYER PROMPT ARCHITECTURE -->
          <rect x="8" y="164" width="1044" height="158" rx="13" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.5"/>
          <text x="24" y="183" font-family="Poppins, sans-serif" font-size="10.8" font-weight="700" fill="#202124">LAYER B &middot; 5-LAYER PROMPT ENGINEERING ARCHITECTURE (INSIDE THE INTERACTIVE DESIGN WIZARD)</text>

          <!-- 5 Stacked/Horizontal Prompt Layers feeding AI Agent -->
          <rect x="24" y="194" width="142" height="114" rx="10" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
          <text x="95" y="213" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10" font-weight="700" fill="#174EA6">1. SYSTEM ROLE</text>
          <text x="95" y="232" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">AI Web Designer,</text>
          <text x="95" y="246" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">UI/UX Specialist,</text>
          <text x="95" y="260" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">&amp; Frontend Dev</text>
          <text x="95" y="294" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.5" fill="#1A73E8">Sets Expert Tone</text>

          <rect x="176" y="194" width="154" height="114" rx="10" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.6"/>
          <text x="253" y="213" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10" font-weight="700" fill="#C5221F">2. WORKFLOW RULES</text>
          <text x="253" y="232" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">Strict Order P1&rarr;P7,</text>
          <text x="253" y="246" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">Confirm Gate APPROVE,</text>
          <text x="253" y="260" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">No React/npm/DB,</text>
          <text x="253" y="274" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">0 Fake Statistics</text>
          <text x="253" y="294" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.5" fill="#C5221F">Prevents Chaos</text>

          <rect x="340" y="194" width="154" height="114" rx="10" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>
          <text x="417" y="213" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10" font-weight="700" fill="#B06000">3. DESIGN CONTRACT</text>
          <text x="417" y="232" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">10 Dimensions A–J,</text>
          <text x="417" y="246" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">7 Explicit --color-*</text>
          <text x="417" y="260" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">HEX Tokens, Font</text>
          <text x="417" y="274" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">Scale &amp; Motion Rules</text>
          <text x="417" y="294" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.5" fill="#B06000">Locks Visual UI</text>

          <rect x="504" y="194" width="154" height="114" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
          <text x="581" y="213" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10" font-weight="700" fill="#137333">4. REAL USER DATA</text>
          <text x="581" y="232" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">Formulir Data A–C:</text>
          <text x="581" y="246" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">Real Bio, P-A-R</text>
          <text x="581" y="260" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">Projects, NDA Dummy,</text>
          <text x="581" y="274" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">&amp; 0 Credentials</text>
          <text x="581" y="294" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.5" fill="#137333">100% Authentic</text>

          <rect x="668" y="194" width="154" height="114" rx="10" fill="#FFFFFF" stroke="#202124" stroke-width="1.6"/>
          <text x="745" y="213" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10" font-weight="700" fill="#202124">5. QA &amp; DEPLOY SPEC</text>
          <text x="745" y="232" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">10-Point QA Audit,</text>
          <text x="745" y="246" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">GitHub Safe Push,</text>
          <text x="745" y="260" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">Vercel Preset Other,</text>
          <text x="745" y="274" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.3" fill="#202124">&amp; Final Report</text>
          <text x="745" y="294" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.5" fill="#5F6368">Verified Output</text>

          <!-- Arrow -> AI Coding Agent Output -->
          <line x1="822" y1="251" x2="848" y2="251" stroke="#137333" stroke-width="2.4" marker-end="url(#dt-arr-g)"/>

          <rect x="854" y="194" width="182" height="114" rx="12" fill="#202124" stroke="#34A853" stroke-width="2"/>
          <text x="945" y="218" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.8" font-weight="700" fill="#81C995">AI CODING AGENT</text>
          <text x="945" y="238" text-anchor="middle" font-family="Roboto, sans-serif" font-size="9.5" fill="#E8EAED">Consistent &amp; Clean</text>
          <text x="945" y="254" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.3" fill="#FDD663">index.html + style.css</text>
          <text x="945" y="269" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.3" fill="#8AB4F8">+ script.js + assets/</text>
          <rect x="874" y="280" width="142" height="20" rx="10" fill="#137333"/>
          <text x="945" y="293.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="9.2" font-weight="700" fill="#FFFFFF">&#10003; Production Ready!</text>
        </svg>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S14 · 2.2 SIM #3 PROMPT LAB: WEAK VS WIZARD (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-prompt-slide" data-title="2.2 Simulator #3 — Prompt Lab: Weak vs Interactive Wizard" data-notes="Alokasi waktu: 1.5 menit. Simulator #3: bandingkan langsung output AI dari weak 1-line prompt vs 7-Phase Interactive Design Wizard agar audiens langsung lihat bedanya sebelum masuk detail Phase 1–4.">
      <div class="kicker">PART 2 &middot; 2.2 &middot; INTERACTIVE SIMULATOR #3</div>
      <h2>Prompt Lab: <span class="hl-red">Weak Prompt</span> vs <span class="hl-green">7-Phase Design Wizard</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:9px;">
          <div class="card tint-red sync-card" id="sc-pr-weak" onclick="setPromptLab('weak')" style="padding:11px 14px; gap:5px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F;">&#10005; Mode 1: Weak 1-Line Prompt</div>
            <div style="font-family:var(--font-code); font-size:10.5px; background:#FFF; border:1px solid #FAD2CF; border-radius:7px; padding:7px 9px; color:#202124;">&ldquo;Buatin website portfolio dong buat aku.&rdquo;</div>
            <div style="font-size:11.2px; color:#3C4043;">No style tokens, no real form data, no approval gate, no static constraints.</div>
          </div>
          <div class="card tint-green sync-card" id="sc-pr-strong" onclick="setPromptLab('strong')" style="padding:11px 14px; gap:5px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">&#10003; Mode 2: Interactive Design Wizard</div>
            <div style="font-family:var(--font-code); font-size:10.1px; background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:7px 9px; color:#202124;">Phase 1 (A–J) &rarr; Phase 2 (Formulir Data) &rarr; Phase 3 (CSS Tokens + APPROVE) &rarr; Phase 4 (Pure HTML/CSS/JS)</div>
          </div>
          <div class="sim-bar">
            <button type="button" class="btn-ui outline" id="pl-btn-weak" onclick="setPromptLab('weak')" style="padding:5px 11px; font-size:11px;">1. Weak Output</button>
            <button type="button" class="btn-ui green" id="pl-btn-strong" onclick="setPromptLab('strong')" style="padding:5px 11px; font-size:11px;">2. Wizard Output</button>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">AI Output Comparison</span>
            <span id="pl-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Quality Score: 96 / 100</span>
          </div>
          <div id="pl-preview" style="flex:1; background:#FFF; border:1.5px solid #DADCE0; border-radius:11px; padding:14px; display:flex; flex-direction:column; justify-content:center; gap:9px;"></div>
          <div class="kpi-strip" style="grid-template-columns:repeat(4,1fr);">
            <div class="kpi-mini"><div class="k-num" id="pl-k1" style="font-size:14px;">98%</div><div class="k-lbl">Real Data</div></div>
            <div class="kpi-mini"><div class="k-num" id="pl-k2" style="font-size:14px;">95%</div><div class="k-lbl">Design Spec</div></div>
            <div class="kpi-mini"><div class="k-num" id="pl-k3" style="font-size:14px;">96%</div><div class="k-lbl">Mobile Ready</div></div>
            <div class="kpi-mini"><div class="k-num" id="pl-k4" style="font-size:14px;">95%</div><div class="k-lbl">Deploy Ready</div></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S15 · 2.3 PHASE 1 DETAIL: 10 DIMENSI DESIGN SELECTION A-J (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.3 Phase 1 Detail — 10 Dimensi Design Selection (A–J)" data-notes="Alokasi waktu: 1.5 menit. Fokus sorot 3 dimensi paling menentukan (A. Website Style, B. Color Palette, D. Layout) dan sampaikan bahwa 7 dimensi sisanya akan ditanyakan santai satu per satu oleh AI saat Hands-On Step 1.">
      <div class="kicker">PART 2 &middot; 2.3 &middot; PHASE 1 — DESIGN SELECTION (A–J)</div>
      <h2>Phase 1: <span class="hl-blue">10 Dimensi Desain</span> yang Dipilih Bersama AI</h2>
      <p class="subtitle">Di Phase 1, AI Wizard akan memandumu memilih 10 aspek ini satu per satu secara santai (cukup fokus ke <strong>Style, Palette, &amp; Layout</strong> dulu):</p>
      <div style="display:grid; grid-template-columns:repeat(5, minmax(0,1fr)); gap:8px; flex:1; min-height:0;">
        <div class="card tint-blue dim-card" id="dim-A" onclick="selectDimCard('A')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar bar-blue"></div>
          {SVG_S16_THUMBS["A"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#174EA6;">A. Website Style (10)</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">Clean Minimal, Editorial, Dark Cinematic, Corporate, Neo-Brutalist, Soft...</div>
        </div>
        <div class="card tint-green dim-card" id="dim-B" onclick="selectDimCard('B')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          {SVG_S16_THUMBS["B"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#137333;">B. Color Palette (10)</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">Monochrome, Midnight Blue, Forest Green, Ocean Blue, Purple, Custom HEX.</div>
        </div>
        <div class="card tint-yellow dim-card" id="dim-C" onclick="selectDimCard('C')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar bar-yellow"></div>
          {SVG_S16_THUMBS["C"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#B06000;">C. Typography (7)</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">Modern Sans, Geometric, Editorial, Technical (Mono), Serif (+ fallback!).</div>
        </div>
        <div class="card tint-red dim-card" id="dim-D" onclick="selectDimCard('D')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar bar-red"></div>
          {SVG_S16_THUMBS["D"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#C5221F;">D. Layout (7)</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">Centered Hero, Split Hero, Left-Aligned Editorial, Bento Grid, Sidebar.</div>
        </div>
        <div class="card surface dim-card" id="dim-E" onclick="selectDimCard('E')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar" style="background:#202124;"></div>
          {SVG_S16_THUMBS["E"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#202124;">E. Personality (8)</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">Minimal, Elegant, Bold, Futuristic, Playful, Data-Inspired (0 fake stats!).</div>
        </div>
        <div class="card surface dim-card" id="dim-F" onclick="selectDimCard('F')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar bar-blue"></div>
          {SVG_S16_THUMBS["F"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#174EA6;">F. Components</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">Card (Flat/Border/Soft/Glass), Button (Solid/Outline/Pill), Radius, Icon.</div>
        </div>
        <div class="card surface dim-card" id="dim-G" onclick="selectDimCard('G')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          {SVG_S16_THUMBS["G"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#137333;">G. Animation</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">None / Subtle / Smooth / Expressive &mdash; ringan &amp; <code>reduced-motion</code>!</div>
        </div>
        <div class="card surface dim-card" id="dim-H" onclick="selectDimCard('H')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar bar-yellow"></div>
          {SVG_S16_THUMBS["H"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#B06000;">H. Profile Image</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">Circular, Rounded, Square, atau Initial Avatar / No Photo (0 foto palsu!).</div>
        </div>
        <div class="card surface dim-card" id="dim-I" onclick="selectDimCard('I')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar bar-red"></div>
          {SVG_S16_THUMBS["I"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#C5221F;">I. Project View</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">Grid Cards, Bento Grid, Featured Project, Alternating Rows, Compact List.</div>
        </div>
        <div class="card tint-green dim-card" id="dim-J" onclick="selectDimCard('J')" style="padding:10px 10px; gap:7px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          {SVG_S16_THUMBS["J"]}
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#137333;">J. Extras</div>
          <div style="font-size:9.9px; color:#3C4043; line-height:1.35;">Light / Dark / Both, Bahasa (ID / EN / Bilingual), Sticky / Fixed Navbar.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S16 · 2.4 PHASE 2 FORMULIR DATA & PHASE 3 APPROVAL GATE (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.4 Phase 2 Formulir Data &amp; Phase 3 Approval Gate" data-notes="Alokasi waktu: 2.5 menit. Jelaskan isi Formulir Data Portofolio (A Personal, B Proyek, C Tambahan) di Phase 2 lalu demo klik interaktif tombol APPROVE, REVISE, dan RESET di Phase 3.">
      <div class="kicker">PART 2 &middot; 2.4 &middot; PHASE 2 (DATA FORM) &amp; PHASE 3 (APPROVAL GATE)</div>
      <h2>Phase 2 <span class="hl-blue">Formulir Data</span> &rarr; Phase 3 <span class="hl-green">APPROVE Gate</span></h2>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card surface" style="padding:15px 17px; gap:11px; justify-content:center;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">PHASE 2 &middot; FORMULIR DATA PORTOFOLIO (A–C)</span>
          {SVG_S19_FORM_HEADER}
          <div style="display:flex; flex-direction:column; gap:10px;">
            <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:12.1px; padding:11px 13px;">
              <strong>A. Data Personal:</strong> Nama, Profesi/Target Karier, Domisili (opsional), Tagline, Bio singkat, Pendidikan, Experience, Skills, Bahasa, Kontak, Foto.
            </div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:12.1px; padding:11px 13px;">
              <strong>B. Data Proyek (Min. 2–3):</strong> Nama, Masalah/Latar Belakang, Solusi, Tools, Hasil/Dampak nyata, Link Demo/Repo (atau data dummy untuk proyek kantor).
            </div>
            <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:12.1px; padding:11px 13px;">
              <strong>C. Info Tambahan:</strong> Target portofolio (kerja/freelance/branding), target audiens, &amp; CV referensi. <strong>0 password / API key!</strong>
            </div>
          </div>
        </div>
        <div class="card tint-green" style="padding:15px 17px; gap:12px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill green">PHASE 3 &middot; CONFIRMATION GATE</span>
            <span style="font-family:var(--font-title); font-size:10px; font-weight:700; color:#137333;">KLIK TOMBOL UNTUK SIMULASI</span>
          </div>
          <div style="font-size:12.3px; color:#202124;">Sebelum menulis 1 baris kode pun, AI menampilkan <strong>Design Spec</strong> lengkap:</div>
          <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; font-family:var(--font-code); font-size:10.8px; line-height:1.5; padding:11px 13px;">
            --color-background, --color-surface, --color-primary,<br/>
            --color-accent, --color-text, --color-muted, --color-border<br/>
            + Heading/Body Font, Scale, Section Order &amp; Interactive List
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px;">
            <button type="button" id="gate-btn-approve" class="gate-btn is-active" onclick="setGateSim('approve')" style="background:#137333; color:#FFF;">APPROVE<br/><span style="font-weight:400; font-size:9.6px;">Mulai Phase 4</span></button>
            <button type="button" id="gate-btn-revise" class="gate-btn" onclick="setGateSim('revise')" style="background:#FEF7E0; border-color:#FBBC04; color:#B06000;">REVISE<br/><span style="font-weight:400; font-size:9.6px;">Ubah 1 poin</span></button>
            <button type="button" id="gate-btn-reset" class="gate-btn" onclick="setGateSim('reset')" style="background:#FCE8E6; border-color:#EA4335; color:#C5221F;">RESET<br/><span style="font-weight:400; font-size:9.6px;">Ulang Phase 1</span></button>
          </div>
          <div id="gate-sim-out" class="callout green" style="font-size:12px; padding:11px 13px; line-height:1.46;">
            <strong>&#10003; APPROVE Dipilih:</strong> Design Spec &amp; 7 CSS Tokens terkunci! AI Coding Agent resmi membuka <strong>Phase 4</strong> dan mulai membuat <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code>.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S17 · 2.5 SIM #4 INTERACTIVE DESIGN WIZARD SPEC BUILDER (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-builder-slide" data-title="2.5 Simulator #4 — Interactive Design Spec &amp; Prompt Builder" data-notes="Alokasi waktu: 2.5 menit. Simulator #4: lihat langsung hasil gabungan Phase 1 sampai Phase 3 secara live — pilih Website Style, Color Palette, &amp; Layout untuk menghasilkan Design Specification + 7 CSS Color Tokens siap APPROVE &amp; salin!">
      <div class="kicker">PART 2 &middot; 2.5 &middot; INTERACTIVE SIMULATOR #4 (LIVE PHASE 1 &rarr; PHASE 3 SPEC)</div>
      <h2>Interactive <span class="hl-blue">Design Spec &amp; Prompt Builder</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div class="card surface" style="padding:12px 14px; gap:9px; justify-content:space-between;">
          <div>
            <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#1A73E8; margin-bottom:4px;">A. WEBSITE STYLE &amp; TARGET ROLE:</div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:5px;">
              <button type="button" class="pb-opt active" data-group="role" data-val="data" onclick="setBuilderOpt('role','data',this)">Clean Minimal (Data/AI)</button>
              <button type="button" class="pb-opt" data-group="role" data-val="student" onclick="setBuilderOpt('role','student',this)">Soft &amp; Friendly (Student)</button>
              <button type="button" class="pb-opt" data-group="role" data-val="design" onclick="setBuilderOpt('role','design',this)">Modern Editorial (Design)</button>
              <button type="button" class="pb-opt" data-group="role" data-val="tech" onclick="setBuilderOpt('role','tech',this)">Dark Cinematic (Engineer)</button>
            </div>
          </div>
          <div>
            <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#137333; margin-bottom:4px;">B. COLOR PALETTE (HEX TOKENS):</div>
            <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:5px;">
              <button type="button" class="pb-opt active" data-group="style" data-val="haerul" onclick="setBuilderOpt('style','haerul',this)">Clean Pro ★</button>
              <button type="button" class="pb-opt" data-group="style" data-val="ocean" onclick="setBuilderOpt('style','ocean',this)">Ocean Blue</button>
              <button type="button" class="pb-opt" data-group="style" data-val="forest" onclick="setBuilderOpt('style','forest',this)">Forest Green</button>
            </div>
          </div>
          <div>
            <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#B06000; margin-bottom:4px;">D &amp; J. LAYOUT + INTERACTIVE EXTRAS:</div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:5px;">
              <button type="button" class="pb-opt active" data-group="feat" data-val="copy" onclick="setBuilderOpt('feat','copy',this)">Split Hero + Dark Mode</button>
              <button type="button" class="pb-opt" data-group="feat" data-val="bento" onclick="setBuilderOpt('feat','bento',this)">Bento Grid + Filter</button>
            </div>
          </div>
          <div class="callout" style="font-size:11.2px; padding:6px 10px;">
            <strong>Full Wizard Prompt (7 Phase):</strong> Tersedia lengkap siap copy di <code>Prompt_Playbook_Portfolio_AI.pdf</code>!
          </div>
        </div>
        <div class="card ho-code-card" style="padding:12px 15px !important; gap:9px; flex:1; justify-content:space-between !important;">
          <div class="ho-win-bar">
            <div style="display:flex; align-items:center;">
              <span class="ho-dots"><span style="background:#EA4335;"></span><span style="background:#FBBC04;"></span><span style="background:#34A853;"></span></span>
              <span class="pill dark" style="font-size:10px; padding:2px 9px;">Phase 3 Design Specification + CSS Tokens</span>
            </div>
            <button type="button" class="ho-copy-btn" onclick="copyBuilderPrompt(this)">&#128203; Copy Spec</button>
          </div>
          <pre class="code" id="pb-output" style="flex:1; margin:0; font-size:10.6px; line-height:1.45; background:transparent; border:none; padding:2px; overflow-y:auto;"></pre>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S18 · PHASE 4 PURE STATIC BUILD & FORBIDDEN STACK (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.6 Phase 4 Detail — Pure Static Build &amp; Folder Structure" data-notes="Alokasi waktu: 1.5 menit. Jelaskan aturan keras Phase 4: AI Coding Agent membangun pure static HTML5/CSS3/Vanilla JS di folder portfolio/, terlarang pakai React/Next.js/Tailwind/Bootstrap/npm/DB.">
      <div class="kicker">PART 2 &middot; 2.6 &middot; PHASE 4 — WEBSITE DEVELOPMENT</div>
      <h2>Phase 4: <span class="hl-blue">Pure Static Build</span> &amp; Clean Folder Structure</h2>
      <div class="split-60-40" style="align-items:stretch;">
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card tint-green" style="padding:12px 15px; gap:5px; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:13.8px;">&#10003; Implementation Rules (Wajib Dipatuhi AI Agent)</div>
            <div class="card-body" style="font-size:11.9px;">
              <ul>
                <li><strong>HTML5 Semantic + CSS3 Native + Vanilla JS</strong> memakai CSS Variables dari Phase 3.</li>
                <li>Data dari Phase 2 = <strong>sumber fakta utama</strong> (0 section tambahan ngawur, 0 angka karangan).</li>
                <li>Pisahkan struktur, styling, &amp; interaksi ke 3 file bersih + fallback font/image.</li>
              </ul>
            </div>
          </div>
          <div class="card tint-red" style="padding:14px 16px; gap:12px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-red"></div>
            <div class="card-title" style="font-size:14.2px;">Allowed vs Not Needed di Workshop Pemula Ini</div>
            {SVG_S20_STACK_STRIP}
            <div style="font-size:11.8px; color:#5F6368;">Cukup 3 file static standar &rarr; <strong>0 error install dependency</strong>, langsung dibuka lokal, &amp; deploy instan di Vercel!</div>
          </div>
        </div>
        <div class="card surface" style="padding:13px 15px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue">STANDARD STATIC FOLDER</span>
            <span style="font-family:var(--font-code); font-size:10px; color:#5F6368;">portfolio/</span>
          </div>
          <div style="display:flex; flex-direction:column; gap:6px; flex:1; justify-content:center;">
            <div class="ft-row"><span>&#128196; <strong>index.html</strong></span><span class="ft-badge" style="background:#E8F0FE; color:#174EA6;">HTML5 · WAJIB</span></div>
            <div class="ft-row"><span>&#127912; <strong>style.css</strong></span><span class="ft-badge" style="background:#FCE8E6; color:#C5221F;">CSS Tokens</span></div>
            <div class="ft-row"><span>&#9889; <strong>script.js</strong></span><span class="ft-badge" style="background:#FEF7E0; color:#B06000;">Vanilla JS</span></div>
            <div class="ft-row" style="background:#F8FAFF; border-color:#C6DAFC;"><span>&#128193; <strong>assets/</strong></span><span class="ft-badge" style="background:#E6F4EA; color:#137333;">Static Media</span></div>
            <div class="ft-row" style="margin-left:16px;"><span>&#128247; foto.jpg</span><span class="ft-badge" style="background:#F1F3F4; color:#5F6368;">lowercase</span></div>
            <div class="ft-row" style="margin-left:16px;"><span>&#128444; proyek1.png</span><span class="ft-badge" style="background:#F1F3F4; color:#5F6368;">lowercase</span></div>
          </div>
          <div class="callout yellow" style="font-size:11px; padding:7px 10px;">
            <strong>Naming Rule:</strong> Tanpa spasi &amp; huruf kecil semua (<code>foto-profil.jpg</code>, bukan <code>Foto (1).JPG</code>).
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S19 · DIVIDER PART 3: PHASE 5 DEBUGGING, MOBILE 375PX & SAFETY (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-green",
            kicker="PART 3 &middot; PHASE 5 DEBUGGING, MOBILE 375PX &amp; SAFETY",
            title="Polishing, Mobile Check &amp; Zero-Coding Debug",
            description="Memperbaiki bug tampilan tanpa coding (1 Prompt = 1 Focus), menguji layar HP 375px + Console 0 error di F12, serta menjaga privasi &amp; NDA proyek kantor.",
            footer_label=footer,
            data_title="Part 3 — Phase 5 Debugging, Mobile &amp; Safety",
            notes="Alokasi waktu: 0.5 menit. Masuk Part 3 (7.5 menit): fokus praktik memperbaiki tampilan, cek HP 375px, &amp; keamanan privasi/NDA sebelum push ke GitHub.",
        )
    )

    # =========================================================================
    # S20 · 3.1 GOLDEN RULE OF ITERATION (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.1 Golden Rule of Iteration: 1 Prompt = 1 Focus" data-notes="Alokasi waktu: 1.5 menit. Ajarkan pola revisi paling efektif setelah Phase 4: 1 Prompt = 1 Focus + lampirkan screenshot + kunci bagian yang sudah bagus.">
      <div class="kicker">PART 3 &middot; 3.1 &middot; GOLDEN RULE OF ITERATION</div>
      <h2>Golden Rule of Iteration: <span class="hl-green">1 Prompt = 1 Focus</span></h2>
      <p class="subtitle">Kalau ada 1 bagian kurang pas setelah Phase 4, jangan suruh AI rebuild dari nol! Point langsung ke bagian spesifiknya seperti kasih review ke designer.</p>
      <!-- Animated 1->2->3->4 flow connector -->
      <svg viewBox="0 0 1000 34" style="width:100%; height:30px; display:block; margin-bottom:6px;" role="img" aria-label="Alur iterasi langkah 1 hingga 4">
        <rect x="6" y="4" width="170" height="26" rx="13" fill="#E8F0FE" stroke="#4285F4"/>
        <text x="91" y="21" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.5" font-weight="700" fill="#174EA6">1. Inspect Browser</text>
        <path d="M 182 17 L 258 17" stroke="#4285F4" stroke-width="2.2" stroke-dasharray="5 3" class="anim-flow"/>
        <polygon points="256,12 266,17 256,22" fill="#4285F4"/>

        <rect x="270" y="4" width="170" height="26" rx="13" fill="#FEF7E0" stroke="#FBBC04"/>
        <text x="355" y="21" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.5" font-weight="700" fill="#B06000">2. Point 1 Target</text>
        <path d="M 446 17 L 522 17" stroke="#FBBC04" stroke-width="2.2" stroke-dasharray="5 3" class="anim-flow"/>
        <polygon points="520,12 530,17 520,22" fill="#FBBC04"/>

        <rect x="534" y="4" width="170" height="26" rx="13" fill="#E6F4EA" stroke="#34A853"/>
        <text x="619" y="21" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.5" font-weight="700" fill="#137333">3. Send Screenshot</text>
        <path d="M 710 17 L 786 17" stroke="#34A853" stroke-width="2.2" stroke-dasharray="5 3" class="anim-flow"/>
        <polygon points="784,12 794,17 784,22" fill="#34A853"/>

        <rect x="798" y="4" width="196" height="26" rx="13" fill="#FCE8E6" stroke="#EA4335"/>
        <text x="896" y="21" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.5" font-weight="700" fill="#C5221F">4. Lock Good Sections</text>
      </svg>

      <div style="display:grid; grid-template-columns:repeat(4, minmax(0,1fr)); gap:11px; flex:1; min-height:0;">
        <div class="card tint-blue" style="padding:12px 13px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <span class="pill blue">STEP 1</span>
            <div class="card-title" style="font-size:14.2px; margin-top:6px;">Inspect in Browser</div>
          </div>
          {SVG_S23_STEP1}
          <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">Buka <code>index.html</code> di Chrome/Edge. Scroll dari atas ke bawah: mana yang terlalu rapat, pudar, atau kepotong?</div>
        </div>
        <div class="card tint-yellow" style="padding:12px 13px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-yellow"></div>
          <div>
            <span class="pill yellow">STEP 2</span>
            <div class="card-title" style="font-size:14.2px; margin-top:6px;">Point Specifically</div>
          </div>
          {SVG_S23_STEP2}
          <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">Sebutkan persis: <em>&ldquo;Di kartu Proyek bagian deskripsi...&rdquo;</em> atau <em>&ldquo;Di Navbar mode HP 375px...&rdquo;</em>.</div>
        </div>
        <div class="card tint-green" style="padding:12px 13px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">STEP 3</span>
            <div class="card-title" style="font-size:14.2px; margin-top:6px;">Attach Screenshot!</div>
          </div>
          {SVG_S23_STEP3}
          <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">AI modern bisa <strong>melihat gambar</strong>! Paste screenshot bug tampilan agar AI langsung paham 100%.</div>
        </div>
        <div class="card surface" style="padding:12px 13px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <span class="pill red">STEP 4</span>
            <div class="card-title" style="font-size:14.2px; margin-top:6px;">Lock Good Sections</div>
          </div>
          {SVG_S23_STEP4}
          <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">Tutup dengan: <em>&ldquo;Jangan ubah Hero section dan CSS tokens yang sudah sesuai Design Spec.&rdquo;</em></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S21 · 3.2 SIM #5 ZERO-CODING DEBUGGING LAB (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-dbg-slide" data-title="3.2 Simulator #5 — Zero-Coding Debugging Lab (4 Cases)" data-notes="Alokasi waktu: 2.0 menit. Simulator #5: klik 4 masalah paling sering ditemui di Phase 5 QA (HP nabrak, foto gepeng/404, kontras pudar, tambah Dark Mode + Salin Email) lengkap dengan fix prompt siap salin.">
      <div class="kicker">PART 3 &middot; 3.2 &middot; INTERACTIVE SIMULATOR #5</div>
      <h2>Zero-Coding Debugging Lab: <span class="hl-green">4 Most Common Cases</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:7px;">
          <div class="card surface sync-card" id="sc-db-0" onclick="setDbgCase(0)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#C5221F;">Case 1: Cards Overflow on Mobile HP</div>
            <div style="font-size:10.9px; color:#3C4043;">Layar HP harus digeser ke kanan-kiri (horizontal scroll).</div>
          </div>
          <div class="card surface sync-card" id="sc-db-1" onclick="setDbgCase(1)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#B06000;">Case 2: Broken / Stretched Photo</div>
            <div style="font-size:10.9px; color:#3C4043;">Gambar ikon pecah atau wajah terpotong aneh.</div>
          </div>
          <div class="card surface sync-card" id="sc-db-2" onclick="setDbgCase(2)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#1A73E8;">Case 3: Low Contrast / Faded Text</div>
            <div style="font-size:10.9px; color:#3C4043;">Teks abu-abu tipis sulit dibaca di latar terang/gelap.</div>
          </div>
          <div class="card surface sync-card" id="sc-db-3" onclick="setDbgCase(3)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#137333;">Case 4: Add Dark Mode &amp; Copy Email</div>
            <div style="font-size:10.9px; color:#3C4043;">Tambah fitur interaktif Vanilla JS tanpa merusak layout!</div>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span id="dbg-title" style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Case 1: Layout HP Berantakan</span>
            <span class="pill green" style="font-size:10px; padding:2px 9px;">Ready-to-Copy Fix Prompt</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
            <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;">
              <strong style="color:#C5221F; font-size:11px;">&#10005; BEFORE (ISSUE):</strong>
              <div id="dbg-before" style="font-size:11.6px; margin-top:4px;"></div>
            </div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;">
              <strong style="color:#137333; font-size:11px;">&#10003; AFTER (FIXED):</strong>
              <div id="dbg-after" style="font-size:11.6px; margin-top:4px;"></div>
            </div>
          </div>
          <div class="card ho-code-card" style="padding:10px 13px !important; gap:6px;">
            <div class="ho-win-bar">
              <span style="font-family:var(--font-title); font-size:10.2px; font-weight:700; color:#FDD663;">PRECISION FIX PROMPT</span>
              <button type="button" class="ho-copy-btn" onclick="copyTextById('dbg-prompt', this)">Copy</button>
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
    # S22 · 3.3 SIM #6 MOBILE-FIRST RESPONSIVE CHECK (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-resp-slide" data-title="3.3 Simulator #6 — Mobile-First Responsive Check" data-notes="Alokasi waktu: 2.0 menit. Simulator #6: klik Desktop 1280px, Tablet 768px, dan HP 375px + ajarkan pintasan F12 DevTools (Device Mode 375px + tab Console pastikan 0 error JS).">
      <div class="kicker">PART 3 &middot; 3.3 &middot; INTERACTIVE SIMULATOR #6</div>
      <h2>Mobile-First Check: <span class="hl-blue">Responsive Design</span> (Desktop &rarr; Mobile)</h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:9px;">
          <div class="card tint-blue" style="padding:12px 15px; gap:5px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:14px;">Kenapa Wajib Cek Mode HP?</div>
            <div class="card-body" style="font-size:12.2px;">Mayoritas HR &amp; client membuka link pertama kali dari <strong>HP (WhatsApp / LinkedIn)</strong>! Coba buka <code>muhammadhaerul.tech</code> di HP vs laptop sebagai benchmark.</div>
          </div>
          <div class="card surface" style="padding:12px 15px; gap:5px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14px;">3-Second Check di Laptop</div>
            <div class="card-body" style="font-size:12.2px;">
              1. Buka <code>index.html</code> di Chrome/Edge.<br/>
              2. Tekan <code>F12</code> &rarr; cek tab <strong>Console</strong> (0 error merah!).<br/>
              3. Klik ikon <strong>HP/Tablet</strong> &rarr; pilih <code>iPhone SE (375px)</code>!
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
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Responsive Viewport Simulator</span>
            <span id="rp-pill" class="pill blue" style="font-size:10px; padding:2px 9px;">Desktop &middot; 1280px (3-Col Grid)</span>
          </div>
          <div style="flex:1; width:100%; display:flex; align-items:center; justify-content:center; background:#EDF0F5; border-radius:11px; padding:12px;">
            <div id="rp-frame" style="width:100%; max-width:520px; background:#FFF; border:2px solid #202124; border-radius:12px; padding:12px; transition:max-width 0.3s ease; box-shadow:0 6px 18px rgba(0,0,0,0.08);">
              <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #E8EAED; padding-bottom:7px; margin-bottom:9px;">
                <strong style="font-family:var(--font-title); font-size:12px;">Portfolio.dev</strong>
                <span id="rp-nav" style="font-size:10px; color:#5F6368;">Profile &middot; Skills &middot; Projects &middot; Contact</span>
              </div>
              <div style="background:#E8F0FE; border-radius:8px; padding:9px 11px; margin-bottom:9px;">
                <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">Data Analyst &amp; Automation Specialist</div>
                <div style="font-size:10px; color:#3C4043;">SQL &middot; Python &middot; BI Dashboard &middot; Workflow Automation</div>
              </div>
              <div id="rp-grid" style="display:grid; grid-template-columns:repeat(3,1fr); gap:7px;">
                <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:8px; font-size:10px;"><strong>Project 1</strong><br/>BI Dashboard</div>
                <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:8px; font-size:10px;"><strong>Project 2</strong><br/>OCR Pipeline</div>
                <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:8px; font-size:10px;"><strong>Project 3</strong><br/>Ads API Sync</div>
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
    # S23 · 3.4 BEFORE YOU GO LIVE: PRIVACY, NDA & ASSETS (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.4 Before You Go Live: Privacy, NDA &amp; Authenticity" data-notes="Alokasi waktu: 1.5 menit. Ingatkan 3 aturan etika, privasi &amp; keamanan: jangan pajang credentials/API key/alamat rumah, gunakan data dummy untuk proyek kantor ber-NDA, dan pastikan 0 angka palsu karangan AI.">
      <div class="kicker">PART 3 &middot; 3.4 &middot; DIGITAL SAFETY, PRIVACY &amp; NDA</div>
      <h2>Before You Go Live: <span class="hl-red">Privacy</span>, <span class="hl-yellow">NDA</span> &amp; <span class="hl-green">Authenticity</span></h2>
      <p class="subtitle">Portfolio website &amp; GitHub repo sifatnya <strong>public</strong> &mdash; siapa saja di internet bisa lihat. Pastikan 3 hal ini 100% aman!</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-red" style="padding:13px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <span class="pill red">1. ZERO CREDENTIALS &amp; PRIVACY</span>
            <div class="card-title" style="font-size:14px; margin-top:6px;">Lindungi Data Sensitif</div>
            <div class="card-body" style="font-size:11.6px; margin-top:4px;">
              <ul>
                <li><strong>Dilarang keras:</strong> Password, API key, token, NIK/KTM, alamat rumah lengkap, atau nomor pribadi.</li>
                <li><strong>Aman dipajang:</strong> Email profesional, LinkedIn, GitHub, Medium, &amp; domisili kota saja.</li>
              </ul>
            </div>
          </div>
          {SVG_S27_PRIVACY}
        </div>
        <div class="card tint-yellow" style="padding:13px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-yellow"></div>
          <div>
            <span class="pill yellow">2. NDA &amp; ZERO FAKE STATS</span>
            <div class="card-title" style="font-size:14px; margin-top:6px;">Proyek Kantor &amp; Kejujuran</div>
            <div class="card-body" style="font-size:11.6px; margin-top:4px;">
              <ul>
                <li>Proyek internal kantor? Pakai <strong>data dummy / agregat</strong> dan hindari detail rahasia pelanggan!</li>
                <li>Hapus angka pencapaian atau testimoni karangan AI yang tidak bisa kamu pertanggungjawabkan.</li>
              </ul>
            </div>
          </div>
          {SVG_S27_NDA}
        </div>
        <div class="card tint-green" style="padding:13px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">3. ASSET COPYRIGHT</span>
            <div class="card-title" style="font-size:14px; margin-top:6px;">Foto &amp; Ikon Bebas Lisensi</div>
            <div class="card-body" style="font-size:11.6px; margin-top:4px;">
              <ul>
                <li>Pakai foto karyamu, diagram workflow/arsitektur buatan sendiri, <strong>Unsplash</strong>, atau <strong>Lucide Icons</strong>.</li>
                <li>Belum ada foto profil? Gunakan <em>initial avatar</em> bersih (0 foto identitas palsu!).</li>
              </ul>
            </div>
          </div>
          {SVG_S27_ASSETS}
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S24 · DIVIDER PART 4: PHASE 6 GITHUB & PHASE 7 VERCEL (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-yellow",
            kicker="PART 4 &middot; PHASE 6 GITHUB &amp; PHASE 7 VERCEL DEPLOY",
            title="From Local Folder to Live HTTPS Link!",
            description="Menyimpan proyek aman ke GitHub (Phase 6), men-deploy static website gratis ke Vercel dengan setting tepat (Phase 7), &amp; lulus 10-Point Launch Checklist!",
            footer_label=footer,
            data_title="Part 4 — Phase 6 GitHub &amp; Phase 7 Vercel",
            notes="Alokasi waktu: 0.5 menit. Masuk Part 4 (4.0 menit): dua fase terakhir yang mengubah folder lokal menjadi URL publik HTTPS.",
        )
    )

    # =========================================================================
    # S25 · 4.1 PHASE 6 GITHUB & PHASE 7 VERCEL STATIC SETTINGS (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="4.1 Phase 6 GitHub &amp; Phase 7 Vercel Static Settings" data-notes="Alokasi waktu: 2.0 menit. Jelaskan alur konkret Phase 6 (GitHub: status, .gitignore, commit deskriptif, push tanpa force-push), Phase 7 (Vercel: Preset Other, Build Command kosong, Output Directory root), serta peringatan case-sensitive Linux untuk nama file index.html dan assets/foto.jpg.">
      <div class="kicker">PART 4 &middot; 4.1 &middot; HOW WEBSITES GO ONLINE (100% FREE)</div>
      <h2>Phase 6 <span class="hl-blue">GitHub Push</span> &rarr; Phase 7 <span class="hl-green">Vercel Settings</span></h2>
      <p class="subtitle">Dua langkah terakhir yang bikin file <code>index.html</code> di laptopmu resmi online 24 jam dengan sertifikat <strong>HTTPS gratis</strong>!</p>
      <div class="grid-2" style="align-items:stretch; flex:1; min-height:0;">
        <div class="card tint-blue" style="padding:13px 16px; gap:11px; justify-content:center;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <span class="pill blue">PHASE 6 &middot; GITHUB REPOSITORY</span>
            <div class="card-title" style="font-size:14.5px; margin-top:6px;">Simpan Kode &amp; Versi dengan Aman</div>
            <div class="card-body" style="font-size:12px; margin-top:4px;">
              <ul>
                <li>Cek <code>git status</code>, remote, &amp; <code>.gitignore</code> (0 file sampah / credentials).</li>
                <li>Buat repo publik baru di <code>github.com</code> (mis. <code>portfolio</code>).</li>
                <li>Buat <strong>commit deskriptif</strong> &rarr; <code>git push</code> (tanpa force-push!) &rarr; cek file di GitHub.</li>
              </ul>
            </div>
          </div>
          {SVG_S30_GITHUB}
        </div>
        <div class="card tint-green" style="padding:13px 16px; gap:10px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">PHASE 7 &middot; VERCEL STATIC DEPLOYMENT</span>
            <div class="card-title" style="font-size:14.5px; margin-top:6px;">4 Setting Wajib di Vercel (Anti Gagal!)</div>
          </div>
          {SVG_S30_VERCEL_UI}
          <div style="font-size:11.5px; color:#137333; font-weight:600;">&#128274; Gratis SSL HTTPS + otomatis update tiap kali kamu <code>git push</code> proyek baru!</div>
        </div>
      </div>
      <div class="callout red" style="margin-top:8px; font-size:11.6px; padding:7px 12px;">
        <strong>Anti Error 404 di Vercel (Server Linux):</strong> Halaman utama wajib bernama <code>index.html</code> di root folder, &amp; path gambar harus relatif huruf kecil (<code>assets/foto.jpg</code>, <em>bukan</em> <code>C:\\Users\\...</code> atau <code>Foto.JPG</code>)!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S26 · 4.2 10-POINT LAUNCH CHECKLIST & FINAL REPORT (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="4.2 10-Point Launch Checklist &amp; Final Report" data-notes="Alokasi waktu: 1.5 menit. Satu-satunya checklist 10 poin terpadu (gabungan QA Phase 5 + Verifikasi Live Phase 7) sebelum peserta membagikan URL ke CV dan LinkedIn.">
      <div class="kicker">PART 4 &middot; 4.2 &middot; PRE-LAUNCH QUALITY CONTROL &amp; FINAL REPORT</div>
      <h2><span class="hl-green">10-Point Launch Checklist</span> Before Sharing on CV &amp; LinkedIn</h2>
      <p class="subtitle">Jangan klaim live sebelum benar-benar diverifikasi di URL publik! Audit cepat 3 menit pakai <code>Checklist_Portfolio_10_Poin.md</code>:</p>
      <!-- Interactive Launch Readiness Meter -->
      <div style="display:flex; align-items:center; gap:10px; background:#F4FBF6; border:1.2px solid #A8DAB5; border-radius:10px; padding:7px 12px; margin-bottom:8px;">
        <span id="lchk-score" class="pill green" style="font-size:10px; padding:2.5px 9px; flex-shrink:0;">Launch Readiness: 100% (10/10) — READY FOR CV &amp; LINKEDIN!</span>
        <div class="meter-track"><div id="lchk-bar" class="meter-fill" style="width:100%;"></div></div>
        <button type="button" class="btn-ui outline" onclick="setAllLaunchChk(false)" style="padding:3.5px 9px; font-size:10.5px;">Reset</button>
        <button type="button" class="btn-ui green" onclick="setAllLaunchChk(true)" style="padding:3.5px 9px; font-size:10.5px;">Check All</button>
      </div>

      <div class="grid-2" style="align-items:stretch; flex:1; min-height:0;">
        <div class="card surface" style="padding:12px 14px; gap:6px; justify-content:flex-start;">
          <div class="card-top-bar bar-blue"></div>
          <div class="card-title" style="font-size:13.8px; color:#1A73E8;">A. Content &amp; First Impression (1–5)</div>
          <div style="display:flex; flex-direction:column; gap:10px; flex:1; justify-content:center;">
            <div class="qa-chk-row checked" id="lchk-r0" onclick="toggleLaunchChk(0)"><span class="qa-chk-box">&#10003;</span><span><strong>1. Live HTTPS Verified:</strong> Terbuka mulus di mode <em>Incognito</em> (0 error 404).</span></div>
            <div class="qa-chk-row checked" id="lchk-r1" onclick="toggleLaunchChk(1)"><span class="qa-chk-box">&#10003;</span><span><strong>2. 6-Second Rule Pass:</strong> Nama, peran, tagline, &amp; CTA langsung jelas.</span></div>
            <div class="qa-chk-row checked" id="lchk-r2" onclick="toggleLaunchChk(2)"><span class="qa-chk-box">&#10003;</span><span><strong>3. Zero Dummy Text:</strong> Bersih dari <em>Lorem Ipsum</em> &amp; angka karangan.</span></div>
            <div class="qa-chk-row checked" id="lchk-r3" onclick="toggleLaunchChk(3)"><span class="qa-chk-box">&#10003;</span><span><strong>4. Format P-A-R:</strong> Proyek jelaskan <em>Problem &rarr; Action &rarr; Result</em> (NDA aman).</span></div>
            <div class="qa-chk-row checked" id="lchk-r4" onclick="toggleLaunchChk(4)"><span class="qa-chk-box">&#10003;</span><span><strong>5. Safe Privacy:</strong> 0 password, 0 API key, 0 nomor/alamat pribadi.</span></div>
          </div>
        </div>
        <div class="card surface" style="padding:12px 14px; gap:6px; justify-content:flex-start;">
          <div class="card-top-bar bar-green"></div>
          <div class="card-title" style="font-size:13.8px; color:#137333;">B. QA Teknis, Mobile &amp; Final Report (6–10)</div>
          <div style="display:flex; flex-direction:column; gap:10px; flex:1; justify-content:center;">
            <div class="qa-chk-row checked" id="lchk-r5" onclick="toggleLaunchChk(5)"><span class="qa-chk-box">&#10003;</span><span><strong>6. All Assets &amp; Fallback:</strong> Foto (<code>object-fit: cover</code>) &amp; font rapi + fallback siap.</span></div>
            <div class="qa-chk-row checked" id="lchk-r6" onclick="toggleLaunchChk(6)"><span class="qa-chk-box">&#10003;</span><span><strong>7. Real Mobile Test (375px):</strong> Dicek di HP sendiri (0 horizontal scroll).</span></div>
            <div class="qa-chk-row checked" id="lchk-r7" onclick="toggleLaunchChk(7)"><span class="qa-chk-box">&#10003;</span><span><strong>8. 0 Console JS Errors:</strong> Semua link LinkedIn/GitHub/email &amp; toggle jalan.</span></div>
            <div class="qa-chk-row checked" id="lchk-r8" onclick="toggleLaunchChk(8)"><span class="qa-chk-box">&#10003;</span><span><strong>9. WCAG Contrast &amp; Tab:</strong> Kontras nyaman, <code>reduced-motion</code>, &amp; <code>&lt;title&gt;</code> namamu.</span></div>
            <div class="qa-chk-row checked" id="lchk-r9" onclick="toggleLaunchChk(9)"><span class="qa-chk-box">&#10003;</span><span><strong>10. Final Report Ready:</strong> Simpan URL Repo GitHub + URL Live Vercel!</span></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    return slides
