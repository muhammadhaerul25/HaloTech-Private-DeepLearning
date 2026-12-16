"""Slides 01–23 (Pembuka + Bagian 1 Error Analysis + Bagian 2 Grad-CAM) for P08 Final Project.

Structured Storytelling CRISP-DM Project Guide:
- Bagian 0 (S01–S04): Cover, 6 Fase Baku CRISP-DM, Peta 4 Bagian (30 Sel), & Kriteria Sukses.
- Bagian 1 (S05–S12): Pendalaman Fase 5A — Error Analysis Sistematis (Overconfident Errors, Top-8 Gallery, 5-Category Taxonomy, Shortcut Learning, Q&A #1).
- Bagian 2 (S13–S23): Pendalaman Fase 5B — Grad-CAM pada `relu_4`/`conv_4` (Diagram 4 Tahap, Anatomi, Audit 40 Foto Tengah vs Tepi, Inspektor 2x2 Interaktif, Counterfactual Blind Spot, Keterbatasan Ilmiah, Q&A #2, Rekap Fase 5).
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


def build_part1_slides(d: dict, footer: str) -> list[str]:
    ftr = f'<div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>'
    cls_colors = ["#4285F4", "#EA4335", "#1A73E8", "#34A853", "#FBBC04"]

    ts = d["test_summary"]
    es = d["error_summary"]
    ae = d["attention_extra"]
    over_list = d["top_overconfident"]
    quads = d["gradcam_quadrants"]
    bench = d["benchmark"]
    guard = d["guardrail"]
    gc_layer = es["gradcam_target_layer"]
    gc_shape = "×".join(str(x) for x in es["gradcam_feature_shape"])

    slides: list[str] = []

    # =========================================================================
    # S01 · COVER — P08 FINAL PROJECT [2.5m]
    # =========================================================================
    char_strip = "".join(
        f'<div style="background:#FFF; border-radius:9px; overflow:hidden; border:1px solid #DADCE0; border-top:3px solid {col}; text-align:center;">'
        f'<img src="assets/P08/thumb_{c}.jpg" alt="{lbl}" style="width:100%; aspect-ratio:1/1; object-fit:cover; display:block;"/>'
        f'<div style="font-family:var(--font-title); font-size:9.2px; font-weight:700; color:#202124; padding:3px 2px;">{lbl}</div>'
        f'</div>'
        for c, lbl, col in zip(d["classes"], d["class_labels"], cls_colors)
    )
    slides.append(f"""
    <section class="slide active" data-title="Cover — P08 Final Project" data-notes="Alokasi waktu: 2.5 menit. Cover P08 Final Project: penutup trilogi proyek CNN Frozen mencakup pendalaman Fase 5 (Error Analysis & Grad-CAM) dan Fase 6 CRISP-DM (Model Deployment & Demo Gradio)." style="background: radial-gradient(circle at 86% 24%, rgba(52,168,83,0.13) 0%, rgba(66,133,244,0.08) 38%, rgba(251,188,4,0.08) 70%, #FFFFFF 100%); justify-content: space-between;">
      <div class="cover-orb-br"></div>
      <div class="cluster-4" aria-hidden="true">
        <div class="c-circle"></div><div class="c-square"></div><div class="c-tri"></div><div class="c-pill"></div>
      </div>
      <div style="display:flex; align-items:center; gap:10px; z-index:2;">
        <div class="badge-pill"><span class="dot-group"><span class="d-b"></span><span class="d-r"></span><span class="d-y"></span><span class="d-g"></span></span>DEEP LEARNING TRACK &middot; P08 FINAL PROJECT &middot; CRISP-DM FASE 5B &amp; 6</div>
      </div>
      <div class="cover-grid" style="z-index:2; grid-template-columns:1.05fr 0.95fr; gap:26px;">
        <div>
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; letter-spacing:0.08em; color:#137333; text-transform:uppercase; margin-bottom:6px;">Penutup End-to-End Proyek CNN</div>
          <h1 style="font-size:42px; line-height:1.08; margin:0; color:#202124;">
            <span class="hl-blue">P08</span> &ndash; <span class="hl-green">Final Project</span>
          </h1>
          <div style="font-family:var(--font-title); font-size:19.5px; font-weight:700; color:#202124; margin-top:8px; line-height:1.25;">
            <span class="hl-red">Error Analysis</span>, <span class="hl-yellow" style="color:#B06000;">Grad-CAM</span> &amp; <span class="hl-green">Deployment</span>
          </div>
          <p class="lead" style="max-width:520px; margin-top:12px; font-size:13.8px; line-height:1.58; color:#3C4043;">
            Membedah kesalahan <code style="white-space:nowrap;">model_final.keras</code> lewat peta panas <strong>Grad-CAM</strong>, lalu mengubahnya menjadi <strong>aplikasi inferensi web Gradio</strong> yang siap dipakai pengguna nyata!
          </p>
          <div style="display:flex; flex-wrap:nowrap; gap:6px; margin-top:15px;">
            <span class="pill red" style="font-size:10.3px; padding:4px 10px; white-space:nowrap;">1. Error Analysis</span>
            <span class="pill yellow" style="font-size:10.3px; padding:4px 10px; white-space:nowrap;">2. Grad-CAM</span>
            <span class="pill green" style="font-size:10.3px; padding:4px 10px; white-space:nowrap;">3. Deployment</span>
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
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Dari Model P07 &rarr; Demo Nyata</span>
            <span class="pill green" style="font-size:10px; padding:2px 9px;">{d['model_size_mb']} MB &middot; {bench['predict_only_mean_ms']} ms</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:9px;">
            <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:10px; padding:7px; display:flex; align-items:center; gap:9px;">
              <img src="assets/P08/cover_orig.jpg" alt="Foto Uji Nyata" style="width:56px; height:56px; object-fit:cover; border-radius:7px; border:1.5px solid #4285F4;"/>
              <div>
                <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#1A73E8;">Foto Uji Asli</div>
                <div style="font-family:var(--font-code); font-size:10px; color:#202124; font-weight:700;">512&times;512 Letterbox</div>
              </div>
            </div>
            <div style="background:#E6F4EA; border:1px solid #A8DAB5; border-radius:10px; padding:7px; display:flex; align-items:center; gap:9px;">
              <img src="assets/P08/cover_gc.jpg" alt="Overlay Grad-CAM" style="width:56px; height:56px; object-fit:cover; border-radius:7px; border:1.5px solid #34A853;"/>
              <div>
                <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#137333;">Grad-CAM ({gc_layer})</div>
                <div style="font-family:var(--font-code); font-size:10px; color:#202124; font-weight:700;">Fokus + Guardrail</div>
              </div>
            </div>
          </div>
          <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:6px;">
            {char_strip}
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.6px; font-weight:700; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:9px; padding:6px 10px;">
            <span style="color:#C5221F;">Error Audit</span><span style="color:#9AA0A6;">&rarr;</span>
            <span style="color:#B06000;">Grad-CAM</span><span style="color:#9AA0A6;">&rarr;</span>
            <span style="color:#137333;">Gradio Web &#10003;</span>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S02 · POSISI DI 6 FASE BAKU CRISP-DM (FASE 6 TUNTAS!) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="CRISP-DM: Tuntas 6 Fase Baku" data-notes="Alokasi waktu: 3.0 menit. Menunjukkan ketuntasan 6 fase baku CRISP-DM dari P06 (Fase 1-3), P07 (Fase 4-5), hingga P08 Final Project (Pendalaman Fase 5 Error & Grad-CAM + Fase 6 Deployment)." style="justify-content:space-between;">
      <div>{_head("KERANGKA METODOLOGI &middot; KETUNTASAN PROYEK", '6 Fase Baku <span class="hl-blue">CRISP-DM</span>: Menutup Siklus di <span class="hl-green">Fase 6 Deployment</span>')}</div>
      <div class="card" style="padding:16px; flex:1; min-height:0; margin-top:10px; justify-content:center;">
        <svg viewBox="0 0 960 250" style="width:100%; height:auto;">
          <rect x="8" y="8" width="440" height="232" rx="16" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.6"/>
          <text x="228" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#137333">&#10003; SELESAI DI P06 (FASE 1&ndash;3)</text>
          <rect x="458" y="8" width="152" height="232" rx="16" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.6"/>
          <text x="534" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#137333">&#10003; P07 (FASE 4)</text>
          <rect x="620" y="8" width="332" height="232" rx="16" fill="#E6F4EA" fill-opacity="0.72" stroke="#34A853" stroke-width="2.4" stroke-dasharray="7,4"/>
          <text x="786" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#137333">AKTIF DI P08 FINAL PROJECT</text>

          <rect x="18" y="48" width="128" height="172" rx="12" fill="#FFF" stroke="#A8DAB5" stroke-width="1.5"/>
          <rect x="18" y="48" width="128" height="28" rx="10" fill="#5F6368"/>
          <text x="82" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#FFF">FASE 1</text>
          <text x="82" y="104" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#3C4043">Business</text>
          <text x="82" y="120" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#3C4043">Understanding</text>
          <text x="82" y="154" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">Tujuan &amp; SEED</text>
          <text x="82" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#137333">&#10003; P06</text>
          <text x="155" y="138" text-anchor="middle" font-size="14" fill="#9AA0A6">&rarr;</text>

          <rect x="164" y="48" width="128" height="172" rx="12" fill="#FFF" stroke="#A8DAB5" stroke-width="1.5"/>
          <rect x="164" y="48" width="128" height="28" rx="10" fill="#5F6368"/>
          <text x="228" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#FFF">FASE 2</text>
          <text x="228" y="104" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#3C4043">Data</text>
          <text x="228" y="120" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#3C4043">Understanding</text>
          <text x="228" y="154" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">Label &amp; EDA</text>
          <text x="228" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#137333">&#10003; P06</text>
          <text x="301" y="138" text-anchor="middle" font-size="14" fill="#9AA0A6">&rarr;</text>

          <rect x="310" y="48" width="128" height="172" rx="12" fill="#FFF" stroke="#A8DAB5" stroke-width="1.5"/>
          <rect x="310" y="48" width="128" height="28" rx="10" fill="#5F6368"/>
          <text x="374" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#FFF">FASE 3</text>
          <text x="374" y="104" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#3C4043">Data</text>
          <text x="374" y="120" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#3C4043">Preparation</text>
          <text x="374" y="154" text-anchor="middle" font-family="Roboto, Arial" font-size="9" fill="#5F6368">dataset_frozen_final</text>
          <text x="374" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#137333">&#10003; P06</text>
          <text x="448" y="138" text-anchor="middle" font-size="14" fill="#9AA0A6">&rarr;</text>

          <rect x="468" y="48" width="132" height="172" rx="12" fill="#FFF" stroke="#A8DAB5" stroke-width="1.5"/>
          <rect x="468" y="48" width="132" height="28" rx="10" fill="#5F6368"/>
          <text x="534" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#FFF">FASE 4</text>
          <text x="534" y="104" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#3C4043">Modeling</text>
          <text x="534" y="140" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">5 CNN + Training</text>
          <text x="534" y="156" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">model_final.keras</text>
          <text x="534" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#137333">&#10003; P07</text>
          <text x="610" y="138" text-anchor="middle" font-size="16" font-weight="700" fill="#137333">&rarr;</text>

          <rect x="632" y="48" width="146" height="172" rx="12" fill="#FFF" stroke="#FBBC04" stroke-width="2.4"/>
          <rect x="632" y="48" width="146" height="28" rx="10" fill="#FBBC04"/>
          <text x="705" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#202124">FASE 5 (LANJUTAN)</text>
          <text x="705" y="100" text-anchor="middle" font-family="Poppins, Arial" font-size="11.8" font-weight="700" fill="#B06000">Evaluation</text>
          <text x="705" y="132" text-anchor="middle" font-family="Roboto, Arial" font-size="9.6" fill="#202124">P07: Metrik Test</text>
          <text x="705" y="148" text-anchor="middle" font-family="Roboto, Arial" font-size="9.6" font-weight="700" fill="#C5221F">P08: Error Analysis</text>
          <text x="705" y="164" text-anchor="middle" font-family="Roboto, Arial" font-size="9.6" font-weight="700" fill="#B06000">&amp; Grad-CAM (40 foto)</text>
          <text x="705" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#B06000">Step 1&ndash;3</text>
          <text x="788" y="138" text-anchor="middle" font-size="16" font-weight="700" fill="#137333">&rarr;</text>

          <rect x="798" y="48" width="142" height="172" rx="12" fill="#FFF" stroke="#34A853" stroke-width="2.6"/>
          <rect x="798" y="48" width="142" height="28" rx="10" fill="#34A853"/>
          <text x="869" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#FFF">FASE 6</text>
          <text x="869" y="100" text-anchor="middle" font-family="Poppins, Arial" font-size="12" font-weight="700" fill="#137333">Deployment</text>
          <text x="869" y="132" text-anchor="middle" font-family="Roboto, Arial" font-size="9.6" fill="#202124">Inference Pipeline,</text>
          <text x="869" y="148" text-anchor="middle" font-family="Roboto, Arial" font-size="9.6" fill="#202124">Threshold Guardrail,</text>
          <text x="869" y="164" text-anchor="middle" font-family="Roboto, Arial" font-size="9.6" fill="#202124">&amp; Web Demo Gradio</text>
          <text x="869" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.2" font-weight="700" fill="#137333">Step 4&ndash;7</text>
        </svg>
      </div>
      <div class="callout green" style="margin-top:10px; font-size:11.8px;">
        <strong>Siklus Penuh 6 Fase CRISP-DM:</strong> Hari ini kita menuntaskan pendalaman <strong>Evaluation</strong> (memahami <em>mengapa</em> CNN salah lewat Error Analysis &amp; Grad-CAM) lalu masuk <strong>Fase 6 Deployment</strong> (mengubah <code>model_final.keras</code> menjadi aplikasi nyata!).
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S03 · PETA ALUR 4 BAGIAN & SINKRONISASI 30 SEL NOTEBOOK [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Peta Alur 4 Bagian &amp; 30 Sel Notebook" data-notes="Alokasi waktu: 3.0 menit. Memetakan struktur 4 bagian P08 Final Project yang tersinkron 1-to-1 dengan 30 sel pada final-code-project.ipynb." style="justify-content:space-between;">
      <div>{_head("PETA BELAJAR &amp; EKSEKUSI 1-TO-1 &middot; SLIDE &harr; NOTEBOOK", 'Struktur Materi P08: <span class="hl-green">4 Bagian Terstruktur</span> (30 Sel)', "SEL 01–30 · RUN ALL")}</div>
      <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:11px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-red" style="padding:11px 12px; border:1.8px solid #EA4335; justify-content:space-between; gap:7px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill red" style="font-size:9.5px;">BAGIAN 1 · FASE 5A</span><code>Sel 03–08</code></div>
          <div class="illus-box" style="height:86px; padding:4px; gap:5px;">
            <img src="assets/P08/oc_0_orig.jpg" alt="Error Audit" style="height:74px; width:74px; object-fit:cover; border:2px solid #EA4335;"/>
            <img src="assets/P08/oc_0_gc.jpg" alt="Overconf" style="height:74px; width:74px; object-fit:cover; border:2px solid #FBBC04;"/>
          </div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14px; color:#C5221F; margin:0 0 4px;">Error Analysis Sistematis</h3>
            <div style="font-size:10.8px; color:#202124; line-height:1.45;">Bedah <code>{es['total_errors']}</code> salah, <code>{es['overconfident_errors_ge_50pct']}</code> Overconfident, taksonomi &amp; <em>Shortcut Learning</em>.</div>
          </div>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:7px; padding:5px 8px; font-family:var(--font-code); font-size:9.3px; color:#C5221F; font-weight:700;">Out: 05_error_analysis.csv</div>
        </div>
        <div class="card tint-yellow" style="padding:11px 12px; border:1.8px solid #FBBC04; justify-content:space-between; gap:7px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill yellow" style="font-size:9.5px;">BAGIAN 2 · FASE 5B</span><code>Sel 10–15</code></div>
          <div class="illus-box" style="height:86px; padding:4px;">
            <img src="assets/P08/vid_s14_poster.png" alt="Grad-CAM 4 Tahap" style="height:74px; width:100%; object-fit:contain;"/>
          </div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14px; color:#B06000; margin:0 0 4px;">Grad-CAM &amp; Audit 40 Foto</h3>
            <div style="font-size:10.8px; color:#202124; line-height:1.45;"><code>GradientTape</code> di <code>{gc_layer}</code>, Fokus Tengah vs Tepi, Matriks 2&times;2 &amp; batasan ilmiah.</div>
          </div>
          <div style="background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:5px 8px; font-family:var(--font-code); font-size:9.3px; color:#B06000; font-weight:700;">Out: 05_gradcam_attention.csv</div>
        </div>
        <div class="card tint-green" style="padding:11px 12px; border:1.8px solid #34A853; justify-content:space-between; gap:7px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill green" style="font-size:9.5px;">BAGIAN 3 · FASE 6</span><code>Sel 17–23</code></div>
          <div class="illus-box" style="height:86px; padding:4px;">
            <img src="assets/P08/vid_s31_poster.png" alt="Aplikasi Web Gradio" style="height:74px; width:100%; object-fit:contain;"/>
          </div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14px; color:#137333; margin:0 0 4px;">Deployment &amp; Web Gradio</h3>
            <div style="font-size:10.8px; color:#202124; line-height:1.45;">Anti-Skew EXIF+Letterbox, Guardrail 50%, benchmark CPU &amp; web <code>app_gradio.py</code>.</div>
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:5px 8px; font-family:var(--font-code); font-size:9.3px; color:#137333; font-weight:700;">Out: app_gradio.py &amp; utils</div>
        </div>
        <div class="card" style="padding:11px 12px; border:1.8px solid #202124; background:#202124; color:#FFF; justify-content:space-between; gap:7px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill dark" style="background:#3C4043; font-size:9.5px;">BAGIAN 4 · PENUTUP</span><span style="font-family:var(--font-code); font-size:9.8px; color:#81C995; font-weight:700;">Sel 25–30</span></div>
          <div class="illus-box" style="height:86px; padding:4px; background:#FFF;">
            <img src="assets/P08/s04_c3.jpg" alt="Siap Deploy &amp; Sidang" style="height:74px; object-fit:contain;"/>
          </div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14px; color:#8AB4F8; margin:0 0 4px;">Laporan, Sidang &amp; Zip</h3>
            <div style="font-size:10.8px; color:#E8EAED; line-height:1.45;">Peta artefak P06–P08, <em>Mock Defense</em> 6 soal, kamus &amp; auto-download zip final.</div>
          </div>
          <div style="background:#303134; border:1px solid #5F6368; border-radius:7px; padding:5px 8px; font-family:var(--font-code); font-size:9.3px; color:#81C995; font-weight:700;">Out: p08-final-deployment.zip</div>
        </div>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; background:#F8F9FA; border:1px solid #DADCE0; border-radius:11px; padding:8px 14px; font-size:11.1px; margin-top:9px;">
        <span><strong>Alur Google Colab:</strong> <code>p07-model-results.zip</code> + <code>dataset_frozen_final.zip</code> &rarr; Audit Grad-CAM &rarr; Demo Web Gradio &rarr; <code>p08-final-deployment.zip</code></span>
        <span class="gate-pill gate-ok" style="font-size:10px;">100% CNN &middot; Siap Colab</span>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S04 · INPUT P06/P07 & 3 KRITERIA SUKSES P08 [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Input Proyek &amp; 3 Kriteria Sukses P08" data-notes="Alokasi waktu: 2.5 menit. Menetapkan 3 kriteria keberhasilan P08 Final Project serta menekankan kejujuran ilmiah pada interpretasi Grad-CAM dan kesiapan deployment." style="justify-content:space-between;">
      <div>{_head("RUANG LINGKUP &middot; STANDAR FINAL PROJECT", 'Input P06/P07 &amp; <span class="hl-green">3 Kriteria Sukses P08</span>', "STANDAR PRODUKSI")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:13px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-red" style="padding:13px 15px; border:1.6px solid #EA4335; justify-content:space-between; gap:8px;">
          <span class="pill red" style="align-self:flex-start;">KRITERIA 1 · ERROR TERBEDAH</span>
          <div class="illus-box" style="height:132px;"><img src="assets/P08/s04_c1.jpg" alt="Ilustrasi Audit Error" style="max-height:118px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14.5px; color:#C5221F; margin:0 0 4px;">Kategorikan Kesalahan Sistematis</h3>
            <p style="font-size:11.1px; line-height:1.48; color:#202124;">Petakan mana <em>Overconfident</em>, mana <em>Blind Spot</em>, dan mana gangguan latar/cahaya.</p>
          </div>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:8px; padding:6px 10px; font-size:10.3px; color:#C5221F; font-weight:700;">Min. 3 kategori error + bukti foto nyata!</div>
        </div>
        <div class="card tint-yellow" style="padding:13px 15px; border:1.6px solid #FBBC04; justify-content:space-between; gap:8px;">
          <span class="pill yellow" style="align-self:flex-start;">KRITERIA 2 · GRAD-CAM JUJUR</span>
          <div class="illus-box" style="height:132px;"><img src="assets/P08/s04_c2.jpg" alt="Ilustrasi Grad-CAM Jujur" style="max-height:118px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14.5px; color:#B06000; margin:0 0 4px;">Visualisasi Fokus + Catat Batas</h3>
            <p style="font-size:11.1px; line-height:1.48; color:#202124;">Audit Grad-CAM <code>40/40</code> foto (2&times;2) &amp; catat tegas bahwa heatmap bukan bukti kausal.</p>
          </div>
          <div style="background:#FFF; border:1px solid #FDE293; border-radius:8px; padding:6px 10px; font-size:10.3px; color:#B06000; font-weight:700;">Hipotesis diuji jujur, tanpa overclaim!</div>
        </div>
        <div class="card tint-green" style="padding:13px 15px; border:1.6px solid #34A853; justify-content:space-between; gap:8px;">
          <span class="pill green" style="align-self:flex-start;">KRITERIA 3 · DEPLOY AMAN</span>
          <div class="illus-box" style="height:132px;"><img src="assets/P08/s04_c3.jpg" alt="Ilustrasi Deploy Aman" style="max-height:118px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14.5px; color:#137333; margin:0 0 4px;">Inferensi Bebas Skew &amp; Guardrail</h3>
            <p style="font-size:11.1px; line-height:1.48; color:#202124;">Kunci EXIF + Letterbox P06, pasang ambang keyakinan, ukur ms, &amp; luncurkan web Gradio.</p>
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:8px; padding:6px 10px; font-size:10.3px; color:#137333; font-weight:700;">Siap foto HP baru + siap Mock Defense!</div>
        </div>
      </div>
      <div class="callout" style="margin-top:9px; font-size:11.3px;">
        <strong>Cepat &amp; Tanpa Training Ulang:</strong> Karena <code>model_final.keras</code> (<code>{d['model_size_mb']} MB</code>) sudah dilatih di P07, seluruh 30 sel P08 tuntas dalam <strong>&lt;30 detik</strong> di CPU!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S05 · PEMBATAS BAB 1: PENDALAMAN FASE 5A — ERROR ANALYSIS [2.0m]
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-red",
            kicker="BAGIAN 1 &middot; PENDALAMAN CRISP-DM FASE 5A (STEP 0 &amp; STEP 1)",
            title="Error Analysis Sistematis",
            description=f"Membongkar {es['total_errors']} kasus salah prediksi dari {es['total_test']} foto Test Set: menemukan Overconfident Errors, mengelompokkan penyebab, dan mengenali Shortcut Learning.",
            chips=[
                ("1", "Muat Input P06 &amp; P07 (Sel 03–04)", "Ekstrak 2 zip &amp; muat model_final.keras + 04_test_predictions.csv"),
                ("2", "Overconfident &amp; Top-8 (Sel 06–07)", "Urutkan kesalahan paling berbahaya &amp; bedah selisih Top-1 vs Top-2"),
                ("3", "Taksonomi &amp; Shortcut (Sel 08)", "Klasifikasi 5 penyebab error &amp; konsep Shortcut Learning"),
            ],
            footer_label=footer,
            data_title="Bagian 1 — Error Analysis Sistematis",
            notes="Alokasi waktu: 2.0 menit. Pembatas masuk Bagian 1: Pendalaman CRISP-DM Fase 5A Error Analysis Sistematis (Sel 03 hingga Sel 08).",
        )
    )

    # =========================================================================
    # S06 · STEP 0 SETUP COLAB & MUAT INPUT P06 + P07 (SEL 03–04) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 0: Muat Input P06 &amp; P07" data-notes="Alokasi waktu: 2.5 menit. Step 0 pada Sel 03-04: menyiapkan Google Colab atau Google Drive, mengekstrak p07-model-results.zip dan dataset_frozen_final.zip, serta memuat model_final.keras secara bersih." style="justify-content:space-between;">
      <div>{_head("FASE 5A &middot; STEP 0 SETUP &amp; HANDOFF", 'Muat <span class="hl-blue">Input P06 &amp; P07</span> Tanpa Melatih Ulang', "SEL 03–04 · PLUG &amp; PLAY")}</div>
      <div class="card" style="padding:12px 14px; margin-top:9px; background:#F8F9FA;">
        <svg viewBox="0 0 960 128" style="width:100%; height:auto;">
          <rect x="8" y="8" width="250" height="50" rx="11" fill="#E8F0FE" stroke="#4285F4" stroke-width="2"/>
          <text x="26" y="29" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#1A73E8">1. p07-model-results.zip</text>
          <text x="26" y="46" font-family="Roboto Mono, monospace" font-size="9.3" fill="#202124">model_final.keras (1.19 MB) + CSV</text>
          <rect x="8" y="68" width="250" height="50" rx="11" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
          <text x="26" y="89" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#137333">2. dataset_frozen_final.zip</text>
          <text x="26" y="106" font-family="Roboto Mono, monospace" font-size="9.3" fill="#202124">40 foto fisik test/ (512x512)</text>
          <path d="M 264 33 L 312 63 M 264 93 L 312 63" stroke="#5F6368" stroke-width="2.5" fill="none"/>
          <rect x="318" y="24" width="210" height="78" rx="13" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2.2"/>
          <text x="423" y="50" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#B06000">EKSTRAK COLAB / DRIVE</text>
          <text x="423" y="70" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" fill="#202124">Sel 03–04 (# @param)</text>
          <text x="423" y="88" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">Auto-Upload / Drive Folder</text>
          <line x1="534" y1="63" x2="584" y2="63" stroke="#137333" stroke-width="2.8"/>
          <polygon points="582,56 594,63 582,70" fill="#137333"/>
          <rect x="600" y="14" width="350" height="98" rx="13" fill="#202124" stroke="#34A853" stroke-width="2.2"/>
          <text x="618" y="38" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#81C995">SIAP AUDIT &amp; DEPLOY (&lt;30 DETIK CPU!)</text>
          <text x="618" y="60" font-family="Roboto Mono, monospace" font-size="9.8" fill="#FFF">Model  : {d['model_name']} ({_fmt_int(d['params'])} params)</text>
          <text x="618" y="78" font-family="Roboto Mono, monospace" font-size="9.8" fill="#8AB4F8">Target : layer '{gc_layer}' ({gc_shape})</text>
          <text x="618" y="96" font-family="Roboto Mono, monospace" font-size="9.8" fill="#FDE293">Test   : 40 foto uji + 04_test_predictions.csv</text>
        </svg>
      </div>
      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:13px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:13px 16px; background:#202124; color:#E8EAED; justify-content:center; gap:7px;">
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#81C995;">HANDOFF BERSIH P07 &rarr; P08 (SEL 04)</div>
          <pre style="font-family:var(--font-code); font-size:10px; line-height:1.58; margin:0; color:#E8EAED;">MODEL_CARD    = json.loads((P07_RES_DIR / "model_card.json").read_text())
LAST_CONV_ACT = MODEL_CARD["last_conv_activation"]  # "{gc_layer}"
model_final   = tf.keras.models.load_model(
    P07_RES_DIR / MODEL_CARD["model_file"], compile=False
)</pre>
        </div>
        <div class="card tint-yellow" style="padding:13px 16px; border:1.5px solid #FBBC04; justify-content:center; gap:8px;">
          <span class="pill yellow" style="align-self:flex-start;">TIPS GOOGLE COLAB · ANTI UPLOAD ULANG</span>
          <p style="font-size:11.4px; line-height:1.52; color:#202124; margin:0;">Centang <code>USE_GOOGLE_DRIVE = True</code> di <code>Sel 03</code> jika kedua zip sudah tersimpan di folder <code>HaloTech_Frozen</code> agar notebook langsung membaca otomatis tanpa dialog upload berulang!</p>
          <div style="display:flex; gap:6px; align-items:center;">
            <img src="assets/P08/thumb_anna.jpg" alt="Anna" style="width:36px; height:36px; border-radius:6px; object-fit:cover; border:1.5px solid #4285F4;"/>
            <img src="assets/P08/thumb_christoph.jpg" alt="Christoph" style="width:36px; height:36px; border-radius:6px; object-fit:cover; border:1.5px solid #EA4335;"/>
            <img src="assets/P08/thumb_elsa.jpg" alt="Elsa" style="width:36px; height:36px; border-radius:6px; object-fit:cover; border:1.5px solid #1A73E8;"/>
            <img src="assets/P08/thumb_olaf.jpg" alt="Olaf" style="width:36px; height:36px; border-radius:6px; object-fit:cover; border:1.5px solid #34A853;"/>
            <img src="assets/P08/thumb_sven.jpg" alt="Sven" style="width:36px; height:36px; border-radius:6px; object-fit:cover; border:1.5px solid #FBBC04;"/>
            <span style="font-size:10.3px; color:#5F6368; margin-left:4px;">5 kelas · 40 foto Test</span>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S07 · KONSEP: KENAPA METRIK ANGKA SAJA TIDAK CUKUP? [2.5m]
    # =========================================================================
    svg_thermo = """<svg viewBox="0 0 180 118" style="height:108px; width:auto;">
      <rect x="26" y="14" width="32" height="72" rx="16" fill="#E8F0FE" stroke="#202124" stroke-width="2.6"/>
      <circle cx="42" cy="88" r="20" fill="#EA4335" stroke="#202124" stroke-width="2.6"/>
      <rect x="36" y="34" width="12" height="54" rx="6" fill="#EA4335"/>
      <circle cx="42" cy="88" r="8" fill="#FCE8E6"/>
      <line x1="66" y1="30" x2="76" y2="30" stroke="#4285F4" stroke-width="2.5" stroke-linecap="round"/>
      <line x1="66" y1="45" x2="80" y2="45" stroke="#4285F4" stroke-width="2.5" stroke-linecap="round"/>
      <line x1="66" y1="60" x2="76" y2="60" stroke="#4285F4" stroke-width="2.5" stroke-linecap="round"/>
      <path d="M 96 84 A 34 34 0 1 1 164 84" fill="none" stroke="#DADCE0" stroke-width="10" stroke-linecap="round"/>
      <path d="M 96 84 A 34 34 0 0 1 124 51" fill="none" stroke="#4285F4" stroke-width="10" stroke-linecap="round"/>
      <line x1="130" y1="84" x2="112" y2="62" stroke="#202124" stroke-width="3.2" stroke-linecap="round"/>
      <circle cx="130" cy="84" r="6" fill="#202124"/>
      <rect x="103" y="93" width="54" height="19" rx="6" fill="#4285F4"/>
      <text x="130" y="106" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="10.5" font-weight="700" fill="#FFF">37.5%</text>
    </svg>"""
    svg_records = """<svg viewBox="0 0 180 118" style="height:108px; width:auto;">
      <rect x="30" y="16" width="84" height="94" rx="10" fill="#FFF" stroke="#202124" stroke-width="2.6"/>
      <rect x="52" y="8" width="40" height="16" rx="5" fill="#EA4335" stroke="#202124" stroke-width="2.4"/>
      <rect x="42" y="34" width="26" height="24" rx="4" fill="#FCE8E6" stroke="#EA4335" stroke-width="2"/>
      <rect x="76" y="34" width="26" height="24" rx="4" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
      <rect x="42" y="66" width="26" height="24" rx="4" fill="#E8F0FE" stroke="#4285F4" stroke-width="2"/>
      <rect x="76" y="66" width="26" height="24" rx="4" fill="#FCE8E6" stroke="#EA4335" stroke-width="2"/>
      <text x="55" y="51" text-anchor="middle" font-family="Poppins, Arial" font-size="14" font-weight="700" fill="#C5221F">!</text>
      <circle cx="122" cy="58" r="26" fill="#E8F0FE" fill-opacity="0.72" stroke="#202124" stroke-width="3"/>
      <circle cx="122" cy="58" r="18" fill="none" stroke="#EA4335" stroke-width="2.2" stroke-dasharray="4,3"/>
      <line x1="141" y1="77" x2="162" y2="98" stroke="#202124" stroke-width="6.5" stroke-linecap="round"/>
      <line x1="141" y1="77" x2="162" y2="98" stroke="#EA4335" stroke-width="3" stroke-linecap="round"/>
    </svg>"""
    svg_xray = """<svg viewBox="0 0 180 118" style="height:108px; width:auto;">
      <rect x="20" y="12" width="140" height="94" rx="12" fill="#202124" stroke="#202124" stroke-width="2.6"/>
      <rect x="30" y="22" width="120" height="74" rx="7" fill="#1E3A5F"/>
      <radialGradient id="s07-heat" cx="50%" cy="48%" r="46%">
        <stop offset="0%" stop-color="#EA4335"/>
        <stop offset="45%" stop-color="#FBBC04"/>
        <stop offset="80%" stop-color="#34A853" stop-opacity="0.7"/>
        <stop offset="100%" stop-color="#1E3A5F" stop-opacity="0"/>
      </radialGradient>
      <circle cx="90" cy="58" r="34" fill="url(#s07-heat)"/>
      <circle cx="90" cy="44" r="9" fill="#FFF" fill-opacity="0.88"/>
      <rect x="81" y="55" width="18" height="24" rx="6" fill="#FFF" fill-opacity="0.88"/>
      <circle cx="90" cy="58" r="24" fill="none" stroke="#FBBC04" stroke-width="1.8" stroke-dasharray="4,3"/>
      <line x1="40" y1="58" x2="140" y2="58" stroke="#8AB4F8" stroke-width="1.2" stroke-opacity="0.5"/>
    </svg>"""
    slides.append(f"""
    <section class="slide" data-title="Konsep: Mengapa Perlu Error Analysis?" data-notes="Alokasi waktu: 2.5 menit. Menjelaskan dengan analogi dokter mengapa angka metrik seperti Accuracy 37.5 persen saja belum cukup tanpa Error Analysis dan Grad-CAM." style="justify-content:space-between;">
      <div>{_head("FASE 5A &middot; KONSEP INTI", 'Kenapa <span class="hl-red">Metrik Angka Saja</span> Belum Cukup?', "ANALOGI DOKTER")}</div>
      <div style="display:grid; grid-template-columns:1fr 28px 1fr 28px 1fr; align-items:stretch; gap:8px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-blue" style="padding:13px 15px; border:1.8px solid #4285F4; justify-content:space-between; gap:7px;">
          <span class="pill blue" style="align-self:flex-start;">TAHAP 1 · P07 METRIK</span>
          <div class="illus-box" style="height:122px;">{svg_thermo}</div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:15px; color:#1A73E8; margin:0 0 4px;">Termometer (Gejala)</h3>
            <p style="font-size:11.2px; line-height:1.48;">Tahu <strong>seberapa parah</strong>: Test Acc <code>{ts['accuracy']:.1f}%</code>, Ramai <code>{ts['ramai_accuracy']:.0f}%</code>, Elsa <code>0%</code>.</p>
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:8px; padding:7px 9px; font-size:10.4px; color:#1A73E8; font-weight:700;">Menjawab: "BERAPA yang salah?"</div>
        </div>
        <div style="display:flex; align-items:center; justify-content:center; font-size:22px; font-weight:800; color:#5F6368;">&rarr;</div>
        <div class="card tint-red" style="padding:13px 15px; border:1.8px solid #EA4335; justify-content:space-between; gap:7px;">
          <span class="pill red" style="align-self:flex-start;">TAHAP 2 · P08 ERROR</span>
          <div class="illus-box" style="height:122px;">{svg_records}</div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:15px; color:#C5221F; margin:0 0 4px;">Rekam Medis (Pola)</h3>
            <p style="font-size:11.2px; line-height:1.48;">Bedah <strong>25 foto salah</strong> satu per satu: temukan <em>Overconfident</em> &amp; kategori gagalnya.</p>
          </div>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:8px; padding:7px 9px; font-size:10.4px; color:#C5221F; font-weight:700;">Menjawab: "POLA apa yang gagal?"</div>
        </div>
        <div style="display:flex; align-items:center; justify-content:center; font-size:22px; font-weight:800; color:#5F6368;">&rarr;</div>
        <div class="card tint-yellow" style="padding:13px 15px; border:1.8px solid #FBBC04; justify-content:space-between; gap:7px;">
          <span class="pill yellow" style="align-self:flex-start;">TAHAP 3 · P08 GRAD-CAM</span>
          <div class="illus-box" style="height:122px;">{svg_xray}</div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:15px; color:#B06000; margin:0 0 4px;">Foto Rontgen (Fokus)</h3>
            <p style="font-size:11.2px; line-height:1.48;">Intip layer <code>{gc_layer}</code>: apakah CNN melihat figurin atau tertipu piksel rak/latar?</p>
          </div>
          <div style="background:#FFF; border:1px solid #FDE293; border-radius:8px; padding:7px 9px; font-size:10.4px; color:#B06000; font-weight:700;">Menjawab: "KE MANA mata CNN melihat?"</div>
        </div>
      </div>
      <div class="callout green" style="margin-top:9px; font-size:11.4px;">
        <strong>Hasil Akhir Diagnosis:</strong> Barulah kita merancang pengaman <strong>Deployment (Fase 6)</strong> yang tepat—seperti menahan tebakan ragu lewat <em>Confidence Threshold</em>!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S08 · STEP 1.1 AUDIT 25 KESALAHAN & OVERCONFIDENT ERRORS (SEL 06) [3.5m]
    # =========================================================================
    oc_rows = "".join(
        f'<tr>'
        f'<td style="width:108px; padding:4px 6px;">'
        f'<div style="display:flex; gap:5px; align-items:center;">'
        f'<img src="{r["orig_thumb"]}" alt="{r["filename"]}" style="width:42px; height:42px; object-fit:cover; border-radius:6px; border:1.5px solid #EA4335;"/>'
        f'<img src="{r["gc_thumb"]}" alt="Grad-CAM {r["filename"]}" style="width:42px; height:42px; object-fit:cover; border-radius:6px; border:1.5px solid #FBBC04;"/>'
        f'</div></td>'
        f'<td><code>{r["filename"]}</code><br/><span class="pill red" style="font-size:8.6px; padding:1px 6px; margin-top:2px;">{r["kondisi"].upper()}</span></td>'
        f'<td><strong>{r["true_label"]}</strong> (<code>{r["true_prob"]:.1f}%</code>)</td>'
        f'<td><div style="color:#C5221F; font-weight:700; font-size:11px;">{r["pred_label"]} (<code>{r["confidence"]:.1f}%</code>)</div>'
        f'<div style="height:6px; background:#FCE8E6; border-radius:99px; overflow:hidden; margin-top:3px; width:128px;"><div style="width:{min(100, r["confidence"]):.1f}%; height:100%; background:#EA4335;"></div></div></td>'
        f'<td>{r["top2_label"]} (<code>{r["top2_prob"]:.1f}%</code>)</td>'
        f'</tr>'
        for r in over_list
    )
    slides.append(f"""
    <section class="slide" data-title="Step 1.1: Audit Overconfident Errors" data-notes="Alokasi waktu: 3.5 menit. Step 1.1 pada Sel 06: membedah 5 kasus Overconfident Error (salah prediksi tapi confidence >= 50 persen) yang seluruhnya terjadi pada latar Ramai dan menebak Anna." style="justify-content:space-between;">
      <div>{_head("FASE 5A &middot; STEP 1.1 PRIORITAS KESALAHAN", 'Audit 25 Kesalahan: <span class="hl-red">5 Kasus Overconfident Error</span> (&ge;50%)', "SEL 06 · PRIORITAS #1")}</div>
      <div class="card" style="padding:11px 14px; flex:1; min-height:0; margin-top:9px; justify-content:space-between; gap:7px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span class="pill red">FOTO NYATA + MINI GRAD-CAM · SALAH TAPI YAKIN (&ge;50%)</span>
          <span style="font-size:11px; color:#5F6368;"><strong>5 dari 25</strong> error ({round(100*es['overconfident_errors_ge_50pct']/es['total_errors'])}%) &middot; <strong>100% di latar RAMAI!</strong></span>
        </div>
        <table class="tbl-clean" style="font-size:11.1px;">
          <thead>
            <tr><th>Foto &amp; CAM</th><th>File &amp; Kondisi</th><th>Label Asli</th><th>Tebakan Salah (Confidence)</th><th>Runner-Up (#2)</th></tr>
          </thead>
          <tbody>
            {oc_rows}
          </tbody>
        </table>
        <div class="callout yellow" style="font-size:11.1px; margin-top:0; padding:8px 12px;">
          <strong>Temuan Visual:</strong> Lihat 5 foto kiri — <strong>semuanya berlatar RAMAI gelap/hangat</strong> dan semuanya salah menebak <code>Anna</code> (<code>51.4%–56.9%</code>)! Indikasi kuat <em>Shortcut Learning</em> warna latar!
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S09 · STEP 1.2 GALERI TOP-8 KESALAHAN TERPARAH (SEL 07) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 1.2: Galeri Top-8 Kesalahan Terparah" data-notes="Alokasi waktu: 3.0 menit. Step 1.2 pada Sel 07: melihat langsung visual 8 foto kesalahan prediksi dengan confidence tertinggi beserta perbandingan probabilitas Top-1 dan Top-2." style="justify-content:space-between;">
      <div>{_head("FASE 5A &middot; STEP 1.2 INSPEKSI VISUAL ERROR", 'Galeri Nyata <span class="hl-red">Top-8 Kesalahan Terparah</span> (Test Set)', "SEL 07 · 05_error_gallery.png")}</div>
      <div class="card" style="padding:10px; flex:1; min-height:0; margin-top:9px; justify-content:center; align-items:center;">
        <div class="card-top-bar bar-red"></div>
        <img src="assets/P08/05_error_gallery.png" alt="Galeri Top-8 Kesalahan Test Set" style="width:100%; max-height:368px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div class="callout" style="margin-top:8px; font-size:11.5px;">
        <strong>Cara Membaca:</strong> Bingkai <strong style="color:#C5221F;">merah (OVERCONF!)</strong> adalah foto salah yang bahkan lolos ambang <code>50%</code>, sedangkan bingkai <strong style="color:#B06000;">kuning (RAGU)</strong> memiliki confidence &lt;50% sehingga nanti bisa ditangkap otomatis oleh <strong>Guardrail Deployment</strong>!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S10 · STEP 1.3 TAKSONOMI PENYEBAB ERROR (SEL 08) [3.5m]
    # =========================================================================
    cats = es["error_categories"]
    cat_top = sorted(cats.items(), key=lambda x: -x[1])
    cat_summary_html = "".join(
        f'<div style="background:#FFF; border:1px solid #DADCE0; border-radius:8px; padding:7px 10px; display:flex; justify-content:space-between; font-size:11px;">'
        f'<span>{k}</span><strong style="font-family:var(--font-code); color:#C5221F;">{v} ({round(100*v/es["total_errors"])}%)</strong></div>'
        for k, v in cat_top[:4]
    )
    slides.append(f"""
    <section class="slide" data-title="Step 1.3: Taksonomi Penyebab Error" data-notes="Alokasi waktu: 3.5 menit. Step 1.3 pada Sel 08: mengelompokkan seluruh 25 kesalahan ke dalam kategori penyebab yang terukur dan menyimpannya ke 05_error_analysis.csv." style="justify-content:space-between;">
      <div>{_head("FASE 5A &middot; STEP 1.3 KATEGORISASI ERROR", 'Taksonomi <span class="hl-red">Penyebab Kesalahan</span> (25 Foto Salah)', "SEL 08 · 05_error_analysis.csv")}</div>
      <div style="display:grid; grid-template-columns:1.18fr 0.82fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P08/05_error_taxonomy.png" alt="Grafik Taksonomi Penyebab Error" style="width:100%; max-height:350px; object-fit:contain;"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card tint-red" style="padding:12px 14px; border:1.5px solid #EA4335; gap:6px;">
            <span class="pill red">4 PENYUMBANG ERROR TERBESAR</span>
            {cat_summary_html}
          </div>
          <div class="card tint-blue" style="flex:1; padding:12px 14px; border:1.5px solid #4285F4; justify-content:center; gap:5px;">
            <strong style="color:#1A73E8; font-size:12.5px;">Kesimpulan Error Analysis:</strong>
            <p style="font-size:11.3px; line-height:1.52; color:#202124;">
              Lebih dari separuh error (<strong>56%</strong> = 14/25 foto) berasal dari <strong>Blind Spot Elsa &amp; Sven</strong>, sementara <strong>20%</strong> adalah <strong>Overconfident di Latar Ramai</strong>. Artinya perbaikan data harus menyasar tepat dua titik ini!
            </p>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S11 · KONSEP: SHORTCUT LEARNING & DATASET BIAS [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konsep: Shortcut Learning &amp; Dataset Bias" data-notes="Alokasi waktu: 3.0 menit. Menjelaskan fenomena Shortcut Learning dan Dataset Bias secara sederhana: mengapa CNN dapat memilih jalan pintas menghafal warna/tekstur latar alih-alih bentuk karakter." style="justify-content:space-between;">
      <div>{_head("FASE 5A &middot; KONSEP KUNCI AI", 'Bahaya <span class="hl-red">Shortcut Learning</span> &amp; <span class="hl-yellow" style="color:#B06000;">Dataset Bias</span>', "BUKTI VISUAL NYATA")}</div>
      <div class="card" style="padding:10px 12px; flex:1; min-height:0; margin-top:9px; justify-content:center; align-items:center;">
        <img src="assets/P08/s11_shortcut_visual.png" alt="Visual Shortcut Learning dan Dataset Bias" style="width:100%; max-height:282px; object-fit:contain;"/>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-top:9px;">
        <div class="card tint-red" style="padding:10px 14px; border:1.5px solid #EA4335; gap:4px;">
          <strong style="color:#C5221F; font-size:12.5px;">1. Shortcut Learning (Jalan Pintas)</strong>
          <div style="font-size:11px; line-height:1.48; color:#202124;">CNN memilih cara termudah menurunkan Loss: menghafal warna tembok/rak gelap (= <code>Anna</code>) alih-alih bentuk karakter Elsa!</div>
        </div>
        <div class="card tint-yellow" style="padding:10px 14px; border:1.5px solid #FBBC04; gap:4px;">
          <strong style="color:#B06000; font-size:12.5px;">2. Dataset Bias (75.8% Polos di 8 Lokasi)</strong>
          <div style="font-size:11px; line-height:1.48; color:#202124;">Karena Train didominasi foto Polos 3,1&times; lebih banyak, model kewalahan di latar baru &rarr; wajib dicek pakai <strong>Grad-CAM</strong>!</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S12 · CEK PEMAHAMAN #1 — ERROR ANALYSIS (Q&A REVEAL) [2.5m]
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa-p08-1",
            qa_num=1,
            kicker="CEK PEMAHAMAN #1 &middot; BAGIAN 1 ERROR ANALYSIS",
            title_html='Kesalahan Mana yang <span class="hl-red">Paling Berbahaya</span> di Produksi?',
            question_html=(
                'Di Test Set kita ada dua kasus salah: <strong>Foto A</strong> salah ditebak dengan confidence rendah (&lt;30%), '
                'sedangkan <strong>Foto B</strong> (<code>IMG_6846</code>, Elsa ramai) salah ditebak <code>Anna</code> dengan confidence <code>56.9%</code>. '
                'Mana yang lebih berbahaya saat model dipakai pengguna?'
            ),
            choices=[
                "<strong>A.</strong> Foto A (&lt;30%), karena angkanya paling kecil sehingga terlihat tidak meyakinkan.",
                "<strong>B.</strong> Foto B (56.9% — Overconfident Error), karena bisa lolos ambang keyakinan 50% dan menyajikan jawaban keliru secara meyakinkan ke pengguna.",
                "<strong>C.</strong> Keduanya sama saja, karena akurasi hanya menghitung benar atau salah.",
            ],
            answer_html=(
                "<strong>Jawaban B benar!</strong> Foto A (&lt;30%) mudah dicegat otomatis oleh <strong>Confidence Guardrail (Threshold 50%)</strong> dengan status 'RAGU'. "
                "Sebaliknya, <em>Overconfident Error</em> seperti Foto B (56.9%) lolos ambang batas dan menipu pengguna—karena itu menjadi prioritas #1 bedah Grad-CAM!"
            ),
            vis_q_html=(
                '<span class="pill red">BANDINGKAN 2 FOTO UJI NYATA</span>'
                '<img src="assets/P08/s12_qa_compare.png" alt="Perbandingan Foto Ragu vs Overconfident" style="width:100%; max-height:215px; object-fit:contain; margin-top:8px; border-radius:8px;"/>'
            ),
            vis_a_html=(
                '<span class="pill green">&#10003; PRIORITAS AUDIT ERROR</span>'
                '<div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:11px; padding:13px; margin-top:10px; text-align:left; font-size:11.6px; line-height:1.55;">'
                '<strong>1. Low-Confidence Error</strong> bisa diamankan otomatis lewat <em>Guardrail Threshold 50%</em>.<br/><br/>'
                '<strong>2. Overconfident Error</strong> adalah sinyal kuat <em>Shortcut Learning</em> &rarr; wajib dibedah peta fokusnya pakai <strong>Grad-CAM</strong>!'
                '</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Cek Pemahaman #1: memastikan peserta memahami mengapa Overconfident Error jauh lebih berbahaya daripada low-confidence error.",
            bar_color="red",
            correct_choice="B",
            data_title="Cek Pemahaman #1: Error Analysis",
        )
    )

    # =========================================================================
    # S13 · PEMBATAS BAB 2: PENDALAMAN FASE 5B — GRAD-CAM [2.0m]
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="BAGIAN 2 &middot; PENDALAMAN CRISP-DM FASE 5B (STEP 2 &amp; STEP 3)",
            title="Grad-CAM &amp; Interpretabilitas",
            description=f"Membuka kotak hitam 100% CNN lewat Gradient-weighted Class Activation Mapping pada layer '{gc_layer}' ({gc_shape}) untuk seluruh 40 foto uji beserta batasannya.",
            chips=[
                ("1", "Cara Kerja Grad-CAM (Sel 10–11)", "Diagram 4 tahap GradientTape + anatomi 1 foto nyata"),
                ("2", "Audit 40 Foto &amp; 2&times;2 (Sel 12–13)", "Proporsi fokus Tengah vs Tepi + inspektor 2&times;2 interaktif"),
                ("3", "Blind Spot &amp; Batasan (Sel 14–15)", "Counterfactual Grad-CAM Elsa/Sven &amp; disclaimer non-kausal"),
            ],
            footer_label=footer,
            data_title="Bagian 2 — Grad-CAM & Interpretabilitas",
            notes="Alokasi waktu: 2.0 menit. Pembatas masuk Bagian 2: Pendalaman CRISP-DM Fase 5B Grad-CAM dan Interpretabilitas CNN.",
        )
    )

    # =========================================================================
    # S14 · KONSEP INTI: CARA KERJA GRAD-CAM (VIDEO ANIMASI 4 TAHAP) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konsep: Cara Kerja Grad-CAM (Video 4 Tahap)" data-notes="Alokasi waktu: 3.5 menit. Menjelaskan ide inti Grad-CAM dengan video animasi 4 langkah nyata dari foto 512x512, feature map relu_4 16x16, gradien GradientTape, hingga overlay Jet 42 persen." style="justify-content:space-between;">
      <div>{_head("FASE 5B &middot; KONSEP INTI GRAD-CAM (VIDEO ANIMASI)", 'Bagaimana <span class="hl-yellow" style="color:#B06000;">Grad-CAM</span> Mengintip Fokus Mata CNN?', "SEL 10 · VIDEO ALUR")}</div>
      <div class="card" style="padding:10px 14px; flex:1; min-height:0; margin-top:9px; justify-content:space-between; gap:8px;">
        <div class="vid-wrap" style="max-height:316px; cursor:pointer;" title="Klik video untuk Pause / Play">
          <video class="vid-live" src="assets/P08/vid_s14_gradcam_flow.webm" poster="assets/P08/vid_s14_poster.png" autoplay loop muted playsinline onclick="this.paused?this.play():this.pause()" style="max-height:310px;"></video>
          <img class="vid-print-poster" src="assets/P08/vid_s14_poster.png" alt="Alur 4 Tahap Grad-CAM" style="max-height:310px;"/>
        </div>
        <div style="background:#FEF7E0; border:1px solid #FDE293; border-radius:9px; padding:8px 13px; font-size:11.3px; color:#202124;">
          <strong>Analogi Stabilo Peta Perhatian:</strong> <code>tf.GradientTape</code> membobot <code>128</code> peta fitur <code>{gc_layer}</code> &rarr; disaring <code>ReLU</code> &rarr; area <strong style="color:#C5221F;">merah/kuning</strong> paling kuat mendorong skor kelas target, area <strong style="color:#1A73E8;">biru</strong> pasif.
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S15 · KENAPA TARGET GRAD-CAM HARUS LAYER KONVOLUSI TERAKHIR? [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Mengapa Layer Konvolusi Terakhir (relu_4)?" data-notes="Alokasi waktu: 3.0 menit. Menjelaskan dengan ekstraksi nyata dari model_final.keras mengapa Grad-CAM selalu mengambil layer konvolusi terakhir (relu_4), bukan conv_1 dan bukan setelah GAP." style="justify-content:space-between;">
      <div>{_head("FASE 5B &middot; BUKTI EKSTRAKSI LAYER NYATA", f'Kenapa Target Grad-CAM Harus <span class="hl-green">Layer Konvolusi Terakhir</span> (<code>{gc_layer}</code>)?', f"SEL 10 · {gc_shape}")}</div>
      <div class="card" style="padding:9px 12px; margin-top:9px; justify-content:center; align-items:center;">
        <img src="assets/P08/s15_layer_comparison.png" alt="Perbandingan Ekstraksi Nyata conv_1 vs relu_4 vs GAP" style="width:100%; max-height:230px; object-fit:contain;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:11px; flex:1; min-height:0; margin-top:9px;">
        <div class="card tint-blue" style="padding:10px 13px; border:1.5px solid #4285F4; justify-content:center; gap:4px;">
          <span class="pill blue" style="align-self:flex-start; font-size:9.5px;">1. BLOK AWAL (conv_1)</span>
          <div style="font-size:11px; line-height:1.48; color:#202124;">Resolusinya tajam (<code>256&times;256</code>), tapi baru menangkap garis tepi polos — belum paham bentuk karakter.</div>
        </div>
        <div class="card tint-green" style="padding:10px 13px; border:2.2px solid #34A853; justify-content:center; gap:4px;">
          <span class="pill green" style="align-self:flex-start; font-size:9.5px;">&#9733; 2. BLOK TERAKHIR ({gc_layer})</span>
          <div style="font-size:11px; line-height:1.48; color:#202124;"><strong>Titik tengah sempurna!</strong> Sudah mengenali siluet figurin (128 filter) <strong>sekaligus</strong> masih punya peta 2D <code>{gc_shape}</code>!</div>
        </div>
        <div class="card tint-red" style="padding:10px 13px; border:1.5px solid #EA4335; justify-content:center; gap:4px;">
          <span class="pill red" style="align-self:flex-start; font-size:9.5px;">3. SETELAH GAP / DENSE</span>
          <div style="font-size:11px; line-height:1.48; color:#202124;">Menyusut menjadi <code>128</code> batang 1D: koordinat kiri/kanan/atas/bawah lenyap &rarr; mustahil digambar jadi heatmap 2D!</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S16 · STEP 2.1 ANATOMI GRAD-CAM 4 TAHAP PADA 1 FOTO NYATA (SEL 11) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 2.1: Anatomi Grad-CAM 4 Tahap" data-notes="Alokasi waktu: 3.0 menit. Step 2.1 pada Sel 11: menampilkan bukti eksekusi nyata 4 langkah Grad-CAM dari foto input 512x512, feature map relu_4 16x16, heatmap mentah, hingga overlay." style="justify-content:space-between;">
      <div>{_head("FASE 5B &middot; STEP 2.1 BUKTI VISUAL 1 FOTO", 'Anatomi <span class="hl-yellow" style="color:#B06000;">Grad-CAM 4 Tahap</span> pada Foto Uji Nyata', "SEL 11 · 05_gradcam_anatomy.png")}</div>
      <div class="card" style="padding:12px; flex:1; min-height:0; margin-top:10px; justify-content:center; align-items:center;">
        <div class="card-top-bar bar-yellow"></div>
        <img src="assets/P08/05_gradcam_anatomy.png" alt="Anatomi Grad-CAM 4 Tahap" style="width:100%; max-height:330px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:9px;">
        <div class="card tint-blue" style="display:block; padding:9px 12px; border:1px solid #C6DAFC; font-size:10.9px; line-height:1.48;">
          <strong style="color:#1A73E8;">Panel 2 (Feature Map):</strong> Rata-rata polos dari 128 filter <code>{gc_layer}</code> — belum tahu kelas mana yang ingin dijelaskan.
        </div>
        <div class="card tint-yellow" style="display:block; padding:9px 12px; border:1px solid #FDE293; font-size:10.9px; line-height:1.48;">
          <strong style="color:#B06000;">Panel 3 (Heatmap Gradien):</strong> Setelah dibobot gradien kelas target + ReLU, hanya area pendorong kelas yang menyala merah!
        </div>
        <div class="card tint-green" style="display:block; padding:9px 12px; border:1px solid #A8DAB5; font-size:10.9px; line-height:1.48;">
          <strong style="color:#137333;">Panel 4 (Overlay):</strong> Memudahkan mata manusia mengecek cepat apakah sorotan merah jatuh ke figurin atau ke latar.
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S17 · STEP 2.2 AUDIT KUANTITATIF 40 FOTO: TENGAH vs TEPI (SEL 12) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 2.2: Audit Fokus Tengah vs Tepi (40 Foto)" data-notes="Alokasi waktu: 3.5 menit. Step 2.2 pada Sel 12: audit kuantitatif 40 foto Test Set mengukur proporsi energi heatmap di kotak tengah (proxy area figurin) versus tepi (proxy area latar)." style="justify-content:space-between;">
      <div>{_head("FASE 5B &middot; STEP 2.2 AUDIT KUANTITATIF 40 FOTO", 'Ke Mana CNN Melihat? <span class="hl-green">Tengah (Figurin)</span> vs <span class="hl-red">Tepi (Latar)</span>', "SEL 12 · 05_gradcam_attention.csv")}</div>
      <div style="display:grid; grid-template-columns:1.22fr 0.78fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P08/05_gradcam_attention_summary.png" alt="Audit Kuantitatif Grad-CAM 40 Foto" style="width:100%; max-height:345px; object-fit:contain;"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card tint-red" style="flex:1; padding:12px 14px; border:1.6px solid #EA4335; justify-content:center; gap:4px;">
            <span class="pill red">PUNCAK JATUH DI LATAR/TEPI</span>
            <div style="font-family:var(--font-code); font-size:22px; font-weight:700; color:#C5221F;">{es['peak_in_border_bg_pct']:.1f}% (14/40 foto)</div>
            <div style="font-size:11px; color:#202124;">Lebih dari 1/3 foto uji memiliki titik terpanas Grad-CAM di luar kotak tengah figurin!</div>
          </div>
          <div class="card tint-green" style="flex:1; padding:12px 14px; border:1.5px solid #34A853; justify-content:center; gap:4px;">
            <span class="pill green">ENERGI TENGAH: POLOS vs RAMAI</span>
            <div style="font-family:var(--font-code); font-size:16px; font-weight:700; color:#137333;">{es['polos_center_energy_pct']:.1f}% vs {es['ramai_center_energy_pct']:.1f}%</div>
            <div style="font-size:11px; color:#202124;">Di latar Ramai, fokus energi menyebar keluar <code>5.5 pp</code> ke area rak/latar!</div>
          </div>
          <div class="card tint-blue" style="flex:1; padding:12px 14px; border:1.5px solid #4285F4; justify-content:center; gap:4px;">
            <span class="pill blue">ENERGI TENGAH: BENAR vs SALAH</span>
            <div style="font-family:var(--font-code); font-size:16px; font-weight:700; color:#1A73E8;">{ae['ok_center_energy_pct']:.1f}% vs {ae['err_center_energy_pct']:.1f}%</div>
            <div style="font-size:11px; color:#202124;">Saat prediksi benar, perhatian CNN rata-rata <code>+5.9 pp</code> lebih terpusat di tengah!</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S18 · STEP 3.1 INSPEKTOR GRAD-CAM 2×2 INTERAKTIF (SEL 14) [4.0m]
    # =========================================================================
    q_btns = "".join(
        f'<button type="button" id="quad-btn-{q["key"]}" class="btn-ui outline" style="padding:5px 12px; font-size:11px;" onclick="setP08Quad(\'{q["key"]}\')">{q["label"]}</button>'
        for q in quads
    )
    slides.append(f"""
    <section class="slide" id="sim-quad-slide" data-title="Step 3.1: Inspektor Grad-CAM 2×2 (Interaktif)" data-notes="Alokasi waktu: 4.0 menit. Step 3.1 pada Sel 14: inspeksi interaktif 4 kuadran Grad-CAM (Benar/Salah x Polos/Ramai) lengkap dengan perbandingan foto asli vs overlay dan bar energi Tengah vs Tepi." style="justify-content:space-between;">
      <div>{_head("FASE 5B &middot; STEP 3.1 MATRIKS 2&times;2 (INTERAKTIF)", 'Inspektor <span class="hl-yellow" style="color:#B06000;">Grad-CAM 2&times;2</span>: Benar/Salah &times; Polos/Ramai', "SEL 14 · KLIK KUADRAN")}</div>
      <div style="display:flex; align-items:center; justify-content:space-between; gap:10px; margin-top:8px; flex-wrap:wrap;">
        <div style="display:flex; gap:8px; flex-wrap:wrap;">{q_btns}</div>
        <span id="quad-det-badge" class="pill green" style="font-size:10.5px;"></span>
      </div>
      <div class="card" style="padding:14px 16px; flex:1; min-height:0; margin-top:8px; justify-content:space-between; gap:10px; border:1.8px solid #FBBC04;">
        <div style="font-family:var(--font-title); font-size:14px; font-weight:700; color:#202124;" id="quad-det-title"></div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px; align-items:center;">
          <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:11px; padding:8px; text-align:center;">
            <div style="font-size:10px; font-weight:700; color:#5F6368; margin-bottom:5px;">FOTO INPUT ASLI (512&times;512)</div>
            <img id="quad-img-orig" src="assets/P08/quad_ok_polos_orig.jpg" alt="Foto Asli" style="height:192px; width:192px; object-fit:cover; border-radius:9px;"/>
          </div>
          <div style="background:#FEF7E0; border:1px solid #FDE293; border-radius:11px; padding:8px; text-align:center;">
            <div style="font-size:10px; font-weight:700; color:#B06000; margin-bottom:5px;">OVERLAY GRAD-CAM ({gc_layer})</div>
            <img id="quad-img-gc" src="assets/P08/quad_ok_polos_gc.jpg" alt="Overlay Grad-CAM" style="height:192px; width:192px; object-fit:cover; border-radius:9px;"/>
          </div>
        </div>
        <div id="quad-det-bars"></div>
        <div id="quad-det-note" style="background:#F8F9FA; border-left:4px solid #4285F4; border-radius:0 9px 9px 0; padding:8px 12px; font-size:11.4px; color:#202124;"></div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S19 · STEP 3.2 BEDAH BLIND SPOT: COUNTERFACTUAL GRAD-CAM (SEL 15) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 3.2: Counterfactual Grad-CAM Blind Spot" data-notes="Alokasi waktu: 3.5 menit. Step 3.2 pada Sel 15: membedah kelas blind spot Elsa dan Sven dengan membandingkan peta panas kelas tebakan model melawan peta panas kelas asli (Counterfactual Grad-CAM)." style="justify-content:space-between;">
      <div>{_head("FASE 5B &middot; STEP 3.2 BEDAH BLIND SPOT ELSA &amp; SVEN", '<span class="hl-red">Counterfactual Grad-CAM</span>: Peta Tebakan vs Kelas Asli', "SEL 15 · 05_gradcam_blindspot.png")}</div>
      <div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P08/05_gradcam_blindspot.png" alt="Counterfactual Grad-CAM Elsa &amp; Sven" style="width:100%; max-height:365px; object-fit:contain;"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:center;">
          <div class="card tint-red" style="padding:13px 15px; border:1.5px solid #EA4335; gap:5px;">
            <span class="pill red">APA ITU COUNTERFACTUAL GRAD-CAM?</span>
            <p style="font-size:11.4px; line-height:1.54;">Kita menghitung gradien <strong>2 kali</strong> pada foto yang sama: sekali untuk kelas yang <strong>ditebak salah</strong> (tengah) dan sekali untuk kelas yang <strong>seharusnya benar</strong> (kanan).</p>
          </div>
          <div class="card tint-yellow" style="padding:13px 15px; border:1.5px solid #FBBC04; gap:5px;">
            <span class="pill yellow">TEMUAN KUNCI</span>
            <p style="font-size:11.4px; line-height:1.54;">Pada <code>IMG_6846</code> (Elsa ramai &rarr; Anna <code>56.9%</code>) &amp; <code>IMG_6859</code> (Sven ramai &rarr; Anna <code>52.0%</code>), sorotan kelas tebakan melebar ke bayangan &amp; rak gelap di sekitar figurin!</p>
          </div>
          <div class="card tint-green" style="padding:13px 15px; border:1.5px solid #34A853; gap:5px;">
            <strong style="color:#137333; font-size:12px;">Validasi Rekomendasi P07:</strong>
            <div style="font-size:11.2px; line-height:1.48;">Bukti visual ini langsung menguatkan Prioritas #1 &amp; #2 P07: <strong>perdekat framing figurin</strong> &amp; tambah foto latar ramai!</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S20 · KONFIRMASI HIPOTESIS P07 → BUKTI VISUAL P08 [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konfirmasi Hipotesis P07 dengan Bukti P08" data-notes="Alokasi waktu: 2.5 menit. Menyilangkan 3 hipotesis dari analisis P07 dengan hasil bukti kuantitatif dan visual Grad-CAM P08 secara jujur." style="justify-content:space-between;">
      <div>{_head("FASE 5B &middot; VALIDASI HIPOTESIS", 'Uji Silang: <span class="hl-blue">Hipotesis P07</span> &rarr; <span class="hl-green">Bukti Grad-CAM P08</span>', "SINTESIS VISUAL")}</div>
      <div class="card" style="padding:12px 15px; flex:1; min-height:0; margin-top:10px; justify-content:center;">
        <table class="tbl-clean" style="font-size:11.3px;">
          <thead>
            <tr><th style="width:24%;">Hipotesis dari P07</th><th style="width:18%;">Bukti Visual Nyata</th><th style="width:36%;">Temuan Kuantitatif P08</th><th style="width:22%;">Status Ilmiah</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. Latar ramai mengecoh fokus CNN</strong></td>
              <td><img src="assets/P08/s20_ev_1.jpg" alt="Polos vs Ramai" style="height:68px; width:136px; object-fit:cover; border-radius:7px; border:1.5px solid #34A853;"/></td>
              <td>Energi tengah turun <code>{es['polos_center_energy_pct']:.1f}% &rarr; {es['ramai_center_energy_pct']:.1f}%</code> di latar Ramai; <strong>100% (5/5) Overconfident Error</strong> di latar Ramai!</td>
              <td><span class="gate-pill gate-ok">&#10003; TERKONFIRMASI KUAT</span></td>
            </tr>
            <tr>
              <td><strong>2. GAP di latar polos masih bisa meleset</strong></td>
              <td><img src="assets/P08/s20_ev_2.jpg" alt="IMG_6867 Tepi 72.4%" style="height:68px; width:68px; object-fit:cover; border-radius:7px; border:1.5px solid #FBBC04;"/></td>
              <td>Pada <code>IMG_6867</code> (Elsa Polos &rarr; Olaf), <strong>72.4% energi</strong> menyebar ke tepi/padding, hanya <code>27.6%</code> di figurin!</td>
              <td><span class="gate-pill gate-ok">&#10003; TERKONFIRMASI</span></td>
            </tr>
            <tr>
              <td><strong>3. Fokus tengah pasti menghasilkan tebakan benar</strong></td>
              <td><img src="assets/P08/s20_ev_3.jpg" alt="IMG_6846 Tengah tapi salah" style="height:68px; width:68px; object-fit:cover; border-radius:7px; border:1.5px solid #EA4335;"/></td>
              <td>Pada <code>IMG_6846</code> (Elsa Ramai), <code>64.3%</code> energi berada di tengah namun CNN <strong>tetap salah</strong> menebak Anna (<code>56.9%</code>)!</td>
              <td><span class="gate-pill gate-bad">&#10005; TERBANTAH (BATASAN!)</span></td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="callout yellow" style="margin-top:9px; font-size:11.4px;">
        <strong>Pelajaran dari Baris #3:</strong> Heatmap merah yang jatuh di badan figurin <strong>tidak otomatis menjamin tebakan benar</strong> — itulah kenapa kita wajib memahami 3 batasan Grad-CAM di slide berikutnya!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S21 · KETERBATASAN WAJIB GRAD-CAM (KEJUJURAN ILMIAH) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Keterbatasan Ilmiah Grad-CAM" data-notes="Alokasi waktu: 3.0 menit. Menyampaikan secara tegas 3 keterbatasan ilmiah Grad-CAM (resolusi kasar, korelasi bukan kausalitas, dan ilusi visual) sesuai kebijakan metodologi." style="justify-content:space-between;">
      <div>{_head("FASE 5B &middot; KEJUJURAN ILMIAH WAJIB", '3 Keterbatasan <span class="hl-red">Grad-CAM</span> yang Wajib Disampaikan di Laporan', "BUKAN BUKTI KAUSAL")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:13px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-yellow" style="padding:12px 14px; border:1.8px solid #FBBC04; justify-content:space-between; gap:6px;">
          <span class="pill yellow" style="align-self:flex-start; font-size:9.5px;">BATASAN 1 · RESOLUSI KASAR</span>
          <div class="illus-box" style="height:142px; padding:4px;"><img src="assets/P08/s21_grid_16x16.jpg" alt="Grid 16x16 Kasar" style="max-height:134px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:13.8px; color:#B06000; margin:0 0 3px;">Peta <code>16&times;16</code> Diperbesar 32&times;</h3>
            <p style="font-size:10.9px; line-height:1.45; color:#202124;">1 kotak = area <code>32&times;32 px</code>. Hanya indikasi wilayah kasar, bukan detail mata/mahkota.</p>
          </div>
          <div style="background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:5px 9px; font-size:10px; color:#B06000; font-weight:700;">Tulis "indikasi area", bukan "piksel pasti".</div>
        </div>
        <div class="card tint-red" style="padding:12px 14px; border:2px solid #EA4335; justify-content:space-between; gap:6px;">
          <span class="pill red" style="align-self:flex-start; font-size:9.5px;">BATASAN 2 · BUKAN KAUSAL</span>
          <div class="illus-box" style="height:142px; padding:4px;"><img src="assets/P08/s21_causal.jpg" alt="Ilustrasi Uji Occlusion Kausal" style="max-height:134px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:13.8px; color:#C5221F; margin:0 0 3px;">Korelasi Gradien &ne; Sebab-Akibat</h3>
            <p style="font-size:10.9px; line-height:1.45; color:#202124;">Menunjukkan area sensitif secara matematis — untuk uji kausal perlu eksperimen tutup/hapus latar.</p>
          </div>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:7px; padding:5px 9px; font-size:10px; color:#C5221F; font-weight:700;">Uji kausal = tutup latar lalu cek skor!</div>
        </div>
        <div class="card tint-blue" style="padding:12px 14px; border:1.8px solid #4285F4; justify-content:space-between; gap:6px;">
          <span class="pill blue" style="align-self:flex-start; font-size:9.5px;">BATASAN 3 · BIAS KONFIRMASI</span>
          <div class="illus-box" style="height:142px; padding:4px;"><img src="assets/P08/quad_err_ramai_gc.jpg" alt="IMG_6846 Merah di tengah tapi salah" style="max-height:134px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:13.8px; color:#1A73E8; margin:0 0 3px;">Menyala di Objek Tapi Tetap Salah</h3>
            <p style="font-size:10.9px; line-height:1.45; color:#202124;">Bukti nyata <code>IMG_6846</code>: <code>64.3%</code> energi di tengah tapi salah tebak Anna (<code>56.9%</code>)!</p>
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:7px; padding:5px 9px; font-size:10px; color:#1A73E8; font-weight:700;">Jangan cherry-picking heatmap cantik saja!</div>
        </div>
      </div>
      <div class="callout red" style="margin-top:8px; font-size:11.2px; padding:8px 13px;">
        <strong>Kalimat Emas Laporan &amp; Mock Defense:</strong> <em>"Grad-CAM memberikan penjelasan visual kasar untuk mendeteksi indikasi distraksi latar, namun bukan bukti kausal keputusan jaringan."</em>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S22 · CEK PEMAHAMAN #2 — GRAD-CAM (Q&A REVEAL) [2.5m]
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa-p08-2",
            qa_num=2,
            kicker="CEK PEMAHAMAN #2 &middot; BAGIAN 2 GRAD-CAM",
            title_html='Apakah Heatmap Merah = <span class="hl-red">Bukti Sebab-Akibat</span>?',
            question_html=(
                'Pada <code>IMG_6869.jpg</code> (Christoph Polos), heatmap Grad-CAM menyala merah <code>100%</code> tepat di area tengah figurin '
                'dan model menebak benar (<code>82.8%</code>). Pernyataan ilmiah mana yang <strong>paling tepat</strong> ditulis di laporan?'
            ),
            choices=[
                "<strong>A.</strong> Grad-CAM membuktikan secara kausal 100% bahwa model memahami anatomi wajah Christoph.",
                "<strong>B.</strong> Grad-CAM menunjukkan indikasi kasar bahwa area tengah berkorelasi kuat dengan skor prediksi Christoph, namun tetap bukan bukti kausal.",
                "<strong>C.</strong> Karena 1 foto ini fokus 100% di tengah, maka model kita pasti sudah bebas dari Shortcut Learning di seluruh foto.",
            ],
            answer_html=(
                "<strong>Jawaban B benar!</strong> Penulisan ilmiah yang jujur selalu menyebut Grad-CAM sebagai <strong>indikasi korelasi visual kasar</strong>, "
                "bukan bukti kausal, dan selalu melaporkannya bersama statistik agregat 40 foto (termasuk <code>35%</code> foto yang puncaknya jatuh di tepi/latar)."
            ),
            vis_q_html=(
                '<span class="pill yellow">CONTOH NYATA IMG_6869</span>'
                '<img src="assets/P08/quad_ok_polos_gc.jpg" alt="Grad-CAM IMG_6869" style="width:175px; height:175px; object-fit:cover; border-radius:12px; border:2px solid #FBBC04; margin:8px auto 6px; display:block;"/>'
                '<div style="font-size:11.2px; color:#5F6368;">Pred: Christoph (82.8%) &middot; Energi tengah 100%</div>'
            ),
            vis_a_html=(
                '<span class="pill green">&#10003; ETIKA INTERPRETASI</span>'
                '<div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:11px; padding:14px; margin-top:10px; text-align:left; font-size:11.8px; line-height:1.55;">'
                '<strong>&#10003; Tepat:</strong> "Indikasi area yang berkorelasi kuat dengan aktivasi kelas."<br/><br/>'
                '<strong>&#10005; Hindari:</strong> "Terbukti secara kausal model memahami wajah karakter."'
                '</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Cek Pemahaman #2: memastikan peserta mampu merumuskan kalimat interpretasi Grad-CAM yang jujur dan tidak overclaim.",
            bar_color="yellow",
            correct_choice="B",
            data_title="Cek Pemahaman #2: Batasan Grad-CAM",
        )
    )

    # =========================================================================
    # S23 · REKAP PENUTUP FASE 5 EVALUATION → JEMBATAN KE FASE 6 DEPLOYMENT [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Rekap Fase 5 → Jembatan ke Fase 6 Deployment" data-notes="Alokasi waktu: 2.5 menit. Merangkum seluruh temuan Fase 5 (P07 + P08) dan menerjemahkannya langsung menjadi syarat desain untuk Fase 6 Deployment." style="justify-content:space-between;">
      <div>{_head("TRANSISI CRISP-DM &middot; FASE 5 &rarr; FASE 6", 'Bekal dari <span class="hl-yellow" style="color:#B06000;">Evaluation</span> untuk Desain <span class="hl-green">Deployment</span>', "JEMBATAN FASE 6")}</div>
      <div style="display:flex; flex-direction:column; gap:10px; flex:1; min-height:0; margin-top:10px; justify-content:center;">
        <div style="display:grid; grid-template-columns:1fr 38px 1fr; align-items:center; gap:8px;">
          <div class="card tint-yellow" style="padding:11px 14px; border:1.6px solid #FBBC04; flex-direction:row; align-items:center; gap:12px;">
            <div style="min-width:66px; height:66px; border-radius:10px; background:#FFF; border:2px solid #EA4335; display:flex; flex-direction:column; align-items:center; justify-content:center;">
              <strong style="font-family:var(--font-code); font-size:16px; color:#C5221F;">{ts['accuracy']:.1f}%</strong>
              <span style="font-size:8.8px; color:#5F6368;">Test Acc</span>
            </div>
            <div style="font-size:11.3px; line-height:1.45;"><strong>1. Banyak Tebakan Ragu (&lt;50%):</strong> Tanpa penyaring, jawaban lemah ikut tampil ke pengguna.</div>
          </div>
          <div style="text-align:center; font-size:22px; font-weight:800; color:#137333;">&rarr;</div>
          <div class="card tint-green" style="padding:11px 14px; border:1.8px solid #34A853; flex-direction:row; align-items:center; gap:12px;">
            <div style="min-width:66px; height:66px; border-radius:10px; background:#FFF; border:2px solid #34A853; display:flex; flex-direction:column; align-items:center; justify-content:center;">
              <strong style="font-family:var(--font-code); font-size:16px; color:#137333;">{guard['accuracy_kept_at_50pct']:.1f}%</strong>
              <span style="font-size:8.8px; color:#137333;">Thr 50%</span>
            </div>
            <div style="font-size:11.3px; line-height:1.45;"><strong>Pasang Confidence Guardrail:</strong> Tolak otomatis skor &lt;50% &rarr; akurasi terjawab naik <code>+17.0 pp</code>!</div>
          </div>
        </div>
        <div style="display:grid; grid-template-columns:1fr 38px 1fr; align-items:center; gap:8px;">
          <div class="card tint-yellow" style="padding:11px 14px; border:1.6px solid #FBBC04; flex-direction:row; align-items:center; gap:12px;">
            <img src="assets/P08/quad_err_ramai_gc.jpg" alt="Distraksi Latar" style="width:66px; height:66px; border-radius:10px; object-fit:cover; border:2px solid #FBBC04; flex-shrink:0;"/>
            <div style="font-size:11.3px; line-height:1.45;"><strong>2. Distraksi Latar ({es['peak_in_border_bg_pct']:.0f}% tepi):</strong> Pengguna butuh tahu apakah CNN sedang melihat latar atau objek.</div>
          </div>
          <div style="text-align:center; font-size:22px; font-weight:800; color:#137333;">&rarr;</div>
          <div class="card tint-green" style="padding:11px 14px; border:1.8px solid #34A853; flex-direction:row; align-items:center; gap:12px;">
            <img src="assets/P08/quad_ok_polos_gc.jpg" alt="Grad-CAM di UI" style="width:66px; height:66px; border-radius:10px; object-fit:cover; border:2px solid #34A853; flex-shrink:0;"/>
            <div style="font-size:11.3px; line-height:1.45;"><strong>Tampilkan Grad-CAM + Disclaimer:</strong> Aplikasi web langsung menampakkan peta fokus &amp; batasannya.</div>
          </div>
        </div>
        <div style="display:grid; grid-template-columns:1fr 38px 1fr; align-items:center; gap:8px;">
          <div class="card tint-yellow" style="padding:11px 14px; border:1.6px solid #FBBC04; flex-direction:row; align-items:center; gap:12px;">
            <img src="assets/P08/s34_qa_skew_bad.jpg" alt="Input Rusak Skew" style="width:66px; height:66px; border-radius:10px; object-fit:cover; border:2px solid #EA4335; flex-shrink:0;"/>
            <div style="font-size:11.3px; line-height:1.45;"><strong>3. Input Sensitif (EXIF &amp; Skala):</strong> Salah rotasi/normalisasi langsung menghancurkan prediksi di produksi.</div>
          </div>
          <div style="text-align:center; font-size:22px; font-weight:800; color:#137333;">&rarr;</div>
          <div class="card tint-green" style="padding:11px 14px; border:1.8px solid #34A853; flex-direction:row; align-items:center; gap:12px;">
            <img src="assets/P08/s34_qa_skew_ok.jpg" alt="Letterbox Bersih" style="width:66px; height:66px; border-radius:10px; object-fit:cover; border:2px solid #34A853; flex-shrink:0;"/>
            <div style="font-size:11.3px; line-height:1.45;"><strong>Kunci di <code>inference_utils.py</code>:</strong> Auto-EXIF + Auto-Letterbox 512 &rarr; <code>10/10</code> identik P07!</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    return slides
