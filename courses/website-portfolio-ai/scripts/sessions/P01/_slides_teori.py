"""Slides 01-20 for Building Website Portfolio with AI: 4 Clear Sequential Stages (Zero Dividers, Low Complexity, 5 Focused Simulators · 40.5m)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from _svg_illustrations import (  # noqa: E402
    SVG_ARCH_DT_SIMPLE,
    SVG_ARCH_WEB_SIMPLE,
    SVG_P1_GRP1,
    SVG_P1_GRP2,
    SVG_P1_GRP3,
    SVG_P2_DATA_FLOW,
    SVG_QA1_WHY,
    SVG_QA1_WHY_Q,
    SVG_S03_CHAOS,
    SVG_S03_CONTROLLED,
    SVG_S06_CSS,
    SVG_S06_HTML,
    SVG_S06_JS,
    SVG_S11_STRONG_CARD,
    SVG_S11_WEAK_CARD,
    SVG_S19_FORM_HEADER,
    SVG_S20_STACK_STRIP,
    SVG_S27_ASSETS,
    SVG_S27_NDA,
    SVG_S27_PRIVACY,
    SVG_S30_GITHUB,
    SVG_S30_VERCEL_UI,
)
from core.html_shell import make_agenda_goals_slide, make_cover_roadmap_slide, make_qa_slide  # noqa: E402


def build_teori_slides(footer: str) -> list[str]:
    slides: list[str] = []

    # =========================================================================
    # S01 · COVER (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Cover — Building Website Portfolio with AI" data-notes="Alokasi waktu: 1.0 menit. Opening workshop 2 jam (45m materi inti + 75m praktik langsung) Building Website Portfolio with AI sampai pulang bawa link portfolio live gratis di internet." style="background: radial-gradient(circle at 86% 20%, rgba(52,168,83,0.06) 0%, rgba(66,133,244,0.045) 45%, #FFFFFF 100%);">
      <div style="position:relative; z-index:1; display:grid; grid-template-columns:1.15fr 0.85fr; gap:24px; align-items:center; flex:1; min-height:0;">
        <div style="display:flex; flex-direction:column; gap:13px;">
          <div style="display:inline-flex; align-items:center; gap:8px; background:#E6F4EA; border:1px solid #A8DAB5; color:#137333; font-family:var(--font-title); font-size:11px; font-weight:700; letter-spacing:0.8px; padding:5px 12px; border-radius:999px; width:fit-content;">
            <span>HALOTECH WORKSHOP &middot; AI PORTFOLIO SERIES &middot; 120 MENIT</span>
          </div>
          <h1 style="font-size:clamp(28px,3.1vw,38px); line-height:1.15; letter-spacing:-0.6px; margin:0; color:#202124;">
            <span style="background:linear-gradient(90deg,#1A73E8 0%,#0F9D58 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">Building Website Portfolio</span><br/>with AI (Zero Coding to Live)
          </h1>
          <div style="height:4px; width:190px; border-radius:999px; background:linear-gradient(90deg,#4285F4 0%,#EA4335 35%,#FBBC04 70%,#34A853 100%);"></div>
          <p style="font-size:14.4px; color:#3C4043; line-height:1.55; margin:0; max-width:535px;">
            Workshop praktik 2 jam membuat <strong>website portfolio</strong> dengan AI &mdash; dari menyusun desain dan konten, mengecek tampilan HP, hingga <strong>publikasi gratis di Vercel</strong>.
          </p>
          <div style="display:flex; align-items:center; gap:10px; margin-top:4px; flex-wrap:wrap;">
            <div style="display:inline-flex; align-items:center; gap:9px; background:#F8F9FA; border:1.4px solid #DADCE0; border-radius:999px; padding:5px 14px 5px 6px;">
              <span style="width:26px; height:26px; border-radius:50%; background:#137333; color:#FFF; font-family:var(--font-title); font-size:11px; font-weight:700; display:grid; place-items:center;">MH</span>
              <span style="font-size:12px; font-weight:600; color:#202124;">Presented by <strong>Muhammad Haerul</strong></span>
            </div>
            <div style="display:inline-flex; align-items:center; gap:6px; background:#E8F0FE; border:1.4px solid #C6DAFC; border-radius:999px; padding:7px 14px; font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#174EA6;">
              <span>45 Mins Teori + 75 Mins Hands-On</span>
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
            <div style="overflow:hidden; width:100%; height:206px;">
              <img src="assets/P01/ref_haerul_hero.png" alt="Referensi Portfolio Live muhammadhaerul.tech" style="width:calc(100% + 14px); max-width:none; height:206px; object-fit:cover; object-position:left top; display:block;" />
            </div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.4px; color:#202124; background:#FFF; border:1px solid #E0E3E7; border-radius:8px; padding:6px 9px; text-align:center;">
            Pilih Desain &rarr; Isi Data Asli &rarr; Build &amp; Cek HP &rarr; <strong style="color:#137333;">Live HTTPS</strong>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S02 · AGENDA & TARGET 2 JAM (1.0m)
    # =========================================================================
    slides.append(
        make_agenda_goals_slide(
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Tunjukkan alur 2 jam yang sangat jelas & ringan: 45 menit konsep inti berurutan (Pembukaan + Bab 1–2 + 3 kuis singkat), lalu 75 menit langsung praktik membangun dan mempublikasikan portfoliomu sendiri!",
            steps=[
                ("1", "blue", "Pembukaan & Peta 7 Langkah", "5.5m", "Alasan punya portfolio & gambaran utuh dari nol sampai live."),
                ("2", "blue", "Bab 1: Web Fundamentals & Portfolio Content", "13.0m", "HTML/CSS/JS, web architecture, bedah muhammadhaerul.tech, & 7 essential sections."),
                ("3", "red", "Bab 2: 7-Phase Building Web Portfolio with AI", "22.0m", "Alur lengkap Phase 1–7: Design, Data, APPROVE, Build, Debug & Mobile, GitHub → Vercel."),
                ("4", "yellow", "Quick Quiz (3 Soal · 4 Opsi)", "4.5m", "Cek pemahaman inti tiap bab sebelum langsung praktik."),
                ("5", "green", "Bab 3: Live Hands-On 7-Phase Build & Penutup", "75.0m", "72m bangun & online-kan web portfoliomu + 3m penutup!"),
            ],
            goals=[
                ("Paham Alurnya dari Awal–Akhir", "Tahu urutan jelas dari pilih desain, isi data asli, cek HP, sampai publish gratis."),
                ("Bisa Mengarahkan AI dengan Tepat", "Pakai panduan prompt bertahap agar AI menghasilkan web rapi tanpa coding rumit."),
                ("Pulang Bawa Link Portfolio Live", "Website aktif 24 jam via GitHub & Vercel, siap taruh di CV & LinkedIn."),
            ],
            rhythm_callout="<strong>Struktur Sesi (120 Menit):</strong> <strong>45 menit</strong> konsep jelas + 4 demo interaktif + 3 kuis &rarr; <strong>75 menit</strong> praktik langsung sampai <strong>link live!</strong>",
        )
    )

    # =========================================================================
    # S03 · WARM-UP WHY: MENGAPA PERLU WEBSITE PORTFOLIO? (1.5m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa1",
            qa_num=1,
            kicker="PEMBUKAAN &middot; WARM-UP (WHY PORTFOLIO?)",
            title_html='Mengapa Kita Perlu <span class="hl-blue">Website Portfolio</span>?',
            question_html="Jika kita sudah punya CV PDF dan akun LinkedIn, apa alasan utama memiliki <strong>Website Portfolio pribadi</strong> tetap sangat penting?",
            choices=[
                "A. Menggantikan CV PDF sepenuhnya agar kita tidak perlu kirim CV lagi saat melamar",
                "B. Melengkapi CV dengan bukti karya nyata &amp; profil rapi dalam 1 link aktif 24 jam",
                "C. Hanya bermanfaat jika sudah punya pengalaman kerja lama atau banyak proyek besar",
                "D. Wajib dibuat dengan menulis kode sendiri agar terlihat profesional di mata HR",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B!</strong> Website Portfolio <em>tidak menggantikan</em> CV, melainkan melengkapinya dengan bukti karya nyata (proyek, hasil, visual, &amp; kontak) dalam 1 link yang bisa dibuka kapan saja &mdash; berguna bagi <em>pemula maupun profesional di semua bidang</em>, bahkan jika dibuat pakai AI!",
            vis_q_html=f"""
              {SVG_QA1_WHY_Q}
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124; margin-bottom:7px;">CV PDF vs Website Portfolio</div>
              <div style="display:flex; flex-direction:column; gap:7px;">
                <div class="mini-box" style="background:#F8F9FA; border-color:#DADCE0; font-size:11.6px;"><strong>CV PDF:</strong> Ringkasan teks riwayat &amp; pengalaman (statis 1–2 halaman).</div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.6px;"><strong>Website Portfolio (<code>https://</code>):</strong> Menurutmu, apa peran utamanya dibanding CV PDF?</div>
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
            notes="Alokasi waktu: 1.5 menit. Pemanasan WHY: beri waktu peserta memilih A/B/C/D lalu bahas sekilas 3 mitos umum (A menggantikan CV, C harus punya banyak proyek dulu, D harus coding manual) sebelum menegaskan jawaban B!",
            bar_color="blue",
            data_title="Pembukaan — Warm-Up: Mengapa Perlu Website Portfolio?",
        )
    )

    # =========================================================================
    # S04 · PETA BESAR 7 LANGKAH END-TO-END (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Pembukaan — Peta Besar 7 Langkah Dari Nol Sampai Live" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan gambaran besar 7 langkah praktik (Phase 1–7) yang terbagi ke 3 kelompok besar agar mudah diingat. Klik beberapa kartu fase lalu jelaskan aturan emas: jangan langsung suruh AI coding sebelum Phase 1–3 disetujui.">
      <div class="kicker">PEMBUKAAN &middot; GAMBARAN BESAR PROSES END-TO-END</div>
      <h2>Peta Besar: <span class="hl-green">7 Langkah</span> Dari Nol Sampai Live HTTPS</h2>
      <p class="subtitle">AI membantu menulis kodenya; kamu memimpin <strong>desain, isi asli, dan kualitas</strong> lewat 7 langkah (<code>Phase 1–7</code>) dalam 3 kelompok ini:</p>
      <div style="display:grid; grid-template-columns:repeat(7, minmax(0,1fr)); gap:7px; margin-bottom:5px;">
        <div style="grid-column:span 3; background:#E8F0FE; border:1px solid #C6DAFC; border-radius:7px; padding:2.5px 8px; text-align:center; font-family:var(--font-title); font-size:9.3px; font-weight:700; color:#174EA6; letter-spacing:0.3px;">1. DESAIN &amp; DATA (PHASE 1–3)</div>
        <div style="grid-column:span 2; background:#FEF7E0; border:1px solid #FDE293; border-radius:7px; padding:2.5px 8px; text-align:center; font-family:var(--font-title); font-size:9.3px; font-weight:700; color:#B06000; letter-spacing:0.3px;">2. BUILD &amp; CEK HP (P4–P5)</div>
        <div style="grid-column:span 2; background:#E6F4EA; border:1px solid #A8DAB5; border-radius:7px; padding:2.5px 8px; text-align:center; font-family:var(--font-title); font-size:9.3px; font-weight:700; color:#137333; letter-spacing:0.3px;">3. PUBLISH GRATIS (P6–P7)</div>
      </div>
      <div style="display:grid; grid-template-columns:repeat(7, minmax(0,1fr)); gap:7px;">
        <div class="card tint-blue phase-step-card is-active" id="s03-p0" onclick="selectIntroPhase(0)" style="padding:8px 7px; gap:3px; text-align:center;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 1</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#174EA6;">Pilih Desain</div>
          <div style="font-size:9.4px; color:#3C4043;">Gaya, warna &amp; layout</div>
        </div>
        <div class="card tint-red phase-step-card" id="s03-p1" onclick="selectIntroPhase(1)" style="padding:8px 7px; gap:3px; text-align:center;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 2</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#C5221F;">Isi Data Asli</div>
          <div style="font-size:9.4px; color:#3C4043;">Formulir biodata</div>
        </div>
        <div class="card tint-yellow phase-step-card" id="s03-p2" onclick="selectIntroPhase(2)" style="padding:8px 7px; gap:3px; text-align:center; border:1.6px solid #FBBC04;">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 3</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#B06000;">APPROVE</div>
          <div style="font-size:9.4px; color:#3C4043;">Setujui ringkasan</div>
        </div>
        <div class="card tint-blue phase-step-card" id="s03-p3" onclick="selectIntroPhase(3)" style="padding:8px 7px; gap:3px; text-align:center;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 4</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#174EA6;">AI Build</div>
          <div style="font-size:9.4px; color:#3C4043;">HTML, CSS &amp; JS</div>
        </div>
        <div class="card tint-green phase-step-card" id="s03-p4" onclick="selectIntroPhase(4)" style="padding:8px 7px; gap:3px; text-align:center;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 5</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#137333;">Cek &amp; Rapikan</div>
          <div style="font-size:9.4px; color:#3C4043;">Tes HP 375px</div>
        </div>
        <div class="card surface phase-step-card" id="s03-p5" onclick="selectIntroPhase(5)" style="padding:8px 7px; gap:3px; text-align:center; background:#F8F9FA; border:1.2px solid #DADCE0;">
          <div class="card-top-bar" style="background:#5F6368;"></div>
          <span class="pill" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto; background:#E8EAED; color:#3C4043;">PHASE 6</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#3C4043;">Simpan GitHub</div>
          <div style="font-size:9.4px; color:#5F6368;">Upload aman</div>
        </div>
        <div class="card tint-green phase-step-card" id="s03-p6" onclick="selectIntroPhase(6)" style="padding:8px 7px; gap:3px; text-align:center; border:1.6px solid #34A853;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="font-size:8.8px; padding:1.5px 6px; margin:0 auto;">PHASE 7</span>
          <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#137333;">Vercel Live!</div>
          <div style="font-size:9.4px; color:#3C4043;">Online HTTPS</div>
        </div>
      </div>

      <div style="display:flex; align-items:center; justify-content:space-between; gap:10px; background:#F8FAFF; border:1.4px solid #C6DAFC; border-radius:10px; padding:7px 12px; margin-top:7px;">
        <div style="display:flex; align-items:center; gap:9px; min-width:0; flex:1;">
          <span id="s03-role-pill" class="pill blue" style="font-size:9px; padding:2px 8px; flex-shrink:0;">KAMU MEMILIH</span>
          <div id="s03-phase-tip" style="font-size:11.4px; color:#202124; line-height:1.35;"><strong>Phase 1 — Pilih Desain:</strong> AI menuntunmu memilih gaya, warna, &amp; layout bertahap sebelum menulis kode.</div>
        </div>
        <div style="display:flex; align-items:center; gap:6px; flex-shrink:0;">
          <span id="s03-out-pill" style="font-family:var(--font-code); font-size:9.3px; font-weight:700; color:#137333; background:#E6F4EA; border:1px solid #A8DAB5; padding:2.5px 8px; border-radius:999px;">Output: Pilihan Desain</span>
        </div>
      </div>

      <div class="grid-2" style="margin-top:8px; align-items:stretch; flex:1; min-height:0;">
        <div class="card tint-red" style="padding:13px 15px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <div style="font-family:var(--font-title); font-size:13.2px; font-weight:700; color:#C5221F;">&#10005; Kalau Langsung Suruh AI Coding</div>
            <div style="font-size:11.6px; color:#3C4043; margin-top:3px; line-height:1.42;">AI menebak warna acak, mengarang proyek palsu (<em>Lorem Ipsum</em>), atau memakai framework rumit yang bikin pemula bingung!</div>
          </div>
          {SVG_S03_CHAOS}
        </div>
        <div class="card tint-green" style="padding:13px 15px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <div style="font-family:var(--font-title); font-size:13.2px; font-weight:700; color:#137333;">&#10003; Aturan Emas Design Wizard</div>
            <div style="font-size:11.6px; color:#3C4043; margin-top:3px; line-height:1.42;">AI <strong>belum boleh masuk tahap Build &amp; Publish (Phase 4–7)</strong> sebelum kamu memilih desain (Phase 1), mengisi data asli (Phase 2), &amp; ketik <strong><code>APPROVE</code></strong> (Phase 3)!</div>
          </div>
          {SVG_S03_CONTROLLED}
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S05 · COVER BAB 1 — WEB FUNDAMENTALS & PORTFOLIO CONTENT (0.0m TRANSITION)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="BAB 1 &middot; 13 MENIT &middot; 2 DEMO INTERAKTIF",
            title="Web Fundamentals &amp; Portfolio Content",
            description="Pahami peran HTML, CSS, JS, alur kerja web statis, dan struktur isi portfolio yang jelas.",
            chips=[
                ("1.1", "HTML, CSS, JS + Demo", "Tahu peran 3 file tanpa hafal kode"),
                ("1.2", "Arsitektur Web 4-Kotak", "Laptop &rarr; Browser &rarr; GitHub &rarr; Vercel"),
                ("1.3", "10 Detik &amp; 7 Essential Sections", "Bedah muhammadhaerul.tech secara langsung"),
            ],
            footer_label=footer,
            data_title="Cover Bab 1 — Web Fundamentals & Portfolio Content",
            notes="Alokasi waktu: 0.0 menit. Pembatas Bab 1: perkenalkan singkat 3 topik inti Bab 1 selama ~10 detik lalu langsung masuk ke slide HTML, CSS, & JavaScript.",
        )
    )

    # =========================================================================
    # S06 · BAB 1 — 3 KOMPONEN INTI WEBSITE: HTML, CSS, JS (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 1 — 3 Komponen Inti Website (HTML, CSS, JavaScript)" data-notes="Alokasi waktu: 2.0 menit. Masuk Bab 1 (Web Fundamentals &amp; Portfolio Content): kenalkan fungsi 3 file utama tanpa perlu hafal kode, plus contoh perintah ke AI untuk tiap file.">
      <div class="kicker">BAB 1 &middot; WEB FUNDAMENTALS &amp; PORTFOLIO CONTENT</div>
      <h2>3 Komponen Inti Website: <span class="hl-blue">HTML</span>, <span class="hl-red">CSS</span>, &amp; <span class="hl-yellow">JavaScript</span></h2>
      <p class="subtitle">Kamu nggak perlu hafal kodenya &mdash; cukup tahu tugas 3 file ini supaya tahu file mana yang perlu diperbaiki AI.</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-blue" style="padding:13px 15px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <span class="pill blue">1. HTML (index.html)</span>
            <div class="card-title" style="margin-top:6px;">Struktur &amp; Isi Halaman</div>
            <div class="card-body" style="font-size:11.8px; margin-top:4px;">
              <ul>
                <li>Menyusun <strong>apa yang tampil</strong>: nama, bio, daftar proyek, foto, &amp; link.</li>
                <li><strong>Edit file ini</strong> saat ingin menambah atau mengubah teks dan section.</li>
              </ul>
            </div>
            <div class="mini-box" style="margin-top:7px; padding:6px 9px; font-size:10.8px; background:#FFFFFF; border-color:#C6DAFC;"><strong style="color:#174EA6;">Contoh ke AI:</strong> &ldquo;Tambahkan section Certifications di <code>index.html</code>.&rdquo;</div>
          </div>
          {SVG_S06_HTML}
        </div>
        <div class="card tint-red" style="padding:13px 15px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <span class="pill red">2. CSS (style.css)</span>
            <div class="card-title" style="margin-top:6px;">Tampilan &amp; Layout HP</div>
            <div class="card-body" style="font-size:11.8px; margin-top:4px;">
              <ul>
                <li>Mengatur <strong>visual styling</strong>: color, font, spacing card, &amp; responsive layout.</li>
                <li><strong>Edit file ini</strong> saat warna pudar, rapat, atau layout HP berantakan.</li>
              </ul>
            </div>
            <div class="mini-box" style="margin-top:7px; padding:6px 9px; font-size:10.8px; background:#FFFFFF; border-color:#F6AEA9;"><strong style="color:#C5221F;">Contoh ke AI:</strong> &ldquo;Ganti warna utama jadi biru tua di <code>style.css</code>.&rdquo;</div>
          </div>
          {SVG_S06_CSS}
        </div>
        <div class="card tint-yellow" style="padding:13px 15px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-yellow"></div>
          <div>
            <span class="pill yellow">3. JavaScript (script.js)</span>
            <div class="card-title" style="margin-top:6px;">Interaksi Saat Diklik</div>
            <div class="card-body" style="font-size:11.8px; margin-top:4px;">
              <ul>
                <li>Menjalankan <strong>aksi button</strong>: Dark Mode, Copy Email, &amp; project filter.</li>
                <li><strong>Edit file ini</strong> saat ingin button bereaksi atau memunculkan toast notif.</li>
              </ul>
            </div>
            <div class="mini-box" style="margin-top:7px; padding:6px 9px; font-size:10.8px; background:#FFFFFF; border-color:#FDE293;"><strong style="color:#B06000;">Contoh ke AI:</strong> &ldquo;Tambah Dark Mode toggle button di <code>script.js</code>.&rdquo;</div>
          </div>
          {SVG_S06_JS}
        </div>
      </div>
      <div class="callout green" style="margin-top:10px;">
        <strong>Kenapa Cukup 3 File Static Ini?</strong> Ringan, bisa langsung dibuka di browser laptop, 0 error install software tambahan, &amp; 100% gratis di-online-kan!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S06 · SIM #1 LIVE TOGGLE HTML / CSS / JS (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-web-slide" data-title="Bab 1 — Demo #1: Live Toggle HTML / CSS / JavaScript" data-notes="Alokasi waktu: 2.5 menit. Demo interaktif #1 langsung setelah pengenalan HTML/CSS/JS: klik HTML Only -> +CSS -> +JS Full, lalu klik langsung tombol Try Dark Mode &amp; Salin Email di kanan agar peserta merasakan perbedaannya.">
      <div class="kicker">BAB 1 &middot; DEMO INTERAKTIF #1</div>
      <h2>Lihat Bedanya: <span class="hl-blue">HTML</span> + <span class="hl-red">CSS</span> + <span class="hl-yellow">JavaScript</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="card surface sync-card" id="sc-w-html" onclick="setWebMode('html')" style="padding:12px 14px; gap:5px; cursor:pointer; justify-content:center;">
            <div class="card-top-bar bar-blue"></div>
            <div style="display:flex; align-items:center; justify-content:space-between; gap:6px;">
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">1. HTML Only (Isi Mentah)</div>
              <span style="font-family:var(--font-code); font-size:9.8px; font-weight:700; color:#174EA6; background:#E8F0FE; padding:1.5px 7px; border-radius:6px;">index.html</span>
            </div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.4;">Semua teks &amp; button sudah ada, tapi masih hitam-putih polos tanpa layout.</div>
          </div>
          <div class="card surface sync-card" id="sc-w-css" onclick="setWebMode('css')" style="padding:12px 14px; gap:5px; cursor:pointer; justify-content:center;">
            <div class="card-top-bar bar-red"></div>
            <div style="display:flex; align-items:center; justify-content:space-between; gap:6px;">
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F;">2. HTML + CSS (Styled Layout)</div>
              <span style="font-family:var(--font-code); font-size:9.8px; font-weight:700; color:#C5221F; background:#FCE8E6; padding:1.5px 7px; border-radius:6px;">+ style.css</span>
            </div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.4;">Langsung berubah jadi modern card dengan font, color palette, &amp; spacing lega!</div>
          </div>
          <div class="card surface sync-card" id="sc-w-js" onclick="setWebMode('js')" style="padding:12px 14px; gap:5px; cursor:pointer; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div style="display:flex; align-items:center; justify-content:space-between; gap:6px;">
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">3. HTML + CSS + JS (Interactive!)</div>
              <span style="font-family:var(--font-code); font-size:9.8px; font-weight:700; color:#137333; background:#E6F4EA; padding:1.5px 7px; border-radius:6px;">+ script.js</span>
            </div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.4;">Klik <strong>Dark Mode</strong>, <strong>Project Filter</strong>, &amp; <strong>Copy Email</strong> di kanan &mdash; langsung bereaksi!</div>
          </div>
          <div class="sim-bar">
            <button type="button" class="btn-ui outline" id="wb-btn-html" onclick="setWebMode('html')" style="padding:5px 10px; font-size:11px;">HTML Only</button>
            <button type="button" class="btn-ui outline" id="wb-btn-css" onclick="setWebMode('css')" style="padding:5px 10px; font-size:11px;">+ CSS</button>
            <button type="button" class="btn-ui green" id="wb-btn-js" onclick="setWebMode('js')" style="padding:5px 10px; font-size:11px;">+ JS Full</button>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Live Mini Website Preview</span>
            <span id="wb-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Active: HTML + CSS + JS</span>
          </div>
          <div id="wb-preview" style="flex:1; min-height:0; border:1.5px solid #DADCE0; border-radius:12px; padding:0; overflow:hidden; background:#FFFFFF; transition:all 0.25s; display:flex; flex-direction:column;"></div>
          <div id="wb-note" class="callout green" style="font-size:11.4px; padding:7px 11px; margin-top:0;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S07 · ★ ARSITEKTUR WEB PORTFOLIO (VERSI RINGKAS & JELAS · 2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 1 — Arsitektur Web Portfolio (Laptop ke Internet Live)" data-notes="Alokasi waktu: 2.5 menit. Setelah peserta melihat langsung cara kerja HTML/CSS/JS, jelaskan arsitektur website statis secara ringkas dari kiri ke kanan dalam 4 kotak besar: File di Laptop -> Langsung Dibuka Browser -> Simpan di GitHub -> Online Gratis di Vercel.">
      <div class="kicker">BAB 1 &middot; ARSITEKTUR WEB PORTFOLIO (RINGKAS)</div>
      <h2>Arsitektur Web Portfolio: <span class="hl-blue">File Laptop</span> &rarr; <span class="hl-green">Live di Internet</span></h2>
      <p class="subtitle">Begitu 3 file tadi jadi, begini alur perjalanannya &mdash; <strong>tanpa server rumit, tanpa database, &amp; tanpa biaya bulanan!</strong></p>

      <div class="card surface" style="padding:10px 14px; flex:1; min-height:0; justify-content:space-between; gap:8px; background:#FFFFFF;">
        <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; flex-wrap:nowrap;">
          <div style="display:flex; align-items:center; gap:5px;">
            <button type="button" id="arch-tab-0" class="btn-ui outline" onclick="selectArchStep(0, true)" style="padding:4px 9px; font-size:10.5px;">1. Folder Laptop</button>
            <button type="button" id="arch-tab-1" class="btn-ui outline" onclick="selectArchStep(1, true)" style="padding:4px 9px; font-size:10.5px;">2. Browser Lokal</button>
            <button type="button" id="arch-tab-2" class="btn-ui outline" onclick="selectArchStep(2, true)" style="padding:4px 9px; font-size:10.5px;">3. GitHub</button>
            <button type="button" id="arch-tab-3" class="btn-ui outline" onclick="selectArchStep(3, true)" style="padding:4px 9px; font-size:10.5px;">4. Vercel Live</button>
          </div>
          <div style="display:flex; align-items:center; gap:6px; flex-shrink:0;">
            <span id="arch-url-pill" style="font-family:var(--font-code); font-size:10px; font-weight:700; padding:3px 10px; border-radius:999px; background:#E8F0FE; color:#174EA6; border:1px solid #C6DAFC;">file:///portfolio/index.html</span>
          </div>
        </div>
        {SVG_ARCH_WEB_SIMPLE}
        <div id="arch-live-tip" class="callout" style="margin-top:0; padding:6px 11px; font-size:11.4px; display:flex; align-items:center; justify-content:space-between; gap:10px;">
          <span id="arch-tip-text"><strong>Klik tab atau kotak mana saja:</strong> Ikuti perjalanan 4 file statis dari laptop sampai live HTTPS gratis!</span>
          <span id="arch-tip-badge" class="pill blue" style="font-size:9.2px; padding:2px 8px; flex-shrink:0;">TAHAP 1 / 4</span>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:8px;">
        <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.3px; padding:7px 10px;"><strong>1. Terpisah Rapi:</strong> Isi (HTML), Gaya (CSS), &amp; Aksi (JS) dipisah agar mudah direvisi AI.</div>
        <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:11.3px; padding:7px 10px;"><strong>2. Tanpa Server Rumit:</strong> Cukup klik-ganda <code>index.html</code> untuk langsung cek di laptop.</div>
        <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.3px; padding:7px 10px;"><strong>3. Update Otomatis:</strong> Upload proyek baru ke GitHub &rarr; Vercel otomatis perbarui link live!</div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S09 · ATURAN 10 DETIK PERTAMA (muhammadhaerul.tech) (3.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 1 — Aturan 10 Detik Pertama (Bedah muhammadhaerul.tech)" data-notes="Alokasi waktu: 3.0 menit. Bedah contoh nyata Hero muhammadhaerul.tech: apa 4 hal yang wajib langsung kebaca HR dalam 10 detik pertama sebelum scroll.">
      <div class="kicker">BAB 1 &middot; KESAN PERTAMA RECRUITER</div>
      <h2>Aturan <span class="hl-blue">10 Detik Pertama</span> (Hero Section)</h2>
      <p class="subtitle">HR memutuskan lanjut baca atau tutup tab dalam beberapa detik awal. Pastikan <strong>4 hal ini</strong> langsung jelas di atas!</p>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="card surface" style="padding:13px 16px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">Contoh Nyata: <code>muhammadhaerul.tech</code></span>
            <div style="display:flex; align-items:center; gap:6px;">
              <button type="button" id="hero-ann-reset" class="btn-ui outline" onclick="selectHeroCallout(0)" style="padding:2px 8px; font-size:9.6px; display:none;">Tampilkan Semua (4)</button>
              <span class="pill green" style="font-size:9.5px; padding:2px 8px;">4/4 Kriteria Pass</span>
            </div>
          </div>
          <div style="position:relative; border:1.5px solid #4285F4; border-radius:11px; overflow:hidden; background:#FFF; height:274px;">
            <img src="assets/P01/ref_haerul_hero.png" alt="Contoh Hero Section muhammadhaerul.tech dengan anotasi 4 elemen wajib" style="width:calc(100% + 14px); max-width:none; height:100%; object-fit:cover; object-position:left top; display:block;" />
            <!-- Soft bottom fade so clipped second stats row disappears cleanly -->
            <div style="position:absolute; left:0; right:0; bottom:0; height:16px; background:linear-gradient(to top, #FFFFFF 55%, rgba(255,255,255,0)); pointer-events:none;"></div>
            <!-- Crisp Red Callout Annotation Overlay (synced with 4 right-hand cards) -->
            <svg viewBox="0 0 600 300" preserveAspectRatio="none" style="position:absolute; inset:0; width:100%; height:100%; overflow:visible;" role="img" aria-label="Anotasi tanda panah merah 4 elemen utama layar pembuka portfolio">
              <defs>
                <marker id="redArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
                  <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#EA4335"/>
                </marker>
              </defs>

              <!-- 1. Peran Spesifik -->
              <g id="hero-ann-1" onclick="selectHeroCallout(1)" style="cursor:pointer; transition:opacity 0.25s ease;">
                <rect x="244" y="64" width="118" height="19" rx="5" fill="rgba(234,67,53,0.08)" stroke="#EA4335" stroke-width="1.8" stroke-dasharray="4 2.5"/>
                <rect x="14" y="61" width="144" height="24" rx="12" fill="#EA4335"/>
                <text x="86" y="76.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">1 &middot; Peran Spesifik</text>
                <path d="M 160 73 L 239 73" fill="none" stroke="#EA4335" stroke-width="2.4" marker-end="url(#redArr)"/>
              </g>

              <!-- 2. Tagline Kuat -->
              <g id="hero-ann-2" onclick="selectHeroCallout(2)" style="cursor:pointer; transition:opacity 0.25s ease;">
                <rect x="132" y="89" width="344" height="94" rx="9" fill="rgba(234,67,53,0.05)" stroke="#EA4335" stroke-width="1.8" stroke-dasharray="5 3"/>
                <rect x="444" y="47" width="142" height="24" rx="12" fill="#EA4335"/>
                <text x="515" y="62.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">2 &middot; Tagline Kuat</text>
                <path d="M 498 72 Q 492 84 479 95" fill="none" stroke="#EA4335" stroke-width="2.4" marker-end="url(#redArr)"/>
              </g>

              <!-- 3. Bukti Jujur -->
              <g id="hero-ann-3" onclick="selectHeroCallout(3)" style="cursor:pointer; transition:opacity 0.25s ease;">
                <rect x="135" y="255" width="340" height="29" rx="14" fill="rgba(234,67,53,0.08)" stroke="#EA4335" stroke-width="1.8" stroke-dasharray="4 2.5"/>
                <rect x="14" y="214" width="118" height="24" rx="12" fill="#EA4335"/>
                <text x="73" y="229.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">3 &middot; Bukti Jujur</text>
                <path d="M 76 239 Q 84 268 130 269" fill="none" stroke="#EA4335" stroke-width="2.4" marker-end="url(#redArr)"/>
              </g>

              <!-- 4. Tombol Aksi (CTA) -->
              <g id="hero-ann-4" onclick="selectHeroCallout(4)" style="cursor:pointer; transition:opacity 0.25s ease;">
                <rect x="255" y="193" width="98" height="54" rx="10" fill="rgba(234,67,53,0.08)" stroke="#EA4335" stroke-width="1.8" stroke-dasharray="4 2.5"/>
                <rect x="426" y="207" width="160" height="24" rx="12" fill="#EA4335"/>
                <text x="506" y="222.5" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.2" font-weight="700" fill="#FFFFFF">4 &middot; CTA Button</text>
                <path d="M 424 219 L 358 219" fill="none" stroke="#EA4335" stroke-width="2.4" marker-end="url(#redArr)"/>
              </g>
            </svg>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:7px; font-size:11.2px;">
            <div class="mini-box" style="padding:6px 9px; background:#E8F0FE; border-color:#C6DAFC;"><strong>1 &amp; 2 · Peran + Tagline:</strong> Langsung terbaca profesi &amp; nilai tambah dalam 10 detik pertama.</div>
            <div class="mini-box" style="padding:6px 9px; background:#E6F4EA; border-color:#A8DAB5;"><strong>3 &amp; 4 · Bukti + CTA:</strong> Fakta asli + button <code>View my work</code> &amp; link kontak 1-klik.</div>
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; justify-content:space-between; gap:9px;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <div style="display:flex; align-items:center; justify-content:space-between; gap:6px;">
              <span class="pill green">4 ELEMEN WAJIB UNTUK PEMULA</span>
              <span style="font-size:10px; font-weight:600; color:#137333;">Klik item untuk sorot &rarr;</span>
            </div>
            <div style="display:flex; flex-direction:column; gap:8.5px; margin-top:10px;">
              <div class="mini-box" id="hero-card-1" onclick="selectHeroCallout(1)" style="cursor:pointer; transition:all 0.2s;"><strong style="color:#C5221F;">1. Peran Spesifik:</strong> Belum kerja? Tulis target kariermu (mis. <em>Junior Data Analyst</em>).</div>
              <div class="mini-box" id="hero-card-2" onclick="selectHeroCallout(2)" style="cursor:pointer; transition:all 0.2s;"><strong style="color:#C5221F;">2. Tagline Kuat:</strong> Hindari <em>&ldquo;Selamat datang di web saya&rdquo;</em> &mdash; tulis value yang kamu bawa!</div>
              <div class="mini-box" id="hero-card-3" onclick="selectHeroCallout(3)" style="cursor:pointer; transition:all 0.2s;"><strong style="color:#C5221F;">3. Bukti Jujur:</strong> Pakai fakta asli saja (<strong>jangan mengarang angka</strong>!).</div>
              <div class="mini-box" id="hero-card-4" onclick="selectHeroCallout(4)" style="cursor:pointer; transition:all 0.2s;"><strong style="color:#C5221F;">4. CTA Button:</strong> <code>View Projects</code> + link LinkedIn/GitHub/Email 1-klik.</div>
            </div>
          </div>
          <div class="callout green" style="font-size:11.3px; padding:7.5px 10.5px; margin-top:0;">
            <strong>Tes 10 Detik:</strong> Tunjukkan Hero section-mu ke teman selama 10 detik &mdash; langsung paham bidangmu?
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S10 · SIM #2 BREAKDOWN 7 ESSENTIAL SECTIONS (3.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-sec-slide" data-title="Bab 1 — Demo #2: 7 Seksi Penting Portfolio" data-notes="Alokasi waktu: 3.0 menit. Demo #2: klik cepat 7 seksi penting di 1 halaman portfolio (Hero Section, Profile, Educations, Experiences, Skills &amp; Projects, Awards &amp; Certifications, Contact &amp; CTA) lengkap dengan anotasi panah merah dan contoh prompt ke AI untuk tiap seksi.">
      <div class="kicker">BAB 1 &middot; DEMO INTERAKTIF #2</div>
      <h2><span class="hl-blue">7 Essential Sections</span> dalam 1 Halaman Portfolio</h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div class="card surface" style="padding:12px 14px; gap:9px; justify-content:space-between;">
          <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#5F6368;">KLIK SECTION UNTUK MELIHAT ISINYA:</div>
          <div style="display:flex; flex-direction:column; justify-content:space-between; gap:6px; flex:1;" id="sec-wireframe">
            <button type="button" class="wf-btn active" id="wf-0" onclick="setSecIdx(0)" style="padding:8.5px 12px;"><span>1. Hero Section</span><span class="wf-tag">10 detik awal</span></button>
            <button type="button" class="wf-btn" id="wf-1" onclick="setSecIdx(1)" style="padding:8.5px 12px;"><span>2. Profile</span><span class="wf-tag">Singkat &amp; padat</span></button>
            <button type="button" class="wf-btn" id="wf-2" onclick="setSecIdx(2)" style="padding:8.5px 12px;"><span>3. Educations</span><span class="wf-tag">Dasar akademik</span></button>
            <button type="button" class="wf-btn" id="wf-3" onclick="setSecIdx(3)" style="padding:8.5px 12px;"><span>4. Experiences</span><span class="wf-tag">Rekam jejak</span></button>
            <button type="button" class="wf-btn" id="wf-4" onclick="setSecIdx(4)" style="padding:8.5px 12px;"><span>5. Skills &amp; Projects</span><span class="wf-tag">Bukti utama &#9733;</span></button>
            <button type="button" class="wf-btn" id="wf-5" onclick="setSecIdx(5)" style="padding:8.5px 12px;"><span>6. Awards &amp; Certifications</span><span class="wf-tag">Kredibilitas</span></button>
            <button type="button" class="wf-btn" id="wf-6" onclick="setSecIdx(6)" style="padding:8.5px 12px;"><span>7. Contact &amp; CTA</span><span class="wf-tag">1-klik kontak</span></button>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:7px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
            <span id="sec-title" style="font-family:var(--font-title); font-size:15.5px; font-weight:700; color:#1A73E8;">1. Hero Section</span>
            <span id="sec-pill" class="pill blue" style="font-size:9.8px; padding:2px 9px;">Section 1 / 7</span>
          </div>
          <!-- Live Screenshot Sample from muhammadhaerul.tech -->
          <div style="border:1.5px solid #C6DAFC; border-radius:10px; overflow:hidden; background:#FFFFFF; display:flex; flex-direction:column; flex-shrink:0;">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; padding:4px 10px; background:#F1F3F4; border-bottom:1px solid #E0E3E7;">
              <div style="display:flex; align-items:center; gap:4px;">
                <span style="width:7px; height:7px; border-radius:50%; background:#EA4335; display:inline-block;"></span>
                <span style="width:7px; height:7px; border-radius:50%; background:#FBBC04; display:inline-block;"></span>
                <span style="width:7px; height:7px; border-radius:50%; background:#34A853; display:inline-block;"></span>
              </div>
              <span id="sec-ss-url" style="font-family:var(--font-code); font-size:9.4px; font-weight:700; color:#137333; background:#FFFFFF; border:1px solid #DADCE0; border-radius:999px; padding:1px 10px;">&#128274; muhammadhaerul.tech/#hero</span>
              <div id="sec-subtabs" style="display:flex; align-items:center; gap:4px;">
                <span style="font-size:9px; font-weight:700; color:#174EA6; background:#E8F0FE; border-radius:999px; padding:1px 7px;">Sample Nyata</span>
              </div>
            </div>
            <div style="height:234px; overflow:hidden; background:#FFFFFF; position:relative; display:flex; align-items:center; justify-content:center;">
              <div id="sec-ss-stage" style="position:relative; width:416px; height:234px; max-width:100%; flex-shrink:0;">
                <img id="sec-ss-img" src="assets/P01/ref_haerul_hero.png" alt="Sample nyata seksi Hero dari muhammadhaerul.tech" style="width:100%; height:100%; object-fit:fill; display:block;" />
                <svg id="sec-ss-ann" viewBox="0 0 600 338" style="position:absolute; inset:0; width:100%; height:100%; overflow:visible; pointer-events:none;" aria-hidden="true"></svg>
              </div>
            </div>
          </div>
          <div id="sec-why" class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.2px; padding:6px 10px; line-height:1.38;"></div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:7px;">
            <div id="sec-do" class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11px; padding:6px 9px; line-height:1.38;"></div>
            <div id="sec-avoid" class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11px; padding:6px 9px; line-height:1.38;"></div>
          </div>
          <div id="sec-prompt" class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:11.1px; padding:6px 10px; line-height:1.38;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # [HIDDEN FROM BAB 1] PROJECT STORYTELLING P-A-R + NDA DUMMY DATA
    # =========================================================================
    if False:
        slides.append(f"""
    <section class="slide" data-title="Bab 1 — Cara Menulis Proyek (Rumus P-A-R) &amp; NDA" data-notes="Alokasi waktu: 2.0 menit. Ajarkan rumus Problem -> Action -> Result lewat perbandingan kartu proyek Website Portfolio Before vs After, plus solusi aman untuk proyek kantor yang rahasia (pakai data dummy).">
      <div class="kicker">BAB 1 &middot; MENULIS PROYEK YANG MENARIK HR</div>
      <h2>Cara Menulis Proyek: Rumus <span class="hl-green">P &rarr; A &rarr; R</span></h2>
      <p class="subtitle">Jangan cuma taruh judul! Pakai 3 kalimat ringkas: <strong>Problem</strong> (masalah), <strong>Action</strong> (solusi &amp; tools), &amp; <strong>Result</strong> (dampak nyata).</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-red" style="padding:15px 17px; gap:16px; justify-content:center;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">&#10005; CONTOH LEMAH (TERLALU SINGKAT)</span>
          {SVG_S11_WEAK_CARD}
          <div class="mini-box" style="background:#FFF; border-color:#F6AEA9; font-size:12.2px; line-height:1.48; padding:11px 13px;">
            <strong style="color:#C5221F;">Kenapa kurang kuat?</strong> Recruiter tidak tahu masalah apa yang diselesaikan, tools-nya apa saja, maupun hasilnya &mdash; mudah dilewati!
          </div>
        </div>
        <div class="card tint-green" style="padding:15px 17px; gap:16px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">&#10003; CONTOH KUAT (FORMAT P &rarr; A &rarr; R)</span>
          {SVG_S11_STRONG_CARD}
          <div class="callout yellow" style="font-size:11.8px; padding:10px 12px; line-height:1.45; margin-top:0;">
            <strong>Proyek Kantor / NDA?</strong> Tulis &ldquo;Link demo: private&rdquo; atau bikin demo memakai <strong>data dummy / sintetis</strong> &mdash; jangan bocorkan data asli perusahaan!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S11 · COVER BAB 2 — 7-PHASE BUILDING WEB PORTFOLIO WITH AI (0.0m TRANSITION)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-red",
            kicker="BAB 2 &middot; 22 MENIT &middot; PHASE 1–7 &middot; 2 DEMO INTERAKTIF",
            title="7-Phase Building Web Portfolio with AI",
            description="Alur terstruktur dari Phase 1 hingga Phase 7: pilih style, isi data asli, build static, cek HP, hingga publish live di Vercel.",
            chips=[
                ("2.1", "Phase 1–3 &middot; Design &amp; Data", "Pilih style, isi form, &amp; APPROVE"),
                ("2.2", "Phase 4–5 &middot; Build &amp; Mobile", "3 file statis, cek HP 375px &amp; fix"),
                ("2.3", "Phase 6–7 &middot; GitHub &amp; Live", "Privasi aman, GitHub, &amp; Vercel Live"),
            ],
            footer_label=footer,
            data_title="Cover Bab 2 — 7-Phase Building Web Portfolio with AI",
            notes="Alokasi waktu: 0.0 menit. Pembatas Bab 2: transisi cepat (~10 detik) dari Web Fundamentals & Portfolio Content menuju alur lengkap Phase 1–7 Building Web Portfolio with AI.",
        )
    )

    # =========================================================================
    # [HIDDEN FROM BAB 2] ARSITEKTUR DESIGN THINKING × PROMPT & DEMO PROMPT LAB
    # =========================================================================
    if False:
        slides.append(f"""
    <section class="slide" data-title="Bab 2 — Arsitektur Design Thinking &times; Prompt Wizard" data-notes="Alokasi waktu: 2.5 menit. Masuk Bab 2 (7-Phase Building Web Portfolio with AI): tunjukkan secara sederhana kenapa prompt kita terstruktur rapi — menggabungkan 5 langkah Design Thinking (urut Phase 1 sampai 5–7) dengan 4 blok utama Prompt Wizard di bawah.">
      <div class="kicker">BAB 2 &middot; 7-PHASE BUILDING WEB PORTFOLIO WITH AI</div>
      <h2>Arsitektur <span class="hl-red">Design Thinking</span> &times; <span class="hl-blue">4 Blok Prompt Wizard</span></h2>
      <p class="subtitle">Kenapa hasil AI dari metode kita jauh lebih rapi? Karena cara berpikir desain manusia di atas diterjemahkan jadi <strong>4 blok instruksi jelas</strong> di bawah:</p>

      <div class="card surface" style="padding:12px 15px; flex:1; min-height:0; justify-content:center; background:#FFFFFF;">
        {SVG_ARCH_DT_SIMPLE}
      </div>

      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:10px;">
        <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.6px; padding:8px 11px;"><strong>1. Urut Phase 1&rarr;7:</strong> AI tidak boleh langsung coding sebelum desain &amp; data disepakati.</div>
        <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:11.6px; padding:8px 11px;"><strong>2. Kunci Data Asli:</strong> Blok #4 memaksa AI memakai biodata aslimu (0 teks karangan!).</div>
        <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.6px; padding:8px 11px;"><strong>3. Siap Salin:</strong> Keempat blok ini sudah jadi 1 paket di <code>Prompt Playbook</code>!</div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

        slides.append(f"""
    <section class="slide" id="sim-prompt-slide" data-title="Bab 2 — Demo #3: Prompt Asal vs Interactive Wizard" data-notes="Alokasi waktu: 2.0 menit. Demo #3: bandingkan langsung hasil AI dari prompt 1 kalimat singkat vs 7-Phase Interactive Design Wizard (berlaku di ChatGPT, Gemini, & Claude).">
      <div class="kicker">BAB 2 &middot; DEMO INTERAKTIF #3</div>
      <h2>Bandingkan Hasil: <span class="hl-red">Prompt Asal</span> vs <span class="hl-green">Design Wizard</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:9px;">
          <div class="card tint-red sync-card" id="sc-pr-weak" onclick="setPromptLab('weak')" style="padding:13px 15px; gap:7px; cursor:pointer; justify-content:center;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#C5221F;">&#10005; Mode 1: Prompt 1 Kalimat</div>
            <div style="font-family:var(--font-code); font-size:10.6px; background:#FFF; border:1px solid #FAD2CF; border-radius:7px; padding:8px 10px; color:#202124;">&ldquo;Buatin website portfolio dong buat aku.&rdquo;</div>
            <div style="font-size:11.4px; color:#3C4043; line-height:1.42;">Tanpa pilihan desain, tanpa data asli, tanpa persetujuan sebelum coding.</div>
          </div>
          <div class="card tint-green sync-card" id="sc-pr-strong" onclick="setPromptLab('strong')" style="padding:13px 15px; gap:7px; cursor:pointer; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333;">&#10003; Mode 2: Interactive Design Wizard</div>
            <div style="font-family:var(--font-code); font-size:10.3px; background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:8px 10px; color:#202124;">Pilih Desain &rarr; Isi Formulir Data &rarr; Ketik APPROVE &rarr; Build HTML/CSS/JS</div>
            <div style="font-size:11.4px; color:#3C4043; line-height:1.42;">Memakai 4 blok prompt terstruktur &mdash; berlaku di <strong>ChatGPT, Gemini, &amp; Claude</strong>!</div>
          </div>
          <div class="sim-bar">
            <button type="button" class="btn-ui outline" id="pl-btn-weak" onclick="setPromptLab('weak')" style="padding:5px 11px; font-size:11px;">1. Hasil Prompt Asal</button>
            <button type="button" class="btn-ui green" id="pl-btn-strong" onclick="setPromptLab('strong')" style="padding:5px 11px; font-size:11px;">2. Hasil Wizard</button>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Perbandingan Output AI</span>
            <span id="pl-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Quality Score: 96 / 100</span>
          </div>
          <div id="pl-preview" style="flex:1; background:#FFF; border:1.5px solid #DADCE0; border-radius:11px; padding:14px; display:flex; flex-direction:column; justify-content:center; gap:9px;"></div>
          <div class="kpi-strip" style="grid-template-columns:repeat(4,1fr);">
            <div class="kpi-mini"><div class="k-num" id="pl-k1" style="font-size:14px;">98%</div><div class="k-lbl">Data Asli</div></div>
            <div class="kpi-mini"><div class="k-num" id="pl-k2" style="font-size:14px;">95%</div><div class="k-lbl">Desain Rapi</div></div>
            <div class="kpi-mini"><div class="k-num" id="pl-k3" style="font-size:14px;">96%</div><div class="k-lbl">Siap HP</div></div>
            <div class="kpi-mini"><div class="k-num" id="pl-k4" style="font-size:14px;">95%</div><div class="k-lbl">Siap Online</div></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S12 · PHASE 1: PILIH DESAIN BARENG AI (3 KELOMPOK SIMPEL · 3.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 2 — Phase 1: Pilih Desain Bareng AI (3 Kelompok Simpel)" data-notes="Alokasi waktu: 3.5 menit. Sederhanakan 10 dimensi Phase 1 (A–J) menjadi 3 kelompok mudah beserta contoh jawaban singkat ke AI. Peserta tidak perlu menghafalnya karena AI akan menanyakan satu per satu saat praktik.">
      <div class="kicker">BAB 2 &middot; PHASE 1 — DESIGN SELECTION</div>
      <h2>Phase 1: <span class="hl-blue">Pilih Desain Bareng AI</span> (Cukup 3 Kelompok!)</h2>
      <p class="subtitle">Nggak perlu hafal 10 pilihan desain (<code>A–J</code>) sekarang &mdash; AI Wizard akan mewawancaraimu satu per satu dalam 3 kelompok ini:</p>
      <div style="display:flex; align-items:center; justify-content:space-between; gap:10px; background:#F8FAFF; border:1.2px solid #C6DAFC; border-radius:9px; padding:6px 12px; margin-bottom:8px; font-size:11.2px;">
        <span><strong style="color:#174EA6;">Cara Mulai Phase 1:</strong> Copy <strong>Master Prompt</strong> dari <code>Prompt Playbook</code> &rarr; Paste ke <strong>ChatGPT / Gemini / Claude</strong> &rarr; AI bertanya A–J bertahap!</span>
        <span class="pill blue" style="font-size:9px; padding:1.5px 8px; flex-shrink:0;">0 Coding</span>
      </div>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-blue" style="padding:12px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <span class="pill blue">KELOMPOK 1 (A–E)</span>
            <div class="card-title" style="margin-top:5px;">Style, Color &amp; Layout</div>
            <div class="card-body" style="font-size:11.8px; margin-top:4px;">
              <ul>
                <li><strong>Visual Style:</strong> Mis. <em>Clean Minimal</em> atau <em>Dark Cinematic</em>.</li>
                <li><strong>Color Palette &amp; Font:</strong> Mis. <em>Ocean Blue</em> + modern sans font.</li>
                <li><strong>Layout:</strong> Split Hero atau Bento Grid.</li>
              </ul>
            </div>
            <div class="mini-box" style="margin-top:8px; padding:6.5px 9px; font-size:10.6px; background:#FFFFFF; border-color:#C6DAFC;"><strong style="color:#174EA6;">Contoh Jawab:</strong> &ldquo;Clean Minimal, Ocean Blue, Modern Sans, Split Hero.&rdquo;</div>
          </div>
          {SVG_P1_GRP1}
        </div>
        <div class="card tint-yellow" style="padding:12px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-yellow"></div>
          <div>
            <span class="pill yellow">KELOMPOK 2 (F–I)</span>
            <div class="card-title" style="margin-top:5px;">Card, Avatar &amp; Motion</div>
            <div class="card-body" style="font-size:11.8px; margin-top:4px;">
              <ul>
                <li><strong>Card &amp; Button:</strong> Rounded corner, clean border, atau pill button.</li>
                <li><strong>Profile Avatar:</strong> Circular/square photo, atau <em>Initial Avatar</em>.</li>
                <li><strong>Hover Animation:</strong> Subtle hover effect yang ringan &amp; smooth.</li>
              </ul>
            </div>
            <div class="mini-box" style="margin-top:8px; padding:6.5px 9px; font-size:10.6px; background:#FFFFFF; border-color:#FDE293;"><strong style="color:#B06000;">Contoh Jawab:</strong> &ldquo;Rounded card, pill button, Initial Avatar, subtle hover.&rdquo;</div>
          </div>
          {SVG_P1_GRP2}
        </div>
        <div class="card tint-green" style="padding:12px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">KELOMPOK 3 (J)</span>
            <div class="card-title" style="margin-top:5px;">Theme, Language &amp; Header</div>
            <div class="card-body" style="font-size:11.8px; margin-top:4px;">
              <ul>
                <li><strong>Color Theme:</strong> Light Mode, Dark Mode, atau toggle keduanya.</li>
                <li><strong>Language:</strong> Indonesia, English, atau Bilingual.</li>
                <li><strong>Header / Navbar:</strong> <em>Sticky header</em>&nbsp; yang tetap menempel saat scroll.</li>
              </ul>
            </div>
            <div class="mini-box" style="margin-top:8px; padding:6.5px 9px; font-size:10.6px; background:#FFFFFF; border-color:#A8DAB5;"><strong style="color:#137333;">Contoh Jawab:</strong> &ldquo;Light &amp; Dark Mode, Indonesia, sticky header.&rdquo;</div>
          </div>
          {SVG_P1_GRP3}
        </div>
      </div>
      <div class="callout" style="margin-top:8px;">
        <strong>Bingung pilih nanti?</strong> Cukup bilang ke AI: <em>&ldquo;Pakai style Clean Minimal + Ocean Blue + Modern Sans + Split Hero&rdquo;</em> (seperti benchmark <code>muhammadhaerul.tech</code>)!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S13 · PHASE 2 — FORMULIR DATA ASLI (A–D) (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 2 — Phase 2: Isi Formulir Data Asli (A–D)" data-notes="Alokasi waktu: 2.5 menit. Fokus penuh ke Phase 2: jelaskan 4 bagian Formulir Data Portofolio (A Profile &amp; Educations, B Experiences &amp; Skills, C Featured Projects, D Awards/Certs &amp; Foto) yang 100% sinkron dengan 7 Essential Sections, plus aturan 0 secrets dan 0 Lorem Ipsum.">
      <div class="kicker">BAB 2 &middot; PHASE 2 — DATA COLLECTION</div>
      <h2>Phase 2: <span class="hl-blue">Isi Formulir Data Asli</span> (Bagian A–D)</h2>
      <p class="subtitle">Kirim fakta aslimu lewat template siap pakai &mdash; supaya AI mengisi seluruh <strong>7 essential sections</strong> tanpa mengarang <em>Lorem Ipsum</em>!</p>
      <div class="split-60-40" style="align-items:stretch; gap:15px;">
        <div class="card surface" style="padding:14px 16px; gap:9px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div style="flex:1; display:flex; flex-direction:column;">
            <span class="pill blue">FORMULIR DATA PORTOFOLIO (A–D)</span>
            <div style="margin-top:8px;">{SVG_S19_FORM_HEADER}</div>
            <div style="display:flex; flex-direction:column; gap:10px; margin-top:10px; flex:1; justify-content:space-evenly;">
              <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:12.2px; padding:10.5px 13px;">
                <strong>A. Profile &amp; Educations:</strong> Nama, role/target karier, tagline, bio singkat, kampus/jurusan, &amp; link kontak.
              </div>
              <div class="mini-box" style="background:#F8F9FA; border-color:#DADCE0; font-size:12.2px; padding:10.5px 13px;">
                <strong>B. Experiences &amp; Skills:</strong> Pengalaman kerja/magang/organisasi (terbaru di atas) + skills per kategori.
              </div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:12.2px; padding:10.5px 13px;">
                <strong>C. Featured Projects (Min. 2–3):</strong> Nama project, masalah, solusi, tech stack, hasil nyata, &amp; link demo (atau data dummy jika NDA).
              </div>
              <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:12.2px; padding:10.5px 13px;">
                <strong>D. Awards, Certs &amp; Foto:</strong> Penghargaan/sertifikasi relevan, target audiens, &amp; foto <code>assets/foto.jpg</code>.
              </div>
            </div>
          </div>
          <div class="callout" style="font-size:11.5px; padding:8px 11px; margin-top:0;">
            <strong>&#10003; Template Siap Pakai:</strong> Salin &amp; isi <code>Formulir_Data_Portofolio.md</code> lalu tempel langsung ke chat AI!
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card tint-blue" style="padding:13px 15px; gap:9px; justify-content:center;">
            <div class="card-top-bar bar-blue"></div>
            <span class="pill blue">ALUR DATA PHASE 2</span>
            {SVG_P2_DATA_FLOW}
          </div>
          <div class="card surface" style="padding:13px 15px; gap:8px; flex:1; justify-content:space-between;">
            <div class="card-top-bar bar-green"></div>
            <div style="flex:1; display:flex; flex-direction:column;">
              <span class="pill green">CONTOH ISIAN SINGKAT</span>
              <div style="font-family:var(--font-code); font-size:10.5px; line-height:1.65; background:#202124; color:#E8EAED; border-radius:9px; padding:12px 13px; margin-top:9px; flex:1; display:flex; flex-direction:column; justify-content:center;">
                <div><span style="color:#8AB4F8;">A. Nama/Role</span>: Nadia Putri &middot; Data Analyst</div>
                <div><span style="color:#8AB4F8;">   Campus</span>   : S1 Sistem Informasi (Cumlaude)</div>
                <div><span style="color:#81C995;">B. Skills</span>   : SQL, Python, Looker Studio</div>
                <div><span style="color:#FDD663;">C. Project</span>  : Sales Dashboard (Sample Data)</div>
                <div><span style="color:#F28B82;">D. Awards</span>   : Top 10 National Data Hackathon</div>
                <div><span style="color:#F28B82;">   Foto</span>     : assets/foto.jpg (huruf kecil)</div>
              </div>
            </div>
            <div class="callout red" style="font-size:11.2px; padding:7.5px 10px; margin-top:0;">
              <strong>Wajib Aman:</strong> <strong>0 password, 0 API key, 0 NIK!</strong> Proyek kantor ber-NDA wajib pakai data dummy.
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S14 · PHASE 3 — DESIGN CONFIRMATION / APPROVE GATE (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 2 — Phase 3: Cek Ringkasan Desain &amp; APPROVE Gate" data-notes="Alokasi waktu: 2.0 menit. Fokus penuh ke Phase 3: jelaskan 3 hal yang wajib dicek pada ringkasan desain dari AI, lalu demokan klik button APPROVE, REVISE, dan RESET agar peserta paham mekanisme persetujuan sebelum AI mulai menulis kode.">
      <div class="kicker">BAB 2 &middot; PHASE 3 — DESIGN CONFIRMATION (APPROVE GATE)</div>
      <h2>Phase 3: <span class="hl-green">Cek Ringkasan Desain</span> &amp; Ketik APPROVE</h2>
      <p class="subtitle">AI <strong>belum boleh menulis 1 baris kode pun</strong> sebelum kamu memeriksa ringkasan rancangan dan memilih salah satu perintah ini:</p>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div class="card surface" style="padding:14px 16px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div style="flex:1; display:flex; flex-direction:column;">
            <span class="pill blue">4 HAL WAJIB CEK SEBELUM APPROVE</span>
            <div style="display:flex; flex-direction:column; gap:10px; margin-top:10px; flex:1; justify-content:space-evenly;">
              <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:12px; padding:10.5px 12.5px;">
                <strong style="color:#174EA6;">1. Color &amp; Font:</strong> Primary color, background Light/Dark, &amp; typography pairing sudah sesuai selera.
              </div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:12px; padding:10.5px 12.5px;">
                <strong style="color:#137333;">2. Urutan 7 Sections:</strong> Hero &rarr; Profile &rarr; Educations &rarr; Experiences &rarr; Skills &amp; Projects &rarr; Awards &amp; Certs &rarr; Contact.
              </div>
              <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:12px; padding:10.5px 12.5px;">
                <strong style="color:#B06000;">3. Interactive Features:</strong> Dark Mode toggle, Copy Email button, &amp; responsive mobile layout aktif.
              </div>
              <div class="mini-box" style="background:#F8F9FA; border-color:#DADCE0; font-size:12px; padding:10.5px 12.5px;">
                <strong style="color:#202124;">4. 100% Data Asli:</strong> Semua biodata, proyek, &amp; link sesuai Formulir Phase 2 (0 <em>Lorem Ipsum</em>).
              </div>
            </div>
          </div>
          <div class="callout green" style="font-size:11.5px; padding:9px 12px; margin-top:0;">
            <strong>Kenapa Gate Ini Penting?</strong> Revisi warna atau urutan section di Phase 3 cuma butuh <strong>10 detik</strong> &mdash; jauh lebih cepat daripada rombak kode di akhir!
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span class="pill green">SIMULASI PERINTAH PHASE 3</span>
              <span style="font-family:var(--font-title); font-size:10px; font-weight:700; color:#137333;">KLIK BUTTON UNTUK SIMULASI</span>
            </div>
            <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:9px; margin-top:10px;">
              <button type="button" id="gate-btn-approve" class="gate-btn is-active" onclick="setGateSim('approve')" style="background:#137333; color:#FFF; padding:11px 8px;">APPROVE<br/><span style="font-weight:400; font-size:9.8px;">Lanjut Phase 4</span></button>
              <button type="button" id="gate-btn-revise" class="gate-btn" onclick="setGateSim('revise')" style="background:#FEF7E0; border-color:#FBBC04; color:#B06000; padding:11px 8px;">REVISE<br/><span style="font-weight:400; font-size:9.8px;">Ubah 1 poin</span></button>
              <button type="button" id="gate-btn-reset" class="gate-btn" onclick="setGateSim('reset')" style="background:#FCE8E6; border-color:#EA4335; color:#C5221F; padding:11px 8px;">RESET<br/><span style="font-weight:400; font-size:9.8px;">Ulang Phase 1</span></button>
            </div>
          </div>
          <div id="gate-chat-preview" style="background:#FFFFFF; border:1.5px solid #A8DAB5; border-radius:11px; padding:12px 14px; display:flex; flex-direction:column; gap:10px; flex:1; justify-content:center;"></div>
          <div id="gate-sim-out" class="callout green" style="font-size:11.6px; padding:9px 12px; line-height:1.45; margin-top:0;">
            <strong>&#10003; APPROVE Dipilih:</strong> Rancangan disetujui! AI (ChatGPT / Gemini / Claude) resmi membuka <strong>Phase 4</strong> dan mulai membuat <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code>.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S17 · PHASE 4: PURE STATIC BUILD & CLEAN FOLDER (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 2 — Phase 4: Build Static Bersih (3 File Saja)" data-notes="Alokasi waktu: 3.0 menit. Tunjukkan hasil Phase 4 yang sangat bersih: hanya 3 file utama + folder assets/, tanpa framework berat agar 0 error saat dibuka di laptop maupun saat deploy ke Vercel.">
      <div class="kicker">BAB 2 &middot; PHASE 4 — WEBSITE DEVELOPMENT</div>
      <h2>Phase 4: <span class="hl-blue">Build Static Bersih</span> (Cukup 3 File + Folder Foto!)</h2>
      <div class="split-60-40" style="align-items:stretch;">
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card tint-green" style="padding:13px 16px; gap:6px; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14px;">&#10003; Yang Dibangun AI Setelah Kamu Ketik APPROVE</div>
            <div class="card-body" style="font-size:12.1px;">
              <ul>
                <li><strong>3 File Bersih:</strong> <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> sesuai rancangan Phase 3.</li>
                <li><strong>100% Data Asli:</strong> Mengambil isi langsung dari Formulir Phase 2 (0 <em>Lorem Ipsum</em>).</li>
                <li><strong>Langsung Bisa Dibuka:</strong> Simpan ke folder <code>portfolio/</code> lalu klik-ganda <code>index.html</code>!</li>
              </ul>
            </div>
          </div>
          <div class="card tint-red" style="padding:13px 16px; gap:10px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-red"></div>
            <div class="card-title" style="font-size:14px;">Teknologi yang Dipakai vs Tidak Perlu</div>
            {SVG_S20_STACK_STRIP}
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
              <div class="mini-box" style="background:#FFFFFF; border-color:#A8DAB5; font-size:11.2px; padding:8px 10px;"><strong style="color:#137333;">Kenapa Pure Static?</strong> Tidak perlu install software tambahan &amp; 0 error build!</div>
              <div class="mini-box" style="background:#FFFFFF; border-color:#F6AEA9; font-size:11.2px; padding:8px 10px;"><strong style="color:#C5221F;">Skip Framework Berat:</strong> React/Next.js/Database terlalu rumit untuk halaman profil.</div>
            </div>
          </div>
        </div>
        <div class="card surface" style="padding:13px 15px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue">ISI FOLDER PORTFOLIO</span>
            <span style="font-family:var(--font-code); font-size:10px; color:#5F6368;">portfolio/</span>
          </div>
          <div style="display:flex; flex-direction:column; gap:6px; justify-content:center;">
            <div class="ft-row"><span>&#128196; <strong>index.html</strong></span><span class="ft-badge" style="background:#E8F0FE; color:#174EA6;">WAJIB NAMA INI</span></div>
            <div class="ft-row"><span>&#127912; <strong>style.css</strong></span><span class="ft-badge" style="background:#FCE8E6; color:#C5221F;">Style &amp; Layout</span></div>
            <div class="ft-row"><span>&#9889; <strong>script.js</strong></span><span class="ft-badge" style="background:#FEF7E0; color:#B06000;">Interactions</span></div>
            <div class="ft-row" style="background:#F8FAFF; border-color:#C6DAFC;"><span>&#128193; <strong>assets/</strong></span><span class="ft-badge" style="background:#E6F4EA; color:#137333;">Folder Foto</span></div>
            <div class="ft-row" style="margin-left:16px;"><span>&#128247; foto.jpg</span><span class="ft-badge" style="background:#F1F3F4; color:#5F6368;">huruf kecil</span></div>
            <div class="ft-row" style="margin-left:16px;"><span>&#128444; project1.png</span><span class="ft-badge" style="background:#F1F3F4; color:#5F6368;">huruf kecil</span></div>
          </div>
          <div class="callout yellow" style="font-size:10.9px; padding:8px 10px; line-height:1.42; margin-top:0;">
            <strong>Cara Simpan Kode dari Chat AI:</strong><br/>
            1) Klik <strong>Download</strong> di Canvas/Artifacts AI, atau<br/>
            2) <strong>Copy-Paste</strong> ke Notepad/VS Code &rarr; <em>Save As</em> nama file di atas (huruf kecil, tanpa spasi!).
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # [MERGED INTO BAB 2] OLD COVER BAB 3 REMOVED SO PHASE 1–7 ARE ONE BAB
    # =========================================================================
    if False:
        slides.append(
            make_cover_roadmap_slide(
                bg_class="bg-yellow",
                kicker="BAB 3 &middot; 11 MENIT &middot; 2 DEMO INTERAKTIF",
                title="Fix Bug, Cek HP &amp; Publish Live",
                description="Cara revisi tampilan, cek layar HP 375px, jaga privasi, hingga deploy gratis ke Vercel.",
                chips=[
                    ("3.1", "Revisi &amp; Cek HP 375px", "1 Prompt = 1 Fokus + tes F12"),
                    ("3.2", "Privasi, NDA &amp; Legal", "Aman sebelum dibuka ke publik"),
                    ("3.3", "GitHub &rarr; Vercel Live", "Online gratis + 6 poin wajib cek"),
                ],
                footer_label=footer,
                data_title="Cover Bab 3 — Fix Bug, Cek HP & Publish Live",
                notes="Alokasi waktu: 0.0 menit. Pembatas Bab 3: transisi cepat (~10 detik) dari Phase 4 Build menuju tahap akhir QA, keamanan data, & publish gratis.",
            )
        )

    # =========================================================================
    # S16 · PHASE 5 — RESPONSIVE MULTI-DEVICE (LAPTOP/IPAD/MOBILE) & PWA (DEMO #3 · 2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-resp-slide" data-title="Bab 2 — Phase 5: Responsive Multi-Device &amp; PWA Check (Demo #3)" data-notes="Alokasi waktu: 2.0 menit. Masuk Phase 5 (Demo #3): fokus ke pengalaman Responsive Multi-Device &amp; PWA (Progressive Web App) — cek langsung tampilan Laptop 1280px, iPad 768px, dan Mobile 375px via F12 DevTools + jelaskan bagaimana menambahkan manifest.json membuat portfolio terasa seperti aplikasi yang bisa Add to Home Screen.">
      <div class="kicker">BAB 2 &middot; PHASE 5 — RESPONSIVE MULTI-DEVICE &amp; PWA (DEMO #3)</div>
      <h2>Phase 5: <span class="hl-blue">Responsive Multi-Device</span> &amp; <span class="hl-green">PWA-Ready</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:9px;">
          <div class="card tint-blue" style="padding:12px 15px; gap:6px; justify-content:center;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:13.8px;">Kenapa Responsive &amp; PWA (Progressive Web App)?</div>
            <div class="card-body" style="font-size:11.8px; line-height:1.48;">
              <ul>
                <li>HR &amp; klien membuka portfoliomu dari <strong>Laptop</strong>, <strong>iPad / Tablet</strong>, hingga <strong>Mobile</strong>.</li>
                <li>Dengan standar <strong>PWA</strong>, web tampil adaptif, loading cepat, &amp; bisa di-<em>Add to Home Screen</em> layaknya aplikasi!</li>
              </ul>
            </div>
          </div>
          <div class="card surface" style="padding:12px 15px; gap:6px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:13.8px;">Cara Cek 3 Ukuran Layar di F12 DevTools</div>
            <div class="card-body" style="font-size:11.8px; line-height:1.48;">
              1. Buka <code>index.html</code> &rarr; tekan <code>F12</code> &rarr; cek tab <strong>Console</strong> (0 error).<br/>
              2. Klik ikon <strong>Device Mode</strong> &rarr; uji <strong>Laptop</strong> (<code>1280px</code>), <strong>iPad</strong> (<code>768px</code>), &amp; <strong>Mobile</strong> (<code>375px</code>).<br/>
              3. <strong>PWA Bonus:</strong> minta AI tambah <code>manifest.json</code> + icon untuk <em>Add to Home Screen</em>!
            </div>
            <div class="mini-box" style="margin-top:4px; padding:6px 9px; font-size:10.7px; background:#E6F4EA; border-color:#A8DAB5; color:#137333;"><strong>Target Lolos:</strong> Laptop, iPad, &amp; Mobile rapi &middot; 0 overflow &middot; PWA-ready!</div>
          </div>
          <div class="sim-bar">
            <button type="button" class="btn-ui" id="rp-btn-desk" onclick="setRespMode('desk')" style="padding:5px 10px; font-size:11px;">Laptop 1280px</button>
            <button type="button" class="btn-ui outline" id="rp-btn-tab" onclick="setRespMode('tab')" style="padding:5px 10px; font-size:11px;">iPad 768px</button>
            <button type="button" class="btn-ui outline" id="rp-btn-mob" onclick="setRespMode('mob')" style="padding:5px 10px; font-size:11px;">Mobile 375px</button>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:8px; align-items:center; justify-content:space-between;">
          <div style="width:100%; display:flex; justify-content:space-between; align-items:center; gap:8px;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Simulasi Multi-Device (Laptop &rarr; iPad &rarr; Mobile)</span>
            <div style="display:flex; align-items:center; gap:5px;">
              <span class="pill green" style="font-size:9.2px; padding:2px 8px;">PWA Ready</span>
              <span id="rp-pill" class="pill blue" style="font-size:9.8px; padding:2px 9px;">Laptop &middot; 1280px (3-Col Grid)</span>
            </div>
          </div>
          <div style="flex:1; width:100%; display:flex; flex-direction:column; align-items:center; justify-content:space-between; gap:10px; background:#EDF0F5; border-radius:11px; padding:14px 12px 10px;">
            <div style="flex:1; width:100%; display:flex; align-items:center; justify-content:center;">
              <div id="rp-frame" style="width:100%; max-width:520px; background:#FFF; border:2px solid #202124; border-radius:12px; padding:12px; transition:max-width 0.3s ease; box-shadow:0 6px 18px rgba(0,0,0,0.08);">
                <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #E8EAED; padding-bottom:7px; margin-bottom:9px;">
                  <strong style="font-family:var(--font-title); font-size:12px;">Portfolio.dev</strong>
                  <span id="rp-nav" style="font-size:10px; color:#5F6368;">Profile &middot; Skills &middot; Projects &middot; Contact</span>
                </div>
                <div style="background:#E8F0FE; border-radius:8px; padding:9px 11px; margin-bottom:9px;">
                  <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">Nadia Putri &mdash; Digital Product &amp; Analytics</div>
                  <div style="font-size:10px; color:#3C4043;">Personal Portfolio &middot; Studi Kasus &middot; Proyek Nyata</div>
                </div>
                <div id="rp-grid" style="display:grid; grid-template-columns:repeat(3,1fr); gap:7px;">
                  <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:8px; font-size:10px;"><strong>Project 1</strong><br/>Website Portfolio</div>
                  <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:8px; font-size:10px;"><strong>Project 2</strong><br/>Studi Kasus Utama</div>
                  <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:8px; font-size:10px;"><strong>Project 3</strong><br/>Proyek &amp; Riset</div>
                </div>
              </div>
            </div>
            <div style="width:100%; background:#202124; color:#E8EAED; border-radius:8px; padding:6px 11px; display:flex; align-items:center; justify-content:space-between; font-family:var(--font-code); font-size:9.6px;">
              <span><strong style="color:#8AB4F8;">DevTools F12</strong> &rsaquo; Console &amp; PWA</span>
              <span id="rp-console" style="color:#81C995; font-weight:700;">&#10003; 0 Errors &middot; Overflow: 0px &middot; Laptop 1280px</span>
            </div>
          </div>
          <div id="rp-note" style="font-size:11.2px; color:#137333; font-weight:600;">&#10003; Di Laptop 1280px, 3 project card berjajar lapang dalam 3-column grid dengan header navbar lengkap.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S16 · PHASE 5 — REVISI 1 FOKUS + DEMO #4 DEBUGGING LAB (3.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-dbg-slide" data-title="Bab 2 — Phase 5: Debugging Lab Tanpa Coding (Demo #4)" data-notes="Alokasi waktu: 3.0 menit. Lanjutan Phase 5 (Demo #4 — Debugging &amp; Revision): jelaskan aturan emas 4 langkah di strip atas (Cek Browser -> Tunjuk 1 Bagian -> Kirim Screenshot -> Kunci Bagian Bagus), lalu demo 4 kasus bug tersering lengkap dengan prompt siap salin.">
      <div class="kicker">BAB 2 &middot; PHASE 5 — DEBUGGING &amp; REVISION (DEMO #4)</div>
      <h2>Phase 5: <span class="hl-green">Fix Bug Tanpa Coding</span> (1 Prompt = 1 Fokus)</h2>

      <!-- Compact 4-step Golden Rule banner merged cleanly -->
      <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:7px; margin-bottom:8px;">
        <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:5.5px 9px; font-size:11px; text-align:center;"><strong>1. Cek di Browser</strong> (scroll &amp; F12)</div>
        <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:5.5px 9px; font-size:11px; text-align:center;"><strong>2. Tunjuk 1 Bagian</strong> spesifik saja</div>
        <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:5.5px 9px; font-size:11px; text-align:center;"><strong>3. Tempel Screenshot</strong> ke chat AI</div>
        <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; padding:5.5px 9px; font-size:11px; text-align:center;"><strong>4. Kunci Bagian Bagus</strong> (lock Hero)</div>
      </div>

      <div class="split-40-60" style="align-items:stretch; gap:14px; flex:1; min-height:0;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-db-0" onclick="setDbgCase(0)" style="padding:10px 12px; gap:3px; cursor:pointer; flex:1; justify-content:center;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:11.8px; font-weight:700; color:#C5221F;">Case 1: Mobile Horizontal Overflow (375px)</div>
            <div style="font-size:10.8px; color:#3C4043;">Layout HP kepotong &amp; harus scroll ke samping.</div>
          </div>
          <div class="card surface sync-card" id="sc-db-1" onclick="setDbgCase(1)" style="padding:10px 12px; gap:3px; cursor:pointer; flex:1; justify-content:center;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:11.8px; font-weight:700; color:#B06000;">Case 2: Profile Photo Pecah / Gepeng</div>
            <div style="font-size:10.8px; color:#3C4043;">Foto profil tidak muncul atau wajah terpotong.</div>
          </div>
          <div class="card surface sync-card" id="sc-db-2" onclick="setDbgCase(2)" style="padding:10px 12px; gap:3px; cursor:pointer; flex:1; justify-content:center;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:11.8px; font-weight:700; color:#1A73E8;">Case 3: Kontras Teks Terlalu Pudar</div>
            <div style="font-size:10.8px; color:#3C4043;">Teks abu-abu tipis sulit dibaca di layar.</div>
          </div>
          <div class="card surface sync-card" id="sc-db-3" onclick="setDbgCase(3)" style="padding:10px 12px; gap:3px; cursor:pointer; flex:1; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:11.8px; font-weight:700; color:#137333;">Case 4: Tambah Dark Mode &amp; Copy Email</div>
            <div style="font-size:10.8px; color:#3C4043;">Tambah interactive button tanpa merusak layout!</div>
          </div>
        </div>
        <div class="card surface" style="padding:12px 14px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span id="dbg-title" style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Case 1: Mobile Horizontal Overflow (375px)</span>
            <span class="pill green" style="font-size:9.8px; padding:2px 9px;">Prompt Siap Copy</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:9px;">
            <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; padding:8px 10px;">
              <strong style="color:#C5221F; font-size:10.8px;">&#10005; SEBELUM:</strong>
              <div id="dbg-before" style="font-size:11.2px; margin-top:3px;"></div>
            </div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:8px 10px;">
              <strong style="color:#137333; font-size:10.8px;">&#10003; SESUDAH:</strong>
              <div id="dbg-after" style="font-size:11.2px; margin-top:3px;"></div>
            </div>
          </div>
          <div class="card ho-code-card" style="padding:10px 13px !important; gap:6px; justify-content:center;">
            <div class="ho-win-bar">
              <span style="font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#FDD663;">CONTOH PROMPT PERBAIKAN (1 PROMPT = 1 FOKUS)</span>
              <button type="button" class="ho-copy-btn" onclick="copyTextById('dbg-prompt', this)">Copy</button>
            </div>
            <pre class="code" id="dbg-prompt" style="margin:0; font-size:11.2px; line-height:1.5; padding:4px 2px; border:none; background:transparent; white-space:pre-wrap;"></pre>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
            <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:7px 10px; font-size:10.9px;"><strong style="color:#174EA6;">File Target:</strong> <span id="dbg-target"><code>style.css</code> (Mobile 375px)</span></div>
            <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:7px 10px; font-size:10.9px;"><strong style="color:#B06000;">Locked Section:</strong> <span id="dbg-lock">Hero section &amp; approved color</span></div>
          </div>
          <div id="dbg-tip" class="callout" style="font-size:11.3px; padding:7px 11px; margin-top:0;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S18 · BEFORE YOU GO LIVE: PRIVACY, NDA & ASSETS (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 2 — Phase 6 Prep: Privasi, NDA &amp; Aset Legal" data-notes="Alokasi waktu: 1.5 menit. Persiapan Phase 6 sebelum upload ke GitHub: ingatkan 3 aturan aman sebelum website dan repo dibuka ke publik — 0 password/API key, pakai data dummy untuk proyek kantor ber-NDA, &amp; pakai foto/ikon legal.">
      <div class="kicker">BAB 2 &middot; PHASE 6 PREP — PRIVACY, NDA &amp; LEGAL ASSETS</div>
      <h2>Phase 6 Prep: Cek <span class="hl-red">Privasi</span>, <span class="hl-yellow">NDA</span> &amp; <span class="hl-green">Aset Legal</span></h2>
      <p class="subtitle">Website portfolio &amp; repo GitHub bisa dilihat siapa saja di internet. Pastikan 3 hal ini 100% aman!</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-red" style="padding:13px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <span class="pill red">1. PRIVASI &amp; DATA SENSITIF</span>
            <div class="card-title" style="font-size:14px; margin-top:6px;">Jangan Pajang Data Rahasia</div>
            <div class="card-body" style="font-size:11.8px; margin-top:4px;">
              <ul>
                <li><strong>Dilarang:</strong> Password, API key, NIK/KTM, alamat rumah, atau nomor pribadi.</li>
                <li><strong>Aman:</strong> Email kerja, LinkedIn, GitHub, &amp; nama kota saja.</li>
              </ul>
            </div>
            <div class="mini-box" style="margin-top:8px; padding:6.5px 9px; font-size:10.5px; background:#FFFFFF; border-color:#F6AEA9;"><strong style="color:#C5221F;">Before &rarr; After:</strong><br/>&#10005; WA pribadi &amp; <code>API_KEY</code><br/>&#10003; Email kerja + LinkedIn + Kota</div>
          </div>
          {SVG_S27_PRIVACY}
        </div>
        <div class="card tint-yellow" style="padding:13px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-yellow"></div>
          <div>
            <span class="pill yellow">2. NDA &amp; KEJUJURAN DATA</span>
            <div class="card-title" style="font-size:14px; margin-top:6px;">Proyek Kantor Pakai Dummy</div>
            <div class="card-body" style="font-size:11.8px; margin-top:4px;">
              <ul>
                <li>Proyek kantor rahasia? Pakai <strong>data dummy / simulasi</strong>.</li>
                <li>Hapus angka atau testimoni karangan AI yang tidak nyata.</li>
              </ul>
            </div>
            <div class="mini-box" style="margin-top:8px; padding:6.5px 9px; font-size:10.5px; background:#FFFFFF; border-color:#FDE293;"><strong style="color:#B06000;">Before &rarr; After:</strong><br/>&#10005; &ldquo;Sales PT X Rp 4,2 M&rdquo;<br/>&#10003; &ldquo;Sales Dashboard (Sample Data)&rdquo;</div>
          </div>
          {SVG_S27_NDA}
        </div>
        <div class="card tint-green" style="padding:13px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">3. HAK CIPTA ASET</span>
            <div class="card-title" style="font-size:14px; margin-top:6px;">Foto &amp; Ikon Bebas Lisensi</div>
            <div class="card-body" style="font-size:11.8px; margin-top:4px;">
              <ul>
                <li>Pakai foto karyamu sendiri, <strong>Unsplash</strong>, atau <strong>Lucide Icons</strong>.</li>
                <li>Belum ada foto? Gunakan <em>Initial Avatar</em> bersih!</li>
              </ul>
            </div>
            <div class="mini-box" style="margin-top:8px; padding:6.5px 9px; font-size:10.5px; background:#FFFFFF; border-color:#A8DAB5;"><strong style="color:#137333;">Before &rarr; After:</strong><br/>&#10005; Foto Google ber-watermark<br/>&#10003; Foto sendiri / Unsplash / Initial Avatar</div>
          </div>
          {SVG_S27_ASSETS}
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S19 · PHASE 6 — UPLOAD & SIMPAN AMAN KE GITHUB (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 2 — Phase 6: Upload &amp; Simpan Aman ke GitHub" data-notes="Alokasi waktu: 1.0 menit. Fokus penuh ke Phase 6: jelaskan 2 cara upload kode ke GitHub (Drag &amp; Drop web untuk pemula atau git push opsional) serta cek penting agar index.html berada langsung di root repo (bukan di dalam subfolder lagi).">
      <div class="kicker">BAB 2 &middot; PHASE 6 — VERSION CONTROL &amp; GITHUB UPLOAD</div>
      <h2>Phase 6: <span class="hl-blue">Upload &amp; Simpan Aman</span> ke GitHub</h2>
      <p class="subtitle">Simpan seluruh file portfoliomu di cloud gratis agar aman, punya riwayat versi, &amp; siap dihubungkan ke Vercel!</p>
      <div class="grid-2" style="align-items:stretch; gap:15px;">
        <div class="card surface" style="padding:14px 16px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; flex-direction:column; gap:10px; flex:1; justify-content:space-evenly;">
            <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:11px 13px; font-size:12px; line-height:1.5;">
              <strong style="color:#174EA6;">Opsi 1 &middot; Drag &amp; Drop di Web GitHub (Pemula &#9733;):</strong><br/>
              1. Login <code>github.com</code> &rarr; buat <strong>Public Repo</strong> baru (mis. <code>portfolio</code>).<br/>
              2. Klik <em>Add file &rarr; Upload files</em>.<br/>
              3. <strong>Drag-and-drop</strong> isi folder <code>portfolio/</code> &rarr; klik <strong>Commit changes</strong>!
            </div>
            <div>
              <span class="pill dark" style="font-size:9px; padding:2px 8px;">OPSI 2 &middot; VIA GIT CLI (OPSIONAL)</span>
              <div style="font-family:var(--font-code); font-size:10.6px; line-height:1.58; background:#202124; color:#E8EAED; border-radius:9px; padding:10px 12px; margin-top:7px;">
                <span style="color:#8AB4F8;">git init</span><br/>
                <span style="color:#81C995;">git add</span> index.html style.css script.js assets/<br/>
                <span style="color:#FDD663;">git commit</span> -m &quot;Initial personal portfolio&quot;<br/>
                <span style="color:#F28B82;">git push</span> -u origin main
              </div>
            </div>
          </div>
          <div class="callout green" style="font-size:11.3px; padding:8px 11px; margin-top:0;">
            <strong>&#10003; Aman &amp; Gratis:</strong> Riwayat update v1.0 &rarr; v1.2 tersimpan otomatis &amp; bebas ganti laptop kapan saja!
          </div>
        </div>
        <div class="card tint-blue" style="padding:14px 16px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <span class="pill blue">ALUR PHASE 6 &rarr; REPO GITHUB</span>
            <div style="margin-top:9px;">{SVG_S30_GITHUB}</div>
          </div>
          <div style="display:flex; flex-direction:column; gap:8px;">
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:9px 12px; font-size:11.6px;">
              <strong style="color:#137333;">&#10003; BENAR (Langsung di Root Repo):</strong><br/>
              <code>github.com/yourname/portfolio/</code> &rarr; langsung terlihat <code>index.html</code>, <code>style.css</code>, <code>script.js</code>, &amp; <code>assets/</code>.
            </div>
            <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; padding:9px 12px; font-size:11.6px;">
              <strong style="color:#C5221F;">&#10005; SALAH (Ketumpuk Subfolder):</strong><br/>
              <code>portfolio/portfolio/index.html</code> &rarr; saat deploy ke Vercel nanti bakal kena <strong>Error 404</strong>!
            </div>
          </div>
          <div class="callout yellow" style="font-size:11.2px; padding:7.5px 11px; margin-top:0;">
            <strong>Cek Sebelum Commit:</strong> Pastikan 0 file rahasia (password / <code>.env</code> / API key) ikut ter-upload!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S20 · PHASE 7 — DEPLOY GRATIS & LIVE DI VERCEL (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 2 — Phase 7: Deploy Gratis &amp; Live di Vercel" data-notes="Alokasi waktu: 1.5 menit. Fokus penuh ke Phase 7: jelaskan 4 langkah deploy 30 detik di Vercel, 3 setting wajib anti-gagal (Preset Other, Build Command kosong, Output Directory ./), tip ubah Project Name jadi yourname.vercel.app, Auto-Deploy otomatis saat update GitHub, serta aturan anti-404 huruf kecil Linux.">
      <div class="kicker">BAB 2 &middot; PHASE 7 — FREE HTTPS DEPLOYMENT (VERCEL)</div>
      <h2>Phase 7: <span class="hl-green">Deploy Gratis &amp; Live</span> di Vercel!</h2>
      <p class="subtitle">Hubungkan repo GitHub ke Vercel dalam <strong>30 detik</strong> &mdash; langsung dapat link HTTPS aktif 24 jam + auto-deploy!</p>
      <div class="split-60-40" style="align-items:stretch; gap:15px;">
        <div class="card tint-green" style="padding:14px 16px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">3 SETTING WAJIB DI VERCEL (ANTI GAGAL!)</span>
            <div style="margin-top:10px;">{SVG_S30_VERCEL_UI}</div>
          </div>
          <div class="mini-box" style="background:#FFFFFF; border-color:#A8DAB5; font-size:11.8px; padding:9px 12px;">
            <strong style="color:#137333;">&#128274; Gratis SSL HTTPS &amp; Auto-Deploy:</strong> Tiap kamu tambah proyek baru dan upload ke GitHub, <strong>Vercel otomatis memperbarui</strong> website live-mu dalam hitungan detik!
          </div>
          <div class="callout red" style="font-size:11.4px; padding:8px 11px; margin-top:0;">
            <strong>Anti Error 404 di Vercel:</strong> File utama wajib <code>index.html</code> di root repo &amp; nama file foto wajib <strong>huruf kecil semua</strong> (<code>assets/foto.jpg</code>, bukan <code>Foto.JPG</code>)!
          </div>
        </div>
        <div class="card surface" style="padding:14px 16px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div style="flex:1; display:flex; flex-direction:column;">
            <span class="pill blue">4 LANGKAH DEPLOY (30 DETIK)</span>
            <div style="display:flex; flex-direction:column; gap:9px; margin-top:10px; flex:1; justify-content:space-evenly;">
              <div class="mini-box" style="background:#F8F9FA; border-color:#DADCE0; font-size:11.8px; padding:9px 11px;">
                <strong style="color:#174EA6;">1. Login Vercel:</strong> Buka <code>vercel.com</code> &rarr; pilih <em>Continue with GitHub</em>.
              </div>
              <div class="mini-box" style="background:#F8F9FA; border-color:#DADCE0; font-size:11.8px; padding:9px 11px;">
                <strong style="color:#174EA6;">2. Import Repo:</strong> Klik <em>Add New Project</em> &rarr; pilih repo <code>portfolio</code>.
              </div>
              <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.8px; padding:9px 11px;">
                <strong style="color:#174EA6;">3. Ubah Project Name:</strong> Ganti jadi <code>yourname</code> supaya URL bersih: <code>https://yourname.vercel.app</code>.
              </div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.8px; padding:9px 11px;">
                <strong style="color:#137333;">4. Klik Deploy:</strong> Pastikan Preset <code>Other</code>, Build kosong, Output <code>./</code> &rarr; <strong>LIVE!</strong>
              </div>
            </div>
          </div>
          <div class="callout" style="font-size:11.2px; padding:8px 11px; margin-top:0;">
            <strong>Custom Domain (Opsional):</strong> Nanti bisa sambungkan domain pribadi (mis. <code>.com</code> / <code>.tech</code>) langsung di menu Settings Vercel!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S21 · CHECKLIST WEB PORTFOLIO (6 POIN INTERAKTIF · 2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Bab 2 — Checklist Web Portfolio (6 Poin Wajib)" data-notes="Alokasi waktu: 2.0 menit. Penutup Bab 2: Checklist Web Portfolio dalam 6 poin interaktif yang sangat mudah diingat peserta sebelum memasang link di CV dan LinkedIn.">
      <div class="kicker">BAB 2 &middot; FINAL QUALITY CHECK</div>
      <h2><span class="hl-green">Checklist Web Portfolio</span> Sebelum Share Link</h2>
      <p class="subtitle">Jangan langsung share sebelum dicek sendiri! Klik tiap baris untuk simulasi pengecekan akhir:</p>

      <div style="display:flex; align-items:center; gap:10px; background:#F4FBF6; border:1.2px solid #A8DAB5; border-radius:10px; padding:8px 13px; margin-bottom:10px;">
        <span id="lchk-score" class="pill green" style="font-size:10.5px; padding:3px 10px; flex-shrink:0;">Siap Rilis: 100% (6/6) — READY FOR CV &amp; LINKEDIN!</span>
        <div class="meter-track"><div id="lchk-bar" class="meter-fill" style="width:100%;"></div></div>
        <button type="button" class="btn-ui outline" onclick="setAllLaunchChk(false)" style="padding:4px 10px; font-size:10.8px;">Reset</button>
        <button type="button" class="btn-ui green" onclick="setAllLaunchChk(true)" style="padding:4px 10px; font-size:10.8px;">Check All</button>
      </div>

      <div class="grid-2" style="align-items:stretch; flex:1; min-height:0;">
        <div class="card surface" style="padding:14px 16px; gap:9px; justify-content:center;">
          <div class="card-top-bar bar-blue"></div>
          <div class="card-title" style="font-size:15px; color:#1A73E8;">A. Konten &amp; Keamanan (1–3)</div>
          <div style="display:flex; flex-direction:column; gap:10px;">
            <div class="qa-chk-row checked" id="lchk-r0" onclick="toggleLaunchChk(0)" style="padding:11px 12px; font-size:12.2px;"><span class="qa-chk-box">&#10003;</span><span><strong>1. 10 Detik Pertama Jelas:</strong> Nama, role/target, tagline, &amp; CTA button langsung terbaca.</span></div>
            <div class="qa-chk-row checked" id="lchk-r1" onclick="toggleLaunchChk(1)" style="padding:11px 12px; font-size:12.2px;"><span class="qa-chk-box">&#10003;</span><span><strong>2. 100% Data Asli:</strong> Bersih dari <em>Lorem Ipsum</em> &amp; angka karangan; proyek NDA pakai data dummy.</span></div>
            <div class="qa-chk-row checked" id="lchk-r2" onclick="toggleLaunchChk(2)" style="padding:11px 12px; font-size:12.2px;"><span class="qa-chk-box">&#10003;</span><span><strong>3. Aman untuk Publik:</strong> 0 password, 0 API key, 0 nomor/alamat rumah pribadi.</span></div>
          </div>
        </div>
        <div class="card surface" style="padding:14px 16px; gap:9px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          <div class="card-title" style="font-size:15px; color:#137333;">B. Tampilan, Mobile &amp; Link Live (4–6)</div>
          <div style="display:flex; flex-direction:column; gap:10px;">
            <div class="qa-chk-row checked" id="lchk-r3" onclick="toggleLaunchChk(3)" style="padding:11px 12px; font-size:12.2px;"><span class="qa-chk-box">&#10003;</span><span><strong>4. Visual &amp; Tab Title Rapi:</strong> Foto tajam, Light/Dark Mode kontras, &amp; <code>&lt;title&gt;</code> namamu (bukan <code>Document</code>).</span></div>
            <div class="qa-chk-row checked" id="lchk-r4" onclick="toggleLaunchChk(4)" style="padding:11px 12px; font-size:12.2px;"><span class="qa-chk-box">&#10003;</span><span><strong>5. Mulus di HP (Incognito):</strong> Buka link di mode Incognito HP &mdash; 0 horizontal overflow &amp; 0 Console error.</span></div>
            <div class="qa-chk-row checked" id="lchk-r5" onclick="toggleLaunchChk(5)" style="padding:11px 12px; font-size:12.2px;"><span class="qa-chk-box">&#10003;</span><span><strong>6. Link Live &amp; Button Aktif:</strong> URL <code>https://yourname.vercel.app</code>, LinkedIn, GitHub, &amp; Copy Email jalan!</span></div>
          </div>
        </div>
      </div>
      <div class="callout green" style="margin-top:9px; font-size:11.5px; padding:7.5px 12px;">
        <strong>Lulus 6/6?</strong> Langsung pasang link <code>https://yourname.vercel.app</code> di <strong>Header CV</strong>, <strong>LinkedIn Featured Section</strong>, &amp; <strong>Bio</strong>!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    return slides
