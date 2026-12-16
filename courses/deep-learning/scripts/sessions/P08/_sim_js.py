"""Interactive JS payload for P08 Final Project: 3 pedagogical interactive widgets + PDF/PPTX expanders.

Widgets:
1. S18 (#sim-quad-slide): Grad-CAM 2x2 Quadrant Inspector (Benar/Salah x Polos/Ramai).
2. S28 (#sim-th-slide): Confidence Threshold Guardrail Simulator (real 40-photo trade-off curve).
3. S36 (#sim-def-slide): Interactive Mock Defense Coach (6 real examiner questions + evidence-backed answers).
"""

from __future__ import annotations

import json


def build_sim_js(d: dict) -> str:
    mock_qa = [
        {
            "id": 0,
            "tag": "Q1 · EVALUASI",
            "q": "Kenapa akurasi Test Set baru 37.5%? Apakah proyek ini gagal?",
            "ans": "Tidak gagal — ini hasil jujur melatih 100% CNN dari bobot acak pada 240 foto (8 lokasi) dan diuji di 2 lokasi asing (Group Split bebas bocor). Model melompat 4,6× Macro-F1 Baseline (30.9% vs 6.7%), dan dengan Threshold 50% akurasi naik ke 54.5% (60% -> 100%).",
            "evidence": "Bukti: 04_eval_report.json & 06_deployment_benchmark.json",
            "img": "assets/P08/06_threshold_tradeoff.png",
            "img_cap": "Kurva Guardrail: 37.5% -> 54.5% (50%) -> 100% (60%)",
        },
        {
            "id": 1,
            "tag": "Q2 · DATA SPLIT",
            "q": "Kenapa pakai Group Split per lokasi, bukan Random Split biasa yang skornya lebih tinggi?",
            "ans": "Pada Random Split, 100% lokasi foto terpecah ke Train dan Test (data leakage) sehingga CNN cukup menghafal tembok/rak yang sama untuk terlihat 90%+. Group Split mengunci tiap lokasi agar utuh di satu split sehingga skor mengukur generalisasi sejati.",
            "evidence": "Bukti: P06 04_split_plan.csv (overlap_sesi = 0, overlap_hash = 0)",
            "img": "assets/P08/s40_p06.jpg",
            "img_cap": "Group Split 70/20/10: 0 lokasi & 0 hash bocor",
        },
        {
            "id": 2,
            "tag": "Q3 · MODELING",
            "q": "Kenapa C2 (98K params tanpa BatchNorm) dipilih, bukan C3 (+BN) atau C5 (2,2 Juta params)?",
            "ans": "Di dataset kecil (240 foto), C5 (Flatten 2,2M) cepat overfit, sedangkan C3 (+BatchNorm) terkena domain shift antar-lokasi (Val F1 15.2%). C2 (GAP 98K) mencetak Val Macro-F1 tertinggi (41.8%) sekaligus 7× lebih ringan (1.19 MB · 37.4 ms CPU)!",
            "evidence": "Bukti: P07 02_model_selection.csv & P08 s29_benchmark_chart.png",
            "img": "assets/P08/s29_benchmark_chart.png",
            "img_cap": "C2 (1.19 MB · 37.4 ms) vs C5 (8.38 MB)",
        },
        {
            "id": 3,
            "tag": "Q4 · TRAINING",
            "q": "Katanya augmentasi bagus, kenapa Run A (Tanpa Aug) justru menang atas Run B?",
            "ans": "Augmentasi adalah hipotesis yang wajib diuji di Validation. Menyalakan 6 augmentasi berat sekaligus (termasuk Brightness ±20% & Zoom) terlalu berat untuk CNN mini 98K dari nol sehingga underfit (Val F1 17.4% vs Run A 49.5%). Iterasi v2 perlu dosis tipis bertahap.",
            "evidence": "Bukti: P07 03_training_comparison.json & 05_error_taxonomy.png",
            "img": "assets/P08/05_error_taxonomy.png",
            "img_cap": "Taksonomi Error memetakan target perbaikan data v2",
        },
        {
            "id": 4,
            "tag": "Q5 · GRAD-CAM",
            "q": "Apakah peta merah Grad-CAM di figurin membuktikan secara kausal CNN paham wajah karakter?",
            "ans": "Tidak! Grad-CAM hanyalah visualisasi kasar korelasi gradien pada feature map 16×16. Buktinya pada IMG_6846 (Elsa ramai), 64.3% energi berada di tengah namun CNN tetap salah menebak Anna (56.9%). Grad-CAM berguna sebagai kompas audit, bukan bukti sebab-akibat.",
            "evidence": "Bukti: P08 05_gradcam_attention.csv & IMG_6846.jpg",
            "img": "assets/P08/quad_err_ramai_gc.jpg",
            "img_cap": "IMG_6846: 64.3% di tengah, tapi tetap salah (Anna 56.9%)",
        },
        {
            "id": 5,
            "tag": "Q6 · DEPLOYMENT",
            "q": "Bagaimana jika di dunia nyata pengguna memotret karakter baru (kelas ke-6)?",
            "ans": "Model 5 kelas akan tetap memaksa memilih salah satu dari 5 karakter (closed-set), namun Guardrail 50% membantu menandai foto asing sebagai RAGU. Untuk mendukung karakter ke-6, kumpulkan foto kelas baru (Polos + Ramai) lalu ulangi siklus CRISP-DM v2.",
            "evidence": "Bukti: P08 deployment_manifest.json (guardrail & drift plan)",
            "img": "assets/P08/s32_c2.jpg",
            "img_cap": "Closed-Set 5 kelas: kelas ke-6 butuh retraining CRISP-DM v2",
        },
    ]
    payload = {
        "quads": d["gradcam_quadrants"],
        "thCurve": d["benchmark"]["threshold_curve"],
        "baseAcc": d["test_summary"]["accuracy"],
        "mockQa": mock_qa,
    }
    data_json = json.dumps(payload, ensure_ascii=False)
    return f"""
const P08 = {data_json};

// ============================================================================
// WIDGET #1 (S18): INSPEKTOR GRAD-CAM 2x2
// ============================================================================
let p08QuadKey = P08.quads[0].key;

function setP08Quad(key) {{
  p08QuadKey = key;
  renderP08Quad();
}}

function renderP08Quad() {{
  const q = P08.quads.find((x) => x.key === p08QuadKey) || P08.quads[0];
  if (!q) return;
  P08.quads.forEach((item) => {{
    const btn = document.getElementById('quad-btn-' + item.key);
    if (!btn) return;
    btn.className = (item.key === q.key) ? 'btn-ui' : 'btn-ui outline';
  }});
  const imgOrig = document.getElementById('quad-img-orig');
  const imgGc = document.getElementById('quad-img-gc');
  const ttl = document.getElementById('quad-det-title');
  const badge = document.getElementById('quad-det-badge');
  const bars = document.getElementById('quad-det-bars');
  const note = document.getElementById('quad-det-note');
  if (!ttl) return;

  if (imgOrig) imgOrig.src = q.orig_img;
  if (imgGc) imgGc.src = q.gc_img;
  ttl.textContent = q.filename + ' · Asli: ' + q.true_label + ' → Pred: ' + q.pred_label + ' (' + q.confidence.toFixed(1) + '%)';
  badge.textContent = q.correct ? '✓ BENAR · ' + q.kondisi.toUpperCase() : '✕ SALAH · ' + q.kondisi.toUpperCase();
  badge.className = q.correct ? 'pill green' : 'pill red';

  bars.innerHTML = `
    <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
      <div style="background:#E6F4EA; border:1px solid #A8DAB5; border-radius:9px; padding:8px 11px;">
        <div style="display:flex; justify-content:space-between; font-size:10.5px; font-weight:700; color:#137333;"><span>Energi Area Tengah (Figurin)</span><code>${{q.center_energy_pct.toFixed(1)}}%</code></div>
        <div style="height:8px; background:#FFF; border-radius:999px; overflow:hidden; margin-top:5px;"><div style="width:${{Math.min(100, q.center_energy_pct)}}%; height:100%; background:#34A853;"></div></div>
      </div>
      <div style="background:#FCE8E6; border:1px solid #F6AEA9; border-radius:9px; padding:8px 11px;">
        <div style="display:flex; justify-content:space-between; font-size:10.5px; font-weight:700; color:#C5221F;"><span>Energi Area Tepi (Latar)</span><code>${{q.border_energy_pct.toFixed(1)}}%</code></div>
        <div style="height:8px; background:#FFF; border-radius:999px; overflow:hidden; margin-top:5px;"><div style="width:${{Math.min(100, q.border_energy_pct)}}%; height:100%; background:#EA4335;"></div></div>
      </div>
    </div>
  `;
  note.innerHTML = '<strong>Interpretasi Visual:</strong> ' + q.note;
}}

// ============================================================================
// WIDGET #2 (S28): SIMULATOR CONFIDENCE THRESHOLD GUARDRAIL
// ============================================================================
let p08ThIdx = 4; // default 50%

function setP08ThIdx(idx) {{
  p08ThIdx = Math.max(0, Math.min(P08.thCurve.length - 1, Number(idx) || 0));
  const sl = document.getElementById('th-slider');
  if (sl) sl.value = String(p08ThIdx);
  renderP08Th();
}}

function renderP08Th() {{
  const row = P08.thCurve[p08ThIdx];
  const svg = document.getElementById('th-svg');
  const lbl = document.getElementById('th-val-lbl');
  const kpi = document.getElementById('th-kpi-row');
  const tip = document.getElementById('th-tip-box');
  if (!row || !svg) return;

  if (lbl) lbl.textContent = 'Ambang Yakin: ' + row.threshold_pct + '%';
  const lift = (row.accuracy_kept_pct - P08.baseAcc).toFixed(1);
  if (kpi) {{
    kpi.innerHTML = `
      <div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:10px; padding:9px 11px; text-align:center;">
        <div style="font-size:9.5px; font-weight:700; color:#137333;">ACCURACY FOTO DIJAWAB</div>
        <div style="font-family:var(--font-code); font-size:20px; font-weight:700; color:#137333;">${{row.accuracy_kept_pct.toFixed(1)}}%</div>
        <div style="font-size:9.5px; color:#3C4043;">(${{Number(lift) >= 0 ? '+' : ''}}${{lift}} pp vs 37.5%)</div>
      </div>
      <div style="background:#E8F0FE; border:1.5px solid #4285F4; border-radius:10px; padding:9px 11px; text-align:center;">
        <div style="font-size:9.5px; font-weight:700; color:#1A73E8;">COVERAGE OTOMATIS</div>
        <div style="font-family:var(--font-code); font-size:20px; font-weight:700; color:#1A73E8;">${{row.coverage_pct.toFixed(1)}}%</div>
        <div style="font-size:9.5px; color:#3C4043;">${{row.kept_n}} / 40 foto dijawab</div>
      </div>
      <div style="background:#FEF7E0; border:1.5px solid #FBBC04; border-radius:10px; padding:9px 11px; text-align:center;">
        <div style="font-size:9.5px; font-weight:700; color:#B06000;">DIALIHKAN ("RAGU")</div>
        <div style="font-family:var(--font-code); font-size:20px; font-weight:700; color:#B06000;">${{row.abstained_n}} foto</div>
        <div style="font-size:9.5px; color:#3C4043;">Minta foto ulang / cek manusia</div>
      </div>
    `;
  }}
  if (tip) {{
    let msg = '';
    if (row.threshold_pct <= 35) msg = 'Ambang terlalu longgar: hampir semua foto dijawab otomatis, tetapi banyak kesalahan ikut lolos.';
    else if (row.threshold_pct <= 50) msg = 'Titik seimbang rekomendasi (40–50%): menyaring kasus paling ragu sekaligus menjaga akurasi naik ke 52–55%.';
    else msg = 'Ambang sangat ketat (' + row.threshold_pct + '%): akurasi jawaban otomatis melonjak hingga ' + row.accuracy_kept_pct.toFixed(0) + '%, tetapi sebagian besar foto dialihkan ke manusia!';
    tip.innerHTML = '<strong>Dampak Produksi:</strong> ' + msg;
  }}

  const W = 820, H = 200, pL = 46, pR = 24, pT = 22, pB = 30;
  const pw = W - pL - pR, ph = H - pT - pB;
  const xOf = (th) => pL + ((th - 30) / 50) * pw;
  const yOf = (pct) => pT + (1 - Math.max(0, Math.min(100, pct)) / 100) * ph;
  const accPts = P08.thCurve.map((r) => `${{xOf(r.threshold_pct).toFixed(1)}},${{yOf(r.accuracy_kept_pct).toFixed(1)}}`).join(' ');
  const covPts = P08.thCurve.map((r) => `${{xOf(r.threshold_pct).toFixed(1)}},${{yOf(r.coverage_pct).toFixed(1)}}`).join(' ');

  let out = `<rect x="0" y="0" width="${{W}}" height="${{H}}" rx="10" fill="#FFFFFF"/>`;
  [0, 25, 50, 75, 100].forEach((g) => {{
    const yy = yOf(g);
    out += `<line x1="${{pL}}" y1="${{yy}}" x2="${{W - pR}}" y2="${{yy}}" stroke="#ECEFF1"/>`;
    out += `<text x="${{pL - 8}}" y="${{yy + 4}}" text-anchor="end" font-family="Roboto Mono, monospace" font-size="10" fill="#5F6368">${{g}}%</text>`;
  }});
  out += `<polyline fill="none" stroke="#137333" stroke-width="2.8" points="${{accPts}}"/>`;
  out += `<polyline fill="none" stroke="#1A73E8" stroke-width="2.5" stroke-dasharray="6,4" points="${{covPts}}"/>`;

  const cx = xOf(row.threshold_pct);
  out += `<line x1="${{cx.toFixed(1)}}" y1="${{pT}}" x2="${{cx.toFixed(1)}}" y2="${{H - pB}}" stroke="#EA4335" stroke-width="2" stroke-dasharray="5,3"/>`;
  out += `<circle cx="${{cx.toFixed(1)}}" cy="${{yOf(row.accuracy_kept_pct).toFixed(1)}}" r="6" fill="#137333" stroke="#FFF" stroke-width="2"/>`;
  out += `<circle cx="${{cx.toFixed(1)}}" cy="${{yOf(row.coverage_pct).toFixed(1)}}" r="6" fill="#1A73E8" stroke="#FFF" stroke-width="2"/>`;

  out += `<rect x="${{pL + 8}}" y="5" width="16" height="4" rx="2" fill="#137333"/><text x="${{pL + 29}}" y="11" font-size="10.5" font-weight="700" fill="#137333">Accuracy Foto Dijawab (%)</text>`;
  out += `<rect x="${{pL + 215}}" y="5" width="16" height="4" rx="2" fill="#1A73E8"/><text x="${{pL + 236}}" y="11" font-size="10.5" font-weight="700" fill="#1A73E8">Coverage Otomatis (%)</text>`;
  out += `<text x="${{(pL + W - pR) / 2}}" y="${{H - 7}}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#5F6368">Confidence Threshold (30% s.d. 80%)</text>`;
  svg.innerHTML = out;
}}

// ============================================================================
// WIDGET #3 (S36): MOCK DEFENSE COACH (6 PERTANYAAN PENGUJI)
// ============================================================================
let p08DefIdx = 0;

function setP08Def(idx) {{
  p08DefIdx = Math.max(0, Math.min(P08.mockQa.length - 1, Number(idx) || 0));
  renderP08Def();
}}

function renderP08Def() {{
  const item = P08.mockQa[p08DefIdx];
  if (!item) return;
  P08.mockQa.forEach((_, i) => {{
    const card = document.getElementById('def-btn-' + i);
    if (!card) return;
    if (i === p08DefIdx) {{
      card.style.borderColor = '#1A73E8';
      card.style.background = '#E8F0FE';
    }} else {{
      card.style.borderColor = '#DADCE0';
      card.style.background = '#FFFFFF';
    }}
  }});
  const tag = document.getElementById('def-det-tag');
  const qEl = document.getElementById('def-det-q');
  const aEl = document.getElementById('def-det-a');
  const evEl = document.getElementById('def-det-ev');
  const imgEl = document.getElementById('def-det-img');
  const capEl = document.getElementById('def-det-cap');
  if (!qEl) return;
  tag.textContent = item.tag;
  qEl.textContent = item.q;
  aEl.textContent = item.ans;
  evEl.textContent = item.evidence;
  if (imgEl && item.img) imgEl.src = item.img;
  if (capEl && item.img_cap) capEl.textContent = item.img_cap;
}}

(function initP08Widgets() {{
  renderP08Quad();
  setP08ThIdx(4);
  setP08Def(0);
}})();

// ============================================================================
// PDF / PPTX INTERACTIVE EXPANDERS
// ============================================================================
window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-quad-slide');
  if (!slide) return;
  const pick = ['ok_polos', 'err_polos', 'err_ramai'];
  const clones = pick.map((k) => {{
    setP08Quad(k);
    return cloneSlideWithCanvases(slide, 'quad-' + k);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-th-slide');
  if (!slide) return;
  const clones = [0, 4, 6].map((idx) => {{
    setP08ThIdx(idx);
    return cloneSlideWithCanvases(slide, 'th-' + idx);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-def-slide');
  if (!slide) return;
  const clones = [0, 4].map((idx) => {{
    setP08Def(idx);
    return cloneSlideWithCanvases(slide, 'def-' + idx);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});
"""
