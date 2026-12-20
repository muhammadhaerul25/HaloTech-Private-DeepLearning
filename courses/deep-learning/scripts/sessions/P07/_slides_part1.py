"""Slides 01–26 (Pembuka + CRISP-DM Fase 4A Model Selection + Fase 4B Model Training) for P07 Half-Project 2 v3.

Upgraded v3 (Informatif, Jelas & Terstruktur):
- 4 Bagian tegas dengan pembatas `make_cover_roadmap_slide` ber-3 kartu (Fase 4A, Fase 4B, Fase 5).
- Alur pedagogis: Analogi -> Konsep -> Visual/Simulator -> Eksekusi Nyata -> Diagnosis "Kenapa?" -> Cek Pemahaman (Q&A Reveal).
- Slide konsep baru: GAP vs GAP+GMP vs Flatten & BatchNorm (S09), Siklus 1 Epoch Training (S19), Q&A #1 (S17), Q&A #2 (S26).
- Diagnosis jujur berbasis data nyata: C3 BatchNorm domain shift, C4 LR meledak, C5 Flatten overfit, dan kenapa Run A mengalahkan Run B.
- 100% sinkron dengan 29 sel `half-code-project-2.ipynb`, 100% CNN-only, dan Timeless.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import make_cover_roadmap_slide, make_qa_slide  # noqa: E402


def _head(kicker: str, title_html: str, cell_tag: str = "") -> str:
    badge = (
        f'<span class="pill blue" style="font-family:var(--font-code); font-size:10.5px; white-space:nowrap; flex-shrink:0;">{cell_tag}</span>'
        if cell_tag
        else ""
    )
    return (
        f'<div style="display:flex; justify-content:space-between; align-items:flex-end; gap:12px;">'
        f'<div><div class="kicker">{kicker}</div><h2 style="margin-bottom:0;">{title_html}</h2></div>'
        f'{badge}'
        f'</div>'
    )


def _fmt_int(n: int | float) -> str:
    return f"{int(round(n)):,}".replace(",", ".")


def _head_label(c: dict) -> str:
    hd = c.get("head", "gap")
    if hd == "gap":
        return "GAP"
    if hd == "gap_gmp":
        return "GAP+GMP"
    return f"Flatten+D{c.get('dense_units', 256)}"


def build_part1_slides(d: dict, footer: str) -> list[str]:
    ftr = f'<div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>'
    cls_colors = ["#4285F4", "#EA4335", "#1A73E8", "#34A853", "#FBBC04"]

    n_tot = d["total_images"]
    sp = d["splits"]
    bl = d["baseline"]
    cands = d["candidates"]
    c_by_code = {c["code"]: c for c in cands}
    win_sel = d["winner_selection"]
    trn = d["training"]
    runA = trn["runA"]
    runB = trn["runB"]
    sel_run_key = trn["selected_run"]
    sel_run = trn[sel_run_key]
    df_mb = d["dataset_final_size_mb"]
    mc = d["model_card"]
    last_conv = mc.get("last_conv_layer", "conv_4")
    last_act = mc.get("last_conv_activation", "relu_4")

    slides: list[str] = []

    # =========================================================================
    # S01 · COVER — P07 HALF-PROJECT 2 (CRISP-DM FASE 4–5) [2.5m]
    # =========================================================================
    char_strip = "".join(
        f'<div style="background:#FFF; border-radius:9px; overflow:hidden; border:1px solid #DADCE0; border-top:3px solid {col}; text-align:center;">'
        f'<img src="assets/P07/thumb_{c}.jpg" alt="{lbl}" style="width:100%; aspect-ratio:1/1; object-fit:cover; display:block;"/>'
        f'<div style="font-family:var(--font-title); font-size:9.2px; font-weight:700; color:#202124; padding:3px 2px;">{lbl}</div>'
        f'</div>'
        for c, lbl, col in zip(d["classes"], d["class_labels"], cls_colors)
    )
    slides.append(f"""
    <section class="slide active" data-title="Cover — P07 Half-Project 2" data-notes="Alokasi waktu: 2.0 menit. Cover P07 Half-Project 2 berbasis CRISP-DM Fase 4 Modeling dan Fase 5 Evaluation dengan input dataset_frozen_final.zip dari P06." style="background: radial-gradient(circle at 86% 24%, rgba(251,188,4,0.13) 0%, rgba(66,133,244,0.08) 38%, rgba(52,168,83,0.07) 70%, #FFFFFF 100%); justify-content: space-between;">
      <div class="cover-orb-br"></div>
      <div class="cluster-4" aria-hidden="true">
        <div class="c-circle"></div><div class="c-square"></div><div class="c-tri"></div><div class="c-pill"></div>
      </div>
      <div style="display:flex; align-items:center; gap:10px; z-index:2;">
        <div class="badge-pill"><span class="dot-group"><span class="d-b"></span><span class="d-r"></span><span class="d-y"></span><span class="d-g"></span></span>DEEP LEARNING TRACK &middot; FROZENVISION &middot; CRISP-DM FASE 4&ndash;5</div>
      </div>
      <div class="cover-grid" style="z-index:2; grid-template-columns:1.05fr 0.95fr; gap:26px;">
        <div>
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; letter-spacing:0.08em; color:#B06000; text-transform:uppercase; margin-bottom:6px;">Panduan Modeling &amp; Evaluasi Proyek CNN</div>
          <h1 style="font-size:42px; line-height:1.08; margin:0; color:#202124;">
            <span class="hl-blue">Frozen</span><span class="hl-green">Vision</span>
          </h1>
          <div style="font-family:var(--font-title); font-size:20px; font-weight:700; color:#202124; margin-top:8px; line-height:1.25;">
            Model Selection, <span class="hl-green">Training</span> &amp; <span class="hl-red">Evaluation</span>
          </div>
          <p class="lead" style="max-width:520px; margin-top:12px; font-size:14px; line-height:1.58; color:#3C4043;">
            Tahap 2 ekosistem <strong>FrozenVision</strong>: mengolah <code style="white-space:nowrap;">FrozenVision_dataset.zip</code> menjadi model <code style="white-space:nowrap;">model_final.keras</code> (100% CNN standar) beserta laporan evaluasi jujur pada Test Set.
          </p>
          <div style="display:flex; flex-wrap:nowrap; gap:6px; margin-top:16px;">
            <span class="pill blue" style="font-size:10.5px; padding:4px 10px; white-space:nowrap;">1. Model Selection</span>
            <span class="pill green" style="font-size:10.5px; padding:4px 10px; white-space:nowrap;">2. Model Training</span>
            <span class="pill red" style="font-size:10.5px; padding:4px 10px; white-space:nowrap;">3. Model Evaluation</span>
          </div>
          <div style="margin-top:20px; padding-top:12px; border-top:1px solid #E0E3E7; display:flex; align-items:center; gap:10px; font-size:13px; color:#5F6368;">
            <span>Presented by <strong style="color:#202124;">Muhammad Haerul</strong></span>
            <span>&middot;</span>
            <span>100% CNN</span>
            <span>&middot;</span>
            <span>Standar CRISP-DM</span>
          </div>
        </div>
        <div class="card" style="padding:16px; border:1.5px solid #DADCE0; border-radius:20px; box-shadow:0 14px 34px rgba(32,33,36,0.09); gap:10px; background:rgba(255,255,255,0.96);">
          <div class="bar-4color"></div>
          <div style="display:flex; justify-content:space-between; align-items:center; margin-top:4px;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Input Tunggal dari P06</span>
            <span class="pill yellow" style="font-size:10px; padding:2px 9px;">dataset_frozen_final.zip</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:9px;">
            <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:10px; padding:7px; display:flex; align-items:center; gap:9px;">
              <img src="assets/P07/sample_polos.jpg" alt="Polos" style="width:52px; height:60px; object-fit:cover; border-radius:7px; border:1.5px solid #4285F4;"/>
              <div>
                <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#1A73E8;">Latar Polos</div>
                <div style="font-family:var(--font-code); font-size:10.5px; color:#202124; font-weight:700;">512&times;512 Letterbox</div>
              </div>
            </div>
            <div style="background:#FCE8E6; border:1px solid #F6AEA9; border-radius:10px; padding:7px; display:flex; align-items:center; gap:9px;">
              <img src="assets/P07/sample_ramai.jpg" alt="Ramai" style="width:52px; height:60px; object-fit:cover; border-radius:7px; border:1.5px solid #EA4335;"/>
              <div>
                <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#C5221F;">Latar Ramai</div>
                <div style="font-family:var(--font-code); font-size:10.5px; color:#202124; font-weight:700;">Uji Generalisasi</div>
              </div>
            </div>
          </div>
          <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:6px;">
            {char_strip}
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.6px; font-weight:700; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:9px; padding:6px 10px;">
            <span style="color:#1A73E8;">Selection (5 CNN)</span><span style="color:#9AA0A6;">&rarr;</span>
            <span style="color:#137333;">Training (.keras)</span><span style="color:#9AA0A6;">&rarr;</span>
            <span style="color:#C5221F;">Evaluation (1&times;)</span>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S02 · KERANGKA METODOLOGI CRISP-DM (6 FASE BAKU) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="CRISP-DM: 6 Fase Baku Proyek" data-notes="Alokasi waktu: 2.5 menit. Menunjukkan posisi resmi P07 Half-Project 2 dalam 6 fase baku CRISP-DM: P06 Fase 1-3, P07 Fase 4-5, dan P08 pendalaman Error & Grad-CAM plus Fase 6 Deployment." style="justify-content:space-between;">
      <div>{_head("KERANGKA METODOLOGI &middot; KELANJUTAN LANGSUNG P06", 'Standar Global: <span class="hl-blue">CRISP-DM</span> (<span class="hl-green">Fase 4&ndash;5</span> di Half-Project 2)')}</div>
      <div class="card" style="padding:16px; flex:1; min-height:0; margin-top:10px; justify-content:center;">
        <svg viewBox="0 0 960 250" style="width:100%; height:auto;">
          <rect x="8" y="8" width="466" height="232" rx="16" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.6"/>
          <text x="241" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="12" font-weight="700" fill="#137333">&#10003; SELESAI DI P06 HALF-PROJECT (FASE 1&ndash;3)</text>
          <rect x="486" y="8" width="318" height="232" rx="16" fill="#FEF7E0" fill-opacity="0.72" stroke="#FBBC04" stroke-width="2.4" stroke-dasharray="7,4"/>
          <text x="645" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="12" font-weight="700" fill="#B06000">AKTIF DI P07 HALF-PROJECT 2</text>
          <rect x="814" y="8" width="138" height="232" rx="16" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.6"/>
          <text x="883" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#5F6368">BERIKUTNYA</text>

          <rect x="20" y="48" width="134" height="172" rx="12" fill="#FFF" stroke="#A8DAB5" stroke-width="1.6"/>
          <rect x="20" y="48" width="134" height="28" rx="10" fill="#5F6368"/>
          <text x="87" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 1</text>
          <text x="87" y="102" text-anchor="middle" font-family="Poppins, Arial" font-size="11.2" font-weight="700" fill="#3C4043">Business</text>
          <text x="87" y="118" text-anchor="middle" font-family="Poppins, Arial" font-size="11.2" font-weight="700" fill="#3C4043">Understanding</text>
          <text x="87" y="152" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#5F6368">Tujuan &amp; SEED</text>
          <text x="87" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#137333">&#10003; P06</text>
          <text x="163" y="138" text-anchor="middle" font-size="15" fill="#9AA0A6">&rarr;</text>

          <rect x="172" y="48" width="134" height="172" rx="12" fill="#FFF" stroke="#A8DAB5" stroke-width="1.6"/>
          <rect x="172" y="48" width="134" height="28" rx="10" fill="#5F6368"/>
          <text x="239" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 2</text>
          <text x="239" y="102" text-anchor="middle" font-family="Poppins, Arial" font-size="11.2" font-weight="700" fill="#3C4043">Data</text>
          <text x="239" y="118" text-anchor="middle" font-family="Poppins, Arial" font-size="11.2" font-weight="700" fill="#3C4043">Understanding</text>
          <text x="239" y="152" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#5F6368">Label &amp; EDA</text>
          <text x="239" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#137333">&#10003; P06</text>
          <text x="315" y="138" text-anchor="middle" font-size="15" fill="#9AA0A6">&rarr;</text>

          <rect x="324" y="48" width="136" height="172" rx="12" fill="#FFF" stroke="#34A853" stroke-width="1.8"/>
          <rect x="324" y="48" width="136" height="28" rx="10" fill="#34A853"/>
          <text x="392" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 3</text>
          <text x="392" y="102" text-anchor="middle" font-family="Poppins, Arial" font-size="11.2" font-weight="700" fill="#137333">Data</text>
          <text x="392" y="118" text-anchor="middle" font-family="Poppins, Arial" font-size="11.2" font-weight="700" fill="#137333">Preparation</text>
          <text x="392" y="152" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">dataset_frozen_final.zip</text>
          <text x="392" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#137333">&#10003; Input P07</text>
          <text x="476" y="138" text-anchor="middle" font-size="18" font-weight="700" fill="#B06000">&rarr;</text>

          <rect x="498" y="48" width="138" height="172" rx="12" fill="#FFF" stroke="#4285F4" stroke-width="2.4"/>
          <rect x="498" y="48" width="138" height="28" rx="10" fill="#4285F4"/>
          <text x="567" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 4</text>
          <text x="567" y="100" text-anchor="middle" font-family="Poppins, Arial" font-size="12" font-weight="700" fill="#1A73E8">Modeling</text>
          <text x="567" y="134" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#202124">4A. Model Selection</text>
          <text x="567" y="150" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#202124">4B. Model Training</text>
          <text x="567" y="166" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#202124">(100% CNN)</text>
          <text x="567" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#1A73E8">Step 0&ndash;5</text>
          <text x="645" y="138" text-anchor="middle" font-size="17" font-weight="700" fill="#1A73E8">&rarr;</text>

          <rect x="654" y="48" width="138" height="172" rx="12" fill="#FFF" stroke="#EA4335" stroke-width="2.4"/>
          <rect x="654" y="48" width="138" height="28" rx="10" fill="#EA4335"/>
          <text x="723" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 5</text>
          <text x="723" y="100" text-anchor="middle" font-family="Poppins, Arial" font-size="12" font-weight="700" fill="#C5221F">Evaluation</text>
          <text x="723" y="134" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#202124">Test Set 1&times;,</text>
          <text x="723" y="150" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#202124">Polos vs Ramai</text>
          <text x="723" y="166" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#202124">&amp; Bootstrap CI</text>
          <text x="723" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#C5221F">Step 6&ndash;7</text>
          <text x="803" y="138" text-anchor="middle" font-size="15" fill="#9AA0A6">&rarr;</text>

          <rect x="826" y="48" width="114" height="172" rx="12" fill="#FFF" stroke="#DADCE0" stroke-width="1.5"/>
          <rect x="826" y="48" width="114" height="28" rx="10" fill="#5F6368"/>
          <text x="883" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 6</text>
          <text x="883" y="106" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#3C4043">Deployment</text>
          <text x="883" y="142" text-anchor="middle" font-family="Roboto, Arial" font-size="9.6" fill="#5F6368">Inferensi nyata</text>
          <text x="883" y="158" text-anchor="middle" font-family="Roboto, Arial" font-size="9.6" fill="#5F6368">&amp; demo aplikasi</text>
          <text x="883" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" fill="#5F6368">P08</text>
        </svg>
      </div>
      <div class="callout" style="margin-top:10px; font-size:11.8px;">
        <strong>6 Fase Baku CRISP-DM:</strong> <strong>P06</strong> (Fase 1&ndash;3) &rarr; <strong>P07</strong> (Fase 4&ndash;5) &rarr; <strong>P08</strong> (pendalaman <em>Error Analysis &amp; Grad-CAM</em> di bawah Evaluation + <strong>Fase 6 Deployment</strong>).
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S03 · PETA ALUR 4 BAGIAN & SINKRONISASI NOTEBOOK (SEL 01–29) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Peta Alur 4 Bagian & Sel Notebook" data-notes="Alokasi waktu: 2.5 menit. Memetakan seluruh materi P07 menjadi 4 blok belajar terstruktur (Fase 4A, Fase 4B, Fase 5, dan Penutup/Output) lengkap dengan nomor sel pada half-code-project-2.ipynb." style="justify-content:space-between;">
      <div>{_head("PETA BELAJAR &amp; EKSEKUSI 1-TO-1 &middot; SLIDE &harr; NOTEBOOK", 'Struktur Materi P07: <span class="hl-blue">4 Bagian Terstruktur</span> (30 Sel)', "SEL 01–30 · RUN ALL")}</div>
      <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:12px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-blue" style="padding:15px 14px; border:1.8px solid #4285F4; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill blue" style="font-size:10px;">BAGIAN 1 · FASE 4A</span><code>Sel 03–14</code></div>
            <h3 style="font-family:var(--font-title); font-size:15.5px; color:#1A73E8; margin:9px 0 6px;">Persiapan &amp; Model Selection</h3>
            <ul style="font-size:11.3px; color:#202124; padding-left:16px; line-height:1.52; display:flex; flex-direction:column; gap:4px;">
              <li>Upload <code>dataset_frozen_final.zip</code> &amp; kunci Test</li>
              <li>Pahami CNN, GAP vs Flatten, &amp; <code>class_weight</code></li>
              <li>Adu 5 kandidat CNN di Validation &rarr; pilih pemenang</li>
            </ul>
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:8px; padding:7px 9px; font-family:var(--font-code); font-size:9.8px; color:#1A73E8; font-weight:700;">Out: 02_model_selection.csv</div>
        </div>
        <div class="card tint-green" style="padding:15px 14px; border:1.8px solid #34A853; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill green" style="font-size:10px;">BAGIAN 2 · FASE 4B</span><code>Sel 16–21</code></div>
            <h3 style="font-family:var(--font-title); font-size:15.5px; color:#137333; margin:9px 0 6px;">Model Training &amp; Export</h3>
            <ul style="font-size:11.3px; color:#202124; padding-left:16px; line-height:1.52; display:flex; flex-direction:column; gap:4px;">
              <li>Cara kerja 1 Epoch, Adam &amp; Loss</li>
              <li>Eksperimen A/B: Tanpa vs Aug EDA P06</li>
              <li>3 Callbacks + simpan &amp; reload bersih <code>.keras</code></li>
            </ul>
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:8px; padding:7px 9px; font-family:var(--font-code); font-size:9.8px; color:#137333; font-weight:700;">Out: model_final.keras</div>
        </div>
        <div class="card tint-red" style="padding:15px 14px; border:1.8px solid #EA4335; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill red" style="font-size:10px;">BAGIAN 3 · FASE 5</span><code>Sel 23–27</code></div>
            <h3 style="font-family:var(--font-title); font-size:15.5px; color:#C5221F; margin:9px 0 6px;">Evaluation &amp; Analisis</h3>
            <ul style="font-size:11.3px; color:#202124; padding-left:16px; line-height:1.52; display:flex; flex-direction:column; gap:4px;">
              <li>Test Vault 1&times; &rarr; Matrix, F1 &amp; CI 95%</li>
              <li>Polos vs Ramai &amp; Kalibrasi Confidence</li>
              <li>Bedah akar masalah &amp; rekomendasi perbaikan</li>
            </ul>
          </div>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:8px; padding:7px 9px; font-family:var(--font-code); font-size:9.8px; color:#C5221F; font-weight:700;">Out: 04_eval &amp; analysis.json</div>
        </div>
        <div class="card" style="padding:15px 14px; border:1.8px solid #202124; background:#202124; color:#FFF; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill dark" style="background:#3C4043; font-size:10px;">BAGIAN 4 · PENUTUP</span><span style="font-family:var(--font-code); font-size:10px; color:#81C995; font-weight:700;">Sel 29–30</span></div>
            <h3 style="font-family:var(--font-title); font-size:15.5px; color:#8AB4F8; margin:9px 0 6px;">Paket Hasil, Kamus &amp; P08</h3>
            <ul style="font-size:11.3px; color:#E8EAED; padding-left:16px; line-height:1.52; display:flex; flex-direction:column; gap:4px;">
              <li>Model Card jujur &amp; <code>last_conv_layer</code></li>
              <li>Checklist otomatis 6 syarat kelulusan</li>
              <li>Kamus istilah &amp; 3 pelajaran utama</li>
            </ul>
          </div>
          <div style="background:#303134; border:1px solid #5F6368; border-radius:8px; padding:7px 9px; font-family:var(--font-code); font-size:9.3px; color:#81C995; font-weight:700;">Out: FrozenVision_model_results.zip</div>
        </div>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; background:#F8F9FA; border:1px solid #DADCE0; border-radius:11px; padding:9px 14px; font-size:11.3px; margin-top:10px;">
        <span><strong>Ritme Belajar Tiap Bagian:</strong> Pahami Konsep &amp; Analogi &rarr; Lihat Bukti/Simulator Nyata &rarr; Bedah <em>Kenapa Hasilnya Begitu</em> &rarr; Cek Pemahaman (Q&amp;A).</span>
        <span class="gate-pill gate-ok" style="font-size:10px;">100% CNN &middot; Zero sklearn</span>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S04 · TUJUAN PROYEK, 3 KRITERIA SUKSES & EKSPEKTASI REALISTIS [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Tujuan Proyek & Ekspektasi Realistis" data-notes="Alokasi waktu: 2.5 menit. Menetapkan 3 kriteria keberhasilan proyek P07 secara ilmiah sekaligus menyamakan ekspektasi realistis untuk CNN dari nol pada dataset kecil 240 foto." style="justify-content:space-between;">
      <div>{_head("RUANG LINGKUP &middot; STANDAR ILMIAH", 'Tujuan Proyek, <span class="hl-blue">3 Kriteria Sukses</span> &amp; Ekspektasi Realistis', "PRINSIP EKSPERIMEN")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-blue" style="padding:17px; border:1.5px solid #4285F4; justify-content:space-between;">
          <div>
            <span class="pill blue">KRITERIA 1 · SELEKSI ADIL</span>
            <h3 style="font-family:var(--font-title); font-size:15.5px; color:#1A73E8; margin:9px 0 7px;">Kalahkan Baseline di Validation</h3>
            <p style="font-size:11.9px; line-height:1.55; color:#202124;">Model CNN terpilih wajib melampaui tebakan polos <em>Majority Class</em> pada Validation Set dengan aturan pemilihan transparan (<code>Val Macro-F1</code> &amp; <em>tie-break</em>).</p>
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:8px 11px; font-size:10.8px; color:#1A73E8; font-weight:700;">Aturan keras: Test Set haram dipakai memilih model!</div>
        </div>
        <div class="card tint-green" style="padding:17px; border:1.5px solid #34A853; justify-content:space-between;">
          <div>
            <span class="pill green">KRITERIA 2 · TRAINING TERJAGA</span>
            <h3 style="font-family:var(--font-title); font-size:15.5px; color:#137333; margin:9px 0 7px;">Riwayat Rapi &amp; Bobot Terbaik Aman</h3>
            <p style="font-size:11.9px; line-height:1.55; color:#202124;">Training memakai <code>class_weight</code> Train, uji A/B Augmentasi EDA P06, serta 3 Callbacks (<code>Checkpoint</code>, <code>EarlyStopping</code>, <code>ReduceLR</code>) + <code>CSVLogger</code>.</p>
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:8px 11px; font-size:10.8px; color:#137333; font-weight:700;"><code>model_final.keras</code> wajib bisa dimuat ulang 100%!</div>
        </div>
        <div class="card tint-red" style="padding:17px; border:1.5px solid #EA4335; justify-content:space-between;">
          <div>
            <span class="pill red">KRITERIA 3 · LAPORAN JUJUR</span>
            <h3 style="font-family:var(--font-title); font-size:15.5px; color:#C5221F; margin:9px 0 7px;">Laporkan F1, Polos vs Ramai &amp; CI</h3>
            <p style="font-size:11.9px; line-height:1.55; color:#202124;">Test Set dibuka <strong>tepat 1&times;</strong>: laporkan Confusion Matrix, metrik tiap karakter, selisih latar Polos vs Ramai, serta rentang ketidakpastian <strong>Bootstrap CI 95%</strong>.</p>
          </div>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:9px; padding:8px 11px; font-size:10.8px; color:#C5221F; font-weight:700;">Kesalahan bukan kegagalan—tapi data untuk P08!</div>
        </div>
      </div>
      <div class="callout yellow" style="margin-top:10px; font-size:11.8px;">
        <strong>Ekspektasi Realistis (Penting!):</strong> Melatih 100% CNN dari nol (bobot acak) pada hanya <code>{sp['train']['total']}</code> foto latih dan diuji pada lokasi baru yang belum pernah dilihat <strong>wajar jika belum mencapai 90%</strong>. Fokus kita adalah <strong>metodologi yang benar, bebas bocor, dan mampu membaca diagnosis data secara ilmiah</strong>.
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S05 · PEMBATAS BAB 1: CRISP-DM FASE 4A — PERSIAPAN & MODEL SELECTION [2.0m]
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="BAGIAN 1 &middot; CRISP-DM FASE 4A (STEP 0 S.D. STEP 3)",
            title="Persiapan &amp; Model Selection",
            description="Memverifikasi input dari P06, memahami anatomi CNN &amp; pilihan head, lalu mengadu 5 kandidat CNN secara adil di Validation Set tanpa menyentuh Test Set.",
            chips=[
                ("1", "Verifikasi &amp; Kunci Test (Sel 03–06)", "Upload dataset_frozen_final.zip, cache uint8, &amp; kunci Test Vault"),
                ("2", "Konsep CNN &amp; Baseline (Sel 08–09)", "Anatomi 512&times;512, GAP vs Flatten, Majority &amp; class_weight"),
                ("3", "Adu 5 Kandidat CNN (Sel 11–14)", "Eksperimen terkontrol C1–C5 di Validation &rarr; pilih pemenang"),
            ],
            footer_label=footer,
            data_title="Bagian 1 — Fase 4A: Model Selection",
            notes="Alokasi waktu: 2.0 menit. Pembatas masuk Bagian 1: CRISP-DM Fase 4A Persiapan Input dan Model Selection (Step 0 hingga Step 3).",
        )
    )

    # =========================================================================
    # S06 · STEP 0 SETUP COLAB & UPLOAD dataset_frozen_final.zip (SEL 03–04) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 0: Upload dataset_frozen_final.zip &amp; Manifest" data-notes="Alokasi waktu: 2.5 menit. Step 0 pada Sel 03-04: kunci SEED=42, cek CPU/GPU dengan pengingat Colab T4 GPU, unggah dataset_frozen_final.zip dengan ekstraksi anti-cache basi, dan baca ready_to_train.json." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; STEP 0 SETUP &amp; INPUT", 'Upload <span class="hl-blue"><code>dataset_frozen_final.zip</code></span> &amp; Baca <span class="hl-green">Manifest P06</span>', "SEL 03–04")}</div>
      <div style="display:grid; grid-template-columns:0.96fr 1.04fr; gap:14px; flex:1; min-height:0; margin-top:12px;">
        <div style="display:flex; flex-direction:column; gap:10px;">
          <div class="card tint-blue" style="flex:1; padding:13px 16px; border:1.5px solid #4285F4; justify-content:center; gap:5px;">
            <div style="display:flex; justify-content:space-between;"><strong style="color:#1A73E8; font-size:13px;">0.1 Kunci SEED=42 &amp; Cek Perangkat</strong><code>Sel 03</code></div>
            <div style="font-size:11.6px; line-height:1.5;">Mengunci angka acak (<code>SEED=42</code>) agar urutan batch &amp; inisialisasi bobot awal konsisten, plus otomatis mengingatkan jika T4 GPU Colab belum aktif.</div>
          </div>
          <div class="card tint-yellow" style="flex:1; padding:13px 16px; border:1.5px solid #FBBC04; justify-content:center; gap:5px;">
            <div style="display:flex; justify-content:space-between;"><strong style="color:#B06000; font-size:13px;">0.2 Ekstraksi Aman Anti-Cache Basi</strong><code>Sel 04</code></div>
            <div style="font-size:11.6px; line-height:1.5;">Mencatat jejak ukuran &amp; waktu file <code>dataset_frozen_final.zip</code>—jika zip baru diunggah, folder lama otomatis dibersihkan lalu diekstrak ulang.</div>
          </div>
          <div class="card tint-green" style="flex:1; padding:13px 16px; border:1.5px solid #34A853; justify-content:center; gap:5px;">
            <div style="display:flex; justify-content:space-between;"><strong style="color:#137333; font-size:13px;">0.3 Konfigurasi Dinamis (Anti-Hardcode)</strong><code>Sel 04</code></div>
            <div style="font-size:11.6px; line-height:1.5;"><code>CLASS_NAMES</code>, <code>IMG_SIZE={d['img_size']}</code>, &amp; <code>BATCH_SIZE={d['batch_size']}</code> dibaca otomatis dari <code>ready_to_train.json</code> agar 100% sinkron dengan P06.</div>
          </div>
        </div>
        <div class="card" style="padding:16px 18px; background:#202124; color:#E8EAED; justify-content:center; gap:10px;">
          <div style="font-family:var(--font-title); font-size:11.8px; font-weight:700; color:#8AB4F8;">INPUT DARI P06 &rarr; KONFIGURASI P07 (SEL 04)</div>
          <pre style="font-family:var(--font-code); font-size:10.3px; line-height:1.62; margin:0; color:#E8EAED;"># Ekstrak dataset_frozen_final.zip (cek stamp anti-cache basi)
MANIFEST = json.loads((DATA_DIR / "ready_to_train.json").read_text())

CLASS_NAMES = list(MANIFEST["classes"])
# -> {d['classes']}
IMG_SIZE    = int(MANIFEST["img_size"])    # {d['img_size']}
BATCH_SIZE  = int(MANIFEST["batch_size"])  # {d['batch_size']}</pre>
          <div style="background:#303134; border-radius:8px; padding:10px 12px; font-family:var(--font-code); font-size:10.2px; color:#81C995; line-height:1.55;">
            Dataset : {d['dataset_name']} ({n_tot} foto · {df_mb} MB)<br/>
            Split   : Train {sp['train']['total']} · Val {sp['val']['total']} · Test {sp['test']['total']} (0 bocor)
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S07 · STEP 1 VERIFIKASI DATA, CACHE uint8 & KUNCI TEST SET (SEL 06) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 1: Verifikasi Data &amp; Kunci Test Set" data-notes="Alokasi waktu: 2.5 menit. Step 1 pada Sel 06: mencocokkan file fisik dengan manifest P06, audit 0 overlap lokasi dan hash, bangun train_ds dan val_ds dengan cache uint8 4x hemat RAM, serta mengunci Test Set." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; STEP 1 VALIDASI INPUT", 'Verifikasi Dataset, Cache <code>uint8</code> &amp; <span class="hl-red">Kunci Test Set</span>', "SEL 06 · TEST VAULT")}</div>
      <div style="display:grid; grid-template-columns:1.12fr 0.88fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <div class="card-top-bar bar-blue"></div>
          <img src="assets/P07/batch_preview.png" alt="Pratinjau Batch Input" style="width:100%; max-height:310px; object-fit:contain; margin-top:4px;"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px;">
          <div class="card tint-green" style="padding:13px 15px; border:1.5px solid #34A853; gap:6px;">
            <span class="pill green">AUDIT INPUT &amp; CACHE HEMAT RAM</span>
            <div style="font-size:11.5px; line-height:1.58;">
              &bull; <strong>Train:</strong> <code>{sp['train']['total']}</code> foto ({sp['train']['polos']}P / {sp['train']['ramai']}R · {sp['train']['sessions']} lokasi)<br/>
              &bull; <strong>Validation:</strong> <code>{sp['val']['total']}</code> foto ({sp['val']['polos']}P / {sp['val']['ramai']}R · {sp['val']['sessions']} lokasi)<br/>
              &bull; <strong>Overlap Sesi &amp; Hash:</strong> <code>0</code> &middot; <strong>Cache:</strong> <code>uint8</code> (~180 MB vs ~720 MB float32 &rarr; <strong>4&times; hemat RAM</strong>!)
            </div>
          </div>
          <div class="card tint-red" style="flex:1; padding:13px 15px; border:2px solid #EA4335; justify-content:center; gap:7px;">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span class="pill red">&#128274; TEST SET DIKUNCI</span>
              <code>TEST_SET_USED = False</code>
            </div>
            <div style="font-size:11.5px; line-height:1.56;">
              Folder <code>test/</code> (<strong>{sp['test']['total']} foto</strong> = <code>{sp['test']['polos']} Polos + {sp['test']['ramai']} Ramai</code>) <strong>sengaja belum dimuat</strong> di Step 1. Seperti amplop soal ujian akhir, Test Set baru dibuka <strong>1&times;</strong> di <strong>Step 6</strong>.
            </div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S08 · KONSEP INTI: ANATOMI 100% CNN STANDAR (512×512 → SOFTMAX 5) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konsep: Anatomi 100% CNN Standar" data-notes="Alokasi waktu: 2.5 menit. Menjelaskan alur 1 foto 512x512 melewati Rescaling internal, 4 blok Conv2D dan MaxPooling2D bertahap (tepi, tekstur, bagian tubuh, bentuk utuh), Head, hingga Softmax 5 kelas." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; KONSEP ARSITEKTUR", 'Bagaimana 1 Foto <code>512&times;512</code> Diproses <span class="hl-blue">100% CNN Standar</span>?', "SEL 11 · build_cnn()")}</div>
      <div class="card" style="padding:14px 16px; flex:1; min-height:0; margin-top:10px; justify-content:space-between; gap:10px;">
        <svg viewBox="0 0 980 222" style="width:100%; height:auto;">
          <rect x="6" y="22" width="118" height="172" rx="12" fill="#E8F0FE" stroke="#4285F4" stroke-width="2"/>
          <text x="65" y="46" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#1A73E8">INPUT</text>
          <text x="65" y="74" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="11" font-weight="700" fill="#202124">512&times;512&times;3</text>
          <text x="65" y="94" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">Piksel 0..255</text>
          <rect x="16" y="118" width="98" height="58" rx="8" fill="#FFF" stroke="#4285F4"/>
          <text x="65" y="140" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#1A73E8">Rescaling</text>
          <text x="65" y="156" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.8" fill="#3C4043">1/255 [0..1]</text>
          <text x="65" y="170" text-anchor="middle" font-family="Roboto, Arial" font-size="8.3" fill="#5F6368">Di dalam model</text>
          <text x="135" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="#5F6368">&rarr;</text>

          <rect x="146" y="16" width="142" height="184" rx="12" fill="#FCE8E6" stroke="#EA4335" stroke-width="2"/>
          <text x="217" y="40" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#C5221F">BLOK 1 (Stem)</text>
          <text x="217" y="64" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.4" fill="#202124">Conv2D(16, 3&times;3, s=2)</text>
          <text x="217" y="82" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.4" fill="#202124">[+ BN] + ReLU</text>
          <text x="217" y="100" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.4" fill="#202124">MaxPool2D(2&times;2)</text>
          <rect x="160" y="122" width="114" height="62" rx="8" fill="#FFF" stroke="#EA4335"/>
          <text x="217" y="143" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#C5221F">128&times;128&times;16</text>
          <text x="217" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="8.8" fill="#3C4043">Tahap 1: Garis,</text>
          <text x="217" y="174" text-anchor="middle" font-family="Roboto, Arial" font-size="8.8" fill="#3C4043">tepi &amp; kontras</text>
          <text x="299" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="#5F6368">&rarr;</text>

          <rect x="310" y="16" width="142" height="184" rx="12" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
          <text x="381" y="40" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#B06000">BLOK 2</text>
          <text x="381" y="64" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.4" fill="#202124">Conv2D(32, 3&times;3, s=2)</text>
          <text x="381" y="82" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.4" fill="#202124">[+ BN] + ReLU</text>
          <text x="381" y="100" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.4" fill="#202124">MaxPool2D(2&times;2)</text>
          <rect x="324" y="122" width="114" height="62" rx="8" fill="#FFF" stroke="#FBBC04"/>
          <text x="381" y="143" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#B06000">32&times;32&times;32</text>
          <text x="381" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="8.8" fill="#3C4043">Tahap 2: Warna</text>
          <text x="381" y="174" text-anchor="middle" font-family="Roboto, Arial" font-size="8.8" fill="#3C4043">&amp; tekstur baju</text>
          <text x="463" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="#5F6368">&rarr;</text>

          <rect x="474" y="16" width="150" height="184" rx="12" fill="#E8F0FE" stroke="#4285F4" stroke-width="2"/>
          <text x="549" y="40" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#1A73E8">BLOK 3 &amp; 4</text>
          <text x="549" y="64" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" fill="#202124">Conv2D(64) &rarr; Pool</text>
          <text x="549" y="82" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" fill="#202124">Conv2D(128) &rarr; Pool</text>
          <text x="549" y="100" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" fill="#202124">(strides=1, [+L2])</text>
          <rect x="488" y="122" width="122" height="62" rx="8" fill="#FFF" stroke="#4285F4"/>
          <text x="549" y="143" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#1A73E8">16&times;16 &rarr; 8&times;8&times;128</text>
          <text x="549" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="8.8" fill="#3C4043">Tahap 3: Bentuk</text>
          <text x="549" y="174" text-anchor="middle" font-family="Roboto, Arial" font-size="8.8" fill="#1A73E8" font-weight="700">Target Grad-CAM P08</text>
          <text x="635" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="#5F6368">&rarr;</text>

          <rect x="646" y="16" width="150" height="184" rx="12" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
          <text x="721" y="40" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#137333">HEAD &amp; DROPOUT</text>
          <text x="721" y="64" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#137333">GAP / GAP+GMP</text>
          <text x="721" y="82" text-anchor="middle" font-family="Roboto, Arial" font-size="9.1" fill="#5F6368">atau Flatten+D256</text>
          <text x="721" y="100" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.1" fill="#202124">Dropout(0.2&ndash;0.35)</text>
          <rect x="660" y="122" width="122" height="62" rx="8" fill="#FFF" stroke="#34A853"/>
          <text x="721" y="143" text-anchor="middle" font-family="Roboto, Arial" font-size="9.2" font-weight="700" fill="#137333">Meringkas Peta</text>
          <text x="721" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="8.6" fill="#3C4043">Peta 3D &rarr; Vektor 1D</text>
          <text x="721" y="174" text-anchor="middle" font-family="Roboto, Arial" font-size="8.6" fill="#5F6368">(dibedah di Slide 09)</text>
          <text x="807" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="#5F6368">&rarr;</text>

          <rect x="818" y="22" width="154" height="172" rx="12" fill="#202124" stroke="#202124" stroke-width="2"/>
          <text x="895" y="52" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#8AB4F8">OUTPUT</text>
          <text x="895" y="82" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#FFF">Dense(5, softmax)</text>
          <text x="895" y="112" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#E8EAED">5 Probabilitas</text>
          <text x="895" y="130" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#81C995">Total = 100%</text>
          <text x="895" y="164" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" fill="#FBBC04">argmax &rarr; Kelas</text>
        </svg>
        <div style="display:flex; justify-content:space-between; align-items:center; background:#F8F9FA; border:1px solid #DADCE0; border-radius:10px; padding:8px 14px; font-family:var(--font-code); font-size:10.3px;">
          <span style="color:#5F6368; font-weight:700;">JEJAK TENSOR:</span>
          <span style="color:#1A73E8;">512&times;512&times;3</span><span>&rarr;</span>
          <span style="color:#C5221F;">128&times;128&times;16</span><span>&rarr;</span>
          <span style="color:#B06000;">32&times;32&times;32</span><span>&rarr;</span>
          <span style="color:#1A73E8;">16&times;16&times;64</span><span>&rarr;</span>
          <span style="color:#137333; font-weight:700;">8&times;8&times;128</span><span>&rarr;</span>
          <span style="color:#202124; font-weight:700;">5 Kelas</span>
        </div>
      </div>
      <div class="callout green" style="margin-top:8px; font-size:11.6px;">
        <strong>Inti Arsitektur:</strong> Makin dalam blok konvolusi, ukuran gambar makin <strong>kecil</strong> (<code>512&rarr;8</code>) tapi jumlah peta fitur makin <strong>kaya</strong> (<code>3&rarr;128</code>), sehingga CNN berubah dari pembaca piksel menjadi pembaca bentuk karakter!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S09 · KONSEP KUNCI (BARU): GAP vs GAP+GMP vs FLATTEN & BATCHNORM [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konsep: GAP vs GAP+GMP vs Flatten &amp; BatchNorm" data-notes="Alokasi waktu: 3.0 menit. Membandingkan tiga jenis Head perangkum peta fitur 8x8x128 (GAP, GAP+GMP, dan Flatten+Dense) serta fungsi dan risiko BatchNorm pada dataset kecil agar peserta memahami desain 5 kandidat CNN." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; KONSEP KUNCI HEAD &amp; REGULARISASI", 'Mengubah Peta <code>8&times;8&times;128</code> ke Prediksi: <span class="hl-green">GAP</span> vs <span class="hl-blue">GAP+GMP</span> vs <span class="hl-red">Flatten</span>', "KUNCI DESAIN C1–C5")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:13px; flex:1; min-height:0; margin-top:11px;">
        <div class="card tint-green" style="padding:15px; border:1.8px solid #34A853; justify-content:space-between; gap:10px;">
          <div>
            <span class="pill green">1. GAP (Global Average Pooling)</span>
            <h3 style="font-family:var(--font-title); font-size:15px; color:#137333; margin:9px 0 6px;">Ambil Rata-Rata Tiap Peta <code>8&times;8</code></h3>
            <p style="font-size:11.6px; line-height:1.54; color:#202124;">Setiap lembar fitur <code>8&times;8</code> (64 kotak) diringkas menjadi <strong>1 angka rata-rata</strong>. Hasilnya cuma <strong>128 angka</strong> masuk ke <code>Dense(5)</code>.</p>
          </div>
          <svg viewBox="0 0 280 96" style="width:100%; height:auto; background:#FFF; border:1px solid #A8DAB5; border-radius:10px;">
            <rect x="14" y="16" width="64" height="64" rx="6" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
            <line x1="35" y1="16" x2="35" y2="80" stroke="#A8DAB5"/><line x1="57" y1="16" x2="57" y2="80" stroke="#A8DAB5"/>
            <line x1="14" y1="37" x2="78" y2="37" stroke="#A8DAB5"/><line x1="14" y1="59" x2="78" y2="59" stroke="#A8DAB5"/>
            <text x="46" y="92" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.5" fill="#5F6368">8&times;8 (&times;128)</text>
            <text x="103" y="53" text-anchor="middle" font-size="16" font-weight="700" fill="#137333">&rarr;</text>
            <rect x="124" y="28" width="52" height="40" rx="8" fill="#34A853"/>
            <text x="150" y="52" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">MEAN</text>
            <text x="196" y="53" text-anchor="middle" font-size="16" font-weight="700" fill="#137333">&rarr;</text>
            <rect x="214" y="18" width="52" height="60" rx="8" fill="#E6F4EA" stroke="#137333" stroke-width="1.5"/>
            <text x="240" y="45" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="11" font-weight="700" fill="#137333">128</text>
            <text x="240" y="61" text-anchor="middle" font-family="Roboto, Arial" font-size="8.5" fill="#3C4043">angka</text>
          </svg>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:8px 10px; font-size:10.7px; line-height:1.48;">
            <strong style="color:#137333;">Plus:</strong> Super hemat (<code>98K</code> params), tahan overfit di data kecil.<br/>
            <strong style="color:#5F6368;">Minus:</strong> Posisi objek ikut dirata-ratakan.
          </div>
        </div>
        <div class="card tint-blue" style="padding:15px; border:1.8px solid #4285F4; justify-content:space-between; gap:10px;">
          <div>
            <span class="pill blue">2. GAP + GMP (Avg + Max)</span>
            <h3 style="font-family:var(--font-title); font-size:15px; color:#1A73E8; margin:9px 0 6px;">Gabung Rata-Rata + Nilai Puncak</h3>
            <p style="font-size:11.6px; line-height:1.54; color:#202124;">Selain rata-rata (<code>GAP</code>), kita ambil juga <strong>1 angka tertinggi (<code>GMP</code>)</strong> di tiap peta untuk menangkap ciri tajam figurin kecil. Hasil: <strong>256 angka</strong>.</p>
          </div>
          <svg viewBox="0 0 280 96" style="width:100%; height:auto; background:#FFF; border:1px solid #C6DAFC; border-radius:10px;">
            <rect x="14" y="16" width="64" height="64" rx="6" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
            <rect x="35" y="37" width="22" height="22" fill="#4285F4" opacity="0.8"/>
            <text x="46" y="92" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.5" fill="#5F6368">8&times;8 (&times;128)</text>
            <text x="98" y="53" text-anchor="middle" font-size="16" font-weight="700" fill="#1A73E8">&rarr;</text>
            <rect x="116" y="14" width="62" height="28" rx="7" fill="#34A853"/>
            <text x="147" y="32" text-anchor="middle" font-family="Poppins, Arial" font-size="9.5" font-weight="700" fill="#FFF">GAP 128</text>
            <rect x="116" y="52" width="62" height="28" rx="7" fill="#4285F4"/>
            <text x="147" y="70" text-anchor="middle" font-family="Poppins, Arial" font-size="9.5" font-weight="700" fill="#FFF">GMP 128</text>
            <text x="196" y="53" text-anchor="middle" font-size="16" font-weight="700" fill="#1A73E8">&rarr;</text>
            <rect x="214" y="18" width="52" height="60" rx="8" fill="#E8F0FE" stroke="#1A73E8" stroke-width="1.5"/>
            <text x="240" y="45" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="11" font-weight="700" fill="#1A73E8">256</text>
            <text x="240" y="61" text-anchor="middle" font-family="Roboto, Arial" font-size="8.5" fill="#3C4043">angka</text>
          </svg>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:8px 10px; font-size:10.7px; line-height:1.48;">
            <strong style="color:#1A73E8;">Plus:</strong> Tetap ringan (<code>99K</code> params) + peka fitur menonjol.<br/>
            <strong style="color:#5F6368;">Catatan:</strong> Di C3 diuji bersama <code>BatchNorm + L2</code>.
          </div>
        </div>
        <div class="card tint-red" style="padding:15px; border:1.8px solid #EA4335; justify-content:space-between; gap:10px;">
          <div>
            <span class="pill red">3. Flatten + Dense(256)</span>
            <h3 style="font-family:var(--font-title); font-size:15px; color:#C5221F; margin:9px 0 6px;">Buka Semua <code>8&times;8&times;128</code> Jadi 1 Baris</h3>
            <p style="font-size:11.6px; line-height:1.54; color:#202124;">Semua <strong>8.192 kotak</strong> disusun lurus lalu disambung penuh ke 256 neuron: <code>8.192 &times; 256 = 2,1 juta bobot</code> dalam satu lapisan saja!</p>
          </div>
          <svg viewBox="0 0 280 96" style="width:100%; height:auto; background:#FFF; border:1px solid #F6AEA9; border-radius:10px;">
            <rect x="14" y="16" width="64" height="64" rx="6" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.6"/>
            <text x="46" y="52" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#C5221F">8&times;8&times;128</text>
            <text x="95" y="53" text-anchor="middle" font-size="16" font-weight="700" fill="#C5221F">&rarr;</text>
            <rect x="110" y="34" width="76" height="26" rx="6" fill="#EA4335"/>
            <text x="148" y="51" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#FFF">8.192 baris</text>
            <text x="200" y="53" text-anchor="middle" font-size="16" font-weight="700" fill="#C5221F">&rarr;</text>
            <rect x="214" y="16" width="54" height="64" rx="8" fill="#FCE8E6" stroke="#C5221F" stroke-width="1.5"/>
            <text x="241" y="42" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="10.5" font-weight="700" fill="#C5221F">2,2M</text>
            <text x="241" y="58" text-anchor="middle" font-family="Roboto, Arial" font-size="8.2" fill="#C5221F">params!</text>
            <text x="241" y="72" text-anchor="middle" font-family="Roboto, Arial" font-size="7.8" fill="#5F6368">(22&times; C2)</text>
          </svg>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:9px; padding:8px 10px; font-size:10.7px; line-height:1.48;">
            <strong style="color:#C5221F;">Risiko Utama:</strong> <code>22&times;</code> lebih berat (<code>2,2 juta</code> params) &rarr; sangat mudah menghafal 240 foto latih (<em>overfitting</em>)!
          </div>
        </div>
      </div>
      <div class="callout yellow" style="margin-top:10px; font-size:11.5px;">
        <strong>Apa itu <code>BatchNormalization</code> (BN) &amp; <code>L2</code>?</strong> <strong>BN</strong> menormalkan rata-rata tiap batch agar latihan cepat, <em>namun</em> pada <code>batch=16</code> &amp; lokasi foto yang berbeda antar-split, statistik Train bisa tidak cocok di Val (<em>domain shift</em>). <strong>L2 (1e-4)</strong> memberi penalti agar bobot tidak membengkak.
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S10 · KONSEP KUNCI: PARAMETERS vs HYPERPARAMETERS [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konsep: Parameters vs Hyperparameters" data-notes="Alokasi waktu: 2.5 menit. Membedakan Parameters yang dipelajari otomatis saat model.fit dengan Hyperparameters yang kita atur sebelum training memakai analogi sederhana." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; KONSEP MODEL SELECTION", '<span class="hl-blue">Parameters</span> vs <span class="hl-red">Hyperparameters</span> pada CNN', "APA YANG KITA ATUR?")}</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-blue" style="padding:17px; border:2px solid #4285F4; justify-content:space-between;">
          <div>
            <span class="pill blue">PARAMETERS (DIPELAJARI MESIN)</span>
            <h3 style="font-family:var(--font-title); font-size:16.5px; color:#1A73E8; margin:9px 0 6px;">Analogi: Isi Catatan di Otak Murid</h3>
            <p style="font-size:11.5px; color:#3C4043; margin-bottom:9px;">Berubah <strong>otomatis</strong> setiap batch oleh Optimizer (<code>Adam</code>) agar tebakan makin akurat.</p>
            <div style="display:flex; flex-direction:column; gap:7px; font-size:11.8px;">
              <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:9px 12px;"><strong>Bobot Kernel <code>Conv2D</code>:</strong> angka <code>3&times;3</code> pencari tepi, warna rambut, &amp; pola gaun.</div>
              <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:9px 12px;"><strong>Bobot &amp; Bias <code>Dense</code>:</strong> skor penentu 5 karakter Frozen di lapisan akhir.</div>
              <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:9px 12px;"><strong>Skala <code>BatchNormalization</code>:</strong> angka penstabil rata-rata &amp; sebaran aktivasi tiap blok.</div>
            </div>
          </div>
          <div style="font-family:var(--font-code); font-size:10.8px; color:#1A73E8; font-weight:700;">Jumlahnya dicek via: model.count_params()</div>
        </div>
        <div class="card tint-red" style="padding:17px; border:2px solid #EA4335; justify-content:space-between;">
          <div>
            <span class="pill red">HYPERPARAMETERS (KITA TENTUKAN)</span>
            <h3 style="font-family:var(--font-title); font-size:16.5px; color:#C5221F; margin:9px 0 6px;">Analogi: Metode Belajar dari Guru</h3>
            <p style="font-size:11.5px; color:#3C4043; margin-bottom:9px;">Ditetapkan <strong>sebelum</strong> <code>model.fit()</code> berjalan—inilah yang kita bandingkan di Model Selection!</p>
            <div style="display:flex; flex-direction:column; gap:7px; font-size:11.8px;">
              <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:9px; padding:9px 12px;"><strong>Kedalaman &amp; Regularisasi:</strong> <code>3</code> vs <code>4</code> blok, <code>BatchNorm</code> ON/OFF, &amp; penalti <code>L2</code>.</div>
              <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:9px; padding:9px 12px;"><strong>Jenis Head:</strong> <code>GAP</code> vs <code>GAP+GMP</code> vs <code>Flatten+Dense(256)</code>.</div>
              <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:9px; padding:9px 12px;"><strong>Learning Rate &amp; Dropout:</strong> <code>1e-3</code> (stabil) vs <code>1e-2</code> (agresif), Dropout <code>0.2–0.35</code>.</div>
            </div>
          </div>
          <div style="font-family:var(--font-code); font-size:10.8px; color:#C5221F; font-weight:700;">Diuji sistematis lewat 5 Kandidat C1&ndash;C5!</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S11 · STEP 2 BASELINE MAJORITY CLASS & CARA KERJA CLASS WEIGHT (SEL 08–09) [3.0m]
    # =========================================================================
    cw_map = bl.get("class_weight", {})
    tr_cnts = bl.get("train_class_counts", {})
    cw_rows = "".join(
        f'<tr><td><strong>{k.title()}</strong></td><td style="font-family:var(--font-code);">{tr_cnts.get(k, 0)} foto</td>'
        f'<td style="font-family:var(--font-code); font-weight:700; color:{"#C5221F" if v > 1.03 else ("#137333" if v < 0.95 else "#202124")};">{v:.2f}&times;</td></tr>'
        for k, v in cw_map.items()
    )
    slides.append(f"""
    <section class="slide" data-title="Step 2: Baseline Majority &amp; Class Weight" data-notes="Alokasi waktu: 2.5 menit. Step 2 pada Sel 08-09: menetapkan patokan minimum Majority Class, menjelaskan kenapa Macro-F1 jatuh ke 7.3 persen, dan memaparkan rumus serta tabel class_weight khusus dari Train Set." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; STEP 2 PATOKAN &amp; BOBOT KELAS", 'Baseline <span class="hl-yellow" style="color:#B06000;">Majority Class</span> &amp; Cara Kerja <span class="hl-blue"><code>class_weight</code></span>', "SEL 08–09")}</div>
      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:15px; flex:1; min-height:0; margin-top:11px;">
        <div class="card tint-yellow" style="padding:16px 18px; border:2px solid #FBBC04; justify-content:space-between;">
          <div>
            <span class="pill yellow">1. LANTAI MINIMUM (TEBAK {bl['majority_label'].upper()})</span>
            <h3 style="font-family:var(--font-title); font-size:16.5px; color:#202124; margin:9px 0 6px;">Seberapa Bagus "Tebak Malas"?</h3>
            <p style="font-size:11.8px; line-height:1.54; color:#202124;">
              Kelas terbanyak di Train adalah <strong>{bl['majority_label']}</strong> (<code>{bl['train_count']}/{bl['train_total']}</code>). Jika model malas menebak <em>semua</em> 63 foto Val sebagai {bl['majority_label']}:
            </p>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
            <div style="background:#FFF; border:1.5px solid #FDE293; border-radius:10px; padding:10px; text-align:center;">
              <div style="font-size:10px; font-weight:700; color:#5F6368;">VAL ACCURACY</div>
              <div style="font-family:var(--font-code); font-size:24px; font-weight:700; color:#B06000;">{bl['val_accuracy']:.1f}%</div>
            </div>
            <div style="background:#FFF; border:1.5px solid #F6AEA9; border-radius:10px; padding:10px; text-align:center;">
              <div style="font-size:10px; font-weight:700; color:#5F6368;">VAL MACRO-F1</div>
              <div style="font-family:var(--font-code); font-size:24px; font-weight:700; color:#C5221F;">{bl['val_macro_f1']:.1f}%</div>
            </div>
          </div>
          <div style="background:#FFF; border:1px solid #FDE293; border-radius:9px; padding:9px 11px; font-size:11.1px; line-height:1.48;">
            <strong>Kenapa Macro-F1 cuma {bl['val_macro_f1']:.1f}%?</strong> Karena 4 karakter lain mendapat F1 = <code>0%</code>! Rata-ratanya: <code>(0+0+36.4+0+0) / 5 = 7.3%</code>. Inilah bukti Macro-F1 langsung membongkar model malas!
          </div>
        </div>
        <div class="card" style="padding:16px 18px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <span class="pill blue" style="margin-top:4px;">2. PENYEIMBANG: CLASS WEIGHT (TRAIN ONLY)</span>
            <p style="font-size:11.5px; line-height:1.5; margin-top:7px; color:#202124;">
              Rumus: <code>bobot = 240 / (5 &times; jumlah_foto_kelas)</code>. Kelas lebih sedikit (Olaf) diberi denda kesalahan lebih tinggi agar model belajar adil:
            </p>
            <table class="tbl-clean" style="font-size:11px; margin-top:7px;">
              <thead><tr><th>Karakter</th><th>Jumlah Train</th><th>Bobot Loss</th></tr></thead>
              <tbody>{cw_rows}</tbody>
            </table>
          </div>
          <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:9px; padding:8px 11px; font-size:10.9px; line-height:1.45;">
            <strong>Metrik NumPy Murni (Sel 08):</strong> <code>confusion_matrix_np</code> &amp; <code>bootstrap_ci_np</code> dibangun tanpa <code>scikit-learn</code>.
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S12 · STEP 3.1 LAB INTERAKTIF 5 KANDIDAT CNN (SEL 12) [3.5m]
    # =========================================================================
    cand_btns = []
    for c in cands:
        star = " &#9733;" if c["selected"] else ""
        head_s = _head_label(c)
        bn_s = "+BN" if c["use_bn"] else ""
        l2_s = "+L2" if float(c.get("l2", 0.0)) > 0 else ""
        cand_btns.append(
            f'<button type="button" class="cand-btn" id="cand-card-{c["key"]}" style="flex:1; justify-content:center;" onclick="setP07Cand(\'{c["key"]}\')">'
            f'<div style="display:flex; justify-content:space-between; align-items:center;">'
            f'<strong style="font-family:var(--font-title); font-size:11.8px; color:#202124;">{c["code"]} &middot; {c["label"]}{star}</strong>'
            f'<span style="font-family:var(--font-code); font-size:10px; color:#5F6368;">{_fmt_int(c["params"])} params</span>'
            f'</div>'
            f'<div style="font-size:10.3px; color:#5F6368;">{c["blocks"]} blok{bn_s}{l2_s} &middot; {head_s} &middot; LR {float(c["lr"]):.0e} &rarr; Val F1 <strong>{c["val_macro_f1"]:.1f}%</strong></div>'
            f'</button>'
        )
    slides.append(f"""
    <section class="slide" id="sim-cand-slide" data-title="Step 3.1: Bedah 5 Kandidat CNN (Interaktif)" data-notes="Alokasi waktu: 3.0 menit. Step 3.1 pada Sel 12: membedah 5 kandidat 100% CNN standar secara interaktif. Klik tiap kartu untuk melihat tujuan uji, temuan nyata di Validation, dan susunan layer." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; STEP 3.1 MODEL SELECTION (INTERAKTIF)", 'Bedah <span class="hl-blue">5 Kandidat CNN</span>: Tujuan Uji &amp; Temuan Nyata', "SEL 12 · KLIK KANDIDAT")}</div>
      <div style="display:grid; grid-template-columns:1.03fr 0.97fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
          {''.join(cand_btns)}
        </div>
        <div class="card" style="padding:15px 17px; border:1.8px solid #4285F4; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-top:4px;">
              <h3 id="cand-det-title" style="font-family:var(--font-title); font-size:14.8px; color:#202124; margin:0;"></h3>
              <span id="cand-det-badge" class="pill green" style="font-size:10px; white-space:nowrap;"></span>
            </div>
            <p id="cand-det-lesson" style="font-size:11.6px; color:#3C4043; margin-top:7px; line-height:1.48;"></p>
          </div>
          <div id="cand-det-kpi" style="display:grid; grid-template-columns:1fr 1fr; gap:8px;"></div>
          <div>
            <div style="font-size:9.8px; font-weight:700; color:#5F6368; margin-bottom:5px; letter-spacing:0.04em;">SUSUNAN LAYER CNN (INPUT 512&times;512):</div>
            <div id="cand-det-stack" style="display:flex; flex-wrap:wrap; align-items:center; gap:4px;"></div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S13 · STEP 3.2 ATURAN MAIN SELEKSI YANG ADIL (SEL 13) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 3.2: 5 Aturan Main Seleksi Adil" data-notes="Alokasi waktu: 2.5 menit. Step 3.2 pada Sel 13: menjelaskan 5 aturan eksperimen terkontrol agar perbandingan 5 kandidat CNN objektif dan bebas data leakage." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; STEP 3.2 PROTOKOL EKSPERIMEN", '5 Aturan Main <span class="hl-blue">Seleksi yang Adil</span> (Terkontrol)', "SEL 13 · FAIR BUDGET")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:12px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-blue" style="padding:15px; border:1.5px solid #4285F4; gap:6px;">
          <span class="pill blue">ATURAN 1</span>
          <strong style="font-size:14px; color:#1A73E8;">Data, Bobot &amp; Seed Identik</strong>
          <p style="font-size:11.7px; line-height:1.52;">Kelima kandidat memakai <code>train_ds</code> ({sp['train']['total']}), <code>val_ds</code> ({sp['val']['total']}), <code>class_weight</code>, &amp; <code>SEED=42</code> yang sama persis.</p>
        </div>
        <div class="card tint-blue" style="padding:15px; border:1.5px solid #4285F4; gap:6px;">
          <span class="pill blue">ATURAN 2</span>
          <strong style="font-size:14px; color:#1A73E8;">Anggaran Epoch Adil</strong>
          <p style="font-size:11.7px; line-height:1.52;">Maksimal <code>25</code> epoch + <code>EarlyStopping(val_loss, patience=8)</code> agar setiap kandidat mendapat peluang belajar setara.</p>
        </div>
        <div class="card tint-yellow" style="padding:15px; border:1.5px solid #FBBC04; gap:6px;">
          <span class="pill yellow">ATURAN 3</span>
          <strong style="font-size:14px; color:#B06000;">Dinilai via Val Macro-F1</strong>
          <p style="font-size:11.7px; line-height:1.52;">Bukan sekadar Accuracy—supaya model yang hanya menebak 1 karakter tidak pernah bisa menang.</p>
        </div>
        <div class="card tint-green" style="padding:15px; border:1.5px solid #34A853; gap:6px;">
          <span class="pill green">ATURAN 4 · TIE-BREAK</span>
          <strong style="font-size:14px; color:#137333;">Imbang &rarr; Pilih Lebih Ringan</strong>
          <p style="font-size:11.7px; line-height:1.52;"><em>Tie-break</em> (pemecah seri): bila selisih <code>Val Macro-F1</code> &lt; <code>2.0 pp</code>, pilih kandidat berparameter lebih hemat.</p>
        </div>
        <div class="card tint-red" style="grid-column:span 2; padding:15px; border:2px solid #EA4335; justify-content:center; gap:6px;">
          <span class="pill red">ATURAN 5 · PALING PENTING</span>
          <strong style="font-size:15px; color:#C5221F;">Test Set Dilarang Keras Disentuh Saat Seleksi!</strong>
          <p style="font-size:11.9px; line-height:1.54;">Jika kita memilih arsitektur memakai Test Set, skor ujian akhir menjadi curang (<em>data leakage</em>). Semua keputusan pemilihan kandidat 100% selesai di <strong>Validation Set</strong>.</p>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S14 · STEP 3.3 HASIL SELEKSI 5 KANDIDAT DI VALIDATION (SEL 14) [3.0m]
    # =========================================================================
    rows_html = [
        f'<tr style="background:#FEF7E0;">'
        f'<td><code>BL</code></td>'
        f'<td><strong>Baseline Majority Class</strong> (tebak semua {bl["majority_label"]})</td>'
        f'<td>&ndash;</td><td>&ndash;</td><td>&ndash;</td>'
        f'<td style="font-family:var(--font-code);">0 (0.00 MB)</td>'
        f'<td style="font-family:var(--font-code);">&ndash;</td>'
        f'<td style="font-family:var(--font-code);">{bl["val_accuracy"]:.1f}%</td>'
        f'<td style="font-family:var(--font-code); color:#B06000; font-weight:700;">{bl["val_macro_f1"]:.1f}%</td>'
        f'</tr>'
    ]
    for c in cands:
        cls_tr = ' class="win-row"' if c["selected"] else ""
        star = " &#9733;" if c["selected"] else ""
        head_s = _head_label(c)
        bn_s = "Ya" if c["use_bn"] else "Tidak"
        bar_col = "#137333" if c["selected"] else "#4285F4"
        rows_html.append(
            f'<tr{cls_tr}>'
            f'<td><code>{c["code"]}</code>{star}</td>'
            f'<td>{c["label"]}</td>'
            f'<td>{bn_s}</td>'
            f'<td>{head_s}</td>'
            f'<td><code>{float(c["lr"]):.0e}</code></td>'
            f'<td style="font-family:var(--font-code);">{_fmt_int(c["params"])} ({c["size_mb"]:.2f} MB)</td>'
            f'<td style="font-family:var(--font-code);">Ep {c["best_epoch"]}/{c["epochs_ran"]}</td>'
            f'<td style="font-family:var(--font-code);">{c["val_acc"]:.1f}%</td>'
            f'<td style="min-width:115px;">'
            f'<div style="display:flex; align-items:center; gap:6px;">'
            f'<div style="flex:1; height:7px; background:#E8EAED; border-radius:999px; overflow:hidden;"><div style="width:{max(3.0, min(100.0, c["val_macro_f1"])):.1f}%; height:100%; background:{bar_col};"></div></div>'
            f'<span style="font-family:var(--font-code); font-weight:700; min-width:38px; text-align:right;">{c["val_macro_f1"]:.1f}%</span>'
            f'</div></td>'
            f'</tr>'
        )
    slides.append(f"""
    <section class="slide" data-title="Step 3.3: Tabel Hasil Seleksi 5 Kandidat" data-notes="Alokasi waktu: 2.5 menit. Step 3.3 pada Sel 14: menampilkan tabel hasil eksekusi nyata Baseline dan 5 kandidat CNN di Validation Set beserta bar progres Val Macro-F1." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; STEP 3.3 HASIL EKSPERIMEN NYATA", 'Tabel Seleksi <span class="hl-green">5 Kandidat CNN</span> di Validation Set', "SEL 14 · 02_model_selection.csv")}</div>
      <div class="card" style="padding:15px 17px; flex:1; min-height:0; margin-top:10px; justify-content:center;">
        <table class="tbl-clean" style="font-size:11.4px;">
          <thead>
            <tr>
              <th>Kode</th><th>Kandidat CNN</th><th>BN</th><th>Head</th><th>LR</th><th>Parameters (Bobot)</th><th>Best Ep</th><th>Val Acc</th><th>Val Macro-F1</th>
            </tr>
          </thead>
          <tbody>
            {''.join(rows_html)}
          </tbody>
        </table>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-top:10px;">
        <div class="callout green" style="font-size:11.5px;">
          <strong>&#9733; Pemenang Mutlak:</strong> <code>{win_sel['winner_code']}</code> ({win_sel['winner_label']}) &mdash; Val Macro-F1 <strong>{win_sel['val_macro_f1']:.1f}%</strong> (hampir <strong>6&times;</strong> di atas Baseline <code>{bl['val_macro_f1']:.1f}%</code>!).
        </div>
        <div class="callout yellow" style="font-size:11.5px;">
          <strong>Sorotan Menarik:</strong> Kenapa <code>C3 (+BN)</code> &amp; <code>C5 (2,2 Juta params)</code> justru jauh kalah dari <code>C2 (98K params)</code>? Kita bedah kurvanya di slide berikutnya!
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S15 · STEP 3.4 DIAGNOSIS KURVA 5 KANDIDAT: KENAPA C2 MENANG? (SEL 13) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 3.4: Diagnosis Kurva 5 Kandidat CNN" data-notes="Alokasi waktu: 3.0 menit. Step 3.4 pada Sel 13: membedah 4 pola nyata dari kurva 5 kandidat — C1 underfit, C2 menang stabil, C3 kena BatchNorm domain shift, serta C4 LR terlalu besar dan C5 Flatten overfit cepat." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; STEP 3.4 DIAGNOSIS VISUAL", 'Diagnosis Kurva 5 Kandidat: <span class="hl-green">Kenapa C2 Menang</span> &amp; C3/C4/C5 Kalah?', "SEL 13 · SMALL MULTIPLES")}</div>
      <div class="card" style="padding:9px; flex:1; min-height:0; margin-top:8px; justify-content:center; align-items:center;">
        <div class="card-top-bar bar-blue"></div>
        <img src="assets/P07/selection_curves_5cand.png" alt="Kurva 5 Kandidat CNN" style="width:100%; max-height:272px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:9px; margin-top:8px;">
        <div class="card tint-blue" style="display:block; padding:9px 11px; border:1px solid #C6DAFC; font-size:10.6px; line-height:1.45;">
          <strong style="color:#1A73E8;">C1 (Underfit · {c_by_code['C1']['val_macro_f1']:.1f}%):</strong><br/>
          3 blok (23.9K) terlalu sempit &rarr; <code>val_loss</code> mentok di <code>{c_by_code['C1']['best_val_loss']:.2f}</code>.
        </div>
        <div class="card tint-green" style="display:block; padding:9px 11px; border:1.5px solid #34A853; font-size:10.6px; line-height:1.45;">
          <strong style="color:#137333;">&#9733; C2 (Stabil · {c_by_code['C2']['val_macro_f1']:.1f}%):</strong><br/>
          GAP 98K tanpa BN paling konsisten: <code>val_loss</code> turun mulus ke <code>{c_by_code['C2']['best_val_loss']:.2f}</code>!
        </div>
        <div class="card tint-yellow" style="display:block; padding:9px 11px; border:1px solid #FDE293; font-size:10.6px; line-height:1.45;">
          <strong style="color:#B06000;">C3 (BN Shift · {c_by_code['C3']['val_macro_f1']:.1f}%):</strong><br/>
          Train melesat <code>79%</code> tapi Val macet <code>19%</code> karena statistik BN beda lokasi!
        </div>
        <div class="card tint-red" style="display:block; padding:9px 11px; border:1px solid #F6AEA9; font-size:10.6px; line-height:1.45;">
          <strong style="color:#C5221F;">C4 &amp; C5 ({c_by_code['C4']['val_macro_f1']:.1f}% / {c_by_code['C5']['val_macro_f1']:.1f}%):</strong><br/>
          C4 <code>LR 1e-2</code> meledak (loss <code>5.8</code>); C5 <code>2.2M</code> overfit cepat usai Ep 6.
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S16 · STEP 3.5 KEPUTUSAN RESMI PEMENANG VALIDATION (SEL 14) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 3.5: Keputusan Pemenang Validation" data-notes="Alokasi waktu: 2.5 menit. Step 3.5 pada Sel 14: merangkum kandidat CNN pemenang seleksi dan 3 alasan ilmiah mengapa C2 dipilih lanjut ke tahap Model Training." style="justify-content:space-between;">
      <div>{_head("FASE 4A &middot; STEP 3.5 KEPUTUSAN SELEKSI", 'Pemenang Validation: <span class="hl-green">' + win_sel["winner_code"] + ' &middot; ' + win_sel["winner_label"] + '</span>', "SEL 14 · KEPUTUSAN")}</div>
      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-green" style="padding:18px; border:2px solid #34A853; justify-content:space-between;">
          <div>
            <span class="pill green">&#9733; KANDIDAT TERPILIH MASUK FASE 4B</span>
            <h3 style="font-family:var(--font-title); font-size:19.5px; color:#137333; margin:10px 0 8px;">{win_sel['winner_code']} &middot; {win_sel['winner_label']}</h3>
            <p style="font-size:12.2px; line-height:1.58;">Arsitektur <strong>paling tepat untuk dataset kecil</strong>: cukup dalam untuk menangkap bentuk karakter (4 blok), namun cukup hemat bobot (<code>GAP</code>) sehingga tidak mudah menghafal latar.</p>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px;">
            <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:10px; text-align:center;">
              <div style="font-size:9.8px; color:#5F6368; font-weight:700;">VAL MACRO-F1</div>
              <div style="font-family:var(--font-code); font-size:19px; font-weight:700; color:#137333;">{win_sel['val_macro_f1']:.1f}%</div>
            </div>
            <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:10px; text-align:center;">
              <div style="font-size:9.8px; color:#5F6368; font-weight:700;">VAL ACC</div>
              <div style="font-family:var(--font-code); font-size:19px; font-weight:700; color:#1A73E8;">{win_sel['val_acc']:.1f}%</div>
            </div>
            <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:10px; text-align:center;">
              <div style="font-size:9.8px; color:#5F6368; font-weight:700;">PARAMETERS</div>
              <div style="font-family:var(--font-code); font-size:15px; font-weight:700; color:#202124;">{_fmt_int(win_sel['params'])}</div>
              <div style="font-size:9.5px; color:#5F6368;">{win_sel['size_mb']:.2f} MB</div>
            </div>
          </div>
        </div>
        <div class="card" style="padding:18px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <span class="pill blue" style="margin-top:4px;">3 ALASAN ILMIAH KEPUTUSAN</span>
            <div style="display:flex; flex-direction:column; gap:10px; margin-top:12px; font-size:11.8px; line-height:1.54;">
              <div style="background:#F8F9FA; border-radius:9px; padding:10px 12px; border-left:4px solid #34A853;"><strong>1. Kalahkan Baseline Jauh:</strong> Val Macro-F1 (<code>{win_sel['val_macro_f1']:.1f}%</code>) jauh melampaui Majority Class (<code>{bl['val_macro_f1']:.1f}%</code>).</div>
              <div style="background:#F8F9FA; border-radius:9px; padding:10px 12px; border-left:4px solid #4285F4;"><strong>2. Lolos Aturan Tie-Break:</strong> Unggul mutlak &gt; <code>2.0 pp</code> dari kandidat lain (<code>{', '.join(win_sel['near_top_codes'])}</code>) dengan bobot ringan <code>0.37 MB</code>.</div>
              <div style="background:#FEF7E0; border-radius:9px; padding:10px 12px; border-left:4px solid #FBBC04;"><strong>3. Masih Bisa Naik:</strong> Di Ep 25 kurva <code>C2</code> masih terus membaik &rarr; saatnya dilatih penuh <code>60</code> epoch di <strong>Fase 4B</strong>!</div>
            </div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S17 · CEK PEMAHAMAN #1 — MODEL SELECTION (Q&A REVEAL) [2.5m]
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa-p07-1",
            qa_num=1,
            kicker="CEK PEMAHAMAN #1 &middot; FASE 4A MODEL SELECTION",
            title_html='Model Mana yang <span class="hl-blue">Lebih Layak Dipilih</span>?',
            question_html=(
                f'Pada hasil Selection, <code>C3 (+BatchNorm)</code> meraih Train Accuracy sangat tinggi (<code>79.2%</code>), '
                f'namun Val Macro-F1 hanya <code>{c_by_code["C3"]["val_macro_f1"]:.1f}%</code>. '
                f'Sementara <code>C2 (GAP)</code> punya Train <code>38.3%</code> tetapi Val Macro-F1 <code>{c_by_code["C2"]["val_macro_f1"]:.1f}%</code>. '
                f'Mengapa kita memilih <strong>C2</strong>?'
            ),
            choices=[
                "<strong>A.</strong> Karena C3 belum memakai Test Set untuk mengecek akurasi aslinya.",
                "<strong>B.</strong> Karena C3 menghafal 8 lokasi Train (domain shift BN) &amp; gagal generalisasi ke Val, sedangkan C2 jauh lebih baik pada lokasi baru.",
                "<strong>C.</strong> Karena model yang punya Train Accuracy lebih rendah selalu lebih bagus.",
            ],
            answer_html=(
                "<strong>Jawaban B benar!</strong> Tujuan Deep Learning adalah <strong>generalisasi ke foto baru</strong>, bukan menghafal foto latih. "
                "Pada dataset kecil dengan lokasi terpisah, <code>BatchNorm</code> di C3 cepat menghafal statistik batch Train namun gagal di lokasi Val baru—sementara <code>C2</code> terbukti unggul nyata di Validation Set."
            ),
            vis_q_html=(
                '<span class="pill blue">PERBANDINGAN NYATA SEL 14</span>'
                '<div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:10px; text-align:left;">'
                '<div style="background:#FFF; border:1.5px solid #FDE293; border-radius:10px; padding:12px;">'
                '<div style="font-weight:700; color:#B06000; font-size:12px;">C3 (+BN + L2)</div>'
                '<div style="font-family:var(--font-code); font-size:12px; margin-top:6px;">Train: <strong>79.2%</strong><br/>Val F1: <strong style="color:#C5221F;">15.2%</strong></div>'
                '</div>'
                '<div style="background:#FFF; border:1.5px solid #A8DAB5; border-radius:10px; padding:12px;">'
                '<div style="font-weight:700; color:#137333; font-size:12px;">C2 (4 Blok GAP)</div>'
                '<div style="font-family:var(--font-code); font-size:12px; margin-top:6px;">Train: <strong>38.3%</strong><br/>Val F1: <strong style="color:#137333;">41.8%</strong></div>'
                '</div></div>'
                '<div style="font-size:11.2px; color:#5F6368; margin-top:10px;">Pikirkan: angka mana yang mencerminkan kemampuan menghadapi lokasi baru?</div>'
            ),
            vis_a_html=(
                '<span class="pill green">&#10003; PELAJARAN KUNCI SELECTION</span>'
                '<div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:11px; padding:14px; margin-top:10px; text-align:left; font-size:12px; line-height:1.55;">'
                '<strong>1. Train tinggi &ne; model bagus!</strong> C3 mengalami <em>overfitting + BatchNorm domain shift</em>.<br/><br/>'
                '<strong>2. Patokan resmi = Validation Macro-F1.</strong> C2 menang telak (<code>41.8%</code> vs <code>15.2%</code>) tanpa pernah menyentuh Test Set.'
                '</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Cek Pemahaman #1: memastikan peserta paham kenapa skor Validation Macro-F1 menjadi patokan pemilihan kandidat, bukan Train Accuracy.",
            bar_color="blue",
            correct_choice="B",
            data_title="Cek Pemahaman #1: Model Selection",
        )
    )

    # =========================================================================
    # S18 · PEMBATAS BAB 2 (BARU): CRISP-DM FASE 4B — MODEL TRAINING [2.0m]
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-green",
            kicker="BAGIAN 2 &middot; CRISP-DM FASE 4B (STEP 4 &amp; STEP 5)",
            title="Model Training &amp; Export",
            description=f"Melatih pemenang seleksi ({win_sel['winner_code']} · 98K params) sampai puncak performanya hingga 60 epoch dengan 3 Callbacks, uji A/B Augmentasi EDA P06, lalu menyimpan model_final.keras bersih.",
            chips=[
                ("1", "Mekanisme &amp; Resep (Sel 16)", "Pahami siklus 1 Epoch, Adam, Loss &amp; skenario Run A vs Run B"),
                ("2", "Augmentasi &amp; 3 Callbacks (Sel 17–18)", "6 variasi cahaya/posisi (Train-Only) + penjaga anti-overfit"),
                ("3", "Diagnosis &amp; Reload .keras (Sel 19 &amp; 21)", "Bedah kenapa Run A menang + verifikasi reload identik 100%"),
            ],
            footer_label=footer,
            data_title="Bagian 2 — Fase 4B: Model Training",
            notes="Alokasi waktu: 2.0 menit. Pembatas masuk Bagian 2: CRISP-DM Fase 4B Model Training dan Export model_final.keras (Step 4 dan Step 5).",
        )
    )

    # =========================================================================
    # S19 · KONSEP INTI (BARU): APA YANG TERJADI DALAM 1 EPOCH TRAINING? [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konsep: Siklus 1 Epoch Training" data-notes="Alokasi waktu: 3.0 menit. Menjelaskan alur lengkap 1 putaran belajar CNN (1 Epoch = 15 batch x 16 foto = 240 foto): Forward Pass, Hitung Loss x class_weight, Backpropagation, Update Bobot oleh Adam, lalu evaluasi Validation." style="justify-content:space-between;">
      <div>{_head("FASE 4B &middot; KONSEP INTI TRAINING", 'Apa yang Sebenarnya Terjadi dalam <span class="hl-green">1 Epoch Training</span>?', "240 FOTO = 15 BATCH")}</div>
      <div class="card" style="padding:16px; flex:1; min-height:0; margin-top:10px; justify-content:space-between; gap:12px;">
        <svg viewBox="0 0 960 210" style="width:100%; height:auto;">
          <rect x="10" y="20" width="205" height="150" rx="14" fill="#E8F0FE" stroke="#4285F4" stroke-width="2"/>
          <rect x="10" y="20" width="205" height="30" rx="11" fill="#4285F4"/>
          <text x="112" y="40" text-anchor="middle" font-family="Poppins, Arial" font-size="10.8" font-weight="700" fill="#FFF">1. FORWARD PASS</text>
          <text x="112" y="76" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#1A73E8">Ambil 1 Batch (16 foto)</text>
          <text x="112" y="102" text-anchor="middle" font-family="Roboto, Arial" font-size="10.2" fill="#202124">Foto melewati 4 blok CNN</text>
          <text x="112" y="118" text-anchor="middle" font-family="Roboto, Arial" font-size="10.2" fill="#202124">&rarr; keluar tebakan probabilitas</text>
          <text x="112" y="148" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" fill="#1A73E8">Output: (16, 5) Softmax</text>
          <text x="228" y="98" text-anchor="middle" font-size="18" font-weight="700" fill="#5F6368">&rarr;</text>

          <rect x="242" y="20" width="212" height="150" rx="14" fill="#FCE8E6" stroke="#EA4335" stroke-width="2"/>
          <rect x="242" y="20" width="212" height="30" rx="11" fill="#EA4335"/>
          <text x="348" y="40" text-anchor="middle" font-family="Poppins, Arial" font-size="10.8" font-weight="700" fill="#FFF">2. HITUNG LOSS</text>
          <text x="348" y="76" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#C5221F">Seberapa Salah Tebakan?</text>
          <text x="348" y="102" text-anchor="middle" font-family="Roboto, Arial" font-size="10.2" fill="#202124">Cross-Entropy mengukur jarak</text>
          <text x="348" y="118" text-anchor="middle" font-family="Roboto, Arial" font-size="10.2" fill="#202124">tebakan vs label asli (&times; bobot)</text>
          <text x="348" y="148" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" fill="#C5221F">Loss kecil = makin tepat</text>
          <text x="467" y="98" text-anchor="middle" font-size="18" font-weight="700" fill="#5F6368">&rarr;</text>

          <rect x="480" y="20" width="212" height="150" rx="14" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
          <rect x="480" y="20" width="212" height="30" rx="11" fill="#FBBC04"/>
          <text x="586" y="40" text-anchor="middle" font-family="Poppins, Arial" font-size="10.8" font-weight="700" fill="#202124">3. BACKPROPAGATION</text>
          <text x="586" y="76" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#B06000">Cari Arah Perbaikan</text>
          <text x="586" y="102" text-anchor="middle" font-family="Roboto, Arial" font-size="10.2" fill="#202124">Menghitung gradien ke belakang</text>
          <text x="586" y="118" text-anchor="middle" font-family="Roboto, Arial" font-size="10.2" fill="#202124">untuk seluruh 98.085 bobot CNN</text>
          <text x="586" y="148" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" fill="#B06000">Bobot mana harus naik/turun?</text>
          <text x="705" y="98" text-anchor="middle" font-size="18" font-weight="700" fill="#5F6368">&rarr;</text>

          <rect x="718" y="20" width="232" height="150" rx="14" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
          <rect x="718" y="20" width="232" height="30" rx="11" fill="#34A853"/>
          <text x="834" y="40" text-anchor="middle" font-family="Poppins, Arial" font-size="10.8" font-weight="700" fill="#FFF">4. UPDATE BOBOT (ADAM)</text>
          <text x="834" y="76" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#137333">Geser Bobot &times; Learning Rate</text>
          <text x="834" y="102" text-anchor="middle" font-family="Roboto, Arial" font-size="10.2" fill="#202124">Adam memperbarui semua filter</text>
          <text x="834" y="118" text-anchor="middle" font-family="Roboto, Arial" font-size="10.2" fill="#202124">pelan-pelan (LR = 0.001)</text>
          <text x="834" y="148" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#137333">Ulang 15 batch = 1 EPOCH &#10003;</text>

          <path d="M 834 176 L 834 202 L 112 202 L 112 176" fill="none" stroke="#137333" stroke-width="2" stroke-dasharray="6,4"/>
          <rect x="210" y="186" width="540" height="24" rx="12" fill="#E6F4EA" stroke="#34A853" stroke-width="1.2"/>
          <text x="480" y="202" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#137333">Usai 15 batch (240 foto) &rarr; Uji di 63 foto Validation (tanpa ubah bobot!) &rarr; Epoch berikutnya</text>
        </svg>
      </div>
      <div class="callout" style="margin-top:10px; font-size:11.6px;">
        <strong>Analogi Sederhana:</strong> 1 <strong>Batch</strong> (16 foto) = 1 halaman latihan soal; 1 <strong>Epoch</strong> (15 batch = 240 foto) = 1 buku latihan selesai dibaca tuntas, lalu di akhir buku murid ikut kuis singkat (<strong>Validation</strong>) untuk mengecek apakah ia benar-benar paham!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S20 · STEP 4.1 RESEP MODEL TRAINING & EKSPERIMEN A/B (SEL 16) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 4.1: Resep Training &amp; Eksperimen A/B" data-notes="Alokasi waktu: 2.5 menit. Step 4.1 pada Sel 16: menetapkan bahan resep training lengkap (Adam, Cross-Entropy, class_weight, 60 epoch) serta desain eksperimen A/B membandingkan Run A tanpa augmentasi vs Run B dengan augmentasi EDA P06." style="justify-content:space-between;">
      <div>{_head("FASE 4B &middot; STEP 4.1 KONFIGURASI TRAINING", 'Resep <span class="hl-green">Model Training</span> &amp; Desain Eksperimen <span class="hl-blue">A / B</span>', "SEL 16 · KONFIGURASI")}</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-blue" style="padding:16px; border:1.5px solid #4285F4; justify-content:space-between;">
          <span class="pill blue">RESEP WAJIB KOMPILASI &amp; LATIH</span>
          <div style="display:flex; flex-direction:column; gap:8px; font-size:11.8px;">
            <div style="background:#FFF; border-radius:9px; padding:9px 12px; border:1px solid #C6DAFC;"><strong>Optimizer &amp; Loss:</strong> <code>Adam(lr={float(win_sel['config']['lr']):.0e})</code> + <code>SparseCategoricalCrossentropy</code>.</div>
            <div style="background:#FFF; border-radius:9px; padding:9px 12px; border:1px solid #C6DAFC;"><strong>Penyeimbang Kelas:</strong> <code>class_weight</code> (dari Train) agar 5 karakter diperlakukan adil.</div>
            <div style="background:#FFF; border-radius:9px; padding:9px 12px; border:1px solid #C6DAFC;"><strong>Anggaran Epoch:</strong> Maksimal <code>60</code> epoch (berhenti otomatis bila <code>val_loss</code> jenuh <code>12</code> epoch).</div>
            <div style="background:#FFF; border-radius:9px; padding:9px 12px; border:1px solid #C6DAFC;"><strong>Ekspor Bersih:</strong> Disimpan dengan <code>include_optimizer=False</code> (file 3&times; lebih ringan!).</div>
          </div>
        </div>
        <div class="card tint-green" style="padding:16px; border:1.5px solid #34A853; justify-content:space-between;">
          <span class="pill green">KENAPA HARUS EKSPERIMEN A/B?</span>
          <div style="display:flex; flex-direction:column; gap:10px; font-size:11.8px; flex:1; justify-content:center;">
            <div style="background:#FFF; border-radius:10px; padding:11px 14px; border-left:5px solid #4285F4;">
              <strong style="color:#1A73E8;">Run A · Tanpa Augmentasi (Kontrol)</strong><br/>
              Melatih <code>{win_sel['winner_code']}</code> memakai foto asli P06 (<code>Aug = OFF</code>) sebagai patokan murni.
            </div>
            <div style="background:#FFF; border-radius:10px; padding:11px 14px; border-left:5px solid #34A853;">
              <strong style="color:#137333;">Run B · Augmentasi Berbasis EDA P06</strong><br/>
              Menguji hipotesis: <em>apakah variasi cahaya &amp; posisi sintetis membantu generalisasi di Validation?</em>
            </div>
          </div>
          <div style="font-size:11.2px; color:#137333; font-weight:700;">Aturan Ilmiah: Jangan menebak—biarkan skor <code>Val Macro-F1</code> yang memutuskan!</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S21 · STEP 4.2 AUGMENTASI TRAIN-ONLY BERBASIS EDA P06 (SEL 17) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 4.2: Augmentasi Train-Only Berbasis EDA P06" data-notes="Alokasi waktu: 2.5 menit. Step 4.2 pada Sel 17: menampilkan 6 transformasi augmentasi lengkap dengan alasan spesifiknya dari temuan EDA P06 serta menegaskan aturan bahwa Val dan Test tetap 100 persen foto asli." style="justify-content:space-between;">
      <div>{_head("FASE 4B &middot; STEP 4.2 AUGMENTASI BERBASIS EDA P06", 'Augmentasi <span class="hl-green">Train-Only</span>: Apa yang Diubah &amp; Kenapa?', "SEL 17 · 6 VARIASI NYATA")}</div>
      <div class="card" style="padding:9px; flex:1; min-height:0; margin-top:8px; justify-content:center; align-items:center;">
        <div class="card-top-bar bar-green"></div>
        <img src="assets/P07/augmentation_preview.png" alt="Pratinjau Augmentasi 1 Foto ke 6 Variasi" style="width:100%; max-height:225px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div style="display:grid; grid-template-columns:1.32fr 0.68fr; gap:11px; margin-top:8px;">
        <div class="card tint-green" style="display:block; padding:10px 13px; border:1px solid #A8DAB5; font-size:10.8px; line-height:1.52;">
          <strong style="color:#137333;">Alasan Tiap Transformasi (Menyambung Temuan EDA P06):</strong><br/>
          &bull; <code>RandomBrightness(20%)</code> &amp; <code>Contrast(12%)</code> &rarr; EDA P06 menunjukkan latar Ramai lebih gelap &amp; bervariasi.<br/>
          &bull; <code>RandomFlip("horizontal")</code> &amp; <code>Rotation(5%)</code> &rarr; Sudut hadap/miring kamera wajar (tidak diputar 180&deg; terbalik!).<br/>
          &bull; <code>RandomTranslation(8%)</code> &amp; <code>Zoom(10%)</code> &rarr; Simulasi posisi figurin agak bergeser atau lebih dekat/jauh.
        </div>
        <div class="card tint-red" style="display:block; padding:10px 13px; border:1.5px solid #EA4335; font-size:10.8px; line-height:1.52;">
          <strong style="color:#C5221F;">Aturan Keras Metodologi:</strong><br/>
          Augmentasi <strong>hanya</strong> di-<code>map()</code> ke <code>train_aug_ds</code>.<br/>
          <code>val_ds</code> &amp; <code>test_ds</code> wajib <strong>100% foto asli</strong> agar ujian adil!
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S22 · STEP 4.3 TIGA CALLBACKS + CSVLOGGER (ANALOGI & BUKTI NYATA) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 4.3: 3 Callbacks &amp; CSVLogger" data-notes="Alokasi waktu: 2.5 menit. Step 4.3 pada Sel 16 dan 18: menjelaskan peran ModelCheckpoint (auto-save), EarlyStopping (rem darurat), ReduceLROnPlateau (pelankan langkah), dan CSVLogger langsung di lini masa epoch nyata." style="justify-content:space-between;">
      <div>{_head("FASE 4B &middot; STEP 4.3 PENJAGA TRAINING OTOMATIS", '3 Callbacks + <span class="hl-blue">CSVLogger</span>: Analogi &amp; Lini Masa Nyata', "SEL 16 &amp; 18")}</div>
      <div class="card" style="padding:9px; flex:1; min-height:0; margin-top:8px; justify-content:center; align-items:center;">
        <img src="assets/P07/training_callbacks_timeline.png" alt="Rekaman 3 Callbacks pada Epoch Nyata" style="width:100%; max-height:262px; object-fit:contain;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:8px;">
        <div class="card tint-green" style="display:block; padding:9px 12px; border:1px solid #A8DAB5; font-size:10.8px; line-height:1.48;">
          <strong style="color:#137333;">1. ModelCheckpoint (<em>Auto-Save</em>)</strong><br/>
          Menyimpan file <code>.keras</code> hanya saat <code>val_loss</code> mencetak rekor baru &rarr; terbaik di <strong>Epoch {sel_run['best_epoch']}</strong>.
        </div>
        <div class="card tint-red" style="display:block; padding:9px 12px; border:1px solid #F6AEA9; font-size:10.8px; line-height:1.48;">
          <strong style="color:#C5221F;">2. EarlyStopping (<em>Rem Darurat</em>)</strong><br/>
          <code>patience=12</code>: berhenti otomatis di <strong>Epoch {sel_run['epochs_ran']}</strong> &amp; memulihkan bobot terbaik Ep {sel_run['best_epoch']}.
        </div>
        <div class="card tint-yellow" style="display:block; padding:9px 12px; border:1px solid #FDE293; font-size:10.8px; line-height:1.48;">
          <strong style="color:#B06000;">3. ReduceLR (<em>Pelankan Langkah</em>)</strong><br/>
          <code>patience=4</code>: mengecilkan LR <code>&times;0.5</code> ({sel_run['lr_drops']}&times; turun) saat melandai + <code>CSVLogger</code> merekam tiap angka.
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S23 · STEP 4.4 RUN A vs RUN B INTERAKTIF (SLIDER EPOCH, WIDE SVG) [3.0m]
    # =========================================================================
    max_ep_both = max(len(trn["history_runA"]["epochs"]), len(trn["history_runB"]["epochs"]))
    slides.append(f"""
    <section class="slide" id="sim-run-slide" data-title="Step 4.4: Eksplorasi Run A vs Run B (Interaktif)" data-notes="Alokasi waktu: 3.0 menit. Step 4.4 pada Sel 18: eksplorasi interaktif per epoch untuk membandingkan Run A tanpa augmentasi melawan Run B dengan augmentasi berbasis EDA P06." style="justify-content:space-between;">
      <div>{_head("FASE 4B &middot; STEP 4.4 EKSPERIMEN A/B (INTERAKTIF)", 'Telusuri Perjalanan <span class="hl-blue">Run A</span> vs <span class="hl-green">Run B</span> per Epoch', "SEL 18 · GESER SLIDER")}</div>
      <div class="card" style="padding:13px 16px; flex:1; min-height:0; margin-top:10px; justify-content:space-between; gap:9px;">
        <div style="display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; background:#F8F9FA; border:1px solid #DADCE0; border-radius:10px; padding:8px 12px;">
          <div style="display:flex; align-items:center; gap:10px; flex:1; min-width:260px;">
            <strong id="run-ep-label" style="font-family:var(--font-code); font-size:12px; color:#C5221F; white-space:nowrap;">Epoch {sel_run['best_epoch']} / {max_ep_both}</strong>
            <input id="run-ep-slider" type="range" min="1" max="{max_ep_both}" value="{sel_run['best_epoch']}" oninput="setP07RunEpoch(this.value)" style="flex:1; accent-color:#1A73E8; cursor:pointer;"/>
          </div>
          <div style="display:flex; gap:6px;">
            <button type="button" class="btn-ui outline" style="padding:4px 9px; font-size:10.5px;" onclick="setP07RunEpoch(1)">Awal (Ep 1)</button>
            <button type="button" class="btn-ui" style="padding:4px 9px; font-size:10.5px;" onclick="setP07RunEpoch({sel_run['best_epoch']})">Best Ep {sel_run['best_epoch']} &#9733;</button>
            <button type="button" class="btn-ui outline" style="padding:4px 9px; font-size:10.5px;" onclick="setP07RunEpoch({max_ep_both})">Akhir (Ep {max_ep_both})</button>
          </div>
        </div>
        <div style="display:flex; justify-content:center; align-items:center; flex:1; min-height:0;">
          <svg id="run-compare-svg" viewBox="0 0 860 245" style="width:100%; max-height:270px;"></svg>
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
          <div id="run-kpi-a" class="card tint-blue" style="display:block; padding:10px 13px; border:1.5px solid #4285F4; font-size:11.3px; line-height:1.55;"></div>
          <div id="run-kpi-b" class="card tint-green" style="display:block; padding:10px 13px; border:1.5px solid #34A853; font-size:11.3px; line-height:1.55;"></div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S24 · STEP 4.5 DIAGNOSIS AKHIR: KENAPA RUN A MENGALAHKAN RUN B? (SEL 19) [3.0m]
    # =========================================================================
    gap_tv = round(sel_run["best_train_acc"] - sel_run["val_acc"], 1)
    if sel_run_key == "runA":
        why_run_text = (
            "Kombinasi 6 augmentasi sekaligus (terutama <code>Brightness 20% + Contrast 12% + Zoom</code>) terlalu berat bagi CNN kecil "
            "(<code>98K</code> params) dari nol &rarr; <code>val_loss</code> Run B mandek di Ep 9. <strong>Pelajaran:</strong> augmentasi harus diuji, bukan diasumsikan selalu menang!"
        )
    else:
        why_run_text = (
            "Variasi cahaya dan posisi berbasis EDA P06 membantu model lebih tahan terhadap perbedaan lokasi pemotretan di Validation Set."
        )

    slides.append(f"""
    <section class="slide" data-title="Step 4.5: Diagnosis Run A vs Run B" data-notes="Alokasi waktu: 3.0 menit. Step 4.5 pada Sel 19: membandingkan kurva penuh Loss dan Accuracy Run A vs Run B serta menjawab secara jujur mengapa Run A mengalahkan Run B pada CNN kecil 98K parameter." style="justify-content:space-between;">
      <div>{_head("FASE 4B &middot; STEP 4.5 DIAGNOSIS KURVA", 'Hasil A/B Training: <span class="hl-blue">Kenapa Run A Mengalahkan Run B?</span>', "SEL 19 · DIAGNOSIS")}</div>
      <div class="card" style="padding:9px; flex:1; min-height:0; margin-top:8px; justify-content:center; align-items:center;">
        <img src="assets/P07/training_runA_vs_runB.png" alt="Kurva Loss &amp; Accuracy Run A vs Run B" style="width:100%; max-height:262px; object-fit:contain;"/>
      </div>
      <div style="display:grid; grid-template-columns:0.86fr 0.86fr 1.28fr; gap:10px; margin-top:8px;">
        <div class="card tint-blue" style="display:block; padding:9px 12px; border:1.5px solid #4285F4; font-size:10.9px; line-height:1.48;">
          <strong style="color:#1A73E8;">&#9733; Run A (Tanpa Aug):</strong><br/>
          Ep* <code>{runA['best_epoch']}/{runA['epochs_ran']}</code> &middot; Val Loss <code>{runA['best_val_loss']:.2f}</code><br/>
          Val Acc <strong>{runA['val_acc']:.1f}%</strong> &middot; Val F1 <strong>{runA['val_macro_f1']:.1f}%</strong>
        </div>
        <div class="card tint-green" style="display:block; padding:9px 12px; border:1px solid #A8DAB5; font-size:10.9px; line-height:1.48;">
          <strong style="color:#137333;">Run B (6 Augmentasi):</strong><br/>
          Ep* <code>{runB['best_epoch']}/{runB['epochs_ran']}</code> &middot; Val Loss <code>{runB['best_val_loss']:.2f}</code><br/>
          Val Acc <strong>{runB['val_acc']:.1f}%</strong> &middot; Val F1 <strong>{runB['val_macro_f1']:.1f}%</strong>
        </div>
        <div class="card tint-yellow" style="display:block; padding:9px 12px; border:1.5px solid #FBBC04; font-size:10.7px; line-height:1.46;">
          <strong style="color:#B06000;">Penjelasan Jujur (Train {sel_run['best_train_acc']:.1f}% vs Val {sel_run['val_acc']:.1f}%, {gap_tv:+.1f} pp):</strong><br/>
          {why_run_text}
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S25 · STEP 5 SIMPAN & MUAT ULANG model_final.keras (SEL 21) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5: Simpan Bersih &amp; Muat Ulang .keras" data-notes="Alokasi waktu: 2.5 menit. Step 5 pada Sel 21: menyimpan model_final.keras tanpa state optimizer Adam (3x lebih ringan), memverifikasi skor Validation identik 100%, serta mencatat layer konvolusi terakhir untuk Grad-CAM di P08." style="justify-content:space-between;">
      <div>{_head("FASE 4B &rarr; FASE 5 &middot; STEP 5 VERIFIKASI ARTIFAK", 'Simpan Bersih &amp; Muat Ulang <span class="hl-green"><code>model_final.keras</code></span>', "SEL 21 · ASSERT IDENTIK")}</div>
      <div style="display:grid; grid-template-columns:1fr 34px 1fr 34px 1fr; align-items:center; gap:8px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-blue" style="padding:17px; border:1.5px solid #4285F4; height:268px; justify-content:center; gap:10px;">
          <span class="pill blue">1. EKSPOR BERSIH</span>
          <div style="font-size:11.6px; line-height:1.54;">
            Disimpan dengan <code>include_optimizer=False</code> (membuang riwayat Adam yang tidak perlu saat inferensi &rarr; <strong>3&times; lebih ringan</strong>).
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:9px; font-family:var(--font-code); font-size:10.5px; color:#1A73E8;">
            Ukuran : {trn['final_model_size_mb']} MB<br/>
            Params : {_fmt_int(win_sel['params'])}
          </div>
        </div>
        <div style="text-align:center; font-weight:800; font-size:20px; color:#1A73E8;">&rarr;</div>
        <div class="card" style="padding:17px; background:#202124; color:#E8EAED; height:268px; justify-content:center; gap:10px;">
          <span class="pill dark" style="background:#3C4043;">2. RELOAD &amp; GRAD-CAM</span>
          <pre style="font-family:var(--font-code); font-size:10px; line-height:1.6; margin:0; color:#81C995;">tf.keras.backend.clear_session()
model_final = tf.keras.models
  .load_model("model_final.keras",
              compile=False)

# Target Grad-CAM untuk P08:
# last_conv = "{last_conv}" ({last_act})</pre>
        </div>
        <div style="text-align:center; font-weight:800; font-size:20px; color:#137333;">&rarr;</div>
        <div class="card tint-green" style="padding:17px; border:2px solid #34A853; height:268px; justify-content:center; gap:10px;">
          <span class="pill green">3. BUKTI IDENTIK 100%</span>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:10px; font-family:var(--font-code); font-size:11px; line-height:1.68; color:#137333;">
            Val Acc : <strong>{sel_run['val_acc']:.2f}%</strong> &#10003;<br/>
            Val F1  : <strong>{sel_run['val_macro_f1']:.2f}%</strong> &#10003;<br/>
            Selisih : <code>0.00%</code>
          </div>
          <div style="font-size:10.9px; color:#202124;">Layer <code>Rescaling(1/255)</code> ikut tersimpan di dalam file!</div>
        </div>
      </div>
      <div class="callout green" style="font-size:11.6px;">
        <strong>Jaminan Kualitas:</strong> Karena memori RAM dibersihkan (<code>clear_session()</code>) lalu file dimuat ulang dan mencetak skor identik <code>0.00%</code> selisih, kita yakin file <code>model_final.keras</code> tidak korup dan siap diuji di <strong>Fase 5</strong> serta dipakai di <strong>P08</strong>!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S26 · CEK PEMAHAMAN #2 — MODEL TRAINING (Q&A REVEAL) [2.5m]
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa-p07-2",
            qa_num=2,
            kicker="CEK PEMAHAMAN #2 &middot; FASE 4B MODEL TRAINING",
            title_html='Mengapa <span class="hl-green">Run A</span> Dipilih Menggantikan <span class="hl-blue">Run B</span>?',
            question_html=(
                f'Di eksperimen A/B kita, <code>Run A (Tanpa Aug)</code> meraih Val Macro-F1 <strong>{runA["val_macro_f1"]:.1f}%</strong>, '
                f'sedangkan <code>Run B (6 Augmentasi)</code> hanya <strong>{runB["val_macro_f1"]:.1f}%</strong>. '
                f'Kesimpulan ilmiah mana yang paling tepat?'
            ),
            choices=[
                "<strong>A.</strong> Augmentasi selalu merusak model Deep Learning dan tidak boleh dipakai selamanya.",
                "<strong>B.</strong> Kekuatan 6 augmentasi sekaligus terlalu berat bagi CNN kecil (98K) dari nol, jadi kita pilih Run A sesuai bukti Validation—dan nanti bisa mencoba augmentasi lebih ringan.",
                "<strong>C.</strong> Kita tetap wajib memaksa memakai Run B meskipun skor Validation-nya jauh lebih rendah.",
            ],
            answer_html=(
                "<strong>Jawaban B benar!</strong> Dalam ilmu data, setiap ide—termasuk augmentasi—adalah <strong>hipotesis yang wajib diuji</strong>. "
                "Pada kapasitas 98K parameter dari nol, 6 distorsi bersamaan membuat pola sulit dipelajari (underfitting), sehingga memilih <code>Run A</code> secara objektif adalah keputusan terbaik."
            ),
            vis_q_html=(
                '<span class="pill green">HASIL EKSPERIMEN A/B (SEL 19)</span>'
                '<div style="display:flex; flex-direction:column; gap:10px; margin-top:10px; text-align:left;">'
                f'<div style="background:#E8F0FE; border:1.5px solid #4285F4; border-radius:10px; padding:11px;">'
                f'<strong style="color:#1A73E8;">Run A · Tanpa Aug</strong><br/>'
                f'<span style="font-family:var(--font-code); font-size:11.5px;">Val Acc {runA["val_acc"]:.1f}% · Val F1 <strong>{runA["val_macro_f1"]:.1f}%</strong></span></div>'
                f'<div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:10px; padding:11px;">'
                f'<strong style="color:#137333;">Run B · 6 Augmentasi</strong><br/>'
                f'<span style="font-family:var(--font-code); font-size:11.5px;">Val Acc {runB["val_acc"]:.1f}% · Val F1 <strong>{runB["val_macro_f1"]:.1f}%</strong></span></div>'
                '</div>'
            ),
            vis_a_html=(
                '<span class="pill blue">&#10003; PRINSIP EKSPERIMEN ILMIAH</span>'
                '<div style="background:#E8F0FE; border:1.5px solid #4285F4; border-radius:11px; padding:14px; margin-top:10px; text-align:left; font-size:12px; line-height:1.55;">'
                '<strong>1. Bukti &gt; Asumsi:</strong> Jangan memakai teknik hanya karena "katanya bagus".<br/><br/>'
                '<strong>2. Dosis yang pas:</strong> Augmentasi tetap bermanfaat, asalkan dosisnya (mis. hanya Flip + Rotasi tipis) sesuai kapasitas model!'
                '</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Cek Pemahaman #2: melatih pola pikir ilmiah bahwa keputusan Run A vs Run B selalu berdasarkan bukti Validation dan bukan asumsi.",
            bar_color="green",
            correct_choice="B",
            data_title="Cek Pemahaman #2: Model Training",
        )
    )

    return slides
