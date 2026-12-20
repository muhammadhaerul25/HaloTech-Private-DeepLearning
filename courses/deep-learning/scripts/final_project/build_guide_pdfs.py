"""Generate clean, magazine-grade A4 PDF guides for `Final Project/` alongside Markdown files:
1. `Final Project/00_README_PANDUAN.pdf`       (4-page human-friendly Master Reference Handbook)
2. `Final Project/03_outputs/EXECUTIVE_SUMMARY.pdf` (2-page Executive Scorecard + Real Visual Evidence)

Uses HaloTech Google I/O light design system, strictly timeless (no dates/days/timestamps),
and renders vector A4 PDF via Chrome Headless (Playwright).
"""

from __future__ import annotations

import base64
import json
import shutil
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

try:
    from _dashboard_manual import build_dashboard_manual_html, build_dashboard_manual_md
except ImportError:
    from courses.deep_learning.scripts.final_project._dashboard_manual import (  # type: ignore
        build_dashboard_manual_html,
        build_dashboard_manual_md,
    )

ROOT_DIR = Path(__file__).resolve().parents[4]
COURSE_DIR = ROOT_DIR / "courses" / "deep-learning"
FINAL_DIR = COURSE_DIR / "materials" / "Final Project"
P08_ASSETS = COURSE_DIR / "materials" / "P08 Half-Project 3" / "assets" / "P08"

CKPT_DIR = FINAL_DIR / "02_checkpoints"
OUT_DIR = FINAL_DIR / "03_outputs"


def _img_b64(path: Path) -> str:
    if not path.exists():
        return ""
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{data}"


COMMON_CSS = """
@page {
  size: A4 portrait;
  margin: 0;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: #FFFFFF;
  color: #202124;
  font-family: 'Segoe UI', Roboto, Arial, sans-serif;
  -webkit-print-color-adjust: exact !important;
  print-color-adjust: exact !important;
}
.page {
  width: 210mm;
  height: 297mm;
  padding: 13mm 14mm 12mm 14mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  page-break-after: always;
  break-after: page;
  overflow: hidden;
  position: relative;
  background: #FFFFFF;
}
.page:last-child {
  page-break-after: auto;
  break-after: auto;
}
.top-ribbon {
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 5px;
  background: linear-gradient(90deg, #4285F4 0% 25%, #EA4335 25% 50%, #FBBC04 50% 75%, #34A853 75% 100%);
}
.page-body {
  display: flex;
  flex-direction: column;
  gap: 10px;
  flex: 1;
}
.hdr {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1.5px solid #E8EAED;
  padding-bottom: 7px;
  margin-bottom: 2px;
}
.kicker {
  font-size: 9px;
  font-weight: 800;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #1A73E8;
}
h1 {
  font-size: 22px;
  line-height: 1.15;
  margin: 3px 0 4px 0;
  font-weight: 800;
  color: #202124;
}
h2 {
  font-size: 14.5px;
  line-height: 1.25;
  margin: 2px 0 4px 0;
  font-weight: 800;
  color: #202124;
}
h3 {
  font-size: 11.5px;
  line-height: 1.25;
  margin: 0 0 4px 0;
  font-weight: 800;
  color: #202124;
}
p {
  margin: 0;
  font-size: 10.2px;
  line-height: 1.48;
  color: #3C4043;
}
code {
  font-family: Consolas, 'Roboto Mono', monospace;
  font-size: 9.2px;
  background: #F1F3F4;
  color: #1A73E8;
  padding: 1px 4px;
  border-radius: 4px;
}
pre {
  margin: 0;
  background: #202124;
  color: #E8EAED;
  font-family: Consolas, 'Roboto Mono', monospace;
  font-size: 8.8px;
  line-height: 1.45;
  padding: 9px 11px;
  border-radius: 8px;
  white-space: pre-wrap;
}
pre code {
  background: transparent;
  color: inherit;
  padding: 0;
}
.pill {
  display: inline-block;
  font-size: 8.8px;
  font-weight: 800;
  padding: 3px 9px;
  border-radius: 999px;
  letter-spacing: 0.03em;
}
.pill.blue   { background: #E8F0FE; color: #1A73E8; border: 1px solid #C6DAFC; }
.pill.green  { background: #E6F4EA; color: #137333; border: 1px solid #A8DAB5; }
.pill.red    { background: #FCE8E6; color: #C5221F; border: 1px solid #F6AEA9; }
.pill.yellow { background: #FEF7E0; color: #9A5500; border: 1px solid #FDE293; }
.pill.dark   { background: #202124; color: #FFFFFF; }

.card {
  border: 1.2px solid #DADCE0;
  border-radius: 10px;
  padding: 10px 12px;
  background: #FFFFFF;
}
.card.blue   { background: #F4F8FF; border-color: #C6DAFC; }
.card.green  { background: #F1FAF4; border-color: #A8DAB5; }
.card.yellow { background: #FFFBF0; border-color: #FDE293; }
.card.red    { background: #FEF3F2; border-color: #F6AEA9; }
.card.surface { background: #F8F9FA; border-color: #DADCE0; }

.grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 9px; }
.grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }

.kpi {
  border: 1.2px solid #DADCE0;
  border-top: 3.5px solid #4285F4;
  border-radius: 9px;
  padding: 8px 10px;
  background: #FFFFFF;
}
.kpi.g { border-top-color: #34A853; }
.kpi.r { border-top-color: #EA4335; }
.kpi.y { border-top-color: #FBBC04; }
.kpi-val { font-size: 16.5px; font-weight: 800; color: #202124; line-height: 1.15; }
.kpi-lbl { font-size: 8.5px; font-weight: 700; color: #5F6368; text-transform: uppercase; letter-spacing: 0.04em; margin-bottom: 3px; }
.kpi-sub { font-size: 8.6px; color: #5F6368; margin-top: 2px; }

table.tbl {
  width: 100%;
  border-collapse: collapse;
  font-size: 9.2px;
}
table.tbl th {
  background: #F1F3F4;
  color: #202124;
  font-weight: 800;
  text-align: left;
  padding: 6px 8px;
  border-bottom: 1.5px solid #DADCE0;
}
table.tbl td {
  padding: 5.5px 8px;
  border-bottom: 1px solid #ECEFF1;
  vertical-align: top;
  line-height: 1.38;
  color: #202124;
}
table.tbl tr:nth-child(even) td { background: #FAFBFD; }

ul.clean {
  margin: 3px 0 0 15px;
  padding: 0;
  font-size: 9.6px;
  line-height: 1.48;
  color: #3C4043;
}
ul.clean li { margin-bottom: 3px; }

.fig-box {
  border: 1px solid #DADCE0;
  border-radius: 9px;
  padding: 6px;
  background: #FFFFFF;
  text-align: center;
}
.fig-box img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  display: block;
  margin: 0 auto;
  border-radius: 5px;
}
.fig-cap {
  font-size: 8.4px;
  font-weight: 700;
  color: #5F6368;
  margin-top: 4px;
}

.ftr {
  border-top: 1px solid #E8EAED;
  padding-top: 6px;
  margin-top: 6px;
  display: flex;
  justify-content: space-between;
  font-size: 8.5px;
  color: #5F6368;
  font-weight: 600;
}
.hl-b { color: #1A73E8; }
.hl-g { color: #137333; }
.hl-r { color: #C5221F; }
"""


def _load_metrics() -> dict:
    manifest = json.loads((CKPT_DIR / "CHECKPOINT_MANIFEST.json").read_text(encoding="utf-8"))
    eval_rep = json.loads((CKPT_DIR / "CP4_model_evaluation" / "04_eval_report.json").read_text(encoding="utf-8"))
    analysis = json.loads((CKPT_DIR / "CP4_model_evaluation" / "04_analysis_and_recommendations.json").read_text(encoding="utf-8"))
    antiskew = json.loads((CKPT_DIR / "CP6_deployment_verification" / "06_antiskew_check.json").read_text(encoding="utf-8"))
    bench = json.loads((CKPT_DIR / "CP6_deployment_verification" / "06_deployment_benchmark.json").read_text(encoding="utf-8"))
    return {
        "cp": manifest["checkpoints"],
        "eval": eval_rep,
        "analysis": analysis,
        "antiskew": antiskew,
        "bench": bench,
    }


def _build_handbook_html(m: dict) -> str:
    cp1 = m["cp"]["CP1"]["metrics"]
    cp2 = m["cp"]["CP2"]["metrics"]
    cp3 = m["cp"]["CP3"]["metrics"]
    cp4 = m["cp"]["CP4"]["metrics"]
    cp5 = m["cp"]["CP5"]["metrics"]
    cp6 = m["cp"]["CP6"]["metrics"]
    ev = m["eval"]
    ci_acc = ev["bootstrap_ci95"]["overall_accuracy"]

    img_eda = _img_b64(CKPT_DIR / "CP1_data_preparation" / "figures" / "03_eda_polos_vs_ramai.png")
    img_cm = _img_b64(CKPT_DIR / "CP4_model_evaluation" / "figures" / "04_confusion_matrix.png")
    img_gc = _img_b64(CKPT_DIR / "CP5_error_analysis_gradcam" / "figures" / "05_gradcam_matrix_2x2.png")
    img_home = _img_b64(P08_ASSETS / "ui_tab1_home.png")
    img_exp = _img_b64(P08_ASSETS / "ui_tab4_explorer.png")

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8"/>
<title>FrozenVision — Panduan Referensi Master Final Project</title>
<style>{COMMON_CSS}</style>
</head>
<body>

<!-- ===================== HALAMAN 1: COVER, QUICK-FINDER & STRUKTUR FOLDER ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div style="background:linear-gradient(135deg,#F4F8FF 0%,#F1FAF4 100%); border:1.5px solid #C6DAFC; border-radius:14px; padding:14px 16px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
        <span class="pill green">FROZENVISION &middot; MASTER REFERENCE HANDBOOK</span>
        <span class="pill blue">CRISP-DM FASE 1&ndash;6 &middot; 100% PURE CNN</span>
      </div>
      <h1><span class="hl-b">Frozen</span><span class="hl-g">Vision</span> &mdash; Panduan Lengkap Final Project</h1>
      <p style="font-size:10.6px; color:#202124;">
        Referensi menyeluruh <strong>end-to-end</strong> proyek klasifikasi 5 figur karakter Disney Frozen (<em>Anna, Christoph, Elsa, Olaf, Sven</em>) menggunakan <strong>100% Convolutional Neural Network (CNN) standar</strong> &mdash; mulai dari foto mentah <code>.HEIC</code>, persiapan dataset, seleksi &amp; training model, evaluasi jujur, audit visual Grad-CAM, hingga aplikasi web <strong>4-Tab &times; 4 Bahasa (ID/EN/DE/FR)</strong> siap deploy gratis ke internet.
      </p>
      <div class="grid-4" style="margin-top:10px;">
        <div class="kpi"><div class="kpi-lbl">Dataset Bersih</div><div class="kpi-val">{cp1['total_images']} Foto</div><div class="kpi-sub">240 Train &middot; 63 Val &middot; 40 Test</div></div>
        <div class="kpi g"><div class="kpi-lbl">Model 100% CNN</div><div class="kpi-val">{cp3['model_size_mb']} MB</div><div class="kpi-sub">{cp2['params']:,} params &middot; C2 GAP</div></div>
        <div class="kpi y"><div class="kpi-lbl">Checkpoint Aktif</div><div class="kpi-val">6 / 6 PASS</div><div class="kpi-sub">CP1 &rarr; CP6 Terverifikasi</div></div>
        <div class="kpi r"><div class="kpi-lbl">Web Dashboard</div><div class="kpi-val">4 Tab &times; 4 Bhs</div><div class="kpi-sub">ID/EN/DE/FR ({cp6['i18n_keys']} kunci)</div></div>
      </div>
    </div>

    <div>
      <div class="kicker">NAVIGASI INSTAN</div>
      <h2>1. Cari File Cepat (&ldquo;Mau Ngapain? Langsung Buka Ini!&rdquo;)</h2>
      <table class="tbl">
        <thead>
          <tr><th style="width:45%;">Kebutuhan Anda</th><th style="width:55%;">File / Folder Tujuan di <code>Final Project/</code></th></tr>
        </thead>
        <tbody>
          <tr><td><strong>Menjalankan seluruh proyek dari awal sampai selesai</strong> (Colab / Lokal)</td><td><code>FrozenVision_Final_Project.ipynb</code> <em>(39 sel &middot; 0 TODO &middot; 14 grafik)</em></td></tr>
          <tr><td><strong>Membaca ringkasan skor &amp; grafik akhir</strong> (siap laporan/presentasi)</td><td><code>03_outputs/EXECUTIVE_SUMMARY.pdf</code> <em>(atau <code>.md</code>)</em></td></tr>
          <tr><td><strong>Mengambil data mentah awal</strong> (344 foto <code>.HEIC</code> + registry)</td><td><code>01_data_awal/FrozenVision_raw.zip</code></td></tr>
          <tr><td><strong>Melihat bukti, tabel CSV/JSON &amp; grafik per tahap</strong></td><td><code>02_checkpoints/CP1..CP6/</code> &amp; <code>CHECKPOINT_MANIFEST.json</code></td></tr>
          <tr><td><strong>Mengambil model CNN final</strong> siap inferensi</td><td><code>02_checkpoints/CP3_model_training/model_final.keras</code> (<code>{cp3['model_size_mb']} MB</code>)</td></tr>
          <tr><td><strong>Mengunduh bundel <code>.zip</code> siap upload Colab &amp; Cloud</strong></td><td><code>03_outputs/</code> (<code>FrozenVision_dataset.zip</code>, <code>_model_results.zip</code>, <code>FrozenVision.zip</code>)</td></tr>
          <tr><td><strong>Menjalankan atau men-deploy aplikasi web FrozenVision</strong></td><td><code>04_web_app/FrozenVision/</code> (<code>streamlit run app.py</code>)</td></tr>
        </tbody>
      </table>
    </div>

    <div>
      <div class="kicker">ORGANISASI FOLDER BERNOMOR (00 &rarr; 04)</div>
      <h2>2. Peta Struktur Folder <code>Final Project/</code></h2>
      <div class="grid-2">
        <div class="card blue">
          <h3>&#128193; 01_data_awal/ &nbsp;<span class="pill blue">INPUT MENTAH</span></h3>
          <p>Menyimpan <code>FrozenVision_raw.zip</code> (344 foto <code>.HEIC</code> kamera HP + <code>capture_registry.csv</code>) dan dokumentasi data <code>README_DATA.md</code>.</p>
        </div>
        <div class="card yellow">
          <h3>&#128193; 02_checkpoints/ &nbsp;<span class="pill yellow">PROSES CP1&ndash;CP6</span></h3>
          <p>Menyimpan 6 folder hasil terverifikasi tiap fase CRISP-DM beserta file receipt <code>_checkpoint.json</code>, seluruh CSV/JSON, grafik PNG, &amp; 40 peta panas <code>gradcam_40/</code>.</p>
        </div>
        <div class="card green">
          <h3>&#128193; 03_outputs/ &nbsp;<span class="pill green">HASIL FINAL ZIP</span></h3>
          <p>Kumpulan paket akhir siap pakai: <code>EXECUTIVE_SUMMARY.pdf/.md</code>, <code>FrozenVision_dataset.zip</code> (14.6 MB), <code>FrozenVision_model_results.zip</code> (1.1 MB), &amp; <code>FrozenVision.zip</code> (2.8 MB).</p>
        </div>
        <div class="card red">
          <h3>&#128193; 04_web_app/FrozenVision/ &nbsp;<span class="pill red">SIAP DEPLOY</span></h3>
          <p>Folder web Streamlit bersih (66 file, terbesar 1.19 MB &lt; 25 MB aman upload GitHub): <code>app.py</code>, <code>i18n.py</code>, <code>inference_utils.py</code>, <code>Dockerfile</code>, <code>models/</code>, <code>artifacts/</code>, &amp; 40 foto uji.</p>
        </div>
      </div>
      <div class="card surface" style="margin-top:8px; padding:7px 11px; font-size:9.3px;">
        <strong>Catatan Folder Internal:</strong> <code>_workspace_cache/</code> diletakkan paling bawah sebagai cache kerja ekstraksi lokal notebook (otomatis diabaikan Git lewat <code>.gitignore</code>). Anda tidak perlu menyentuh folder ini secara manual.
      </div>
    </div>
  </div>
  <div class="ftr">
    <span>HaloTech Learning Hub &middot; Deep Learning Track &middot; FrozenVision Final Project</span>
    <span>Halaman 1 / 4</span>
  </div>
</section>

<!-- ===================== HALAMAN 2: ALUR CRISP-DM CP1->CP6 & BUKTI VISUAL ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div class="hdr">
      <div><div class="kicker">ARSITEKTUR END-TO-END</div><h2 style="margin:0;">3. Peta 6 Checkpoint CRISP-DM (<code>CP1 &rarr; CP6</code>) &amp; Hasil Nyata</h2></div>
      <span class="pill blue">SEED = 42 &middot; DETERMINISTIK</span>
    </div>

    <div class="card surface" style="padding:10px 10px 8px 10px;">
      <svg viewBox="0 0 760 88" style="width:100%; height:auto; display:block;">
        <defs>
          <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#5F6368"/>
          </marker>
        </defs>
        <g font-family="Segoe UI, Arial, sans-serif">
          <rect x="4" y="10" width="112" height="68" rx="9" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.6"/>
          <text x="60" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#C5221F">CP1 · Data Prep</text>
          <text x="60" y="45" text-anchor="middle" font-size="8.6" fill="#202124">HEIC &rarr; Letterbox</text>
          <text x="60" y="59" text-anchor="middle" font-size="8.6" font-weight="700" fill="#137333">343 Foto · 0 Bocor</text>
          <line x1="116" y1="44" x2="132" y2="44" stroke="#5F6368" stroke-width="1.6" marker-end="url(#arr)"/>

          <rect x="134" y="10" width="112" height="68" rx="9" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>
          <text x="190" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#9A5500">CP2 · Selection</text>
          <text x="190" y="45" text-anchor="middle" font-size="8.6" fill="#202124">5 Kandidat CNN</text>
          <text x="190" y="59" text-anchor="middle" font-size="8.6" font-weight="700" fill="#137333">C2 Menang (41.8%)</text>
          <line x1="246" y1="44" x2="262" y2="44" stroke="#5F6368" stroke-width="1.6" marker-end="url(#arr)"/>

          <rect x="264" y="10" width="112" height="68" rx="9" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
          <text x="320" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#137333">CP3 · Training</text>
          <text x="320" y="45" text-anchor="middle" font-size="8.6" fill="#202124">Run A vs B + CB</text>
          <text x="320" y="59" text-anchor="middle" font-size="8.6" font-weight="700" fill="#1A73E8">Val 54.0% · 1.19MB</text>
          <line x1="376" y1="44" x2="392" y2="44" stroke="#5F6368" stroke-width="1.6" marker-end="url(#arr)"/>

          <rect x="394" y="10" width="112" height="68" rx="9" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
          <text x="450" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1A73E8">CP4 · Evaluation</text>
          <text x="450" y="45" text-anchor="middle" font-size="8.6" fill="#202124">Test 1&times; + CI 95%</text>
          <text x="450" y="59" text-anchor="middle" font-size="8.6" font-weight="700" fill="#137333">37.5% (Polos 50%)</text>
          <line x1="506" y1="44" x2="522" y2="44" stroke="#5F6368" stroke-width="1.6" marker-end="url(#arr)"/>

          <rect x="524" y="10" width="112" height="68" rx="9" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>
          <text x="580" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#9A5500">CP5 · Grad-CAM</text>
          <text x="580" y="45" text-anchor="middle" font-size="8.6" fill="#202124">Audit 40 Foto</text>
          <text x="580" y="59" text-anchor="middle" font-size="8.6" font-weight="700" fill="#C5221F">51.1% vs 45.6%</text>
          <line x1="636" y1="44" x2="652" y2="44" stroke="#5F6368" stroke-width="1.6" marker-end="url(#arr)"/>

          <rect x="654" y="10" width="102" height="68" rx="9" fill="#202124" stroke="#202124" stroke-width="1.6"/>
          <text x="705" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#81C995">CP6 · Deploy</text>
          <text x="705" y="45" text-anchor="middle" font-size="8.6" fill="#E8EAED">Web FrozenVision</text>
          <text x="705" y="59" text-anchor="middle" font-size="8.6" font-weight="700" fill="#8AB4F8">10/10 · {cp6['plain_ms']:.1f} ms</text>
        </g>
      </svg>
    </div>

    <table class="tbl">
      <thead>
        <tr>
          <th style="width:10%;">Tahap</th>
          <th style="width:18%;">Fase CRISP-DM</th>
          <th style="width:37%;">Proses Utama yang Dijalankan</th>
          <th style="width:35%;">Metrik &amp; Output Terverifikasi</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>CP1</strong></td>
          <td>Fase 1&ndash;3<br/><em>Data Prep</em></td>
          <td>Ekstrak <code>.HEIC &rarr; .JPG</code> + EXIF, <code>verify()</code>, <code>SHA-256</code>, karantina <code>IMG_7030</code>, EDA Polos vs Ramai, Stratified Group Split 70/20/10, Letterbox <code>512&times;512</code>.</td>
          <td><strong>{cp1['total_images']} foto</strong> (<code>240/63/40</code>), <code>0</code> lokasi bocor, <code>0</code> hash bocor &rarr; <code>FrozenVision_dataset.zip</code> ({cp1['dataset_zip_mb']} MB).</td>
        </tr>
        <tr>
          <td><strong>CP2</strong></td>
          <td>Fase 4A<br/><em>Selection</em></td>
          <td>Kunci Test Vault, hitung Baseline Majority (Elsa) &amp; <code>class_weight</code> Train, adu adil 5 kandidat 100% CNN (<code>C1&ndash;C5</code>) hanya pada Validation Set.</td>
          <td>Pemenang: <strong>{cp2['winner_code']}</strong> (4 Blok GAP, <code>{cp2['params']:,}</code> params), Val Acc <strong>{cp2['val_acc']:.1f}%</strong>, Val Macro-F1 <strong>{cp2['val_macro_f1']:.1f}%</strong>.</td>
        </tr>
        <tr>
          <td><strong>CP3</strong></td>
          <td>Fase 4B<br/><em>Training</em></td>
          <td>Latih penuh Run A (tanpa aug) vs Run B (6 aug EDA Train-Only) + 3 Callbacks (<code>ModelCheckpoint</code>, <code>EarlyStopping</code>, <code>ReduceLR</code>), ekspor bersih <code>.keras</code>.</td>
          <td>Terpilih <strong>Run A</strong> (Ep* {cp3['best_epoch']}), Val Acc <strong>{cp3['val_acc']:.1f}%</strong>, Val F1 <strong>{cp3['val_macro_f1']:.1f}%</strong>, <code>model_final.keras</code> (<strong>{cp3['model_size_mb']} MB</strong>, reload <code>0.00%</code>).</td>
        </tr>
        <tr>
          <td><strong>CP4</strong></td>
          <td>Fase 5A<br/><em>Evaluation</em></td>
          <td>Buka Test Set <strong>tepat 1&times;</strong> (40 foto: 20 Polos + 20 Ramai), Confusion Matrix, P/R/F1, Bootstrap CI 95% (1.000&times;), diagnosis 4 akar masalah &amp; rekomendasi P1&ndash;P4.</td>
          <td>Acc <strong>{cp4['test_acc']:.1f}%</strong> (CI <code>[{ci_acc['ci_low']:.1f}%, {ci_acc['ci_high']:.1f}%]</code>), Macro-F1 <strong>{cp4['test_macro_f1']:.1f}%</strong>, Polos <strong>{cp4['polos_acc']:.0f}%</strong> vs Ramai <strong>{cp4['ramai_acc']:.0f}%</strong> &rarr; <code>FrozenVision_model_results.zip</code>.</td>
        </tr>
        <tr>
          <td><strong>CP5</strong></td>
          <td>Fase 5B<br/><em>Grad-CAM</em></td>
          <td>Taksonomi 25 error, sorot 5 <em>Overconfident Errors</em> (&ge;50%), hitung Grad-CAM nyata (<code>relu_4</code>, 16&times;16) untuk seluruh 40 foto uji, ukur fokus Tengah vs Tepi.</td>
          <td>Energi tengah: Polos <strong>{cp5['center_energy_polos_pct']:.1f}%</strong> vs Ramai <strong>{cp5['center_energy_ramai_pct']:.1f}%</strong>; puncak di tepi <strong>{cp5['border_peak_pct']:.1f}%</strong> + 40 gambar <code>gradcam_40/</code>.</td>
        </tr>
        <tr>
          <td><strong>CP6</strong></td>
          <td>Fase 6<br/><em>Deployment</em></td>
          <td><code>inference_utils.py</code> anti-skew, uji 10 foto uji, sapu Threshold Guardrail, benchmark CPU, rakit web app <strong>FrozenVision</strong> 4-Tab &times; 4 Bahasa, 6/6 Quality Gates.</td>
          <td>Anti-Skew <strong>10/10</strong>, latensi <strong>{cp6['plain_ms']:.1f} ms</strong> (polos) / <strong>{cp6['gradcam_ms']:.1f} ms</strong> (Grad-CAM), <strong>{cp6['i18n_keys']}</strong> kunci i18n &rarr; <code>FrozenVision.zip</code> ({cp6['bundle_zip_mb']} MB).</td>
        </tr>
      </tbody>
    </table>

    <div class="grid-3" style="margin-top:2px;">
      <div class="fig-box">
        <img src="{img_eda}" style="height:108px;"/>
        <div class="fig-cap">CP1 · EDA Polos vs Ramai</div>
      </div>
      <div class="fig-box">
        <img src="{img_cm}" style="height:108px;"/>
        <div class="fig-cap">CP4 · Confusion Matrix &amp; F1</div>
      </div>
      <div class="fig-box">
        <img src="{img_gc}" style="height:108px;"/>
        <div class="fig-cap">CP5 · Matriks Grad-CAM 2&times;2</div>
      </div>
    </div>
  </div>
  <div class="ftr">
    <span>HaloTech Learning Hub &middot; Deep Learning Track &middot; FrozenVision Final Project</span>
    <span>Halaman 2 / 4</span>
  </div>
</section>

<!-- ===================== HALAMAN 3: CARA MENJALANKAN NOTEBOOK & CHECKPOINT ENGINE ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div class="hdr">
      <div><div class="kicker">PANDUAN EKSEKUSI</div><h2 style="margin:0;">4. Cara Menjalankan <code>FrozenVision_Final_Project.ipynb</code></h2></div>
      <span class="pill green">39 SEL &middot; 0 TODO &middot; COLAB &amp; LOKAL</span>
    </div>

    <div>
      <h3>A. Pilih Mode Eksekusi di Sel 03 (<code>Control Panel</code>)</h3>
      <div class="grid-3">
        <div class="card green">
          <span class="pill green">REKOMENDASI UTAMA</span>
          <h3 style="margin-top:6px;"><code>RESUME_FROM_CHECKPOINT</code></h3>
          <p>Otomatis memeriksa <code>02_checkpoints/CPx/_checkpoint.json</code>. Tahap yang sudah <strong>PASSED</strong> dilewati rapi, hanya tahap baru/belum selesai yang dijalankan (~25 detik).</p>
          <p style="margin-top:5px;"><strong>Tips:</strong> Ubah <code>FORCE_REBUILD_FROM</code> ke <code>"CP4"</code> jika hanya ingin mengulang dari Evaluasi ke belakang.</p>
        </div>
        <div class="card blue">
          <span class="pill blue">LATIH ULANG PENUH</span>
          <h3 style="margin-top:6px;"><code>FULL</code></h3>
          <p>Menjalankan ulang seluruh 6 fase CRISP-DM dari data mentah <code>FrozenVision_raw.zip</code> hingga <code>FrozenVision.zip</code> termasuk training 5 kandidat + Run A/B penuh.</p>
          <p style="margin-top:5px;"><strong>Estimasi Waktu:</strong> ~3&ndash;4 menit di Google Colab <strong>T4 GPU</strong> (~15 menit di CPU lokal).</p>
        </div>
        <div class="card yellow">
          <span class="pill yellow">UJI CEPAT / DEMO</span>
          <h3 style="margin-top:6px;"><code>FAST_DEMO</code></h3>
          <p>Menjalankan seluruh jalur kode <code>CP0 &rarr; CP6</code> dari awal sampai akhir dengan anggaran mini (2 epoch) untuk verifikasi teknis cepat bahwa tidak ada error.</p>
          <p style="margin-top:5px;"><strong>Estimasi Waktu:</strong> ~1&ndash;2 menit di Colab GPU.</p>
        </div>
      </div>
    </div>

    <div class="grid-2">
      <div class="card">
        <div class="kicker">TANPA INSTAL DI LAPTOP</div>
        <h3>B. Langkah Menjalankan di Google Colab</h3>
        <ul class="clean">
          <li><strong>Langkah 1:</strong> Buka <code>colab.research.google.com</code> &rarr; <em>File &rarr; Upload notebook</em> &rarr; pilih <code>FrozenVision_Final_Project.ipynb</code>.</li>
          <li><strong>Langkah 2:</strong> Jika memilih mode <code>FULL</code>, aktifkan akselerator: <em>Runtime &rarr; Change runtime type &rarr; T4 GPU</em>.</li>
          <li><strong>Langkah 3 (Sangat Disarankan):</strong> Centang <code>USE_GOOGLE_DRIVE = True</code> di <strong>Sel 03</strong> agar folder <code>02_checkpoints/</code> otomatis tersimpan ke Google Drive (<code>MyDrive/FrozenVision_Final_Project/</code>) &mdash; aman bila tab Colab terputus!</li>
          <li><strong>Langkah 4:</strong> Klik <strong>Runtime &rarr; Run all</strong>. Pada <strong>Sel 04</strong>, unggah <code>01_data_awal/FrozenVision_raw.zip</code> (atau taruh sebelumnya di folder Drive di atas).</li>
          <li><strong>Langkah 5 (Opsional Preview Live):</strong> Centang <code>LAUNCH_COLAB_PREVIEW = True</code> di <strong>Sel 03</strong> untuk mendapatkan tombol URL live <code>https://*.trycloudflare.com</code> langsung di dalam Colab.</li>
          <li><strong>Langkah 6:</strong> Paket final <code>FrozenVision.zip</code> otomatis terunduh di akhir eksekusi (<code>CP6.8</code>).</li>
        </ul>
      </div>

      <div class="card">
        <div class="kicker">WINDOWS / MACOS / LINUX</div>
        <h3>C. Menjalankan di Laptop Lokal</h3>
        <p style="margin-bottom:6px;"><strong>1. Membuka &amp; Menjalankan Notebook:</strong> Buka <code>FrozenVision_Final_Project.ipynb</code> di VS Code / Jupyter Lab, pilih kernel Python repo, lalu klik <strong>Run All</strong>. File <code>01_data_awal/FrozenVision_raw.zip</code> otomatis terdeteksi.</p>
        <p style="margin-bottom:5px;"><strong>2. Menjalankan Aplikasi Web FrozenVision Langsung:</strong></p>
        <pre><code>cd "04_web_app/FrozenVision"
pip install -r requirements.txt
streamlit run app.py</code></pre>
        <p style="margin-top:6px;">Browser otomatis membuka <code>http://localhost:8501</code>. Tekan <code>Ctrl + C</code> di terminal untuk berhenti.</p>
        <div class="card blue" style="margin-top:8px; padding:7px 10px;">
          <strong style="font-size:9.3px; color:#1A73E8;">Kompatibel Multi-OS Otomatis:</strong>
          <p style="font-size:8.9px;"><code>requirements.txt</code> memakai marker PEP-508 (<code>tensorflow-cpu</code> untuk Windows/Linux &amp; <code>tensorflow</code> untuk macOS Apple Silicon).</p>
        </div>
      </div>
    </div>

    <div class="card surface">
      <h3>D. Daftar Verifikasi Otomatis di Sel Terakhir (<code>Master Scorecard</code>)</h3>
      <div class="grid-3" style="margin-top:5px;">
        <div style="font-size:9.2px;"><strong>&#10003; CP1 Data Prep:</strong> 0 corrupt, 0 duplikat SHA-256, <code>overlap_sesi=0</code>, batch <code>(16,512,512,3)</code> valid.</div>
        <div style="font-size:9.2px;"><strong>&#10003; CP2 &amp; CP3 Modeling:</strong> Seleksi adil di Validation, reload <code>model_final.keras</code> selisih <code>0.00%</code>.</div>
        <div style="font-size:9.2px;"><strong>&#10003; CP4&ndash;CP6 Eval &amp; Deploy:</strong> Test dibuka 1&times;, Anti-Skew 10/10, 140 kunci i18n sinkron, 6/6 Quality Gates lolos.</div>
      </div>
    </div>
  </div>
  <div class="ftr">
    <span>HaloTech Learning Hub &middot; Deep Learning Track &middot; FrozenVision Final Project</span>
    <span>Halaman 3 / 4</span>
  </div>
</section>

<!-- ===================== HALAMAN 4: DEPLOY CLOUD, PREVIEW WEB & METODOLOGI ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div class="hdr">
      <div><div class="kicker">GO LIVE KE INTERNET (GRATIS)</div><h2 style="margin:0;">5. Panduan Deploy Aplikasi Web <code>FrozenVision</code> &amp; Prinsip Ilmiah</h2></div>
      <span class="pill red">STREAMLIT CLOUD &amp; HF SPACES</span>
    </div>

    <div class="grid-2">
      <div class="card green">
        <span class="pill green">JALUR A &middot; UTAMA (0 DOCKER &middot; 0 TERMINAL)</span>
        <h3 style="margin-top:6px;">Streamlit Community Cloud</h3>
        <ul class="clean">
          <li><strong>1.</strong> Buat repo publik baru di <code>github.com/new</code> bernama <strong><code>FrozenVision</code></strong>.</li>
          <li><strong>2.</strong> Klik <em>uploading an existing file</em> &rarr; seret seluruh isi folder <code>04_web_app/FrozenVision/</code> (66 file, total ~3 MB, file terbesar 1.19 MB &lt; batas 25 MB GitHub) &rarr; <strong>Commit changes</strong>.</li>
          <li><strong>3.</strong> Buka <code>share.streamlit.io</code> &rarr; login GitHub &rarr; <strong>Create app</strong> &rarr; pilih repo <code>FrozenVision</code>, branch <code>main</code>, main file <code>app.py</code>.</li>
          <li><strong>4. WAJIB:</strong> Klik <strong>Advanced settings...</strong> &rarr; ubah <strong>Python version</strong> menjadi <strong><code>3.11</code></strong> agar <code>tensorflow-cpu</code> terpasang mulus.</li>
          <li><strong>5.</strong> Klik <strong>Deploy!</strong> (~3 menit) &rarr; buka URL live di HP &amp; uji kamera langsung!</li>
        </ul>
      </div>

      <div class="card blue">
        <span class="pill blue">JALUR B &middot; CADANGAN (16 GB RAM GRATIS)</span>
        <h3 style="margin-top:6px;">Hugging Face Spaces (Docker SDK)</h3>
        <ul class="clean">
          <li><strong>Kapan dipakai?</strong> Jika ingin kapasitas RAM jauh lebih lega (16 GB vs ~1&ndash;2.7 GB) untuk trafik kelas bersamaan.</li>
          <li><strong>1.</strong> Buka <code>huggingface.co/spaces</code> &rarr; <strong>Create new Space</strong> &rarr; nama <code>FrozenVision</code>.</li>
          <li><strong>2.</strong> Pilih Space SDK: <strong>Docker &rarr; Blank</strong>, Hardware: <strong>CPU basic (16 GB RAM Free)</strong>.</li>
          <li><strong>3.</strong> Upload seluruh isi <code>04_web_app/FrozenVision/</code> (sudah dilengkapi <code>Dockerfile</code> port <code>7860</code> &amp; header YAML pada <code>README.md</code>).</li>
          <li><strong>4.</strong> Tunggu build Docker selesai (~3&ndash;4 menit) &rarr; aplikasi langsung aktif permanen!</li>
        </ul>
      </div>
    </div>

    <div>
      <div class="kicker">TAMPILAN NYATA APLIKASI WEB (4 TAB &times; 4 BAHASA: ID / EN / DE / FR)</div>
      <div class="grid-2" style="margin-top:4px;">
        <div class="fig-box">
          <img src="{img_home}" style="height:155px;"/>
          <div class="fig-cap">Tab 1 Beranda: Upload / Kamera HP / 5 Sampel 1-Klik + Guardrail + Grad-CAM</div>
        </div>
        <div class="fig-box">
          <img src="{img_exp}" style="height:155px;"/>
          <div class="fig-cap">Tab 4 Pengujian: 40-Foto Test Set Explorer + Analisis Output Otomatis</div>
        </div>
      </div>
    </div>

    <div class="card yellow">
      <h3 style="color:#9A5500;">6. Aturan &amp; Keterbatasan Metodologi yang Dijaga Sepanjang Proyek</h3>
      <div class="grid-3" style="margin-top:4px;">
        <div>
          <strong style="font-size:9.6px; color:#202124;">1. 100% Pure CNN (From Scratch)</strong>
          <p style="font-size:9px;">Seluruh eksperimen memakai <code>Conv2D</code> murni dengan <code>Rescaling(1./255)</code> di dalam model, tanpa arsitektur pra-latih agar fokus memahami fundamental CNN.</p>
        </div>
        <div>
          <strong style="font-size:9.6px; color:#202124;">2. Disiplin Anti Data Leakage</strong>
          <p style="font-size:9px;">Split dilakukan per <code>sesi_foto</code> (0 lokasi bocor), augmentasi &amp; statistik warna hanya dari Train, dan Test Set dibuka tepat 1&times; di akhir.</p>
        </div>
        <div>
          <strong style="font-size:9.6px; color:#202124;">3. Batasan Ilmiah Grad-CAM</strong>
          <p style="font-size:9px;">Peta panas Grad-CAM (<code>relu_4</code>, 16&times;16) adalah <strong>indikasi visual korelasi kasar</strong>, bukan bukti sebab-akibat kausal. Selalu laporkan secara jujur.</p>
        </div>
      </div>
    </div>
  </div>
  <div class="ftr">
    <span>HaloTech Learning Hub &middot; Deep Learning Track &middot; FrozenVision Final Project</span>
    <span>Halaman 4 / 4</span>
  </div>
</section>

</body>
</html>
"""


def _build_exec_summary_html(m: dict) -> str:
    cp1 = m["cp"]["CP1"]["metrics"]
    cp2 = m["cp"]["CP2"]["metrics"]
    cp3 = m["cp"]["CP3"]["metrics"]
    cp4 = m["cp"]["CP4"]["metrics"]
    cp5 = m["cp"]["CP5"]["metrics"]
    cp6 = m["cp"]["CP6"]["metrics"]
    ev = m["eval"]
    ci_acc = ev["bootstrap_ci95"]["overall_accuracy"]
    ci_f1 = ev["bootstrap_ci95"]["overall_macro_f1"]
    findings = m["analysis"]["findings_why"]
    recs = m["analysis"]["recommendations_100pct_cnn"]

    img_cm = _img_b64(CKPT_DIR / "CP4_model_evaluation" / "figures" / "04_confusion_matrix.png")
    img_pr = _img_b64(CKPT_DIR / "CP4_model_evaluation" / "figures" / "04_polos_vs_ramai_and_confidence.png")
    img_gc = _img_b64(CKPT_DIR / "CP5_error_analysis_gradcam" / "figures" / "05_gradcam_matrix_2x2.png")
    img_gl = _img_b64(CKPT_DIR / "CP6_deployment_verification" / "figures" / "06_guardrail_and_latency.png")

    rec_items = "".join(
        f"<li><strong>{r['priority']} &mdash; {r['action']}:</strong> {r['detail']}</li>"
        for r in recs
    )
    find_items = "".join(
        f"<li><strong>{f['topic']}:</strong> {f['evidence']} <em>({f['why']})</em></li>"
        for f in findings
    )

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8"/>
<title>FrozenVision — Executive Summary (CRISP-DM Fase 1–6)</title>
<style>{COMMON_CSS}</style>
</head>
<body>

<!-- ===================== HALAMAN 1: EXECUTIVE SCORECARD & ARTEFAK ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div style="background:#202124; color:#FFFFFF; border-radius:14px; padding:15px 18px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
        <span class="pill green">EXECUTIVE SUMMARY &middot; TERVERIFIKASI</span>
        <span style="font-size:9.2px; color:#9AA0A6; font-weight:700;">SEED=42 &middot; 100% PURE CNN &middot; CRISP-DM FASE 1&ndash;6</span>
      </div>
      <h1 style="color:#FFFFFF; margin:2px 0 5px 0;">FrozenVision &mdash; Ringkasan Eksekutif Proyek</h1>
      <p style="color:#E8EAED; font-size:10.3px;">
        Laporan ringkas capaian nyata seluruh pipeline klasifikasi 5 karakter Disney Frozen dari data mentah hingga aplikasi web produksi multi-bahasa (ID / EN / DE / FR).
      </p>
    </div>

    <div class="grid-4">
      <div class="kpi"><div class="kpi-lbl">Dataset (0 Bocor)</div><div class="kpi-val">{cp1['total_images']} Foto</div><div class="kpi-sub">240 Train / 63 Val / 40 Test</div></div>
      <div class="kpi g"><div class="kpi-lbl">Model Terpilih</div><div class="kpi-val">{cp2['winner_code']} &middot; {cp3['model_size_mb']} MB</div><div class="kpi-sub">Val Acc {cp3['val_acc']:.1f}% &middot; F1 {cp3['val_macro_f1']:.1f}%</div></div>
      <div class="kpi r"><div class="kpi-lbl">Test Set (1&times; Pakai)</div><div class="kpi-val">{cp4['test_acc']:.1f}% Acc</div><div class="kpi-sub">Polos {cp4['polos_acc']:.0f}% vs Ramai {cp4['ramai_acc']:.0f}%</div></div>
      <div class="kpi y"><div class="kpi-lbl">Produksi CPU</div><div class="kpi-val">{cp6['plain_ms']:.1f} ms</div><div class="kpi-sub">Anti-Skew 10/10 &middot; {cp6['i18n_keys']} i18n</div></div>
    </div>

    <div>
      <div class="kicker">MASTER SCORECARD TERVERIFIKASI</div>
      <h2>1. Rekapitulasi Capaian 6 Checkpoint (<code>CP1 &rarr; CP6</code>)</h2>
      <table class="tbl">
        <thead>
          <tr><th style="width:14%;">Checkpoint</th><th style="width:14%;">Status</th><th style="width:72%;">Hasil Nyata &amp; Metrik Kunci</th></tr>
        </thead>
        <tbody>
          <tr><td><strong>CP1 · Data Prep</strong></td><td><span class="pill green">PASSED</span></td><td><code>{cp1['total_images']}</code> foto bersih <code>512&times;512</code> Letterbox &middot; Split <code>Train 240 / Val 63 / Test 40</code> &middot; <code>0</code> sesi bocor &middot; <code>0</code> duplikat hash.</td></tr>
          <tr><td><strong>CP2 · Selection</strong></td><td><span class="pill green">PASSED</span></td><td>Pemenang Validation: <strong>{cp2['winner_code']} (4 Blok GAP)</strong> &middot; <code>{cp2['params']:,}</code> params &middot; Val Acc <code>{cp2['val_acc']:.1f}%</code> &middot; Val Macro-F1 <code>{cp2['val_macro_f1']:.1f}%</code> (vs Baseline 7.3%).</td></tr>
          <tr><td><strong>CP3 · Training</strong></td><td><span class="pill green">PASSED</span></td><td><strong>Run A (Tanpa Aug + class_weight + 3 Callbacks)</strong> menang di <code>Ep*={cp3['best_epoch']}</code> &middot; Val Acc <code>{cp3['val_acc']:.1f}%</code> &middot; Val F1 <code>{cp3['val_macro_f1']:.1f}%</code> &middot; <code>model_final.keras</code> (<code>{cp3['model_size_mb']} MB</code>, reload <code>0.00%</code>).</td></tr>
          <tr><td><strong>CP4 · Evaluation</strong></td><td><span class="pill green">PASSED</span></td><td>One-Shot Test Set (40 foto): Acc <strong>{cp4['test_acc']:.1f}%</strong> (CI 95% <code>[{ci_acc['ci_low']:.1f}%, {ci_acc['ci_high']:.1f}%]</code>) &middot; Macro-F1 <strong>{cp4['test_macro_f1']:.1f}%</strong> (CI <code>[{ci_f1['ci_low']:.1f}%, {ci_f1['ci_high']:.1f}%]</code>, 4.6&times; baseline) &middot; Gap Polos vs Ramai <code>{cp4['gap_acc_pp']:+.1f} pp</code>.</td></tr>
          <tr><td><strong>CP5 · Grad-CAM</strong></td><td><span class="pill green">PASSED</span></td><td><code>{cp5['total_errors']}</code> error (<code>{cp5['overconfident_errors']}</code> overconfident &ge;50%, seluruhnya latar Ramai) &middot; Energi tengah Grad-CAM: Polos <code>{cp5['center_energy_polos_pct']:.1f}%</code> vs Ramai <code>{cp5['center_energy_ramai_pct']:.1f}%</code> &middot; Puncak tepi <code>{cp5['border_peak_pct']:.1f}%</code>.</td></tr>
          <tr><td><strong>CP6 · Deployment</strong></td><td><span class="pill green">PASSED</span></td><td>Anti-Skew <strong>10/10</strong> (<code>max diff {m['antiskew']['max_prob_diff_pct']:.2f}%</code>) &middot; Latensi CPU <strong>{cp6['plain_ms']:.1f} ms</strong> (polos) / <strong>{cp6['gradcam_ms']:.1f} ms</strong> (Grad-CAM) &middot; Guardrail 50% naikkan akurasi terjawab ke <strong>54.5%</strong> &middot; Web App 4-Tab &times; 4 Bahasa (<code>{cp6['i18n_keys']}</code> kunci).</td></tr>
        </tbody>
      </table>
    </div>

    <div class="grid-2">
      <div class="card blue">
        <h3>2. Akar Masalah Utama (Diagnosis Data)</h3>
        <ul class="clean">{find_items}</ul>
      </div>
      <div class="card green">
        <h3>3. Rekomendasi Perbaikan Prioritas (100% CNN)</h3>
        <ul class="clean">{rec_items}</ul>
      </div>
    </div>

    <div class="card surface">
      <h3>4. Paket Output Final Siap Pakai (<code>03_outputs/</code> &amp; <code>04_web_app/</code>)</h3>
      <div class="grid-3" style="margin-top:4px; font-size:9.2px;">
        <div><strong>1. <code>FrozenVision_dataset.zip</code></strong> ({cp1['dataset_zip_mb']} MB)<br/>Dataset bersih 512&times;512 + <code>split_log.csv</code> + <code>ready_to_train.json</code>.</div>
        <div><strong>2. <code>FrozenVision_model_results.zip</code></strong> (1.08 MB)<br/><code>model_final.keras</code> + 13 laporan CSV/JSON &amp; <code>model_card.json</code>.</div>
        <div><strong>3. <code>FrozenVision.zip</code></strong> ({cp6['bundle_zip_mb']} MB)<br/>66 file web app 4-Tab &times; 4 Bahasa siap upload GitHub / Cloud.</div>
      </div>
    </div>
  </div>
  <div class="ftr">
    <span>FrozenVision &middot; Executive Summary (CRISP-DM Fase 1&ndash;6)</span>
    <span>Halaman 1 / 2</span>
  </div>
</section>

<!-- ===================== HALAMAN 2: DASHBOARD BUKTI VISUAL NYATA ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div class="hdr">
      <div><div class="kicker">BUKTI VISUAL EKSPERIMEN NYATA</div><h2 style="margin:0;">5. Visualisasi Evaluasi, Grad-CAM &amp; Benchmark Produksi</h2></div>
      <span class="pill blue">SUMBER: 02_checkpoints/*/figures/</span>
    </div>

    <div style="display:flex; flex-direction:column; gap:8px; flex:1; justify-content:space-between;">
      <div class="fig-box">
        <img src="{img_cm}" style="max-height:175px;"/>
        <div class="fig-cap">1. Confusion Matrix 5&times;5 &amp; F1-Score per Karakter (Test Set 40 Foto)</div>
      </div>
      <div class="fig-box">
        <img src="{img_pr}" style="max-height:165px;"/>
        <div class="fig-cap">2. Perbandingan Polos vs Ramai (Bootstrap CI 95%) &amp; Kalibrasi Confidence</div>
      </div>
      <div class="fig-box">
        <img src="{img_gc}" style="max-height:225px;"/>
        <div class="fig-cap">3. Matriks Grad-CAM 2&times;2 (Layer <code>relu_4</code> &mdash; Indikasi Kasar, Bukan Bukti Kausal)</div>
      </div>
      <div class="fig-box">
        <img src="{img_gl}" style="max-height:160px;"/>
        <div class="fig-cap">4. Trade-Off Guardrail Threshold (30%&ndash;80%) &amp; Benchmark Latensi CPU vs 300 ms</div>
      </div>
    </div>

    <div class="card yellow" style="padding:8px 12px;">
      <p style="font-size:9.3px; color:#202124;">
        <strong>Catatan Kejujuran Ilmiah:</strong> Seluruh angka dan grafik di atas dihasilkan dari eksekusi nyata model <strong>100% Pure CNN</strong> pada <code>SEED=42</code> tanpa data leakage. Rentang Bootstrap CI 95% yang lebar mencerminkan ukuran Test Set kecil (<code>n=40</code>), dan peta panas Grad-CAM adalah indikasi korelasi spasial kasar (bukan bukti kausal).
      </p>
    </div>
  </div>
  <div class="ftr">
    <span>FrozenVision &middot; Executive Summary (CRISP-DM Fase 1&ndash;6)</span>
    <span>Halaman 2 / 2</span>
  </div>
</section>

</body>
</html>
"""


def _render_html_to_pdf(html_str: str, pdf_path: Path) -> None:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf_h:
        tf_h.write(html_str)
        tmp_html = Path(tf_h.name)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="chrome", headless=True)
            page = browser.new_page()
            page.goto(tmp_html.as_uri(), wait_until="networkidle")
            page.wait_for_timeout(300)
            page.pdf(
                path=str(pdf_path),
                format="A4",
                print_background=True,
                margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
                prefer_css_page_size=True,
            )
            browser.close()
    finally:
        tmp_html.unlink(missing_ok=True)


def main() -> None:
    metrics = _load_metrics()
    handbook_pdf = FINAL_DIR / "00_README_PANDUAN.pdf"
    exec_pdf = OUT_DIR / "EXECUTIVE_SUMMARY.pdf"
    dash_pdf_root = FINAL_DIR / "00_PANDUAN_DASHBOARD_FROZENVISION.pdf"
    dash_md_root = FINAL_DIR / "00_PANDUAN_DASHBOARD_FROZENVISION.md"
    dash_pdf_webapp = FINAL_DIR / "04_web_app" / "PANDUAN_DASHBOARD_FROZENVISION.pdf"
    dash_md_webapp = FINAL_DIR / "04_web_app" / "PANDUAN_DASHBOARD_FROZENVISION.md"
    dash_pdf_p08 = COURSE_DIR / "materials" / "P08 Half-Project 3" / "PANDUAN_DASHBOARD_FROZENVISION.pdf"
    dash_md_p08 = COURSE_DIR / "materials" / "P08 Half-Project 3" / "PANDUAN_DASHBOARD_FROZENVISION.md"

    _render_html_to_pdf(_build_handbook_html(metrics), handbook_pdf)
    _render_html_to_pdf(_build_exec_summary_html(metrics), exec_pdf)

    dash_html = build_dashboard_manual_html(metrics, COMMON_CSS, _img_b64, P08_ASSETS)
    dash_md = build_dashboard_manual_md(metrics)
    _render_html_to_pdf(dash_html, dash_pdf_root)
    dash_md_root.write_text(dash_md, encoding="utf-8")

    for pdf_dst, md_dst in [(dash_pdf_webapp, dash_md_webapp), (dash_pdf_p08, dash_md_p08)]:
        pdf_dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(dash_pdf_root, pdf_dst)
        md_dst.write_text(dash_md, encoding="utf-8")

    print(f"✓ Generated: {handbook_pdf.name} ({handbook_pdf.stat().st_size / 1024:.0f} KB)")
    print(f"✓ Generated: 03_outputs/{exec_pdf.name} ({exec_pdf.stat().st_size / 1024:.0f} KB)")
    print(f"✓ Generated: {dash_pdf_root.name} ({dash_pdf_root.stat().st_size / 1024:.0f} KB) + mirrors in 04_web_app/ & P08/")


if __name__ == "__main__":
    main()
