"""Interactive HTML Deck Builder for P03: Data Preparation Pipeline (59 Slides · 120.0 Min).

Upgraded to the P02 Gold Standard across Structure, Outline, Visual Illustrations & Interactivity:
- Full page-by-page space optimization (zero dead white boxes across Q&A, Quiz, Charts & Simulators)
- Clear pipeline flow & real Frozen photo illustrations for all 5 stages:
  1. Collection (4 data acquisition sources + multi-session + corrupt & SHA-256)
  2. Splitting (2-way vs 3-way schemes, ratio conditions 80:20/70:20:10/70:15:15/98:1:1, 5 split methods & purposes)
  3. Annotation (Classification, Tight BBox + IoU, Polygon Mask criteria + polos/ramai standard)
  4. Processing (One-by-one dedicated slides + Frozen Before/After visuals + Purpose)
  5. Augmentation (One-by-one dedicated slides + Frozen Before/After visuals + Purpose & Safe Bounds)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import (  # noqa: E402
    make_agenda_goals_slide,
    make_closing_slide,
    make_cover_roadmap_slide,
    make_divider_slide,
    make_glossary_slide,
    make_handson_step_slide,
    make_qa_slide,
    make_references_slide,
    make_summary_3pillars_slide,
    write_deck_html,
)
from core.registry import get_session  # noqa: E402

SESSION = get_session("P03")
FOOTER = SESSION.short_title
ASSETS_DIR = SESSION.assets_dir

EXTRA_CSS = """
    .hdr-row { display:flex; align-items:flex-end; justify-content:space-between; gap:12px; }
    .loc-pill {
      font-family:var(--font-code); font-size:9.6px; font-weight:700;
      padding:3.5px 10px; border-radius:999px; background:#F1F3F4;
      border:1.2px solid #DADCE0; color:#3C4043; white-space:nowrap; flex-shrink:0;
    }

    .pipe-flow {
      display: grid; grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 8px; align-items: stretch;
    }
    .pipe-card {
      background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 13px;
      padding: 9px 10px; display: flex; flex-direction: column; gap: 4px;
      justify-content: space-between;
    }
    .pipe-num {
      font-family: var(--font-code); font-size: 9.2px; font-weight: 700;
      padding: 2px 8px; border-radius: 999px; width: fit-content;
    }
    .pipe-ttl { font-family: var(--font-title); font-size: 12.6px; font-weight: 700; color: #202124; }
    .pipe-sub { font-size: 10.8px; line-height: 1.35; color: #3C4043; }
    .pipe-out { font-family: var(--font-code); font-size: 9.2px; font-weight: 700; padding: 3.5px 6px; border-radius: 7px; text-align: center; }

    .sim-bar .btn-ui { padding: 4px 8.5px; font-size: 10.2px; border-radius: 9px; }
    .kpi-row { display: inline-flex; gap: 6px; align-items: center; margin-left: auto; flex-wrap: nowrap; }
    .kpi-chip { background: #F1F3F4; border: 1.2px solid #DADCE0; border-radius: 999px; padding: 3px 9px; font-family: var(--font-code); font-size: 10px; font-weight: 700; color: #202124; white-space: nowrap; }

    /* P02 Standard .ds-chip 5-Character Selector */
    .ds-chip-row { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 5px; }
    .ds-chip {
      display: flex; align-items: center; gap: 6px; padding: 4px 6px;
      border-radius: 9px; border: 1.5px solid #E0E3E7; background: #FFFFFF;
      cursor: pointer; transition: border-color 0.16s ease, background 0.16s ease, box-shadow 0.16s ease;
      text-align: left; min-width: 0;
    }
    .ds-chip:hover { border-color: #4285F4; background: #F8FAFF; }
    .ds-chip.active { border-color: #1A73E8; background: #E8F0FE; box-shadow: 0 2px 8px rgba(26,115,232,0.16); }
    .ds-chip img { width: 24px; height: 24px; border-radius: 6px; object-fit: cover; border: 1.5px solid #DADCE0; flex-shrink: 0; }
    .ds-chip .c-name { font-family: var(--font-title); font-size: 9.8px; font-weight: 700; color: #202124; line-height: 1.1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .ds-chip .c-cnt { font-family: var(--font-code); font-size: 8.4px; color: #5F6368; line-height: 1.1; }

    .cmp-table { width: 100%; border-collapse: collapse; font-size: 10.6px; background: #FFFFFF; border-radius: 10px; overflow: hidden; border: 1px solid #DADCE0; }
    .cmp-table th { background: #202124; color: #FFFFFF; font-family: var(--font-title); font-size: 9.8px; text-align: left; padding: 5.5px 8px; }
    .cmp-table td { padding: 5px 8px; border-bottom: 1px solid #EEF0F3; color: #202124; }
    .cmp-table tr:nth-child(even) td { background: #FAFBFD; }

    .px8-grid { display: grid; grid-template-columns: repeat(8, 1fr); gap: 2px; background: #FFFFFF; padding: 4px; border-radius: 8px; border: 1px solid #DADCE0; }
    .px8-cell { aspect-ratio: 1; border-radius: 2px; display: flex; align-items: center; justify-content: center; font-family: var(--font-code); font-size: 6.4px; font-weight: 700; }

    .det-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; flex: 1; min-height: 0; }
    .det-card { background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 13px; padding: 10px 13px; display: flex; flex-direction: column; justify-content: space-between; gap: 7px; }
    .det-code {
      background: #181A1F; color: #E8EAED; font-family: var(--font-code);
      font-size: 10.4px; border-radius: 8px; padding: 8px 11px; line-height: 1.44;
      border: 1px solid #3C4043; white-space: pre-wrap;
    }
    .mini-box.grow { flex: 1; display: flex; flex-direction: column; justify-content: center; }
    .col-sync-item { display:flex; justify-content:space-between; align-items:center; padding:8px 54px 8px 11px !important; flex:1; }

    /* One-by-One Processing & Augmentation full-height grid */
    .obo-wrap { display: flex; flex-direction: column; gap: 10px; flex: 1; min-height: 0; }
    .obo-img-card {
      background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 14px;
      padding: 8px 12px; display: flex; align-items: center; justify-content: center;
      flex: 1.38; min-height: 0; overflow: hidden; box-shadow: 0 2px 8px rgba(32,33,36,0.04);
    }
    .obo-img-card img { width: 100%; height: 100%; max-height: 295px; object-fit: contain; border-radius: 8px; }
    .obo-cards-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; flex: 0.72; min-height: 0; }
    .obo-c {
      border-radius: 13px; padding: 11px 14px; border: 1.4px solid #DADCE0;
      display: flex; flex-direction: column; justify-content: flex-start; gap: 7px;
    }
    /* Full-card Q&A visual layout (eliminates empty box voids) */
    .qa-vis-full { display: flex; flex-direction: column; justify-content: space-between; gap: 8px; width: 100%; height: 100%; min-height: 360px; }
    .qa-vis-photos { display: flex; gap: 10px; justify-content: center; align-items: stretch; flex: 1; min-height: 0; }
    .qa-photo-tile {
      flex: 1; background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 10px;
      padding: 6px; display: flex; flex-direction: column; align-items: center; gap: 5px; justify-content: space-between;
    }
    .qa-photo-tile img { width: 100%; flex: 1; min-height: 150px; max-height: 215px; object-fit: cover; border-radius: 7px; }
    .qa-vis-foot { border-radius: 10px; padding: 9px 11px; text-align: left; font-size: 11.4px; line-height: 1.42; }
    /* Splitting bar chart */
    .split-bar { display: flex; height: 28px; border-radius: 8px; overflow: hidden; border: 1.4px solid #DADCE0; font-family: var(--font-code); font-size: 10px; font-weight: 700; }
    .split-bar > div { display: flex; align-items: center; justify-content: center; white-space: nowrap; }

    /* Continuous CSS @keyframes loops (frozen cleanly in @media print) */
    @keyframes p3bFlowDash { to { stroke-dashoffset: -28; } }
    @keyframes p3bScanSweep { 0%, 10% { top: -18%; opacity: 0; } 22% { opacity: 0.82; } 68% { opacity: 0.82; } 82%, 100% { top: 104%; opacity: 0; } }
    @keyframes p3bPulseSoft { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.035); } }
    @keyframes p3bBadgePop { 0%, 40%, 100% { filter: none; } 55%, 82% { filter: drop-shadow(0 0 6px rgba(66,133,244,0.45)); } }
    @keyframes p3bWarnGlow { 0%, 40%, 100% { filter: none; } 55%, 82% { filter: drop-shadow(0 0 6px rgba(234,67,53,0.45)); } }
    @keyframes p3bCpuSlide { 0%, 15% { transform: translateX(0); } 50%, 80% { transform: translateX(6px); } 100% { transform: translateX(0); } }
    @keyframes p3bAugMorph { 0%, 100% { transform: rotate(-4deg) scale(1); filter: brightness(1.00); } 50% { transform: rotate(5deg) scaleX(-1) scale(1.03); filter: brightness(1.12); } }
    .p3b-flow { stroke-dasharray: 6 4; animation: p3bFlowDash 1.15s linear infinite; }
    .p3b-flow-slow { stroke-dasharray: 5 5; animation: p3bFlowDash 1.8s linear infinite; }
    .p3b-scan { position: absolute; left: 0; right: 0; height: 22%; background: linear-gradient(180deg, rgba(66,133,244,0) 0%, rgba(66,133,244,0.38) 50%, rgba(66,133,244,0) 100%); pointer-events: none; animation: p3bScanSweep 2.8s ease-in-out infinite; }
    .p3b-pulse { transform-box: fill-box; transform-origin: center; animation: p3bPulseSoft 2.4s ease-in-out infinite; }
    .p3b-glow-b { animation: p3bBadgePop 2.8s ease-in-out infinite; }
    .p3b-glow-r { animation: p3bWarnGlow 2.8s ease-in-out infinite; }
    .p3b-cpu { animation: p3bCpuSlide 2.4s ease-in-out infinite; }
    .p3b-aug-live { animation: p3bAugMorph 3.2s ease-in-out infinite; }
    @media print {
      .p3b-flow, .p3b-flow-slow, .p3b-scan, .p3b-pulse,
      .p3b-glow-b, .p3b-glow-r, .p3b-cpu, .p3b-aug-live,
      .sync-card, .sync-card::after { animation: none !important; transition: none !important; }
      .bug-ans { display: block !important; }
      .bug-rev-btn { display: none !important; }
    }
"""


def _qa_vis_box(pill_cls: str, pill_txt: str, center_html: str, foot_bg: str, foot_border: str, foot_html: str) -> str:
    return (
        f'<div class="qa-vis-full">'
        f'<span class="pill {pill_cls}" style="margin:0 auto; font-size:9.8px;">{pill_txt}</span>'
        f'<div class="qa-vis-photos">{center_html}</div>'
        f'<div class="qa-vis-foot" style="background:{foot_bg}; border:1.4px solid {foot_border};">{foot_html}</div>'
        f'</div>'
    )


def _ds_chip_row(prefix: str, cc: dict, onclick_fn: str, default_cls: str = "elsa") -> str:
    chips = []
    for cls in ["anna", "elsa", "christoph", "olaf", "sven"]:
        act = " active" if cls == default_cls else ""
        chips.append(
            f'<button type="button" class="ds-chip{act}" data-{prefix}cls="{cls}" onclick="{onclick_fn}(\'{cls}\')">'
            f'<img src="assets/P03/thumb_{cls}.jpg" alt="{cls.capitalize()}"/>'
            f'<div><div class="c-name">{cls.capitalize()}</div><div class="c-cnt">{cc[cls]} foto</div></div>'
            f"</button>"
        )
    return f'<div class="ds-chip-row" id="{prefix}-chip-row">{"".join(chips)}</div>'


def build_slides(d: dict) -> str:
    n_tot = d["total_images"]
    cc = d["class_counts"]
    cond = d["condition_counts"]
    sp = d["split_summary"]
    gc = sp["group_counts"]
    sd = d["split_details"]
    ps = d["processing_stats"]

    slides: list[str] = []

    # =========================================================================
    # S01: COVER (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Cover P03 — Data Preparation Pipeline" data-notes="Alokasi waktu: 1.0 menit. Sambut peserta di P03: Data Preparation Pipeline. Perkenalkan 5 tahap berurutan dari Data Collection hingga Data Augmentation pada {n_tot} foto nyata Disney Frozen.">
      <svg viewBox="0 0 960 540" style="position:absolute; inset:0; width:100%; height:100%; pointer-events:none; z-index:0;">
        <circle cx="888" cy="76" r="24" fill="#E8F0FE" stroke="#4285F4" stroke-width="2" opacity="0.75"/>
        <circle cx="62" cy="458" r="16" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2" opacity="0.8"/>
        <polygon points="892,438 906,464 878,464" fill="#E6F4EA" stroke="#34A853" stroke-width="2" opacity="0.78"/>
      </svg>
      <div style="position:relative; z-index:1; display:grid; grid-template-columns:1.18fr 0.82fr; gap:24px; align-items:center; flex:1; min-height:0;">
        <div style="display:flex; flex-direction:column; gap:12px;">
          <div style="display:inline-flex; align-items:center; gap:8px; background:#E8F0FE; border:1px solid #C6DAFC; color:#1A73E8; font-family:var(--font-title); font-size:11px; font-weight:700; letter-spacing:0.8px; padding:5px 12px; border-radius:999px; width:fit-content;">
            <span>DEEP LEARNING TRACK &middot; FASE FONDASI (P03) &middot; 120 MENIT</span>
          </div>
          <h1 style="font-size:clamp(32px,3.4vw,41px); line-height:1.18; letter-spacing:-0.6px; margin:0; color:#202124;">
            <span class="hl-blue">Data</span> <span class="hl-red">Preparation</span> <span class="hl-green">Pipeline</span>
          </h1>
          <div style="height:4px; width:180px; margin-top:2px; border-radius:999px; background:linear-gradient(90deg,#4285F4 0%,#EA4335 35%,#FBBC04 70%,#34A853 100%);"></div>
          <p style="font-size:14px; color:#3C4043; line-height:1.5; margin:0; max-width:540px;">
            Menguasai 5 tahap vital sebelum melatih CNN/MobileNetV2 pada <strong>{n_tot} foto Disney Frozen</strong>:
            <strong style="color:#1A73E8;">Collection</strong> &rarr; <strong style="color:#C5221F;">Splitting</strong> &rarr; <strong style="color:#137333;">Annotation</strong> &rarr; <strong style="color:#B06000;">Processing</strong> &rarr; <strong style="color:#1A73E8;">Augmentation</strong>.
          </p>
          <svg viewBox="0 0 510 42" style="width:100%; max-width:500px; height:42px;">
            <line x1="50" y1="21" x2="460" y2="21" stroke="#4285F4" stroke-width="2.2" class="p3b-flow"/>
            <rect x="4" y="6" width="88" height="30" rx="15" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.5"/>
            <text x="48" y="25" text-anchor="middle" font-family="Poppins" font-size="9.5" font-weight="700" fill="#1A73E8">1. Collect</text>
            <rect x="106" y="6" width="88" height="30" rx="15" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.5"/>
            <text x="150" y="25" text-anchor="middle" font-family="Poppins" font-size="9.5" font-weight="700" fill="#C5221F">2. Split</text>
            <rect x="208" y="6" width="94" height="30" rx="15" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
            <text x="255" y="25" text-anchor="middle" font-family="Poppins" font-size="9.5" font-weight="700" fill="#137333">3. Annotate</text>
            <rect x="316" y="6" width="90" height="30" rx="15" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.5"/>
            <text x="361" y="25" text-anchor="middle" font-family="Poppins" font-size="9.5" font-weight="700" fill="#B06000">4. Process</text>
            <rect x="420" y="6" width="86" height="30" rx="15" fill="#E8F0FE" stroke="#1A73E8" stroke-width="1.5"/>
            <text x="463" y="25" text-anchor="middle" font-family="Poppins" font-size="9.5" font-weight="700" fill="#1A73E8">5. Augment</text>
          </svg>
          <div style="display:flex; align-items:center; gap:12px;">
            <div style="display:inline-flex; align-items:center; gap:9px; background:#F8F9FA; border:1.4px solid #DADCE0; border-radius:999px; padding:5px 14px 5px 6px;">
              <span style="width:26px; height:26px; border-radius:50%; background:#1A73E8; color:#FFF; font-family:var(--font-title); font-size:11px; font-weight:700; display:grid; place-items:center;">MH</span>
              <span style="font-size:12px; font-weight:600; color:#202124;">Presented by <strong>Muhammad Haerul</strong></span>
            </div>
            <span class="pill green" style="font-size:10.5px;">5 Simulator Canvas + Hands-On</span>
          </div>
        </div>

        <div class="card surface" style="padding:14px; gap:10px; border-top:5px solid #4285F4; height:100%; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#202124;">Dataset Proyek Nyata ({n_tot} Foto)</span>
            <span class="pill blue" style="font-size:9.5px; padding:2px 8px;">{cond['polos']} Polos &middot; {cond['ramai']} Ramai</span>
          </div>
          <div style="display:grid; grid-template-columns:1.12fr 0.88fr; gap:8px; flex:1; min-height:260px;">
            <div style="position:relative; border-radius:10px; overflow:hidden; border:1.5px solid #C6DAFC;">
              <img src="assets/P03/thumb_elsa.jpg" alt="Elsa" style="width:100%; height:100%; object-fit:cover;"/>
              <span style="position:absolute; bottom:6px; left:6px; background:rgba(32,33,36,0.84); color:#FFF; font-family:var(--font-code); font-size:9.5px; padding:2px 7px; border-radius:6px;">elsa ({cc['elsa']})</span>
            </div>
            <div style="display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:6px;">
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P03/thumb_anna.jpg" alt="Anna" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.8); color:#FFF; font-family:var(--font-code); font-size:8px; padding:1px 5px; border-radius:4px;">anna ({cc['anna']})</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P03/thumb_olaf.jpg" alt="Olaf" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.8); color:#FFF; font-family:var(--font-code); font-size:8px; padding:1px 5px; border-radius:4px;">olaf ({cc['olaf']})</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P03/thumb_christoph.jpg" alt="Christoph" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.8); color:#FFF; font-family:var(--font-code); font-size:8px; padding:1px 5px; border-radius:4px;">christoph ({cc['christoph']})</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P03/thumb_sven.jpg" alt="Sven" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.8); color:#FFF; font-family:var(--font-code); font-size:8px; padding:1px 5px; border-radius:4px;">sven ({cc['sven']})</span>
              </div>
            </div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.8px; color:#202124; background:#FFF; border:1px solid #E0E3E7; border-radius:7px; padding:6px 9px; text-align:center;">
            <code>Train: {gc['train']}</code> &middot; <code>Val: {gc['val']}</code> &middot; <code>Test: {gc['test']}</code> ({sp['total_sessions']} Sesi &middot; 0 Bocor!)
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S02: AGENDA + 3 GOALS (1.5m)
    # =========================================================================
    slides.append(
        make_agenda_goals_slide(
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.5 menit. Jelaskan peta 120 menit mengikuti 5 tahap Data Preparation Pipeline dan 3 target belajar utama.",
            steps=[
                ("0", "blue", "Pembuka & Urutan Pipeline", "6.5m", "1 foto Elsa mentah + bahaya urutan pipeline terbalik."),
                ("1", "blue", "Tahap 1: Data Collection", "10.0m", "4 sumber data, standar pemotretan multi-sesi, file rusak & SHA-256."),
                ("2", "red", "Tahap 2: Data Splitting", "11.5m", "Skema 2 vs 3 bagian, rasio (80:20 / 70:20:10), 5 metode & Group Split."),
                ("3", "green", "Tahap 3: Data Annotation", "8.5m", "Cara & kriteria Klasifikasi, BBox (IoU), Mask, & batas polos/ramai."),
                ("4", "yellow", "Tahap 4: Data Processing", "12.5m", "Satu per satu: EXIF/RGB, Resize Letterbox, Rescaling Train-only, tf.data."),
                ("5", "blue", "Tahap 5: Data Augmentation", "11.5m", "Satu per satu: Flip H/V, Rotasi/Zoom, Cahaya, Hue/Blur/Cutout + Hands-On."),
            ],
            goals=[
                ("Menjaga Data Bersih & Bebas Bocor (Anti-Leakage)", "Memilih sumber data sehat & membagi Train/Val/Test per sesi sebelum normalisasi atau augmentasi."),
                ("Memastikan Label & Bentuk Gambar Seragam", "Menerapkan kriteria anotasi konsisten, menjaga proporsi lewat Letterbox Padding, & merakit tf.data."),
                ("Memilih Data Augmentation yang Tepat Guna", "Menambah variasi foto Train satu per satu sesuai karakter objek tanpa merusak identitas Frozen."),
            ],
            rhythm_callout="<strong>Ritme 120 Menit:</strong> 60.5 menit teori &amp; 5 simulator &rarr; 5 menit istirahat &rarr; 44.5 menit Hands-On &amp; Detektif Kode &rarr; 10.0 menit Kuis, Kamus &amp; Rangkuman.",
            title_html='Peta 120 Menit &amp; <span class="hl-blue">5 Tahap Data Pipeline</span>',
        )
    )

    # =========================================================================
    # S03: CONTOH NYATA — 1 FOTO ELSA MENTAH (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Jembatan P01/P02 — 1 Foto Elsa Mentah di Mata Python" data-notes="Alokasi waktu: 1.5 menit. Jembatan dari P01/P02: perlihatkan 1 foto nyata Elsa langsung dari kamera HP dan masalah yang muncul bila langsung dimasukkan ke model.fit().">
      <div class="hdr-row">
        <div>
          <div class="kicker">PEMANASAN &middot; MENGIKUTI PERJALANAN 1 FOTO ELSA</div>
          <h2>Menyambung P01/P02: Apa Isi <span class="hl-blue">1 Foto Elsa Mentah</span> Ini?</h2>
        </div>
        <span class="loc-pill">📍 Posisi: Kamera &rarr; Sebelum Pipeline Data</span>
      </div>

      <div style="display:grid; grid-template-columns:0.86fr 1.14fr; gap:14px; flex:1; min-height:0; align-items:stretch;">
        <div class="card surface" style="justify-content:space-between; padding:12px 14px; border-top:5px solid #4285F4; gap:8px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:13px;">Contoh Nyata: <code>elsa_polos_01.jpg</code></strong>
            <span class="pill blue" style="font-size:9.2px;">Sesi: S02/S04 Polos</span>
          </div>
          <div style="position:relative; width:246px; flex:1; min-height:248px; margin:0 auto; border-radius:11px; overflow:hidden; border:2px solid #4285F4; background:#FFF;">
            <img src="assets/P03/thumb_elsa.jpg" alt="Elsa Mentah" style="width:100%; height:100%; object-fit:cover;"/>
            <div class="p3b-scan"></div>
            <span style="position:absolute; top:7px; right:7px; background:rgba(32,33,36,0.84); color:#FDD663; font-family:var(--font-code); font-size:9px; padding:2px 7px; border-radius:5px;">{d['clean_w']}x{d['clean_h']} px</span>
            <span style="position:absolute; bottom:7px; left:7px; right:7px; background:rgba(26,115,232,0.92); color:#FFF; font-family:var(--font-code); font-size:9px; padding:3px 6px; border-radius:5px; text-align:center;">Rentang Angka Piksel: [0 .. 255]</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px; font-family:var(--font-code); font-size:9.5px;">
            <div class="mini-box" style="padding:5px 8px; text-align:center;"><strong>Asal:</strong> Kamera HP 3:4 Tegak</div>
            <div class="mini-box" style="padding:5px 8px; text-align:center;"><strong>Target Input:</strong> <code>(224,224,3)</code></div>
          </div>
        </div>

        <div class="card" style="justify-content:space-between; padding:12px 14px; border-top:5px solid #EA4335; gap:8px;">
          <strong style="font-family:var(--font-title); font-size:13.2px; color:#202124;">3 Masalah Besar Jika Foto Mentah Langsung Dilatih ke Model</strong>
          <div class="mini-box grow" style="background:#FCE8E6; border-color:#F6AEA9;">
            <strong style="color:#C5221F;">1. Foto Beruntun Kembar Terpecah ke Train &amp; Test</strong>
            <div style="font-size:11.6px; margin-top:2px;">Foto beruntun dari sesi <code>S01</code> punya latar dinding &amp; cahaya persis sama &rarr; model menebak lewat hafalan dinding (<em>Data Leakage</em>), bukan mengenali bentuk Elsa!</div>
          </div>
          <div class="mini-box grow" style="background:#FEF7E0; border-color:#FDE293;">
            <strong style="color:#B06000;">2. Proporsi Gambar 3:4 Jadi Gepeng Jika Ditarik Paksa</strong>
            <div style="font-size:11.6px; margin-top:2px;">Memaksa <code>{d['clean_w']}&times;{d['clean_h']}</code> menjadi persegi <code>224&times;224</code> tanpa bingkai tepi melebarkan bentuk tubuh &amp; wajah figurin dibanding foto asli.</div>
          </div>
          <div class="mini-box grow" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">3. Skala [0..255] &amp; Salah Ejaan Label Mengacaukan Model</strong>
            <div style="font-size:11.6px; margin-top:2px;">MobileNetV2 butuh rentang angka simetris <code>[-1, +1]</code>; 1 salah ketik folder <code>"Elsa"</code> memecah 5 kelas menjadi 6 kelas yang memicu crash!</div>
          </div>
          <div class="callout green" style="font-size:11.5px; padding:8px 11px;">
            <strong>Solusi Hari Ini:</strong> Kita kawal <code>elsa_polos_01.jpg</code> melewati <strong>5 Tahap Berurutan</strong> hingga bersih dan siap dilatih!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S04: 5-STAGE PIPELINE & ANTI-LEAKAGE FLOW (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Pemanasan — Alur 5 Tahap Data Pipeline" data-notes="Alokasi waktu: 1.5 menit. Tunjukkan ke-5 tahap berurutan (Collection -> Splitting -> Annotation -> Processing -> Augmentation) beserta diagram aliran foto & dimensi data.">
      <div class="hdr-row">
        <div>
          <div class="kicker">PEMANASAN &middot; GAMBARAN BESAR ALUR DATA</div>
          <h2>Model Hebat Tetap Gagal Jika <span class="hl-red">Urutan Penyiapan Data Terbalik</span></h2>
        </div>
        <span class="loc-pill">📍 Peta 5 Tahap Berurutan</span>
      </div>

      <div class="pipe-flow" style="margin-top:2px;">
        <div class="pipe-card" style="border-top:4px solid #4285F4; background:#F8FAFF;">
          <span class="pipe-num pill blue">1. COLLECTION</span>
          <div class="pipe-ttl">Kumpul &amp; Saring Foto</div>
          <div class="pipe-sub">Pilih sumber data, potret multi-sesi, cek corrupt &amp; duplikat SHA-256.</div>
          <div class="pipe-out" style="background:#E8F0FE; color:#1A73E8;">{n_tot} Foto Sehat</div>
        </div>
        <div class="pipe-card" style="border-top:4px solid #EA4335; background:#FFF8F7;">
          <span class="pipe-num pill red">2. SPLITTING</span>
          <div class="pipe-ttl">Pagar Anti-Bocor</div>
          <div class="pipe-sub">Bagi Train/Val/Test <strong>per sesi foto</strong> sebelum ubah piksel atau variasi!</div>
          <div class="pipe-out" style="background:#FCE8E6; color:#C5221F;">{gc['train']} / {gc['val']} / {gc['test']}</div>
        </div>
        <div class="pipe-card" style="border-top:4px solid #34A853; background:#F5FBF7;">
          <span class="pipe-num pill green">3. ANNOTATION</span>
          <div class="pipe-ttl">Seragamkan Label</div>
          <div class="pipe-sub">Tetapkan kriteria kelas/kotak/mask + audit ejaan <code>metadata.csv</code>.</div>
          <div class="pipe-out" style="background:#E6F4EA; color:#137333;">5 Kelas Baku</div>
        </div>
        <div class="pipe-card" style="border-top:4px solid #FBBC04; background:#FFFDF5;">
          <span class="pipe-num pill yellow">4. PROCESSING</span>
          <div class="pipe-ttl">Seragamkan Tensor</div>
          <div class="pipe-sub">EXIF/RGB, Letterbox <code>224&times;224</code>, Rescaling, &amp; <code>tf.data</code> batch.</div>
          <div class="pipe-out" style="background:#FEF7E0; color:#B06000;">(B,224,224,3)</div>
        </div>
        <div class="pipe-card" style="border-top:4px solid #4285F4; background:#F8FAFF;">
          <span class="pipe-num pill blue">5. AUGMENTATION</span>
          <div class="pipe-ttl">Perkaya Train Saja</div>
          <div class="pipe-sub">Flip H, rotasi ringan, cahaya &amp; oklusi <strong>hanya di Train</strong> (Val/Test 0%).</div>
          <div class="pipe-out" style="background:#E8F0FE; color:#1A73E8;">Siap model.fit()</div>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1.18fr 0.82fr; gap:12px; flex:1; min-height:0; align-items:stretch;">
        <div class="card" style="padding:11px 14px; justify-content:space-between; gap:6px;">
          <strong style="font-family:var(--font-title); font-size:12.6px;">Perbandingan Aliran Data: Jalur Aman vs Jalur Bocor (<em>Data Leakage</em>)</strong>
          <svg viewBox="0 0 540 202" style="width:100%; flex:1; min-height:0; display:block;">
            <rect x="6" y="6" width="528" height="88" rx="10" fill="#F5FBF7" stroke="#34A853" stroke-width="1.6"/>
            <text x="16" y="25" font-family="Poppins" font-size="10.2" font-weight="700" fill="#137333">✓ JALUR BENAR (Bebas Kebocoran / Anti-Leakage):</text>
            <text x="16" y="40" font-family="Roboto" font-size="8.6" fill="#5F6368">Statistik &amp; variasi acak hanya menyentuh Train setelah data dikunci per sesi.</text>
            <line x1="120" y1="65" x2="430" y2="65" stroke="#34A853" stroke-width="2.2" class="p3b-flow"/>
            <rect x="16" y="49" width="110" height="32" rx="7" fill="#E8F0FE" stroke="#4285F4"/>
            <text x="71" y="69" text-anchor="middle" font-family="Roboto Mono" font-size="9.2" font-weight="700" fill="#1A73E8">1. Collect ({n_tot})</text>
            <rect x="148" y="49" width="122" height="32" rx="7" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.8"/>
            <text x="209" y="69" text-anchor="middle" font-family="Roboto Mono" font-size="9.2" font-weight="700" fill="#C5221F">2. Split Pagar!</text>
            <rect x="292" y="49" width="112" height="32" rx="7" fill="#FEF7E0" stroke="#FBBC04"/>
            <text x="348" y="69" text-anchor="middle" font-family="Roboto Mono" font-size="9.2" font-weight="700" fill="#B06000">4. Stats Train</text>
            <rect x="424" y="49" width="98" height="32" rx="7" fill="#E6F4EA" stroke="#34A853"/>
            <text x="473" y="69" text-anchor="middle" font-family="Roboto Mono" font-size="9.2" font-weight="700" fill="#137333">5. Aug Train ✓</text>

            <rect x="6" y="106" width="528" height="88" rx="10" fill="#FFF8F7" stroke="#EA4335" stroke-width="1.6"/>
            <text x="16" y="125" font-family="Poppins" font-size="10.2" font-weight="700" fill="#C5221F">✕ JALUR BOCOR (Urutan Terbalik):</text>
            <text x="16" y="140" font-family="Roboto" font-size="8.6" fill="#5F6368">Augmentasi &amp; normalisasi dilakukan sebelum Split &rarr; foto Test ikut mengotori Train!</text>
            <line x1="120" y1="165" x2="430" y2="165" stroke="#EA4335" stroke-width="2.2" class="p3b-flow-slow"/>
            <rect x="16" y="149" width="110" height="32" rx="7" fill="#E8F0FE" stroke="#4285F4"/>
            <text x="71" y="169" text-anchor="middle" font-family="Roboto Mono" font-size="9.2" fill="#202124">1. Collect ({n_tot})</text>
            <rect x="148" y="149" width="122" height="32" rx="7" fill="#FCE8E6" stroke="#EA4335"/>
            <text x="209" y="169" text-anchor="middle" font-family="Roboto Mono" font-size="9" font-weight="700" fill="#C5221F">Aug + Rata2 Semua!</text>
            <rect x="292" y="149" width="112" height="32" rx="7" fill="#FCE8E6" stroke="#EA4335"/>
            <text x="348" y="169" text-anchor="middle" font-family="Roboto Mono" font-size="9" font-weight="700" fill="#C5221F">Split Akhir (Bocor)</text>
            <rect x="424" y="149" width="98" height="32" rx="7" fill="#EA4335"/>
            <text x="473" y="169" text-anchor="middle" font-family="Roboto Mono" font-size="9" font-weight="700" fill="#FFFFFF">Nilai Palsu!</text>
          </svg>
        </div>

        <div class="card surface" style="border-left:5px solid #FBBC04; background:#FFFDF5; justify-content:space-between; padding:12px 14px; gap:8px;">
          <span class="pill yellow" style="width:fit-content;">ATURAN UTAMA ANTI-BOCOR</span>
          <div class="card-title" style="font-size:14.2px;">Mengapa Data Splitting Ditaruh di Tahap #2?</div>
          <div class="mini-box grow" style="background:#FFFFFF; border-color:#FDE293;">
            <strong style="color:#B06000;">1. Pagar Sebelum Hitung Rata-Rata Warna (#4)</strong>
            <div style="font-size:11.5px; margin-top:2px;">Begitu foto dipisah ke <code>train / val / test</code>, angka rata-rata warna piksel hanya diukur dari <code>train</code> — tidak tercampur data evaluasi!</div>
          </div>
          <div class="mini-box grow" style="background:#FFFFFF; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">2. Pagar Sebelum Variasi Foto (#5)</strong>
            <div style="font-size:11.5px; margin-top:2px;">Variasi foto (Data Augmentation) hanya aktif di <code>train</code> sehingga data <code>val/test</code> tetap 100% asli.</div>
          </div>
          <div class="callout green" style="font-size:11.3px; padding:8px 10px;">
            <strong>Target Praktikum:</strong> Mengubah <code>{n_tot} foto ({cond['polos']} polos, {cond['ramai']} ramai)</code> menjadi batch <code>(B, 224, 224, 3)</code> bebas bocor!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S05: QA #1 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa1",
            qa_num=1,
            kicker="PEMANASAN &middot; TANYA-JAWAB #1",
            title_html='Kenapa Urutan <span class="hl-red">Pipeline Data</span> Tidak Boleh Terbalik?',
            question_html="Seorang pemula melakukan <strong>Data Augmentation (memperbanyak 3&times; foto)</strong> dan <strong>Normalisasi</strong> ke seluruh 143 foto terlebih dulu, baru membagi Train/Test di akhir. Apa masalah fatal yang terjadi?",
            choices=[
                "A. Foto asli & hasil augmentasinya bisa masuk ke Train sekaligus Test — model menebak data yang sudah pernah ia lihat (Data Leakage).",
                "B. Ukuran file JPG otomatis membengkak 10x lipat di Google Drive.",
                "C. GPU Colab tidak bisa membaca foto yang ukurannya sama-sama 224x224.",
            ],
            answer_html="<strong>Benar: A!</strong> Membagi data <strong>setelah</strong> augmentasi atau memakai rata-rata/std seluruh dataset sebelum split membuat informasi Test Set bocor ke Train Set. Akurasi evaluasi tampak tinggi palsu, tapi turun drastis saat bertemu foto baru!",
            vis_q_html=_qa_vis_box(
                "red", "SKENARIO SALAH: AUGMENT DULU BARU SPLIT",
                """<div class="qa-photo-tile" style="border-color:#EA4335;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="Elsa Train"/>
                  <span style="font-family:var(--font-code); font-size:9.5px; font-weight:700; color:#1A73E8;">Elsa Asli &rarr; Train</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#EA4335; background:#FFF8F7;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="Elsa Rotasi Bocor" style="transform:scaleX(-1) rotate(8deg);"/>
                  <span style="font-family:var(--font-code); font-size:9.5px; font-weight:700; color:#C5221F;">Elsa Flip &rarr; Test?</span>
                </div>""",
                "#FCE8E6", "#EA4335",
                "<strong>Pertanyaan Pemantik:</strong> Dua versi dari foto kamera yang persis sama masuk ke Train &amp; Test — apakah evaluasi Test masih jujur?",
            ),
            vis_a_html=_qa_vis_box(
                "green", "JALUR BENAR: SPLIT (#2) BARU AUGMENT (#5) ✓",
                """<div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="Train Elsa" style="transform:scaleX(-1) rotate(6deg);"/>
                  <span style="font-family:var(--font-code); font-size:9.5px; font-weight:700; color:#137333;">Train: S01 (Augment ✓)</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#4285F4; background:#F8FAFF;">
                  <img src="assets/P03/thumb_elsa_ramai.jpg" alt="Test Elsa Murni"/>
                  <span style="font-family:var(--font-code); font-size:9.5px; font-weight:700; color:#1A73E8;">Test: S05 (Murni 0% Aug)</span>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Aturan Anti-Leakage:</strong> Train &amp; Test berasal dari sesi terpisah; semua statistik warna (#4) &amp; augmentasi (#5) hanya beroperasi di wilayah Train.",
            ),
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Minta peserta menebak opsi A/B/C sebelum klik Jawaban.",
            bar_color="red",
            correct_choice="A",
            data_title="Tanya-Jawab #1 — Anti-Leakage Pipeline",
        )
    )

    # =========================================================================
    # BAB 1: TAHAP #1 — DATA COLLECTION (S06–S11 · 10.0 menit)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="TAHAP 1 DARI 5 &middot; DATA COLLECTION",
            title="Data Collection:<br/>Sumber Data &amp; Kualitas Bahan Baku",
            description="Bagaimana memperoleh dataset gambar (foto sendiri hingga dataset publik), protokol pemotretan multi-sesi, cek file rusak & duplikat SHA-256.",
            chips=[
                ("1", "4 Sumber Data", "Kamera Sendiri, Publik, API, Sintetik"),
                ("2", "Protokol Sesi", "Variasi sudut, cahaya, polos vs ramai"),
                ("3", "Audit File", "Image.verify() + sidik jari SHA-256"),
                ("4", "Audit Frozen", f"{n_tot} foto valid dari {sp['total_sessions']} sesi"),
            ],
            footer_label=FOOTER,
            data_title="Bab 1 — Tahap #1 Data Collection",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 1 (Tahap #1 Data Collection).",
        )
    )

    # S07: Alur & 4 Cara Memperoleh Dataset Gambar (2.0m)
    slides.append(f"""
    <section class="slide" data-title="1.1 Alur & 4 Cara Memperoleh Dataset Gambar" data-notes="Alokasi waktu: 2.0 menit. Jelaskan alur Data Collection dan 4 cara memperoleh dataset gambar: (1) pemotretan sendiri seperti Frozen v1, (2) dataset publik Kaggle/Roboflow, (3) API/scraping legal, dan (4) data sintetik.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #1 &middot; ALUR &amp; SUMBER PENGUMPULAN DATA</div>
          <h2>Bagaimana Memperoleh Dataset? <span class="hl-blue">Alur</span> &amp; <span class="hl-green">4 Sumber Utama</span></h2>
        </div>
        <span class="loc-pill">📍 Tahap 1 / 5 (Data Collection)</span>
      </div>

      <div style="background:#F8F9FA; border:1.4px solid #DADCE0; border-radius:11px; padding:7px 14px; display:flex; align-items:center; justify-content:space-between; gap:8px; font-family:var(--font-title); font-size:11.5px;">
        <strong style="color:#1A73E8;">Alur Collection:</strong>
        <span class="pill blue" style="font-size:10px;">1. Tentukan Target &amp; Kelas</span><span>&rarr;</span>
        <span class="pill green" style="font-size:10px;">2. Potret / Unduh Sumber</span><span>&rarr;</span>
        <span class="pill yellow" style="font-size:10px;">3. Konversi &amp; Catat Sesi</span><span>&rarr;</span>
        <span class="pill red" style="font-size:10px;">4. Saring Corrupt &amp; Duplikat</span>
      </div>

      <div style="display:grid; grid-template-columns:repeat(2, minmax(0,1fr)); grid-template-rows:repeat(2, minmax(0,1fr)); gap:11px; flex:1; min-height:0;">
        <div class="card" style="border-top:4px solid #4285F4; background:#F8FAFF; padding:11px 14px; justify-content:space-between; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.6px; color:#1A73E8;">1. Pemotretan Langsung (<em>Self-Collection</em>)</strong>
            <span class="pill blue" style="font-size:9px;">Dipakai Proyek Frozen!</span>
          </div>
          <div style="display:grid; grid-template-columns:72px 1fr; gap:10px; align-items:center;">
            <img src="assets/P03/thumb_elsa_ramai.jpg" alt="Self Collection" style="width:72px; height:72px; object-fit:cover; border-radius:8px; border:1.5px solid #4285F4;"/>
            <div style="font-size:11.6px; line-height:1.42; color:#3C4043;">
              Memotret objek sendiri memakai kamera HP (<code>.HEIC &rarr; .jpg</code>). Kita bisa mengatur penuh variasi <strong>sudut, jarak, cahaya redup/terang, &amp; latar polos vs ramai</strong>.
            </div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.6px; color:#1A73E8; background:#FFF; border:1px solid #C6DAFC; border-radius:6px; padding:4px 8px;">Kelebihan: Hak cipta aman &amp; paling cocok dengan kamera pengujian asli.</div>
        </div>

        <div class="card" style="border-top:4px solid #34A853; background:#F5FBF7; padding:11px 14px; justify-content:space-between; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.6px; color:#137333;">2. Dataset Publik Terbuka (<em>Open Datasets</em>)</strong>
            <span class="pill green" style="font-size:9px;">Cepat &amp; Besar</span>
          </div>
          <div style="font-size:11.8px; line-height:1.46; color:#3C4043;">
            Mengunduh dari repositori tepercaya seperti <strong>Kaggle, Roboflow Universe, Hugging Face Datasets, atau COCO / Open Images</strong> untuk tahap prototipe cepat.
          </div>
          <div style="display:flex; gap:5px; flex-wrap:wrap; font-family:var(--font-code); font-size:9.2px;">
            <span class="pill green" style="font-size:9px;">Kaggle</span>
            <span class="pill green" style="font-size:9px;">Roboflow Universe</span>
            <span class="pill green" style="font-size:9px;">Hugging Face</span>
          </div>
          <div style="font-family:var(--font-code); font-size:9.6px; color:#137333; background:#FFF; border:1px solid #A8DAB5; border-radius:6px; padding:4px 8px;">Wajib cek: Lisensi komersial/riset &amp; kemiripan dengan foto dunia nyata!</div>
        </div>

        <div class="card" style="border-top:4px solid #FBBC04; background:#FFFDF5; padding:11px 14px; justify-content:space-between; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.6px; color:#B06000;">3. API Resmi &amp; Ekstraksi Katalog Terkontrol</strong>
            <span class="pill yellow" style="font-size:9px;">Butuh Saringan Ketat</span>
          </div>
          <div style="font-size:11.8px; line-height:1.46; color:#3C4043;">
            Mengambil gambar melalui API partner/katalog dengan izin eksplisit (<em>terms of service</em>). Sangat rentan mengandung <strong>foto buram, stiker watermark, iklan, atau duplikat</strong>.
          </div>
          <div style="display:flex; gap:5px; flex-wrap:wrap; font-family:var(--font-code); font-size:9px;">
            <span class="pill yellow" style="font-size:8.8px;">Cek Izin/API Key</span>
            <span class="pill yellow" style="font-size:8.8px;">Buang Watermark</span>
            <span class="pill yellow" style="font-size:8.8px;">Filter Resolusi</span>
          </div>
          <div style="font-family:var(--font-code); font-size:9.6px; color:#B06000; background:#FFF; border:1px solid #FDE293; border-radius:6px; padding:4px 8px;">Syarat mutlak: Patuhi hak cipta &amp; bersihkan gambar noise sebelum Annotation.</div>
        </div>

        <div class="card" style="border-top:4px solid #EA4335; background:#FFF8F7; padding:11px 14px; justify-content:space-between; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.6px; color:#C5221F;">4. Data Sintetik &amp; Pengambilan Bertahap</strong>
            <span class="pill red" style="font-size:9px;">Pelengkap Kelas Langka</span>
          </div>
          <div style="font-size:11.8px; line-height:1.46; color:#3C4043;">
            Membuat gambar komposit/render 3D atau menambah foto bertahap (<em>v1 &rarr; v2</em>) khusus pada kelas atau kondisi yang masih kurang jumlah fotonya (mis. menambah foto <code>ramai</code>).
          </div>
          <div style="display:flex; gap:5px; flex-wrap:wrap; font-family:var(--font-code); font-size:9px;">
            <span class="pill red" style="font-size:8.8px;">Render 3D / Komposit</span>
            <span class="pill red" style="font-size:8.8px;">Sesi v1 &rarr; v2</span>
            <span class="pill red" style="font-size:8.8px;">Test Wajib Foto Asli</span>
          </div>
          <div style="font-family:var(--font-code); font-size:9.6px; color:#C5221F; background:#FFF; border:1px solid #F6AEA9; border-radius:6px; padding:4px 8px;">Aturan: Test Set wajib tetap menggunakan foto kamera nyata, bukan sintetik!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S08: Standar Pemotretan Multi-Sesi + Visual Contoh Nyata + SHA-256 (2.0m)
    slides.append(f"""
    <section class="slide" data-title="1.2 Contoh Foto Koleksi, Multi-Sesi & Sidik Jari SHA-256" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan contoh foto nyata multi-sesi (polos terang, ramai terang, polos redup vs file rusak) serta mekanisme Image.verify() dan SHA-256.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #1 &middot; STANDAR KUALITAS &amp; PEMERIKSAAN FILE MASUK</div>
          <h2>Contoh Sesi Foto Nyata, <span class="hl-red">Deteksi Corrupt</span> &amp; <span class="hl-blue">Duplikat SHA-256</span></h2>
        </div>
        <span class="loc-pill">📍 Tahap 1 / 5 (Quality Control)</span>
      </div>

      <div class="card" style="padding:8px 12px; align-items:center; justify-content:center;">
        <img src="assets/P03/01b_collection_sessions_examples.png" alt="Contoh Foto Sesi Nyata Frozen vs File Rusak" style="width:100%; height:100%; max-height:224px; object-fit:contain; border-radius:8px;"/>
      </div>

      <div style="display:grid; grid-template-columns:1fr 1.08fr; gap:12px; flex:1; min-height:0; align-items:stretch;">
        <div class="card surface" style="border-top:4px solid #4285F4; padding:10px 13px; justify-content:space-between; gap:6px;">
          <strong style="font-family:var(--font-title); font-size:12.4px;">Protokol Foto Sehat &amp; Konversi File (<code>data/frozen_v1/</code>)</strong>
          <div style="font-size:11.3px; line-height:1.45; color:#3C4043;">
            &bull; <strong>Multi-Sesi:</strong> Pisahkan pengambilan dalam beberapa sesi (<code>S01..S07</code>) agar variasi cahaya &amp; meja tercatat.<br/>
            &bull; <strong>Konversi Bersih:</strong> <code>.HEIC &rarr; .jpg</code> (<code>{d['clean_w']}&times;{d['clean_h']}</code>) sekaligus meluruskan rotasi <code>EXIF</code>.<br/>
            &bull; <strong>Cek Rusak:</strong> <code>Image.verify()</code> memblokir file terpotong/<em>corrupt</em> sebelum masuk Training.
          </div>
          <div class="callout blue" style="font-size:10.8px; padding:6px 9px;">
            <strong>Audit Frozen v1:</strong> <code>{n_tot} foto valid</code>, <code>{d['corrupt_count']} rusak</code>, <code>{d['duplicate_count']} duplikat</code>!
          </div>
        </div>

        <div class="card" style="border-top:4px solid #EA4335; padding:10px 13px; justify-content:space-between; gap:5px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.4px;">Cara Kerja Sidik Jari Byte (<code>SHA-256</code>)</strong>
            <span class="pill red" style="font-size:8.8px;">Nama Beda Tetap Ketahuan!</span>
          </div>
          <svg viewBox="0 0 430 140" preserveAspectRatio="xMidYMid meet" style="width:100%; flex:1; min-height:0;">
            <rect x="4" y="4" width="422" height="62" rx="8" fill="#FFF8F7" stroke="#EA4335" stroke-width="1.3"/>
            <text x="14" y="19" font-family="Poppins" font-size="9" font-weight="700" fill="#C5221F">KASUS A: Salinan Kembar (Byte Identik)</text>
            <rect x="14" y="25" width="114" height="17" rx="5" fill="#FFF" stroke="#DADCE0"/><text x="71" y="37" text-anchor="middle" font-family="Roboto Mono" font-size="8" fill="#202124">elsa_01.jpg</text>
            <rect x="14" y="45" width="114" height="17" rx="5" fill="#FFF" stroke="#DADCE0"/><text x="71" y="57" text-anchor="middle" font-family="Roboto Mono" font-size="8" fill="#202124">copy_baru.jpg</text>
            <line x1="130" y1="34" x2="180" y2="43" stroke="#EA4335" stroke-width="1.6" class="p3b-flow"/>
            <line x1="130" y1="53" x2="180" y2="45" stroke="#EA4335" stroke-width="1.6" class="p3b-flow"/>
            <rect x="182" y="26" width="84" height="34" rx="7" fill="#202124"/><text x="224" y="46" text-anchor="middle" font-family="Poppins" font-size="9.2" font-weight="700" fill="#FDD663">SHA-256</text>
            <line x1="268" y1="43" x2="294" y2="43" stroke="#EA4335" stroke-width="1.8" class="p3b-flow"/>
            <rect x="296" y="25" width="122" height="36" rx="7" fill="#FCE8E6" stroke="#EA4335"/><text x="357" y="41" text-anchor="middle" font-family="Roboto Mono" font-size="8.2" font-weight="700" fill="#C5221F">e801.. == e801..</text><text x="357" y="55" text-anchor="middle" font-family="Poppins" font-size="8.6" font-weight="700" fill="#C5221F">✕ DUPLIKAT HAPUS!</text>

            <rect x="4" y="72" width="422" height="62" rx="8" fill="#F5FBF7" stroke="#34A853" stroke-width="1.3"/>
            <text x="14" y="87" font-family="Poppins" font-size="9" font-weight="700" fill="#137333">KASUS B: Foto Sesi Berbeda (Byte Berbeda)</text>
            <rect x="14" y="93" width="114" height="17" rx="5" fill="#FFF" stroke="#DADCE0"/><text x="71" y="105" text-anchor="middle" font-family="Roboto Mono" font-size="8" fill="#202124">elsa_S01_01.jpg</text>
            <rect x="14" y="113" width="114" height="17" rx="5" fill="#FFF" stroke="#DADCE0"/><text x="71" y="125" text-anchor="middle" font-family="Roboto Mono" font-size="8" fill="#202124">elsa_S02_01.jpg</text>
            <line x1="130" y1="102" x2="180" y2="111" stroke="#34A853" stroke-width="1.6" class="p3b-flow"/>
            <line x1="130" y1="121" x2="180" y2="113" stroke="#34A853" stroke-width="1.6" class="p3b-flow"/>
            <rect x="182" y="94" width="84" height="34" rx="7" fill="#202124"/><text x="224" y="114" text-anchor="middle" font-family="Poppins" font-size="9.2" font-weight="700" fill="#81C995">SHA-256</text>
            <line x1="268" y1="111" x2="294" y2="111" stroke="#34A853" stroke-width="1.8" class="p3b-flow"/>
            <rect x="296" y="93" width="122" height="36" rx="7" fill="#E6F4EA" stroke="#34A853"/><text x="357" y="109" text-anchor="middle" font-family="Roboto Mono" font-size="8.2" font-weight="700" fill="#137333">e801.. != 3c9f..</text><text x="357" y="123" text-anchor="middle" font-family="Poppins" font-size="8.6" font-weight="700" fill="#137333">✓ UNIK &amp; VALID!</text>
          </svg>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S09: SIMULATOR #1 — Pemeriksaan Koleksi (2.5m)
    slides.append(f"""
    <section class="slide" id="sim-col-slide" data-title="1.3 Simulator #1 — Pemeriksaan Koleksi & Jebakan Data" data-notes="Alokasi waktu: 2.5 menit. Simulator #1: pilih karakter Frozen di atas (.ds-chip), uji 4 kondisi kualitas koleksi, dan amati periksa file rusak/duplikat/EXIF secara berurutan.">
      <div class="hdr-row" style="margin-bottom:4px;">
        <div>
          <div class="kicker">TAHAP #1 &middot; SIMULATOR PEMERIKSAAN DATA COLLECTION</div>
          <h2>Simulator #1: <span class="hl-blue">Pemeriksaan Koleksi</span> &amp; <span class="hl-red">Deteksi Jebakan Data</span></h2>
        </div>
        <span class="loc-pill" id="col-score-pill" style="background:#E6F4EA; color:#137333; border-color:#A8DAB5;">Skor Koleksi: 95/100 ✓</span>
      </div>

      <div class="sim-bar pdf-keep-ui" id="sim-col-bar" style="margin-bottom:5px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:4px 8px; gap:5px;">
        <div style="display:flex; gap:4px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="col-play-btn" onclick="playColSim()">&#9654; Putar Cek</button>
          <button type="button" class="btn-ui outline" onclick="stepColSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Cek</button>
          <button type="button" class="btn-ui outline" onclick="resetColSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="col-mode-bar">
          <button type="button" class="btn-ui" data-colmode="ideal" onclick="setColMode('ideal')">1. Multi-Sesi Sehat ✓</button>
          <button type="button" class="btn-ui outline" data-colmode="burst" onclick="setColMode('burst')">2. Duplikat SHA-256</button>
          <button type="button" class="btn-ui outline" data-colmode="exif" onclick="setColMode('exif')">3. EXIF HP Miring</button>
          <button type="button" class="btn-ui outline" data-colmode="bias" onclick="setColMode('bias')">4. Semua Polos (Bias)</button>
        </div>
      </div>

      {_ds_chip_row("col", cc, "setColChar")}

      <div style="display:grid; grid-template-columns:1.08fr 0.92fr; gap:11px; flex:1; min-height:0; margin-top:6px;">
        <div class="card" style="justify-content:space-between; padding:10px 13px; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.4px;" id="col-vis-ttl">Sampel Koleksi Multi-Sesi Sehat</strong>
            <span class="pill blue" id="col-hash-pill" style="font-size:9.2px;">SHA-256 Unik ✓</span>
          </div>
          <div style="position:relative; flex:1; min-height:0; display:flex; flex-direction:column; gap:6px;">
            <div id="col-grid-photos" style="display:grid; grid-template-columns:repeat(3, 1fr); gap:8px; flex:1; align-items:stretch;"></div>
            <canvas id="col-scan-canvas" width="520" height="44" style="width:100%; height:44px; border-radius:8px; border:1px solid #DADCE0; background:#F8F9FA;"></canvas>
          </div>
          <div class="callout green" id="col-diag-box" style="font-size:11.2px; padding:7px 10px;"></div>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:10px 13px; gap:6px;">
          <strong style="font-family:var(--font-title); font-size:12.4px;">Daftar Pemeriksaan Otomatis Foto Masuk</strong>
          <div style="display:flex; flex-direction:column; gap:6px; flex:1; justify-content:space-between;" id="col-checks-list"></div>
          <div style="background:#181A1F; color:#81C995; border:1px solid #3C4043; border-radius:8px; padding:6px 9px; font-family:var(--font-code); font-size:9.5px;" id="col-cli-log"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S10: Real Frozen Inventory (2.0m)
    slides.append(f"""
    <section class="slide" data-title="1.4 Hasil Pemeriksaan Nyata Dataset Frozen" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan statistik riil hasil pemeriksaan pada data/frozen_v1/: {n_tot} foto dari {sp['total_sessions']} sesi pemotretan.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #1 &middot; HASIL PEMERIKSAAN DATA NYATA (data/frozen_v1/)</div>
          <h2>Potret Nyata Dataset Frozen: <span class="hl-blue">{n_tot} Foto</span> dari <span class="hl-green">{sp['total_sessions']} Sesi Pemotretan</span></h2>
        </div>
        <span class="loc-pill">📍 Hasil Cek Data Nyata</span>
      </div>
      <div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:12px; flex:1; min-height:0; align-items:stretch;">
        <div class="card" style="padding:8px; justify-content:center; align-items:center;">
          <img src="assets/P03/01_collection_inventory.png" alt="Pemeriksaan Koleksi Frozen v1" style="width:100%; height:100%; max-height:425px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; gap:7px; padding:11px 13px;">
          <div class="card-top-bar bar-blue"></div>
          <strong style="font-family:var(--font-title); font-size:13.2px;">Temuan &amp; Sampel Latar Proyek Nyata</strong>
          <div style="display:grid; grid-template-columns:repeat(3, 1fr); gap:6px;">
            <div style="text-align:center; background:#FFF; border:1px solid #C6DAFC; border-radius:7px; padding:4px;">
              <img src="assets/P03/thumb_anna.jpg" alt="Anna Polos" style="width:100%; height:58px; object-fit:cover; border-radius:5px;"/>
              <div style="font-family:var(--font-code); font-size:8.4px; margin-top:2px; color:#1A73E8;">S01 Polos</div>
            </div>
            <div style="text-align:center; background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:4px;">
              <img src="assets/P03/thumb_elsa_ramai.jpg" alt="Elsa Ramai" style="width:100%; height:58px; object-fit:cover; border-radius:5px;"/>
              <div style="font-family:var(--font-code); font-size:8.4px; margin-top:2px; color:#B06000;">S02 Ramai</div>
            </div>
            <div style="text-align:center; background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:4px;">
              <img src="assets/P03/thumb_olaf_ramai.jpg" alt="Olaf Ramai" style="width:100%; height:58px; object-fit:cover; border-radius:5px;"/>
              <div style="font-family:var(--font-code); font-size:8.4px; margin-top:2px; color:#137333;">S05 Ramai</div>
            </div>
          </div>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:7px 9px;">
            <strong style="color:#137333; font-size:11.6px;">1. Jumlah Karakter Seimbang</strong>
            <div style="font-size:10.8px; margin-top:2px;"><code>anna:{cc['anna']}</code> &middot; <code>elsa:{cc['elsa']}</code> &middot; <code>christoph:{cc['christoph']}</code> &middot; <code>olaf:{cc['olaf']}</code> &middot; <code>sven:{cc['sven']}</code></div>
          </div>
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:7px 9px;">
            <strong style="color:#B06000; font-size:11.6px;">2. Imbangan Polos vs Ramai &amp; Kesehatan</strong>
            <div style="font-size:10.8px; margin-top:2px;"><code>polos={cond['polos']}</code> (~71%) vs <code>ramai={cond['ramai']}</code> (~29%); <code>{d['corrupt_count']} rusak</code>, <code>{d['duplicate_count']} duplikat</code>.</div>
          </div>
          <div class="callout red" style="font-size:11px; padding:7px 9px;">
            <strong>Kunci ke Tahap #2:</strong> Karena berasal dari <code>{sp['total_sessions']} sesi</code>, split acak akan memecah foto satu sesi!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S11: QA #2 (1.0m)
    slides.append(
        make_qa_slide(
            qa_id="qa2",
            qa_num=2,
            kicker="TAHAP #1 &middot; TANYA-JAWAB #2",
            title_html='Jebakan Jumlah Banyak: <span class="hl-blue">500 Foto Sekaligus</span> vs <span class="hl-green">120 Foto Beragam</span>',
            question_html="Manakah koleksi data yang membuat model CNN jauh lebih tangguh mengenali Elsa saat diuji di meja kamar berantakan: <strong>(A) 500 foto Elsa</strong> difoto beruntun di dinding putih yang sama, atau <strong>(B) 120 foto Elsa</strong> dari 6 pencahayaan dan sudut meja berbeda?",
            choices=[
                "A. 500 foto dari 1 sesi (jumlah besar selalu menang mutlak).",
                "B. 120 foto dari 6 sesi berbeda (keragaman latar & cahaya melatih ketangguhan model).",
                "C. Keduanya persis sama saja hasilnya.",
            ],
            answer_html="<strong>Benar: B!</strong> 500 foto beruntun dari tempat yang sama hanya memberi contoh yang nyaris kembar — model mengambil jalan pintas menghafal dinding putihnya saja, bukan mengenali figur Elsa. Keragaman suasana antar-sesi jauh lebih berharga!",
            vis_q_html=_qa_vis_box(
                "blue", "BANDINGKAN KUALITAS KERAGAMAN FOTO",
                """<div class="qa-photo-tile" style="border-color:#EA4335;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="1 Sesi Terulang"/>
                  <span style="font-family:var(--font-code); font-size:9.3px; font-weight:700; color:#C5221F;">Opsi A: 500&times; 1 Dinding</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#34A853;">
                  <img src="assets/P03/thumb_elsa_ramai.jpg" alt="Multi-Sesi Beragam"/>
                  <span style="font-family:var(--font-code); font-size:9.3px; font-weight:700; color:#137333;">Opsi B: 120&times; 6 Sesi Beda</span>
                </div>""",
                "#F8F9FA", "#DADCE0",
                "<strong>Tanya Kelas:</strong> Apakah jumlah foto besar dari 1 lokasi saja cukup ketika kamera nanti berpindah ke latar rak ramai?",
            ),
            vis_a_html=_qa_vis_box(
                "green", "OPSI B MENANG: KERAGAMAN MENGALAHKAN KUANTITAS KEMBAR ✓",
                """<div class="qa-photo-tile" style="border-color:#EA4335; background:#FFF8F7;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="Hafal Dinding"/>
                  <span style="font-family:var(--font-code); font-size:9px; font-weight:700; color:#C5221F;">A: Hafal Dinding ✕</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7;">
                  <img src="assets/P03/thumb_elsa_ramai.jpg" alt="Tangguh di Ramai"/>
                  <span style="font-family:var(--font-code); font-size:9px; font-weight:700; color:#137333;">B: Tangguh di Rak ✓</span>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Pelajaran Koleksi:</strong> Variasi pencahayaan, sudut kamera, dan latar belakang memaksa CNN mempelajari bentuk figur Elsa yang sesungguhnya.",
            ),
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Tegaskan makna keragaman antar-sesi vs jebakan hafal latar dinding.",
            bar_color="blue",
            correct_choice="B",
            data_title="Tanya-Jawab #2 — Kualitas vs Kuantitas Foto",
        )
    )

    # =========================================================================
    # BAB 2: TAHAP #2 — DATA SPLITTING (S12–S18 · 11.5 menit)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-red",
            kicker="TAHAP 2 DARI 5 &middot; DATA SPLITTING",
            title="Data Splitting:<br/>Skema, Metode &amp; Anti-Leakage",
            description="Memilih pembagian 2-bagian vs 3-bagian sesuai ukuran dataset & tujuan, lalu mengunci sesi pemotretan agar evaluasi tetap objektif 100%.",
            chips=[
                ("1", "2 vs 3 Bagian", "80:20 vs 70:20:10 &amp; 70:15:15"),
                ("2", "5 Metode Split", "Random, Stratified, Group, Time, K-Fold"),
                ("3", "Group Split", "1 sesi foto utuh ke 1 split"),
                ("4", "split_log.csv", f"{gc['train']}/{gc['val']}/{gc['test']} ({sp['group_shared_sessions']} bocor)"),
            ],
            footer_label=FOOTER,
            data_title="Bab 2 — Tahap #2 Data Splitting",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 2 (Tahap #2 Data Splitting).",
        )
    )

    # S13: Skema Pembagian 2 Bagian vs 3 Bagian & Kondisi Pemilihan Rasio (2.0m)
    slides.append(f"""
    <section class="slide" data-title="2.1 Skema Split 2 vs 3 Bagian & Kondisi Rasio" data-notes="Alokasi waktu: 2.0 menit. Jelaskan perbedaan pembagian 2 bagian (Train/Test 80:20) vs 3 bagian (Train/Val/Test: 70:20:10, 70:15:15, 80:10:10, 98:1:1) beserta kondisi kapan masing-masing dipilih.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #2 &middot; SKEMA PEMBAGIAN DATA &amp; KONDISI PEMILIHANNYA</div>
          <h2>Pembagian <span class="hl-blue">2 Bagian (Train/Test)</span> vs <span class="hl-red">3 Bagian (Train/Val/Test)</span></h2>
        </div>
        <span class="loc-pill">📍 Tahap 2 / 5 (Skema &amp; Rasio)</span>
      </div>

      <div style="display:grid; grid-template-columns:1fr 1.08fr; gap:12px; flex:1; min-height:0; align-items:stretch;">
        <div class="card" style="border-top:4px solid #4285F4; padding:11px 14px; justify-content:space-between; gap:8px;">
          <strong style="font-family:var(--font-title); font-size:13px;">A. Kapan Pakai 2 Bagian vs 3 Bagian?</strong>

          <div class="mini-box" style="background:#F8FAFF; border-color:#C6DAFC; padding:9px 11px;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
              <strong style="color:#1A73E8;">Skema 2 Bagian (Train / Test &middot; mis. 80:20)</strong>
              <span class="pill blue" style="font-size:8.6px;">Baseline / K-Fold</span>
            </div>
            <div class="split-bar">
              <div style="width:80%; background:#4285F4; color:#FFF;">Train 80%</div>
              <div style="width:20%; background:#34A853; color:#FFF;">Test 20%</div>
            </div>
            <div style="font-size:11.2px; margin-top:6px; line-height:1.42; color:#3C4043;">
              <strong>Kondisi Dipakai:</strong> (1) Uji model dasar cepat tanpa penyetelan <em>hyperparameter</em> berulang, atau (2) digabung dengan <strong>K-Fold Cross-Validation</strong> di wilayah Train 80% pada dataset sangat kecil.
            </div>
          </div>

          <div class="mini-box" style="background:#FFF8F7; border-color:#F6AEA9; padding:9px 11px;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
              <strong style="color:#C5221F;">Skema 3 Bagian (Train / Val / Test &middot; Frozen ✓)</strong>
              <span class="pill red" style="font-size:8.6px;">Wajib Deep Learning!</span>
            </div>
            <div class="split-bar">
              <div style="width:70%; background:#4285F4; color:#FFF;">Train ~70%</div>
              <div style="width:15%; background:#FBBC04; color:#202124;">Val 15%</div>
              <div style="width:15%; background:#34A853; color:#FFF;">Test 15%</div>
            </div>
            <div style="font-size:11.2px; margin-top:6px; line-height:1.42; color:#3C4043;">
              <strong>Kondisi Dipakai:</strong> Wajib saat melatih CNN/MobileNetV2 dengan banyak epoch, membandingkan arsitektur, menyetel <em>learning rate</em>, serta menjalankan <code>EarlyStopping</code> &amp; <code>ModelCheckpoint</code>.
            </div>
          </div>

          <div class="callout yellow" style="font-size:11px; padding:7px 10px;">
            <strong>Aturan Emas:</strong> Jika Anda pernah menimbang mana model terbaik dari banyak percobaan, Anda <strong>wajib</strong> punya Validation Set terpisah dari Test Set!
          </div>
        </div>

        <div class="card surface" style="border-top:4px solid #34A853; padding:11px 14px; justify-content:space-between; gap:8px;">
          <strong style="font-family:var(--font-title); font-size:13px;">B. Variasi Rasio Populer &amp; Kondisi Ukuran Data</strong>
          <table class="cmp-table" style="font-size:10.8px;">
            <thead><tr><th>Rasio Split</th><th>Skema</th><th>Kondisi Paling Tepat</th></tr></thead>
            <tbody>
              <tr><td><strong>80 : 20</strong> atau <strong>75 : 25</strong></td><td>2 Bagian</td><td>Eksperimen awal cepat tanpa tuning atau + K-Fold CV.</td></tr>
              <tr><td><strong>70 : 20 : 10</strong></td><td>3 Bagian</td><td>Dataset kecil–menengah (100–5 rb); butuh Val lebih besar untuk seleksi model stabil.</td></tr>
              <tr><td><strong>70 : 15 : 15</strong></td><td>3 Bagian</td><td><strong>Proyek Frozen ({gc['train']}/{gc['val']}/{gc['test']})</strong>: Val &amp; Test cukup (~20 foto/split).</td></tr>
              <tr><td><strong>80 : 10 : 10</strong></td><td>3 Bagian</td><td>Dataset menengah (5 rb–50 rb foto); butuh lebih banyak data latih.</td></tr>
              <tr><td><strong>98 : 1 : 1</strong></td><td>3 Bagian</td><td>Big Data (&ge;1 juta gambar): 1% sudah berarti 10.000 foto uji!</td></tr>
            </tbody>
          </table>

          <div style="display:flex; flex-direction:column; gap:5px; background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:8px 10px;">
            <div style="font-family:var(--font-code); font-size:9.2px; color:#5F6368;">Contoh Perbandingan Proporsi 70:20:10 vs 98:1:1</div>
            <div class="split-bar" style="height:20px; font-size:9px;">
              <div style="width:70%; background:#4285F4; color:#FFF;">Train 70%</div>
              <div style="width:20%; background:#FBBC04; color:#202124;">Val 20%</div>
              <div style="width:10%; background:#34A853; color:#FFF;">10%</div>
            </div>
            <div class="split-bar" style="height:20px; font-size:9px;">
              <div style="width:94%; background:#4285F4; color:#FFF;">Train 98% (Big Data)</div>
              <div style="width:3%; background:#FBBC04; color:#202124;">1</div>
              <div style="width:3%; background:#34A853; color:#FFF;">1</div>
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S14: 5 Metode Splitting Dataset & Tujuannya (2.0m)
    slides.append(f"""
    <section class="slide" data-title="2.2 5 Metode Splitting Dataset & Tujuannya" data-notes="Alokasi waktu: 2.0 menit. Jelaskan 5 metode splitting (Random, Stratified, Group, Time-Based, K-Fold Cross-Validation), cara kerjanya, serta tujuan dan risiko masing-masing.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #2 &middot; METODE PEMBAGIAN DATASET &amp; TUJUANNYA</div>
          <h2>5 Metode <span class="hl-red">Data Splitting</span>: Cara Kerja &amp; Tujuan Masing-Masing</h2>
        </div>
        <span class="loc-pill">📍 Tahap 2 / 5 (Pilih Metode Tepat)</span>
      </div>

      <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:10px;">
        <div class="card" style="border-top:4px solid #5F6368; padding:10px 12px; gap:5px; justify-content:space-between;">
          <span class="pill dark" style="font-size:8.8px;">1. RANDOM SPLIT</span>
          <strong style="font-size:12.8px;">Acak Murni Per File</strong>
          <div style="font-size:11.2px; color:#3C4043; line-height:1.4;">Mengocok seluruh file secara acak (<code>shuffle=True</code>) lalu memotong sesuai persentase.</div>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:10.4px; padding:5px 8px;">
            <strong>Tujuan:</strong> Cepat untuk data 100% independen.<br/><strong style="color:#C5221F;">Bahaya:</strong> Memecah foto beruntun &amp; membuang kelas langka!
          </div>
        </div>

        <div class="card" style="border-top:4px solid #4285F4; background:#F8FAFF; padding:10px 12px; gap:5px; justify-content:space-between;">
          <span class="pill blue" style="font-size:8.8px;">2. STRATIFIED SPLIT</span>
          <strong style="font-size:12.8px;">Jaga Proporsi Tiap Kelas</strong>
          <div style="font-size:11.2px; color:#3C4043; line-height:1.4;">Memaksa rasio kelas (<code>anna..sven</code> &amp; <code>polos/ramai</code>) di Train, Val, dan Test tetap seimbang.</div>
          <div class="mini-box" style="background:#FFF; border-color:#C6DAFC; font-size:10.4px; padding:5px 8px;">
            <strong>Tujuan:</strong> Mencegah kelas minoritas hilang dari Test Set saat dataset tidak seimbang.
          </div>
        </div>

        <div class="card" style="border-top:4px solid #34A853; background:#F5FBF7; padding:10px 12px; gap:5px; justify-content:space-between;">
          <span class="pill green" style="font-size:8.8px;">3. GROUP SPLIT (FROZEN ✓)</span>
          <strong style="font-size:12.8px;">Kunci 1 Grup Utuh ke 1 Split</strong>
          <div style="font-size:11.2px; color:#3C4043; line-height:1.4;">Memastikan semua foto dalam 1 kelompok (<code>sesi_foto</code>, ID pasien, atau user) masuk ke split yang sama.</div>
          <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; font-size:10.4px; padding:5px 8px;">
            <strong>Tujuan:</strong> Menutup kebocoran foto kembar/beruntun antara Train dan Test!
          </div>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; flex:1; min-height:0; align-items:stretch;">
        <div class="card surface" style="border-top:4px solid #FBBC04; padding:10px 13px; justify-content:space-between; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13px; color:#B06000;">4. Time-Based Split (Urutan Waktu)</strong>
            <span class="pill yellow" style="font-size:8.8px;">Data Kronologis / CCTV</span>
          </div>
          <div style="font-size:11.4px; line-height:1.42; color:#3C4043;">
            Data lampau masuk Train, periode menengah masuk Val, data terbaru masuk Test — <strong>tidak boleh diacak mundur</strong>.
          </div>
          <div class="split-bar" style="height:22px; font-size:9.2px;">
            <div style="width:62%; background:#4285F4; color:#FFF;">Bln 1–8: Train</div>
            <div style="width:18%; background:#FBBC04; color:#202124;">Bln 9: Val</div>
            <div style="width:20%; background:#34A853; color:#FFF;">Bln 10–12: Test</div>
          </div>
          <div class="callout yellow" style="font-size:10.8px; padding:6px 9px;">
            <strong>Tujuan:</strong> Mencegah model mengintip masa depan pada data transaksi, cuaca, atau rekaman kamera berurutan waktu.
          </div>
        </div>

        <div class="card" style="border-top:4px solid #4285F4; padding:10px 13px; justify-content:space-between; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13px; color:#1A73E8;">5. K-Fold / StratifiedGroupKFold (CV)</strong>
            <span class="pill blue" style="font-size:8.8px;">Dataset Kecil (&lt;500)</span>
          </div>
          <div style="font-size:11.4px; line-height:1.42; color:#3C4043;">
            Data dibagi jadi <em>K</em> lipatan (mis. 5 fold); tiap putaran 1 fold bergiliran menjadi Validation Set lalu skornya dirata-ratakan.
          </div>
          <div style="display:grid; grid-template-columns:repeat(5, 1fr); gap:4px; font-family:var(--font-code); font-size:9px; font-weight:700; text-align:center;">
            <div style="background:#FBBC04; color:#202124; border-radius:6px; padding:4px;">F1 (Val)</div>
            <div style="background:#E8F0FE; color:#1A73E8; border-radius:6px; padding:4px;">F2 Train</div>
            <div style="background:#E8F0FE; color:#1A73E8; border-radius:6px; padding:4px;">F3 Train</div>
            <div style="background:#E8F0FE; color:#1A73E8; border-radius:6px; padding:4px;">F4 Train</div>
            <div style="background:#E8F0FE; color:#1A73E8; border-radius:6px; padding:4px;">F5 Train</div>
          </div>
          <div class="callout green" style="font-size:10.8px; padding:6px 9px;">
            <strong>Pilihan Frozen v1:</strong> Menggabungkan <strong>Stratified + Group Split</strong> (<code>StratifiedGroupKFold</code>) agar seimbang 5 karakter &amp; 0 bocor sesi!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S15: Role of Train / Val / Test + Animated SVG Group Split Flow (1.5m)
    slides.append(f"""
    <section class="slide" data-title="2.3 Peran Train, Validation & Test Set" data-notes="Alokasi waktu: 1.5 menit. Jelaskan fungsi masing-masing bagian (Train Set untuk update bobot, Validation Set untuk pemantauan & penyetelan model, Test Set untuk evaluasi akhir 1x) serta alasan Data Splitting berada di Tahap #2.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #2 &middot; PERAN SETIAP SPLIT &amp; ALASAN POSISI DI TAHAP #2</div>
          <h2>Fungsi <span class="hl-blue">Train</span>, <span class="hl-yellow">Validation</span> &amp; <span class="hl-green">Test Set</span></h2>
        </div>
        <span class="loc-pill">📍 Tahap 2 / 5 (Data Splitting)</span>
      </div>

      <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:10px;">
        <div class="card" style="border-top:4px solid #4285F4; background:#F8FAFF; padding:10px 12px; gap:5px;">
          <span class="pill blue" style="width:fit-content; font-size:9px;">TRAIN SET (~72% &middot; {gc['train']} FOTO)</span>
          <div class="card-title" style="font-size:13.6px;">1. Data Latih Model</div>
          <p class="card-text" style="font-size:11.2px; margin:0;">Satu-satunya wilayah untuk memperbarui bobot (<em>backpropagation</em>), menghitung statistik Normalization (<code>mean/std</code>), &amp; Data Augmentation.</p>
        </div>
        <div class="card" style="border-top:4px solid #FBBC04; background:#FFFDF5; padding:10px 12px; gap:5px;">
          <span class="pill yellow" style="width:fit-content; font-size:9px;">VALIDATION SET (~14% &middot; {gc['val']} FOTO)</span>
          <div class="card-title" style="font-size:13.6px;">2. Pemantauan &amp; Penyetelan Model</div>
          <p class="card-text" style="font-size:11.2px; margin:0;">Dipakai di akhir tiap epoch untuk memantau <em>overfitting</em> dan memilih <em>hyperparameter</em> terbaik tanpa menyentuh bobot langsung.</p>
        </div>
        <div class="card" style="border-top:4px solid #34A853; background:#F5FBF7; padding:10px 12px; gap:5px;">
          <span class="pill green" style="width:fit-content; font-size:9px;">TEST SET (~14% &middot; {gc['test']} FOTO)</span>
          <div class="card-title" style="font-size:13.6px;">3. Evaluasi Akhir (1&times; Saja)</div>
          <p class="card-text" style="font-size:11.2px; margin:0;">Disimpan terpisah hingga seluruh eksperimen selesai; hanya dibuka <strong>1 kali di paling akhir</strong> untuk mengukur akurasi murni &amp; Grad-CAM.</p>
        </div>
      </div>

      <div class="card surface" style="padding:10px 14px; flex:1; min-height:0; justify-content:space-between; gap:6px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <strong style="font-family:var(--font-title); font-size:12.4px;">Alur Mengunci Grup di Frozen: 1 Kotak Sesi Masuk Utuh ke 1 Split</strong>
          <span class="pill red" style="font-size:9.2px;">Wajib Selesai Sebelum Processing (#4) &amp; Augmentation (#5)!</span>
        </div>
        <svg viewBox="0 0 820 150" style="width:100%; flex:1; min-height:0; display:block;">
          <rect x="8" y="8" width="110" height="38" rx="7" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
          <text x="63" y="31" text-anchor="middle" font-family="Roboto Mono" font-size="9.4" font-weight="700" fill="#1A73E8">Sesi Train Utuh</text>
          <rect x="8" y="56" width="110" height="38" rx="7" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>
          <text x="63" y="79" text-anchor="middle" font-family="Roboto Mono" font-size="9.4" font-weight="700" fill="#B06000">1 Sesi Val</text>
          <rect x="8" y="104" width="110" height="38" rx="7" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
          <text x="63" y="127" text-anchor="middle" font-family="Roboto Mono" font-size="9.4" font-weight="700" fill="#137333">1 Sesi Test</text>

          <line x1="122" y1="27" x2="310" y2="27" stroke="#4285F4" stroke-width="2.4" class="p3b-flow"/>
          <line x1="122" y1="75" x2="310" y2="75" stroke="#FBBC04" stroke-width="2.4" class="p3b-flow"/>
          <line x1="122" y1="123" x2="310" y2="123" stroke="#34A853" stroke-width="2.4" class="p3b-flow"/>

          <rect x="160" y="48" width="118" height="54" rx="9" fill="#202124"/>
          <text x="219" y="72" text-anchor="middle" font-family="Poppins" font-size="10" font-weight="700" fill="#FDD663">Group Split</text>
          <text x="219" y="88" text-anchor="middle" font-family="Roboto Mono" font-size="8.6" fill="#E8EAED">per sesi_foto</text>

          <rect x="314" y="8" width="222" height="38" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.8"/>
          <text x="425" y="31" text-anchor="middle" font-family="Poppins" font-size="10.2" font-weight="700" fill="#1A73E8">TRAIN ({sum(1 for x in sp['sessions_detail'] if x['split_group']=='train')} Sesi Utuh = {gc['train']} foto)</text>
          <rect x="314" y="56" width="222" height="38" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.8"/>
          <text x="425" y="79" text-anchor="middle" font-family="Poppins" font-size="10.2" font-weight="700" fill="#B06000">VAL ({sum(1 for x in sp['sessions_detail'] if x['split_group']=='val')} Sesi Utuh = {gc['val']} foto)</text>
          <rect x="314" y="104" width="222" height="38" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.8"/>
          <text x="425" y="127" text-anchor="middle" font-family="Poppins" font-size="10.2" font-weight="700" fill="#137333">TEST ({sum(1 for x in sp['sessions_detail'] if x['split_group']=='test')} Sesi Utuh = {gc['test']} foto)</text>

          <rect x="552" y="8" width="260" height="134" rx="10" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.4"/>
          <text x="682" y="32" text-anchor="middle" font-family="Poppins" font-size="10.4" font-weight="700" fill="#C5221F">Mengapa di Tahap #2?</text>
          <text x="682" y="58" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">✓ 0 foto beruntun yang terpecah</text>
          <text x="682" y="80" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">✓ Normalization (#4) hanya dari Train</text>
          <text x="682" y="102" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">✓ Augmentation (#5) hanya di Train</text>
          <text x="682" y="126" text-anchor="middle" font-family="Roboto Mono" font-size="9.4" font-weight="700" fill="#137333">shared_sessions == 0 ✓</text>
        </svg>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S16: SIMULATOR #2 — 60fps <canvas> Packet Flow Group Split vs Naive Random (2.5m)
    slides.append(f"""
    <section class="slide" id="sim-split-slide" data-title="2.4 Simulator #2 — Aliran Split 60fps: Naive vs Group Split" data-notes="Alokasi waktu: 2.5 menit. Simulator #2 dengan <canvas> animasi aliran foto 60fps dari {sp['total_sessions']} sesi Frozen menuju ember Train/Val/Test. Bandingkan kebocoran merah pada Naive Random vs kebersihan Group Split + slider jumlah sesi Test.">
      <div class="hdr-row" style="margin-bottom:4px;">
        <div>
          <div class="kicker">TAHAP #2 &middot; SIMULATOR INTERAKTIF CANVAS DATA SPLITTING</div>
          <h2>Simulator #2: <span class="hl-red">Naive Random</span> vs <span class="hl-green">Stratified Group Split</span></h2>
        </div>
        <span class="pill green" id="sp-leak-pill">0 / {sp['total_sessions']} Sesi Bocor ✓</span>
      </div>

      <div class="sim-bar pdf-keep-ui" id="sim-split-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:4px 8px; gap:6px;">
        <div style="display:flex; gap:4px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="sp-play-btn" onclick="playSplitSim()">&#9654; Play Aliran</button>
          <button type="button" class="btn-ui outline" onclick="stepSplitSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Sesi</button>
          <button type="button" class="btn-ui outline" onclick="resetSplitSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="sp-mode-bar">
          <button type="button" class="btn-ui outline" data-spmode="naive" onclick="setSplitMode('naive')">1. Naive Random (Bocor!)</button>
          <button type="button" class="btn-ui" data-spmode="group" onclick="setSplitMode('group')">2. Group Split per Sesi ✓</button>
        </div>
        <div style="display:flex; align-items:center; gap:5px; background:#FFF; border:1px solid #DADCE0; border-radius:999px; padding:2px 9px;">
          <strong style="font-size:9.4px; color:#137333;">Sesi Uji (Test):</strong>
          <input id="sp-test-sl" type="range" min="1" max="2" step="1" value="1" oninput="onSplitSlider()" style="width:46px; accent-color:#34A853;"/>
          <span id="sp-test-val" style="font-family:var(--font-code); font-size:9.4px; font-weight:700;">1 sesi</span>
        </div>
      </div>

      <div class="card" style="flex:1; min-height:0; justify-content:space-between; padding:10px 13px; gap:7px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <strong style="font-family:var(--font-title); font-size:12.4px;" id="sp-canvas-ttl">Aliran Paket {sp['total_sessions']} Sesi Pemotretan Frozen ({n_tot} Foto &rarr; 3 Split)</strong>
          <span style="font-family:var(--font-code); font-size:9.8px; font-weight:700;" id="sp-score-lbl">Skor Test Jujur (Tidak Menghafal Latar) ✓</span>
        </div>

        <canvas id="sp-flow-canvas" width="960" height="256" style="width:100%; flex:1; min-height:220px; border-radius:10px; border:1.5px solid #DADCE0; background:#FAFBFD;"></canvas>

        <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:8px;" id="sp-sync-cards">
          <div class="mini-box sync-card sync-on sync-blue" data-spsync="0" style="border-top:3.5px solid #4285F4; padding:7px 10px;">
            <strong style="font-size:11.2px; color:#1A73E8;">1. Unit Pemisah = Sesi Foto</strong>
            <div style="font-size:10.4px; margin-top:2px;" id="sp-sc1">{sp['total_sessions']} sesi tetap utuh &mdash; tidak ada foto burst yang dipecah paksa!</div>
          </div>
          <div class="mini-box sync-card" data-spsync="1" style="border-top:3.5px solid #EA4335; padding:7px 10px;">
            <strong style="font-size:11.2px; color:#C5221F;">2. Cek Kebocoran Sesi</strong>
            <div style="font-size:10.4px; margin-top:2px;" id="sp-sc2">0 kabel bocor antara Train &amp; Test ✓</div>
          </div>
          <div class="mini-box sync-card" data-spsync="2" style="border-top:3.5px solid #34A853; padding:7px 10px;">
            <strong style="font-size:11.2px; color:#137333;">3. Akurasi Evaluasi Objektif</strong>
            <div style="font-size:10.4px; margin-top:2px;" id="sp-sc3">Test Set benar-benar mengukur kemampuan di latar baru!</div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    split_prev_rows = "".join(
        f"<tr><td><code>{r['file']}</code></td><td>{r['kelas']}</td><td><code>{r['sesi_foto'][:10]}</code></td><td><strong>{r['split']}</strong></td></tr>"
        for r in d.get("split_log_preview", [])[:5]
    )

    # S17: Real Split Evidence + split_log.csv preview rows (2.0m)
    slides.append(f"""
    <section class="slide" data-title="2.5 Bukti Nyata Group Split & split_log.csv" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan grafik perbandingan Naive Split vs Group Split (0 sesi bocor) serta contoh baris nyata split_log.csv agar pembagian data bisa diulang persis.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #2 &middot; BUKTI EKSPERIMEN &amp; CATATAN SPLIT</div>
          <h2>Hasil Pembagian Nyata Frozen &amp; Catatan Pengunci (<code>split_log.csv</code>)</h2>
        </div>
        <span class="loc-pill">📍 Bukti Eksperimen</span>
      </div>
      <div style="display:grid; grid-template-columns:1.22fr 0.78fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="padding:8px; justify-content:center; align-items:center;">
          <img src="assets/P03/02_splitting_group_vs_naive.png" alt="Naive vs Group Split Frozen" style="width:100%; height:100%; max-height:425px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; gap:6px; padding:11px 13px;">
          <div class="card-top-bar bar-red"></div>
          <strong style="font-family:var(--font-title); font-size:12.8px;">Susunan Folder &amp; Cuplikan Nyata <code>split_log.csv</code></strong>
          <div class="det-code" style="font-size:9.3px; padding:6px 9px;">split/
├── train/&lt;kelas&gt;/ ({gc['train']} foto)  ├── val/&lt;kelas&gt;/ ({gc['val']} foto)
└── test/&lt;kelas&gt;/  ({gc['test']} foto)   + split_log.csv (SEED=42)</div>
          <table class="cmp-table" style="font-size:9.4px;">
            <thead><tr><th>file</th><th>kelas</th><th>sesi_foto</th><th>split</th></tr></thead>
            <tbody>{split_prev_rows}</tbody>
          </table>
          <table class="cmp-table" style="font-size:9.4px;">
            <thead><tr><th>Split</th><th>Total</th><th>Polos</th><th>Ramai</th></tr></thead>
            <tbody>
              <tr><td><strong>Train</strong></td><td>{sd['train']['total']}</td><td>{sd['train']['polos']}</td><td>{sd['train']['ramai']}</td></tr>
              <tr><td><strong>Val</strong></td><td>{sd['val']['total']}</td><td>{sd['val']['polos']}</td><td>{sd['val']['ramai']}</td></tr>
              <tr><td><strong>Test</strong></td><td>{sd['test']['total']}</td><td>{sd['test']['polos']}</td><td>{sd['test']['ramai']}</td></tr>
            </tbody>
          </table>
          <div class="callout green" style="font-size:10.8px; padding:6px 9px;">
            <strong>Verifikasi Nyata:</strong> <code>shared_sessions = {sp['group_shared_sessions']}</code> &middot; <code>shared_hashes = {sp['shared_hashes']}</code> &middot; Reproducible!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S18: QA #3 (1.0m)
    slides.append(
        make_qa_slide(
            qa_id="qa3",
            qa_num=3,
            kicker="TAHAP #2 &middot; TANYA-JAWAB #3",
            title_html='Disiplin Menjaga <span class="hl-green">Test Set</span> Tetap Jujur',
            question_html="Peserta sudah memiliki hasil akurasi <code>Test Set</code> 76%, lalu merasa belum puas dan mengutak-atik learning rate serta augmentasi <strong>berulang kali melihat skor Test Set</strong> sampai naik ke 91%. Apa akibatnya?",
            choices=[
                "A. Tidak ada masalah, akurasi 91% artinya model pasti 91% di kamera baru.",
                "B. Terjadi Test-Set Overfitting: secara tidak langsung kita menyetel model demi menghafal soal Test Set.",
                "C. TensorFlow akan melempar SyntaxError pada epoch berikutnya.",
            ],
            answer_html="<strong>Benar: B!</strong> Penyetelan model berulang harus dilakukan memakai <strong>Validation Set</strong>. Begitu kita menyetel model berdasarkan skor Test Set, Test Set berubah menjadi Validation Set ke-2 dan kehilangan netralitasnya sebagai alat ukur akhir.",
            vis_q_html=_qa_vis_box(
                "yellow", "PERILAKU BERISIKO: PENYETELAN KE TEST SET",
                """<div class="qa-photo-tile" style="border-color:#FBBC04; background:#FFFDF5; align-items:stretch; justify-content:center; padding:12px;">
                  <div style="font-family:var(--font-code); font-size:10.5px; line-height:1.75; text-align:left;">
                    <div>1. Coba LR=1e-3 &rarr; Cek <strong>Test Set: 76%</strong></div>
                    <div>2. Tambah Aug &rarr; Cek <strong>Test Set: 84%</strong></div>
                    <div style="color:#C5221F; font-weight:700;">3. Ubah Epoch &rarr; Cek Test Set: 91%!</div>
                  </div>
                </div>
                <div class="qa-photo-tile" style="border-color:#EA4335;">
                  <img src="assets/P03/thumb_elsa_ramai.jpg" alt="Test Set"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#C5221F; font-weight:700;">Test Disentuh Berkali-kali!</span>
                </div>""",
                "#FEF7E0", "#FBBC04",
                "<strong>Pertanyaan:</strong> Jika pilihan arsitektur terus diarahkan agar angka Test naik, masih netralkah skor 91% tersebut?",
            ),
            vis_a_html=_qa_vis_box(
                "green", "DISIPLIN ILMIAH: TUNING DI VAL &middot; UJI 1&times; DI TEST ✓",
                """<div class="qa-photo-tile" style="border-color:#4285F4; background:#F8FAFF; justify-content:center; padding:10px;">
                  <span class="pill blue" style="margin:0 auto; font-size:9px;">LOOP EKSPERIMEN</span>
                  <div style="font-family:var(--font-title); font-weight:700; color:#1A73E8; font-size:13px;">Pakai VALIDATION SET</div>
                  <div style="font-size:10.5px; color:#3C4043;">Bebas ubah LR, Dropout, &amp; Augmentasi berkali-kali</div>
                </div>
                <div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7; justify-content:center; padding:10px;">
                  <span class="pill green" style="margin:0 auto; font-size:9px;">EVALUASI FINAL (1&times;)</span>
                  <div style="font-family:var(--font-title); font-weight:700; color:#137333; font-size:13px;">Buka TEST SET 1 Kali</div>
                  <div style="font-size:10.5px; color:#3C4043;">Hanya dipakai di laporan akhir &amp; Grad-CAM!</div>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Pencegahan Overfitting ke Test:</strong> Pisahkan peran <strong>Validation</strong> (penyetelan) dan <strong>Test</strong> (pengukuran murni akhir).",
            ),
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Tegaskan aturan metodologi evaluasi sekali pada Test Set.",
            bar_color="green",
            correct_choice="B",
            data_title="Tanya-Jawab #3 — Test Set Dipakai Sekali",
        )
    )

    # =========================================================================
    # BAB 3: TAHAP #3 — DATA ANNOTATION (S19–S23 · 8.5 menit)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-green",
            kicker="TAHAP 3 DARI 5 &middot; DATA ANNOTATION",
            title="Data Annotation:<br/>Cara Anotasi, Kriteria &amp; Konsistensi Label",
            description="Bagaimana menganotasi gambar untuk Klasifikasi, Object Detection, maupun Segmentasi, aturan kriteria ketat tiap tugas, dan validasi ejaan.",
            chips=[
                ("1", "Klasifikasi", "Folder kelas + metadata.csv (Frozen)"),
                ("2", "Bounding Box", "Kotak rapat [x,y,w,h] + aturan IoU"),
                ("3", "Polygon Mask", "Kontur piksel tanpa kena jari/latar"),
                ("4", "Audit QA Label", "Huruf kecil baku &amp; patokan polos/ramai"),
            ],
            footer_label=FOOTER,
            data_title="Bab 3 — Tahap #3 Data Annotation",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 3 (Tahap #3 Data Annotation).",
        )
    )

    # S20: How to Annotate & Criteria for Each Task (2.5m)
    slides.append(f"""
    <section class="slide" data-title="3.1 Cara Menganotasi & Kriteria Tiap Tugas Visual" data-notes="Alokasi waktu: 2.5 menit. Jelaskan cara menganotasi dan kriteria teknis untuk Classification (Proyek Frozen), Object Detection (Tight BBox), dan Segmentation Mask.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #3 &middot; CARA ANOTASI GAMBAR &amp; KRITERIA MASING-MASING TUGAS</div>
          <h2>Cara Menganotasi <span class="hl-blue">Klasifikasi</span>, <span class="hl-yellow">Bounding Box</span> &amp; <span class="hl-green">Mask</span> + Kriterianya</h2>
        </div>
        <span class="loc-pill">📍 Tahap 3 / 5 (Data Annotation)</span>
      </div>
      <div style="display:grid; grid-template-columns:1.2fr 0.8fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="padding:8px; justify-content:center; align-items:center;">
          <img src="assets/P03/03_annotation_types_frozen.png" alt="3 Jenis Anotasi Frozen" style="width:100%; height:100%; max-height:425px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; gap:7px; padding:11px 13px;">
          <div class="card-top-bar bar-green"></div>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:8px 10px;">
            <strong style="color:#1A73E8;">1. Image Classification (Proyek Frozen)</strong>
            <div style="font-size:11px; margin-top:2px; line-height:1.42;">
              <strong>Cara:</strong> Masukkan foto ke folder kelas &amp; isi <code>metadata.csv</code>.<br/>
              <strong>Kriteria:</strong> 1 figur dominan terlihat jelas; catat atribut <code>kondisi</code> (<code>polos</code> vs <code>ramai</code>) secara konsisten.
            </div>
          </div>
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:8px 10px;">
            <strong style="color:#B06000;">2. Object Detection (<code>Bounding Box</code>)</strong>
            <div style="font-size:11px; margin-top:2px; line-height:1.42;">
              <strong>Cara:</strong> Gambar kotak <code>[x, y, w, h]</code> dari puncak objek hingga alas.<br/>
              <strong>Kriteria:</strong> Kotak wajib <strong>rapat (tight)</strong> tanpa ruang latar berlebih; objek terpotong/terhalang tetap diberi kotak + flag <code>truncated/occluded</code>.
            </div>
          </div>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:8px 10px;">
            <strong style="color:#137333;">3. Segmentation (<code>Pixel Mask</code>)</strong>
            <div style="font-size:11px; margin-top:2px; line-height:1.42;">
              <strong>Cara:</strong> Klik poligon rapat sepanjang siluet objek.<br/>
              <strong>Kriteria:</strong> Telusuri batas rambut, gaun &amp; alas berdiri tanpa mencaplok jari tangan pemegang atau bayangan!
            </div>
          </div>
          <div class="callout blue" style="font-size:10.8px; padding:6px 9px;">
            <strong>Kesepakatan Anotator:</strong> Jika 2 orang menganotasi foto sama, target kemiripan kotak (<em>IoU</em>) minimal <code>&ge; 0.7</code>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S21: SIMULATOR #3 — Latihan Pemberian Label (.ds-chip 5 karakter + .sync-card) (2.5m)
    slides.append(f"""
    <section class="slide" id="sim-ann-slide" data-title="3.2 Simulator #3 — Cek Format Label & Deteksi Typo" data-notes="Alokasi waktu: 2.5 menit. Simulator #3: pilih salah satu dari 5 karakter Frozen via .ds-chip, ubah format label (Folder, CSV, Bounding Box, Salah Ketik), dan perhatikan hasil pengecekannya.">
      <div class="hdr-row" style="margin-bottom:4px;">
        <div>
          <div class="kicker">TAHAP #3 &middot; SIMULATOR DATA ANNOTATION (PEMBERIAN LABEL)</div>
          <h2>Simulator #3: <span class="hl-green">Format Label</span> &amp; <span class="hl-red">Deteksi Salah Ketik</span></h2>
        </div>
        <span class="pill green" id="ann-status-pill">5 Kelas Baku ✓</span>
      </div>

      <div class="sim-bar pdf-keep-ui" id="sim-ann-bar" style="margin-bottom:5px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:4px 8px; gap:5px;">
        <div style="display:flex; gap:4px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="ann-play-btn" onclick="playAnnSim()">&#9654; Putar Mode</button>
          <button type="button" class="btn-ui outline" onclick="stepAnnSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Mode</button>
          <button type="button" class="btn-ui outline" onclick="resetAnnSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="ann-mode-bar">
          <button type="button" class="btn-ui" data-annm="folder" onclick="setAnnMode('folder')">1. Folder per Kelas</button>
          <button type="button" class="btn-ui outline" data-annm="csv" onclick="setAnnMode('csv')">2. Tabel metadata.csv</button>
          <button type="button" class="btn-ui outline" data-annm="bbox" onclick="setAnnMode('bbox')">3. Bounding Box &amp; Mask</button>
          <button type="button" class="btn-ui outline" data-annm="noise" onclick="setAnnMode('noise')">4. Uji Salah Ketik ❌</button>
        </div>
      </div>

      {_ds_chip_row("ann", cc, "setAnnChar")}

      <div style="display:grid; grid-template-columns:0.86fr 1.14fr; gap:11px; flex:1; min-height:0; margin-top:6px;">
        <div class="card" style="justify-content:space-between; padding:10px 13px; align-items:center;">
          <div style="display:flex; justify-content:space-between; width:100%; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.2px;" id="ann-vis-ttl">Pratinjau Label (Elsa)</strong>
            <span class="pill blue" id="ann-task-pill" style="font-size:9px;">Classification</span>
          </div>
          <div style="position:relative; width:215px; flex:1; min-height:220px; margin:0 auto; border-radius:10px; overflow:hidden; border:2px solid #34A853; background:#F8F9FA;" id="ann-photo-box">
            <img id="ann-main-img" src="assets/P03/thumb_elsa.jpg" alt="Anotasi Karakter" style="width:100%; height:100%; object-fit:cover;"/>
            <div id="ann-overlay-el" style="position:absolute; inset:0; pointer-events:none;"></div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.3px; width:100%; text-align:center; background:#F1F3F4; padding:5px 7px; border-radius:7px;" id="ann-tag-foot"></div>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:10px 13px; gap:7px;">
          <strong style="font-family:var(--font-title); font-size:12.4px;">Bentuk Data &amp; Pemeriksaan Otomatis</strong>
          <div id="ann-code-preview" class="det-code"></div>
          <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:7px;" id="ann-sync-cards">
            <div class="mini-box sync-card sync-on sync-blue" data-annsync="0" style="padding:7px 8px; font-size:10.4px;">
              <strong style="color:#1A73E8;">1. Folder per Kelas</strong><br/>Nama sub-folder otomatis dibaca sebagai label.
            </div>
            <div class="mini-box sync-card" data-annsync="1" style="padding:7px 8px; font-size:10.4px;">
              <strong style="color:#137333;">2. Tabel CSV</strong><br/>Mencatat latar <code>polos/ramai</code> &amp; <code>sesi</code>.
            </div>
            <div class="mini-box sync-card" data-annsync="2" style="padding:7px 8px; font-size:10.4px;">
              <strong style="color:#C5221F;">3. Cek Ejaan Baku</strong><br/>Cegah kelas ganda akibat huruf besar/typo!
            </div>
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#DADCE0; font-size:10.5px; padding:6px 10px;">
            <strong>Daftar Baku Kanonik:</strong> <code>CLASS_NAMES = ["anna", "christoph", "elsa", "olaf", "sven"]</code> &middot; Wajib 100% huruf kecil &amp; tanpa spasi ekstra.
          </div>
          <div id="ann-audit-callout" class="callout green" style="font-size:11.2px; padding:7px 10px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S22: Visual Criteria Guide (Tight BBox vs Loose + Polos vs Ramai) & 4 Rules (2.0m)
    slides.append(f"""
    <section class="slide" data-title="3.3 Kriteria Kualitas Anotasi & Standar Polos vs Ramai" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan gambar nyata kriteria anotasi (kotak rapat vs longgar serta contoh latar ramai) disertai 4 aturan wajib menjaga kualitas label.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #3 &middot; KRITERIA KUALITAS &amp; ATURAN LABEL</div>
          <h2>Kriteria Anotasi Presisi &amp; <span class="hl-green">4 Aturan Bebas Typo</span></h2>
        </div>
        <span class="loc-pill">📍 Tahap 3 / 5 (Kriteria &amp; QA Label)</span>
      </div>

      <div class="card" style="padding:8px 12px; align-items:center; justify-content:center; flex:1.35; min-height:0;">
        <img src="assets/P03/03b_annotation_criteria.png" alt="Kriteria Anotasi Frozen Tight BBox vs Loose dan Ramai" style="width:100%; height:100%; max-height:282px; object-fit:contain; border-radius:8px;"/>
      </div>

      <div style="display:grid; grid-template-columns:repeat(4, minmax(0,1fr)); gap:9px; flex:0.7; min-height:0; align-items:stretch;">
        <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:10px 11px; display:flex; flex-direction:column; justify-content:flex-start; gap:6px;">
          <strong style="color:#137333; font-size:11.6px;">1. Huruf Kecil Baku</strong>
          <div style="font-size:10.8px; line-height:1.42;">Samakan semua nama kelas menjadi <code>anna..sven</code>. Tolak otomatis <code>"Elsa"</code> atau spasi sisa (<code>"elsa "</code>).</div>
        </div>
        <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:10px 11px; display:flex; flex-direction:column; justify-content:flex-start; gap:6px;">
          <strong style="color:#1A73E8; font-size:11.6px;">2. Batas Polos vs Ramai</strong>
          <div style="font-size:10.8px; line-height:1.42;">Foto dinding bersih + tangan pemegang = <code>polos</code>; jika ada benda/figur lain di latar = wajib <code>ramai</code>.</div>
        </div>
        <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:10px 11px; display:flex; flex-direction:column; justify-content:flex-start; gap:6px;">
          <strong style="color:#B06000; font-size:11.6px;">3. Sinkron Folder &amp; CSV</strong>
          <div style="font-size:10.8px; line-height:1.42;">Setiap foto dalam <code>split/train/elsa/</code> wajib punya baris identik di <code>metadata.csv</code>.</div>
        </div>
        <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; padding:10px 11px; display:flex; flex-direction:column; justify-content:flex-start; gap:6px;">
          <strong style="color:#C5221F; font-size:11.6px;">4. Dampak Salah Label</strong>
          <div style="font-size:10.8px; line-height:1.42;">Pada {n_tot} foto (~{n_tot // 5}/kelas), salah label 3 foto merusak &gt;10% sinyal belajar kelas tersebut!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S23: QA #4 (1.0m)
    slides.append(
        make_qa_slide(
            qa_id="qa4",
            qa_num=4,
            kicker="TAHAP #3 &middot; TANYA-JAWAB #4",
            title_html='Kesalahan Klasik pada <span class="hl-green">Folder per Kelas</span>',
            question_html="Saat menyusun folder <code>split/train/</code>, pembuat dataset tidak sengaja membuat sub-folder bernama <code>Elsa/</code> (huruf E besar) di samping <code>elsa/</code> (huruf kecil) sehingga ada 6 folder. Apa akibatnya saat Keras memuatnya dengan <code>image_dataset_from_directory()</code>?",
            choices=[
                "A. Keras otomatis menggabungkan 'Elsa/' dan 'elsa/' jadi satu kelas.",
                "B. Keras mengira ada 6 kelas berbeda (daftar label & hasil keluaran berubah jadi 6) dan memicu error!",
                "C. Semua foto di dalam folder 'Elsa/' otomatis berubah jadi hitam-putih.",
            ],
            answer_html="<strong>Benar: B!</strong> Di sistem Linux/Colab, huruf besar dan kecil dianggap berbeda (<em>case-sensitive</em>), sehingga setiap nama sub-folder unik dibaca sebagai <strong>kelas terpisah</strong>! Pemeriksaan ejaan huruf kecil di Tahap #3 mencegah kesalahan tersembunyi ini.",
            vis_q_html=_qa_vis_box(
                "yellow", "STRUKTUR FOLDER DI GOOGLE COLAB (LINUX)",
                """<div class="qa-photo-tile" style="border-color:#EA4335; background:#FAFBFD; align-items:stretch; justify-content:center; padding:12px;">
                  <div style="font-family:var(--font-code); font-size:11px; line-height:1.75; text-align:left;">
                    <div>split/train/</div>
                    <div>&nbsp;&nbsp;├── anna/</div>
                    <div style="color:#C5221F; font-weight:700;">&nbsp;&nbsp;├── Elsa/ &larr; Huruf E besar!</div>
                    <div style="color:#1A73E8; font-weight:700;">&nbsp;&nbsp;├── elsa/</div>
                    <div>&nbsp;&nbsp;└── christoph/ olaf/ sven/</div>
                  </div>
                </div>
                <div class="qa-photo-tile" style="border-color:#DADCE0;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="Elsa Folder"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#5F6368;">Foto di Elsa/ &amp; elsa/</span>
                </div>""",
                "#FEF7E0", "#FBBC04",
                "<strong>Tebak:</strong> Apakah Linux &amp; Keras menganggap nama folder <code>Elsa/</code> dan <code>elsa/</code> sama atau berbeda?",
            ),
            vis_a_html=_qa_vis_box(
                "green", "CASE-SENSITIVE: 6 FOLDER = 6 OUTPUT KELAS (CRASH!) ✓",
                """<div class="qa-photo-tile" style="border-color:#EA4335; background:#FFF8F7; justify-content:center; padding:10px;">
                  <span class="pill red" style="margin:0 auto; font-size:9px;">SAAT MEMUAT DATA</span>
                  <div style="font-family:var(--font-code); font-size:10.5px; color:#C5221F; font-weight:700;">Terbaca 6 Kelas!</div>
                  <div style="font-size:10.5px; color:#3C4043;">Layer akhir <code>Dense(5)</code> bentrok dengan 6 label &rarr; Error!</div>
                </div>
                <div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7; justify-content:center; padding:10px;">
                  <span class="pill green" style="margin:0 auto; font-size:9px;">SOLUSI WAJIB</span>
                  <div style="font-family:var(--font-code); font-size:10.2px; color:#137333; font-weight:700;">.str.strip().str.lower()</div>
                  <div style="font-size:10.5px; color:#3C4043;">Kunci <code>assert set(folders)==set(CLASS_NAMES)</code></div>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Standar Proyek:</strong> Semua folder &amp; nilai <code>kelas</code> di CSV wajib 100% huruf kecil tanpa spasi.",
            ),
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Kasus nyata yang sangat sering menimpa pemula di Linux/Google Colab.",
            bar_color="green",
            correct_choice="B",
            data_title="Tanya-Jawab #4 — Typo Nama Folder & Label",
        )
    )

    # =========================================================================
    # BAB 4: TAHAP #4 — DATA PROCESSING (S24–S31 · 12.5 menit · ONE-BY-ONE!)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="TAHAP 4 DARI 5 &middot; DATA PROCESSING",
            title="Data Processing:<br/>Olah Piksel Satu per Satu Tanpa Bocor",
            description="Mengubah foto mentah menjadi tensor seragam siap hitung (224x224, skala simetris [-1,+1]) dengan statistik khusus Train Set.",
            chips=[
                ("1", "EXIF &amp; RGB", "Luruskan orientasi &amp; kunci 3 kanal"),
                ("2", "Resize &amp; Rasio", "Stretch vs Crop vs Letterbox"),
                ("3", "Rescaling/Norm", "[0..1], [-1..+1], Z-Score Train-only"),
                ("4", "tf.data Batch", "Tensor 4D + .cache().prefetch()"),
            ],
            footer_label=FOOTER,
            data_title="Bab 4 — Tahap #4 Data Processing",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 4 (Tahap #4 Data Processing).",
        )
    )

    # S25: Alur Besar Data Processing & Mengapa Setelah Split (1.5m)
    slides.append(f"""
    <section class="slide" data-title="4.0 Alur Besar Data Processing & Posisi Pasca-Split" data-notes="Alokasi waktu: 1.5 menit. Perlihatkan 4 langkah berurutan Data Processing dan alasan mengapa statistik normalisasi hanya boleh dihitung setelah Splitting.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #4 &middot; ALUR UTAMA DATA PROCESSING (PASCA-SPLIT)</div>
          <h2>Dari File <code>.jpg</code> Kamera ke <span class="hl-blue">Tensor Siap Hitung</span> (4 Langkah Berurutan)</h2>
        </div>
        <span class="loc-pill">📍 Tahap 4 / 5 (Overview)</span>
      </div>

      <div style="display:grid; grid-template-columns:repeat(4, minmax(0,1fr)); gap:10px;">
        <div class="card" style="border-top:4px solid #FBBC04; background:#FFFDF5; padding:10px 12px; gap:5px; justify-content:space-between;">
          <span class="pill yellow" style="font-size:8.6px;">LANGKAH 4.1</span>
          <strong style="font-size:12.6px;">Decode, EXIF &amp; RGB</strong>
          <div style="font-size:11px; color:#3C4043;">Luruskan arah kamera &amp; samakan 3 kanal warna RGB.</div>
          <div style="font-family:var(--font-code); font-size:9px; color:#B06000;">(567, 768, 3) uint8</div>
        </div>
        <div class="card" style="border-top:4px solid #34A853; background:#F5FBF7; padding:10px 12px; gap:5px; justify-content:space-between;">
          <span class="pill green" style="font-size:8.6px;">LANGKAH 4.2</span>
          <strong style="font-size:12.6px;">Resize &amp; Letterbox</strong>
          <div style="font-size:11px; color:#3C4043;">Samakan dimensi ke 224&times;224 tanpa menggepengkan figur.</div>
          <div style="font-family:var(--font-code); font-size:9px; color:#137333;">(224, 224, 3) uint8</div>
        </div>
        <div class="card" style="border-top:4px solid #EA4335; background:#FFF8F7; padding:10px 12px; gap:5px; justify-content:space-between;">
          <span class="pill red" style="font-size:8.6px;">LANGKAH 4.3</span>
          <strong style="font-size:12.6px;">Rescaling &amp; Norm</strong>
          <div style="font-size:11px; color:#3C4043;">Pindahkan rentang piksel [0..255] ke [-1,+1] / Z-Score Train.</div>
          <div style="font-family:var(--font-code); font-size:9px; color:#C5221F;">float32 [-1.0, +1.0]</div>
        </div>
        <div class="card" style="border-top:4px solid #4285F4; background:#F8FAFF; padding:10px 12px; gap:5px; justify-content:space-between;">
          <span class="pill blue" style="font-size:8.6px;">LANGKAH 4.4</span>
          <strong style="font-size:12.6px;">Batch &amp; tf.data</strong>
          <div style="font-size:11px; color:#3C4043;">Tumpuk jadi paket batch &amp; percepat baca CPU&rarr;GPU.</div>
          <div style="font-family:var(--font-code); font-size:9px; color:#1A73E8;">(16, 224, 224, 3)</div>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1.1fr 0.9fr; gap:12px; flex:1; min-height:0;">
        <div class="card surface" style="padding:11px 14px; justify-content:space-between; gap:6px;">
          <strong style="font-family:var(--font-title); font-size:12.6px;">Perjalanan Dimensi 1 Foto Elsa Melalui Tahap #4</strong>
          <svg viewBox="0 0 480 142" style="width:100%; flex:1; min-height:0; display:block;">
            <rect x="6" y="18" width="102" height="104" rx="8" fill="#FFF" stroke="#DADCE0" stroke-width="1.4"/>
            <text x="57" y="45" text-anchor="middle" font-family="Poppins" font-size="9.5" font-weight="700" fill="#202124">File .jpg</text>
            <text x="57" y="68" text-anchor="middle" font-family="Roboto Mono" font-size="8.6" fill="#5F6368">567x768x3</text>
            <text x="57" y="88" text-anchor="middle" font-family="Roboto Mono" font-size="8.6" fill="#5F6368">[0..255]</text>
            <line x1="112" y1="70" x2="148" y2="70" stroke="#34A853" stroke-width="2" class="p3b-flow"/>
            <rect x="152" y="18" width="102" height="104" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
            <text x="203" y="45" text-anchor="middle" font-family="Poppins" font-size="9.5" font-weight="700" fill="#137333">Letterbox</text>
            <text x="203" y="68" text-anchor="middle" font-family="Roboto Mono" font-size="8.6" fill="#202124">224x224x3</text>
            <text x="203" y="88" text-anchor="middle" font-family="Roboto Mono" font-size="8.2" fill="#137333">+28px tepi</text>
            <line x1="258" y1="70" x2="294" y2="70" stroke="#4285F4" stroke-width="2" class="p3b-flow"/>
            <rect x="298" y="18" width="174" height="104" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.8"/>
            <text x="385" y="45" text-anchor="middle" font-family="Poppins" font-size="9.6" font-weight="700" fill="#1A73E8">Batch Tensor Siap CNN</text>
            <text x="385" y="68" text-anchor="middle" font-family="Roboto Mono" font-size="8.8" font-weight="700" fill="#202124">(16, 224, 224, 3)</text>
            <text x="385" y="88" text-anchor="middle" font-family="Roboto Mono" font-size="8.6" fill="#1A73E8">float32 [-1.0, +1.0]</text>
          </svg>
        </div>

        <div class="card" style="border-left:5px solid #EA4335; background:#FFF8F7; padding:11px 14px; justify-content:space-between; gap:7px;">
          <span class="pill red" style="font-size:9px;">ATURAN WAJIB ANTI-BOCOR</span>
          <strong style="font-size:13.2px;">Mengapa Data Processing Dijalankan Setelah Split?</strong>
          <div style="font-size:11.4px; line-height:1.45; color:#3C4043;">
            Operasi per-gambar (seperti EXIF &amp; Letterbox) tidak saling memengaruhi antar foto. Tetapi operasi lintas-dataset seperti menghitung <strong><code>mean</code> &amp; <code>std</code> Z-Score</strong> wajib hanya melihat foto <strong>Train Set ({gc['train']})</strong>!
          </div>
          <div class="callout green" style="font-size:11px; padding:7px 9px;">
            Berikutnya kita bedah ke-4 jenis Data Processing <strong>satu per satu dengan contoh foto nyata</strong>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S26: Processing #1 ONE-BY-ONE — EXIF & RGB Color Space (1.5m)
    slides.append(f"""
    <section class="slide" data-title="4.1 Processing #1 — Koreksi Orientasi EXIF & Ruang Warna RGB" data-notes="Alokasi waktu: 1.5 menit. Bedah Processing #1 satu per satu: meluruskan tag rotasi EXIF dan menyamakan kanal warna ke RGB 3-kanal (waspada BGR OpenCV & RGBA PNG).">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #4 &middot; DATA PROCESSING 1/4 (CONTOH SATU PER SATU)</div>
          <h2>Processing #1: <span class="hl-yellow">Orientasi EXIF</span> &amp; <span class="hl-blue">Ruang Warna RGB</span></h2>
        </div>
        <span class="loc-pill">📍 Processing 1 / 4 (Decode &amp; Warna)</span>
      </div>

      <div class="obo-wrap">
        <div class="obo-img-card">
          <img src="assets/P03/04a_proc_exif_color.png" alt="Processing EXIF miring vs OpenCV BGR vs RGB Baku Elsa"/>
        </div>
        <div class="obo-cards-3">
          <div class="obo-c" style="background:#FFFDF5; border-top:4px solid #FBBC04; border-color:#FDE293;">
            <span class="pill yellow" style="font-size:8.6px;">CARA KERJA &amp; KODE</span>
            <div style="font-size:11.2px; line-height:1.42; color:#202124;">
              Kamera HP menyimpan foto miring dengan catatan putar tersembunyi (<em>tag EXIF</em>), sedangkan <code>cv2.imread()</code> membaca urutan biru-hijau-merah (<code>BGR</code>). Gunakan:<br/>
              <code>ImageOps.exif_transpose(im).convert("RGB")</code>
            </div>
          </div>
          <div class="obo-c" style="background:#F8FAFF; border-top:4px solid #4285F4; border-color:#C6DAFC;">
            <span class="pill blue" style="font-size:8.6px;">TUJUAN DI MODEL &amp; TRAINING</span>
            <div style="font-size:11.2px; line-height:1.42; color:#202124;">
              Memastikan <strong>orientasi atas-bawah objek konsisten</strong> dan <strong>urutan 3 kanal warna (R, G, B) cocok</strong> dengan bobot model pre-trained (MobileNetV2 / ResNet) serta menghindari error bentuk 4-kanal <code>RGBA</code> atau 1-kanal grayscale.
            </div>
          </div>
          <div class="obo-c" style="background:#FFF8F7; border-top:4px solid #EA4335; border-color:#F6AEA9;">
            <span class="pill red" style="font-size:8.6px;">EFEK JIKA TERLEWAT</span>
            <div style="font-size:11.2px; line-height:1.42; color:#202124;">
              Jika lupa <code>BGR&rarr;RGB</code> (gambar tengah), gaun biru Elsa terbaca <strong>oranye</strong> dan kulit menjadi biru! Filter warna pertama CNN akan salah total menebak karakter.
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S27: Processing #2 ONE-BY-ONE — Resize & Aspect Ratio (2.0m)
    slides.append(f"""
    <section class="slide" data-title="4.2 Processing #2 — Resize & Rasio Aspek (Letterbox)" data-notes="Alokasi waktu: 2.0 menit. Bedah Processing #2 satu per satu: bandingkan Stretch gepeng, Center Crop yang memotong kepala/alas, dan Letterbox Padding 224x224 pada foto Elsa nyata.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #4 &middot; DATA PROCESSING 2/4 (CONTOH SATU PER SATU)</div>
          <h2>Processing #2: <span class="hl-red">Resize</span> &amp; <span class="hl-green">Menjaga Rasio Aspek (Letterbox)</span></h2>
        </div>
        <span class="loc-pill">📍 Processing 2 / 4 (Dimensi Tetap)</span>
      </div>

      <div class="obo-wrap">
        <div class="obo-img-card">
          <img src="assets/P03/04b_proc_resize_compare.png" alt="Perbandingan Asli 567x768 vs Stretch vs Center Crop vs Letterbox 224x224"/>
        </div>
        <div class="obo-cards-3">
          <div class="obo-c" style="background:#F5FBF7; border-top:4px solid #34A853; border-color:#A8DAB5;">
            <span class="pill green" style="font-size:8.6px;">CARA KERJA 3 METODE RESIZE</span>
            <div style="font-size:11px; line-height:1.4; color:#202124;">
              &bull; <strong>Stretch:</strong> paksa <code>567&times;768 &rarr; 224&times;224</code> (gepeng).<br/>
              &bull; <strong>Crop:</strong> potong sisi berlebih (rawan potong kepala!).<br/>
              &bull; <strong>Letterbox ✓:</strong> <code>ImageOps.pad(im, (224,224))</code> beri bingkai <code>28px</code>.
            </div>
          </div>
          <div class="obo-c" style="background:#F8FAFF; border-top:4px solid #4285F4; border-color:#C6DAFC;">
            <span class="pill blue" style="font-size:8.6px;">TUJUAN DI MODEL &amp; TRAINING</span>
            <div style="font-size:11px; line-height:1.4; color:#202124;">
              Layer <em>Convolution</em> + <em>Dense</em> dan penyusunan batch GPU menuntut semua gambar memiliki <strong>dimensi matriks persis sama</strong> (mis. <code>224&times;224&times;3</code>) tanpa merusak rasio panjang-lebar tubuh karakter!
            </div>
          </div>
          <div class="obo-c" style="background:#FFFDF5; border-top:4px solid #FBBC04; border-color:#FDE293;">
            <span class="pill yellow" style="font-size:8.6px;">KAPAN PAKAI LETTERBOX VS CROP?</span>
            <div style="font-size:11px; line-height:1.4; color:#202124;">
              Gunakan <strong>Letterbox</strong> bila posisi penuh objek dari kepala ke kaki penting (seperti figurin Frozen &amp; X-ray medis). Gunakan Crop hanya jika objek pasti besar di tengah frame.
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S28: Processing #3 ONE-BY-ONE — Rescaling & Normalization (2.0m)
    slides.append(f"""
    <section class="slide" data-title="4.3 Processing #3 — Rescaling & Normalization (Train-Only)" data-notes="Alokasi waktu: 2.0 menit. Bedah Processing #3 satu per satu: perbedaan [0..255], [0..1], [-1..+1] MobileNetV2, dan Z-Score serta bukti nyata train_mean != all_mean.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #4 &middot; DATA PROCESSING 3/4 (CONTOH SATU PER SATU)</div>
          <h2>Processing #3: <span class="hl-blue">Rescaling Piksel</span> &amp; <span class="hl-red">Normalization (Train-Only)</span></h2>
        </div>
        <span class="loc-pill">📍 Processing 3 / 4 (Skala Angka)</span>
      </div>

      <div class="obo-wrap">
        <div class="obo-img-card">
          <img src="assets/P03/04c_proc_normalization.png" alt="Distribusi Rescaling Elsa dan Mean RGB Train Only vs All Data"/>
        </div>
        <div class="obo-cards-3">
          <div class="obo-c" style="background:#F8FAFF; border-top:4px solid #4285F4; border-color:#C6DAFC;">
            <span class="pill blue" style="font-size:8.6px;">3 SKALA PENYERAGAMAN ANGKA</span>
            <div style="font-size:10.9px; line-height:1.4; color:#202124;">
              &bull; <code>[0, 1]</code>: <code>x / 255.0</code> (CNN dari nol).<br/>
              &bull; <code>[-1, +1]</code>: <code>(x / 127.5) - 1.0</code> (wajib <strong>MobileNetV2</strong>!).<br/>
              &bull; <strong>Z-Score:</strong> <code>(x - train_mean) / train_std</code> (rata-rata 0, simpangan 1).
            </div>
          </div>
          <div class="obo-c" style="background:#F5FBF7; border-top:4px solid #34A853; border-color:#A8DAB5;">
            <span class="pill green" style="font-size:8.6px;">TUJUAN DI MODEL &amp; TRAINING</span>
            <div style="font-size:10.9px; line-height:1.4; color:#202124;">
              Menekan nilai mentah besar <code>0..255</code> ke rentang kecil simetris di sekitar nol agar <strong>gradien backpropagation stabil</strong>, tidak meluap, dan bobot jauh lebih cepat menemukan solusi!
            </div>
          </div>
          <div class="obo-c" style="background:#FFF8F7; border-top:4px solid #EA4335; border-color:#F6AEA9;">
            <span class="pill red" style="font-size:8.6px;">SYARAT ANTI-LEAKAGE Z-SCORE</span>
            <div style="font-size:10.9px; line-height:1.4; color:#202124;">
              Terbukti pada grafik kanan: <code>train_mean = {ps['train_mean_rgb']}</code> &ne; <code>all_mean = {ps['all_mean_rgb']}</code>. Statistik wajib diukur <strong>hanya dari Train Set</strong>!
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S29: SIMULATOR #4 — Processing Lab (.ds-chip + sliders + <canvas> leakage gauge + .sync-card) (2.5m)
    slides.append(f"""
    <section class="slide" id="sim-proc-slide" data-title="4.4 Simulator #4 — Lab Resize & Anti-Leakage Normalizer" data-notes="Alokasi waktu: 2.5 menit. Simulator #4: pilih 5 karakter Frozen (.ds-chip), uji Stretch vs Letterbox, atur slider Kontras, dan amati <canvas> indikator kebocoran statistik serta perubahan matriks piksel 8x8 nyata.">
      <div class="hdr-row" style="margin-bottom:4px;">
        <div>
          <div class="kicker">TAHAP #4 &middot; SIMULATOR INTERAKTIF DATA PROCESSING</div>
          <h2>Simulator #4: <span class="hl-blue">Letterbox vs Stretch</span> &amp; <span class="hl-red">Skala Normalisasi</span></h2>
        </div>
        <span class="pill green" id="proc-ratio-pill">Rasio Asli Utuh ✓</span>
      </div>

      <div class="sim-bar pdf-keep-ui" id="sim-proc-bar" style="margin-bottom:5px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:4px 8px; gap:5px;">
        <div style="display:flex; gap:4px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="proc-play-btn" onclick="playProcSim()">&#9654; Play</button>
          <button type="button" class="btn-ui outline" onclick="stepProcSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Mode</button>
          <button type="button" class="btn-ui outline" onclick="resetProcSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="proc-resize-bar">
          <button type="button" class="btn-ui outline" data-procr="stretch" onclick="setProcState({{resize:'stretch'}})">Stretch</button>
          <button type="button" class="btn-ui" data-procr="letterbox" onclick="setProcState({{resize:'letterbox'}})">Letterbox ✓</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="proc-norm-bar">
          <button type="button" class="btn-ui outline" data-procn="uint8" onclick="setProcState({{norm:'uint8'}})">[0..255]</button>
          <button type="button" class="btn-ui outline" data-procn="unit" onclick="setProcState({{norm:'unit'}})">[0..1]</button>
          <button type="button" class="btn-ui" data-procn="mobilenet" onclick="setProcState({{norm:'mobilenet'}})">[-1..+1]</button>
          <button type="button" class="btn-ui outline" data-procn="leak_z" onclick="setProcState({{norm:'leak_z'}})">Z-Score Bocor ❌</button>
        </div>
        <div style="display:flex; align-items:center; gap:5px; background:#FFF; border:1px solid #DADCE0; border-radius:999px; padding:2px 8px;">
          <strong style="font-size:9px; color:#1A73E8;">Kontras:</strong>
          <input id="proc-ctr-sl" type="range" min="80" max="130" step="5" value="100" oninput="onProcSlider()" style="width:44px; accent-color:#1A73E8;"/>
          <span id="proc-ctr-val" style="font-family:var(--font-code); font-size:9px; font-weight:700;">100%</span>
        </div>
      </div>

      {_ds_chip_row("proc", cc, "setProcChar")}

      <div style="display:grid; grid-template-columns:0.96fr 1.04fr; gap:11px; flex:1; min-height:0; margin-top:6px;">
        <div class="card" style="justify-content:space-between; padding:10px 13px; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.2px;" id="proc-vis-ttl">Transformasi Bentuk (567&times;768 &rarr; 224&times;224)</strong>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; align-items:center; flex:1;">
            <div style="text-align:center;">
              <div style="font-family:var(--font-title); font-size:10px; color:#5F6368; margin-bottom:3px;">1. Foto Asli 3:4</div>
              <div style="width:112px; height:149px; margin:0 auto; border-radius:8px; overflow:hidden; border:1.5px solid #DADCE0;">
                <img id="proc-in-img" src="assets/P03/thumb_elsa.jpg" alt="Asli 3:4" style="width:100%; height:100%; object-fit:cover;"/>
              </div>
            </div>
            <div style="text-align:center;">
              <div style="font-family:var(--font-title); font-size:10px; color:#137333; margin-bottom:3px;" id="proc-out-lbl">2. Letterbox 224&times;224</div>
              <div id="proc-out-frame" style="width:146px; height:146px; margin:0 auto; border-radius:8px; overflow:hidden; border:2px solid #34A853; background:#D7D7D7; display:flex; align-items:center; justify-content:center;">
                <img id="proc-out-img" src="assets/P03/thumb_elsa.jpg" alt="Output 224x224" style="width:109px; height:146px; object-fit:cover;"/>
              </div>
            </div>
          </div>
          <canvas id="proc-leak-canvas" width="440" height="46" style="width:100%; height:46px; border-radius:8px; border:1px solid #DADCE0; background:#FAFBFD;"></canvas>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:10px 13px; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.2px;" id="proc-px-ttl">Matriks Piksel Sampel Elsa (8&times;8 Tengah)</strong>
            <span class="pill blue" id="proc-scale-pill" style="font-size:9px;">float32 [-1.0, +1.0]</span>
          </div>
          <div id="proc-px-grid" class="px8-grid" style="max-width:228px; margin:0 auto; width:100%;"></div>
          <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:6px;" id="proc-sync-cards">
            <div class="mini-box sync-card sync-on sync-green" data-procsync="0" style="padding:6px 7px; font-size:10px;">
              <strong>1. Bentuk Utuh</strong><br/>Letterbox pad 28px.
            </div>
            <div class="mini-box sync-card" data-procsync="1" style="padding:6px 7px; font-size:10px;">
              <strong>2. Rentang Skala</strong><br/>Simetris <code>[-1, +1]</code>.
            </div>
            <div class="mini-box sync-card" data-procsync="2" style="padding:6px 7px; font-size:10px;">
              <strong>3. Anti-Leakage</strong><br/>Stats <code>Train Only</code>.
            </div>
          </div>
          <div class="callout blue" id="proc-norm-callout" style="font-size:11px; padding:6px 9px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S30: Processing #4 ONE-BY-ONE — Batching & Fast tf.data Pipeline (1.5m)
    slides.append(f"""
    <section class="slide" data-title="4.5 Processing #4 — Batching Tensor & Pipa Cepat tf.data" data-notes="Alokasi waktu: 1.5 menit. Bedah Processing #4 satu per satu: menyusun tensor 4D (Batch, 224, 224, 3), cache() di RAM, dan prefetch(AUTOTUNE) agar GPU tidak menunggu disk.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #4 &middot; DATA PROCESSING 4/4 (CONTOH SATU PER SATU)</div>
          <h2>Processing #4: <span class="hl-blue">Penyusunan Batch</span> &amp; <span class="hl-green">Pipa Cepat <code>tf.data</code></span></h2>
        </div>
        <span class="loc-pill">📍 Processing 4 / 4 (Batch &amp; IO)</span>
      </div>

      <div class="card" style="padding:8px 12px; align-items:center; justify-content:center;">
        <img src="assets/P03/04d_proc_tfdata_batch.png" alt="Contoh 1 Batch 5 Karakter Frozen Siap Training" style="width:100%; height:100%; max-height:192px; object-fit:contain; border-radius:8px;"/>
      </div>

      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:12px; flex:1; min-height:0;">
        <div class="card surface" style="border-top:4px solid #4285F4; padding:10px 13px; justify-content:space-between; gap:6px;">
          <strong style="font-family:var(--font-title); font-size:12.4px;">Pipa Paralel CPU &rarr; GPU: Tanpa Waktu Tunggu Disk!</strong>
          <svg viewBox="0 0 410 92" style="width:100%; flex:1; min-height:0; display:block;">
            <rect x="4" y="4" width="402" height="84" rx="9" fill="#FFF" stroke="#C6DAFC" stroke-width="1.3"/>
            <text x="14" y="20" font-family="Poppins" font-size="9.2" font-weight="700" fill="#1A73E8">.cache().prefetch(AUTOTUNE)</text>
            <text x="16" y="46" font-family="Roboto Mono" font-size="8.6" font-weight="700" fill="#5F6368">CPU:</text>
            <rect x="52" y="31" width="98" height="22" rx="5" fill="#FEF7E0" stroke="#FBBC04"/><text x="101" y="45" text-anchor="middle" font-family="Roboto Mono" font-size="8" fill="#B06000">Siapkan Batch 1</text>
            <rect x="158" y="31" width="98" height="22" rx="5" fill="#FEF7E0" stroke="#FBBC04" class="p3b-cpu"/><text x="207" y="45" text-anchor="middle" font-family="Roboto Mono" font-size="8" fill="#B06000">Siapkan Batch 2</text>
            <rect x="264" y="31" width="98" height="22" rx="5" fill="#FEF7E0" stroke="#FBBC04" class="p3b-cpu"/><text x="313" y="45" text-anchor="middle" font-family="Roboto Mono" font-size="8" fill="#B06000">Siapkan Batch 3</text>
            <text x="16" y="75" font-family="Roboto Mono" font-size="8.6" font-weight="700" fill="#137333">GPU:</text>
            <rect x="158" y="60" width="98" height="22" rx="5" fill="#E6F4EA" stroke="#34A853"/><text x="207" y="74" text-anchor="middle" font-family="Roboto Mono" font-size="8" font-weight="700" fill="#137333">Latih Batch 1</text>
            <rect x="264" y="60" width="98" height="22" rx="5" fill="#E6F4EA" stroke="#34A853"/><text x="313" y="74" text-anchor="middle" font-family="Roboto Mono" font-size="8" font-weight="700" fill="#137333">Latih Batch 2</text>
          </svg>
        </div>

        <div class="card" style="border-top:4px solid #34A853; padding:10px 13px; justify-content:space-between; gap:6px;">
          <strong style="font-family:var(--font-title); font-size:12.4px;">Kode <code>tf.data</code> &amp; Tujuannya</strong>
          <div class="det-code" style="font-size:9.6px;">ds = image_dataset_from_directory(
  "split/train", image_size=(224,224), batch_size=16)
ds = ds.cache().prefetch(tf.data.AUTOTUNE)</div>
          <div class="callout green" style="font-size:10.9px; padding:7px 9px;">
            <strong>Tujuan:</strong> Menjamin bentuk input konstan <code>(B, 224, 224, 3)</code> tipe <code>float32</code> serta menghilangkan waktu menganggur GPU saat membaca harddisk antar-epoch!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S31: QA #5 (1.0m)
    slides.append(
        make_qa_slide(
            qa_id="qa5",
            qa_num=5,
            kicker="TAHAP #4 &middot; TANYA-JAWAB #5",
            title_html='Kesalahan Normalisasi: <span class="hl-red">Statistik Global</span> vs <span class="hl-green">Train Only</span>',
            question_html=f"Mengapa menghitung rata-rata (<code>mean</code>) dan simpangan baku (<code>std</code>) piksel dari <strong>seluruh {n_tot} foto sebelum Split</strong> lalu memakainya untuk menormalisasi Data Train termasuk pelanggaran Data Leakage?",
            choices=[
                "A. Karena rata-rata warna/kecerahan Test Set ikut membentuk skala input Train Set — model menyerap informasi data evaluasi.",
                "B. Karena Python tidak bisa menghitung mean dan std pada array float32.",
                "C. Karena nilai piksel otomatis menjadi lebih besar dari 255.",
            ],
            answer_html=f"<strong>Benar: A!</strong> Di Frozen v1 sendiri kita membuktikan <code>train_mean = {ps['train_mean_rgb']}</code> berbeda dari <code>all_mean = {ps['all_mean_rgb']}</code>. Statistik normalisasi selalu dianggap parameter yang <em>dipelajari dari Train</em>, lalu diterapkan apa adanya ke Val &amp; Test.",
            vis_q_html=_qa_vis_box(
                "red", "BANDINGKAN SUMBER STATISTIC SCALER",
                f"""<div class="qa-photo-tile" style="border-color:#EA4335; background:#FFF8F7; justify-content:center; padding:11px;">
                  <span class="pill red" style="margin:0 auto; font-size:9px;">SALAH: scaler.fit(ALL_{n_tot})</span>
                  <div style="font-family:var(--font-code); font-size:10.2px; color:#202124;">all_mean = {ps['all_mean_rgb']}</div>
                  <div style="font-size:10.5px; color:#C5221F;">Foto Test &amp; Val ikut membentuk angka rata-rata!</div>
                </div>
                <div class="qa-photo-tile" style="border-color:#4285F4;">
                  <img src="assets/P03/thumb_elsa_ramai.jpg" alt="Test Ikut Terhitung"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#C5221F;">Info Test Mengalir ke Train?</span>
                </div>""",
                "#FCE8E6", "#EA4335",
                "<strong>Pertanyaan:</strong> Mengapa <code>all_mean</code> berbeda dengan <code>train_mean</code> pada grafik Frozen kita?",
            ),
            vis_a_html=_qa_vis_box(
                "green", "WAJIB: HITUNG MEAN & STD HANYA DARI TRAIN ✓",
                f"""<div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7; justify-content:center; padding:10px;">
                  <span class="pill green" style="margin:0 auto; font-size:9px;">1. HITUNG DI TRAIN ({gc['train']})</span>
                  <div style="font-family:var(--font-code); font-size:10.2px; color:#137333; font-weight:700;">{ps['train_mean_rgb']}</div>
                  <div style="font-size:10.2px; color:#3C4043;">Statistik dikunci murni dari wilayah latih</div>
                </div>
                <div class="qa-photo-tile" style="border-color:#4285F4; background:#F8FAFF; justify-content:center; padding:10px;">
                  <span class="pill blue" style="margin:0 auto; font-size:9px;">2. TERAPKAN KE VAL/TEST</span>
                  <div style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8; font-weight:700;">(X - train_mean) / std</div>
                  <div style="font-size:10.2px; color:#3C4043;">Data evaluasi tidak pernah mengubah rumus skala!</div>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Kunci Anti-Leakage:</strong> Parameter praproses (mean, std, min, max) hanya boleh di-<em>fit</em> pada Train Set!",
            ),
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Soroti angka nyata perbedaan mean Train vs All-Data.",
            bar_color="yellow",
            correct_choice="A",
            data_title="Tanya-Jawab #5 — Anti-Leakage Normalisasi",
        )
    )

    # =========================================================================
    # BAB 5: TAHAP #5 — DATA AUGMENTATION (S32–S39 · 11.5 menit · ONE-BY-ONE!)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="TAHAP 5 DARI 5 &middot; DATA AUGMENTATION",
            title="Data Augmentation:<br/>Variasi Satu per Satu Tanpa Merusak Ciri",
            description="Membedah teknik augmentasi geometris hingga fotometris satu per satu disertai contoh foto nyata, tujuannya, dan batas amannya pada Train Set.",
            chips=[
                ("1", "On-the-Fly Gate", "training=True (Train) vs False (Val/Test)"),
                ("2", "Flip H vs V", "Simetri kiri-kanan vs bahaya figur terbalik"),
                ("3", "Rotate, Zoom, Geser", "Sudut kamera, jarak &amp; posisi di frame"),
                ("4", "Cahaya, Hue, Cutout", "Jaga warna biru Elsa, tahan oklusi rak"),
            ],
            footer_label=FOOTER,
            data_title="Bab 5 — Tahap #5 Data Augmentation",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 5 (Tahap #5 Data Augmentation).",
        )
    )

    # S33: Prinsip Data Augmentation (training=True vs False + Kapan Efektif) (1.5m)
    slides.append(f"""
    <section class="slide" data-title="5.0 Prinsip Data Augmentation (Train vs Val/Test)" data-notes="Alokasi waktu: 1.5 menit. Jelaskan mengapa Data Augmentation berjalan otomatis di RAM saat training=True, mati total di Val/Test, serta kapan augmentasi efektif vs tidak membantu.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #5 &middot; PRINSIP DATA AUGMENTATION (HANYA DI TRAIN SET!)</div>
          <h2>Membuat {gc['train']} Foto Train Bervariasi <span class="hl-blue">On-the-Fly</span> (Val/Test 0% Diubah)</h2>
        </div>
        <span class="loc-pill">📍 Tahap 5 / 5 (Prinsip Kerja)</span>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; flex:1; min-height:0; align-items:stretch;">
        <div class="card" style="border-top:5px solid #34A853; justify-content:space-between; padding:11px 14px; gap:8px;">
          <span class="pill green" style="width:fit-content;">ATURAN KERJA &amp; KONDISI PENGGUNAAN</span>
          <div class="mini-box grow" style="background:#E6F4EA; border-color:#A8DAB5;">
            <strong style="color:#137333;">1. Dibuat Otomatis di RAM Saat <code>training=True</code></strong>
            <div style="font-size:11.4px; margin-top:2px;">Tidak memperbanyak file JPG di Google Drive — Keras memodifikasi gambar langsung di memori setiap epoch agar Train terasa seperti ratusan sudut berbeda.</div>
          </div>
          <div class="mini-box grow" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">2. Kapan Data Augmentation Efektif vs Tidak?</strong>
            <div style="font-size:11.4px; margin-top:2px;"><strong>Sangat Efektif:</strong> dataset kecil (&lt;1.000 foto), mencegah <em>overfitting</em> warna dinding, &amp; menyiapkan model menghadapi skenario latar <code>ramai</code>.<br/><strong>Tidak Membantu:</strong> jika label salah atau augmentasi merusak identitas kelas!</div>
          </div>
          <div class="callout yellow" style="font-size:11.2px; padding:7px 10px;">
            Berikutnya kita bedah <strong>4 kelompok Data Augmentation satu per satu</strong> beserta contoh foto Frozen nyata!
          </div>
        </div>

        <div class="card surface" style="border-top:5px solid #4285F4; justify-content:space-between; padding:11px 14px; gap:8px;">
          <strong style="font-family:var(--font-title); font-size:12.6px;">Sakelar Otomatis Keras: <code>training=True</code> vs <code>training=False</code></strong>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; flex:1; min-height:0; align-items:stretch;">
            <div style="background:#E6F4EA; border:1.8px solid #34A853; border-radius:11px; padding:10px; text-align:center; display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
              <span class="pill green" style="margin:0 auto; font-size:9.2px;">TRAIN: training=True (NYALA)</span>
              <div style="width:154px; flex:1; min-height:175px; margin:0 auto; border-radius:8px; overflow:hidden; border:1.5px solid #34A853;">
                <img src="assets/P03/thumb_elsa.jpg" alt="Augment NYALA" class="p3b-aug-live" style="width:100%; height:100%; object-fit:cover;"/>
              </div>
              <div style="font-family:var(--font-code); font-size:9.2px; color:#137333; font-weight:700;">Tiap Putaran Bervariasi ✓</div>
            </div>

            <div style="background:#E8F0FE; border:1.8px solid #4285F4; border-radius:11px; padding:10px; text-align:center; display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
              <span class="pill blue" style="margin:0 auto; font-size:9.2px;">VAL / TEST: training=False (MATI)</span>
              <div style="width:154px; flex:1; min-height:175px; margin:0 auto; border-radius:8px; overflow:hidden; border:1.5px solid #4285F4;">
                <img src="assets/P03/thumb_elsa.jpg" alt="Augment MATI" style="width:100%; height:100%; object-fit:cover;"/>
              </div>
              <div style="font-family:var(--font-code); font-size:9.2px; color:#1A73E8; font-weight:700;">Murni 100% Asli ✓</div>
            </div>
          </div>
          <div class="callout blue" style="font-size:11px; padding:7px 10px;">
            <strong>Jaminan Keras:</strong> Memanggil layer augmentasi di dalam model otomatis menjaga Val &amp; Test tetap steril 0% saat <code>evaluate()</code> / <code>predict()</code>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S34: Augmentation #1 ONE-BY-ONE — Horizontal Flip vs Vertical Flip (1.5m)
    slides.append(f"""
    <section class="slide" data-title="5.1 Augmentation #1 — Horizontal Flip vs Vertical Flip" data-notes="Alokasi waktu: 1.5 menit. Bedah Augmentation #1 satu per satu: Horizontal Flip aman untuk figur berdiri, sedangkan Vertical Flip merusak realistis figur Frozen (hanya boleh pada mikroskop/satelit).">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #5 &middot; DATA AUGMENTATION 1/4 (CONTOH SATU PER SATU)</div>
          <h2>Augmentation #1: <span class="hl-green">Horizontal Flip</span> vs Bahaya <span class="hl-red">Vertical Flip</span></h2>
        </div>
        <span class="loc-pill">📍 Augmentation 1 / 4 (Flip)</span>
      </div>

      <div class="obo-wrap">
        <div class="obo-img-card">
          <img src="assets/P03/05a_aug_flip.png" alt="Anna Asli vs Flip Horizontal Aman vs Flip Vertikal Bahaya"/>
        </div>
        <div class="obo-cards-3">
          <div class="obo-c" style="background:#F8FAFF; border-top:4px solid #4285F4; border-color:#C6DAFC;">
            <span class="pill blue" style="font-size:8.6px;">CARA KERJA &amp; KODE</span>
            <div style="font-size:11.2px; line-height:1.42; color:#202124;">
              Membalik urutan kolom piksel secara cermin kiri &harr; kanan (50% peluang aktif):<br/>
              <code>keras.layers.RandomFlip("horizontal")</code>
            </div>
          </div>
          <div class="obo-c" style="background:#F5FBF7; border-top:4px solid #34A853; border-color:#A8DAB5;">
            <span class="pill green" style="font-size:8.6px;">TUJUAN DI MODEL &amp; TRAINING</span>
            <div style="font-size:11.2px; line-height:1.42; color:#202124;">
              Melatih CNN agar <strong>tidak bergantung pada arah hadap objek</strong> (mis. jubah Anna tertiup ke kanan vs ke kiri tetap dikenali sebagai Anna dengan akurasi sama).
            </div>
          </div>
          <div class="obo-c" style="background:#FFF8F7; border-top:4px solid #EA4335; border-color:#F6AEA9;">
            <span class="pill red" style="font-size:8.6px;">BATAS AMAN &amp; KAPAN DILARANG</span>
            <div style="font-size:11.2px; line-height:1.42; color:#202124;">
              <strong>Dilarang <code>vertical</code> pada Frozen!</strong> Figur berdiri selalu mengikuti gravitasi (<em>Vertical</em> hanya wajar untuk citra satelit/mikroskop). Juga waspadai Flip H pada dataset huruf/teks!
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S35: Augmentation #2 ONE-BY-ONE — Rotation, Zoom & Translation (1.5m)
    slides.append(f"""
    <section class="slide" data-title="5.2 Augmentation #2 — Rotation, Zoom & Translation" data-notes="Alokasi waktu: 1.5 menit. Bedah Augmentation #2 satu per satu: rotasi ringan ±12°, zoom ±15%, dan geser posisi untuk melatih ketahanan terhadap sudut kamera HP & jarak potret.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #5 &middot; DATA AUGMENTATION 2/4 (CONTOH SATU PER SATU)</div>
          <h2>Augmentation #2: <span class="hl-green">Rotation, Zoom &amp; Translation</span> (Posisi &amp; Jarak)</h2>
        </div>
        <span class="loc-pill">📍 Augmentation 2 / 4 (Geometris)</span>
      </div>

      <div class="obo-wrap">
        <div class="obo-img-card">
          <img src="assets/P03/05b_aug_geom.png" alt="Olaf Asli vs Rotasi 12 deg vs Zoom+Geser vs Ekstrem 45 deg terpotong"/>
        </div>
        <div class="obo-cards-3">
          <div class="obo-c" style="background:#F8FAFF; border-top:4px solid #4285F4; border-color:#C6DAFC;">
            <span class="pill blue" style="font-size:8.6px;">PARAMETER AMAN KERAS</span>
            <div style="font-size:11px; line-height:1.4; color:#202124;">
              &bull; <code>RandomRotation(0.04)</code> (&plusmn;14&deg;)<br/>
              &bull; <code>RandomZoom(0.12)</code> (jarak dekat/jauh &plusmn;12%)<br/>
              &bull; <code>RandomTranslation(0.08, 0.08)</code> (geser posisi frame)
            </div>
          </div>
          <div class="obo-c" style="background:#F5FBF7; border-top:4px solid #34A853; border-color:#A8DAB5;">
            <span class="pill green" style="font-size:8.6px;">TUJUAN DI MODEL &amp; TRAINING</span>
            <div style="font-size:11px; line-height:1.4; color:#202124;">
              Melatih CNN agar tahan terhadap <strong>tangan pemegang kamera yang sedikit miring, perbedaan jarak potret</strong>, serta objek yang tidak selalu tepat di titik tengah foto!
            </div>
          </div>
          <div class="obo-c" style="background:#FFF8F7; border-top:4px solid #EA4335; border-color:#F6AEA9;">
            <span class="pill red" style="font-size:8.6px;">BATAS AMAN &amp; BAHAYA EKSTREM</span>
            <div style="font-size:11px; line-height:1.4; color:#202124;">
              Seperti gambar ke-4, rotasi &gt;30&deg; atau zoom &amp; geser berlebihan dapat <strong>memotong kepala/ciri khas figur keluar dari bingkai</strong> hingga kelas tak lagi bisa dikenali!
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S36: Augmentation #3 ONE-BY-ONE — Brightness & Contrast (1.5m)
    slides.append(f"""
    <section class="slide" data-title="5.3 Augmentation #3 — Brightness & Contrast (Cahaya)" data-notes="Alokasi waktu: 1.5 menit. Bedah Augmentation #3 satu per satu: RandomBrightness & RandomContrast untuk menjembatani sesi polos terang ke sesi redup/rak bayangan.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #5 &middot; DATA AUGMENTATION 3/4 (CONTOH SATU PER SATU)</div>
          <h2>Augmentation #3: <span class="hl-yellow">Brightness &amp; Contrast</span> (Adaptasi Cahaya Ruangan)</h2>
        </div>
        <span class="loc-pill">📍 Augmentation 3 / 4 (Fotometris)</span>
      </div>

      <div class="obo-wrap">
        <div class="obo-img-card">
          <img src="assets/P03/05c_aug_light.png" alt="Elsa S01 Terang vs Brightness -32% Redup vs Contrast +22% vs Overexpose"/>
        </div>
        <div class="obo-cards-3">
          <div class="obo-c" style="background:#FFFDF5; border-top:4px solid #FBBC04; border-color:#FDE293;">
            <span class="pill yellow" style="font-size:8.6px;">PARAMETER AMAN KERAS</span>
            <div style="font-size:11px; line-height:1.42; color:#202124;">
              &bull; <code>RandomBrightness(0.15)</code> (geser terang/redup &plusmn;15%)<br/>
              &bull; <code>RandomContrast(0.15)</code> (tegas/halus bayangan &plusmn;15%)
            </div>
          </div>
          <div class="obo-c" style="background:#F5FBF7; border-top:4px solid #34A853; border-color:#A8DAB5;">
            <span class="pill green" style="font-size:8.6px;">TUJUAN DI MODEL &amp; TRAINING</span>
            <div style="font-size:11px; line-height:1.42; color:#202124;">
              Mencegah model menghafal tingkat pencahayaan lampu ruang saat memotret <code>S01_terang</code> — membuat model tetap tajam saat diuji di sesi kamar <code>redup</code> atau di bawah bayangan rak!
            </div>
          </div>
          <div class="obo-c" style="background:#FFF8F7; border-top:4px solid #EA4335; border-color:#F6AEA9;">
            <span class="pill red" style="font-size:8.6px;">BATAS AMAN &amp; BAHAYA CLIPPING</span>
            <div style="font-size:11px; line-height:1.42; color:#202124;">
              Seperti gambar ke-4 (+85%), pencahayaan ekstrem membakar piksel putih (<code>255</code>) hingga <strong>detail wajah &amp; lipatan gaun Elsa lenyap</strong> dan tak bisa dipelajari CNN!
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S37: Augmentation #4 ONE-BY-ONE — Hue/Color, Blur & Cutout Occlusion (1.5m)
    slides.append(f"""
    <section class="slide" data-title="5.4 Augmentation #4 — Hue Warna, Blur & Cutout (Oklusi)" data-notes="Alokasi waktu: 1.5 menit. Bedah Augmentation #4 satu per satu: Blur ringan & Cutout sangat berguna untuk latar ramai & figur terhalang sebagian, tetapi Hue ekstrem merusak ciri warna kostum karakter Frozen.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TAHAP #5 &middot; DATA AUGMENTATION 4/4 (CONTOH SATU PER SATU)</div>
          <h2>Augmentation #4: <span class="hl-green">Blur &amp; Cutout (Oklusi)</span> vs Bahaya <span class="hl-red">Hue Ekstrem</span></h2>
        </div>
        <span class="loc-pill">📍 Augmentation 4 / 4 (Warna &amp; Oklusi)</span>
      </div>

      <div class="obo-wrap">
        <div class="obo-img-card">
          <img src="assets/P03/05d_aug_color_occ.png" alt="Elsa Gaun Biru vs Blur Ringan vs Cutout Oklusi vs Hue Ekstrem Oranye"/>
        </div>
        <div class="obo-cards-3">
          <div class="obo-c" style="background:#F5FBF7; border-top:4px solid #34A853; border-color:#A8DAB5;">
            <span class="pill green" style="font-size:8.6px;">BLUR RINGAN &amp; CUTOUT</span>
            <div style="font-size:11px; line-height:1.4; color:#202124;">
              &bull; <strong>Blur ringan:</strong> melatih kamera sedikit goyang / kurang fokus.<br/>
              &bull; <strong>Cutout / Random Erasing:</strong> menutup kotak kecil agar CNN tak hanya mengandalkan 1 bagian tubuh!
            </div>
          </div>
          <div class="obo-c" style="background:#F8FAFF; border-top:4px solid #4285F4; border-color:#C6DAFC;">
            <span class="pill blue" style="font-size:8.6px;">TUJUAN DI PROYEK FROZEN (S1/S2)</span>
            <div style="font-size:11px; line-height:1.4; color:#202124;">
              Sangat membantu ketangguhan pada foto latar <code>ramai</code> ketika bagian bawah/tengah figur terhalang (<em>occluded</em>) cangkir, pajangan, atau bayangan benda lain di rak!
            </div>
          </div>
          <div class="obo-c" style="background:#FFF8F7; border-top:4px solid #EA4335; border-color:#F6AEA9;">
            <span class="pill red" style="font-size:8.6px;">HUE / WARNA EKSTREM: HATI-HATI!</span>
            <div style="font-size:11px; line-height:1.4; color:#202124;">
              Seperti gambar ke-4, geser warna <em>Hue</em> ekstrem mengubah <strong>gaun biru Elsa menjadi kuning/oranye</strong> (menyerupai baju tokoh lain) — warna khas karakter rusak!
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S38: SIMULATOR #5 — Uji Variasi Data Augmentation (2.5m)
    slides.append(f"""
    <section class="slide" id="sim-aug-slide" data-title="5.5 Simulator #5 — Uji Coba Data Augmentation Aman vs Berbahaya" data-notes="Alokasi waktu: 2.5 menit. Simulator #5: pilih karakter Frozen di atas (.ds-chip), atur Rotasi & Cahaya, atau tekan tombol Ekstrem Berbahaya / Mode Val/Test untuk melihat efek langsung.">
      <div class="hdr-row" style="margin-bottom:4px;">
        <div>
          <div class="kicker">TAHAP #5 &middot; SIMULATOR UJI COBA DATA AUGMENTATION</div>
          <h2>Simulator #5: <span class="hl-green">Variasi Aman</span> vs <span class="hl-red">Merusak Ciri Karakter</span></h2>
        </div>
        <span class="pill green" id="aug-safety-pill">AMAN: Ciri Karakter Utuh ✓</span>
      </div>

      <div class="sim-bar pdf-keep-ui" id="sim-aug-bar" style="margin-bottom:5px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:4px 8px; gap:5px;">
        <div style="display:flex; gap:4px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="aug-play-btn" onclick="playAugSim()">&#9654; Play</button>
          <button type="button" class="btn-ui outline" onclick="stepAugSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Preset</button>
          <button type="button" class="btn-ui outline" onclick="resetAugSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="aug-preset-bar">
          <button type="button" class="btn-ui" data-augp="safe" onclick="setAugState({{preset:'safe', split:'train', rot:10, bright:115, flipH:true, flipV:false, invert:false}})">1. Train Aman ✓</button>
          <button type="button" class="btn-ui outline" data-augp="danger" onclick="setAugState({{preset:'danger', split:'train', rot:45, bright:125, flipH:false, flipV:true, invert:true}})">2. Ekstrem Berbahaya ❌</button>
          <button type="button" class="btn-ui outline" data-augp="val" onclick="setAugState({{preset:'val', split:'val'}})">3. Mode Val/Test (0%)</button>
        </div>
        <div style="display:flex; gap:6px; align-items:center;">
          <div style="display:flex; align-items:center; gap:4px; background:#FFF; border:1px solid #DADCE0; border-radius:999px; padding:2px 7px;">
            <strong style="font-size:9px; color:#1A73E8;">Rotasi:</strong>
            <input id="aug-rot-sl" type="range" min="-45" max="45" step="5" value="10" oninput="onAugSlider()" style="width:42px; accent-color:#1A73E8;"/>
            <span id="aug-rot-val" style="font-family:var(--font-code); font-size:9px; font-weight:700; min-width:28px;">+10°</span>
          </div>
          <div style="display:flex; align-items:center; gap:4px; background:#FFF; border:1px solid #DADCE0; border-radius:999px; padding:2px 7px;">
            <strong style="font-size:9px; color:#B06000;">Cahaya:</strong>
            <input id="aug-br-sl" type="range" min="65" max="140" step="5" value="115" oninput="onAugSlider()" style="width:42px; accent-color:#FBBC04;"/>
            <span id="aug-br-val" style="font-family:var(--font-code); font-size:9px; font-weight:700; min-width:30px;">115%</span>
          </div>
        </div>
      </div>

      {_ds_chip_row("aug", cc, "setAugChar")}

      <div style="display:grid; grid-template-columns:1.06fr 0.94fr; gap:11px; flex:1; min-height:0; margin-top:6px;">
        <div class="card" style="justify-content:space-between; padding:10px 13px; gap:6px;">
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; align-items:stretch; flex:1;">
            <div style="text-align:center; display:flex; flex-direction:column; gap:4px;">
              <div style="font-family:var(--font-title); font-size:10.4px; color:#5F6368;">Asli dari Split</div>
              <div style="width:162px; flex:1; min-height:190px; margin:0 auto; border-radius:10px; overflow:hidden; border:1.5px solid #DADCE0;">
                <img id="aug-in-img" src="assets/P03/thumb_elsa.jpg" alt="Asli" style="width:100%; height:100%; object-fit:cover;"/>
              </div>
            </div>
            <div style="text-align:center; display:flex; flex-direction:column; gap:4px;">
              <div style="font-family:var(--font-title); font-size:10.4px; color:#137333;" id="aug-out-ttl">Masuk ke GPU (Train Aman)</div>
              <div id="aug-out-box" style="width:162px; flex:1; min-height:190px; margin:0 auto; border-radius:10px; overflow:hidden; border:2.2px solid #34A853; background:#F8F9FA;">
                <img id="aug-out-img" src="assets/P03/thumb_elsa.jpg" alt="Augment" style="width:100%; height:100%; object-fit:cover; transition:all 0.25s ease;"/>
              </div>
            </div>
          </div>
          <div class="callout green" id="aug-verdict-box" style="font-size:11.2px; padding:7px 10px;"></div>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:10px 13px; gap:6px;">
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:7px;">
            <div class="mini-box" id="aug-gate-train" style="background:#E6F4EA; border-color:#A8DAB5; text-align:center; padding:6px;">
              <strong style="color:#137333; font-size:10.5px;">TRAIN SET</strong>
              <div style="font-family:var(--font-code); font-size:9.8px; margin-top:1px;" id="aug-train-st">AKTIF ✓</div>
            </div>
            <div class="mini-box" id="aug-gate-val" style="background:#F1F3F4; border-color:#DADCE0; text-align:center; padding:6px;">
              <strong style="color:#202124; font-size:10.5px;">VAL &amp; TEST</strong>
              <div style="font-family:var(--font-code); font-size:9.8px; margin-top:1px; color:#137333;">TERKUNCI 0% ✓</div>
            </div>
          </div>
          <div class="det-code" id="aug-keras-code" style="font-size:9.8px;"></div>
          <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:6px;" id="aug-sync-cards">
            <div class="mini-box sync-card sync-on sync-green" data-augsync="0" style="padding:6px 7px; font-size:9.8px;">
              <strong>1. Aman ✓</strong><br/>Flip H + Rot ±10°.
            </div>
            <div class="mini-box sync-card" data-augsync="1" style="padding:6px 7px; font-size:9.8px;">
              <strong>2. Bahaya ✕</strong><br/>Flip V / Invert warna.
            </div>
            <div class="mini-box sync-card" data-augsync="2" style="padding:6px 7px; font-size:9.8px;">
              <strong>3. Evaluasi 0%</strong><br/><code>training=False</code>.
            </div>
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#DADCE0; font-size:10px; padding:6px 9px;">
            <strong>Checklist Pipeline:</strong> <code>Collection ({n_tot})</code> &rarr; <code>Split ({gc['train']}/{gc['val']}/{gc['test']})</code> &rarr; <code>5 Kelas</code> &rarr; <code>Letterbox [-1,+1]</code> &rarr; <code>Train-Only Aug</code> ✓
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S39: QA #6 (1.0m)
    slides.append(
        make_qa_slide(
            qa_id="qa6",
            qa_num=6,
            kicker="TAHAP #5 &middot; TANYA-JAWAB #6",
            title_html='Batas Aman <span class="hl-red">Augmentasi Gambar</span>',
            question_html="Di proyek klasifikasi daun mikroskopis, <code>RandomFlip('vertical')</code> aman dipakai. Mengapa pada dataset figurin <strong>Disney Frozen</strong>, membalik atas-bawah (Vertical Flip) justru berbahaya?",
            choices=[
                "A. Karena kamera HP tidak pernah memotret figur berdiri terbalik di langit-langit, sehingga pola kepala di bawah bersifat tidak realistis dan membingungkan bobot awal.",
                "B. Karena Python tidak bisa membalik baris matriks gambar.",
                "C. Karena Vertical Flip menghapus seluruh channel warna biru.",
            ],
            answer_html="<strong>Benar: A!</strong> Augmentasi harus meniru variasi dunia nyata yang mungkin muncul saat inferensi (miring sedikit, geser, pantulan kiri-kanan). Figurin selalu berdiri menghadap atas — membaliknya justru mengotori representasi fitur spasial.",
            vis_q_html=_qa_vis_box(
                "blue", "BANDINGKAN REALISME DUNIA NYATA",
                """<div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7;">
                  <img src="assets/P03/thumb_anna.jpg" alt="Flip Horizontal" style="transform:scaleX(-1);"/>
                  <span style="font-family:var(--font-code); font-size:9.3px; font-weight:700; color:#137333;">Flip Horizontal (Kiri &harr; Kanan)</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#EA4335; background:#FFF8F7;">
                  <img src="assets/P03/thumb_anna.jpg" alt="Flip Vertikal" style="transform:scaleY(-1);"/>
                  <span style="font-family:var(--font-code); font-size:9.3px; font-weight:700; color:#C5221F;">Flip Vertikal (Kepala di Bawah!)</span>
                </div>""",
                "#F8F9FA", "#DADCE0",
                "<strong>Tanya Kelas:</strong> Apakah kamera HP saat pengujian nanti mungkin memotret figur Frozen berdiri terbalik di langit-langit?",
            ),
            vis_a_html=_qa_vis_box(
                "green", "DOMAIN REALISM: TIRU KONDISI UJI NYATA ✓",
                """<div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7;">
                  <img src="assets/P03/thumb_anna.jpg" alt="Horizontal Aman" style="transform:scaleX(-1);"/>
                  <span style="font-family:var(--font-code); font-size:9.3px; font-weight:700; color:#137333;">Horizontal ✓ (Wajar)</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#EA4335; background:#FFF8F7;">
                  <img src="assets/P03/thumb_anna.jpg" alt="Vertikal Merusak" style="transform:scaleY(-1);"/>
                  <span style="font-family:var(--font-code); font-size:9.3px; font-weight:700; color:#C5221F;">Vertikal ✕ (Fitur Terbalik)</span>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Aturan Memilih Augmentasi:</strong> Gunakan hanya transformasi yang masih realistis muncul pada foto kamera pengujian sesungguhnya!",
            ),
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Beri jeda istirahat tepat setelah Q&A ini.",
            bar_color="blue",
            correct_choice="A",
            data_title="Tanya-Jawab #6 — Domain Realism dalam Augmentasi",
        )
    )

    # =========================================================================
    # S40: ISTIRAHAT 5 MENIT (5.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide bg-green" data-title="Istirahat 5 Menit Sebelum Hands-On" data-notes="Alokasi waktu: 5.0 menit. Istirahat 5 menit sebelum masuk praktikum notebook P03_data_preparation_pipeline.ipynb.">
      <div class="divider-center">
        <div class="kicker">JEDA 5 MENIT &middot; PERSIAPAN PRAKTIKUM NOTEBOOK</div>
        <h1>Istirahat Sejenak ☕</h1>
        <p>Seluruh teori 5 tahap (<strong>Collection &rarr; Splitting &rarr; Annotation &rarr; Processing &rarr; Augmentation</strong>) sudah kita bedah satu per satu beserta contoh nyata. Regangkan badan 5 menit sebelum membangun pipeline di Notebook!</p>
        <div style="background:rgba(255,255,255,0.16); border:1.5px solid rgba(255,255,255,0.35); border-radius:12px; padding:10px 20px; font-family:var(--font-code); font-size:13px; color:#FFF;">
          Target Praktikum (44.5 Menit): <strong>{SESSION.notebook_student_path.name}</strong> (6 Langkah &middot; 8 # TODO)
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S41–S47: HANDS-ON VISUAL-FIRST (1.0 + 6×~6.7 = 41.0m + 3.5m = 44.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="BAB 6 &middot; HANDS-ON NOTEBOOK PIPELINE DATA",
            title="Membangun Pipeline Data<br/>End-to-End pada Foto Frozen",
            description="Kita mempraktikkan langsung ke-5 tahap Data Preparation Pipeline pada dataset proyek nyata di Google Colab / VS Code secara bertahap dan visual.",
            chips=[
                ("1", "Collection Audit", "Cek corrupt & hash SHA-256"),
                ("2", "Group Split", "Pisah sesi bebas leakage"),
                ("3", "Annotation Check", "Audit kelas & metadata.csv"),
                ("4", "Letterbox & Stats", "Pad 224x224 & stats Train"),
                ("5", "Safe Augment", "Variasi aman Train saja"),
                ("6", "tf.data Ready", "Uji 1 batch siap model!"),
            ],
            footer_label=FOOTER,
            data_title="Cover Hands-On — 6 Langkah Notebook",
            notes="Alokasi waktu: 1.0 menit. Jelaskan peta 6 langkah notebook dan cara menjalankan Setup 3 tahap serta sel Alat Visualisasi Siap Pakai.",
            grid_3x2=True,
            env_strip=f"Notebook: <code>{SESSION.notebook_student_path.name}</code> &nbsp;|&nbsp; Dataset: <code>data/frozen_v1/</code> ({n_tot} foto) &nbsp;|&nbsp; Aturan: <strong>1 Sel = 1 Aksi Sederhana</strong>",
        )
    )

    ho_labels = [
        "1. Audit Koleksi",
        "2. Group Split",
        "3. Cek Anotasi",
        "4. Processing",
        "5. Augmentation",
        "6. tf.data Uji",
    ]
    ho_specs = [
        {
            "step_num": 1,
            "stage_badge": "TAHAP #1 · DATA COLLECTION",
            "title": "Audit Koleksi, File Rusak & Duplikat Hash",
            "color": "blue",
            "mins": 6.5,
            "goal": "Memeriksa seluruh foto di <code>data/frozen_v1/</code> memakai <code>Image.verify()</code> dan hash <code>SHA-256</code> agar bebas file rusak dan duplikat.",
            "bullets": """
              <li><span class="ho-sub-tag"># TODO 1</span><span>Lengkapi penghitungan <code>sha256</code> untuk setiap file valid dalam <code>metadata.csv</code>.</span></li>
              <li><span class="ho-sub-tag green">Assert</span><span>Pastikan jumlah file rusak = <code>0</code> dan duplikat hash = <code>0</code> sebelum lanjut ke Split!</span></li>
            """,
            "code": """# TODO 1: Hitung SHA-256 setiap foto & cek duplikat
def hitung_sha256(path_file):
    h = hashlib.sha256()
    with open(path_file, "rb") as f:
        h.update(f.read())
    return h.hexdigest()""",
            "callout": "<strong>Mengapa pakai Hash?</strong> Dua file bisa bernama berbeda (<code>foto_a.jpg</code> vs <code>salinan.jpg</code>) tapi isi byte-nya 100% identik!",
            "theory_ref": "Slide 07–10",
            "img": "assets/P03/ho_step1_collection.png",
            "cap": f"Grafik jumlah foto bersih per kelas ({n_tot} foto valid).",
            "check": "Terlihat grafik 5 kelas dan pesan <code>0 rusak, 0 duplikat</code>.",
        },
        {
            "step_num": 2,
            "stage_badge": "TAHAP #2 · DATA SPLITTING",
            "title": "Stratified Group Split per Sesi & split_log.csv",
            "color": "red",
            "mins": 6.5,
            "goal": "Membagi data menjadi <code>train / val / test</code> berdasarkan grup <code>sesi_foto</code> (bukan acak per file!) lalu menyimpan <code>split_log.csv</code>.",
            "bullets": """
              <li><span class="ho-sub-tag red"># TODO 2A</span><span>Gunakan pemetaan sesi terkelompok agar satu <code>sesi_foto</code> masuk utuh ke 1 split.</span></li>
              <li><span class="ho-sub-tag green"># TODO 2B</span><span>Verifikasi irisan himpunan sesi antara Train, Val, Test bernilai <code>0</code>!</span></li>
            """,
            "code": """# TODO 2B: Pastikan 0 irisan sesi antara train, val, dan test
irisan_tr_te = set(df_split[df_split.split=='train']['sesi_foto']) & \\
               set(df_split[df_split.split=='test']['sesi_foto'])
assert len(irisan_tr_te) == 0, "Bocoran sesi terdeteksi!" """,
            "callout": "<strong>Bukti Anti-Leakage:</strong> Bandingkan hasil <code>Group Split (0 bocor)</code> vs <code>Naive Random (7/7 sesi bocor)</code>!",
            "theory_ref": "Slide 13–17",
            "img": "assets/P03/ho_step2_group_split.png",
            "cap": f"Distribusi Train ({gc['train']}) / Val ({gc['val']}) / Test ({gc['test']}) dengan 0 irisan sesi.",
            "check": "Semua <code>assert len(irisan) == 0</code> lolos dan <code>split_log.csv</code> tersimpan di <code>results/</code>.",
        },
        {
            "step_num": 3,
            "stage_badge": "TAHAP #3 · DATA ANNOTATION",
            "title": "Validasi Konsistensi Label & metadata.csv",
            "color": "green",
            "mins": 6.5,
            "goal": "Menguji apakah seluruh label kelas cocok dengan daftar kanonik <code>CLASS_NAMES</code> dan memetakan matriks <code>kelas &times; kondisi</code>.",
            "bullets": """
              <li><span class="ho-sub-tag green"># TODO 3</span><span>Normalisasi teks kelas (<code>.str.strip().str.lower()</code>) &amp; cek tidak ada kelas asing.</span></li>
              <li><span class="ho-sub-tag">Visual</span><span>Cetak tabel 5 karakter &times; kondisi <code>polos/ramai</code>.</span></li>
            """,
            "code": """# TODO 3: Pastikan seluruh label masuk ke CLASS_NAMES kanonik
label_bersih = df_split["kelas"].astype(str).str.strip().str.lower()
assert set(label_bersih.unique()) == set(CLASS_NAMES)""",
            "callout": "<strong>Pencegahan Bug Senyap:</strong> Cukup 1 typo seperti <code>'Elza'</code> bisa membuat Keras salah menghitung jumlah output kelas!",
            "theory_ref": "Slide 20–22",
            "img": "assets/P03/ho_step3_annotation.png",
            "cap": "Heatmap audit 5 kelas x 2 kondisi dari metadata.csv.",
            "check": "Heatmap 5&times;2 tampil rapi dan validasi label kanonik lolos 100%.",
        },
        {
            "step_num": 4,
            "stage_badge": "TAHAP #4 · DATA PROCESSING",
            "title": "EXIF, Letterbox 224x224 & Statistik Train-Only",
            "color": "yellow",
            "mins": 7.0,
            "goal": "Mengubah foto menjadi array seragam <code>(224, 224, 3)</code> lewat Letterbox Padding dan menghitung <code>mean/std</code> khusus dari data <code>train</code>.",
            "bullets": """
              <li><span class="ho-sub-tag yellow"># TODO 4A</span><span>Terapkan <code>ImageOps.pad(img, (IMG_SIZE, IMG_SIZE))</code> agar rasio tubuh figur tetap utuh.</span></li>
              <li><span class="ho-sub-tag red"># TODO 4B</span><span>Hitung <code>mean</code> dan <code>std</code> HANYA dari subset <code>split == 'train'</code> (bukan all-data!).</span></li>
            """,
            "code": """# TODO 4B: Hitung rata-rata warna HANYA dari baris train!
df_train_only = df_split[df_split["split"] == "train"]
train_mean = hitung_mean_rgb(df_train_only["file"])""",
            "callout": "<strong>Terlihat Bedanya:</strong> Bandingkan bar hijau (<code>Train Only</code>) vs bar merah (<code>All Bocor</code>) yang mengintip data Test!",
            "theory_ref": "Slide 25–29",
            "img": "assets/P03/ho_step4_processing.png",
            "cap": "Foto Letterbox 224x224 + perbandingan Mean RGB Train-Only vs Bocor.",
            "check": "Shape array tepat <code>(224, 224, 3)</code> dan skala berada pada rentang <code>[-1.0, +1.0]</code>.",
        },
        {
            "step_num": 5,
            "stage_badge": "TAHAP #5 · DATA AUGMENTATION",
            "title": "Membangun Blok Augmentasi Aman (Train Only)",
            "color": "blue",
            "mins": 6.5,
            "goal": "Menyusun <code>keras.Sequential</code> berisi <code>RandomFlip('horizontal')</code>, <code>RandomRotation(0.05)</code>, &amp; <code>RandomContrast(0.15)</code> yang aktif hanya saat training.",
            "bullets": """
              <li><span class="ho-sub-tag"># TODO 5</span><span>Pasang 3 layer augmentasi aman dan uji saat <code>training=True</code> (berubah) vs <code>training=False</code> (identik!).</span></li>
              <li><span class="ho-sub-tag green">Assert</span><span>Uji selisih piksel Val saat <code>training=False</code> harus tepat <code>0.0</code>!</span></li>
            """,
            "code": """# TODO 5: Verifikasi Val/Test tetap identik saat training=False
out_val = augment_aman(batch_x, training=False)
assert np.allclose(batch_x.numpy(), out_val.numpy())""",
            "callout": "<strong>Kunci Keamanan Keras:</strong> Memanggil layer augmentasi dengan <code>training=False</code> menjamin Val &amp; Test selalu steril 0%!",
            "theory_ref": "Slide 33–38",
            "img": "assets/P03/ho_step5_augmentation.png",
            "cap": "Foto Train asli vs Flip Horizontal & variasi kecerahan wajar.",
            "check": "Tampil strip perbandingan aman dan <code>assert np.allclose(...)</code> untuk mode <code>Val/Test</code> lolos.",
        },
        {
            "step_num": 6,
            "stage_badge": "INTEGRASI END-TO-END · tf.data",
            "title": "Merakit Pipeline tf.data Siap Masuk Model (.fit)",
            "color": "green",
            "mins": 7.0,
            "goal": "Menggabungkan seluruh tahap menjadi <code>tf.data.Dataset</code> lengkap dengan <code>.cache().prefetch()</code> dan memverifikasi satu batch siap pakai.",
            "bullets": """
              <li><span class="ho-sub-tag green"># TODO 6</span><span>Bangun <code>train_ds</code> lalu ambil 1 batch dan inspeksi shape <code>(B, 224, 224, 3)</code>.</span></li>
              <li><span class="ho-sub-tag">Laporan</span><span>Simpan rangkuman ke <code>results/p03_pipeline_summary.csv</code>.</span></li>
            """,
            "code": """# TODO 6: Ambil 1 batch train_ds dan pastikan shape & skalanya siap fit()
x_batch, y_batch = next(iter(train_ds))
assert x_batch.shape[1:] == (224, 224, 3)""",
            "callout": "<strong>Siap Masuk Training:</strong> Seluruh data Frozen kini bersih, bebas kebocoran, dan siap disambungkan ke CNN/MobileNetV2!",
            "theory_ref": "Slide 30 & 38",
            "img": "assets/P03/ho_step6_pipeline_e2e.png",
            "cap": "1 batch siap training (shape=(B, 224, 224, 3), rentang [-1, +1]).",
            "check": "Notebook solusi dieksekusi dari atas ke bawah dengan 0 error &amp; seluruh <code>assert</code> lolos!",
        },
    ]

    for sp_ho in ho_specs:
        slides.append(
            make_handson_step_slide(
                step_num=sp_ho["step_num"],
                step_labels=ho_labels,
                stage_badge=sp_ho["stage_badge"],
                title=sp_ho["title"],
                kicker=f"HANDS-ON LANGKAH {sp_ho['step_num']}/6 &middot; NOTEBOOK PRAKTIK",
                notebook_name=SESSION.notebook_student_path.name,
                goal_html=sp_ho["goal"],
                bullets_html=sp_ho["bullets"],
                code_snippet=sp_ho["code"],
                callout_html=sp_ho["callout"],
                color=sp_ho["color"],
                footer_label=FOOTER,
                notes=f"Alokasi waktu: {sp_ho['mins']:.1f} menit. Pandu peserta mengisi # TODO langkah {sp_ho['step_num']} dan cocokkan hasil plot visual di bawah kode.",
                theory_ref=sp_ho["theory_ref"],
                output_img=sp_ho["img"],
                output_caption=sp_ho["cap"],
                checklist_html=sp_ho["check"],
            )
        )

    # =========================================================================
    # S48: MINI-CHALLENGE PEMERIKSA KODE PIPELINE (3.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Mini-Challenge — Temukan 4 Kesalahan Kode Data" data-notes="Alokasi waktu: 3.5 menit. Minta peserta menjadi detektif dan menemukan kesalahan di 4 cuplikan kode sebelum masuk Evaluasi Kuis.">
      <div class="hdr-row">
        <div>
          <div class="kicker">TANTANGAN SINGKAT (3.5 MENIT) &middot; DETEKTIF KODE PIPELINE DATA</div>
          <h2>Temukan <span class="hl-red">4 Kesalahan Berbahaya</span> dalam Kode Berikut Ini!</h2>
        </div>
        <button type="button" class="btn-ui bug-rev-btn" onclick="revealAllBugs()" style="background:#C5221F; padding:5px 12px; font-size:10.5px;">Lihat Semua Jawaban</button>
      </div>
      <div class="det-grid">
        <div class="det-card" style="border-top:4px solid #EA4335;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#C5221F; font-size:12.4px;">Kasus #1 &middot; Tahap #2 Data Splitting</strong><span class="pill red" style="font-size:8.8px;">Bocor Foto Beruntun!</span></div>
          <div class="det-code"><pre style="margin:0; font:inherit; white-space:pre-wrap;"><span style="color:#F28B82;">X_tr, X_te = train_test_split(semua_foto,</span>
  <span style="color:#F28B82;">test_size=0.2, shuffle=True)</span></pre></div>
          <div style="font-size:10.6px; color:#5F6368;"><strong>Gejala:</strong> Akurasi Train &amp; Test tinggi di kamar (97%), tapi anjlok saat dicoba di ruangan baru.</div>
          <div class="callout yellow bug-ans" style="font-size:10.6px; padding:6px 9px;"><strong>Kesalahan &amp; Perbaikan:</strong> Membagi acak memecah foto 1 sesi. Pakai <code>StratifiedGroupKFold(..., groups=df["sesi_foto"])</code>!</div>
        </div>
        <div class="det-card" style="border-top:4px solid #FBBC04;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#B06000; font-size:12.4px;">Kasus #2 &middot; Tahap #4 Data Processing</strong><span class="pill yellow" style="font-size:8.8px;">Bocor Statistik!</span></div>
          <div class="det-code"><pre style="margin:0; font:inherit; white-space:pre-wrap;"><span style="color:#FDD663;">mean = np.mean(seluruh_143_foto)</span>
X_tr = (X_tr - mean) / std</pre></div>
          <div style="font-size:10.6px; color:#5F6368;"><strong>Gejala:</strong> Rata-rata kecerahan Test Set diam-diam ikut membentuk rumus normalisasi Train.</div>
          <div class="callout yellow bug-ans" style="font-size:10.6px; padding:6px 9px;"><strong>Kesalahan &amp; Perbaikan:</strong> <code>mean</code> dihitung sebelum Split. Ukur <code>mean = np.mean(X_train_only)</code> setelah Split!</div>
        </div>
        <div class="det-card" style="border-top:4px solid #34A853;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#137333; font-size:12.4px;">Kasus #3 &middot; Tahap #3 Data Annotation</strong><span class="pill green" style="font-size:8.8px;">Salah Ejaan Kelas!</span></div>
          <div class="det-code"><pre style="margin:0; font:inherit; white-space:pre-wrap;">folders = ["anna", <span style="color:#F28B82;">"Elsa", "elsa"</span>, "olaf", "sven"]
ds = image_dataset_from_directory("train/")</pre></div>
          <div style="font-size:10.6px; color:#5F6368;"><strong>Gejala:</strong> Model dirancang untuk 5 kelas (<code>Dense(5)</code>), namun Keras membaca 6 kelas!</div>
          <div class="callout yellow bug-ans" style="font-size:10.6px; padding:6px 9px;"><strong>Kesalahan &amp; Perbaikan:</strong> Linux membedakan huruf besar <code>Elsa/</code> vs <code>elsa/</code>. Jalankan <code>.str.strip().str.lower()</code> &amp; validasi!</div>
        </div>
        <div class="det-card" style="border-top:4px solid #4285F4;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#1A73E8; font-size:12.4px;">Kasus #4 &middot; Tahap #5 Data Augmentation</strong><span class="pill blue" style="font-size:8.8px;">Validasi Tercemar!</span></div>
          <div class="det-code"><pre style="margin:0; font:inherit; white-space:pre-wrap;">val_ds = val_ds.map(lambda x, y:
  (augment_layer(x, <span style="color:#F28B82;">training=True</span>), y))</pre></div>
          <div style="font-size:10.6px; color:#5F6368;"><strong>Gejala:</strong> Nilai Validation Loss melonjak-lonjak acak di setiap epoch walau model tidak belajar.</div>
          <div class="callout yellow bug-ans" style="font-size:10.6px; padding:6px 9px;"><strong>Kesalahan &amp; Perbaikan:</strong> <code>training=True</code> mengubah gambar Val. Ganti menjadi <code>training=False</code> (atau pasang augmentasi hanya pada <code>train_ds</code>)!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S49: COVER EVALUASI (0.5m) + S50–S54: KUIS 5 SOAL BERILUSTRASI (5.0m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="EVALUASI AKHIR &middot; 5 SOAL KILAT PIPELINE DATA",
            title="Uji Pemahaman:<br/>5 Tahap Data Pipeline",
            description="Jawab 5 pertanyaan singkat (1 soal untuk setiap tahap: Collection, Splitting, Annotation, Processing, Augmentation).",
            chips=[
                ("1", "Collection", "Hash & Keragaman Sesi"),
                ("2", "Splitting", "2/3-Way &amp; Group Split"),
                ("3", "Annotation & 4–5", "Kanonik, Letterbox & Augment"),
            ],
            footer_label=FOOTER,
            data_title="Cover Evaluasi Kuis P03",
            notes="Alokasi waktu: 0.5 menit. Pengantar Kuis 5 Soal.",
        )
    )

    quiz_specs = [
        {
            "num": 1,
            "kicker": "KUIS 1/5 &middot; TAHAP DATA COLLECTION",
            "data_title": "Kuis 1/5 — Data Collection",
            "title_html": 'Cek Duplikat <span class="hl-blue">SHA-256 Hash</span>',
            "question_html": "Di folder dataset mentah terdapat dua foto identik <code>IMG_101.jpg</code> dan <code>elsa_cadangan.jpg</code> dengan nama berbeda. Alat tercepat di Data Collection untuk mendeteksinya adalah...",
            "choices": [
                "A. Membandingkan panjang nama filenya.",
                "B. Menghitung sidik jari hash file (SHA-256) — byte identik menghasilkan hash persis sama.",
                "C. Langsung meng-augmentation keduanya dengan Flip Horizontal.",
            ],
            "correct": "B",
            "answer": "<strong>Jawaban: B.</strong> Hash <code>SHA-256</code> mengecek isi byte file sehingga duplikat tetap tertangkap walaupun nama filenya diubah.",
            "vis_q": _qa_vis_box(
                "blue", "DETEKSI FILE KEMBAR BEDA NAMA",
                """<div class="qa-photo-tile" style="border-color:#4285F4;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="IMG_101"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#1A73E8;">IMG_101.jpg</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#4285F4;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="cadangan"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#1A73E8;">elsa_cadangan.jpg</span>
                </div>""",
                "#E8F0FE", "#4285F4",
                "<strong>Pertanyaan:</strong> Kedua file memiliki isi foto &amp; ukuran byte persis sama — alat apa yang menangkapnya seketika?",
            ),
            "vis_a": _qa_vis_box(
                "green", "SIDIK JARI BYTE SHA-256 IDENTIK ✓",
                """<div class="qa-photo-tile" style="border-color:#34A853;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="Original"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#137333; font-weight:700;">Simpan: e80116a6... ✓</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#EA4335; background:#FFF8F7;">
                  <img src="assets/P03/thumb_elsa.jpg" alt="Duplikat"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#C5221F; font-weight:700;">Hapus: e80116a6... ✕</span>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Hasil Audit SHA-256:</strong> Dua file beda nama namun sama byte menghasilkan hash identik sehingga duplikat langsung terdeteksi.",
            ),
            "color": "blue",
        },
        {
            "num": 2,
            "kicker": "KUIS 2/5 &middot; TAHAP DATA SPLITTING",
            "data_title": "Kuis 2/5 — Data Splitting",
            "title_html": 'Mengunci Sesi dengan <span class="hl-red">Group Split</span>',
            "question_html": f"Mengapa pada foto beruntun dari {sp['total_sessions']} sesi pemotretan Frozen kita wajib mengelompokkan berdasarkan <code>sesi_foto</code> saat membagi Train, Val, dan Test?",
            "choices": [
                "A. Agar Train, Val, dan Test tidak berbagi foto yang sangat mirip dari sesi & latar yang sama.",
                "B. Supaya ukuran file JPG otomatis menyusut menjadi 224x224.",
                "C. Supaya semua foto ramai masuk ke Train dan 0 foto ramai di Test.",
            ],
            "correct": "A",
            "answer": "<strong>Jawaban: A.</strong> Memisahkan per <code>sesi_foto</code> (Group Split) mencegah model menghafal latar atau pencahayaan dari sesi yang sama antara data latih (Train) dan data uji (Test).",
            "vis_q": _qa_vis_box(
                "red", f"{sp['total_sessions']} SESI PEMOTRETAN DISNEY FROZEN",
                """<div class="qa-photo-tile" style="border-color:#EA4335;">
                  <img src="assets/P03/thumb_anna.jpg" alt="S4"/>
                  <span style="font-family:var(--font-code); font-size:8.8px;">S04 Polos</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#EA4335;">
                  <img src="assets/P03/thumb_elsa_ramai.jpg" alt="S1"/>
                  <span style="font-family:var(--font-code); font-size:8.8px;">S01 Ramai</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#EA4335;">
                  <img src="assets/P03/thumb_olaf.jpg" alt="S7"/>
                  <span style="font-family:var(--font-code); font-size:8.8px;">S07 Redup</span>
                </div>""",
                "#FCE8E6", "#EA4335",
                "<strong>Pertanyaan:</strong> Mengapa foto-foto dari 1 sesi pemotretan tidak boleh diacak bebas ke Train dan Test sekaligus?",
            ),
            "vis_a": _qa_vis_box(
                "green", "1 SESI UTUH = 1 WILAYAH SPLIT (0 BOCOR ✓)",
                f"""<div class="qa-photo-tile" style="border-color:#4285F4; background:#F8FAFF;">
                  <img src="assets/P03/thumb_anna.jpg" alt="Train"/>
                  <span style="font-family:var(--font-code); font-size:8.8px; color:#1A73E8; font-weight:700;">TRAIN ({gc['train']} Foto)</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#FBBC04; background:#FFFDF5;">
                  <img src="assets/P03/thumb_olaf.jpg" alt="Val"/>
                  <span style="font-family:var(--font-code); font-size:8.8px; color:#B06000; font-weight:700;">VAL ({gc['val']} Foto)</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7;">
                  <img src="assets/P03/thumb_elsa_ramai.jpg" alt="Test"/>
                  <span style="font-family:var(--font-code); font-size:8.8px; color:#137333; font-weight:700;">TEST ({gc['test']} Foto)</span>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Group Split Terverifikasi:</strong> <code>shared_sessions == 0</code> — Test Set menguji model di sesi &amp; pencahayaan yang benar-benar asing.",
            ),
            "color": "red",
        },
        {
            "num": 3,
            "kicker": "KUIS 3/5 &middot; TAHAP DATA ANNOTATION",
            "data_title": "Kuis 3/5 — Data Annotation",
            "title_html": 'Memilih Format <span class="hl-green">Anotasi Tepat</span>',
            "question_html": "Proyek utama kita hanya ingin menebak <strong>siapa satu karakter yang ada di foto</strong> (Anna/Elsa/Christoph/Olaf/Sven), bukan mencari koordinat kotak. Jenis anotasi yang paling efisien adalah...",
            "choices": [
                "A. Segmentation Mask poligon piksel per piksel.",
                "B. Image Classification: 1 label kelas per foto (folder-per-class + metadata.csv).",
                "C. 3D Point-Cloud LiDAR.",
            ],
            "correct": "B",
            "answer": "<strong>Jawaban: B.</strong> Proyek kita adalah klasifikasi multi-kelas tunggal per gambar; folder per kelas + tabel <code>metadata.csv</code> sudah tepat tanpa biaya anotasi kotak/mask.",
            "vis_q": _qa_vis_box(
                "green", "TUGAS PROYEK FROZEN: TEBAK 1 KARAKTER / FOTO",
                """<div class="qa-photo-tile" style="border-color:#34A853;">
                  <img src="assets/P03/thumb_christoph.jpg" alt="Christoph"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#137333;">Siapa karakter di foto ini?</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#DADCE0; background:#FAFBFD; justify-content:center; padding:10px;">
                  <div style="font-family:var(--font-code); font-size:10px; line-height:1.7; text-align:left;">
                    <div>1. Mask Poligon?</div>
                    <div>2. BBox [x,y,w,h]?</div>
                    <div>3. Label Kelas + CSV?</div>
                  </div>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Prinsip Anotasi:</strong> Pilih jenis anotasi paling ringan yang sudah cukup menjawab tujuan model.",
            ),
            "vis_a": _qa_vis_box(
                "green", "IMAGE CLASSIFICATION: 1 LABEL KELAS / FOTO ✓",
                """<div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7;">
                  <img src="assets/P03/thumb_christoph.jpg" alt="Christoph"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#137333; font-weight:700;">label = 'christoph' ✓</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7; justify-content:center; padding:10px;">
                  <div style="font-family:var(--font-code); font-size:10px; line-height:1.6; text-align:left; color:#137333;">
                    <div><strong>split/train/christoph/</strong></div>
                    <div>+ baris <code>metadata.csv</code></div>
                    <div style="color:#202124; margin-top:4px;">Hemat waktu &amp; 100% sesuai tugas klasifikasi!</div>
                  </div>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Efisien &amp; Baku:</strong> Gunakan folder per kelas + tabel atribut (<code>polos</code> / <code>ramai</code>) untuk audit.",
            ),
            "color": "green",
        },
        {
            "num": 4,
            "kicker": "KUIS 4/5 &middot; TAHAP DATA PROCESSING",
            "data_title": "Kuis 4/5 — Data Processing",
            "title_html": 'Menjaga Proporsi lewat <span class="hl-yellow">Letterbox</span>',
            "question_html": "Foto kamera HP berukuran <code>567&times;768</code> (portrait 3:4). Jika kita paksa resize langsung ke <code>224&times;224</code> tanpa menjaga rasio aspek (<em>Stretch</em>), apa yang terjadi vs memakai <strong>Letterbox Padding</strong>?",
            "choices": [
                "A. Stretch membuat figur tampak melebar/gepeng; Letterbox Padding mempertahankan proporsi asli figur.",
                "B. Letterbox Padding membuang 50% warna biru dari gambar.",
                "C. Keduanya selalu menghasilkan matriks piksel yang identik.",
            ],
            "correct": "A",
            "answer": "<strong>Jawaban: A.</strong> <code>ImageOps.pad</code> (Letterbox) menjaga rasio panjang-lebar asli figurin agar bentuk tubuh &amp; kepala karakter tidak terdistorsi.",
            "vis_q": _qa_vis_box(
                "yellow", "567x768 (3:4) &rarr; TARGET INPUT 224x224 (1:1)",
                """<div class="qa-photo-tile" style="border-color:#FBBC04;">
                  <img src="assets/P03/thumb_sven.jpg" alt="Sven 3:4"/>
                  <span style="font-family:var(--font-code); font-size:9px;">Asli 3:4 Portrait</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#EA4335;">
                  <div style="width:148px; height:148px; margin:auto; border-radius:7px; overflow:hidden;">
                    <img src="assets/P03/thumb_sven.jpg" alt="Stretch" style="width:100%; height:100%; object-fit:fill; transform:scaleX(1.18);"/>
                  </div>
                  <span style="font-family:var(--font-code); font-size:9px; color:#C5221F;">Dipaksa 1:1 (Stretch)?</span>
                </div>""",
                "#FEF7E0", "#FBBC04",
                "<strong>Pertanyaan:</strong> Bandingkan bentuk tubuh Sven ketika ditarik paksa vs diberi bingkai Letterbox.",
            ),
            "vis_a": _qa_vis_box(
                "green", "LETTERBOX PADDING: PROPORSI ASLI UTUH ✓",
                """<div class="qa-photo-tile" style="border-color:#EA4335; background:#FFF8F7;">
                  <div style="width:148px; height:148px; margin:auto; border-radius:7px; overflow:hidden;">
                    <img src="assets/P03/thumb_sven.jpg" alt="Stretch" style="width:100%; height:100%; object-fit:fill; transform:scaleX(1.18);"/>
                  </div>
                  <span style="font-family:var(--font-code); font-size:9px; color:#C5221F;">Stretch ✕ (Melebar/Gepeng)</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7;">
                  <div style="width:100%; flex:1; background:#D7D7D7; display:flex; align-items:center; justify-content:center; border-radius:7px; overflow:hidden;">
                    <img src="assets/P03/thumb_sven.jpg" alt="Letterbox" style="width:72%; height:100%; object-fit:cover;"/>
                  </div>
                  <span style="font-family:var(--font-code); font-size:9px; color:#137333; font-weight:700;">Letterbox ✓ (+28px tepi)</span>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Fungsi <code>ImageOps.pad(im, (224,224))</code>:</strong> Menyamakan tensor ke 224&times;224 sambil menjaga bentuk anatomi figurin 100% utuh.",
            ),
            "color": "yellow",
        },
        {
            "num": 5,
            "kicker": "KUIS 5/5 &middot; TAHAP DATA AUGMENTATION",
            "data_title": "Kuis 5/5 — Data Augmentation",
            "title_html": 'Kapan <span class="hl-blue">Augmentation</span> Boleh Menyala?',
            "question_html": "Saat melatih model klasifikasi Frozen, Data Augmentation (Flip Horizontal, Rotasi ringan, Brightness) hanya boleh menyala pada ...",
            "choices": [
                "A. Train Set, Validation Set, dan Test Set sekaligus.",
                "B. Test Set saja supaya nilai evaluasi akhir naik.",
                "C. Train Set saja; Validation dan Test Set harus 0% (bersih asli).",
            ],
            "correct": "C",
            "answer": "<strong>Jawaban: C.</strong> Validation dan Test Set wajib mencerminkan foto asli kamera tanpa manipulasi sintetis agar evaluasi performa jujur &amp; dapat dipercaya.",
            "vis_q": _qa_vis_box(
                "blue", "POSISI DATA AUGMENTATION DI PIPELINE",
                """<div class="qa-photo-tile" style="border-color:#4285F4;">
                  <img src="assets/P03/thumb_olaf.jpg" alt="Olaf Aug" style="transform:scaleX(-1) rotate(8deg);"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#1A73E8;">Diubah (training=True)</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#DADCE0;">
                  <img src="assets/P03/thumb_olaf.jpg" alt="Olaf Murni"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#5F6368;">Murni Asli (training=False)</span>
                </div>""",
                "#E8F0FE", "#4285F4",
                "<strong>Pertanyaan:</strong> Bagian split mana (<code>Train</code> / <code>Val</code> / <code>Test</code>) yang boleh menerima gambar teracak?",
            ),
            "vis_a": _qa_vis_box(
                "green", "TRAIN ONLY (training=True) &middot; VAL &amp; TEST = 0% ✓",
                """<div class="qa-photo-tile" style="border-color:#34A853; background:#F5FBF7;">
                  <img src="assets/P03/thumb_olaf.jpg" alt="Train" style="transform:scaleX(-1) rotate(8deg);"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#137333; font-weight:700;">TRAIN: Nyala ✓</span>
                </div>
                <div class="qa-photo-tile" style="border-color:#4285F4; background:#F8FAFF;">
                  <img src="assets/P03/thumb_olaf.jpg" alt="Val/Test"/>
                  <span style="font-family:var(--font-code); font-size:9px; color:#1A73E8; font-weight:700;">VAL &amp; TEST: 0% Asli ✓</span>
                </div>""",
                "#E6F4EA", "#34A853",
                "<strong>Evaluasi Objektif:</strong> Hanya data latih yang diperkaya variasi acak; data uji wajib murni foto kamera sebenarnya!",
            ),
            "color": "blue",
        },
    ]
    for q in quiz_specs:
        slides.append(
            make_qa_slide(
                qa_id=f"quiz-p03-{q['num']}",
                qa_num=q["num"],
                kicker=q["kicker"],
                title_html=q["title_html"],
                question_html=q["question_html"],
                choices=q["choices"],
                answer_html=q["answer"],
                vis_q_html=q["vis_q"],
                vis_a_html=q["vis_a"],
                footer_label=FOOTER,
                notes=f"Alokasi waktu: 1.0 menit. Kuis {q['num']}/5: ajak peserta memilih opsi A/B/C sebelum buka jawaban.",
                bar_color=q["color"],
                correct_choice=q["correct"],
                data_title=q["data_title"],
                quiz_progress_idx=q["num"],
                quiz_total=5,
            )
        )

    # =========================================================================
    # S55: KAMUS ISTILAH (1.5m)
    # =========================================================================
    slides.append(
        make_glossary_slide(
            kicker="KAMUS ISTILAH INTI &middot; P03 DATA PIPELINE",
            title_html='Kamus <span class="hl-blue">18 Istilah Inti</span> Data Preparation',
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.5 menit. Tunjukkan peserta dapat mencari istilah dan melompat ke nomor slide aslinya.",
            root_id="dict-p03",
            groups=[
                {
                    "ch": "b1",
                    "color": "b1",
                    "col": "left",
                    "label": "1. Collection & 2. Splitting",
                    "heading": "Tahap 1–2: Data Collection &amp; Data Splitting",
                    "grow": True,
                    "items": [
                        ("Data Collection", "Mengumpulkan foto dari sumber legal (kamera sendiri, publik, API, sintetik) &amp; audit corrupt.", 7, "collection sumber data"),
                        ("SHA-256 Hash", "Sidik jari digital unik tiap file; mendeteksi foto kembar meski namanya diubah.", 8, "sha256 hash duplikat"),
                        ("2-Way vs 3-Way Split", "Pembagian Train/Test (80:20) vs Train/Val/Test (70:20:10, 70:15:15, 98:1:1) sesuai tugas.", 13, "2 way 3 way split rasio"),
                        ("Stratified Split", "Membagi data dengan menjaga imbangan proporsi tiap kelas tetap adil.", 14, "stratified seimbang"),
                        ("Group Split", "Mengunci foto satu sesi pemotretan utuh ke satu wilayah split saja.", 14, "group split sesi"),
                        ("Time-Based &amp; K-Fold", "Split urut waktu vs putaran K lipatan evaluasi pada dataset kecil.", 14, "time k-fold cv"),
                        ("Train / Val / Test", "Melatih bobot (Train), menyetel hyperparameter (Val), &amp; evaluasi akhir 1&times; (Test).", 15, "train val test split"),
                        ("Data Leakage", "Kebocoran informasi data evaluasi (Test/Val) ke proses latihan Train Set.", 4, "data leakage bocor"),
                        ("split_log.csv", "Catatan pengunci posisi tiap foto dan seed acak agar split bisa diulang identik.", 17, "split_log reproducible"),
                    ],
                },
                {
                    "ch": "b2",
                    "color": "b2",
                    "col": "right",
                    "label": "3. Annotation & 4–5. Processing/Aug",
                    "heading": "Tahap 3–5: Annotation, Processing &amp; Augmentation",
                    "grow": True,
                    "items": [
                        ("Data Annotation", "Memberi label target seragam (Klasifikasi folder+CSV, BBox, atau Mask).", 20, "annotation label"),
                        ("Bounding Box &amp; IoU", "Kotak rapat <code>[x,y,w,h]</code> untuk Detection; kesepakatan kotak antar-anotator.", 20, "bounding box iou"),
                        ("Segmentation Mask", "Penandaan piksel-per-piksel tepat pada kontur bentuk objek tanpa menyentuh latar.", 20, "segmentation mask"),
                        ("EXIF &amp; Ruang RGB", "Meluruskan orientasi foto HP &amp; mengunci urutan warna RGB 3 kanal.", 26, "exif rgb bgr opencv"),
                        ("Letterbox Padding", "Mengecilkan gambar sesuai rasio asli dengan bingkai tepi netral agar tidak gepeng.", 27, "letterbox padding resize"),
                        ("Rescaling &amp; Z-Score", "Menyamakan rentang piksel (<code>[0..1]</code>, <code>[-1,+1]</code>, atau <code>mean/std</code> Train-only).", 28, "normalization zscore rescaling"),
                        ("tf.data &amp; Prefetch", "Menyusun tensor batch <code>(B,224,224,3)</code> paralel di CPU selagi GPU melatih.", 30, "tf.data cache prefetch"),
                        ("Horizontal vs Vertical Flip", "Pantul kiri-kanan (aman Frozen) vs balik atas-bawah (hanya untuk mikroskop/satelit).", 34, "flip horizontal vertical"),
                        ("Brightness, Hue &amp; Cutout", "Variasi cahaya &amp; simulasi oklusi aman, vs bahaya geser Hue ekstrem pada gaun Elsa.", 36, "brightness contrast hue cutout blur"),
                    ],
                },
            ],
        )
    )

    # =========================================================================
    # S56: 3 POIN UTAMA (2.0m) + S57: CLOSING (1.0m) + S58–S59: REFERENSI (0.0m)
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P03",
            title_html='3 Poin Utama <span class="hl-blue">Data Preparation Pipeline</span>',
            kicker="RANGKUMAN SESI &middot; P03",
            pillars=[
                {
                    "bar": "blue",
                    "badge": "URUTAN BAKU 5 TAHAP",
                    "title": "Alur Anti-Leakage",
                    "bullets": [
                        "<strong>Collection &rarr; Splitting &rarr; Annotation &rarr; Processing &rarr; Augmentation</strong>.",
                        "Pilih skema 2 atau 3 split &amp; kunci <strong>Group Split di Tahap #2</strong> sebelum olah skala atau augmentasi.",
                    ],
                    "strip_html": "<span>Collect</span><span>&rarr;</span><span>Split</span><span>&rarr;</span><span>Label</span><span>&rarr;</span><span>Proc</span><span>&rarr;</span><strong>Aug</strong>",
                    "foot_cls": "blue",
                    "foot_html": f"Terbukti di Frozen: {sp['group_shared_sessions']} sesi bocor!",
                },
                {
                    "bar": "yellow",
                    "badge": "KESERAGAMAN &amp; KRITERIA",
                    "title": "Label &amp; Processing Tepat",
                    "bullets": [
                        "Kriteria anotasi konsisten (<code>CLASS_NAMES</code> huruf kecil + <code>metadata.csv</code> / BBox rapat).",
                        "Processing satu per satu: <strong>EXIF/RGB &rarr; Letterbox 224&times;224 &rarr; Skala Train-Only &rarr; tf.data</strong>.",
                    ],
                    "strip_html": "<span>EXIF</span><span>&rarr;</span><span>Pad 224</span><span>&rarr;</span><strong>Data Train Saja</strong>",
                    "foot_cls": "yellow",
                    "foot_html": "Keluaran: split_log.csv &amp; angka [-1, +1]",
                },
                {
                    "bar": "green",
                    "badge": "SIAP TRAINING",
                    "title": "Data Augmentation Realistis",
                    "bullets": [
                        "Terapkan variasi realistis (<em>Flip H, Rotasi ±12°, Brightness, Cutout</em>) hanya saat <code>training=True</code>.",
                        "Hindari Flip Vertikal atau geser Hue ekstrem agar ciri khas Frozen tidak rusak; Val/Test murni 0%.",
                    ],
                    "strip_html": "<span>Train: Nyala ✓</span><span>&nbsp;|&nbsp;</span><strong style='color:#137333;'>Val/Test: 0% Asli ✓</strong>",
                    "foot_cls": "green",
                    "foot_html": "Siap masuk latihan model CNN / MobileNetV2!",
                },
            ],
            banner_left_html='<strong style="color:#137333;">&#10003; P03 Selesai!</strong> &nbsp;&middot;&nbsp; Kamus Istilah: <strong style="color:#1A73E8;">Slide 55</strong> &nbsp;&middot;&nbsp; Referensi: <strong style="color:#B06000;">Slide 58–59</strong>',
            banner_quote="&ldquo;Model deep learning yang hebat selalu dibangun di atas pipeline data yang bersih, adil, dan bebas bocor.&rdquo;",
            footer_label=FOOTER,
            notes="Alokasi waktu: 2.0 menit. Rangkum 3 poin utama sebelum Closing.",
        )
    )

    slides.append(
        make_closing_slide(
            session_id="P03",
            status_badge="&#10003; Pipeline Data 5 Tahap Tuntas",
            headline_html='<span style="color:#1A73E8;">Data Bersih &amp; Bebas Leakage</span> adalah kunci utama sebelum <span style="color:#137333;">melatih arsitektur CNN terbaik</span>!',
            subtext_html='Terima kasih sudah mengikuti sesi <strong style="color:#202124;">P03 — Data Preparation Pipeline</strong>. Data proyek Frozen kini siap masuk tahap pemodelan berikutnya!',
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Tutup sesi P03 dan arahkan peserta meninjau materi referensi bila ingin mendalami.",
        )
    )

    # S58–S59: 2 SLIDE REFERENSI MATERI (0.0m)
    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 1 (COLLECTION, SPLITTING &amp; LEAKAGE)",
            title_html='Referensi Resmi: <span class="hl-blue">Data Splits, Anti-Leakage &amp; Pengolahan Citra</span>',
            cards=[
                {
                    "num": 1,
                    "title": "Google Machine Learning Crash Course — Datasets & Splits [CEK LINK]",
                    "url": "https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets",
                    "tag": "Panduan Inti",
                    "desc": "Penjelasan ramah pemula mengenai peran Training, Validation, dan Test Set serta pencegahan kebocoran.",
                    "ctx": "Bab 2 · Splitting (S13–S18)",
                    "accent": "acc-blue",
                    "featured": True,
                },
                {
                    "num": 2,
                    "title": "Scikit-learn — StratifiedGroupKFold Documentation [CEK LINK]",
                    "url": "https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html",
                    "tag": "Dokumentasi",
                    "tag_cls": "code",
                    "desc": "Referensi resmi metode pembagian data yang menjaga proporsi kelas sekaligus mengunci grup sesi foto.",
                    "ctx": "Bab 2 · Group Split (S14–S17)",
                    "accent": "acc-red",
                },
                {
                    "num": 3,
                    "title": "Kapoor & Narayanan (Patterns, 2023) — Leakage in ML Science [CEK LINK]",
                    "url": "https://www.sciencedirect.com/science/article/pii/S2666389923001599",
                    "tag": "Artikel",
                    "tag_cls": "doc",
                    "desc": "Pembahasan ilmiah tentang berbagai jebakan Data Leakage (pre-split normalization & duplikat) yang merusak riset.",
                    "ctx": "Bab 2 & 4 (S15, S31)",
                    "accent": "acc-yellow",
                    "num_cls": "dark",
                },
                {
                    "num": 4,
                    "title": "Pillow Documentation — ImageOps.pad & exif_transpose [CEK LINK]",
                    "url": "https://pillow.readthedocs.io/en/stable/reference/ImageOps.html",
                    "tag": "Dokumentasi",
                    "tag_cls": "code",
                    "desc": "Rujukan teknis koreksi orientasi kamera HP dan resize proporsional (Letterbox Padding) tanpa merusak aspek rasio.",
                    "ctx": "Bab 4 · Processing (S26–S27)",
                    "accent": "acc-green",
                },
                {
                    "num": 5,
                    "title": "OpenCV Python Tutorials — Image Processing Basics [CEK LINK]",
                    "url": "https://docs.opencv.org/4.x/d2/d96/tutorial_py_table_of_contents_imgproc.html",
                    "tag": "Tutorial",
                    "desc": "Panduan konsep ruang warna RGB/BGR, histogram kecerahan, dan transformasi geometris pada gambar.",
                    "ctx": "Bab 1 & 4 (S08, S26)",
                    "accent": "acc-blue",
                },
                {
                    "num": 6,
                    "title": "Roboflow Blog — How to Train MobileNetV2 on Custom Dataset",
                    "url": "https://roboflow.com/blog/how-to-train-mobilenetv2-on-a-custom-dataset",
                    "tag": "Praktik CV",
                    "desc": "Contoh alur anotasi, pembagian dataset kustom, hingga persiapan training klasifikasi gambar nyata.",
                    "ctx": "Bab 3 & Hands-On (S20–S47)",
                    "accent": "acc-green",
                },
            ],
            route_title="Rute Belajar Mandiri (Tahap 1–4):",
            route_steps=[
                ("#1A73E8", "1. Konsep Split:", "Baca panduan Google ML Crash Course agar paham fungsi Validation vs Test Set."),
                ("#C5221F", "2. Anti-Leakage:", "Pelajari daftar cek kebocoran data pada artikel Kapoor & Narayanan."),
                ("#137333", "3. Implementasi:", "Coba fungsi ImageOps.pad & exif_transpose di notebook Colab Frozen."),
            ],
            footer_label=FOOTER,
            notes="Alokasi waktu: 0.0 menit. Referensi tambahan untuk belajar mandiri (Collection, Splitting, Annotation, Processing).",
            data_title="Referensi Materi — Bagian 1",
        )
    )

    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 2 (TF.DATA, PREPROCESSING &amp; AUGMENTATION)",
            title_html='Referensi Resmi: <span class="hl-green">Pipeline tf.data</span> &amp; <span class="hl-blue">Data Augmentation</span>',
            cards=[
                {
                    "num": 1,
                    "title": "TensorFlow Tutorials — Data Augmentation [CEK LINK]",
                    "url": "https://www.tensorflow.org/tutorials/images/data_augmentation",
                    "tag": "Tutorial Resmi",
                    "desc": "Panduan resmi Keras preprocessing layers (RandomFlip, RandomRotation, RandomZoom) dan aturan Train-Only.",
                    "ctx": "Bab 5 · Augmentasi (S33–S38)",
                    "accent": "acc-blue",
                    "featured": True,
                },
                {
                    "num": 2,
                    "title": "TensorFlow Tutorials — Load and Preprocess Images [CEK LINK]",
                    "url": "https://www.tensorflow.org/tutorials/load_data/images",
                    "tag": "Tutorial Resmi",
                    "desc": "Penggunaan image_dataset_from_directory, batching, cache(), dan prefetch(AUTOTUNE) agar loading cepat.",
                    "ctx": "Bab 4 · tf.data (S30, S47)",
                    "accent": "acc-green",
                },
                {
                    "num": 3,
                    "title": "Keras Guides — Working with Preprocessing Layers [CEK LINK]",
                    "url": "https://keras.io/guides/preprocessing_layers/",
                    "tag": "Panduan Keras",
                    "tag_cls": "code",
                    "desc": "Cara menyematkan Rescaling & Augmentation langsung ke model Keras dengan aman pada mode inferensi.",
                    "ctx": "Bab 4–5 (S28, S33)",
                    "accent": "acc-yellow",
                    "num_cls": "dark",
                },
                {
                    "num": 4,
                    "title": "TensorFlow — Transfer Learning & Fine-tuning (Bahasa Indonesia)",
                    "url": "https://www.tensorflow.org/tutorials/images/transfer_learning?hl=id",
                    "tag": "Jembatan Lanjut",
                    "desc": "Bagaimana dataset hasil pipeline kita dipakai melatih MobileNetV2 pada sesi berikutnya.",
                    "ctx": "Lanjutan Pipeline (S47)",
                    "accent": "acc-blue",
                },
                {
                    "num": 5,
                    "title": "3Blue1Brown — But What is a Neural Network? (Grid Piksel)",
                    "url": "https://www.youtube.com/watch?v=aircAruvnKk",
                    "tag": "Video Dasar",
                    "desc": "Menyegarkan kembali pemahaman mengapa citra harus berbentuk matriks angka seragam sebelum masuk layer.",
                    "ctx": "Dasar Piksel (S27–S28)",
                    "accent": "acc-red",
                },
                {
                    "num": 6,
                    "title": "Coursera (DeepLearning.AI) — Convolutional Neural Networks Week 1",
                    "url": "https://www.coursera.org/learn/convolutional-neural-networks",
                    "tag": "Kursus",
                    "desc": "Penjelasan lengkap bagaimana layer awal CNN membaca tepi & warna hasil normalisasi pipeline.",
                    "ctx": "Lanjutan CV (S29)",
                    "accent": "acc-green",
                },
            ],
            route_title="Rute Belajar Mandiri (Tahap 4–5):",
            route_steps=[
                ("#1A73E8", "1. Data Pipeline:", "Praktekkan image_dataset_from_directory + .cache().prefetch() di tutorial TensorFlow."),
                ("#B06000", "2. Preprocessing Layer:", "Pahami perbedaan perilaku layer augmentasi pada training=True vs training=False."),
                ("#137333", "3. Proyek Frozen:", "Terapkan aturan Train-only pada folder split/train/ di notebook P03."),
            ],
            footer_label=FOOTER,
            notes="Alokasi waktu: 0.0 menit. Referensi tambahan untuk tf.data dan Data Augmentation.",
            data_title="Referensi Materi — Bagian 2",
        )
    )

    return "\n".join(slides)


def build_extra_js(d: dict) -> str:
    data_js = json.dumps(d)
    return f"""
    const P03_DATA = {data_js};

    function _syncCards(selector, activeIdx, colorCls) {{
      document.querySelectorAll(selector).forEach((el, i) => {{
        el.classList.remove('sync-on', 'sync-dim', 'sync-blue', 'sync-yellow', 'sync-green', 'sync-red');
        if (i === activeIdx) el.classList.add('sync-on', colorCls);
        else el.classList.add('sync-dim');
      }});
    }}

    function _selectChips(prefix, cls) {{
      document.querySelectorAll('#' + prefix + '-chip-row [data-' + prefix + 'cls]').forEach((b) => {{
        b.classList.toggle('active', b.getAttribute('data-' + prefix + 'cls') === cls);
      }});
    }}

    function _stopAllP03Timers() {{
      _stopColTimer();
      _stopSplitTimer();
      _stopAnnTimer();
      _stopProcTimer();
      _stopAugTimer();
    }}

    // =========================================================================
    // SIMULATOR #1 (Slide 08): Collection Audit (.ds-chip + <canvas> + .sync-card)
    // =========================================================================
    const colState = {{ mode: 'ideal', ch: 'elsa', timer: null, raf: null, phase: 0 }};
    function _drawColCanvas() {{
      const cv = document.getElementById('col-scan-canvas');
      if (!cv) return;
      const ctx = cv.getContext('2d');
      const W = cv.width, H = cv.height;
      ctx.clearRect(0, 0, W, H);
      ctx.fillStyle = '#F8F9FA';
      ctx.fillRect(0, 0, W, H);

      const m = colState.mode;
      const stages = ['verify()', 'SHA-256', 'EXIF', 'Polos/Ramai'];
      const stCol = m === 'ideal' ? ['#34A853','#34A853','#34A853','#34A853']
        : (m === 'burst' ? ['#34A853','#EA4335','#34A853','#FBBC04']
        : (m === 'exif' ? ['#34A853','#34A853','#EA4335','#34A853']
        : ['#34A853','#34A853','#34A853','#EA4335']));

      const bx = 28, bw = 104, gap = 20;
      for (let i = 0; i < 4; i++) {{
        const x = bx + i * (bw + gap);
        if (i < 3) {{
          ctx.strokeStyle = '#9AA0A6'; ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(x + bw, H / 2); ctx.lineTo(x + bw + gap, H / 2); ctx.stroke();
        }}
        ctx.fillStyle = '#FFFFFF';
        ctx.strokeStyle = stCol[i]; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.roundRect(x, 8, bw, H - 16, 8); ctx.fill(); ctx.stroke();
        ctx.fillStyle = stCol[i];
        ctx.font = 'bold 11px "Roboto Mono", monospace';
        ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText(stages[i], x + bw / 2, H / 2);
      }}
      // Moving pulse packet across pipeline
      const px = bx + ((colState.phase % 460));
      ctx.fillStyle = m === 'ideal' ? 'rgba(52,168,83,0.85)' : 'rgba(234,67,53,0.85)';
      ctx.beginPath(); ctx.arc(px, H / 2, 5.5, 0, Math.PI * 2); ctx.fill();
    }}
    function _stopColTimer() {{
      if (colState.timer) {{ clearInterval(colState.timer); colState.timer = null; }}
      if (colState.raf) {{ cancelAnimationFrame(colState.raf); colState.raf = null; }}
      const pb = document.getElementById('col-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play Audit'; pb.classList.remove('playing'); }}
    }}
    function _renderColSim() {{
      const m = colState.mode;
      const ch = colState.ch;
      const CH = ch.charAt(0).toUpperCase() + ch.slice(1);
      _selectChips('col', ch);
      document.querySelectorAll('#col-mode-bar [data-colmode]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.colmode !== m);
      }});
      const pPolos = 'assets/P03/thumb_' + ch + '.jpg';
      const pRamai = 'assets/P03/thumb_' + ch + '_ramai.jpg';
      const configs = {{
        ideal: {{
          score: 'Skor Koleksi: 95/100 ✓', scoreCls: 'loc-pill', scoreSt: 'background:#E6F4EA; color:#137333; border-color:#A8DAB5;',
          hashPill: 'SHA-256 Unik ✓', hashCls: 'pill blue',
          ttl: 'Sampel Multi-Sesi Sehat (' + CH + ')',
          calloutCls: 'callout green',
          diag: '<strong>Sehat:</strong> Foto ' + CH + ' dari beberapa sesi berbeda, arah EXIF tegak, latar polos &amp; ramai lengkap, SHA-256 100% unik.',
          cli: 'cek_koleksi("' + ch + '") -> ' + P03_DATA.class_counts[ch] + ' valid | 0 rusak | 0 duplikat ✓',
          syncIdx: 3, syncCol: 'sync-green',
          photos: [
            [pPolos, ch + '_S01 (Polos)', 'scale(1)', '#34A853'],
            [pRamai, ch + '_S02 (Ramai)', 'scale(1)', '#34A853'],
            [pRamai, ch + '_S05 (Redup)', 'brightness(0.88)', '#34A853'],
          ],
          checks: [
            ['A. File Rusak (Image.verify)', '0 File Rusak ✓', 'green'],
            ['B. Duplikat (SHA-256)', '0 Kembar ✓', 'green'],
            ['C. Arah Putar EXIF', 'Tegak 100% ✓', 'green'],
            ['D. Latar Polos & Ramai', 'Seimbang ✓', 'green'],
          ],
        }},
        burst: {{
          score: 'Skor Koleksi: 42/100 ✕', scoreCls: 'loc-pill', scoreSt: 'background:#FCE8E6; color:#C5221F; border-color:#F6AEA9;',
          hashPill: '2 Duplikat SHA-256!', hashCls: 'pill red',
          ttl: 'Masalah: Duplikat Identik & Foto Beruntun (' + CH + ')',
          calloutCls: 'callout red',
          diag: '<strong>Bahaya Duplikat!</strong> 2 file ' + CH + ' punya nama berbeda tapi sidik jari <code>SHA-256</code> persis sama! Hapus salah satunya.',
          cli: 'PERINGATAN: duplikat SHA-256 [' + ch + '_01 == salinan_01] -> HAPUS 1 FILE!',
          syncIdx: 1, syncCol: 'sync-red',
          photos: [
            [pPolos, ch + '_01 (a8f2..)', 'scale(1)', '#EA4335'],
            [pPolos, 'salinan_01 (KEMBAR!)', 'scale(1)', '#EA4335'],
            [pPolos, 'beruntun_02 (+1 dtk)', 'translateX(3px)', '#FBBC04'],
          ],
          checks: [
            ['A. File Rusak (Image.verify)', '0 File Rusak ✓', 'green'],
            ['B. Duplikat (SHA-256)', '2 Kembar ✕', 'red'],
            ['C. Arah Putar EXIF', 'Tegak ✓', 'green'],
            ['D. Latar Polos & Ramai', 'Foto Beruntun !', 'yellow'],
          ],
        }},
        exif: {{
          score: 'Skor Koleksi: 64/100 !', scoreCls: 'loc-pill', scoreSt: 'background:#FEF7E0; color:#B06000; border-color:#FDE293;',
          hashPill: 'EXIF Putar = 90°', hashCls: 'pill yellow',
          ttl: 'Masalah: Arah Kamera EXIF Miring (' + CH + ')',
          calloutCls: 'callout yellow',
          diag: '<strong>Jebakan EXIF Kamera HP!</strong> Tanpa <code>ImageOps.exif_transpose()</code>, figur ' + CH + ' terbaca miring 90° saat dimuat.',
          cli: 'PERINGATAN: EXIF=6 pada ' + ch + ' -> jalankan exif_transpose()!',
          syncIdx: 2, syncCol: 'sync-yellow',
          photos: [
            [pPolos, 'EXIF=6 (Miring 90°)', 'rotate(-90deg) scale(0.8)', '#FBBC04'],
            [pPolos, 'EXIF=8 (270°)', 'rotate(90deg) scale(0.8)', '#FBBC04'],
            [pRamai, 'EXIF=1 (Tegak ✓)', 'scale(1)', '#34A853'],
          ],
          checks: [
            ['A. File Rusak (Image.verify)', '0 File Rusak ✓', 'green'],
            ['B. Duplikat (SHA-256)', '0 Kembar ✓', 'green'],
            ['C. Arah Putar EXIF', 'Miring ✕', 'red'],
            ['D. Latar Polos & Ramai', 'Normal ✓', 'green'],
          ],
        }},
        bias: {{
          score: 'Skor Koleksi: 55/100 ✕', scoreCls: 'loc-pill', scoreSt: 'background:#FCE8E6; color:#C5221F; border-color:#F6AEA9;',
          hashPill: '0% Latar Ramai!', hashCls: 'pill red',
          ttl: 'Masalah: 100% Dinding Polos (' + CH + ')',
          calloutCls: 'callout red',
          diag: '<strong>Jebakan Latar Polos!</strong> Jika semua foto ' + CH + ' berlatar dinding putih, model menghafal dinding dan gagal saat diuji di meja ramai!',
          cli: 'PERINGATAN: latar_ramai(' + ch + ') = 0% -> tambah foto berlatar ramai!',
          syncIdx: 3, syncCol: 'sync-red',
          photos: [
            [pPolos, 'Polos Dinding', 'scale(1)', '#FBBC04'],
            [pPolos, 'Polos Dinding', 'scale(1)', '#FBBC04'],
            [pPolos, 'Polos Dinding', 'scale(1)', '#FBBC04'],
          ],
          checks: [
            ['A. File Rusak (Image.verify)', '0 File Rusak ✓', 'green'],
            ['B. Duplikat (SHA-256)', '0 Kembar ✓', 'green'],
            ['C. Arah Putar EXIF', 'Tegak ✓', 'green'],
            ['D. Latar Polos & Ramai', '100% Polos ✕', 'red'],
          ],
        }},
      }};
      const c = configs[m] || configs.ideal;
      const spPill = document.getElementById('col-score-pill');
      if (spPill) {{ spPill.textContent = c.score; spPill.className = c.scoreCls; spPill.style.cssText = c.scoreSt; }}
      const hPill = document.getElementById('col-hash-pill');
      if (hPill) {{ hPill.textContent = c.hashPill; hPill.className = c.hashCls; }}
      const ttl = document.getElementById('col-vis-ttl');
      if (ttl) ttl.textContent = c.ttl;
      const diag = document.getElementById('col-diag-box');
      if (diag) {{ diag.className = c.calloutCls; diag.innerHTML = c.diag; }}
      const cli = document.getElementById('col-cli-log');
      if (cli) cli.innerHTML = `<code>${{c.cli}}</code>`;

      const grid = document.getElementById('col-grid-photos');
      if (grid) {{
        grid.innerHTML = c.photos.map(([src, lbl, trf, bd]) => `
          <div style="border:2px solid ${{bd}}; border-radius:9px; overflow:hidden; display:flex; flex-direction:column; background:#F8F9FA;">
            <div style="flex:1; overflow:hidden; display:flex; align-items:center; justify-content:center; min-height:110px; background:#E8EAED;">
              <img src="${{src}}" alt="${{lbl}}" style="width:100%; height:100%; object-fit:cover; transform:${{trf}}; transition:transform 0.25s ease;"/>
            </div>
            <div style="padding:3px 4px; text-align:center; font-family:var(--font-code); font-size:8.2px; font-weight:700; background:#FFF; color:#202124;">${{lbl}}</div>
          </div>
        `).join('');
      }}
      const cl = document.getElementById('col-checks-list');
      if (cl) {{
        cl.innerHTML = c.checks.map(([name, val, col], idx) => {{
          const bg = col === 'green' ? '#E6F4EA' : (col === 'red' ? '#FCE8E6' : '#FEF7E0');
          const fg = col === 'green' ? '#137333' : (col === 'red' ? '#C5221F' : '#B06000');
          const syncCls = idx === c.syncIdx ? ('sync-on ' + c.syncCol) : 'sync-dim';
          return `<div class="mini-box sync-card col-sync-item ${{syncCls}}">
            <span style="font-size:11.2px; font-weight:600; color:#202124;">${{name}}</span>
            <span style="background:${{bg}}; color:${{fg}}; font-family:var(--font-code); font-size:9.6px; font-weight:700; padding:2px 8px; border-radius:999px;">${{val}}</span>
          </div>`;
        }}).join('');
      }}
      _drawColCanvas();
    }}
    function setColChar(ch) {{ _stopColTimer(); colState.ch = ch; _renderColSim(); }}
    function setColMode(m) {{ _stopColTimer(); colState.mode = m; _renderColSim(); }}
    function stepColSim() {{
      _stopColTimer();
      const order = ['ideal', 'burst', 'exif', 'bias'];
      colState.mode = order[(order.indexOf(colState.mode) + 1) % order.length];
      colState.phase += 110;
      _renderColSim();
    }}
    function playColSim() {{
      if (colState.timer) {{ _stopColTimer(); return; }}
      const pb = document.getElementById('col-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const order = ['ideal', 'burst', 'exif', 'bias'];
      const tickRaf = () => {{
        colState.phase = (colState.phase + 4) % 460;
        _drawColCanvas();
        if (colState.timer) colState.raf = requestAnimationFrame(tickRaf);
      }};
      colState.raf = requestAnimationFrame(tickRaf);
      colState.timer = setInterval(() => {{
        colState.mode = order[(order.indexOf(colState.mode) + 1) % order.length];
        _renderColSim();
      }}, 2100);
    }}
    function resetColSim() {{ _stopColTimer(); colState.mode = 'ideal'; colState.ch = 'elsa'; colState.phase = 0; _renderColSim(); }}

    // =========================================================================
    // SIMULATOR #2 (Slide 13): 60fps <canvas> Packet Flow Group Split vs Naive
    // =========================================================================
    const spState = {{ mode: 'group', testN: 1, activeSess: 0, phase: 0, timer: null, raf: null }};
    function _stopSplitTimer() {{
      if (spState.timer) {{ clearInterval(spState.timer); spState.timer = null; }}
      if (spState.raf) {{ cancelAnimationFrame(spState.raf); spState.raf = null; }}
      const pb = document.getElementById('sp-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play Aliran'; pb.classList.remove('playing'); }}
    }}
    function _drawSplitCanvas() {{
      const cv = document.getElementById('sp-flow-canvas');
      if (!cv) return;
      const ctx = cv.getContext('2d');
      const W = cv.width, H = cv.height;
      ctx.clearRect(0, 0, W, H);
      ctx.fillStyle = '#FAFBFD';
      ctx.fillRect(0, 0, W, H);

      const sess = P03_DATA.split_summary.sessions_detail;
      const isGrp = spState.mode === 'group';
      const buckets = {{
        train: {{ y: 14, h: 66, col: '#4285F4', bg: '#E8F0FE', txt: '#1A73E8', lbl: 'TRAIN SET' }},
        val:   {{ y: 88, h: 62, col: '#E37400', bg: '#FEF7E0', txt: '#B06000', lbl: 'VALIDATION SET' }},
        test:  {{ y: 158, h: 64, col: '#34A853', bg: '#E6F4EA', txt: '#137333', lbl: 'TEST SET (1x AKHIR)' }},
      }};

      // Compute counts under slider spState.testN (1 vs 2 test sessions)
      const assignOf = (s, idx) => {{
        if (!isGrp) return 'mixed';
        if (spState.testN === 2 && idx === 6) return 'test';
        return s.split_group;
      }};

      const cnts = {{ train: 0, val: 0, test: 0 }};
      sess.forEach((s, i) => {{
        if (isGrp) cnts[assignOf(s, i)] += s.n;
        else {{
          cnts.train += Math.round(s.n * 0.7);
          cnts.val += Math.round(s.n * 0.15);
          cnts.test += s.n - Math.round(s.n * 0.7) - Math.round(s.n * 0.15);
        }}
      }});

      // Draw Right Buckets
      const bx = 610, bw = 330;
      Object.entries(buckets).forEach(([k, b]) => {{
        ctx.fillStyle = b.bg;
        ctx.strokeStyle = b.col;
        ctx.lineWidth = 2;
        ctx.beginPath(); ctx.roundRect(bx, b.y, bw, b.h, 11); ctx.fill(); ctx.stroke();
        ctx.fillStyle = b.txt;
        ctx.font = 'bold 12px Poppins, sans-serif';
        ctx.textAlign = 'left'; ctx.textBaseline = 'top';
        ctx.fillText(b.lbl + ' (' + cnts[k] + ' foto)', bx + 12, b.y + 8);
        ctx.fillStyle = '#3C4043';
        ctx.font = '10.5px "Roboto Mono", monospace';
        const nSess = sess.length;
        const subMsg = isGrp
          ? (k === 'train' ? 'Kapsul sesi utuh (Aman ✓)' : (k === 'val' ? 'Sesi terpisah (Validasi)' : 'Sesi asing 100% baru ✓'))
          : ('Tercampur foto beruntun dari ' + nSess + ' sesi ✕!');
        ctx.fillText(subMsg, bx + 12, b.y + 30);
      }});

      // Center Gate Hub
      const gx = 370, gw = 128;
      ctx.fillStyle = isGrp ? '#202124' : '#C5221F';
      ctx.beginPath(); ctx.roundRect(gx, 66, gw, 102, 12); ctx.fill();
      ctx.fillStyle = '#FFFFFF';
      ctx.font = 'bold 12px Poppins, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(isGrp ? 'KUNCI SESI' : 'ACAK PER FILE', gx + gw / 2, 92);
      ctx.fillStyle = isGrp ? '#81C995' : '#FDD663';
      ctx.font = 'bold 10.5px "Roboto Mono", monospace';
      ctx.fillText(isGrp ? 'per sesi_foto' : 'tanpa grup!', gx + gw / 2, 116);
      ctx.fillStyle = '#E8EAED';
      ctx.font = '10px Roboto, sans-serif';
      ctx.fillText(isGrp ? '0 Sesi Bocor' : (sess.length + '/' + sess.length + ' Sesi Pecah!'), gx + gw / 2, 138);

      // Draw Left Session Capsules & Animated Wires/Packets (auto-fit inside 256px height)
      const sx = 18, sw = 230, sgap = 3;
      const sh = Math.min(27, Math.floor((256 - 18) / Math.max(1, sess.length)) - sgap);
      sess.forEach((s, i) => {{
        const sy = 9 + i * (sh + sgap);
        const isAct = i === spState.activeSess;
        const grpTarget = assignOf(s, i);
        const sCol = isGrp ? buckets[grpTarget].col : '#EA4335';

        // Left -> Center wire
        ctx.strokeStyle = isAct ? sCol : 'rgba(154,160,166,0.55)';
        ctx.lineWidth = isAct ? 2.6 : 1.5;
        ctx.setLineDash([5, 4]);
        ctx.lineDashOffset = -(spState.phase * 0.6);
        ctx.beginPath();
        ctx.moveTo(sx + sw, sy + sh / 2);
        ctx.bezierCurveTo(sx + sw + 45, sy + sh / 2, gx - 45, 117, gx, 117);
        ctx.stroke();

        // Center -> Right wires
        if (isGrp) {{
          const tb = buckets[grpTarget];
          ctx.strokeStyle = tb.col;
          ctx.lineWidth = isAct ? 2.8 : 1.8;
          ctx.beginPath();
          ctx.moveTo(gx + gw, 117);
          ctx.bezierCurveTo(gx + gw + 45, 117, bx - 45, tb.y + tb.h / 2, bx, tb.y + tb.h / 2);
          ctx.stroke();
          // Moving packet dot
          if (isAct) {{
            const t = ((spState.phase % 100) / 100);
            const px = (gx + gw) + (bx - (gx + gw)) * t;
            const py = 117 + ((tb.y + tb.h / 2) - 117) * t;
            ctx.fillStyle = tb.col;
            ctx.beginPath(); ctx.arc(px, py, 6, 0, Math.PI * 2); ctx.fill();
          }}
        }} else {{
          // Leak chaos: wires split to ALL 3 buckets!
          ['train', 'val', 'test'].forEach((bk, bi) => {{
            const tb = buckets[bk];
            ctx.strokeStyle = bk === 'test' ? '#EA4335' : tb.col;
            ctx.lineWidth = isAct ? 2.2 : 1.1;
            ctx.beginPath();
            ctx.moveTo(gx + gw, 117);
            ctx.bezierCurveTo(gx + gw + 45, 117, bx - 45, tb.y + tb.h / 2, bx, tb.y + tb.h / 2);
            ctx.stroke();
            if (isAct) {{
              const t = (((spState.phase + bi * 22) % 100) / 100);
              const px = (gx + gw) + (bx - (gx + gw)) * t;
              const py = 117 + ((tb.y + tb.h / 2) - 117) * t;
              ctx.fillStyle = '#EA4335';
              ctx.beginPath(); ctx.arc(px, py, 5, 0, Math.PI * 2); ctx.fill();
            }}
          }});
        }}
        ctx.setLineDash([]);

        // Session tile on left
        ctx.fillStyle = isAct ? (isGrp ? buckets[grpTarget].bg : '#FCE8E6') : '#FFFFFF';
        ctx.strokeStyle = isAct ? '#202124' : sCol;
        ctx.lineWidth = isAct ? 2.4 : 1.4;
        ctx.beginPath(); ctx.roundRect(sx, sy, sw, sh, 7); ctx.fill(); ctx.stroke();

        ctx.fillStyle = '#202124';
        ctx.font = 'bold 10px "Roboto Mono", monospace';
        ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
        ctx.fillText(s.sesi + ' (' + s.n + ')', sx + 8, sy + sh / 2);

        ctx.fillStyle = sCol;
        ctx.font = 'bold 9.5px Poppins, sans-serif';
        ctx.textAlign = 'right';
        ctx.fillText(isGrp ? grpTarget.toUpperCase() : 'PECAH!', sx + sw - 8, sy + sh / 2);
      }});
    }}
    function _renderSplitSim() {{
      const isGrp = spState.mode === 'group';
      document.querySelectorAll('#sp-mode-bar [data-spmode]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.spmode !== spState.mode);
      }});
      const sl = document.getElementById('sp-test-sl');
      const slVal = document.getElementById('sp-test-val');
      if (sl) sl.value = String(spState.testN);
      if (slVal) slVal.textContent = spState.testN + ' sesi';

      const nTotSess = P03_DATA.split_summary.total_sessions || P03_DATA.split_summary.sessions_detail.length;
      const nNaiveLeak = P03_DATA.split_summary.naive_shared_sessions || nTotSess;
      const lPill = document.getElementById('sp-leak-pill');
      if (lPill) {{
        lPill.textContent = isGrp ? ('0 / ' + nTotSess + ' Sesi Bocor ✓') : (nNaiveLeak + ' / ' + nTotSess + ' Sesi Bocor! ✕');
        lPill.className = isGrp ? 'pill green' : 'pill red';
      }}
      const sLbl = document.getElementById('sp-score-lbl');
      if (sLbl) {{
        sLbl.textContent = isGrp
          ? 'Skor Test Jujur (0 Kembaran Foto Beruntun antar-Split ✓)'
          : 'BAHAYA: Skor Test Palsu 96% (Hafal Dinding Sesi Sama!) ✕';
        sLbl.style.color = isGrp ? '#137333' : '#C5221F';
      }}
      const sc1 = document.getElementById('sp-sc1');
      const sc2 = document.getElementById('sp-sc2');
      const sc3 = document.getElementById('sp-sc3');
      if (sc1) sc1.textContent = isGrp ? 'Tiap sesi terkunci utuh ke 1 split.' : ('Tiap file diacak per gambar -> ' + nNaiveLeak + '/' + nTotSess + ' sesi pecah!');
      if (sc2) sc2.textContent = isGrp ? '0 garis merah bocor antara Train & Test ✓' : 'Foto S01_04 (Train) & S01_05 (Test) saling mengintip!';
      if (sc3) sc3.textContent = isGrp ? ('Test (' + spState.testN + ' sesi) menguji latar & cahaya baru.') : 'Akurasi Test menipu tinggi di kamar, jeblok di dunia nyata!';
      _syncCards('#sp-sync-cards .sync-card', isGrp ? 2 : 1, isGrp ? 'sync-green' : 'sync-red');
      _drawSplitCanvas();
    }}
    function setSplitMode(m) {{ _stopSplitTimer(); spState.mode = m; _renderSplitSim(); }}
    function onSplitSlider() {{
      _stopSplitTimer();
      const sl = document.getElementById('sp-test-sl');
      spState.testN = sl ? parseInt(sl.value, 10) : 1;
      spState.mode = 'group';
      _renderSplitSim();
    }}
    function stepSplitSim() {{
      _stopSplitTimer();
      const n = P03_DATA.split_summary.sessions_detail.length;
      spState.activeSess = (spState.activeSess + 1) % n;
      spState.phase += 28;
      _renderSplitSim();
    }}
    function playSplitSim() {{
      if (spState.timer) {{ _stopSplitTimer(); return; }}
      const pb = document.getElementById('sp-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const tickRaf = () => {{
        spState.phase = (spState.phase + 2.5) % 1000;
        _drawSplitCanvas();
        if (spState.timer) spState.raf = requestAnimationFrame(tickRaf);
      }};
      spState.raf = requestAnimationFrame(tickRaf);
      spState.timer = setInterval(() => {{
        const n = P03_DATA.split_summary.sessions_detail.length;
        if (spState.activeSess < n - 1) spState.activeSess += 1;
        else {{
          spState.activeSess = 0;
          spState.mode = spState.mode === 'group' ? 'naive' : 'group';
        }}
        _renderSplitSim();
      }}, 1100);
    }}
    function resetSplitSim() {{ _stopSplitTimer(); spState.mode = 'group'; spState.testN = 1; spState.activeSess = 0; spState.phase = 0; _renderSplitSim(); }}

    // =========================================================================
    // SIMULATOR #3 (Slide 18): Studio Anotasi (.ds-chip + .sync-card)
    // =========================================================================
    const annState = {{ mode: 'folder', ch: 'elsa', timer: null }};
    function _stopAnnTimer() {{
      if (annState.timer) {{ clearInterval(annState.timer); annState.timer = null; }}
      const pb = document.getElementById('ann-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play Mode'; pb.classList.remove('playing'); }}
    }}
    function _renderAnnSim() {{
      const m = annState.mode;
      const ch = annState.ch;
      const CH = ch.charAt(0).toUpperCase() + ch.slice(1);
      const idx = ['anna', 'christoph', 'elsa', 'olaf', 'sven'].indexOf(ch);
      _selectChips('ann', ch);
      document.querySelectorAll('#ann-mode-bar [data-annm]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.annm !== m);
      }});
      const mainImg = document.getElementById('ann-main-img');
      const vTtl = document.getElementById('ann-vis-ttl');
      const ov = document.getElementById('ann-overlay-el');
      const foot = document.getElementById('ann-tag-foot');
      const codeEl = document.getElementById('ann-code-preview');
      const callEl = document.getElementById('ann-audit-callout');
      const sPill = document.getElementById('ann-status-pill');
      const tPill = document.getElementById('ann-task-pill');

      if (mainImg) mainImg.src = 'assets/P03/thumb_' + ch + '.jpg';
      if (vTtl) vTtl.textContent = 'Pratinjau Anotasi (' + CH + ')';

      if (m === 'folder') {{
        if (sPill) {{ sPill.textContent = '5 Kelas Baku ✓'; sPill.className = 'pill green'; }}
        if (tPill) tPill.textContent = 'Classification (Aktif)';
        if (ov) ov.innerHTML = `<div style="position:absolute; top:8px; left:8px; background:#1A73E8; color:#FFF; font-family:var(--font-code); font-size:9px; font-weight:700; padding:3px 8px; border-radius:6px;">folder: ${{ch}}/</div>`;
        if (foot) foot.textContent = `split/train/${{ch}}/${{ch}}_polos_01.jpg → kelas = ${{idx}}`;
        if (codeEl) codeEl.textContent = `split/train/\n├── anna/      (indeks 0)${{ch==='anna' ? ' <-- aktif' : ''}}\n├── christoph/ (indeks 1)${{ch==='christoph' ? ' <-- aktif' : ''}}\n├── elsa/      (indeks 2)${{ch==='elsa' ? ' <-- aktif' : ''}}\n├── olaf/      (indeks 3)${{ch==='olaf' ? ' <-- aktif' : ''}}\n└── sven/      (indeks 4)${{ch==='sven' ? ' <-- aktif' : ''}}`;
        if (callEl) {{ callEl.className = 'callout green'; callEl.innerHTML = `<strong>Folder per Kelas:</strong> Keras membaca sub-folder <code>${{ch}}/</code> langsung sebagai label indeks <code>${{idx}}</code>.`; }}
        _syncCards('#ann-sync-cards .sync-card', 0, 'sync-blue');
      }} else if (m === 'csv') {{
        if (sPill) {{ sPill.textContent = 'metadata.csv Cocok ✓'; sPill.className = 'pill green'; }}
        if (tPill) tPill.textContent = 'Tabel + Keterangan';
        if (ov) ov.innerHTML = `<div style="position:absolute; bottom:8px; left:8px; right:8px; background:rgba(19,115,51,0.92); color:#FFF; font-family:var(--font-code); font-size:8.4px; padding:4px 6px; border-radius:6px;">kelas="${{ch}}" | kondisi="polos" | sesi="S01"</div>`;
        if (foot) foot.textContent = `baris metadata.csv untuk ${{ch}} terverifikasi ✓`;
        if (codeEl) codeEl.textContent = `file,kelas,kondisi,sesi_foto\n"${{ch}}/polos/${{ch}}_polos_01.jpg","${{ch}}","polos","S01"\n"${{ch}}/ramai/${{ch}}_ramai_01.jpg","${{ch}}","ramai","S02"`;
        if (callEl) {{ callEl.className = 'callout blue'; callEl.innerHTML = `<strong>metadata.csv:</strong> Mencatat kondisi <code>polos/ramai</code> &amp; <code>sesi_foto</code> untuk uji coba latar.`; }}
        _syncCards('#ann-sync-cards .sync-card', 1, 'sync-green');
      }} else if (m === 'bbox') {{
        if (sPill) {{ sPill.textContent = 'Konsep Detection + Mask'; sPill.className = 'pill blue'; }}
        if (tPill) tPill.textContent = 'Detection + Mask';
        if (ov) ov.innerHTML = `
          <div style="position:absolute; left:36%; top:31%; width:26%; height:29%; border:2.5px solid #FBBC04; background:rgba(52,168,83,0.32); border-radius:4px;"></div>
          <div style="position:absolute; left:28%; top:21%; background:#FBBC04; color:#202124; font-family:var(--font-code); font-size:8.2px; font-weight:700; padding:1.5px 5px; border-radius:4px;">${{ch}} [0.49, 0.45, 0.26, 0.29]</div>`;
        if (foot) foot.textContent = `Kotak YOLO [cx, cy, w, h] untuk ${{ch}}`;
        if (codeEl) codeEl.textContent = `{{\n  "class_id": ${{idx}}, "name": "${{ch}}",\n  "bbox_norm": [0.49, 0.45, 0.26, 0.29]\n}}`;
        if (callEl) {{ callEl.className = 'callout yellow'; callEl.innerHTML = '<strong>Kapan Dipakai?</strong> Bounding Box &amp; Mask hanya diperlukan jika dalam 1 foto terdapat beberapa figur sekaligus.'; }}
        _syncCards('#ann-sync-cards .sync-card', 0, 'sync-yellow');
      }} else {{
        if (sPill) {{ sPill.textContent = 'ERROR: Kelas Ganda ✕'; sPill.className = 'pill red'; }}
        if (tPill) tPill.textContent = 'Salah Ketik!';
        const typoName = CH;
        if (ov) ov.innerHTML = `<div style="position:absolute; top:8px; left:8px; right:8px; background:#C5221F; color:#FFF; font-family:var(--font-code); font-size:8.8px; font-weight:700; padding:4px 6px; border-radius:6px; text-align:center;">SALAH KETIK: "${{typoName}}" != "${{ch}}" !</div>`;
        if (foot) foot.textContent = `PERINGATAN: ditemukan kelas asing ['${{typoName}}', '${{ch}} ']!`;
        if (codeEl) codeEl.innerHTML = `set(df['kelas']) = {{'anna', <span style="color:#F28B82;">'${{typoName}}'</span>, '${{ch}}', 'olaf', 'sven'}}\nERROR: Terbaca 6+ kelas (seharusnya 5)!\n-> Solusi: .str.strip().str.lower()`;
        if (callEl) {{ callEl.className = 'callout red'; callEl.innerHTML = `<strong>Dampak Salah Ketik:</strong> Huruf besar <code>"${{typoName}}"</code> memecah kelas jadi duplikat! Wajib seragamkan huruf kecil.`; }}
        _syncCards('#ann-sync-cards .sync-card', 2, 'sync-red');
      }}
    }}
    function setAnnChar(ch) {{ _stopAnnTimer(); annState.ch = ch; _renderAnnSim(); }}
    function setAnnMode(m) {{ _stopAnnTimer(); annState.mode = m; _renderAnnSim(); }}
    function stepAnnSim() {{
      _stopAnnTimer();
      const o = ['folder', 'csv', 'bbox', 'noise'];
      annState.mode = o[(o.indexOf(annState.mode) + 1) % o.length];
      _renderAnnSim();
    }}
    function playAnnSim() {{
      if (annState.timer) {{ _stopAnnTimer(); return; }}
      const pb = document.getElementById('ann-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const o = ['folder', 'csv', 'bbox', 'noise'];
      annState.timer = setInterval(() => {{
        annState.mode = o[(o.indexOf(annState.mode) + 1) % o.length];
        _renderAnnSim();
      }}, 1900);
    }}
    function resetAnnSim() {{ _stopAnnTimer(); annState.mode = 'folder'; annState.ch = 'elsa'; _renderAnnSim(); }}

    // =========================================================================
    // SIMULATOR #4 (Slide 23): Processing Lab (.ds-chip + <canvas> + slider + .sync-card)
    // =========================================================================
    const procState = {{ resize: 'letterbox', norm: 'mobilenet', ch: 'elsa', contrast: 100, timer: null, raf: null, phase: 0 }};
    function _stopProcTimer() {{
      if (procState.timer) {{ clearInterval(procState.timer); procState.timer = null; }}
      if (procState.raf) {{ cancelAnimationFrame(procState.raf); procState.raf = null; }}
      const pb = document.getElementById('proc-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play'; pb.classList.remove('playing'); }}
    }}
    function _drawProcLeakCanvas() {{
      const cv = document.getElementById('proc-leak-canvas');
      if (!cv) return;
      const ctx = cv.getContext('2d');
      const W = cv.width, H = cv.height;
      ctx.clearRect(0, 0, W, H);
      const isLeak = procState.norm === 'leak_z';
      ctx.fillStyle = isLeak ? '#FFF8F7' : '#F5FBF7';
      ctx.fillRect(0, 0, W, H);

      ctx.fillStyle = '#E8F0FE'; ctx.strokeStyle = '#4285F4'; ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.roundRect(10, 8, 92, H - 16, 7); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#1A73E8'; ctx.font = 'bold 10px Poppins'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.fillText('TRAIN (103)', 56, H / 2);

      ctx.fillStyle = isLeak ? '#FCE8E6' : '#E6F4EA'; ctx.strokeStyle = isLeak ? '#EA4335' : '#34A853';
      ctx.beginPath(); ctx.roundRect(326, 8, 104, H - 16, 7); ctx.fill(); ctx.stroke();
      ctx.fillStyle = isLeak ? '#C5221F' : '#137333';
      ctx.fillText(isLeak ? 'TEST (BOCOR!)' : 'TEST (ASLI ✓)', 378, H / 2);

      // Signal wire between Train & Test
      ctx.strokeStyle = isLeak ? '#EA4335' : '#34A853';
      ctx.lineWidth = 2; ctx.setLineDash([5, 4]);
      ctx.lineDashOffset = -(procState.phase * 0.5);
      ctx.beginPath(); ctx.moveTo(106, H / 2); ctx.lineTo(322, H / 2); ctx.stroke();
      ctx.setLineDash([]);

      ctx.fillStyle = '#FFFFFF'; ctx.strokeStyle = isLeak ? '#EA4335' : '#34A853';
      ctx.beginPath(); ctx.roundRect(142, 8, 146, H - 16, 7); ctx.fill(); ctx.stroke();
      ctx.fillStyle = isLeak ? '#C5221F' : '#137333';
      ctx.font = 'bold 9.5px "Roboto Mono", monospace';
      ctx.fillText(isLeak ? 'ALL mean=[.57,.52,.48]' : 'TRAIN mean=[.58,.54,.49]', 215, H / 2);
    }}
    function _renderProcSim() {{
      const ch = procState.ch;
      const CH = ch.charAt(0).toUpperCase() + ch.slice(1);
      _selectChips('proc', ch);
      document.querySelectorAll('#proc-resize-bar [data-procr]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.procr !== procState.resize);
      }});
      document.querySelectorAll('#proc-norm-bar [data-procn]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.procn !== procState.norm);
      }});

      const cSl = document.getElementById('proc-ctr-sl');
      const cVl = document.getElementById('proc-ctr-val');
      if (cSl) cSl.value = String(procState.contrast);
      if (cVl) cVl.textContent = procState.contrast + '%';

      const inImg = document.getElementById('proc-in-img');
      const outImg = document.getElementById('proc-out-img');
      const outFrame = document.getElementById('proc-out-frame');
      const rPill = document.getElementById('proc-ratio-pill');
      const rLbl = document.getElementById('proc-out-lbl');
      const pxTtl = document.getElementById('proc-px-ttl');
      const isPad = procState.resize === 'letterbox';

      if (inImg) inImg.src = 'assets/P03/thumb_' + ch + '.jpg';
      if (pxTtl) pxTtl.textContent = 'Matriks Piksel Sampel ' + CH + ' (8×8 Tengah)';
      if (outImg && outFrame) {{
        outImg.src = 'assets/P03/thumb_' + ch + '.jpg';
        outImg.style.filter = `contrast(${{procState.contrast}}%)`;
        if (isPad) {{
          outImg.style.width = '109px'; outImg.style.height = '146px'; outImg.style.objectFit = 'cover';
          outFrame.style.borderColor = '#34A853';
        }} else {{
          outImg.style.width = '146px'; outImg.style.height = '146px'; outImg.style.objectFit = 'fill';
          outFrame.style.borderColor = '#EA4335';
        }}
      }}
      if (rPill) {{ rPill.textContent = isPad ? 'Rasio Asli Utuh ✓' : 'Figur Gepeng ✕'; rPill.className = isPad ? 'pill green' : 'pill red'; }}
      if (rLbl) {{ rLbl.textContent = isPad ? '2. Letterbox 224×224' : '2. Stretch (Gepeng!)'; rLbl.style.color = isPad ? '#137333' : '#C5221F'; }}

      const grid = document.getElementById('proc-px-grid');
      const sPill = document.getElementById('proc-scale-pill');
      const nCall = document.getElementById('proc-norm-callout');
      const m = procState.norm;

      if (sPill) {{
        sPill.textContent = m === 'uint8' ? 'uint8 [0, 255]' : (m === 'unit' ? 'float32 [0.0, 1.0]' : (m === 'mobilenet' ? 'float32 [-1.0, +1.0]' : 'LEAKED Z-Score!'));
        sPill.className = m === 'leak_z' ? 'pill red' : 'pill blue';
      }}
      if (nCall) {{
        nCall.className = m === 'leak_z' ? 'callout red' : 'callout blue';
        nCall.innerHTML = m === 'uint8'
          ? '<strong>Mentah [0..255]:</strong> Angka besar perlu dinormalisasi agar gradien stabil saat training.'
          : (m === 'unit'
            ? '<strong>Skala [0..1]:</strong> <code>x / 255.0</code> cocok untuk CNN dari nol.'
            : (m === 'mobilenet'
              ? '<strong>Baku MobileNetV2 [-1..+1]:</strong> <code>(x / 127.5) - 1.0</code> simetris di nol &amp; bebas leakage!'
              : '<strong>PERINGATAN LEAKAGE!</strong> Menghitung Z-score memakai rata-rata seluruh dataset membuat Test Set bocor ke Train!'));
      }}

      if (grid) {{
        const mat = (P03_DATA.char_8x8 && P03_DATA.char_8x8[ch]) || P03_DATA.elsa_8x8;
        const cf = procState.contrast / 100.0;
        let html = '';
        for (let r = 0; r < 8; r++) {{
          for (let c = 0; c < 8; c++) {{
            const vRaw = mat[r][c];
            const v01 = Math.max(0, Math.min(1, (vRaw - 0.5) * cf + 0.5));
            const g = Math.round(v01 * 255);
            const txtCol = v01 < 0.52 ? '#FFFFFF' : '#202124';
            let lbl = String(g);
            if (m === 'unit') lbl = v01.toFixed(1);
            else if (m === 'mobilenet') lbl = (v01 * 2 - 1).toFixed(1);
            else if (m === 'leak_z') lbl = ((v01 - 0.5697) / 0.1785).toFixed(1);
            const bg = m === 'leak_z' ? `rgba(234,67,53,${{0.25 + (1 - v01) * 0.55}})` : `rgb(${{g}},${{g}},${{g}})`;
            html += `<div class="px8-cell" style="background:${{bg}}; color:${{txtCol}};">${{lbl}}</div>`;
          }}
        }}
        grid.innerHTML = html;
      }}
      _syncCards('#proc-sync-cards .sync-card', m === 'leak_z' ? 2 : (isPad ? 1 : 0), m === 'leak_z' ? 'sync-red' : 'sync-green');
      _drawProcLeakCanvas();
    }}
    function setProcChar(ch) {{ _stopProcTimer(); procState.ch = ch; _renderProcSim(); }}
    function setProcState(patch) {{ _stopProcTimer(); Object.assign(procState, patch); _renderProcSim(); }}
    function onProcSlider() {{
      _stopProcTimer();
      const sl = document.getElementById('proc-ctr-sl');
      procState.contrast = sl ? parseInt(sl.value, 10) : 100;
      _renderProcSim();
    }}
    function stepProcSim() {{
      _stopProcTimer();
      const states = [
        {{ resize: 'letterbox', norm: 'mobilenet' }},
        {{ resize: 'stretch', norm: 'uint8' }},
        {{ resize: 'letterbox', norm: 'unit' }},
        {{ resize: 'letterbox', norm: 'leak_z' }},
      ];
      const cur = states.findIndex((s) => s.resize === procState.resize && s.norm === procState.norm);
      Object.assign(procState, states[(cur + 1) % states.length]);
      _renderProcSim();
    }}
    function playProcSim() {{
      if (procState.timer) {{ _stopProcTimer(); return; }}
      const pb = document.getElementById('proc-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const tickRaf = () => {{
        procState.phase = (procState.phase + 2) % 400;
        _drawProcLeakCanvas();
        if (procState.timer) procState.raf = requestAnimationFrame(tickRaf);
      }};
      procState.raf = requestAnimationFrame(tickRaf);
      procState.timer = setInterval(() => {{
        const states = [
          {{ resize: 'stretch', norm: 'uint8' }},
          {{ resize: 'letterbox', norm: 'unit' }},
          {{ resize: 'letterbox', norm: 'mobilenet' }},
          {{ resize: 'letterbox', norm: 'leak_z' }},
        ];
        const cur = states.findIndex((s) => s.resize === procState.resize && s.norm === procState.norm);
        Object.assign(procState, states[(cur + 1) % states.length]);
        _renderProcSim();
      }}, 1900);
    }}
    function resetProcSim() {{ _stopProcTimer(); procState.resize = 'letterbox'; procState.norm = 'mobilenet'; procState.ch = 'elsa'; procState.contrast = 100; _renderProcSim(); }}

    // =========================================================================
    // SIMULATOR #5 (Slide 28): Augmentation Workshop (.ds-chip + .sync-card)
    // =========================================================================
    const augState = {{ preset: 'safe', ch: 'elsa', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false, timer: null }};
    function _stopAugTimer() {{
      if (augState.timer) {{ clearInterval(augState.timer); augState.timer = null; }}
      const pb = document.getElementById('aug-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play'; pb.classList.remove('playing'); }}
    }}
    function _renderAugSim() {{
      const ch = augState.ch;
      const CH = ch.charAt(0).toUpperCase() + ch.slice(1);
      _selectChips('aug', ch);
      document.querySelectorAll('#aug-preset-bar [data-augp]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.augp !== augState.preset);
      }});
      const rSl = document.getElementById('aug-rot-sl');
      const bSl = document.getElementById('aug-br-sl');
      const rVl = document.getElementById('aug-rot-val');
      const bVl = document.getElementById('aug-br-val');
      if (rSl) rSl.value = String(augState.rot);
      if (bSl) bSl.value = String(augState.bright);
      if (rVl) rVl.textContent = (augState.rot >= 0 ? '+' : '') + augState.rot + '°';
      if (bVl) bVl.textContent = augState.bright + '%';

      const isVal = augState.split === 'val';
      const isDanger = !isVal && (augState.flipV || augState.invert || Math.abs(augState.rot) > 25);

      const inImg = document.getElementById('aug-in-img');
      const img = document.getElementById('aug-out-img');
      const box = document.getElementById('aug-out-box');
      const oTtl = document.getElementById('aug-out-ttl');
      const sPill = document.getElementById('aug-safety-pill');
      const verd = document.getElementById('aug-verdict-box');
      const trSt = document.getElementById('aug-train-st');
      const gateTr = document.getElementById('aug-gate-train');
      const gateVa = document.getElementById('aug-gate-val');
      const codeEl = document.getElementById('aug-keras-code');

      if (inImg) inImg.src = 'assets/P03/thumb_' + ch + '.jpg';
      if (img && box) {{
        img.src = 'assets/P03/thumb_' + ch + '.jpg';
        if (isVal) {{
          img.style.transform = 'none';
          img.style.filter = 'none';
          box.style.borderColor = '#4285F4';
        }} else {{
          const sx = augState.flipH ? -1 : 1;
          const sy = augState.flipV ? -1 : 1;
          img.style.transform = `scale(${{sx}}, ${{sy}}) rotate(${{augState.rot}}deg)`;
          img.style.filter = `brightness(${{augState.bright}}%)${{augState.invert ? ' invert(1)' : ''}}`;
          box.style.borderColor = isDanger ? '#EA4335' : '#34A853';
        }}
      }}
      if (oTtl) {{
        oTtl.textContent = isVal ? 'Masuk ke GPU (Val/Test = 0% Asli)' : (isDanger ? 'RUSAK! Label ' + CH + ' Terdistorsi' : 'Masuk ke GPU (Train ' + CH + ' Aman)');
        oTtl.style.color = isVal ? '#1A73E8' : (isDanger ? '#C5221F' : '#137333');
      }}
      if (sPill) {{
        sPill.textContent = isVal ? 'VAL/TEST: ASLI 0% DIUBAH ✓' : (isDanger ? 'BAHAYA: Ciri Karakter Rusak ✕' : 'AMAN: Ciri Karakter Utuh ✓');
        sPill.className = isVal ? 'pill blue' : (isDanger ? 'pill red' : 'pill green');
      }}
      if (verd) {{
        verd.className = isVal ? 'callout blue' : (isDanger ? 'callout red' : 'callout green');
        verd.innerHTML = isVal
          ? '<strong>Mode Evaluasi:</strong> Lapisan augmentasi nonaktif (<code>training=False</code>) agar foto evaluasi ' + CH + ' tetap 100% asli!'
          : (isDanger
            ? '<strong>Merusak Identitas!</strong> Flip vertikal (terbalik) atau invert warna membuat ciri ' + CH + ' membingungkan bobot model!'
            : '<strong>Aman &amp; Realistis:</strong> Flip Horizontal + rotasi ringan + variasi cahaya menjaga ciri ' + CH + ' tetap utuh!');
      }}
      if (trSt && gateTr && gateVa) {{
        trSt.textContent = isVal ? 'MATI (Evaluasi)' : 'AKTIF ✓';
        gateTr.style.opacity = isVal ? '0.45' : '1';
        gateVa.style.borderColor = isVal ? '#4285F4' : '#DADCE0';
        gateVa.style.background = isVal ? '#E8F0FE' : '#F1F3F4';
      }}
      if (codeEl) {{
        if (isVal) {{
          codeEl.innerHTML = `# Evaluasi Val &amp; Test (${{CH}}):\naugment(x, <strong style="color:#8AB4F8;">training=False</strong>)\n# Output == Input asli (0 perubahan)!`;
        }} else if (isDanger) {{
          codeEl.innerHTML = `RandomFlip(<span style="color:#F28B82;">"horizontal_and_vertical"</span>),\nRandomRotation(${{(Math.abs(augState.rot)/360).toFixed(2)}}),\n<span style="color:#F28B82;">ColorInvert() # Merusak warna ${{CH}}!</span>`;
        }} else {{
          codeEl.innerHTML = `data_aug = keras.Sequential([\n  RandomFlip("horizontal"),\n  RandomRotation(${{(Math.abs(augState.rot)/360).toFixed(2)}}),\n  RandomContrast(0.15)\n])`;
        }}
      }}
      _syncCards('#aug-sync-cards .sync-card', isVal ? 2 : (isDanger ? 1 : 0), isVal ? 'sync-blue' : (isDanger ? 'sync-red' : 'sync-green'));
    }}
    function setAugChar(ch) {{ _stopAugTimer(); augState.ch = ch; _renderAugSim(); }}
    function setAugState(patch) {{ _stopAugTimer(); Object.assign(augState, patch); _renderAugSim(); }}
    function onAugSlider() {{
      _stopAugTimer();
      const rSl = document.getElementById('aug-rot-sl');
      const bSl = document.getElementById('aug-br-sl');
      augState.split = 'train';
      augState.rot = rSl ? parseInt(rSl.value, 10) : 10;
      augState.bright = bSl ? parseInt(bSl.value, 10) : 115;
      augState.preset = Math.abs(augState.rot) > 25 ? 'danger' : 'safe';
      _renderAugSim();
    }}
    function stepAugSim() {{
      _stopAugTimer();
      const o = [
        {{ preset: 'safe', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false }},
        {{ preset: 'danger', split: 'train', rot: 45, bright: 125, flipH: false, flipV: true, invert: true }},
        {{ preset: 'val', split: 'val', rot: 0, bright: 100, flipH: false, flipV: false, invert: false }},
      ];
      const idx = o.findIndex((p) => p.preset === augState.preset);
      Object.assign(augState, o[(idx + 1) % o.length]);
      _renderAugSim();
    }}
    function playAugSim() {{
      if (augState.timer) {{ _stopAugTimer(); return; }}
      const pb = document.getElementById('aug-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const o = [
        {{ preset: 'safe', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false }},
        {{ preset: 'danger', split: 'train', rot: 45, bright: 125, flipH: false, flipV: true, invert: true }},
        {{ preset: 'val', split: 'val', rot: 0, bright: 100, flipH: false, flipV: false, invert: false }},
      ];
      augState.timer = setInterval(() => {{
        const idx = o.findIndex((p) => p.preset === augState.preset);
        Object.assign(augState, o[(idx + 1) % o.length]);
        _renderAugSim();
      }}, 1900);
    }}
    function resetAugSim() {{ _stopAugTimer(); setAugState({{ preset: 'safe', ch: 'elsa', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false }}); }}

    function revealAllBugs() {{
      document.querySelectorAll('.bug-ans').forEach((el) => {{ el.style.display = 'block'; }});
    }}

    // Hook slide changes cleanly
    const _origShowP03 = showSlide;
    window.showSlide = function(i) {{
      _stopAllP03Timers();
      _origShowP03(i);
    }};

    // Initialize all 5 simulators (hide mini-challenge answers initially in interactive mode)
    document.querySelectorAll('.bug-ans').forEach((el) => {{ el.style.display = 'none'; }});
    _renderColSim();
    _renderSplitSim();
    _renderAnnSim();
    _renderProcSim();
    _renderAugSim();

    // =========================================================================
    // PDF / PPTX EXPANDER CONTRACT (2 States per Simulator + Bug Challenge)
    // =========================================================================
    window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];
    window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
      _stopAllP03Timers();
      revealAllBugs();
      const expandBar = (barId, states, applyFn, prefix) => {{
        const host = document.getElementById(barId);
        if (!host) return;
        const slide = host.closest('section.slide');
        if (!slide) return;
        const clones = states.map((st, idx) => {{
          applyFn(st);
          return cloneSlideWithCanvases(slide, prefix + '-' + idx);
        }});
        clones.forEach((c) => slide.parentNode.insertBefore(c, slide));
        slide.remove();
      }};

      expandBar('sim-col-bar', ['ideal', 'burst'], setColMode, 'col');
      expandBar('sim-split-bar', ['group', 'naive'], setSplitMode, 'split');
      expandBar('sim-ann-bar', ['folder', 'noise'], setAnnMode, 'ann');
      expandBar('sim-proc-bar', [
        {{ resize: 'letterbox', norm: 'mobilenet' }},
        {{ resize: 'stretch', norm: 'leak_z' }},
      ], setProcState, 'proc');
      expandBar('sim-aug-bar', [
        {{ preset: 'safe', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false }},
        {{ preset: 'danger', split: 'train', rot: 45, bright: 125, flipH: false, flipV: true, invert: true }},
      ], setAugState, 'aug');
    }});
"""


def main() -> None:
    data_path = ASSETS_DIR / "p03_data.json"
    if not data_path.exists():
        raise FileNotFoundError(f"Jalankan build_assets.py dulu: {data_path} tidak ditemukan.")
    d = json.loads(data_path.read_text(encoding="utf-8"))
    slides_html = build_slides(d)
    extra_js = build_extra_js(d)
    out, n_slides = write_deck_html(
        session=SESSION,
        slides_html=slides_html,
        extra_css=EXTRA_CSS,
        extra_js=extra_js,
    )
    print(f"✅ HTML interaktif {SESSION.id} ({n_slides} slide) berhasil dibuat: {out}")


if __name__ == "__main__":
    main()
