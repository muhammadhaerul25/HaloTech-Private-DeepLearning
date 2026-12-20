"""35-Slide Single-Purpose Storytelling CRISP-DM Project Guide (`half-guideline-project`)
for P06 Half-Project: Klasifikasi Karakter Disney Frozen.

Architecture principles:
- One Slide = One Clear Purpose (airy, scannable, colorful Google I/O design, 100% CNN focus).
- Storytelling narrative: Cover -> CRISP-DM Method -> Execution Map -> Fase 1 (Business Understanding + Setup)
  -> Fase 2 (Data Understanding: Collection + Galeri, Annotation, EDA)
  -> Fase 3 (Data Preparation: Splitting 70/20/10 + Galeri Grouping, 5-Step Data Processing w/ I/O, Packaging & tf.data)
  -> Step 7 (Run All 22 Cells & 6 Quality Gates) -> Closing.
- Exact 1-to-1 sync with `half-code-project.ipynb` (`SEL 03`–`SEL 24`).
- Total `data-notes` = exact `120.0` minutes.
- Data Augmentation stays hidden/disabled (`augmentation.enabled: false`).
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import make_closing_slide, make_cover_roadmap_slide  # noqa: E402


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


def build_crisp_slides(d: dict, footer: str) -> list[str]:
    n_tot = d["total_images"]
    cond = d["condition_counts"]
    n_sesi = d["sessions_count"]
    by_cls = d["by_class"]
    by_cc = d["by_class_cond"]
    audit = d["collection_audit"]
    quar = d["quarantine"]
    re_ex = d["running_example"]
    same_p = d["same_session_pair"]
    sp = d["splits"]
    sp_th = d["split_thumbs"]
    rnd = d["random_split_compare"]
    eda = d["eda_all"]
    proc = d["processing"]
    man = d["ready_manifest"]
    bv = man["tf_data_batch_verified"]
    mat_folder = d.get("material_folder", "P06 Half-Project")
    mat_rel = d.get("material_rel_dir", f"courses/deep-learning/materials/{mat_folder}")
    df_mb = d.get("dataset_final_size_mb", man.get("dataset_final_size_mb", 3.55))

    ftr = f'<div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>'
    cls_colors = ["#4285F4", "#EA4335", "#1A73E8", "#34A853", "#FBBC04"]
    slides: list[str] = []

    # =========================================================================
    # S01 · COVER — P06 HALF-PROJECT (CRISP-DM FASE 1–3) [3.0m]
    # =========================================================================
    char_strip = "".join(
        f'<div style="background:#FFF; border-radius:9px; overflow:hidden; border:1px solid #DADCE0; border-top:3px solid {col}; text-align:center;">'
        f'<img src="assets/P06/thumb_{c}.jpg" alt="{lbl}" style="width:100%; aspect-ratio:1/1; object-fit:cover; display:block;"/>'
        f'<div style="font-family:var(--font-title); font-size:9.2px; font-weight:700; color:#202124; padding:3px 2px;">{lbl}</div>'
        f'</div>'
        for c, lbl, col in zip(d["classes"], d["class_labels"], cls_colors)
    )
    slides.append(f"""
    <section class="slide active" data-title="Cover — P06 Half-Project" data-notes="Alokasi waktu: 3.0 menit. Cover P06 Half-Project berbasis metodologi CRISP-DM Fase 1 sampai 3 menuju dataset-final/." style="background: radial-gradient(circle at 86% 24%, rgba(66,133,244,0.11) 0%, rgba(234,67,53,0.06) 36%, rgba(52,168,83,0.06) 68%, #FFFFFF 100%); justify-content: space-between;">
      <div class="cover-orb-br"></div>
      <div class="cluster-4" aria-hidden="true">
        <div class="c-circle"></div><div class="c-square"></div><div class="c-tri"></div><div class="c-pill"></div>
      </div>
      <div style="display:flex; align-items:center; gap:10px; z-index:2;">
        <div class="badge-pill"><span class="dot-group"><span class="d-b"></span><span class="d-r"></span><span class="d-y"></span><span class="d-g"></span></span>DEEP LEARNING TRACK &middot; FROZENVISION &middot; CRISP-DM FASE 1&ndash;3</div>
      </div>
      <div class="cover-grid" style="z-index:2; grid-template-columns:1.04fr 0.96fr; gap:26px;">
        <div>
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; letter-spacing:0.08em; color:#1A73E8; text-transform:uppercase; margin-bottom:6px;">Panduan Persiapan Data Proyek CNN</div>
          <h1 style="font-size:43px; line-height:1.08; margin:0; color:#202124;">
            <span class="hl-blue">Frozen</span><span class="hl-green">Vision</span>
          </h1>
          <div style="font-family:var(--font-title); font-size:21px; font-weight:700; color:#202124; margin-top:8px; line-height:1.25;">
            Data Preparation: <span class="hl-red">5 Figur</span> Karakter Frozen
          </div>
          <p class="lead" style="max-width:520px; margin-top:12px; font-size:14.2px; line-height:1.58; color:#3C4043;">
            Alur langkah demi langkah mengolah foto mentah menjadi <code style="white-space:nowrap;">dataset-final/</code> siap latih CNN dengan metodologi standar <strong>CRISP-DM</strong>.
          </p>
          <div style="display:flex; flex-wrap:nowrap; gap:6px; margin-top:16px;">
            <span class="pill blue" style="font-size:10.5px; padding:4px 10px; white-space:nowrap;">1. Collection &amp; Label</span>
            <span class="pill red" style="font-size:10.5px; padding:4px 10px; white-space:nowrap;">2. EDA &amp; Split 70/20/10</span>
            <span class="pill green" style="font-size:10.5px; padding:4px 10px; white-space:nowrap;">3. Processing &amp; tf.data</span>
          </div>
          <div style="margin-top:20px; padding-top:12px; border-top:1px solid #E0E3E7; display:flex; align-items:center; gap:10px; font-size:13px; color:#5F6368;">
            <span>Presented by <strong style="color:#202124;">Muhammad Haerul</strong></span>
            <span>&middot;</span>
            <span>Fokus 100% CNN</span>
            <span>&middot;</span>
            <span>Standar CRISP-DM</span>
          </div>
        </div>
        <div class="card" style="padding:16px; border:1.5px solid #DADCE0; border-radius:20px; box-shadow:0 14px 34px rgba(32,33,36,0.09); gap:10px; background:rgba(255,255,255,0.96);">
          <div class="bar-4color"></div>
          <div style="display:flex; justify-content:space-between; align-items:center; margin-top:4px;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">FrozenVision Dataset</span>
            <span class="pill blue" style="font-size:10px; padding:2px 9px;">{n_tot} Foto &middot; 5 Karakter</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:9px;">
            <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:10px; padding:7px; display:flex; align-items:center; gap:9px;">
              <img src="assets/P06/proc_polos_orig.jpg" alt="Polos" style="width:52px; height:64px; object-fit:cover; border-radius:7px; border:1.5px solid #4285F4;"/>
              <div>
                <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#1A73E8;">Latar Polos</div>
                <div style="font-family:var(--font-code); font-size:11px; color:#202124; font-weight:700;">{cond['polos']} foto</div>
              </div>
            </div>
            <div style="background:#FCE8E6; border:1px solid #F6AEA9; border-radius:10px; padding:7px; display:flex; align-items:center; gap:9px;">
              <img src="assets/P06/proc_ramai_orig.jpg" alt="Ramai" style="width:52px; height:64px; object-fit:cover; border-radius:7px; border:1.5px solid #EA4335;"/>
              <div>
                <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#C5221F;">Latar Ramai</div>
                <div style="font-family:var(--font-code); font-size:11px; color:#202124; font-weight:700;">{cond['ramai']} foto</div>
              </div>
            </div>
          </div>
          <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:6px;">
            {char_strip}
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center; font-family:var(--font-code); font-size:9.8px; font-weight:700; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:9px; padding:6px 10px;">
            <span style="color:#1A73E8;">dataset-collected/</span><span style="color:#9AA0A6;">&rarr;</span>
            <span style="color:#C5221F;">dataset-stages/</span><span style="color:#9AA0A6;">&rarr;</span>
            <span style="color:#137333;">dataset-final/ &#10003;</span>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S02 · KERANGKA METODOLOGI CRISP-DM (6 FASE -> CAKUPAN HALF-PROJECT) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Metodologi Resmi: CRISP-DM" data-notes="Alokasi waktu: 3.5 menit. Memperkenalkan kerangka standar CRISP-DM (Cross-Industry Standard Process for Data Mining) dan batas cakupan Half-Project pada Fase 1 hingga 3." style="justify-content:space-between;">
      <div>{_head("KERANGKA METODOLOGI &middot; SIAP RUJUKAN PAPER", 'Standar Global: <span class="hl-blue">CRISP-DM</span> (Fase 1&ndash;3 di Half-Project)')}</div>
      <div class="card" style="padding:16px; flex:1; min-height:0; margin-top:10px; justify-content:center;">
        <svg viewBox="0 0 960 250" style="width:100%; height:auto;">
          <rect x="8" y="8" width="474" height="232" rx="16" fill="#E8F0FE" fill-opacity="0.45" stroke="#1A73E8" stroke-width="2" stroke-dasharray="7,4"/>
          <text x="245" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="12.5" font-weight="700" fill="#1A73E8">CAKUPAN P06 HALF-PROJECT (FASE 1 &ndash; FASE 3)</text>
          <rect x="494" y="8" width="458" height="232" rx="16" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.6"/>
          <text x="723" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="12.5" font-weight="700" fill="#5F6368">TAHAP LANJUTAN &middot; P07 (FASE 4&ndash;5) &amp; P08 (FASE 6)</text>

          <rect x="22" y="48" width="136" height="172" rx="12" fill="#FFF" stroke="#4285F4" stroke-width="2"/>
          <rect x="22" y="48" width="136" height="28" rx="10" fill="#4285F4"/>
          <text x="90" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 1</text>
          <text x="90" y="98" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#1A73E8">Business</text>
          <text x="90" y="114" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#1A73E8">Understanding</text>
          <text x="90" y="144" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#3C4043">Tujuan, kriteria,</text>
          <text x="90" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#3C4043">&amp; setup SEED=42</text>
          <text x="90" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#137333">&#10003; Step 0</text>
          <text x="167" y="138" text-anchor="middle" font-size="16" font-weight="700" fill="#1A73E8">&rarr;</text>

          <rect x="177" y="48" width="136" height="172" rx="12" fill="#FFF" stroke="#EA4335" stroke-width="2"/>
          <rect x="177" y="48" width="136" height="28" rx="10" fill="#EA4335"/>
          <text x="245" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 2</text>
          <text x="245" y="98" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#C5221F">Data</text>
          <text x="245" y="114" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#C5221F">Understanding</text>
          <text x="245" y="144" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#3C4043">Collection, Label,</text>
          <text x="245" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#3C4043">Karantina &amp; EDA</text>
          <text x="245" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#137333">&#10003; Step 1&ndash;3</text>
          <text x="322" y="138" text-anchor="middle" font-size="16" font-weight="700" fill="#137333">&rarr;</text>

          <rect x="332" y="48" width="136" height="172" rx="12" fill="#FFF" stroke="#34A853" stroke-width="2.2"/>
          <rect x="332" y="48" width="136" height="28" rx="10" fill="#34A853"/>
          <text x="400" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 3</text>
          <text x="400" y="98" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#137333">Data</text>
          <text x="400" y="114" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#137333">Preparation</text>
          <text x="400" y="144" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#3C4043">Splitting, Letterbox,</text>
          <text x="400" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#3C4043">&amp; dataset-final/</text>
          <text x="400" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="#137333">&#10003; Step 4&ndash;7</text>
          <text x="488" y="138" text-anchor="middle" font-size="16" font-weight="700" fill="#5F6368">&rarr;</text>

          <rect x="506" y="48" width="134" height="172" rx="12" fill="#FFF" stroke="#DADCE0" stroke-width="1.5"/>
          <rect x="506" y="48" width="134" height="28" rx="10" fill="#5F6368"/>
          <text x="573" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 4</text>
          <text x="573" y="102" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#3C4043">Modeling</text>
          <text x="573" y="144" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#5F6368">Latih model CNN</text>
          <text x="573" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#5F6368">memakai dataset-final/</text>
          <text x="573" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" fill="#5F6368">P07</text>
          <text x="649" y="138" text-anchor="middle" font-size="16" fill="#9AA0A6">&rarr;</text>

          <rect x="658" y="48" width="134" height="172" rx="12" fill="#FFF" stroke="#DADCE0" stroke-width="1.5"/>
          <rect x="658" y="48" width="134" height="28" rx="10" fill="#5F6368"/>
          <text x="725" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 5</text>
          <text x="725" y="102" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#3C4043">Evaluation</text>
          <text x="725" y="144" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#5F6368">Uji Test Set 1&times;</text>
          <text x="725" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#5F6368">&amp; Confusion Matrix</text>
          <text x="725" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" fill="#5F6368">P07</text>
          <text x="801" y="138" text-anchor="middle" font-size="16" fill="#9AA0A6">&rarr;</text>

          <rect x="810" y="48" width="130" height="172" rx="12" fill="#FFF" stroke="#DADCE0" stroke-width="1.5"/>
          <rect x="810" y="48" width="130" height="28" rx="10" fill="#5F6368"/>
          <text x="875" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 6</text>
          <text x="875" y="102" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#3C4043">Deployment</text>
          <text x="875" y="144" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#5F6368">Ekspor model</text>
          <text x="875" y="160" text-anchor="middle" font-family="Roboto, Arial" font-size="10" fill="#5F6368">&amp; inferensi nyata</text>
          <text x="875" y="202" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" fill="#5F6368">P08</text>
        </svg>
      </div>
      <div class="callout" style="margin-top:10px; font-size:12px;">
        <strong>CRISP-DM</strong> (<em>Cross-Industry Standard Process for Data Mining</em>) memastikan data bersih, teraudit, &amp; bebas kebocoran sebelum Modeling dimulai.
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S03 · PETA EKSEKUSI 1-TO-1 (STEP 0–7 <-> SEL NOTEBOOK) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Peta Eksekusi: Step 0–7 ↔ Sel Notebook" data-notes="Alokasi waktu: 3.5 menit. Peta eksekusi 1-to-1 antara 8 langkah kerja Step 0 sampai Step 7 dengan nomor sel pada half-code-project.ipynb." style="justify-content:space-between;">
      <div>{_head("OVERVIEW &middot; SINKRONISASI PANDUAN &harr; NOTEBOOK", 'Urutan Kerja <span class="hl-blue">Step 0 &rarr; Step 7</span> &amp; <span class="hl-green">Sel Eksekusi</span>', "NOTEBOOK · 24 SEL")}</div>
      <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:11px; flex:1; align-content:center; margin:6px 0;">
        <div class="card surface" style="padding:13px; border:1.5px solid #4285F4; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill blue" style="font-size:10px;">STEP 0</span><code>Sel 03–04</code></div>
          <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#1A73E8;">Setup &amp; Path</div>
          <div style="font-size:11.2px; color:#3C4043;">Install <code>pillow-heif</code>, upload <code>.zip</code> Colab, &amp; kunci <code>SEED=42</code>.</div>
        </div>
        <div class="card tint-red" style="padding:13px; border:1.5px solid #EA4335; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill red" style="font-size:10px;">STEP 1</span><code>Sel 06–08</code></div>
          <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#C5221F;">Data Collection</div>
          <div style="font-size:11.2px; color:#202124;">Unzip <code>.zip</code>, <code>.HEIC→.JPG</code> + EXIF, <code>verify()</code>, &amp; <code>SHA-256</code>.</div>
        </div>
        <div class="card tint-red" style="padding:13px; border:1.5px solid #EA4335; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill red" style="font-size:10px;">STEP 2</span><code>Sel 10</code></div>
          <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#C5221F;">Data Annotation</div>
          <div style="font-size:11.2px; color:#202124;">Label <code>0..4</code>, karantina, &amp; simpan metadata CSV.</div>
        </div>
        <div class="card tint-yellow" style="padding:13px; border:1.5px solid #FBBC04; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill yellow" style="font-size:10px;">STEP 3</span><code>Sel 12–13</code></div>
          <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#B06000;">EDA &amp; Statistik</div>
          <div style="font-size:11.2px; color:#202124;">Hitung distribusi, piksel &amp; plot Canny.</div>
        </div>
        <div class="card tint-blue" style="padding:13px; border:1.5px solid #4285F4; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill blue" style="font-size:10px;">STEP 4</span><code>Sel 15–16</code></div>
          <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#1A73E8;">Data Splitting</div>
          <div style="font-size:11.2px; color:#202124;">Bagi <code>70/20/10</code> per lokasi foto (<code>0</code> bocor).</div>
        </div>
        <div class="card tint-green" style="padding:13px; border:1.5px solid #34A853; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill green" style="font-size:10px;">STEP 5</span><code>Sel 18–19</code></div>
          <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#137333;">Data Processing</div>
          <div style="font-size:11.2px; color:#202124;">EXIF + RGB, Letterbox <code>512&times;512</code>, skala <code>[0,1]</code>, RGB Train.</div>
        </div>
        <div class="card tint-green" style="padding:13px; border:1.5px solid #34A853; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill green" style="font-size:10px;">STEP 6</span><code>Sel 21–22</code></div>
          <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#137333;">Export &amp; tf.data</div>
          <div style="font-size:11.2px; color:#202124;">Ekspor <code>dataset-final/</code> &amp; cek 1 batch.</div>
        </div>
        <div class="card" style="padding:13px; border:1.8px solid #202124; background:#202124; color:#FFF; gap:6px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill dark" style="background:#3C4043; font-size:10px;">STEP 7</span><span style="font-family:var(--font-code); font-size:10px; color:#81C995; font-weight:700;">Sel 24</span></div>
          <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#8AB4F8;">Checklist Akhir</div>
          <div style="font-size:11.2px; color:#E8EAED;">Cek 6 syarat siap &rarr; Modeling CNN!</div>
        </div>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; background:#E8F0FE; border:1px solid #C6DAFC; border-radius:11px; padding:9px 14px; font-size:11.2px;">
        <span><strong>Alur Google Colab (3 Output):</strong> <code>dataset_frozen_raw.zip</code> &rarr; <code>dataset-raw/</code> &rarr; <code>dataset-collected/</code> &rarr; <code>dataset-stages/</code> &rarr; <code>dataset-final/</code></span>
        <span class="gate-pill gate-ok" style="font-size:10px;">Augmentasi: OFF</span>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S04 · CRISP-DM FASE 1 — BUSINESS UNDERSTANDING (TUJUAN & TARGET) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="CRISP-DM Fase 1: Business Understanding" data-notes="Alokasi waktu: 3.5 menit. CRISP-DM Fase 1 Business Understanding: menetapkan tujuan tugas klasifikasi 5 karakter Frozen pada kondisi Polos vs Ramai dan definisi selesai Half-Project." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 1 &middot; BUSINESS UNDERSTANDING", 'Tujuan Proyek &amp; <span class="hl-blue">Kondisi Pengujian Nyata</span>', "RUANG LINGKUP PROYEK")}</div>
      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-blue" style="padding:18px; border:1.5px solid #4285F4; justify-content:center; gap:14px;">
          <span class="pill blue">MASALAH &amp; TUJUAN PROYEK</span>
          <div style="background:#FFF; border-radius:11px; padding:14px 16px; border:1px solid #C6DAFC; font-size:12.8px; line-height:1.58;">
            <strong>Tugas AI:</strong> <em>Multi-Class Image Classification</em> untuk mengenali <strong>5 karakter Disney Frozen</strong> (<code>Anna, Christoph, Elsa, Olaf, Sven</code>) dari foto kamera HP.
          </div>
          <div style="background:#FFF; border-radius:11px; padding:14px 16px; border:1px solid #C6DAFC; font-size:12.5px; line-height:1.58;">
            <strong>Target Half-Project:</strong> Membangun dataset bersih <code>dataset-final/</code> yang bebas duplikat, bebas foto kosong, bebas <em>Data Leakage</em>, &amp; siap masuk <code>model.fit()</code>.
          </div>
        </div>
        <div class="card" style="padding:15px; justify-content:center; gap:12px;">
          <div class="card-top-bar bar-red"></div>
          <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124; text-align:center;">Dua Kondisi Lingkungan yang Harus Dikenali Model</div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
            <div class="card tint-blue" style="padding:10px; border:1.5px solid #4285F4; text-align:center; gap:8px;">
              <img src="assets/P06/proc_polos_orig.jpg" alt="Polos" style="width:100%; height:220px; object-fit:cover; border-radius:8px;"/>
              <div><strong style="color:#1A73E8; font-size:12.5px;">Kondisi POLOS</strong><br/><span style="font-size:10.5px; color:#3C4043;">Latar dinding bersih &amp; terang</span></div>
            </div>
            <div class="card tint-red" style="padding:10px; border:1.5px solid #EA4335; text-align:center; gap:8px;">
              <img src="assets/P06/proc_ramai_orig.jpg" alt="Ramai" style="width:100%; height:220px; object-fit:cover; border-radius:8px;"/>
              <div><strong style="color:#C5221F; font-size:12.5px;">Kondisi RAMAI</strong><br/><span style="font-size:10.5px; color:#3C4043;">Banyak objek &amp; cahaya redup</span></div>
            </div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S05 · STEP 0 SETUP LINGKUNGAN & KONSTANTA (SEL 03–04) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 0: Setup Lingkungan &amp; SEED=42" data-notes="Alokasi waktu: 3.5 menit. Step 0 pada Sel 03-04: auto-install pillow-heif di Google Colab, memunculkan upload dataset_frozen_raw.zip, kunci SEED=42 dan IMG_SIZE=512, lalu siapkan folder kerja." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 1 &middot; STEP 0 SETUP COLAB", 'Pasang <span class="hl-blue"><code>pillow-heif</code></span>, Upload <code>.zip</code> &amp; Kunci <span class="hl-red"><code>SEED=42</code></span>', "SEL 03–04")}</div>
      <div style="display:grid; grid-template-columns:0.95fr 1.05fr; gap:14px; flex:1; min-height:0; margin-top:12px;">
        <div style="display:flex; flex-direction:column; gap:11px;">
          <div class="card tint-blue" style="flex:1; padding:14px 17px; border:1.5px solid #4285F4; justify-content:center; gap:5px;">
            <div style="display:flex; justify-content:space-between;"><strong style="color:#1A73E8; font-size:13.5px;">0.1 Auto-Install Colab &amp; SEED=42</strong><code>Sel 03</code></div>
            <div style="font-size:12px;">Saat jalan di Google Colab, notebook otomatis pasang <code>pillow-heif</code> lalu mengunci <code>SEED = 42</code> agar hasil selalu konsisten.</div>
          </div>
          <div class="card tint-yellow" style="flex:1; padding:14px 17px; border:1.5px solid #FBBC04; justify-content:center; gap:5px;">
            <div style="display:flex; justify-content:space-between;"><strong style="color:#B06000; font-size:13.5px;">0.2 Tetapkan Konstanta Baku</strong><code>Sel 04</code></div>
            <div style="font-size:12px;"><code>IMG_SIZE = 512</code>, <code>BATCH_SIZE = 16</code>, <code>PAD_COLOR = (215,215,215)</code>, &amp; 5 nama kelas alfabetis.</div>
          </div>
          <div class="card tint-green" style="flex:1; padding:14px 17px; border:1.5px solid #34A853; justify-content:center; gap:5px;">
            <div style="display:flex; justify-content:space-between;"><strong style="color:#137333; font-size:13.5px;">0.3 Upload <code>.zip</code> &amp; Siapkan Folder</strong><code>Sel 04</code></div>
            <div style="font-size:12px;">Jika di Colab belum ada <code>dataset_frozen_raw.zip</code>, muncul dialog <code>files.upload()</code> lalu menyiapkan folder kerja.</div>
          </div>
        </div>
        <div class="card" style="padding:18px; background:#202124; color:#E8EAED; justify-content:center; gap:12px;">
          <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#8AB4F8;">EKSEKUSI DI SEL 03 &amp; SEL 04 (SIAP COLAB)</div>
          <pre style="font-family:var(--font-code); font-size:10.4px; line-height:1.64; margin:0; color:#E8EAED;">if IN_COLAB: pip_install("pillow-heif")
SEED = 42; IMG_SIZE = 512; BATCH_SIZE = 16
CLASS_NAMES = ["anna", "christoph", "elsa", "olaf", "sven"]

if IN_COLAB and not zip_candidates:
    files.upload()  # Upload dataset_frozen_raw.zip

RAW_EXTRACTED_DIR = WORK_DIR / "dataset-raw"
COLLECTED_DIR     = WORK_DIR / "dataset-collected"
STAGES_DIR        = WORK_DIR / "dataset-stages"
DATASET_FINAL_DIR = WORK_DIR / "dataset-final"</pre>
          <div style="background:#303134; border-radius:8px; padding:9px 12px; font-family:var(--font-code); font-size:10.3px; color:#81C995;">
            Status: Google Colab siap mengekstrak &amp; memproses .zip dari awal!
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S06 · PEMBATAS CRISP-DM FASE 2: DATA UNDERSTANDING [3.0m]
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-red",
            kicker="CRISP-DM &middot; FASE 2 DARI 6",
            title="Data Understanding",
            description="Mengumpulkan foto kamera, menstandarisasi format &amp; label, mengkarantina foto rusak/kosong, serta membedah statistik visual sebelum data dibagi.",
            chips=[
                ("1", "Data Collection (Sel 06–08)", "Susun folder kelas, .HEIC→.JPG + EXIF, verify() & SHA-256"),
                ("2", "Data Annotation (Sel 10)", "Label 0..4, karantina IMG_7030, & 02_annotation_metadata.csv"),
                ("3", "EDA & Statistik (Sel 12–13)", "Jumlah kelas/kondisi/sesi & statistik piksel Polos vs Ramai"),
            ],
            footer_label=footer,
            data_title="CRISP-DM Fase 2 — Data Understanding",
            notes="Alokasi waktu: 2.5 menit. Pembatas masuk ke CRISP-DM Fase 2 Data Understanding (Step 1 sampai Step 3).",
        )
    )

    # =========================================================================
    # S07 · STEP 1.1 DATA COLLECTION — FOTO & FOLDER PER KELAS (SEL 06) [3.5m]
    # =========================================================================
    folder_cards = "".join(
        f'<div class="card" style="padding:12px; text-align:center; border-top:4px solid {col}; justify-content:center; gap:10px;">'
        f'<img src="assets/P06/thumb_{c}.jpg" alt="{lbl}" style="width:100%; height:186px; object-fit:cover; border-radius:9px;"/>'
        f'<div style="font-family:var(--font-title); font-size:14px; font-weight:700; color:#202124;">{lbl}</div>'
        f'<div style="font-family:var(--font-code); font-size:11.2px; font-weight:700; color:{col if col != "#FBBC04" else "#B06000"}; background:#F8F9FA; border-radius:6px; padding:4px;">dataset-collected/{c}/</div>'
        f'</div>'
        for c, lbl, col in zip(d["classes"], d["class_labels"], cls_colors)
    )
    slides.append(f"""
    <section class="slide" data-title="Step 1.1: Kumpulkan Foto ke Folder Kelas" data-notes="Alokasi waktu: 3.5 menit. Step 1.1: memotret figurin langsung lalu mengelompokkan seluruh foto ke 5 folder kelas masing-masing ditambah _quarantine/." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 1.1 DATA COLLECTION", 'Kumpulkan Foto &amp; Susun per <span class="hl-blue">Folder Kelas</span>', "SEL 06 · BAGIAN 1")}</div>
      <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:12px; flex:1; min-height:0; margin-top:12px;">
        {folder_cards}
      </div>
      <div class="callout" style="margin-top:12px; display:flex; justify-content:space-between; align-items:center; font-size:11.6px;">
        <span><strong>Aksi 1.1:</strong> Foto kamera HP disusun ke 5 folder kelas + <code>_quarantine/</code> &amp; <code>capture_registry.csv</code> lalu dikemas dalam <code>dataset_frozen_raw.zip</code> untuk diekstrak ke <code>dataset-raw/</code> di Colab.</span>
        <span class="pill blue" style="background:#FFF; border:1px solid #C6DAFC; font-size:10.5px; white-space:nowrap;">{n_tot + quar['count']} .HEIC Asli</span>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S08 · STEP 1.2 DATA COLLECTION — EKSTRAK .ZIP & KONVERSI EXIF (SEL 06) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 1.2: Ekstrak .zip &amp; Konversi EXIF" data-notes="Alokasi waktu: 3.5 menit. Step 1.2 pada Sel 06: mengekstrak file .HEIC dari arsip .zip menjadi .JPG berkoreksi orientasi EXIF 768x1024 agar dapat dibaca TensorFlow dengan tajam." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 1.2 DATA COLLECTION", 'Ekstrak <code>.zip</code>: <span class="hl-red"><code>.HEIC</code></span> &rarr; <span class="hl-green"><code>.JPG</code></span> &amp; Koreksi EXIF', "SEL 06–07")}</div>
      <div style="display:grid; grid-template-columns:0.95fr 1.05fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-blue" style="padding:18px; border:1.5px solid #4285F4; justify-content:center; gap:16px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue">TRANSFORMASI 1 FILE NYATA</span>
            <code>{re_ex['orig_file']}</code>
          </div>
          <div style="display:flex; gap:16px; align-items:center; justify-content:center;">
            <img src="assets/P06/proc_ramai_orig.jpg" alt="Elsa" style="height:236px; border-radius:11px; object-fit:cover; background:#FFF; border:2px solid #4285F4;"/>
            <div style="display:flex; flex-direction:column; gap:12px; flex:1;">
              <div style="background:#FCE8E6; border:1px solid #F6AEA9; border-radius:10px; padding:12px 14px;">
                <div style="font-size:10px; font-weight:700; color:#C5221F;">SEBELUM (.ZIP MENTAH)</div>
                <div style="font-family:var(--font-code); font-weight:700; font-size:14px; color:#C5221F; margin-top:3px;">.HEIC &middot; {re_ex['orig_size']}</div>
              </div>
              <div style="text-align:center; color:#1A73E8; font-weight:700; font-size:14px;">&darr; pillow_heif + EXIF</div>
              <div style="background:#E6F4EA; border:1px solid #A8DAB5; border-radius:10px; padding:12px 14px;">
                <div style="font-size:10px; font-weight:700; color:#137333;">SESUDAH (TERKOREKSI)</div>
                <div style="font-family:var(--font-code); font-weight:700; font-size:14px; color:#137333; margin-top:3px;">.JPG &middot; {re_ex['clean_size']}</div>
              </div>
            </div>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:12px;">
          <div class="card" style="flex:1; padding:15px 18px; border-left:4px solid #EA4335; justify-content:center; gap:5px;">
            <div style="font-family:var(--font-title); font-weight:700; font-size:14px; color:#C5221F;">Kenapa Tidak Memakai <code>.HEIC</code> Langsung?</div>
            <div style="font-size:12.2px; color:#3C4043;">TensorFlow/Keras tidak membaca format <code>.HEIC</code> bawaan kamera ponsel dan sering memutar foto miring akibat tag EXIF.</div>
          </div>
          <div class="card" style="flex:1; padding:15px 18px; border-left:4px solid #4285F4; justify-content:center; gap:5px;">
            <div style="font-family:var(--font-title); font-weight:700; font-size:14px; color:#1A73E8;">Aksi 1.2 di <code>Sel 06–07</code> (Mulai dari <code>.zip</code> Colab)</div>
            <div style="font-size:12px; color:#3C4043;">Unzip <code>dataset_frozen_raw.zip</code> ke <code>dataset-raw/</code>, jalankan <code>ImageOps.exif_transpose()</code> agar tegak, ubah ke <code>RGB 768&times;1024</code>, &amp; simpan ke <code>dataset-collected/</code>.</div>
          </div>
          <div class="card tint-green" style="padding:12px 16px; border:1px solid #A8DAB5; font-family:var(--font-code); font-size:11px; color:#137333;">
            Output Step 1.2: {n_tot} .JPG siap di dataset-collected/&lt;kelas&gt;/ ({d['total_size_mb']} MB)
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S09 · STEP 1.3 DATA COLLECTION — AUDIT FILE & SHA-256 (SEL 06) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 1.3: Audit Integritas &amp; SHA-256" data-notes="Alokasi waktu: 3.5 menit. Step 1.3 pada Sel 06 bagian 2: memeriksa file korup dengan Image.verify(), mengecek duplikat via SHA-256, dan menyimpan 01_collection_audit.csv." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 1.3 DATA COLLECTION", 'Audit Integritas <span class="hl-red"><code>verify()</code></span>, <span class="hl-green"><code>SHA-256</code></span> &amp; Log CSV', "SEL 08 · BAGIAN 1")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; margin-top:12px;">
        <div class="card tint-red" style="padding:16px; border:1.5px solid #EA4335; justify-content:center; gap:8px;">
          <span class="pill red">1.3A UJI FILE KORUP</span>
          <div style="font-family:var(--font-title); font-size:28px; font-weight:700; color:#137333;">{audit['corrupt']} Corrupt</div>
          <div style="font-size:11.8px; color:#202124;">Semua file diuji <code>Image.verify()</code> + <code>assert len(corrupt_files) == 0</code>.</div>
        </div>
        <div class="card tint-yellow" style="padding:16px; border:1.5px solid #FBBC04; justify-content:center; gap:8px;">
          <span class="pill yellow">1.3B CEK FOTO DUPLIKAT</span>
          <div style="font-family:var(--font-title); font-size:28px; font-weight:700; color:#137333;">{audit['duplicates']} Duplikat</div>
          <div style="font-size:11.8px; color:#202124;"><code>hitung_sha256(p)</code> memeriksa {audit['unique_hashes']}/{n_tot} kode hash <code>SHA-256</code> unik.</div>
        </div>
        <div class="card tint-blue" style="padding:16px; border:1.5px solid #4285F4; justify-content:center; gap:8px;">
          <span class="pill blue">1.3C LOG AUDIT CSV</span>
          <div style="font-family:var(--font-title); font-size:28px; font-weight:700; color:#1A73E8;">{n_tot} Valid</div>
          <div style="font-size:11.8px; color:#202124;">Simpan semua path &amp; hash ke <code>01_collection_audit.csv</code>.</div>
        </div>
      </div>
      <div class="card" style="padding:16px 18px; background:#202124; color:#E8EAED; flex:1; min-height:0; margin-top:12px; justify-content:center; gap:8px;">
        <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#81C995;">KODE PENGECEKAN DI SEL 08</div>
        <pre style="font-family:var(--font-code); font-size:11px; line-height:1.62; margin:0; color:#E8EAED;">with Image.open(p) as im: im.verify()
sha = hitung_sha256(p)
df_col.to_csv(STAGES_DIR / "01_collection_audit.csv", index=False)

assert len(corrupt_files) == 0, "Ditemukan file rusak!"
assert duplicate_count == 0,    "Ditemukan foto duplikat identik!"</pre>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S10 · STEP 1.4 DATA COLLECTION — VERIFIKASI GALERI 5 KELAS (SEL 08) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 1.4: Verifikasi Galeri 5 Kelas" data-notes="Alokasi waktu: 3.0 menit. Step 1.4 pada Sel 08: memplot sampel langsung dari dataset-collected/ untuk memastikan orientasi tegak dan label folder sudah sesuai." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 1.4 DATA COLLECTION", 'Verifikasi Visual <span class="hl-blue">Galeri 5 Kelas</span>', "SEL 08 · VISUAL CHECK")}</div>
      <div class="card" style="padding:14px; flex:1; min-height:0; margin-top:10px; display:flex; align-items:center; justify-content:center;">
        <div class="card-top-bar bar-blue"></div>
        <img src="assets/P06/ho_step1_collection.png" alt="Galeri Koleksi 5 Kelas" style="width:100%; max-height:290px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div style="display:grid; grid-template-columns:1fr 56px 1fr; gap:10px; margin-top:10px; align-items:center;">
        <div class="card tint-blue" style="display:block; padding:10px 14px; border:1px solid #C6DAFC; font-size:11.6px;">
          <strong>Input (Sel 08):</strong> Baca 1 sampel dari masing-masing folder di <code>dataset-collected/&lt;kelas&gt;/</code>.
        </div>
        <div style="text-align:center; font-family:var(--font-title); font-weight:800; font-size:20px; color:#1A73E8;">&rarr;</div>
        <div class="card tint-green" style="display:block; padding:10px 14px; border:1px solid #A8DAB5; font-size:11.6px;">
          <strong>Output:</strong> Terlihat jelas <code>{n_tot}</code> foto valid tegak (<code>768&times;1024</code>) &amp; figurin cocok dengan nama foldernya!
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S11 · STEP 2.1 DATA ANNOTATION — MAPPING 0..4 & MERGE (SEL 10) [3.5m]
    # =========================================================================
    label_cards = "".join(
        f'<div class="card tint-blue" style="padding:10px; border:1.5px solid #C6DAFC; text-align:center; gap:2px;">'
        f'<div style="font-family:var(--font-code); font-size:18px; font-weight:700; color:#1A73E8;">{idx}</div>'
        f'<div style="font-family:var(--font-title); font-weight:700; font-size:12.5px; color:#202124;">{cname}</div>'
        f'</div>'
        for idx, cname in enumerate(d["classes"])
    )
    slides.append(f"""
    <section class="slide" data-title="Step 2.1: Mapping Label 0..4 &amp; Atribut" data-notes="Alokasi waktu: 3.5 menit. Step 2.1 pada Sel 10: memetakan nama kelas ke label_id 0..4 (alfabetis baku Keras), menggabungkan keterangan latar dan lokasi pemotretan, serta memeriksa 0 nilai kosong." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 2.1 DATA ANNOTATION", 'Mapping Label <span class="hl-blue"><code>0..4</code></span> &amp; Gabung Info Latar Foto', "SEL 10 · BAGIAN 1")}</div>
      <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:10px; margin-top:10px;">
        {label_cards}
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-green" style="padding:16px; border:1.5px solid #34A853; justify-content:center; gap:10px;">
          <span class="pill green">AKSI BERURUTAN (SEL 10)</span>
          <div style="display:flex; flex-direction:column; gap:8px;">
            <div style="background:#FFF; border-radius:8px; padding:9px 13px; border:1px solid #A8DAB5; font-size:11.6px;"><strong>2.1 Merge Catatan Pemotretan:</strong> Gabung <code>capture_registry.csv</code> (catatan manual lokasi &amp; latar yang ikut di dalam <code>.zip</code>)</div>
            <div style="background:#FFF; border-radius:8px; padding:9px 13px; border:1px solid #A8DAB5; font-size:11.6px;"><strong>2.2 Mapping ID:</strong> <code>df["label_id"] = df["kelas"].map(CLS_TO_ID)</code></div>
            <div style="background:#FFF; border-radius:8px; padding:9px 13px; border:1px solid #A8DAB5; font-size:11.6px;"><strong>2.3 Tag Kondisi &amp; Lokasi:</strong> Catat <code>polos/ramai</code> &amp; <code>{n_sesi}</code> tempat foto</div>
            <div style="background:#FFF; border-radius:8px; padding:9px 13px; border:1px solid #A8DAB5; font-size:11.6px;"><strong>2.4 Assert 0 NaN:</strong> Pastikan seluruh kolom wajib terisi penuh</div>
          </div>
        </div>
        <div class="card tint-blue" style="padding:16px; border:1.5px solid #4285F4; justify-content:center; gap:12px;">
          <span class="pill blue">CONTOH RECORD HASIL ANOTASI</span>
          <div style="display:flex; gap:14px; align-items:center;">
            <img src="assets/P06/proc_ramai_orig.jpg" alt="Contoh" style="height:208px; border-radius:10px; border:2px solid #4285F4; background:#FFF;"/>
            <pre style="font-family:var(--font-code); font-size:10.8px; line-height:1.78; background:#FFF; border:1px solid #C6DAFC; border-radius:10px; padding:12px; margin:0; flex:1; color:#202124;">orig_file : {re_ex['orig_file']}
file      : {re_ex['clean_file']}
kelas     : "elsa"
label_id  : {re_ex['label_id']}
kondisi   : "{re_ex['kondisi']}"
sesi_foto : "{re_ex['sesi_foto']}"</pre>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S12 · STEP 2.2 DATA ANNOTATION — KARANTINA IMG_7030 (SEL 10) [3.5m]
    # =========================================================================
    q_img_html = (
        f'<img src="{quar["img"]}" alt="IMG_7030" style="height:268px; width:auto; border-radius:12px; border:2.5px solid #EA4335; background:#FFF;"/>'
        if quar.get("img")
        else '<div style="width:200px; height:268px; border:2px dashed #EA4335; border-radius:12px; display:flex; align-items:center; justify-content:center;">IMG_7030</div>'
    )
    slides.append(f"""
    <section class="slide" data-title="Step 2.2: Karantina Foto Kosong IMG_7030" data-notes="Alokasi waktu: 3.5 menit. Step 2.2: inspeksi visual menemukan 1 foto tembok kosong IMG_7030.HEIC tanpa karakter figurin yang harus dikarantina ke _quarantine/." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 2.2 DATA ANNOTATION", f'Audit Kualitas Label: Karantina <span class="hl-red"><code>{quar["file"]}</code></span>', "SEL 10 · QUARANTINE")}</div>
      <div style="display:grid; grid-template-columns:0.85fr 1.15fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-red" style="padding:16px; border:1.5px solid #EA4335; align-items:center; justify-content:center; gap:12px;">
          <span class="pill red">FOTO NYATA DIKARANTINA</span>
          {q_img_html}
          <div style="font-family:var(--font-code); font-size:11.5px; font-weight:700; color:#C5221F;">_quarantine/IMG_7030.jpg</div>
        </div>
        <div style="display:flex; flex-direction:column; gap:12px;">
          <div class="card" style="flex:1; padding:16px 18px; border-left:4px solid #EA4335; justify-content:center; gap:5px;">
            <div style="font-family:var(--font-title); font-weight:700; font-size:14.5px; color:#C5221F;">Temuan Saat Inspeksi Dataset</div>
            <div style="font-size:12.5px; color:#3C4043;">Dari <strong>{n_tot + quar['count']}</strong> file mentah, ditemukan <strong>{quar['count']} foto dinding kosong</strong> tanpa objek figurin karakter sama sekali.</div>
          </div>
          <div class="card" style="flex:1; padding:16px 18px; border-left:4px solid #FBBC04; justify-content:center; gap:5px;">
            <div style="font-family:var(--font-title); font-weight:700; font-size:14.5px; color:#B06000;">Mengapa Wajib Dikeluarkan?</div>
            <div style="font-size:12.5px; color:#3C4043;">Melabeli foto kosong sebagai Anna atau Elsa akan membuat model salah belajar (<em>label noise</em>).</div>
          </div>
          <div class="card tint-green" style="flex:1; padding:16px 18px; border:1.5px solid #34A853; justify-content:center; gap:5px;">
            <div style="font-family:var(--font-title); font-weight:700; font-size:14.5px; color:#137333;">Catatan di <code>Sel 10</code></div>
            <div style="font-size:12.2px; color:#202124;">Dipindah ke <code>_quarantine/</code> &amp; dicatat dalam <code>quarantined_files</code> (<code>344 &rarr; {n_tot} valid</code>).</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S13 · STEP 2.3 DATA ANNOTATION — OUTPUT 02_annotation_metadata.csv [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 2.3: Simpan 02_annotation_metadata.csv" data-notes="Alokasi waktu: 3.0 menit. Step 2.3 pada Sel 10: menyimpan tabel metadata resmi 02_annotation_metadata.csv sebanyak 343 baris bebas nilai kosong sebagai input utama EDA dan Splitting." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 2.3 DATA ANNOTATION", 'Output Resmi: <span class="hl-blue"><code>02_annotation_metadata.csv</code></span>', "SEL 10 · OUTPUT CSV")}</div>
      <div style="display:grid; grid-template-columns:1.18fr 0.82fr; gap:14px; flex:1; min-height:0; margin-top:12px;">
        <div class="card" style="padding:16px; justify-content:center; gap:12px;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue">STRUKTUR KOLOM INTI ({n_tot} BARIS)</span>
            <span class="gate-pill gate-ok">&#10003; 0 Nilai NaN</span>
          </div>
          <div style="display:grid; grid-template-columns:160px 1fr; gap:8px 12px; font-size:11.8px; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:10px; padding:13px 15px;">
            <code>collected_path</code><span>Lokasi file bersih di <code>dataset-collected/</code></span>
            <code>orig_file</code><span>Nama file asli kamera HP (<code>.HEIC</code>)</span>
            <code>kelas / label_id</code><span>Nama karakter &amp; integer baku <code>0..4</code></span>
            <code>kondisi / sub_kondisi</code><span>Latar <code>polos/ramai</code> &amp; detail cahaya</span>
            <code>sesi_foto</code><span>ID kelompok sesi pemotretan (Step 4)</span>
            <code>disk_sha256</code><span>Nilai hash <code>SHA-256</code> unik dari Step 1</span>
          </div>
        </div>
        <div class="card tint-blue" style="padding:18px; border:1.5px solid #4285F4; justify-content:center; gap:14px;">
          <span class="pill blue">ALUR DATA STEP 1 &rarr; STEP 3</span>
          <div style="background:#FFF; border-radius:9px; padding:11px 13px; border:1px solid #C6DAFC; font-family:var(--font-code); font-size:11px;">
            <strong>Input:</strong><br/>01_collection_audit.csv + capture_registry.csv
          </div>
          <div style="text-align:center; font-weight:700; color:#1A73E8; font-size:15px;">&darr; merge() + map(CLS_TO_ID)</div>
          <div style="background:#E6F4EA; border-radius:9px; padding:11px 13px; border:1px solid #A8DAB5; font-family:var(--font-code); font-size:11px; color:#137333;">
            <strong>Output (Sel 10):</strong><br/>dataset-stages/02_annotation_metadata.csv
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S14 · STEP 3.1 EDA — DISTRIBUSI KELAS, KONDISI & LOKASI FOTO (SEL 12) [3.5m]
    # =========================================================================
    cls_eda_cards = "".join(
        f'<div class="card" style="padding:8px; text-align:center; gap:4px; border-top:3px solid {col};">'
        f'<img src="assets/P06/thumb_{c}.jpg" alt="{lbl}" style="width:100%; height:102px; object-fit:cover; border-radius:7px;"/>'
        f'<div style="font-family:var(--font-title); font-weight:700; font-size:12px;">{lbl}: <span style="color:{col if col != "#FBBC04" else "#B06000"};">{by_cls[c]}</span></div>'
        f'<div style="font-family:var(--font-code); font-size:9.5px; color:#5F6368;">{by_cc[c]["polos"]}P / {by_cc[c]["ramai"]}R</div>'
        f'</div>'
        for c, lbl, col in zip(d["classes"], d["class_labels"], cls_colors)
    )
    slides.append(f"""
    <section class="slide" data-title="Step 3.1 EDA: Distribusi Kelas, Latar &amp; Lokasi" data-notes="Alokasi waktu: 3.5 menit. Step 3.1 pada Sel 12: menghitung jumlah foto tiap kelas, proporsi Polos vs Ramai, dan 13 kelompok lokasi tempat pemotretan dilakukan." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 3.1 EDA", 'Hitung Jumlah per <span class="hl-blue">Kelas</span>, <span class="hl-red">Latar</span> &amp; <span class="hl-yellow">Lokasi Foto</span>', "SEL 12")}</div>
      <div style="display:grid; grid-template-columns:1.14fr 0.86fr; gap:14px; flex:1; min-height:0; margin-top:10px; align-items:stretch;">
        <div style="display:flex; flex-direction:column; gap:12px; justify-content:center;">
          <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:8px;">
            {cls_eda_cards}
          </div>
          <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:8px;">
            <div class="card tint-blue" style="padding:12px 6px; border:1px solid #C6DAFC; text-align:center; gap:2px;"><div style="font-family:var(--font-title); font-size:23px; font-weight:700; color:#1A73E8;">{n_tot}</div><div style="font-size:10.3px;">Total Valid</div></div>
            <div class="card tint-green" style="padding:12px 6px; border:1px solid #A8DAB5; text-align:center; gap:2px;"><div style="font-family:var(--font-title); font-size:23px; font-weight:700; color:#137333;">{cond['polos']}</div><div style="font-size:10.3px;">Polos ({round(100*cond['polos']/n_tot,1)}%)</div></div>
            <div class="card tint-red" style="padding:12px 6px; border:1px solid #F6AEA9; text-align:center; gap:2px;"><div style="font-family:var(--font-title); font-size:23px; font-weight:700; color:#C5221F;">{cond['ramai']}</div><div style="font-size:10.3px;">Ramai ({round(100*cond['ramai']/n_tot,1)}%)</div></div>
            <div class="card tint-yellow" style="padding:12px 6px; border:1px solid #FDE293; text-align:center; gap:2px;"><div style="font-family:var(--font-title); font-size:23px; font-weight:700; color:#B06000;">{n_sesi}</div><div style="font-size:10.3px;">Lokasi Foto</div></div>
          </div>
          <div class="callout" style="font-size:11.3px; padding:9px 13px;">
            <strong>Aksi Sel 12:</strong> <code>pd.crosstab(kelas, kondisi)</code> &amp; cek <code>{n_sesi}</code> kelompok lokasi/cahaya pemotretan &mdash; kelas seimbang (<code>65&ndash;76</code> foto).
          </div>
        </div>
        <div class="card" style="padding:12px; justify-content:center; align-items:center;">
          <div class="card-top-bar bar-yellow"></div>
          <img src="assets/P06/ho_step2_annotation.png" alt="Matriks Kelas x Kondisi" style="width:100%; max-height:365px; object-fit:contain; margin-top:4px;"/>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S15 · STEP 3.2 EDA — STATISTIK DASAR CITRA & PENJELASANNYA (SEL 13) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 3.2 EDA: Bandingkan Polos vs Ramai" data-notes="Alokasi waktu: 3.5 menit. Step 3.2 pada Sel 13: membandingkan tingkat terang, kontras warna, dan keramaian garis latar antara foto Latar Polos dan Latar Ramai lalu menyimpan 03_eda_summary.json." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 3.2 EDA", 'Bandingkan Kondisi Foto: <span class="hl-blue">Polos</span> vs <span class="hl-red">Ramai</span>', "SEL 13 · EDA CITRA")}</div>
      <div class="callout" style="margin-top:6px; padding:7px 12px; font-size:11.3px;">
        <strong>Tujuan Slide Ini:</strong> Mengukur seberapa jauh perbedaan cahaya dan keramaian latar antara foto <strong>Polos</strong> dan <strong>Ramai</strong> agar kita tahu tantangan apa yang akan dihadapi CNN.
      </div>
      <div class="card" style="padding:8px 10px; flex:1; min-height:0; margin-top:7px; display:flex; align-items:center; justify-content:center;">
        <div class="card-top-bar bar-blue"></div>
        <img src="assets/P06/01_eda_polos_vs_ramai.png" alt="Perbandingan Polos vs Ramai" style="width:100%; max-height:252px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:7px;">
        <div class="card tint-blue" style="display:block; padding:8px 12px; border:1px solid #C6DAFC; font-size:10.9px; line-height:1.42;">
          <strong style="color:#1A73E8;">1. Tingkat Terang ({eda['polos']['brightness_mean']} vs {eda['ramai']['brightness_mean']})</strong><br/>
          Foto <strong>Polos jauh lebih terang</strong>; foto <strong>Ramai</strong> cenderung lebih redup &amp; berbayang.
        </div>
        <div class="card tint-yellow" style="display:block; padding:8px 12px; border:1px solid #FDE293; font-size:10.9px; line-height:1.42;">
          <strong style="color:#B06000;">2. Kontras Warna ({eda['polos']['contrast_mean']} vs {eda['ramai']['contrast_mean']})</strong><br/>
          Foto <strong>Ramai punya beda gelap–terang lebih tajam</strong> karena banyak benda berwarna di latar.
        </div>
        <div class="card tint-red" style="display:block; padding:8px 12px; border:1px solid #F6AEA9; font-size:10.9px; line-height:1.42;">
          <strong style="color:#C5221F;">3. Garis Latar ({eda['polos']['edge_mean']} vs {eda['ramai']['edge_mean']})</strong><br/>
          Latar <strong>Ramai {eda['edge_ratio']}&times; lebih penuh garis pengganggu</strong> di belakang figurin daripada Polos.
        </div>
      </div>
      <div class="callout green" style="margin-top:7px; padding:7px 12px; font-size:11.2px; background:#E6F4EA; border-left:4px solid #34A853; border-radius:8px;">
        <strong>Kesimpulan (Sel 13 &rarr; <code>03_eda_summary.json</code>):</strong> Foto Latar Ramai jauh lebih menantang &mdash; saat menguji model CNN nanti, skor <strong>Polos</strong> dan <strong>Ramai</strong> wajib dilihat terpisah!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S16 · STEP 3.3 EDA VISUAL — SAMPEL POLOS VS RAMAI & CANNY [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 3.3 EDA Visual: Peta Tepi Canny" data-notes="Alokasi waktu: 3.5 menit. Step 3.3 membandingkan langsung sampel foto Polos vs Ramai beserta peta tepi Canny yang menjelaskan kenapa latar Ramai lebih sulit." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 2 &middot; STEP 3.3 INSIGHT VISUAL", 'Kenapa Latar <span class="hl-red">Ramai</span> Lebih Sulit daripada <span class="hl-blue">Polos</span>?', "SEL 13 · VISUAL CHECK")}</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-blue" style="padding:15px; border:1.5px solid #4285F4; justify-content:center; gap:14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue">SAMPEL POLOS</span>
            <code style="font-size:10.5px;">Bright {proc['polos_meta']['brightness']} &middot; Edge {proc['polos_meta']['edge_density']}</code>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; text-align:center;">
            <img src="assets/P06/proc_polos_orig.jpg" alt="Elsa Polos" style="height:266px; width:auto; margin:0 auto; border-radius:9px; border:2px solid #4285F4; background:#FFF;"/>
            <img src="assets/P06/proc_polos_canny.jpg" alt="Canny Polos" style="height:266px; width:auto; margin:0 auto; border-radius:9px; border:2px solid #4285F4; background:#181E2C;"/>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:8px 11px; font-size:11.2px; border:1px solid #C6DAFC;"><strong>Temuan:</strong> Garis tepi terfokus bersih pada bentuk figurin Elsa.</div>
        </div>
        <div class="card tint-red" style="padding:15px; border:1.5px solid #EA4335; justify-content:center; gap:14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill red">SAMPEL RAMAI</span>
            <code style="font-size:10.5px;">Bright {proc['ramai_meta']['brightness']} &middot; Edge {proc['ramai_meta']['edge_density']}</code>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; text-align:center;">
            <img src="assets/P06/proc_ramai_orig.jpg" alt="Elsa Ramai" style="height:266px; width:auto; margin:0 auto; border-radius:9px; border:2px solid #EA4335; background:#FFF;"/>
            <img src="assets/P06/proc_ramai_canny.jpg" alt="Canny Ramai" style="height:266px; width:auto; margin:0 auto; border-radius:9px; border:2px solid #EA4335; background:#181E2C;"/>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:8px 11px; font-size:11.2px; border:1px solid #F6AEA9;"><strong>Keputusan Fase 3:</strong> Pisahkan foto beruntun dari tempat yang sama sebelum melatih CNN &amp; rapikan ukuran pakai <em>Letterbox</em>.</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S17 · PEMBATAS CRISP-DM FASE 3: DATA PREPARATION [2.5m]
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-green",
            kicker="CRISP-DM &middot; FASE 3 DARI 6",
            title="Data Preparation",
            description="Mengubah dataset bersih hasil Data Understanding menjadi folder dataset-final/ yang bebas Data Leakage, seragam 512×512, dan terverifikasi tf.data.",
            chips=[
                ("4", "Data Splitting (Sel 15–16)", "Bagi 70/20/10 per lokasi foto -> 0 foto mirip bocor"),
                ("5", "Data Processing (Sel 18–19)", "5 langkah berurutan (EXIF/RGB, Letterbox, [0,1], Stats, Aug OFF)"),
                ("6+", "Packaging & Cek Akhir (Sel 21–24)", "Ekspor dataset-final/, ready_to_train.json & 6 syarat siap"),
            ],
            footer_label=footer,
            data_title="CRISP-DM Fase 3 — Data Preparation",
            notes="Alokasi waktu: 2.5 menit. Pembatas masuk ke CRISP-DM Fase 3 Data Preparation (Step 4 sampai Step 7).",
        )
    )

    # =========================================================================
    # S18 · STEP 4.1 MASALAH DATA LEAKAGE: JEBAKAN RANDOM SPLIT [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 4.1: Masalah Data Leakage (Random Split)" data-notes="Alokasi waktu: 3.5 menit. Step 4.1: menjelaskan kenapa foto beruntun dari tempat dan sudut yang sama bisa membocorkan hasil evaluasi jika dibagi acak ke Train dan Test." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 4.1 DATA SPLITTING", 'Masalah yang Harus Dicegah: <span class="hl-red">Data Leakage</span>', "SEL 15 · KENAPA TIDAK BOLEH ACAK")}</div>
      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-red" style="padding:16px; border:1.5px solid #EA4335; justify-content:center; gap:12px;">
          <span class="pill red">CONTOH NYATA: 2 FOTO BERUNTUN DI TEMPAT YANG SAMA</span>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
            <div style="text-align:center; background:#FFF; border-radius:9px; padding:7px; border:1px solid #F6AEA9;">
              <img src="{same_p['img1']}" alt="Foto 1" style="width:100%; height:200px; object-fit:cover; border-radius:6px;"/>
              <div style="font-family:var(--font-code); font-size:10px; margin-top:5px;">{same_p['file1']}</div>
            </div>
            <div style="text-align:center; background:#FFF; border-radius:9px; padding:7px; border:1px solid #F6AEA9;">
              <img src="{same_p['img2']}" alt="Foto 2" style="width:100%; height:200px; object-fit:cover; border-radius:6px;"/>
              <div style="font-family:var(--font-code); font-size:10px; margin-top:5px;">{same_p['file2']}</div>
            </div>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:12px;">
          <div class="card" style="flex:1; padding:16px 18px; border-left:4px solid #EA4335; justify-content:center; gap:5px;">
            <div style="font-family:var(--font-title); font-weight:700; font-size:14.5px; color:#C5221F;">Bahaya Membagi Foto Secara Acak</div>
            <div style="font-size:12.4px; color:#3C4043;">Foto beruntun dari tempat yang sama (seperti 2 foto Elsa di rak mainan ini) sangat mirip. Jika satu masuk Train &amp; satunya masuk Test, model cuma menghafal latar yang sama!</div>
          </div>
          <div class="card tint-red" style="flex:1; padding:16px 18px; border:1.5px solid #EA4335; justify-content:center; gap:5px;">
            <div style="font-family:var(--font-title); font-weight:700; font-size:25px; color:#C5221F;">{rnd['leaked_pct']}% Lokasi Foto Bocor ({rnd['leaked_any_sessions']}/{rnd['total_sessions']})</div>
            <div style="font-size:12px; color:#202124;">Semua {rnd['total_sessions']} kelompok tempat pemotretan terpecah ke Train &amp; Test jika dibagi acak di <code>Sel 15</code>.</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S19 · STEP 4.2 SOLUSI GROUP SPLIT PER LOKASI FOTO (SEL 15) [4.0m]
    # =========================================================================
    tr_s = sp["train"]["sessions"]
    va_s = sp["val"]["sessions"]
    te_s = sp["test"]["sessions"]
    all_s = sorted(tr_s + va_s + te_s)
    _loc_labels = {
        "S01_ramai_terang": "Lok 01 · Rak Terang",
        "S02_polos_redup": "Lok 02 · Polos Redup",
        "S03_ramai_redup": "Lok 03 · Rak Redup",
        "S04_polos_terang": "Lok 04 · Polos Terang",
        "S05_polos_hangat": "Lok 05 · Dinding Warm",
        "S06_polos_terang": "Lok 06 · Polos Cerah",
        "S07_polos_redup": "Lok 07 · Lampu Samping",
        "S08_polos_meja": "Lok 08 · Atas Meja",
        "S10_polos_dinding_terang": "Lok 09 · Tembok Terang",
        "S11_polos_terang": "Lok 10 · Tembok Pagi",
        "S12_polos_redup": "Lok 11 · Tembok Redup",
        "S14_ramai_scanner": "Lok 12 · Kasir Terang",
        "S15_ramai_scanner_gelap": "Lok 13 · Kasir Redup",
    }
    svg_nodes = []
    for i, sname in enumerate(all_s):
        col = 0 if i < 7 else 1
        row = i if i < 7 else i - 7
        x = 4 if col == 0 else 124
        y = 30 + row * 31
        in_tr = sname in tr_s
        in_va = sname in va_s
        fill = "#E8F0FE" if in_tr else ("#FEF7E0" if in_va else "#E6F4EA")
        stroke = "#4285F4" if in_tr else ("#FBBC04" if in_va else "#34A853")
        ty = 72 if in_tr else (152 if in_va else 224)
        short = _loc_labels.get(sname, f"Lok {i+1:02d}")
        svg_nodes.append(f'<rect x="{x}" y="{y}" width="114" height="24" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
        svg_nodes.append(f'<text x="{x+57}" y="{y+15}" text-anchor="middle" font-family="Roboto, Arial" font-size="7.8" font-weight="700" fill="#202124">{short}</text>')
        svg_nodes.append(f'<path d="M {x+114} {y+12} C 260 {y+12}, 270 {ty}, 296 {ty}" fill="none" stroke="{stroke}" stroke-width="1.5" opacity="0.82"/>')

    slides.append(f"""
    <section class="slide" data-title="Step 4.2: Solusi Stratified Group Split" data-notes="Alokasi waktu: 4.0 menit. Step 4.2 pada Sel 15: mengunci seluruh foto dari tempat dan cahaya pemotretan yang sama agar masuk utuh ke Train, Valid, atau Test tanpa terpecah." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 4.2 DATA SPLITTING", 'Solusi: Bagi per <span class="hl-green">Kelompok Lokasi Foto</span> (70/20/10)', "SEL 15 · STRATIFIED GROUP SPLIT")}</div>
      <div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:14px; justify-content:center;">
          <div class="card-top-bar bar-green"></div>
          <svg viewBox="0 0 478 262" style="width:100%; height:100%; max-height:365px;">
            <text x="122" y="17" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#202124">{n_sesi} Kelompok Lokasi Foto</text>
            <text x="384" y="17" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#202124">3 Bagian Split Data</text>
            <rect x="296" y="32" width="176" height="76" rx="10" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
            <text x="384" y="64" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#1A73E8">TRAIN ({sp['train']['total']} · {sp['train']['pct']}%)</text>
            <text x="384" y="83" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">{len(tr_s)} lokasi &middot; Target 70% &middot; 0 bocor</text>
            <rect x="296" y="120" width="176" height="60" rx="10" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>
            <text x="384" y="146" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#B06000">VAL ({sp['val']['total']} · {sp['val']['pct']}%)</text>
            <text x="384" y="164" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">{len(va_s)} lokasi &middot; Target 20% &middot; 0 bocor</text>
            <rect x="296" y="192" width="176" height="60" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
            <text x="384" y="218" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#137333">TEST ({sp['test']['total']} · {sp['test']['pct']}%)</text>
            <text x="384" y="236" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">{len(te_s)} lokasi &middot; Target 10% &middot; 0 bocor</text>
            {"".join(svg_nodes)}
          </svg>
        </div>
        <div style="display:flex; flex-direction:column; gap:11px;">
          <div class="card tint-green" style="flex:1; padding:15px; border:1.5px solid #34A853; justify-content:center; gap:6px;">
            <span class="pill green">AKSI DI SEL 15</span>
            <div style="font-size:12px;">Semua foto yang diambil di <strong>1 tempat &amp; sudut sama</strong> dikunci agar selalu masuk utuh ke satu kelompok (Train, Valid, atau Test).</div>
          </div>
          <div class="card" style="flex:1; padding:15px; background:#202124; color:#E8EAED; justify-content:center; gap:6px;">
            <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#81C995;">CEK ANTI-LEAKAGE</div>
            <pre style="font-family:var(--font-code); font-size:10.3px; margin:0; line-height:1.55; color:#E8EAED;">assert overlap_sesi == 0
assert overlap_hash == 0</pre>
            <span class="gate-pill gate-ok" style="width:fit-content;">&#10003; 0/{n_sesi} Lokasi Terpecah</span>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S20 · STEP 4.3 KOMPOSISI TRAIN / VAL / TEST & SIMPAN 04_split_plan.csv [3.5m]
    # =========================================================================
    def _split_card(key: str, title: str, role: str, color: str, tint: str, border: str) -> str:
        s_m = sp[key]
        th = sp_th[key]
        cls_line = " &middot; ".join(f"{lbl[:2]}:{s_m['by_class'][c]}" for c, lbl in zip(d["classes"], d["class_labels"]))
        return f"""
        <div class="card {tint}" style="padding:14px; border:1.5px solid {border}; justify-content:center; gap:13px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="font-family:var(--font-title); font-size:15px; font-weight:700; color:{color};">{title}</span>
              <span style="font-family:var(--font-code); font-size:13px; font-weight:700; color:{color};">{s_m['total']} ({s_m['pct']}%)</span>
            </div>
            <div style="font-size:11px; color:#5F6368; margin-top:3px;">{role}</div>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
            <div style="text-align:center; background:#FFF; border-radius:9px; padding:6px; border:1px solid #DADCE0;">
              <img src="{th['polos_img']}" alt="Polos" style="width:100%; height:170px; object-fit:cover; border-radius:6px;"/>
              <div style="font-size:9.8px; font-family:var(--font-code); margin-top:5px; color:#1A73E8; font-weight:700;">Polos ({s_m['polos']})</div>
            </div>
            <div style="text-align:center; background:#FFF; border-radius:9px; padding:6px; border:1px solid #DADCE0;">
              <img src="{th['ramai_img']}" alt="Ramai" style="width:100%; height:170px; object-fit:cover; border-radius:6px;"/>
              <div style="font-size:9.8px; font-family:var(--font-code); margin-top:5px; color:#C5221F; font-weight:700;">Ramai ({s_m['ramai']})</div>
            </div>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:8px 10px; font-family:var(--font-code); font-size:10px; color:#202124; border:1px solid #E0E3E7; text-align:center;">
            {len(s_m['sessions'])} Lokasi &middot; {cls_line}
          </div>
        </div>
        """

    slides.append(f"""
    <section class="slide" data-title="Step 4.3: Hasil Split 70/20/10 &amp; CSV" data-notes="Alokasi waktu: 3.5 menit. Step 4.3 pada Sel 15 bagian 2: memverifikasi pembagian target 70% Train, 20% Valid, 10% Test dengan hasil Group Split Train ({sp['train']['total']}), Val ({sp['val']['total']}), Test ({sp['test']['total']}) lalu menyimpan 04_split_plan.csv." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 4.3 DATA SPLITTING", 'Hasil Split <span class="hl-blue">70% / 20% / 10%</span> &amp; <span class="hl-green"><code>04_split_plan.csv</code></span>', "SEL 15 · TARGET 70/20/10")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:12px; flex:1; min-height:0; margin-top:10px;">
        {_split_card("train", "1. TRAIN SET", "Target 70% · Dipakai melatih model CNN", "#1A73E8", "tint-blue", "#4285F4")}
        {_split_card("val", "2. VALIDATION SET", "Target 20% · Pantau overfitting tiap epoch", "#B06000", "tint-yellow", "#FBBC04")}
        {_split_card("test", "3. TEST SET", "Target 10% · Disimpan untuk evaluasi akhir", "#137333", "tint-green", "#34A853")}
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; background:#F8F9FA; border:1px solid #DADCE0; border-radius:11px; padding:9px 14px; margin-top:10px; font-size:11px;">
        <span><strong>Aturan Ketat Test Set ({sp['test']['total']} foto = {sp['test']['polos']} Polos + {sp['test']['ramai']} Ramai seimbang):</strong> Dilarang dipakai saat melatih CNN &mdash; hanya dipakai <strong>1&times;</strong> di akhir untuk menguji Polos vs Ramai terpisah.</span>
        <span class="gate-pill gate-ok" style="white-space:nowrap;">&#10003; SPLIT LOLOS</span>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S21 · STEP 4.4 GALERI GROUPING FOTO TRAIN / VALID / TEST (SEL 15) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 4.4: Galeri Grouping Foto Train / Val / Test" data-notes="Alokasi waktu: 3.5 menit. Step 4.4 pada Sel 16: menampilkan galeri grouping foto bernomor (#01 sampai #15) untuk Train ({sp['train']['total']} foto / {sp['train']['pct']}%), Valid ({sp['val']['total']} foto / {sp['val']['pct']}%), dan Test ({sp['test']['total']} foto / {sp['test']['pct']}%)." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 4.4 GALERI GROUPING SPLIT", 'Galeri Grouping: <span class="hl-blue">Train</span>, <span class="hl-yellow">Valid</span> &amp; <span class="hl-green">Test</span> (Bernomor)', "SEL 16 · GALERI SPLIT")}</div>
      <div class="card" style="padding:10px; flex:1; min-height:0; margin-top:8px; display:flex; align-items:center; justify-content:center;">
        <div class="card-top-bar bar-blue"></div>
        <img src="assets/P06/ho_step4_split_gallery.png" alt="Galeri Grouping Train Valid Test Bernomor" style="width:100%; max-height:338px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:8px;">
        <div class="card tint-blue" style="display:flex; flex-direction:row; justify-content:space-between; align-items:center; padding:8px 13px; border:1px solid #C6DAFC; font-size:11.3px;">
          <strong style="color:#1A73E8;">#1 Train (#01&ndash;#05)</strong>
          <span style="font-family:var(--font-code); font-weight:700; color:#1A73E8;">{sp['train']['total']} foto ({sp['train']['pct']}%)</span>
        </div>
        <div class="card tint-yellow" style="display:flex; flex-direction:row; justify-content:space-between; align-items:center; padding:8px 13px; border:1px solid #FDE293; font-size:11.3px;">
          <strong style="color:#B06000;">#2 Valid (#06&ndash;#10)</strong>
          <span style="font-family:var(--font-code); font-weight:700; color:#B06000;">{sp['val']['total']} foto ({sp['val']['pct']}%)</span>
        </div>
        <div class="card tint-green" style="display:flex; flex-direction:row; justify-content:space-between; align-items:center; padding:8px 13px; border:1px solid #A8DAB5; font-size:11.3px;">
          <strong style="color:#137333;">#3 Test (#11&ndash;#15)</strong>
          <span style="font-family:var(--font-code); font-weight:700; color:#137333;">{sp['test']['total']} foto ({sp['test']['pct']}%)</span>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S22 · STEP 5.0 PETA ALUR DATA PROCESSING (5 LANGKAH SATU PER SATU) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5.0: Peta 5 Langkah Data Processing" data-notes="Alokasi waktu: 3.5 menit. Step 5.0: pengantar 5 operasi Data Processing yang dijalankan berurutan agar foto mentah menjadi tensor bersih siap input CNN." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 5.0 DATA PROCESSING", '5 Langkah <span class="hl-blue">Data Processing</span> (Satu per Satu)', "ALUR INPUT &rarr; OUTPUT")}</div>
      <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:10px; flex:1; align-content:center; margin-top:10px;">
        <div class="card tint-red" style="padding:14px 12px; border:1.5px solid #EA4335; justify-content:space-between; gap:8px;">
          <span class="pill red" style="font-size:9.5px;">5.1 ORIENTASI &amp; RGB</span>
          <div style="font-family:var(--font-title); font-weight:700; font-size:13.5px; color:#C5221F;">Tegak 3-Channel</div>
          <div style="font-size:11px; color:#3C4043;">Putar sesuai EXIF &amp; pastikan format <code>RGB (3 channel)</code>.</div>
          <div style="background:#FFF; border-radius:7px; padding:6px 8px; font-family:var(--font-code); font-size:9.8px; color:#202124;">&rarr; (1024, 768, 3)</div>
        </div>
        <div class="card tint-blue" style="padding:14px 12px; border:1.5px solid #4285F4; justify-content:space-between; gap:8px;">
          <span class="pill blue" style="font-size:9.5px;">5.2 LETTERBOX</span>
          <div style="font-family:var(--font-title); font-weight:700; font-size:13.5px; color:#1A73E8;">Ukuran 512&times;512</div>
          <div style="font-size:11px; color:#3C4043;">Kecilkan proporsional + padding abu-abu agar tidak gepeng.</div>
          <div style="background:#FFF; border-radius:7px; padding:6px 8px; font-family:var(--font-code); font-size:9.8px; color:#202124;">&rarr; (512, 512, 3)</div>
        </div>
        <div class="card tint-green" style="padding:14px 12px; border:1.5px solid #34A853; justify-content:space-between; gap:8px;">
          <span class="pill green" style="font-size:9.5px;">5.3 NORMALISASI</span>
          <div style="font-family:var(--font-title); font-weight:700; font-size:13.5px; color:#137333;">Skala [0.0, 1.0]</div>
          <div style="font-size:11px; color:#3C4043;">Bagi setiap piksel dengan <code>255.0</code> agar stabil dilatih CNN.</div>
          <div style="background:#FFF; border-radius:7px; padding:6px 8px; font-family:var(--font-code); font-size:9.8px; color:#202124;">&rarr; float32 [0, 1]</div>
        </div>
        <div class="card tint-yellow" style="padding:14px 12px; border:1.5px solid #FBBC04; justify-content:space-between; gap:8px;">
          <span class="pill yellow" style="font-size:9.5px;">5.4 STATS TRAIN</span>
          <div style="font-family:var(--font-title); font-weight:700; font-size:13.5px; color:#B06000;">Mean &amp; Std RGB</div>
          <div style="font-size:11px; color:#3C4043;">Hitung rata-rata RGB hanya dari <code>Train ({sp['train']['total']})</code>.</div>
          <div style="background:#FFF; border-radius:7px; padding:6px 8px; font-family:var(--font-code); font-size:9.8px; color:#202124;">&rarr; 05_stats.json</div>
        </div>
        <div class="card surface" style="padding:14px 12px; border:1.5px solid #5F6368; justify-content:space-between; gap:8px;">
          <span class="pill dark" style="font-size:9.5px;">5.5 AUGMENTASI</span>
          <div style="font-family:var(--font-title); font-weight:700; font-size:13.5px; color:#202124;">Status: OFF</div>
          <div style="font-size:11px; color:#3C4043;">Tidak mengubah atau menambah foto di <code>dataset-final/</code>.</div>
          <div style="background:#FFF; border-radius:7px; padding:6px 8px; font-family:var(--font-code); font-size:9.8px; color:#202124;">&rarr; enabled: false</div>
        </div>
      </div>
      <div class="callout green" style="font-size:12px;">
        <strong>Prinsip Penting:</strong> Setiap operasi kita bedah satu per satu beserta contoh nyata <strong>Input &rarr; Proses &rarr; Output</strong> di slide berikutnya.
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S23 · STEP 5.1 PROCESSING 1 — KOREKSI ORIENTASI EXIF & RGB 3-CHANNEL [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5.1: Processing 1 — Orientasi EXIF &amp; RGB" data-notes="Alokasi waktu: 3.5 menit. Step 5.1 pada Sel 17: operasi processing pertama memastikan foto berdiri tegak sesuai tag EXIF dan selalu memiliki 3 channel warna RGB sebelum diubah ukurannya." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 5.1 DATA PROCESSING (1/5)", 'Processing 1: <span class="hl-red">Orientasi EXIF</span> &amp; <span class="hl-blue">RGB 3-Channel</span>', "SEL 18 · EXIF + RGB")}</div>
      <div class="card" style="padding:12px; flex:1; min-height:0; margin-top:10px; display:flex; align-items:center; justify-content:center;">
        <div class="card-top-bar bar-blue"></div>
        <img src="assets/P06/proc_exif_rgb_io.png" alt="EXIF Transpose dan Pemisahan Channel RGB" style="width:100%; max-height:262px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div style="display:grid; grid-template-columns:1fr 52px 1fr 52px 1fr; gap:8px; margin-top:10px; align-items:center;">
        <div class="card tint-red" style="display:block; padding:10px 12px; border:1px solid #F6AEA9; font-size:11.2px;">
          <strong>Input Foto Kamera:</strong><br/>Bisa miring karena tag EXIF atau berformat <code>RGBA</code> (4 channel) / abu-abu (1 channel).
        </div>
        <div style="text-align:center; font-family:var(--font-title); font-weight:800; font-size:18px; color:#1A73E8;">&rarr;</div>
        <div class="card tint-yellow" style="display:block; padding:10px 12px; border:1px solid #FDE293; font-size:11px;">
          <strong>Proses (Sel 18):</strong><br/><code>ImageOps.exif_transpose(im)</code><br/><code>.convert("RGB")</code>
        </div>
        <div style="text-align:center; font-family:var(--font-title); font-weight:800; font-size:18px; color:#137333;">&rarr;</div>
        <div class="card tint-green" style="display:block; padding:10px 12px; border:1px solid #A8DAB5; font-size:11.2px;">
          <strong>Output Siap Resize:</strong><br/>Figurin tegak dengan tepat <code>3 channel (R, G, B)</code> ukuran <code>768&times;1024 px</code> (bentuk tensor <code>(1024, 768, 3)</code>).
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S24 · STEP 5.2 PROCESSING 2 — LETTERBOX 512x512 VS STRETCH [4.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5.2: Processing 2 — Letterbox 512x512 vs Stretch" data-notes="Alokasi waktu: 4.0 menit. Step 5.2 pada Sel 17: operasi processing kedua menyeragamkan ukuran gambar ke 512x512 menggunakan letterbox_512() tanpa merusak proporsi figurin." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 5.2 DATA PROCESSING (2/5)", 'Processing 2: <span class="hl-green"><code>letterbox_512()</code></span> vs Stretch', "SEL 18 · RESIZE + PAD")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:12px; align-items:center; justify-content:center; gap:9px; text-align:center;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">INPUT · ASLI ({proc['polos']['orig_size'].replace('x', '&times;')} · 3:4)</span>
          <img src="assets/P06/proc_polos_orig.jpg" alt="Asli" style="height:208px; object-fit:contain; border-radius:10px; border:1.5px solid #DADCE0;"/>
          <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:8px; padding:6px 10px; font-size:11px; color:#3C4043;">Tinggi &gt; lebar &mdash; belum persegi untuk input CNN.</div>
        </div>
        <div class="card tint-red" style="padding:12px; align-items:center; justify-content:center; gap:9px; text-align:center; border:1.5px solid #EA4335;">
          <span class="pill red">CARA SALAH · STRETCH 512&times;512 &#10005;</span>
          <img src="assets/P06/proc_polos_stretch.jpg" alt="Stretch" style="height:208px; width:208px; object-fit:cover; border-radius:10px; border:2px solid #EA4335;"/>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:8px; padding:6px 10px; font-size:11px; color:#C5221F;"><code>resize((512,512))</code> &mdash; figurin tampak gepeng/melebar!</div>
        </div>
        <div class="card tint-green" style="padding:12px; align-items:center; justify-content:center; gap:9px; text-align:center; border:1.8px solid #34A853;">
          <span class="pill green">OUTPUT BENAR · LETTERBOX 512&times;512 &#10003;</span>
          <div style="display:flex; gap:8px; align-items:center; justify-content:center;">
            <img src="assets/P06/proc_polos_letterbox.jpg" alt="Letterbox Polos" style="height:208px; width:208px; object-fit:cover; border-radius:10px; border:2px solid #34A853;"/>
            <img src="assets/P06/proc_ramai_letterbox.jpg" alt="Letterbox Ramai" style="height:110px; width:110px; object-fit:cover; border-radius:8px; border:1.5px solid #34A853;"/>
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:8px; padding:6px 10px; font-size:10.8px; color:#137333;">Skala ke <code>384&times;512</code> + pad abu-abu <code>(215,215,215)</code> kiri-kanan <code>64+64px</code> &rarr; <strong><code>512&times;512&times;3</code></strong> utuh!</div>
        </div>
      </div>
      <div style="background:#202124; color:#E8EAED; border-radius:10px; padding:8px 14px; margin-top:8px; font-family:var(--font-code); font-size:10.4px; display:flex; justify-content:space-between; align-items:center;">
        <span>ImageOps.pad(rgb, (512, 512), color=(215, 215, 215), method=Image.Resampling.LANCZOS)</span>
        <span style="color:#81C995; font-weight:700;">Polos &amp; Ramai sama rapi</span>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S25 · STEP 5.3 PROCESSING 3 — NORMALISASI PIKSEL [0.0, 1.0] [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5.3: Processing 3 — Kecilkan Angka Warna (0–255 → 0.0–1.0)" data-notes="Alokasi waktu: 3.5 menit. Step 5.3: menjelaskan kenapa angka warna piksel 0 sampai 255 dibagi 255 menjadi rentang 0.0 sampai 1.0 tanpa mengubah tampilan gambar, agar CNN mudah dan stabil belajar." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 5.3 DATA PROCESSING (3/5)", 'Processing 3: Kecilkan Angka Warna <span class="hl-green">(0&ndash;255 &rarr; 0.0&ndash;1.0)</span>', "RESCALING(1./255)")}</div>
      <div class="card" style="padding:12px; flex:1; min-height:0; margin-top:10px; display:flex; align-items:center; justify-content:center;">
        <div class="card-top-bar bar-green"></div>
        <img src="assets/P06/proc_pixel_norm_io.png" alt="Visual Normalisasi Nilai Piksel Gaun Elsa" style="width:100%; max-height:262px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:10px; margin-top:10px;">
        <div class="card tint-red" style="display:block; padding:10px 13px; border:1px solid #F6AEA9; font-size:11.4px; line-height:1.45;">
          <strong style="color:#C5221F;">1. Kenapa Perlu Dikecilkan?</strong><br/>Setiap titik warna disimpan sebagai angka <code>0&ndash;255</code>. Angka terlalu besar membuat model CNN lambat belajar.
        </div>
        <div class="card tint-blue" style="display:block; padding:10px 13px; border:1px solid #C6DAFC; font-size:11.4px; line-height:1.45;">
          <strong style="color:#1A73E8;">2. Apa yang Dilakukan Kode?</strong><br/>Semua piksel dibagi <code>255</code> lewat <code>Rescaling(1./255)</code>. Contoh titik biru <code>{proc['patch_uint8'][1][1]}</code> &rarr; <code>{proc['patch_01'][1][1]:.2f}</code>.
        </div>
        <div class="card tint-green" style="display:block; padding:10px 13px; border:1px solid #A8DAB5; font-size:11.4px; line-height:1.45;">
          <strong style="color:#137333;">3. Hasilnya Apa?</strong><br/>Tampilan foto tetap sama persis, hanya angkanya menjadi seragam di <code>0.0&ndash;1.0</code> agar CNN stabil saat dilatih.
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S26 · STEP 5.4 PROCESSING 4 — STATISTIK RGB HANYA DARI TRAIN SET [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5.4: Processing 4 — Statistik RGB Train-Only" data-notes="Alokasi waktu: 3.5 menit. Step 5.4 pada Sel 17: operasi processing keempat menghitung rata-rata dan standar deviasi RGB hanya dari {sp['train']['total']} foto Train ke 05_processing_stats.json." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 5.4 DATA PROCESSING (4/5)", 'Processing 4: Statistik RGB <span class="hl-blue">Hanya dari Train Set</span>', "SEL 19 · 05_processing_stats.json")}</div>
      <div class="callout" style="margin-top:8px; padding:7px 12px; font-size:11.2px;">
        <strong>Tujuan Slide Ini:</strong> Mencatat profil terang-gelap warna merah, hijau, &amp; biru (<em>RGB Mean &amp; Std</em>) milik data latih sebagai acuan laporan/paper &amp; cek konsistensi data baru &mdash; tanpa mengintip data Validasi maupun Uji.
      </div>
      <div style="display:grid; grid-template-columns:1fr 52px 1fr; gap:12px; flex:1; min-height:0; margin-top:8px; align-items:stretch;">
        <div class="card tint-yellow" style="padding:16px; border:1.5px solid #FBBC04; justify-content:center; gap:12px;">
          <span class="pill yellow">INPUT · HANYA TRAIN SET (n={sp['train']['total']})</span>
          <div style="background:#FFF; border-radius:10px; padding:14px; border:1px solid #FDE293; font-size:12.2px; line-height:1.55;">
            Hanya <strong>{sp['train']['total']} foto Train</strong> (<code>Letterbox 512&times;512</code> skala <code>[0.0, 1.0]</code>) yang dihitung nilai rata-rata dan sebarannya.
          </div>
          <div style="background:#FCE8E6; border-radius:9px; padding:11px 13px; border:1px solid #F6AEA9; font-size:11.6px; color:#C5221F;">
            <strong>Anti-Leakage:</strong> Data <code>Val ({sp['val']['total']})</code> &amp; <code>Test ({sp['test']['total']})</code> <strong>tidak boleh</strong> ikut dihitung!
          </div>
        </div>
        <div style="text-align:center; font-family:var(--font-title); font-weight:800; font-size:22px; color:#1A73E8; align-self:center;">&rarr;</div>
        <div class="card tint-green" style="padding:16px; border:1.5px solid #34A853; justify-content:center; gap:12px;">
          <span class="pill green">OUTPUT · 05_processing_stats.json</span>
          <div style="background:#FFF; border-radius:10px; padding:14px 16px; font-family:var(--font-code); font-size:11.8px; line-height:1.8; border:1px solid #A8DAB5;">
            <div style="color:#1A73E8; font-weight:700;">train_only_rgb_mean = {proc['train_mean']}</div>
            <div style="color:#137333; font-weight:700;">train_only_rgb_std  = {proc['train_std']}</div>
          </div>
          <div style="background:#FFF; border-radius:9px; padding:11px 13px; border:1px solid #A8DAB5; font-size:11.6px; color:#202124;">
            <strong>Untuk Apa?</strong> Bukti profil warna data latih untuk paper (<em>rata-rata kecerahan ~58%</em>) &amp; patokan standar bila nanti memakai normalisasi lanjutan.
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S26 · STEP 5.5 PROCESSING 5 — KEBIJAKAN DATA AUGMENTATION OFF [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5.5: Processing 5 — Data Augmentation OFF" data-notes="Alokasi waktu: 3.5 menit. Step 5.5: menjelaskan kebijakan bahwa Data Augmentation dinonaktifkan pada P06 Half-Project agar dataset-final/ bersih tanpa manipulasi buatan." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 5.5 DATA PROCESSING (5/5)", 'Processing 5: Kebijakan <span class="hl-blue">Data Augmentation OFF</span>', "TANPA AUGMENTASI DI P06")}</div>
      <div style="display:grid; grid-template-columns:1fr 56px 1fr; gap:12px; flex:1; min-height:0; margin-top:12px; align-items:center;">
        <div class="card tint-blue" style="padding:18px; border:1.5px solid #4285F4; justify-content:center; align-items:center; gap:12px; height:100%; text-align:center;">
          <span class="pill blue">INPUT · 1 FOTO LETTERBOX 512&times;512</span>
          <img src="assets/P06/proc_polos_letterbox.jpg" alt="Elsa Letterbox Utuh" style="height:210px; width:210px; object-fit:cover; border-radius:10px; border:2px solid #4285F4;"/>
          <div style="font-size:11.6px; color:#3C4043;">Foto hasil <code>letterbox_512()</code> dari <code>Train Set</code>.</div>
        </div>
        <div style="display:flex; flex-direction:column; align-items:center; gap:4px;">
          <div style="font-family:var(--font-title); font-weight:800; font-size:22px; color:#202124;">&rarr;</div>
          <span class="pill dark" style="font-size:9px;">OFF</span>
        </div>
        <div class="card tint-green" style="padding:18px; border:1.5px solid #34A853; justify-content:center; gap:11px; height:100%;">
          <span class="pill green">OUTPUT · TETAP 1 FOTO ASLI (1:1)</span>
          <div style="background:#FFF; border-radius:9px; padding:12px 14px; border:1px solid #A8DAB5; font-size:12px; line-height:1.52;">
            <strong>Kenapa Dinonaktifkan?</strong> Agar <code>dataset-final/</code> murni berisi foto nyata hasil Letterbox (<code>{sp['train']['total']}/{sp['val']['total']}/{sp['test']['total']}</code>) tanpa duplikasi hasil flip/rotate.
          </div>
          <div style="background:#FEF7E0; border-radius:9px; padding:11px 14px; border:1px solid #FDE293; font-size:11.6px; color:#202124;">
            <strong>Aturan Jika Nanti Dipakai:</strong> Augmentasi hanya boleh dijalankan <em>saat training</em> di <code>Train Set</code>, <code>0%</code> pada <code>Val/Test</code>.
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S27 · STEP 5.6 RINGKASAN TRANSFORMASI 1 FOTO (INPUT -> OUTPUT CNN) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5.6: Ringkasan Transformasi 1 Foto ke CNN" data-notes="Alokasi waktu: 3.5 menit. Step 5.6: merangkum perjalanan 1 contoh foto nyata melewati seluruh langkah Data Processing hingga siap menjadi input CNN." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 5.6 RINGKASAN PROCESSING", 'Jejak Lengkap <span class="hl-blue">1 Foto</span>: Mentah &rarr; <span class="hl-green">Siap Input CNN</span>', "CONTOH NYATA END-TO-END")}</div>
      <div style="display:grid; grid-template-columns:1fr 34px 1fr 34px 1fr 34px 1fr; gap:6px; flex:1; align-items:center; margin-top:10px;">
        <div class="card tint-red" style="padding:14px 12px; border:1.5px solid #EA4335; justify-content:space-between; height:290px;">
          <span class="pill red" style="font-size:9.2px;">TAHAP AWAL</span>
          <img src="assets/P06/proc_ramai_orig.jpg" alt="Foto Awal" style="height:132px; width:auto; margin:0 auto; border-radius:8px; object-fit:cover; border:1.5px solid #EA4335;"/>
          <div style="background:#FFF; border-radius:8px; padding:8px; font-family:var(--font-code); font-size:9.6px; line-height:1.45;">
            File: <code>{re_ex['orig_file']}</code><br/>Format: <code>.HEIC</code> (~1.5 MB)
          </div>
        </div>
        <div style="text-align:center; font-weight:800; font-size:20px; color:#1A73E8;">&rarr;</div>
        <div class="card tint-blue" style="padding:14px 12px; border:1.5px solid #4285F4; justify-content:space-between; height:290px;">
          <span class="pill blue" style="font-size:9.2px;">+ EXIF &amp; RGB</span>
          <img src="assets/P06/proc_ramai_orig.jpg" alt="Foto Tegak RGB" style="height:132px; width:auto; margin:0 auto; border-radius:8px; object-fit:cover; border:1.5px solid #4285F4;"/>
          <div style="background:#FFF; border-radius:8px; padding:8px; font-family:var(--font-code); font-size:9.6px; line-height:1.45;">
            Tegak <code>.JPG RGB</code><br/>Shape: <code>(1024, 768, 3)</code>
          </div>
        </div>
        <div style="text-align:center; font-weight:800; font-size:20px; color:#1A73E8;">&rarr;</div>
        <div class="card tint-yellow" style="padding:14px 12px; border:1.5px solid #FBBC04; justify-content:space-between; height:290px;">
          <span class="pill yellow" style="font-size:9.2px;">+ LETTERBOX 512</span>
          <img src="assets/P06/proc_ramai_letterbox.jpg" alt="Foto Letterbox" style="height:132px; width:132px; margin:0 auto; border-radius:8px; object-fit:cover; border:2px solid #FBBC04;"/>
          <div style="background:#FFF; border-radius:8px; padding:8px; font-family:var(--font-code); font-size:9.6px; line-height:1.45;">
            Shape: <code>(512, 512, 3)</code><br/>Tipe: <code>uint8 [0..255]</code>
          </div>
        </div>
        <div style="text-align:center; font-weight:800; font-size:20px; color:#137333;">&rarr;</div>
        <div class="card tint-green" style="padding:14px 12px; border:2px solid #34A853; justify-content:space-between; height:290px;">
          <span class="pill green" style="font-size:9.2px;">SIAP INPUT CNN &#10003;</span>
          <div style="background:#202124; color:#81C995; border-radius:9px; padding:14px 10px; font-family:var(--font-code); font-size:10px; line-height:1.58; text-align:center;">
            Tensor X:<br/><strong>(512, 512, 3)</strong><br/>float32 [0.0, 1.0]<br/><br/>Label y:<br/><strong>{re_ex['label_id']} ("elsa")</strong>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:8px; font-family:var(--font-code); font-size:9.6px; line-height:1.45;">
            Siap digabung jadi batch <code>(16, 512, 512, 3)</code>!
          </div>
        </div>
      </div>
      <div class="callout" style="font-size:11.8px;">
        <strong>Hasil:</strong> Seluruh <code>{n_tot}</code> foto melewati alur identik ini sehingga <code>dataset-final/</code> siap langsung dilatih dengan CNN.
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S28 · STEP 6.1 EKSPOR FISIK DATASET-FINAL/ (SEL 19) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.1: Ekspor Fisik dataset-final/" data-notes="Alokasi waktu: 3.5 menit. Step 6.1 pada Sel 19: mengekspor 343 foto Letterbox 512x512 ke folder fisik dataset-final/train, val, dan test beserta metadata_clean.csv dan split_log.csv." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 6.1 PACKAGING", f'Ekspor Fisik <span class="hl-green"><code>dataset-final/</code></span> ({df_mb} MB)', "SEL 21")}</div>
      <div style="display:grid; grid-template-columns:1.1fr 0.9fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card" style="padding:18px 20px; background:#202124; color:#E8EAED; justify-content:center; gap:12px;">
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#8AB4F8;">POHON FOLDER HASIL EKSEKUSI (SEL 21)</div>
          <pre style="font-family:var(--font-code); font-size:11.2px; line-height:1.72; margin:0; color:#E8EAED;">{mat_rel}/
├── dataset-collected/       (Step 1: {n_tot} JPG + _quarantine/)
├── dataset-stages/          (Log Step 1–5: csv &amp; json)
└── dataset-final/           (Step 6: {df_mb} MB · 512×512)
    ├── train/ ({sp['train']['total']}) · anna({sp['train']['by_class']['anna']}) ch({sp['train']['by_class']['christoph']}) el({sp['train']['by_class']['elsa']}) ol({sp['train']['by_class']['olaf']}) sv({sp['train']['by_class']['sven']})
    ├── val/   ({sp['val']['total']} foto · 5 kelas)
    ├── test/  ({sp['test']['total']} foto · 5 kelas)
    ├── metadata_clean.csv   ({n_tot} baris)
    ├── split_log.csv        (log split + SHA-256)
    └── ready_to_train.json  (manifest resmi)</pre>
        </div>
        <div style="display:flex; flex-direction:column; gap:12px;">
          <div class="card tint-green" style="flex:1; padding:16px; border:1.5px solid #34A853; justify-content:center; gap:6px;">
            <span class="pill green">AKSI SEL 21</span>
            <div style="font-size:12.2px;">Rebuild folder bersih, jalankan <code>letterbox_512()</code> ke tiap foto di <code>train|val|test/&lt;kelas&gt;/</code>, lalu tulis <code>metadata_clean.csv</code> &amp; <code>split_log.csv</code>.</div>
          </div>
          <div class="card tint-blue" style="flex:1; padding:16px; border:1.5px solid #4285F4; justify-content:center; gap:6px;">
            <span class="pill blue">UKURAN RINGKAS ({df_mb} MB)</span>
            <div style="font-size:12.2px;">Ukuran arsip <strong>{df_mb} MB</strong> (turun ~99% dari 507 MB <code>.zip</code> mentah) &mdash; sangat cepat diunggah ke Google Colab / Drive!</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S29 · STEP 6.2 RINGKASAN OUTPUT READY_TO_TRAIN.JSON (SEL 20) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.2: Ringkasan ready_to_train.json" data-notes="Alokasi waktu: 3.5 menit. Step 6.2 pada Sel 20: menyimpan ready_to_train.json yang mencatat metodologi CRISP-DM, seed, pembagian split, audit 0 leakage, dan status ready_to_train true." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 6.2 RINGKASAN OUTPUT", 'File Ringkasan <span class="hl-green"><code>ready_to_train.json</code></span>', "SEL 22 · JSON")}</div>
      <div style="display:grid; grid-template-columns:1.15fr 0.85fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-green" style="padding:18px; border:1.8px solid #34A853; justify-content:center; gap:12px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill green">ISI DATASET-FINAL/ready_to_train.json</span>
            <span class="gate-pill gate-ok">ready_to_train: true</span>
          </div>
          <pre style="background:#FFF; border:1px solid #A8DAB5; border-radius:10px; padding:14px 16px; font-family:var(--font-code); font-size:10.6px; line-height:1.6; color:#202124; margin:0; white-space:pre-wrap; word-break:break-word;">{{
  "methodology": "CRISP-DM (Cross-Industry Standard Process for Data Mining)",
  "seed": {man['seed']}, "img_size": {man['img_size']}, "batch_size": {man['batch_size']},
  "total_images": {n_tot}, "dataset_final_size_mb": {df_mb},
  "splits": {{"train": {sp['train']['total']}, "val": {sp['val']['total']}, "test": {sp['test']['total']}}},
  "leakage_audit": {{"overlap_sesi": 0, "overlap_hash": 0}},
  "processing": {{"resize": "letterbox_pad", "range": [0.0, 1.0]}},
  "augmentation": {{"enabled": false}},
  "tf_data_batch_verified": {{"images_shape": {bv['images_shape']}}}
}}</pre>
        </div>
        <div style="display:flex; flex-direction:column; gap:11px;">
          <div class="card" style="flex:1; padding:15px; border-left:4px solid #4285F4; justify-content:center; gap:4px;">
            <strong style="color:#1A73E8; font-size:13.5px;">Dipakai Langsung di Modeling (Fase 4)</strong>
            <div style="font-size:12px; color:#3C4043;">Notebook modeling cukup membaca file JSON ini untuk memakai <code>seed=42</code>, <code>img_size=512</code>, &amp; daftar kelas yang sama.</div>
          </div>
          <div class="card" style="flex:1; padding:15px; border-left:4px solid #34A853; justify-content:center; gap:4px;">
            <strong style="color:#137333; font-size:13.5px;">Dokumentasi Lengkap untuk Paper</strong>
            <div style="font-size:12px; color:#3C4043;">Seluruh angka metodologi CRISP-DM, jumlah split, karantina, &amp; bukti <code>0 leakage</code> terdokumentasi rapi di 1 file.</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S31 · STEP 6.3 PEMBENTUKAN BATCH TENSOR TF.DATA (SEL 20) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.3: Membentuk Batch Tensor tf.data" data-notes="Alokasi waktu: 3.5 menit. Step 6.3 pada Sel 20: menjelaskan contoh Input folder JPG 512x512 dan Output tensor batch (16, 512, 512, 3) float32 serta label (16,) yang dihasilkan pipeline tf.data." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 6.3 VERIFIKASI PIPELINE", 'Membentuk Batch Tensor via <span class="hl-blue"><code>tf.data</code></span> (Input &rarr; Output)', "SEL 22 · TF.DATA")}</div>
      <div style="display:grid; grid-template-columns:1fr 48px 1.15fr 48px 1fr; gap:10px; flex:1; align-items:center; margin-top:10px;">
        <div class="card tint-blue" style="padding:18px; border:1.5px solid #4285F4; justify-content:center; gap:10px; height:290px;">
          <span class="pill blue">INPUT · FOLDER DISK</span>
          <div style="background:#FFF; border-radius:9px; padding:12px; border:1px solid #C6DAFC; font-family:var(--font-code); font-size:10.5px; line-height:1.6;">
            dataset-final/train/<br/>
            &nbsp;&nbsp;├── anna/ ({sp['train']['by_class']['anna']} .jpg)<br/>
            &nbsp;&nbsp;├── christoph/ ({sp['train']['by_class']['christoph']})<br/>
            &nbsp;&nbsp;├── elsa/ ({sp['train']['by_class']['elsa']})<br/>
            &nbsp;&nbsp;├── olaf/ ({sp['train']['by_class']['olaf']})<br/>
            &nbsp;&nbsp;└── sven/ ({sp['train']['by_class']['sven']})
          </div>
          <div style="font-size:11.5px; color:#3C4043;">Gambar <code>512&times;512 uint8 [0..255]</code> tersusun per folder kelas.</div>
        </div>
        <div style="text-align:center; font-weight:800; font-size:20px; color:#1A73E8;">&rarr;</div>
        <div class="card" style="padding:18px; background:#202124; color:#E8EAED; justify-content:center; gap:10px; height:290px;">
          <span class="pill green" style="width:fit-content;">PROSES PIPELINE TF.DATA</span>
          <pre style="font-family:var(--font-code); font-size:10px; line-height:1.62; margin:0; color:#E8EAED;">ds = image_dataset_from_directory(
  "dataset-final/train",
  class_names=CLASS_NAMES,
  image_size=(512, 512),
  batch_size=16, seed=42
).map(lambda x, y: (rescale(x), y))
 .cache().prefetch(AUTOTUNE)</pre>
        </div>
        <div style="text-align:center; font-weight:800; font-size:20px; color:#137333;">&rarr;</div>
        <div class="card tint-green" style="padding:18px; border:2px solid #34A853; justify-content:center; gap:10px; height:290px;">
          <span class="pill green">OUTPUT · 1 BATCH CNN</span>
          <div style="background:#FFF; border-radius:9px; padding:12px; border:1px solid #A8DAB5; font-family:var(--font-code); font-size:10.8px; line-height:1.68; color:#137333;">
            <strong>images (X):</strong><br/>
            shape = {bv['images_shape']}<br/>
            dtype = float32<br/>
            range = [0.0, 1.0]<br/><br/>
            <strong>labels (y):</strong><br/>
            shape = (16,) int32 [0..4]
          </div>
        </div>
      </div>
      <div class="callout green" style="font-size:12px;">
        <strong>Fungsi <code>.cache().prefetch()</code>:</strong> Menyimpan gambar di memori setelah dibaca pertama kali agar proses training CNN cepat dan lancar.
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S31 · STEP 6.4 BUKTI VISUAL 1 BATCH NYATA & ASSERT (SEL 20) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.4: Bukti Visual 1 Batch Nyata" data-notes="Alokasi waktu: 3.5 menit. Step 6.4 pada Sel 20 bagian 2: memplot langsung 1 batch nyata (16 foto Letterbox 512x512) lengkap dengan label 0..4 dan memastikan seluruh assert lolos." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &middot; STEP 6.4 VERIFIKASI VISUAL BATCH", 'Bukti Nyata <span class="hl-green">1 Batch Tensor</span> Siap Input CNN', "SEL 22 · ASSERT LOLOS")}</div>
      <div class="card" style="padding:10px; flex:1; min-height:0; margin-top:8px; display:flex; align-items:center; justify-content:center;">
        <div class="card-top-bar bar-green"></div>
        <img src="assets/P06/03_ready_to_train_batch.png" alt="1 Batch Nyata tf.data" style="width:100%; max-height:336px; object-fit:contain; margin-top:4px;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(6,1fr); gap:6px; margin-top:8px; text-align:center;">
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; 0 Corrupt</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; 0 Duplikat</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; 0 Lokasi Bocor</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; (16,512,512,3)</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; float32 [0,1]</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; Aug OFF</div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S32 · STEP 7.1 EKSEKUSI RUN ALL (22 SEL) & KODE MODELING [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 7.1: Eksekusi Notebook &amp; Handoff Modeling" data-notes="Alokasi waktu: 3.5 menit. Step 7.1: peta eksekusi Run All seluruh 24 sel pada half-code-project.ipynb beserta contoh kode langsung memuat dataset-final/ untuk melatih model CNN." style="justify-content:space-between;">
      <div>{_head("CRISP-DM FASE 3 &rarr; FASE 4 &middot; STEP 7.1", 'Jalankan <span class="hl-blue"><code>half-code-project.ipynb</code></span> (<em>Run All</em>)', "SEL 01–24")}</div>
      <div style="display:grid; grid-template-columns:1.06fr 0.94fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:14px; justify-content:flex-start; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="margin-top:4px;">URUTAN EKSEKUSI (24 SEL)</span>
          <div style="display:flex; flex-direction:column; gap:7px; font-size:11.6px; flex:1;">
            <div style="flex:1; display:flex; align-items:center; padding:7px 12px; background:#F8F9FA; border-radius:8px; border-left:4px solid #5F6368;"><div><strong>Sel 03–04 · Step 0 Setup Colab:</strong> Install <code>pillow-heif</code>, upload <code>dataset_frozen_raw.zip</code> &amp; <code>SEED=42</code>.</div></div>
            <div style="flex:1; display:flex; align-items:center; padding:7px 12px; background:#E8F0FE; border-radius:8px; border-left:4px solid #4285F4;"><div><strong>Sel 06–08 · Step 1 Collection:</strong> Unzip <code>.HEIC→.JPG</code>, verify, <code>SHA-256</code> &amp; galeri.</div></div>
            <div style="flex:1; display:flex; align-items:center; padding:7px 12px; background:#FCE8E6; border-radius:8px; border-left:4px solid #EA4335;"><div><strong>Sel 10 · Step 2 Annotation:</strong> Label <code>0..4</code>, karantina, &amp; metadata CSV.</div></div>
            <div style="flex:1; display:flex; align-items:center; padding:7px 12px; background:#FEF7E0; border-radius:8px; border-left:4px solid #FBBC04;"><div><strong>Sel 12–13 · Step 3 EDA:</strong> Hitung jumlah, statistik &amp; 3 boxplot.</div></div>
            <div style="flex:1; display:flex; align-items:center; padding:7px 12px; background:#E8F0FE; border-radius:8px; border-left:4px solid #4285F4;"><div><strong>Sel 15–16 · Step 4 Split:</strong> Group split <code>70/20/10</code> &amp; galeri <code>#01–#15</code>.</div></div>
            <div style="flex:1; display:flex; align-items:center; padding:7px 12px; background:#E6F4EA; border-radius:8px; border-left:4px solid #34A853;"><div><strong>Sel 18–24 · Step 5–7 Akhir:</strong> Letterbox 512, <code>dataset-final/</code>, &amp; Cek 6 Syarat.</div></div>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card" style="padding:16px 18px; background:#202124; color:#E8EAED; flex:1; justify-content:center; gap:10px;">
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#81C995;">PAKAI DI CRISP-DM FASE 4 (MODELING CNN)</div>
            <pre style="font-family:var(--font-code); font-size:10.6px; line-height:1.62; margin:0; color:#E8EAED;">CLASS_NAMES = ["anna", "christoph", "elsa", "olaf", "sven"]
rescale = tf.keras.layers.Rescaling(1.0 / 255.0)

train_ds = tf.keras.utils.image_dataset_from_directory(
    "dataset-final/train", class_names=CLASS_NAMES,
    image_size=(512, 512), batch_size=16, seed=42
).map(lambda x, y: (rescale(x), y)).cache().prefetch(tf.data.AUTOTUNE)

val_ds = tf.keras.utils.image_dataset_from_directory(
    "dataset-final/val", class_names=CLASS_NAMES,
    image_size=(512, 512), batch_size=16, shuffle=False
).map(lambda x, y: (rescale(x), y)).cache().prefetch(tf.data.AUTOTUNE)

model.fit(train_ds, validation_data=val_ds, epochs=15)</pre>
          </div>
          <div class="card tint-yellow" style="display:block; padding:10px 14px; border:1px solid #FDE293; font-size:11.1px;">
            <strong>Siap Run All di Colab:</strong> Upload <code>FrozenVision_raw.zip</code> (atau <code>dataset_frozen_raw.zip</code>) &rarr; <em>Run All</em> 24 sel selesai &rarr; arsip <code>FrozenVision_dataset.zip</code> siap! (<code>Test Set</code> 20P+20R disimpan untuk evaluasi akhir).
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S34 · STEP 7.2 CHECKLIST AKHIR: 6 SYARAT DATASET SIAP LATIH CNN [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 7.2: Checklist Akhir 6 Syarat Siap Latih CNN" data-notes="Alokasi waktu: 3.5 menit. Step 7.2 pada Sel 24: pemeriksaan otomatis terakhir memastikan ke-6 syarat kualitas dataset sudah terpenuhi sebelum kita melatih model CNN di Fase 4." style="justify-content:space-between;">
      <div>{_head("TAHAP AKHIR PERSIAPAN DATA &middot; PENGECEKAN OTOMATIS (SEL 24)", 'Checklist Akhir: <span class="hl-green">6 Syarat Dataset Siap Latih CNN</span>', "SEL 24 · VERIFIKASI AKHIR")}</div>
      <div class="callout" style="margin-top:8px; font-size:11.8px; padding:8px 13px;">
        <strong>Tujuan Slide Ini:</strong> Saat <code>Sel 24</code> dijalankan, notebook otomatis mengecek 6 pertanyaan di bawah ini. Jika semua <strong>&#10003; Siap</strong>, dataset aman dipakai melatih CNN!
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:11px; flex:1; min-height:0; margin-top:8px;">
        <div class="card tint-blue" style="padding:13px 16px; border:1.5px solid #4285F4; justify-content:center; gap:5px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#1A73E8; font-size:13.5px;">1. Semua foto terbaca &amp; bebas duplikat?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.6px; color:#202124;"><strong>{n_tot}</strong> foto <code>.JPG</code> berhasil dibuka &middot; <strong>0</strong> file rusak &amp; <strong>0</strong> foto kembar.</div>
        </div>
        <div class="card tint-red" style="padding:13px 16px; border:1.5px solid #EA4335; justify-content:center; gap:5px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#C5221F; font-size:13.5px;">2. Semua foto sudah punya label benar?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.6px; color:#202124;">Masuk <strong>5 karakter (0&ndash;4)</strong>, <strong>0</strong> label kosong, &amp; foto dinding (<code>{quar['file']}</code>) dipisah.</div>
        </div>
        <div class="card tint-yellow" style="padding:13px 16px; border:1.5px solid #FBBC04; justify-content:center; gap:5px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#B06000; font-size:13.5px;">3. Variasi &amp; jumlah foto sudah seimbang?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.6px; color:#202124;"><strong>65&ndash;76</strong> foto/karakter dari <strong>{n_sesi} lokasi</strong> latar Polos ({cond['polos']}) &amp; Ramai ({cond['ramai']}).</div>
        </div>
        <div class="card tint-blue" style="padding:13px 16px; border:1.5px solid #4285F4; justify-content:center; gap:5px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#1A73E8; font-size:13.5px;">4. Pembagian Train / Valid / Test bebas bocor?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.6px; color:#202124;">Train <strong>{sp['train']['total']} ({sp['train']['pct']}%)</strong> &middot; Valid <strong>{sp['val']['total']} ({sp['val']['pct']}%)</strong> &middot; Test <strong>{sp['test']['total']} ({sp['test']['pct']}%)</strong> &middot; <strong>0</strong> lokasi terpecah.</div>
        </div>
        <div class="card tint-green" style="padding:13px 16px; border:1.5px solid #34A853; justify-content:center; gap:5px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#137333; font-size:13.5px;">5. Ukuran &amp; angka piksel sudah seragam?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.6px; color:#202124;">Semua foto tegak <strong>512&times;512</strong> tanpa gepeng, angka warna <strong>0.0&ndash;1.0</strong> (Augmentasi OFF).</div>
        </div>
        <div class="card tint-green" style="padding:13px 16px; border:1.5px solid #34A853; justify-content:center; gap:5px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#137333; font-size:13.5px;">6. Dataset siap langsung dibaca oleh CNN?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.6px; color:#202124;">Folder <code>dataset-final/</code> ({df_mb} MB) &amp; uji baca <strong>16 foto per batch</strong> sukses tanpa error.</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S34 · CLOSING — CRISP-DM FASE 1–3 TUNTAS [3.5m]
    # =========================================================================
    slides.append(
        make_closing_slide(
            session_id="FrozenVision · Data Preparation",
            status_badge="&#10003; CRISP-DM Fase 1–3 Tuntas — FrozenVision_dataset.zip Siap Modeling!",
            headline_html='<span class="hl-blue">CRISP-DM Fase 1&ndash;3</span> Selesai: <span class="hl-green"><code>FrozenVision</code></span> Siap Masuk <span class="hl-blue">Fase 4 Modeling CNN</span>!',
            subtext_html=(
                f'3 Final Output siap dijalankan di Google Colab dari awal hingga <code>FrozenVision_dataset.zip</code> ({sp["train"]["total"]}/{sp["val"]["total"]}/{sp["test"]["total"]} &middot; <code>512&times;512</code> &middot; <code>{df_mb} MB</code>).'
                f'<div style="display:flex; flex-wrap:wrap; justify-content:center; gap:8px; margin-top:16px;">'
                f'<span class="pill green">&#10003; 1. FrozenVision_dataset.zip</span>'
                f'<span class="pill blue">&#10003; 2. half-code-project.ipynb</span>'
                f'<span class="pill red">&#10003; 3. half-guideline-project.pdf</span>'
                f'</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 3.5 menit. Penutup panduan CRISP-DM FrozenVision Data Preparation menuju Fase 4 Modeling CNN.",
        )
    )

    return slides
