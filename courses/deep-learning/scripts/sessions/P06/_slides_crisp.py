"""24-Slide CRISP-DM Project Guideline Deck (`half-guideline-project`) for Half Project:
Klasifikasi Karakter Disney Frozen (CRISP-DM Phase 1 -> Phase 3: Ready to Train).

Pure project guideline (NO Hands-On TODO, NO Quizzes, NO Q&A reveal):
- S01–S03: Cover (tanpa statistik spoiler), Peta CRISP-DM 6 Fase, Arsitektur 3 Artefak Proyek
- S04–S06: Fase 1 CRISP-DM — Business Understanding
- S07–S12: Fase 2 CRISP-DM — Data Understanding (Collection, Annotation, Inventaris, EDA, Canny Visual)
- S13–S22: Fase 3 CRISP-DM — Data Preparation (Anti-Leakage Order, Group Split vs Random, 3 Wadah,
           Stretch vs Letterbox, Normalization & Train-Only Stats, Safe Augmentation, Processing vs Aug,
           Packaging `dataset-final/` & `ready_to_train.json`, `tf.data` Batch Verification)
- S23–S24: Panduan Eksekusi `half-code-project.ipynb` & Penutup Handoff ke Fase 4–6 CRISP-DM
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import make_closing_slide, make_cover_roadmap_slide  # noqa: E402


def build_crisp_slides(d: dict, footer: str) -> list[str]:
    n_tot = d["total_images"]
    cond = d["condition_counts"]
    n_sesi = d["sessions_count"]
    by_cls = d["by_class"]
    audit = d["collection_audit"]
    quar = d["quarantine"]
    re_ex = d["running_example"]
    same_p = d["same_session_pair"]
    sp = d["splits"]
    sp_th = d["split_thumbs"]
    rnd = d["random_split_compare"]
    eda = d["eda_train"]
    proc = d["processing"]
    man = d["ready_manifest"]
    bv = man["tf_data_batch_verified"]

    slides: list[str] = []

    # =========================================================================
    # S01 · COVER HALF PROJECT (CRISP-DM · NO STATISTICS SPOILER)
    # =========================================================================
    slides.append(f"""
    <section class="slide active" data-title="Cover — Half Project (CRISP-DM: Fase 1–3)" data-notes="Alokasi waktu: 5.0 menit. Pembukaan dokumen panduan Half Project Klasifikasi Karakter Disney Frozen memakai metodologi CRISP-DM (Fase 1 Business Understanding hingga Fase 3 Data Preparation) dengan 3 artefak utama: dataset-final/, half-guideline-project.pdf, dan half-code-project.ipynb." style="background: radial-gradient(circle at 82% 46%, rgba(234,67,53,0.12) 0%, rgba(66,133,244,0.10) 38%, rgba(52,168,83,0.09) 68%, #FFFFFF 100%); justify-content: space-between;">
      <div class="cover-shape-ring"></div>
      <div class="cover-shape-dot"></div>
      <div class="cover-shape-pill"></div>
      <div style="display:flex; justify-content:space-between; align-items:center; z-index:2;">
        <div class="badge-pill"><span class="dot-group"><span class="d-b"></span><span class="d-r"></span><span class="d-y"></span><span class="d-g"></span></span>DEEP LEARNING PROJECT &middot; METODOLOGI CRISP-DM &middot; FASE 1&ndash;3</div>
      </div>
      <div class="cover-grid" style="z-index:2; grid-template-columns:1.10fr 0.90fr;">
        <div>
          <h1 style="font-size:46px; line-height:1.08;"><span class="hl-blue">Half</span> <span class="hl-green">Project</span></h1>
          <div style="font-family:var(--font-title); font-size:18px; font-weight:700; color:#3C4043; margin-top:6px;">Klasifikasi Karakter Frozen &middot; Panduan Proyek CRISP-DM</div>
          <p class="lead" style="max-width:560px; margin-top:12px;">
            Panduan lengkap langkah demi langkah dari arsip mentah <code>Frozen final -20261209T045057Z-1-001.zip</code> melalui <strong>Business Understanding</strong>, <strong>Data Understanding</strong>, hingga <strong>Data Preparation</strong> siap latih.
          </p>
          <div style="display:flex; flex-wrap:wrap; gap:7px; margin-top:16px;">
            <span class="pill blue">1. dataset-final/</span>
            <span class="pill red">2. half-guideline-project.pdf</span>
            <span class="pill green">3. half-code-project.ipynb</span>
          </div>
          <div style="margin-top:20px; display:flex; align-items:center; gap:14px; font-size:13.5px; color:#5F6368;">
            <span>Prepared by <strong style="color:#202124;">Muhammad Haerul</strong></span>
            <span>&middot;</span>
            <span>CRISP-DM Standard &middot; Dataset Frozen Final</span>
          </div>
        </div>
        <div style="background:rgba(255,255,255,0.92); border:1.5px solid #DADCE0; border-radius:20px; padding:14px; box-shadow:0 12px 32px rgba(32,33,36,0.08); display:flex; flex-direction:column; gap:10px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Dataset Frozen Final</span>
            <span class="pill red" style="font-size:10px; padding:2px 9px;">5 Karakter &middot; Polos &amp; Ramai</span>
          </div>
          <div style="display:grid; grid-template-columns:1.35fr 1fr; gap:8px; height:224px;">
            <div style="position:relative; border-radius:12px; overflow:hidden; border:1.5px solid #C6DAFC;">
              <img src="assets/P06/thumb_elsa.jpg" alt="Elsa" style="width:100%; height:100%; object-fit:cover;"/>
              <span style="position:absolute; left:8px; bottom:8px; background:rgba(26,115,232,0.88); color:#FFF; font-family:var(--font-title); font-size:10px; font-weight:700; padding:2px 9px; border-radius:999px;">Elsa</span>
            </div>
            <div style="display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:6px;">
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P06/thumb_anna.jpg" alt="Anna" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; left:5px; bottom:5px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-title); font-size:8.5px; font-weight:700; padding:1px 6px; border-radius:999px;">Anna</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P06/thumb_christoph.jpg" alt="Christoph" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; left:5px; bottom:5px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-title); font-size:8.5px; font-weight:700; padding:1px 6px; border-radius:999px;">Christoph</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P06/thumb_olaf.jpg" alt="Olaf" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; left:5px; bottom:5px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-title); font-size:8.5px; font-weight:700; padding:1px 6px; border-radius:999px;">Olaf</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P06/thumb_sven.jpg" alt="Sven" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; left:5px; bottom:5px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-title); font-size:8.5px; font-weight:700; padding:1px 6px; border-radius:999px;">Sven</span>
              </div>
            </div>
          </div>
          <div style="display:flex; justify-content:center; align-items:center; gap:7px; font-family:var(--font-title); font-size:10.3px; font-weight:700; color:#3C4043; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:10px; padding:7px 10px;">
            <span style="color:#1A73E8;">1. Business</span><span>&rarr;</span>
            <span style="color:#C5221F;">2. Data Understanding</span><span>&rarr;</span>
            <span style="color:#137333;">3. Data Preparation</span>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S02 · PETA METODOLOGI CRISP-DM (6 FASE — RUANG LINGKUP HALF PROJECT)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Peta Metodologi CRISP-DM &amp; Ruang Lingkup Half Project" data-notes="Alokasi waktu: 5.0 menit. Memaparkan kerangka kerja industri CRISP-DM (6 fase) dan menetapkan ruang lingkup Half Project pada Fase 1 sampai Fase 3 hingga terbentuk dataset-final/ yang siap latih." style="justify-content:space-between;">
      <div>
        <div class="kicker">METODOLOGI PROYEK &middot; CRISP-DM (CROSS-INDUSTRY STANDARD PROCESS)</div>
        <h2>Peta 6 Fase <span class="hl-blue">CRISP-DM</span> &amp; Ruang Lingkup <span class="hl-green">Half Project</span></h2>
        <p class="lead"><strong>CRISP-DM</strong> adalah standar global pengerjaan proyek Data Science &amp; AI agar setiap tahap terstruktur, terdokumentasi, dan <em>reproducible</em>.</p>
      </div>
      <div class="card" style="padding:14px 16px; flex:1; min-height:0; margin-top:10px; display:flex; flex-direction:column; justify-content:center;">
        <svg viewBox="0 0 960 250" style="width:100%; height:auto;">
          <!-- Highlight box for Half Project Phases 1-3 -->
          <rect x="8" y="8" width="474" height="232" rx="16" fill="#E8F0FE" fill-opacity="0.45" stroke="#1A73E8" stroke-width="2" stroke-dasharray="7,4"/>
          <text x="245" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="12.5" font-weight="700" fill="#1A73E8">RUANG LINGKUP HALF PROJECT (FASE 1 &ndash; FASE 3)</text>
          <!-- Highlight box for Part 2 Phases 4-6 -->
          <rect x="494" y="8" width="458" height="232" rx="16" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.6"/>
          <text x="723" y="30" text-anchor="middle" font-family="Poppins, Arial" font-size="12.5" font-weight="700" fill="#5F6368">LANJUTAN PROYEK &middot; PART 2 (FASE 4 &ndash; FASE 6)</text>

          <!-- Phase 1 -->
          <rect x="22" y="48" width="136" height="172" rx="12" fill="#FFFFFF" stroke="#4285F4" stroke-width="2"/>
          <rect x="22" y="48" width="136" height="28" rx="10" fill="#4285F4"/>
          <text x="90" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 1</text>
          <text x="90" y="96" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#1A73E8">Business</text>
          <text x="90" y="112" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#1A73E8">Understanding</text>
          <text x="90" y="138" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">Rumusan masalah,</text>
          <text x="90" y="153" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">kriteria sukses,</text>
          <text x="90" y="168" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">batasan &amp; risiko</text>
          <text x="90" y="204" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#137333">&#10003; Tuntas di sini</text>

          <text x="167" y="138" text-anchor="middle" font-size="16" font-weight="700" fill="#1A73E8">&rarr;</text>

          <!-- Phase 2 -->
          <rect x="177" y="48" width="136" height="172" rx="12" fill="#FFFFFF" stroke="#EA4335" stroke-width="2"/>
          <rect x="177" y="48" width="136" height="28" rx="10" fill="#EA4335"/>
          <text x="245" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 2</text>
          <text x="245" y="96" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#C5221F">Data</text>
          <text x="245" y="112" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#C5221F">Understanding</text>
          <text x="245" y="138" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">Collection .zip,</text>
          <text x="245" y="153" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">Annotation, audit</text>
          <text x="245" y="168" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">SHA-256 &amp; EDA</text>
          <text x="245" y="204" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#137333">&#10003; Tuntas di sini</text>

          <text x="322" y="138" text-anchor="middle" font-size="16" font-weight="700" fill="#137333">&rarr;</text>

          <!-- Phase 3 -->
          <rect x="332" y="48" width="136" height="172" rx="12" fill="#FFFFFF" stroke="#34A853" stroke-width="2.2"/>
          <rect x="332" y="48" width="136" height="28" rx="10" fill="#34A853"/>
          <text x="400" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 3</text>
          <text x="400" y="96" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#137333">Data</text>
          <text x="400" y="112" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#137333">Preparation</text>
          <text x="400" y="138" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">Group Split, Letterbox,</text>
          <text x="400" y="153" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">Aug Train-only, ekspor</text>
          <text x="400" y="168" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#3C4043">dataset-final &amp; tf.data</text>
          <text x="400" y="204" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" font-weight="700" fill="#137333">&#10003; Ready to Train!</text>

          <text x="488" y="138" text-anchor="middle" font-size="16" font-weight="700" fill="#5F6368">&rarr;</text>

          <!-- Phase 4 -->
          <rect x="506" y="48" width="134" height="172" rx="12" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
          <rect x="506" y="48" width="134" height="28" rx="10" fill="#5F6368"/>
          <text x="573" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 4</text>
          <text x="573" y="102" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#3C4043">Modeling</text>
          <text x="573" y="134" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">CNN Baseline,</text>
          <text x="573" y="149" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">Transfer Learning</text>
          <text x="573" y="164" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">&amp; Fine-Tuning</text>
          <text x="573" y="204" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" fill="#5F6368">Tahap Part 2</text>

          <text x="649" y="138" text-anchor="middle" font-size="16" fill="#9AA0A6">&rarr;</text>

          <!-- Phase 5 -->
          <rect x="658" y="48" width="134" height="172" rx="12" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
          <rect x="658" y="48" width="134" height="28" rx="10" fill="#5F6368"/>
          <text x="725" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 5</text>
          <text x="725" y="102" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#3C4043">Evaluation</text>
          <text x="725" y="134" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">Test Vault 1&times;,</text>
          <text x="725" y="149" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">Macro F1, Error</text>
          <text x="725" y="164" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">&amp; Grad-CAM</text>
          <text x="725" y="204" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" fill="#5F6368">Tahap Part 2</text>

          <text x="801" y="138" text-anchor="middle" font-size="16" fill="#9AA0A6">&rarr;</text>

          <!-- Phase 6 -->
          <rect x="810" y="48" width="130" height="172" rx="12" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.5"/>
          <rect x="810" y="48" width="130" height="28" rx="10" fill="#5F6368"/>
          <text x="875" y="67" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#FFF">FASE 6</text>
          <text x="875" y="102" text-anchor="middle" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#3C4043">Deployment</text>
          <text x="875" y="134" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">Ekspor .keras,</text>
          <text x="875" y="149" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">demo inferensi &amp;</text>
          <text x="875" y="164" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">laporan akhir</text>
          <text x="875" y="204" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9" fill="#5F6368">Tahap Part 2</text>
        </svg>
      </div>
      <div class="card tint-blue" style="display:block; padding:10px 14px; font-size:11.6px; margin-top:10px;">
        <strong>Kenapa CRISP-DM?</strong> Dalam proyek nyata, <strong>~70&ndash;80% keberhasilan model</strong> ditentukan pada Fase 1&ndash;3. Memisahkan <strong>Half Project</strong> memastikan data 100% bersih &amp; bebas kebocoran sebelum masuk Fase 4 (<em>Modeling</em>).
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S03 · ARSITEKTUR 3 ARTEFAK & ALUR EKSEKUSI HALF PROJECT
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Arsitektur 3 Artefak &amp; Alur Eksekusi Half Project" data-notes="Alokasi waktu: 5.0 menit. Menjelaskan hubungan langsung antara arsip mentah Frozen final zip dengan ketiga artefak output Half Project: dataset-final/, half-guideline-project.pdf, dan half-code-project.ipynb." style="justify-content:space-between;">
      <div>
        <div class="kicker">ARSITEKTUR DELIVERABLES &middot; 3 EKSPEKTASI OUTPUT HALF PROJECT</div>
        <h2>Dari Arsip Mentah ke <span class="hl-green">3 Artefak Proyek Terverifikasi</span></h2>
        <p class="lead">Seluruh alur proyek disusun deterministik (<code>SEED = 42</code>) sehingga siapa pun dapat mereproduksi hasil yang 100% identik.</p>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-green" style="padding:15px; border:1.8px solid #34A853; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <span class="pill green">ARTEFAK #1 &middot; DATASET SIAP LATIH</span>
            <h3 style="font-size:18px; color:#137333; margin-top:10px;"><code>dataset-final/</code></h3>
            <p style="font-size:11.8px; color:#202124; margin-top:6px; line-height:1.55;">Folder fisik siap langsung dibaca Keras <code>image_dataset_from_directory()</code>:</p>
            <ul style="margin:8px 0 0 18px; font-size:11.3px; line-height:1.55; color:#202124;">
              <li><code>train/</code> ({sp['train']['total']}), <code>val/</code> ({sp['val']['total']}), <code>test/</code> ({sp['test']['total']})</li>
              <li>5 subfolder kelas (Letterbox <code>224&times;224</code>)</li>
              <li><code>metadata_clean.csv</code> &amp; <code>split_log.csv</code></li>
              <li><code>ready_to_train.json</code> (kontrak Fase 4)</li>
            </ul>
          </div>
          <div style="background:#FFF; border-radius:9px; padding:8px 10px; font-family:var(--font-code); font-size:10.5px; color:#137333; border:1px solid #A8DAB5;">Status: ready_to_train = true</div>
        </div>
        <div class="card tint-red" style="padding:15px; border:1.8px solid #EA4335; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <span class="pill red">ARTEFAK #2 &middot; PANDUAN PROYEK</span>
            <h3 style="font-size:18px; color:#C5221F; margin-top:10px;"><code>half-guideline-project.pdf</code></h3>
            <p style="font-size:11.8px; color:#202124; margin-top:6px; line-height:1.55;">Dokumen slide panduan step-by-step berbasis CRISP-DM Fase 1&ndash;3:</p>
            <ul style="margin:8px 0 0 18px; font-size:11.3px; line-height:1.55; color:#202124;">
              <li>Business Understanding &amp; risiko proyek</li>
              <li>Audit koleksi arsip <code>Frozen final .zip</code></li>
              <li>Bukti visual EDA, Canny &amp; Anti-Leakage</li>
              <li>Spesifikasi Processing, Aug &amp; <code>tf.data</code></li>
            </ul>
          </div>
          <div style="background:#FFF; border-radius:9px; padding:8px 10px; font-family:var(--font-code); font-size:10.5px; color:#C5221F; border:1px solid #F6AEA9;">24 Slide &middot; 16:9 Vektor + HTML/PPTX</div>
        </div>
        <div class="card tint-blue" style="padding:15px; border:1.8px solid #4285F4; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <span class="pill blue">ARTEFAK #3 &middot; KODE EKSEKUSI</span>
            <h3 style="font-size:18px; color:#1A73E8; margin-top:10px;"><code>half-code-project.ipynb</code></h3>
            <p style="font-size:11.8px; color:#202124; margin-top:6px; line-height:1.55;">Notebook eksekusi penuh siap <em>Run All</em> (tanpa <code># TODO</code> / kuis):</p>
            <ul style="margin:8px 0 0 18px; font-size:11.3px; line-height:1.55; color:#202124;">
              <li>Terstruktur persis mengikuti CRISP-DM 1&ndash;3</li>
              <li>Inspeksi langsung <code>Frozen final .zip</code></li>
              <li>Mengekspor fisik <code>dataset-final/</code> otomatis</li>
              <li>Memverifikasi 1 batch tensor <code>tf.data</code></li>
            </ul>
          </div>
          <div style="background:#FFF; border-radius:9px; padding:8px 10px; font-family:var(--font-code); font-size:10.5px; color:#1A73E8; border:1px solid #C6DAFC;">Teruji End-to-End &middot; 0 Error</div>
        </div>
      </div>
      <div class="card" style="display:block; padding:9px 14px; font-size:11.3px; background:#F8F9FA; margin-top:10px;">
        <strong>Sumber Data Tunggal:</strong> <code>Frozen final -20261209T045057Z-1-001.zip</code> ({n_tot + quar['count']} file <code>.HEIC</code> mentah &rarr; {n_tot} foto valid + {quar['count']} karantina <code>{quar['file']}</code>).
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S04 · PEMBATAS FASE 1 CRISP-DM: BUSINESS UNDERSTANDING
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="CRISP-DM &middot; FASE 1 DARI 6",
            title="Business Understanding",
            description="Menetapkan rumusan masalah, tujuan proyek Klasifikasi Karakter Frozen, definisi metrik keberhasilan, batasan ruang lingkup, serta peta mitigasi risiko.",
            chips=[
                ("1.1", "Rumusan Masalah &amp; Tujuan", "Multi-Class Classification 5 karakter Frozen pada latar Polos &amp; Ramai"),
                ("1.2", "Kriteria Sukses &amp; Risiko", "6 Quality Gates Fase 1–3, target evaluasi Fase 4–5 &amp; mitigasi leakage"),
            ],
            footer_label=footer,
            data_title="Fase 1 CRISP-DM — Business Understanding",
            notes="Alokasi waktu: 5.0 menit. Pembatas Fase 1 CRISP-DM: Business Understanding.",
        )
    )

    # =========================================================================
    # S05 · FASE 1.1 RUMUSAN MASALAH & TUJUAN PROYEK
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.1 Business Understanding — Rumusan Masalah &amp; Tujuan" data-notes="Alokasi waktu: 5.0 menit. Menjelaskan latar belakang proyek, definisi tugas Computer Vision (Multi-Class Image Classification 5 kelas), dan dua skenario kondisi latar Polos vs Ramai." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 1.1 &middot; BUSINESS UNDERSTANDING</div>
        <h2>Rumusan Masalah &amp; <span class="hl-blue">Tujuan Proyek</span></h2>
        <p class="lead">Mendefinisikan target sistem secara presisi sebelum menyusun pipeline data maupun memilih arsitektur model.</p>
      </div>
      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:16px; flex:1; min-height:0; margin-top:10px;">
        <div style="display:flex; flex-direction:column; gap:10px;">
          <div class="card tint-blue" style="padding:14px; flex:1;">
            <span class="pill blue" style="align-self:flex-start;">RUMUSAN MASALAH</span>
            <h3 style="font-size:16px; color:#1A73E8; margin-top:8px;">Klasifikasi 5 Karakter Disney Frozen di Kondisi Nyata</h3>
            <p style="font-size:12px; color:#202124; margin-top:6px; line-height:1.58;">
              Bagaimana membangun model <em>Computer Vision</em> yang mampu mengenali <strong>5 karakter figurin Frozen</strong> (<code>Anna, Christoph, Elsa, Olaf, Sven</code>) dari foto kamera ponsel, baik saat difoto pada latar belakang bersih (<strong>Polos</strong>) maupun latar penuh distraksi objek &amp; pencahayaan redup (<strong>Ramai</strong>)?
            </p>
          </div>
          <div class="card" style="padding:13px 15px; border-left:4px solid #34A853;">
            <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#137333;">Tujuan Teknis Half Project (Fase 1&ndash;3)</div>
            <ul style="margin:6px 0 0 18px; font-size:11.6px; line-height:1.55; color:#202124;">
              <li>Mengubah arsip kamera mentah menjadi dataset terkurasi bebas file rusak, duplikat, dan foto kosong.</li>
              <li>Membangun pemisahan <code>Train / Val / Test</code> bebas <em>Data Leakage</em> lintas sesi foto.</li>
              <li>Menghasilkan artefak fisik <strong><code>dataset-final/</code></strong> &amp; pipeline <code>tf.data</code> siap langsung <code>model.fit()</code>.</li>
            </ul>
          </div>
        </div>
        <div class="card" style="padding:14px; display:flex; flex-direction:column; justify-content:space-between; background:#F8F9FA;">
          <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Dua Skenario Lingkungan Uji Proyek</div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:8px 0;">
            <div style="background:#FFF; border:1.5px solid #4285F4; border-radius:12px; padding:10px; text-align:center;">
              <img src="assets/P06/proc_polos_letterbox.jpg" alt="Kondisi Polos" style="width:100%; height:146px; object-fit:contain; border-radius:8px;"/>
              <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#1A73E8; margin-top:6px;">Kondisi POLOS</div>
              <div style="font-size:10.3px; color:#5F6368; margin-top:2px;">Dinding terang, siluet karakter kontras &amp; bersih.</div>
            </div>
            <div style="background:#FFF; border:1.5px solid #EA4335; border-radius:12px; padding:10px; text-align:center;">
              <img src="assets/P06/proc_ramai_letterbox.jpg" alt="Kondisi Ramai" style="width:100%; height:146px; object-fit:contain; border-radius:8px;"/>
              <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#C5221F; margin-top:6px;">Kondisi RAMAI</div>
              <div style="font-size:10.3px; color:#5F6368; margin-top:2px;">Latar rak/meja kompleks, cahaya redup &amp; bayangan keras.</div>
            </div>
          </div>
          <div style="background:#FFF; border-radius:9px; padding:8px 11px; font-size:11px; border:1px solid #DADCE0;">
            <strong>Jenis Tugas AI:</strong> <em>Supervised Multi-Class Image Classification</em> (1 foto &rarr; 1 dari 5 label karakter).
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S06 · FASE 1.2 KRITERIA KEBERHASILAN, BATASAN & MITIGASI RISIKO
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.2 Kriteria Keberhasilan, Batasan &amp; Mitigasi Risiko" data-notes="Alokasi waktu: 5.0 menit. Memaparkan 6 kriteria lulus Half Project (Ready-to-Train Quality Gates), tolok ukur lanjutan untuk Fase 4-5, serta 4 risiko utama proyek dan cara mitigasinya." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 1.2 &middot; SUCCESS CRITERIA &amp; RISK MATRIX</div>
        <h2>Kriteria Sukses &amp; <span class="hl-red">Mitigasi Risiko Proyek</span></h2>
        <p class="lead">Menetapkan syarat lulus objektif untuk <strong>Half Project (Fase 1&ndash;3)</strong> dan mengantisipasi sumber kegagalan umum sebelum menulis kode.</p>
      </div>
      <div style="display:grid; grid-template-columns:0.95fr 1.05fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-green" style="padding:14px; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <span class="pill green" style="align-self:flex-start;">6 QUALITY GATES &middot; HALF PROJECT</span>
            <ol style="margin:10px 0 0 18px; font-size:11.6px; line-height:1.62; color:#202124;">
              <li><strong>Integritas File:</strong> <code>0</code> file rusak &amp; <code>0</code> duplikat <code>SHA-256</code>.</li>
              <li><strong>Kebersihan Label:</strong> 5 kelas baku (<code>0..4</code>), <code>0</code> <em>missing</em>, foto kosong dikarantina.</li>
              <li><strong>Zero Leakage:</strong> <code>overlap_sesi == 0</code> &amp; <code>overlap_hash == 0</code> antar split.</li>
              <li><strong>Train-Only Discipline:</strong> EDA desain, RGB mean/std, &amp; Augmentasi murni dari Train.</li>
              <li><strong>Standar Visual:</strong> Seluruh foto <code>Letterbox 224&times;224</code> (rasio 3:4 utuh).</li>
              <li><strong>Kontrak Tensor:</strong> Batch <code>tf.data</code> terverifikasi <code>(16, 224, 224, 3)</code> <code>float32 [0,1]</code>.</li>
            </ol>
          </div>
          <div style="background:#FFF; border-radius:9px; padding:8px 11px; font-size:10.8px; border:1px solid #A8DAB5;">
            <strong>Target Evaluasi Part 2 (Fase 4&ndash;5):</strong> Diukur lewat <strong>Macro F1-Score</strong>, <em>Confusion Matrix 5&times;5</em>, &amp; <em>Polos vs Ramai Gap</em> pada Test Vault (1&times; buka).
          </div>
        </div>
        <div style="display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:10px;">
          <div class="card tint-red" style="padding:12px;">
            <span class="pill red" style="font-size:9.5px;">RISIKO #1 &middot; DATA LEAKAGE</span>
            <div style="font-weight:700; font-size:12.5px; margin-top:6px;">Foto 1 Sesi Terpecah ke Train &amp; Test</div>
            <p style="font-size:10.8px; color:#3C4043; margin-top:4px;"><strong>Mitigasi:</strong> Kunci seluruh foto dalam 1 <code>sesi_foto</code> ke 1 wadah via <em>Stratified Group Split</em>.</p>
          </div>
          <div class="card tint-yellow" style="padding:12px;">
            <span class="pill yellow" style="font-size:9.5px;">RISIKO #2 &middot; DISTORSI BENTUK</span>
            <div style="font-weight:700; font-size:12.5px; margin-top:6px;">Resize Tarik Membuat Figurin Gepeng</div>
            <p style="font-size:10.8px; color:#3C4043; margin-top:4px;"><strong>Mitigasi:</strong> Gunakan <code>ImageOps.pad</code> (<em>Letterbox</em>) dengan warna tepi netral <code>(215,215,215)</code>.</p>
          </div>
          <div class="card tint-blue" style="padding:12px;">
            <span class="pill blue" style="font-size:9.5px;">RISIKO #3 &middot; LATAR RAMAI</span>
            <div style="font-weight:700; font-size:12.5px; margin-top:6px;">Model Gagal di Foto Gelap &amp; Ramai</div>
            <p style="font-size:10.8px; color:#3C4043; margin-top:4px;"><strong>Mitigasi:</strong> Audit EDA Polos vs Ramai + pasang augmentasi Brightness, Contrast, Rotation &amp; Zoom.</p>
          </div>
          <div class="card tint-green" style="padding:12px;">
            <span class="pill green" style="font-size:9.5px;">RISIKO #4 &middot; TIDAK REPRODUCIBLE</span>
            <div style="font-weight:700; font-size:12.5px; margin-top:6px;">Split Berubah Setiap Run Ulang</div>
            <p style="font-size:10.8px; color:#3C4043; margin-top:4px;"><strong>Mitigasi:</strong> Kunci <code>SEED = 42</code> + simpan artefak permanen <code>split_log.csv</code> &amp; <code>ready_to_train.json</code>.</p>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S07 · PEMBATAS FASE 2 CRISP-DM: DATA UNDERSTANDING
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-red",
            kicker="CRISP-DM &middot; FASE 2 DARI 6",
            title="Data Understanding",
            description="Menginspeksi arsip mentah Frozen final .zip, memverifikasi integritas file &amp; EXIF/SHA-256, menstandarisasi Annotation &amp; karantina, lalu membedah pola visual lewat EDA.",
            chips=[
                ("2.1", "Collection &amp; Ingestion", "Ekstraksi 344 .HEIC &rarr; 343 .JPG bersih, EXIF &amp; 0 duplikat SHA-256"),
                ("2.2", "Annotation &amp; Karantina", "label_id 0..4, 13 sesi_foto &amp; karantina nyata IMG_7030.HEIC"),
                ("2.3", "Inventaris 343 Foto", "Distribusi 5 karakter &times; 2 kondisi (Polos vs Ramai)"),
                ("2.4–2.5", "Exploratory Data Analysis", "Brightness, Contrast, Canny Edge Density &amp; hipotesis proyek"),
            ],
            footer_label=footer,
            data_title="Fase 2 CRISP-DM — Data Understanding",
            notes="Alokasi waktu: 5.0 menit. Pembatas Fase 2 CRISP-DM: Data Understanding.",
        )
    )

    # =========================================================================
    # S08 · FASE 2.1 DATA COLLECTION & INGESTION (FROZEN FINAL .ZIP)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.1 Data Collection &amp; Ingestion — Arsip Frozen Final" data-notes="Alokasi waktu: 5.0 menit. Membedah proses ingestion nyata dari Frozen final -20261209T045057Z-1-001.zip: 344 file .HEIC kamera HP iPhone beresolusi 3024x4032 dikonversi berkoreksi EXIF ke 567x768 JPG, lolos Image.verify() dan audit 0 duplikat SHA-256." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 2.1 &middot; DATA COLLECTION &amp; INGESTION</div>
        <h2>Audit Arsip Mentah <span class="hl-blue"><code>Frozen final .zip</code></span> &rarr; Koleksi Bersih</h2>
        <p class="lead">Setiap file kamera ponsel melewati <strong>4 pemeriksaan integritas</strong> sebelum diizinkan masuk ke tahap Annotation &amp; Modeling.</p>
      </div>
      <div style="display:grid; grid-template-columns:0.94fr 1.06fr; gap:16px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-blue" style="padding:14px; display:flex; flex-direction:column; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue">CONTOH INGESTION NYATA</span>
            <code style="font-size:10.5px;">{re_ex['orig_file']}</code>
          </div>
          <div style="display:flex; gap:12px; align-items:center; justify-content:center; margin:8px 0;">
            <img src="assets/P06/proc_ramai_orig.jpg" alt="Foto Elsa" style="height:186px; border-radius:12px; border:2px solid #4285F4; object-fit:cover;"/>
            <div style="display:flex; flex-direction:column; gap:8px; font-size:11.2px;">
              <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:8px 10px;">
                <div style="font-size:9.3px; color:#5F6368; font-weight:700;">ARSIP MENTAH (.ZIP)</div>
                <div style="font-family:var(--font-code); font-weight:700; color:#C5221F;">.HEIC &middot; {re_ex['orig_size']}</div>
                <div style="font-size:9.5px; color:#5F6368;">344 file (~470 MB mentah)</div>
              </div>
              <div style="text-align:center; color:#1A73E8; font-weight:700;">&darr; Konversi + EXIF</div>
              <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:8px 10px;">
                <div style="font-size:9.3px; color:#5F6368; font-weight:700;">KOLEKSI BERSIH</div>
                <div style="font-family:var(--font-code); font-weight:700; color:#137333;">.JPG &middot; {re_ex['clean_size']}</div>
                <div style="font-size:9.5px; color:#137333;">{n_tot} valid ({d['total_size_mb']} MB)</div>
              </div>
            </div>
          </div>
          <div style="background:#FFF; border-radius:9px; padding:8px 10px; font-size:11px; border:1px solid #C6DAFC;">
            <strong>SHA-256:</strong> <code>{re_ex['sha256_short']}</code> <span style="color:#137333; font-weight:700;">(&#10003; {audit['unique_hashes']}/{n_tot} Unik)</span>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card" style="padding:11px 14px; border-left:4px solid #4285F4;">
            <div style="font-family:var(--font-title); font-size:12.8px; font-weight:700; color:#1A73E8;">1. Dekode HEIC &amp; Koreksi EXIF (<code>ImageOps.exif_transpose</code>)</div>
            <p style="font-size:11.3px; color:#3C4043; margin-top:3px;">Format <code>.HEIC</code> iPhone tidak dibaca bawaan oleh TensorFlow dan kerap menyimpan tag rotasi 90&deg;. Konversi ke <code>.JPG</code> berkoreksi EXIF menjamin seluruh karakter berdiri tegak.</p>
          </div>
          <div class="card" style="padding:11px 14px; border-left:4px solid #EA4335;">
            <div style="font-family:var(--font-title); font-size:12.8px; font-weight:700; color:#C5221F;">2. Verifikasi Integritas File (<code>Image.verify()</code>)</div>
            <p style="font-size:11.3px; color:#3C4043; margin-top:3px;">Memastikan <strong><code>{audit['corrupt']}</code> file korup</strong> agar pipeline training tidak pernah gagal mendadak saat membaca disk.</p>
          </div>
          <div class="card" style="padding:11px 14px; border-left:4px solid #34A853;">
            <div style="font-family:var(--font-title); font-size:12.8px; font-weight:700; color:#137333;">3. Audit Duplikat Persis via Sidik Jari <code>SHA-256</code></div>
            <p style="font-size:11.3px; color:#3C4043; margin-top:3px;">Menghitung hash bit-level tiap file &rarr; terverifikasi <strong><code>{audit['duplicates']}</code> duplikat</strong> lintas seluruh {n_tot} foto.</p>
          </div>
          <div class="card tint-yellow" style="display:block; padding:9px 14px; font-size:11.1px;">
            <strong>Jejak Audit:</strong> Arsip mentah <code>Frozen final -20261209T045057Z-1-001.zip</code> tidak pernah ditimpa; kode membaca dinamis tanpa hardcode jumlah file.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S09 · FASE 2.2 DATA ANNOTATION & LABEL HYGIENE (KARANTINA IMG_7030)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.2 Data Annotation, Metadata &amp; Karantina IMG_7030" data-notes="Alokasi waktu: 5.0 menit. Memaparkan standar anotasi alfabetis baku Keras (label_id 0..4), skema kolom metadata_clean.csv, pengelompokan 13 sesi pemotretan, serta audit karantina nyata IMG_7030.HEIC." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 2.2 &middot; DATA ANNOTATION &amp; LABEL HYGIENE</div>
        <h2>Standarisasi Label <span class="hl-blue"><code>0..4</code></span> &amp; Audit Karantina <span class="hl-red"><code>{quar['file']}</code></span></h2>
        <p class="lead">Setiap foto dipetakan ke skema tabel terstruktur yang sinkron dengan urutan alfabetis <code>image_dataset_from_directory()</code> Keras.</p>
      </div>
      <div style="display:grid; grid-template-columns:1.18fr 0.82fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div style="display:flex; flex-direction:column; gap:10px;">
          <div class="card" style="padding:12px;">
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8; margin-bottom:6px;">Pemetaan Baku <code>CLASS_NAMES &rarr; label_id</code> (Huruf Kecil &amp; Urut Abjad)</div>
            <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:6px; text-align:center;">
              <div style="background:#E8F0FE; border-radius:8px; padding:6px;"><div style="font-family:var(--font-code); font-weight:700; color:#1A73E8;">0</div><div style="font-size:11px; font-weight:700;">anna</div></div>
              <div style="background:#E8F0FE; border-radius:8px; padding:6px;"><div style="font-family:var(--font-code); font-weight:700; color:#1A73E8;">1</div><div style="font-size:11px; font-weight:700;">christoph</div></div>
              <div style="background:#E8F0FE; border-radius:8px; padding:6px;"><div style="font-family:var(--font-code); font-weight:700; color:#1A73E8;">2</div><div style="font-size:11px; font-weight:700;">elsa</div></div>
              <div style="background:#E8F0FE; border-radius:8px; padding:6px;"><div style="font-family:var(--font-code); font-weight:700; color:#1A73E8;">3</div><div style="font-size:11px; font-weight:700;">olaf</div></div>
              <div style="background:#E8F0FE; border-radius:8px; padding:6px;"><div style="font-family:var(--font-code); font-weight:700; color:#1A73E8;">4</div><div style="font-size:11px; font-weight:700;">sven</div></div>
            </div>
          </div>
          <div class="card" style="padding:12px; flex:1;">
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124; margin-bottom:6px;">Skema Kolom Inti <code>metadata_clean.csv</code> (Contoh Record Nyata)</div>
            <div style="display:grid; grid-template-columns:130px 1fr; gap:5px 10px; font-size:11.2px;">
              <code>file / orig_file</code><span><code>{re_ex['clean_file']}</code> &larr; <code>{re_ex['orig_file']}</code></span>
              <code>kelas / label_id</code><span><code>elsa</code> &rarr; <strong><code>{re_ex['label_id']}</code></strong> (target klasifikasi)</span>
              <code>kondisi</code><span><code>{re_ex['kondisi']}</code> (variabel audit Polos vs Ramai)</span>
              <code>sesi_foto</code><span><code>{re_ex['sesi_foto']}</code> (kunci pengelompokan Group Split)</span>
              <code>fitur EDA</code><span><code>brightness, contrast, edge_density</code></span>
              <code>sha256</code><span><code>{re_ex['sha256_short']}</code> (audit 0 duplikat)</span>
            </div>
          </div>
        </div>
        <div class="card tint-red" style="padding:14px; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <span class="pill red">TEMUAN AUDIT VISUAL NYATA</span>
            <h3 style="font-size:16px; color:#C5221F; margin-top:8px;">Karantina <code>{quar['file']}</code></h3>
            <p style="font-size:11.5px; color:#202124; margin-top:6px; line-height:1.5;">
              Dari <strong>{n_tot + quar['count']}</strong> file <code>.HEIC</code> di arsip sumber, audit visual menemukan <strong>{quar['count']} foto dinding kosong tanpa karakter figurin</strong> (<code>{quar['file']}</code>).
            </p>
          </div>
          <svg viewBox="0 0 280 108" style="width:100%; height:auto; margin:6px 0;">
            <rect x="6" y="6" width="110" height="94" rx="10" fill="#FFF" stroke="#EA4335" stroke-width="1.6" stroke-dasharray="5,3"/>
            <text x="61" y="45" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#C5221F">IMG_7030</text>
            <text x="61" y="63" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">Tembok kosong</text>
            <text x="61" y="79" text-anchor="middle" font-family="Roboto, Arial" font-size="9" fill="#C5221F">(0 figurin)</text>
            <text x="135" y="58" text-anchor="middle" font-size="16" font-weight="700" fill="#C5221F">&rarr;</text>
            <rect x="154" y="16" width="120" height="74" rx="10" fill="#FCE8E6" stroke="#C5221F" stroke-width="1.6"/>
            <text x="214" y="45" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#C5221F">EXCLUDED LOG</text>
            <text x="214" y="63" text-anchor="middle" font-family="Roboto, Arial" font-size="9" fill="#202124">Dikarantina &amp; dicatat</text>
            <text x="214" y="77" text-anchor="middle" font-family="Roboto, Arial" font-size="9" fill="#137333">Sisa {n_tot} foto valid!</text>
          </svg>
          <div style="background:#FFF; border-radius:8px; padding:8px 10px; font-size:10.8px; border:1px solid #F6AEA9;">
            <strong>Aturan Label Hygiene:</strong> Jangan memaksakan label pada foto kosong; karantina &amp; catat resmi di <code>ready_to_train.json</code>.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S10 · FASE 2.3 INVENTARIS DATASET BERSIH (343 FOTO VALID)
    # =========================================================================
    cls_cards = "".join(
        f'<div class="card" style="padding:8px; text-align:center; display:flex; flex-direction:column; gap:4px;">'
        f'<img src="assets/P06/thumb_{c}.jpg" alt="{lbl}" style="width:100%; height:102px; object-fit:cover; border-radius:8px; border:1px solid #DADCE0;"/>'
        f'<div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124;">{lbl}</div>'
        f'<div style="font-family:var(--font-code); font-size:10.3px; color:#1A73E8; font-weight:700;">{by_cls[c]} foto</div>'
        f'</div>'
        for c, lbl in zip(d["classes"], d["class_labels"])
    )
    slides.append(f"""
    <section class="slide" data-title="2.3 Inventaris Dataset Frozen Final (343 Foto Valid)" data-notes="Alokasi waktu: 5.0 menit. Memaparkan profil kuantitatif lengkap 343 foto valid: keseimbangan 5 kelas (65-76 foto/kelas), rasio Polos (244 / 71.1%) vs Ramai (99 / 28.9%), dan matriks kelas x kondisi." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 2.3 &middot; INVENTARIS DATASET BERSIH</div>
        <h2>Profil <span class="hl-blue">Dataset Frozen Final</span> ({n_tot} Foto &middot; {n_sesi} Sesi)</h2>
        <p class="lead">Kelima karakter memiliki distribusi sangat seimbang (<code>65&ndash;76</code> foto/kelas), dengan komposisi kondisi <strong>{cond['polos']} Polos ({round(100*cond['polos']/n_tot,1)}%)</strong> dan <strong>{cond['ramai']} Ramai ({round(100*cond['ramai']/n_tot,1)}%)</strong>.</p>
      </div>
      <div style="display:grid; grid-template-columns:1.15fr 0.85fr; gap:14px; flex:1; min-height:0; margin-top:8px; align-items:stretch;">
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:8px;">
            {cls_cards}
          </div>
          <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:8px;">
            <div class="card tint-blue" style="padding:9px; text-align:center;">
              <div style="font-family:var(--font-title); font-size:19px; font-weight:700; color:#1A73E8;">{n_tot}</div>
              <div style="font-size:10.2px; color:#3C4043;">Foto Valid</div>
            </div>
            <div class="card tint-green" style="padding:9px; text-align:center;">
              <div style="font-family:var(--font-title); font-size:19px; font-weight:700; color:#137333;">{audit['corrupt']}</div>
              <div style="font-size:10.2px; color:#3C4043;">Corrupt</div>
            </div>
            <div class="card tint-green" style="padding:9px; text-align:center;">
              <div style="font-family:var(--font-title); font-size:19px; font-weight:700; color:#137333;">{audit['duplicates']}</div>
              <div style="font-size:10.2px; color:#3C4043;">Duplikat</div>
            </div>
            <div class="card tint-yellow" style="padding:9px; text-align:center;">
              <div style="font-family:var(--font-title); font-size:19px; font-weight:700; color:#B06000;">{n_sesi}</div>
              <div style="font-size:10.2px; color:#3C4043;">Sesi Foto</div>
            </div>
          </div>
          <div class="card" style="display:block; padding:8px 12px; font-size:11px; background:#F8F9FA;">
            <strong>Catatan Keseimbangan:</strong> Kelas cukup seimbang (<em>max/min ratio</em> = <code>1.17&times;</code>), namun latar <strong>Ramai</strong> hanya <code>28.9%</code> &rarr; butuh <em>Stratified Split</em> &amp; augmentasi pencahayaan!
          </div>
        </div>
        <div class="card" style="padding:10px; display:flex; flex-direction:column; justify-content:center; align-items:center;">
          <img src="assets/P06/ho_step2_annotation.png" alt="Matriks Kelas x Kondisi" style="width:100%; max-height:275px; object-fit:contain;"/>
          <div style="font-size:10.3px; color:#5F6368; margin-top:4px; text-align:center;">Sebaran nyata <code>label_id (0&ndash;4) &times; kondisi</code> pada {n_tot} foto valid.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S11 · FASE 2.4 DATA ANALYTICS / EDA KUANTITATIF (POLOS VS RAMAI)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.4 Exploratory Data Analysis (EDA) — Polos vs Ramai" data-notes="Alokasi waktu: 5.0 menit. Membedah statistik visual EDA khusus pada Train Set (221 foto): Brightness foto Ramai turun -53.0 poin, Contrast melonjak, dan Canny Edge Density 1.28x lebih ramai dibanding Polos." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 2.4 &middot; DATA ANALYTICS (EDA KUANTITATIF)</div>
        <h2>Analisis Karakteristik Visual: <span class="hl-blue">Polos</span> vs <span class="hl-red">Ramai</span></h2>
        <p class="lead">Mengukur tiga indikator obyektif citra (<strong>Brightness</strong>, <strong>Contrast</strong>, &amp; <strong>Canny Edge Density</strong>) pada <code>{eda['n_train']}</code> foto Train Set (bebas intip Test Vault).</p>
      </div>
      <div class="card" style="padding:10px; flex:1; min-height:0; margin-top:8px; display:flex; align-items:center; justify-content:center;">
        <img src="assets/P06/01_eda_polos_vs_ramai.png" alt="EDA Polos vs Ramai" style="width:100%; max-height:282px; object-fit:contain;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:8px;">
        <div class="card tint-blue" style="display:block; padding:9px 12px; font-size:11.2px;">
          <strong>1. Brightness Anjlok -{eda['brightness_drop']} poin:</strong><br/>Polos <code>{eda['polos']['brightness_mean']}</code> &rarr; Ramai <code>{eda['ramai']['brightness_mean']}</code> (jauh lebih redup).
        </div>
        <div class="card tint-yellow" style="display:block; padding:9px 12px; font-size:11.2px;">
          <strong>2. Contrast Naik Tajam:</strong><br/>Polos <code>{eda['polos']['contrast_mean']}</code> &rarr; Ramai <code>{eda['ramai']['contrast_mean']}</code> (bayangan &amp; pantulan keras).
        </div>
        <div class="card tint-red" style="display:block; padding:9px 12px; font-size:11.2px;">
          <strong>3. Edge Density {eda['edge_ratio']}&times; Lebih Padat:</strong><br/>Polos <code>{eda['polos']['edge_mean']}</code> &rarr; Ramai <code>{eda['ramai']['edge_mean']}</code> (penuh tepi latar pengecoh).
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S12 · FASE 2.5 BUKTI VISUAL EDA (PETA TEPI CANNY & HIPOTESIS)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.5 Bukti Visual EDA — Peta Tepi Canny &amp; Hipotesis Strategi" data-notes="Alokasi waktu: 5.0 menit. Memperlihatkan foto asli Polos vs Ramai berdampingan dengan peta Canny Edge sehingga terlihat langsung alasan ilmiah strategi Processing & Augmentation di Fase 3." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 2.5 &middot; BUKTI VISUAL EDA &amp; HIPOTESIS</div>
        <h2>Peta Tepi <span class="hl-red">Canny Edge</span>: Apa yang Dilihat Mata CNN?</h2>
        <p class="lead">Pada kondisi <strong>Ramai</strong>, garis latar belakang bersaing keras dengan siluet karakter &mdash; temuan ini langsung mengarahkan desain <strong>Fase 3</strong>.</p>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-blue" style="padding:13px; display:flex; flex-direction:column; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue">SAMPEL POLOS</span>
            <code style="font-size:10.5px;">Bright {proc['polos_meta']['brightness']} &middot; Edge {proc['polos_meta']['edge_density']}</code>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:8px 0;">
            <div style="text-align:center;">
              <img src="assets/P06/proc_polos_letterbox.jpg" alt="Elsa Polos" style="width:100%; height:166px; object-fit:contain; background:#FFF; border-radius:10px; border:1.5px solid #4285F4;"/>
              <div style="font-size:10.5px; color:#3C4043; margin-top:4px;">Foto Letterbox Polos</div>
            </div>
            <div style="text-align:center;">
              <img src="assets/P06/proc_polos_canny.jpg" alt="Canny Polos" style="width:100%; height:166px; object-fit:contain; background:#181E2C; border-radius:10px; border:1.5px solid #4285F4;"/>
              <div style="font-size:10.5px; color:#3C4043; margin-top:4px;">Peta Tepi Canny (Bersih)</div>
            </div>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:7px 10px; font-size:11px;"><strong>Temuan:</strong> Garis kuning terfokus rapi pada bentuk figurin Elsa &rarr; rasio <em>signal-to-noise</em> tinggi.</div>
        </div>
        <div class="card tint-red" style="padding:13px; display:flex; flex-direction:column; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill red">SAMPEL RAMAI</span>
            <code style="font-size:10.5px;">Bright {proc['ramai_meta']['brightness']} &middot; Edge {proc['ramai_meta']['edge_density']}</code>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:8px 0;">
            <div style="text-align:center;">
              <img src="assets/P06/proc_ramai_letterbox.jpg" alt="Elsa Ramai" style="width:100%; height:166px; object-fit:contain; background:#FFF; border-radius:10px; border:1.5px solid #EA4335;"/>
              <div style="font-size:10.5px; color:#3C4043; margin-top:4px;">Foto Letterbox Ramai</div>
            </div>
            <div style="text-align:center;">
              <img src="assets/P06/proc_ramai_canny.jpg" alt="Canny Ramai" style="width:100%; height:166px; object-fit:contain; background:#181E2C; border-radius:10px; border:1.5px solid #EA4335;"/>
              <div style="font-size:10.5px; color:#3C4043; margin-top:4px;">Peta Tepi Canny (Padat Garis!)</div>
            </div>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:7px 10px; font-size:11px;"><strong>Implikasi Fase 3:</strong> Wajib jaga proporsi via <strong>Letterbox</strong> + latih ketahanan lewat <strong>Augmentasi Brightness/Contrast/Zoom</strong>!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S13 · PEMBATAS FASE 3 CRISP-DM: DATA PREPARATION (READY TO TRAIN)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-green",
            kicker="CRISP-DM &middot; FASE 3 DARI 6 (INTI HALF PROJECT)",
            title="Data Preparation: Ready to Train",
            description="Menjalankan 5 langkah rekayasa data berurutan anti-leakage hingga menghasilkan folder fisik dataset-final/ dan pipeline tf.data yang siap masuk model.fit().",
            chips=[
                ("3.1–3.3", "Anti-Leakage Split", f"Stratified Group Split ({sp['train']['total']}/{sp['val']['total']}/{sp['test']['total']}) · 0 sesi bocor"),
                ("3.4–3.5", "Data Processing", "Letterbox 224×224, float32 [0,1] &amp; Train-only RGB Mean/Std"),
                ("3.6–3.7", "Data Augmentation", "5 layer aman khusus Train Set (Val &amp; Test 0% augmentasi)"),
                ("3.8–3.9", "Packaging dataset-final/", "Folder fisik, CSV/JSON manifest &amp; verifikasi 1 batch tf.data"),
            ],
            footer_label=footer,
            data_title="Fase 3 CRISP-DM — Data Preparation",
            notes="Alokasi waktu: 5.0 menit. Pembatas Fase 3 CRISP-DM: Data Preparation menuju dataset-final/ Ready to Train.",
        )
    )

    # =========================================================================
    # S14 · FASE 3.1 ARSITEKTUR URUTAN ANTI-LEAKAGE
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.1 Arsitektur Urutan Anti-Leakage di Fase 3" data-notes="Alokasi waktu: 5.0 menit. Menjelaskan aturan ketat urutan rekayasa data: Data Splitting dilakukan pertama agar statistik Processing dan variasi Augmentation tidak pernah membocorkan informasi Test Vault." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 3.1 &middot; ARSITEKTUR PIPELINE ANTI-LEAKAGE</div>
        <h2>Urutan Mutlak Fase 3: <span class="hl-red">Split Dulu</span>, Baru <span class="hl-green">Process &amp; Augment</span></h2>
        <p class="lead">Membalik urutan (augmentasi atau hitung normalisasi sebelum split) adalah penyebab utama <strong>Data Leakage</strong> yang membuat evaluasi menipu.</p>
      </div>
      <div style="display:flex; flex-direction:column; gap:14px; flex:1; min-height:0; margin-top:10px; justify-content:center;">
        <div class="card tint-red" style="padding:14px 16px; border:1.6px solid #EA4335;">
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F; margin-bottom:8px;">&#10005; ANTI-PATTERN (BOCOR &mdash; HINDARI DI PROYEK NYATA!)</div>
          <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; font-size:11.5px; font-weight:700;">
            <div style="flex:1; background:#FFF; border:1px solid #EA4335; border-radius:9px; padding:10px; text-align:center;">343 Foto Gabungan</div>
            <span style="color:#C5221F; font-size:16px;">&rarr;</span>
            <div style="flex:1.2; background:#FFF; border:1px solid #EA4335; border-radius:9px; padding:10px; text-align:center; color:#C5221F;">Hitung Mean/Std Global &amp; Augmentasi</div>
            <span style="color:#C5221F; font-size:16px;">&rarr;</span>
            <div style="flex:1; background:#FFF; border:1px solid #EA4335; border-radius:9px; padding:10px; text-align:center;">Baru Split Train/Val/Test</div>
            <span style="color:#C5221F; font-size:16px;">&rarr;</span>
            <div style="flex:1.1; background:#FCE8E6; border:1.5px solid #C5221F; border-radius:9px; padding:10px; text-align:center; color:#C5221F;">Kembaran Test Masuk Train!</div>
          </div>
        </div>
        <div class="card tint-green" style="padding:16px; border:2px solid #34A853;">
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333; margin-bottom:10px;">&#10003; ARSITEKTUR STANDAR HALF PROJECT (CRISP-DM FASE 3)</div>
          <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; font-size:11.3px; font-weight:700;">
            <div style="flex:1; background:#FFF; border:1.5px solid #34A853; border-radius:9px; padding:10px; text-align:center;"><div style="color:#137333;">1. Group Split</div><div style="font-weight:400; font-size:10px; color:#5F6368; margin-top:2px;">Kunci Test Vault</div></div>
            <span style="color:#137333; font-size:16px;">&rarr;</span>
            <div style="flex:1; background:#FFF; border:1.5px solid #34A853; border-radius:9px; padding:10px; text-align:center;"><div style="color:#137333;">2. Train EDA</div><div style="font-weight:400; font-size:10px; color:#5F6368; margin-top:2px;">221 foto saja</div></div>
            <span style="color:#137333; font-size:16px;">&rarr;</span>
            <div style="flex:1; background:#FFF; border:1.5px solid #34A853; border-radius:9px; padding:10px; text-align:center;"><div style="color:#137333;">3. Processing</div><div style="font-weight:400; font-size:10px; color:#5F6368; margin-top:2px;">Letterbox &amp; Norm</div></div>
            <span style="color:#137333; font-size:16px;">&rarr;</span>
            <div style="flex:1; background:#FFF; border:1.5px solid #34A853; border-radius:9px; padding:10px; text-align:center;"><div style="color:#137333;">4. Augmentasi</div><div style="font-weight:400; font-size:10px; color:#5F6368; margin-top:2px;">Train Only (0% V/T)</div></div>
            <span style="color:#137333; font-size:16px;">&rarr;</span>
            <div style="flex:1; background:#E6F4EA; border:1.8px solid #137333; border-radius:9px; padding:10px; text-align:center;"><div style="color:#137333;">5. dataset-final/</div><div style="font-weight:400; font-size:10px; color:#137333; margin-top:2px;">Ready to Train!</div></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S15 · FASE 3.2 DATA SPLITTING — BUKTI LEAKAGE RANDOM VS GROUP SPLIT
    # =========================================================================
    tr_s = sp["train"]["sessions"]
    va_s = sp["val"]["sessions"]
    te_s = sp["test"]["sessions"]
    all_s = tr_s + va_s + te_s
    svg_nodes = []
    for i, sname in enumerate(all_s):
        col = 0 if i < 7 else 1
        row = i if i < 7 else i - 7
        x = 8 if col == 0 else 112
        y = 28 + row * 28
        in_tr = sname in tr_s
        in_va = sname in va_s
        fill = "#E8F0FE" if in_tr else ("#FEF7E0" if in_va else "#E6F4EA")
        stroke = "#4285F4" if in_tr else ("#FBBC04" if in_va else "#34A853")
        ty = 64 if in_tr else (138 if in_va else 204)
        short = sname.replace("_terang", "").replace("_gelap", "_g")[:11]
        svg_nodes.append(f'<rect x="{x}" y="{y}" width="96" height="22" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
        svg_nodes.append(f'<text x="{x+48}" y="{y+14}" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8" font-weight="700" fill="#202124">{short}</text>')
        svg_nodes.append(f'<path d="M {x+96} {y+11} C 245 {y+11}, 255 {ty}, 288 {ty}" fill="none" stroke="{stroke}" stroke-width="1.4" opacity="0.78"/>')

    slides.append(f"""
    <section class="slide" data-title="3.2 Data Splitting — Stratified Group Split vs Random Split" data-notes="Alokasi waktu: 5.0 menit. Bukti nyata kenapa Naive Random Split membocorkan 13/13 sesi (100%) karena foto berjarak detik dari sesi yang sama tersebar lintas wadah, sedangkan Stratified Group Split mengunci 13 sesi eksklusif dengan 0 overlap." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 3.2 &middot; ANTI-LEAKAGE DATA SPLITTING</div>
        <h2>Kenapa Wajib <span class="hl-green">Stratified Group Split</span> (Bukan <span class="hl-red">Random Split</span>)?</h2>
        <p class="lead">Pada Dataset Frozen Final, <em>Naive Random Split</em> membocorkan <strong>{rnd['leaked_any_sessions']}/{rnd['total_sessions']} sesi ({rnd['leaked_pct']}%)</strong> antar Train, Val, dan Test!</p>
      </div>
      <div style="display:grid; grid-template-columns:0.88fr 1.12fr; gap:14px; flex:1; min-height:0; margin-top:8px;">
        <div class="card tint-red" style="padding:12px; display:flex; flex-direction:column; justify-content:space-between;">
          <span class="pill red" style="align-self:flex-start;">CONTOH 2 FOTO &middot; 1 SESI ({same_p['sesi']})</span>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; margin:6px 0;">
            <div style="text-align:center; background:#FFF; border-radius:10px; padding:6px; border:1px solid #F6AEA9;">
              <img src="{same_p['img1']}" alt="Foto 1" style="width:126px; height:126px; object-fit:cover; border-radius:7px;"/>
              <div style="font-family:var(--font-code); font-size:9.8px; font-weight:700; margin-top:4px;">{same_p['file1']}</div>
            </div>
            <div style="text-align:center; background:#FFF; border-radius:10px; padding:6px; border:1px solid #F6AEA9;">
              <img src="{same_p['img2']}" alt="Foto 2" style="width:126px; height:126px; object-fit:cover; border-radius:7px;"/>
              <div style="font-family:var(--font-code); font-size:9.8px; font-weight:700; margin-top:4px;">{same_p['file2']}</div>
            </div>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:8px 10px; font-size:10.8px; border:1px solid #F6AEA9;">
            <strong>Risiko Random Split:</strong> Jarak ambil hanya ~11 detik (latar &amp; bayangan identik). Jika terpisah ke Train &amp; Test, model menghafal latar!
          </div>
        </div>
        <div class="card" style="padding:12px; display:flex; flex-direction:column; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#137333;">Pemetaan Resmi Stratified Group Split (<code>SEED=42</code>)</span>
            <span class="gate-pill gate-ok">&#10003; 0/{n_sesi} Sesi Bocor</span>
          </div>
          <svg viewBox="0 0 470 240" style="width:100%; max-height:230px; height:auto;">
            <text x="108" y="16" text-anchor="middle" font-family="Poppins, Arial" font-size="10" font-weight="700" fill="#202124">13 Sesi Eksklusif</text>
            <text x="374" y="16" text-anchor="middle" font-family="Poppins, Arial" font-size="10" font-weight="700" fill="#202124">3 Wadah Split Resmi</text>
            <rect x="288" y="28" width="174" height="68" rx="10" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
            <text x="375" y="56" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#1A73E8">TRAIN ({sp['train']['total']} foto)</text>
            <text x="375" y="74" text-anchor="middle" font-family="Roboto, Arial" font-size="9.2" fill="#3C4043">{len(tr_s)} sesi &middot; 5 kelas &middot; Polos/Ramai</text>
            <rect x="288" y="108" width="174" height="56" rx="10" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>
            <text x="375" y="132" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#B06000">VAL ({sp['val']['total']} foto)</text>
            <text x="375" y="149" text-anchor="middle" font-family="Roboto, Arial" font-size="9.2" fill="#3C4043">{len(va_s)} sesi eksklusif &middot; 0 overlap</text>
            <rect x="288" y="176" width="174" height="56" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
            <text x="375" y="200" text-anchor="middle" font-family="Poppins, Arial" font-size="11" font-weight="700" fill="#137333">TEST ({sp['test']['total']} foto)</text>
            <text x="375" y="217" text-anchor="middle" font-family="Roboto, Arial" font-size="9.2" fill="#3C4043">{len(te_s)} sesi eksklusif &middot; Vault 1&times;</text>
            {"".join(svg_nodes)}
          </svg>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S16 · FASE 3.3 KOMPOSISI RESMI 3 WADAH SPLIT (TRAIN / VAL / TEST)
    # =========================================================================
    def _wadah_card(key: str, title: str, role: str, color: str, tint: str, border: str) -> str:
        s_m = sp[key]
        th = sp_th[key]
        return f"""
        <div class="card {tint}" style="padding:12px; border:1.5px solid {border}; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="font-family:var(--font-title); font-size:14px; font-weight:700; color:{color};">{title}</span>
              <span style="font-family:var(--font-code); font-size:12px; font-weight:700; color:{color};">{s_m['total']} ({s_m['pct']}%)</span>
            </div>
            <div style="font-size:10.6px; color:#5F6368; margin-top:2px;">{role}</div>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; margin:8px 0;">
            <div style="text-align:center; background:#FFF; border-radius:9px; padding:5px; border:1px solid #DADCE0;">
              <img src="{th['polos_img']}" alt="Polos" style="width:100%; height:92px; object-fit:cover; border-radius:6px;"/>
              <div style="font-size:9.2px; font-family:var(--font-code); margin-top:3px; color:#1A73E8;">Polos ({s_m['polos']})</div>
            </div>
            <div style="text-align:center; background:#FFF; border-radius:9px; padding:5px; border:1px solid #DADCE0;">
              <img src="{th['ramai_img']}" alt="Ramai" style="width:100%; height:92px; object-fit:cover; border-radius:6px;"/>
              <div style="font-size:9.2px; font-family:var(--font-code); margin-top:3px; color:#C5221F;">Ramai ({s_m['ramai']})</div>
            </div>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:7px 9px; font-size:10.3px; color:#202124; border:1px solid #E0E3E7;">
            <strong>{len(s_m['sessions'])} Sesi Eksklusif</strong> &middot; 5/5 karakter lengkap
          </div>
        </div>
        """

    slides.append(f"""
    <section class="slide" data-title="3.3 Komposisi Resmi 3 Wadah Split (Train / Val / Test)" data-notes="Alokasi waktu: 5.0 menit. Memaparkan komposisi resmi hasil Stratified Group Split yang tersimpan di dataset-final/split_log.csv: Train 221, Val 62, Test 60 dengan 0 overlap sesi & 0 overlap hash." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 3.3 &middot; HASIL RESMI DATA SPLITTING</div>
        <h2>Komposisi 3 Wadah: <span class="hl-blue">Train</span>, <span class="hl-yellow">Validation</span> &amp; <span class="hl-green">Test Vault</span></h2>
        <p class="lead">Tercatat permanen di <code>dataset-final/split_log.csv</code> (<code>SEED = 42</code>) untuk menjamin reproduksi eksperimen 100%.</p>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:12px; flex:1; min-height:0; margin-top:10px;">
        {_wadah_card("train", "1. TRAIN SET", "Latih bobot model, sumber EDA/stats &amp; augmentasi", "#1A73E8", "tint-blue", "#4285F4")}
        {_wadah_card("val", "2. VALIDATION SET", "Seleksi Hyperparameters, EarlyStopping &amp; Checkpoint", "#B06000", "tint-yellow", "#FBBC04")}
        {_wadah_card("test", "3. TEST VAULT", "Terkunci rapat &mdash; dibuka tepat 1&times; di Fase 5 Evaluation", "#137333", "tint-green", "#34A853")}
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; background:#F8F9FA; border:1px solid #DADCE0; border-radius:11px; padding:9px 14px; margin-top:10px; font-size:11.3px;">
        <span><strong>Audit Kontrak Split:</strong> <code>overlap_sesi = 0</code> &middot; <code>overlap_hash = 0</code> &middot; <code>Train+Val+Test = {n_tot}</code></span>
        <span class="gate-pill gate-ok">&#10003; GATE 3 LOLOS</span>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S17 · FASE 3.4 DATA PROCESSING — STRETCH VS LETTERBOX 224x224
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.4 Data Processing — Stretch vs Letterbox 224x224" data-notes="Alokasi waktu: 5.0 menit. Bukti visual pemilihan Letterbox Padding 224x224 (ImageOps.pad dengan warna tepi netral 215,215,215) untuk menjaga proporsi 3:4 figurin Frozen tanpa gepeng." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 3.4 &middot; DATA PROCESSING (STANDARISASI DIMENSI)</div>
        <h2>Standarisasi Dimensi: <span class="hl-green">Letterbox 224&times;224</span> vs <span class="hl-red">Stretch</span></h2>
        <p class="lead">Foto kamera HP memiliki rasio <strong>3:4 portrait (<code>567&times;768</code>)</strong>, sedangkan tensor input CNN standar berbentuk <strong>1:1 persegi (<code>224&times;224</code>)</strong>.</p>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:12px; display:flex; flex-direction:column; align-items:center; justify-content:space-between; text-align:center;">
          <span class="pill blue">1. FOTO ASLI (3:4)</span>
          <img src="assets/P06/proc_polos_orig.jpg" alt="Asli" style="height:192px; object-fit:contain; border-radius:10px; border:1.5px solid #DADCE0;"/>
          <div style="font-size:11.2px; color:#3C4043;"><strong><code>567 &times; 768</code></strong><br/>Proporsi asli, belum persegi seragam.</div>
        </div>
        <div class="card tint-red" style="padding:12px; display:flex; flex-direction:column; align-items:center; justify-content:space-between; text-align:center; border:1.5px solid #EA4335;">
          <span class="pill red">2. STRETCH 224&times;224 &#10005;</span>
          <img src="assets/P06/proc_polos_stretch.jpg" alt="Stretch" style="height:192px; width:192px; object-fit:cover; border-radius:10px; border:2px solid #EA4335;"/>
          <div style="font-size:11.2px; color:#C5221F;"><strong><code>img.resize((224,224))</code></strong><br/>Distorsi geometris: tubuh Elsa melebar gepeng!</div>
        </div>
        <div class="card tint-green" style="padding:12px; display:flex; flex-direction:column; align-items:center; justify-content:space-between; text-align:center; border:1.5px solid #34A853;">
          <span class="pill green">3. LETTERBOX 224&times;224 &#10003;</span>
          <img src="assets/P06/proc_polos_letterbox.jpg" alt="Letterbox" style="height:192px; width:192px; object-fit:cover; border-radius:10px; border:2px solid #34A853;"/>
          <div style="font-size:11.2px; color:#137333;"><strong><code>ImageOps.pad(..., (224,224))</code></strong><br/>Proporsi 100% utuh, tepi netral <code>(215,215,215)</code>!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S18 · FASE 3.5 NORMALISASI PIKSEL & TRAIN-ONLY RGB STATS
    # =========================================================================
    def _mini_grid(mat, color: str, bg: str) -> str:
        cells = "".join(
            f'<div style="background:{bg}; border:1px solid #DADCE0; border-radius:6px; padding:5px 2px; text-align:center; font-family:var(--font-code); font-size:11px; font-weight:700; color:{color};">{v}</div>'
            for row in mat for v in row
        )
        return f'<div style="display:grid; grid-template-columns:repeat(3,1fr); gap:4px; margin:8px 0;">{cells}</div>'

    slides.append(f"""
    <section class="slide" data-title="3.5 Data Processing — Normalisasi &amp; Train-Only RGB Stats" data-notes="Alokasi waktu: 5.0 menit. Memperlihatkan konversi nyata 3x3 piksel Elsa dari uint8 ke float32 [0.0, 1.0] serta hasil statistik RGB Mean/Std yang dihitung eksklusif dari 221 foto Train Set." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 3.5 &middot; NORMALISASI &amp; TRAIN-ONLY STATISTICS</div>
        <h2>Skala Piksel <span class="hl-blue"><code>float32 [0.0, 1.0]</code></span> &amp; Statistik <span class="hl-green">Train-Only</span></h2>
        <p class="lead">Konversi <strong>patch 3&times;3 piksel nyata</strong> gaun Elsa dari nilai kamera mentah ke rentang stabil bagi <em>Gradient Descent</em>.</p>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:12px; margin-top:10px;">
        <div class="card" style="padding:12px;">
          <span class="pill red">MENTAH &middot; uint8 [0..255]</span>
          {_mini_grid(proc['patch_uint8'], '#C5221F', '#FCE8E6')}
          <div style="font-size:10.8px; color:#5F6368;">Skala besar memperlambat &amp; menggoyahkan konvergensi bobot.</div>
        </div>
        <div class="card tint-green" style="padding:12px; border:1.5px solid #34A853;">
          <span class="pill green">STANDAR PROYEK &middot; [0.0, 1.0] &#10003;</span>
          {_mini_grid(proc['patch_01'], '#137333', '#FFFFFF')}
          <div style="font-size:10.8px; color:#137333;"><code>Rescaling(1./255)</code> &rarr; default pipeline <code>tf.data</code> proyek ini.</div>
        </div>
        <div class="card tint-blue" style="padding:12px;">
          <span class="pill blue">OPSI PRETRAINED &middot; [-1, +1]</span>
          {_mini_grid(proc['patch_m11'], '#1A73E8', '#FFFFFF')}
          <div style="font-size:10.8px; color:#3C4043;"><code>preprocess_input</code> &rarr; bila Fase 4 memakai Transfer Learning.</div>
        </div>
      </div>
      <div class="card tint-yellow" style="padding:13px 16px; margin-top:10px; display:grid; grid-template-columns:1.15fr 0.85fr; gap:14px; align-items:center;">
        <div>
          <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#B06000;">Disiplin Anti-Leakage: RGB Mean &amp; Std dari Train Set Saja</div>
          <p style="font-size:11.4px; color:#202124; margin-top:4px;">Statistik warna dihitung murni dari <strong>{sp['train']['total']} foto Train Letterbox</strong> (tanpa menyentuh Val/Test) dan disimpan resmi di <code>dataset-final/ready_to_train.json</code>.</p>
        </div>
        <div style="background:#FFF; border-radius:10px; padding:10px 12px; font-family:var(--font-code); font-size:11px; border:1px solid #FDE293;">
          <div style="color:#5F6368;"># Hasil nyata Train Set (n={sp['train']['total']})</div>
          <div style="color:#1A73E8; font-weight:700; margin-top:3px;">RGB Mean = {proc['train_mean']}</div>
          <div style="color:#137333; font-weight:700; margin-top:2px;">RGB Std  = {proc['train_std']}</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S19 · FASE 3.6 DATA AUGMENTATION AMAN (KHUSUS TRAIN SET)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.6 Data Augmentation Aman (Khusus Train Set)" data-notes="Alokasi waktu: 5.0 menit. Memaparkan 5 layer Data Augmentation Keras yang aman untuk karakter Frozen (menjawab temuan EDA latar Ramai) beserta contoh transformasi ekstrem yang dilarang." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 3.6 &middot; DATA AUGMENTATION (TRAIN-ONLY)</div>
        <h2>Memperkaya <span class="hl-green">Train Set</span> Secara Realistis &amp; Aman</h2>
        <p class="lead">Augmentasi berjalan <em>on-the-fly</em> di GPU/CPU setiap epoch untuk melatih ketahanan terhadap variasi sudut, jarak, &amp; pencahayaan redup.</p>
      </div>
      <div class="card" style="padding:10px; margin-top:8px; text-align:center;">
        <img src="assets/P06/02_augmentation_grid.png" alt="Grid Augmentasi Aman" style="width:100%; max-height:198px; object-fit:contain;"/>
      </div>
      <div style="display:grid; grid-template-columns:1.15fr 0.85fr; gap:12px; margin-top:10px;">
        <div class="card tint-green" style="padding:11px 14px;">
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">5 Layer Keras Resmi Half Project (<code>SEED = 42</code>)</div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:4px 10px; font-size:11px; margin-top:5px;">
            <span>&#10003; <code>RandomFlip("horizontal")</code></span><span>&#10003; <code>RandomRotation(0.08)</code></span>
            <span>&#10003; <code>RandomZoom(0.10)</code></span><span>&#10003; <code>RandomContrast(0.15)</code></span>
            <span>&#10003; <code>RandomBrightness(0.12)</code></span><span style="color:#137333; font-weight:700;">&rarr; Solusi EDA Ramai!</span>
          </div>
        </div>
        <div class="card tint-red" style="padding:11px 14px; display:flex; flex-direction:row; align-items:center; gap:12px;">
          <img src="assets/P06/aug_extreme.jpg" alt="Augmentasi Ekstrem" style="width:76px; height:76px; object-fit:cover; border-radius:9px; border:2px solid #EA4335; flex-shrink:0;"/>
          <div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#C5221F;">Dilarang: Augmentasi Ekstrem</div>
            <p style="font-size:10.6px; color:#202124; margin-top:3px; line-height:1.45;">Flip vertikal, crop terlalu dalam, atau pergeseran warna (<em>Hue</em>) merusak ciri khas figurin Elsa/Anna.</p>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S20 · FASE 3.7 KONTRAK PEMISAHAN PROCESSING VS AUGMENTATION
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.7 Kontrak Pemisahan Processing vs Augmentation" data-notes="Alokasi waktu: 5.0 menit. Mempertegas matriks kontrak perilaku Data Processing (deterministik di semua split) vs Data Augmentation (acak hanya pada Train Set; 0% pada Val dan Test)." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 3.7 &middot; KONTRAK PIPELINE SPLIT</div>
        <h2>Pemisahan Tegas: <span class="hl-blue">Processing</span> vs <span class="hl-green">Augmentation</span></h2>
        <p class="lead">Evaluasi <strong>Validation</strong> &amp; <strong>Test Vault</strong> harus 100% deterministik pada foto dunia nyata tanpa gangguan transformasi acak.</p>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-blue" style="padding:15px; border:1.8px solid #4285F4; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <span class="pill blue">TRAIN SET ({sp['train']['total']} FOTO)</span>
            <h3 style="font-size:16px; color:#1A73E8; margin-top:10px;">Processing + Augmentation</h3>
            <ul style="margin:8px 0 0 18px; font-size:11.6px; line-height:1.6; color:#202124;">
              <li>&#10003; EXIF Transpose &amp; Letterbox <code>224&times;224</code></li>
              <li>&#10003; Normalisasi <code>Rescaling(1./255)</code></li>
              <li>&#10003; <strong>Augmentasi AKTIF</strong> (<code>training=True</code>)</li>
              <li>&#10003; <code>shuffle=True</code> tiap epoch</li>
            </ul>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:8px 10px; font-family:var(--font-code); font-size:10px; color:#1A73E8;">raw_train.map(aug).map(rescale).prefetch()</div>
        </div>
        <div class="card tint-yellow" style="padding:15px; border:1.8px solid #FBBC04; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <span class="pill yellow">VALIDATION SET ({sp['val']['total']} FOTO)</span>
            <h3 style="font-size:16px; color:#B06000; margin-top:10px;">Processing Saja (0% Aug)</h3>
            <ul style="margin:8px 0 0 18px; font-size:11.6px; line-height:1.6; color:#202124;">
              <li>&#10003; EXIF Transpose &amp; Letterbox <code>224&times;224</code></li>
              <li>&#10003; Normalisasi <code>Rescaling(1./255)</code></li>
              <li>&#10005; <strong style="color:#C5221F;">0% Augmentasi</strong> (deterministik!)</li>
              <li>&#10003; <code>shuffle=False</code> + <code>cache()</code></li>
            </ul>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:8px 10px; font-family:var(--font-code); font-size:10px; color:#B06000;">raw_val.map(rescale).cache().prefetch()</div>
        </div>
        <div class="card tint-green" style="padding:15px; border:1.8px solid #34A853; display:flex; flex-direction:column; justify-content:space-between;">
          <div>
            <span class="pill green">TEST VAULT ({sp['test']['total']} FOTO)</span>
            <h3 style="font-size:16px; color:#137333; margin-top:10px;">Processing Saja (0% Aug)</h3>
            <ul style="margin:8px 0 0 18px; font-size:11.6px; line-height:1.6; color:#202124;">
              <li>&#10003; EXIF Transpose &amp; Letterbox <code>224&times;224</code></li>
              <li>&#10003; Normalisasi <code>Rescaling(1./255)</code></li>
              <li>&#10005; <strong style="color:#C5221F;">0% Augmentasi</strong> (foto asli!)</li>
              <li>&#10003; Dibuka tepat <strong>1&times;</strong> di Fase 5 CRISP-DM</li>
            </ul>
          </div>
          <div style="background:#FFF; border-radius:8px; padding:8px 10px; font-family:var(--font-code); font-size:10px; color:#137333;">raw_test.map(rescale).cache().prefetch()</div>
        </div>
      </div>
      <div class="card" style="display:block; padding:9px 14px; font-size:11.3px; background:#F8F9FA; margin-top:10px;">
        <strong>Bukti Otomatis di Kode (<code>half-code-project.ipynb</code>):</strong> <code>assert tf.reduce_max(tf.abs(data_augmentation(x, training=False) - x)) == 0.0</code> &rarr; <strong>LOLOS</strong>!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S21 · FASE 3.8 PACKAGING FISIK DATASET-FINAL/ & READY_TO_TRAIN.JSON
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.8 Packaging dataset-final/ &amp; Manifest ready_to_train.json" data-notes="Alokasi waktu: 5.0 menit. Memaparkan struktur fisik artefak #1 dataset-final/ yang dihasilkan otomatis oleh half-code-project.ipynb beserta kontrak isi ready_to_train.json." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 3.8 &middot; PACKAGING ARTEFAK #1</div>
        <h2>Struktur Fisik <span class="hl-green"><code>dataset-final/</code></span> &amp; <span class="hl-blue"><code>ready_to_train.json</code></span></h2>
        <p class="lead">Seluruh {n_tot} foto <strong>Letterbox 224&times;224</strong> diekspor rapi ke folder baku sehingga Fase 4 (<em>Modeling</em>) tinggal memuat langsung!</p>
      </div>
      <div style="display:grid; grid-template-columns:0.96fr 1.04fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:14px 16px; background:#202124; color:#E8EAED; display:flex; flex-direction:column; justify-content:flex-start; gap:10px;">
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#8AB4F8;">POHON DIREKTORI RESMI dataset-final/</div>
          <pre style="font-family:var(--font-code); font-size:11.5px; line-height:1.64; color:#E8EAED; margin:0;">materials/Half-Project/dataset-final/
├── train/  ({sp['train']['total']} foto · Letterbox 224×224)
│   ├── anna/        ({sp['train']['by_class']['anna']} foto)
│   ├── christoph/   ({sp['train']['by_class']['christoph']} foto)
│   ├── elsa/        ({sp['train']['by_class']['elsa']} foto)
│   ├── olaf/        ({sp['train']['by_class']['olaf']} foto)
│   └── sven/        ({sp['train']['by_class']['sven']} foto)
├── val/    ({sp['val']['total']} foto · 5 subfolder kelas)
├── test/   ({sp['test']['total']} foto · 5 subfolder kelas)
├── metadata_clean.csv   (343 baris + fitur EDA)
├── split_log.csv        (jejak audit + SHA-256)
└── ready_to_train.json  (kontrak resmi Fase 4)</pre>
        </div>
        <div class="card tint-green" style="padding:14px; display:flex; flex-direction:column; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">Kontrak Manifest <code>ready_to_train.json</code></span>
            <span class="gate-pill gate-ok">ready_to_train: true</span>
          </div>
          <pre style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:10px 12px; font-family:var(--font-code); font-size:10.3px; line-height:1.46; color:#202124; margin:6px 0;">{{
  "methodology": "CRISP-DM (Phase 1-3 Completed)",
  "dataset_name": "Dataset Frozen Final",
  "seed": {man['seed']}, "img_size": {man['img_size']}, "batch_size": {man['batch_size']},
  "splits": {{"train": {sp['train']['total']}, "val": {sp['val']['total']}, "test": {sp['test']['total']}}},
  "leakage_audit": {{"overlap_sesi": 0, "overlap_hash": 0}},
  "processing": {{"resize": "letterbox_pad", "range": [0.0, 1.0]}},
  "augmentation": {{"applied_to": ["train"], "val_test": false}},
  "tf_data_batch": {{"shape": {bv['images_shape']}, "dtype": "float32"}}
}}</pre>
          <div style="font-size:11.2px; color:#202124;"><strong>Portabilitas Tinggi:</strong> Total ukuran <code>dataset-final/</code> hanya <strong>3.68 MB</strong> (343 JPG Letterbox + CSV + JSON) sehingga ringan diunggah ke Google Drive / Colab untuk Fase 4!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S22 · FASE 3.9 PIPELINE TF.DATA & VERIFIKASI 1 BATCH SIAP MODEL.FIT()
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.9 Pipeline tf.data &amp; Verifikasi 1 Batch Ready to Train" data-notes="Alokasi waktu: 5.0 menit. Bukti nyata pemuatan ulang dataset-final/ melalui tf.data + prefetch(AUTOTUNE) menghasilkan 1 batch tensor (16, 224, 224, 3) float32 [0.0, 1.0] dan meloloskan seluruh 6 Quality Gates." style="justify-content:space-between;">
      <div>
        <div class="kicker">CRISP-DM FASE 3.9 &middot; PIPELINE TF.DATA &amp; QUALITY GATES</div>
        <h2>Verifikasi <span class="hl-green">1 Batch Nyata</span> Siap Langsung Masuk <code>model.fit()</code></h2>
      </div>
      <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; background:#F8F9FA; border:1px solid #DADCE0; border-radius:11px; padding:8px 12px; margin-top:6px; font-family:var(--font-code); font-size:10.3px;">
        <span class="pill blue">dataset-final/</span><span>&rarr;</span>
        <span class="pill blue">image_dataset_from_directory</span><span>&rarr;</span>
        <span class="pill yellow">Aug (Train)</span><span>&rarr;</span>
        <span class="pill blue">Rescaling(1/255)</span><span>&rarr;</span>
        <span class="pill green">cache + prefetch</span><span>&rarr;</span>
        <span class="pill green">model.fit()!</span>
      </div>
      <div class="card" style="padding:8px; flex:1; min-height:0; margin-top:8px; display:flex; align-items:center; justify-content:center;">
        <img src="assets/P06/03_ready_to_train_batch.png" alt="1 Batch Nyata tf.data" style="width:100%; max-height:245px; object-fit:contain;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(6,1fr); gap:6px; margin-top:8px; text-align:center;">
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; 0 Corrupt</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; 0 Duplikat</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; 0 Sesi Bocor</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; (16,224,224,3)</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; float32 [0,1]</div>
        <div class="gate-pill gate-ok" style="justify-content:center;">&#10003; Val/Test 0% Aug</div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S23 · PANDUAN EKSEKUSI HALF-CODE-PROJECT.IPYNB (STEP-BY-STEP)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Panduan Eksekusi half-code-project.ipynb" data-notes="Alokasi waktu: 5.0 menit. Panduan praktis menjalankan half-code-project.ipynb dari awal sampai akhir (Run All) di lokal maupun Google Colab untuk mereproduksi folder dataset-final/ secara penuh." style="justify-content:space-between;">
      <div>
        <div class="kicker">PANDUAN KODE PROYEK &middot; ARTEFAK #3 (<code>half-code-project.ipynb</code>)</div>
        <h2>Struktur &amp; Cara Menjalankan <span class="hl-blue"><code>half-code-project.ipynb</code></span></h2>
        <p class="lead">Notebook kode bersih tanpa soal latihan/kuis &mdash; cukup jalankan berurutan (<strong>Run All</strong>) untuk memproduksi <code>dataset-final/</code> secara penuh.</p>
      </div>
      <div style="display:grid; grid-template-columns:1.12fr 0.88fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:14px; display:flex; flex-direction:column; justify-content:flex-start; gap:10px;">
          <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#1A73E8;">Peta Blok Kode CRISP-DM di dalam Notebook</div>
          <div style="display:flex; flex-direction:column; gap:10px; font-size:11.6px; flex:1; justify-content:space-between;">
            <div style="padding:10px 12px; background:#F8F9FA; border-radius:9px; border-left:4px solid #5F6368;"><strong>Blok 0 · Setup &amp; Deteksi Path:</strong> Kunci <code>SEED=42</code>, deteksi <code>Frozen final .zip</code> &amp; folder output <code>dataset-final/</code>.</div>
            <div style="padding:10px 12px; background:#E8F0FE; border-radius:9px; border-left:4px solid #4285F4;"><strong>Blok 1 · Business Understanding:</strong> Mencetak kontrak resmi <code>PROJECT_CHARTER</code> &amp; metrik target proyek.</div>
            <div style="padding:10px 12px; background:#FCE8E6; border-radius:9px; border-left:4px solid #EA4335;"><strong>Blok 2 · Data Understanding:</strong> Inspeksi arsip <code>.zip</code>, audit <code>Image.verify()</code> &amp; <code>SHA-256</code>, mapping <code>0..4</code>, karantina <code>IMG_7030</code>, &amp; galeri 5 karakter.</div>
            <div style="padding:10px 12px; background:#E6F4EA; border-radius:9px; border-left:4px solid #34A853;"><strong>Blok 3 · Data Preparation:</strong> Stratified Group Split, Train-only EDA + boxplot, <code>letterbox_224()</code>, Train-only Augmentation, ekspor <code>dataset-final/</code>, &amp; verifikasi batch <code>tf.data</code>.</div>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card" style="padding:13px; background:#202124; color:#E8EAED;">
            <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#81C995; margin-bottom:6px;">SIAP LANGSUNG DIPAKAI DI FASE 4 (MODELING)</div>
            <pre style="font-family:var(--font-code); font-size:10.3px; line-height:1.5; margin:0; color:#E8EAED;"># Di notebook Part 2 (Fase 4 CRISP-DM):
# Cukup muat folder dataset-final/ ini!
train_ds = image_dataset_from_directory(
    "dataset-final/train",
    image_size=(224, 224), batch_size=16)
model.fit(train_ds, validation_data=val_ds)</pre>
          </div>
          <div class="card tint-yellow" style="display:block; padding:12px 14px; font-size:11.2px;">
            <strong>Verifikasi Reproducibility:</strong> Seluruh sel di <code>half-code-project.ipynb</code> sudah dieksekusi penuh dan lolos seluruh <code>assert</code> dengan <strong>0 error</strong> serta menghasilkan langsung folder <code>dataset-final/</code>.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S24 · PENUTUP HALF PROJECT & HANDOFF KE FASE 4-6 CRISP-DM
    # =========================================================================
    slides.append(
        make_closing_slide(
            session_id="Half Project",
            status_badge="&#10003; CRISP-DM Fase 1–3 Tuntas — dataset-final/ Ready to Train!",
            headline_html='Pondasi <span class="hl-blue">CRISP-DM</span> Selesai: <span class="hl-green"><code>dataset-final/</code></span> Bersih, Bebas Leakage, &amp; Siap Masuk <span class="hl-red">Fase 4 Modeling</span>!',
            subtext_html=(
                f'Ketiga artefak Half Project kini lengkap dan terverifikasi pada <strong>Dataset Frozen Final ({n_tot} foto valid)</strong>: '
                f'<strong><code>dataset-final/</code></strong> (<code>{sp["train"]["total"]}/{sp["val"]["total"]}/{sp["test"]["total"]}</code> Letterbox <code>224&times;224</code> + manifest JSON), '
                f'<strong><code>half-guideline-project.pdf</code></strong>, dan <strong><code>half-code-project.ipynb</code></strong>. '
                f'Tahap selanjutnya (<strong style="color:#1A73E8;">Part 2 · CRISP-DM Fase 4&ndash;6</strong>): <em>Modeling (CNN &amp; Transfer Learning), Evaluation (Test Vault 1&times; &amp; Grad-CAM), &amp; Deployment</em>!'
                f'<div style="display:flex; flex-wrap:wrap; justify-content:center; gap:8px; margin-top:16px;">'
                f'<span class="pill green">&#10003; dataset-final/ Ready</span>'
                f'<span class="pill red">&#10003; half-guideline-project.pdf</span>'
                f'<span class="pill blue">&#10003; half-code-project.ipynb</span>'
                f'</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 5.0 menit. Penutup dokumen panduan Half Project (CRISP-DM Fase 1-3) dan serah-terima artefak ke Part 2 (Fase 4 Modeling, Fase 5 Evaluation, Fase 6 Deployment).",
        )
    )

    return slides
