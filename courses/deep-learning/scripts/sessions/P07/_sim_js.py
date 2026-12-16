"""Interactive JS payload for P07 Half-Project 2 v3: 3 pedagogical interactive widgets + PDF/PPTX expanders.

Upgrades (v3 — Informatif, Jelas & Terstruktur):
- Widget #1 (5 Kandidat CNN): menampilkan Hipotesis Awal + Temuan Nyata di Validation agar tidak membingungkan pemula.
- Widget #2 (Run A vs Run B): slider per epoch dengan grafik lebar 860x245 dan status callback nyata.
- Widget #3 (Per-Kelas): dilengkapi interpretasi praktis otomatis untuk setiap karakter (TP/FP/FN/TN -> arti nyata).
"""

from __future__ import annotations

import json


def build_sim_js(d: dict) -> str:
    payload = {
        "classes": d["classes"],
        "class_labels": d["class_labels"],
        "candidates": d["candidates"],
        "winner_key": d["winner_selection"]["winner_key"],
        "training": {
            "runA": d["training"]["runA"],
            "runB": d["training"]["runB"],
            "selected_run": d["training"]["selected_run"],
            "history_runA": d["training"]["history_runA"],
            "history_runB": d["training"]["history_runB"],
        },
        "per_class": d["evaluation"]["overall"]["per_class"],
        "macro_f1": d["evaluation"]["overall"]["macro_f1"],
    }
    data_json = json.dumps(payload, ensure_ascii=False)
    return f"""
const P07 = {data_json};

function p07FmtInt(n) {{
  return Math.round(Number(n) || 0).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, '.');
}}
function p07FmtPct(n) {{
  return (Number(n) || 0).toFixed(1) + '%';
}}

// ============================================================================
// WIDGET #1 (S12): INSPEKTOR 5 KANDIDAT CNN (HIPOTESIS vs TEMUAN NYATA)
// ============================================================================
let p07CandKey = P07.winner_key;

function p07CandFinding(c) {{
  if (c.selected) {{
    return 'Temuan Nyata: Paling stabil pada dataset kecil — val_loss turun mulus hingga ' + Number(c.best_val_loss).toFixed(2) + ' dengan Val Macro-F1 tertinggi (' + p07FmtPct(c.val_macro_f1) + ').';
  }}
  if (c.key === 'c1_kecil') {{
    return 'Temuan Nyata: Underfitting — kapasitas 3 blok (' + p07FmtInt(c.params) + ' params) terlalu sempit sehingga Train Acc tertahan di ' + p07FmtPct(c.best_train_acc) + '.';
  }}
  if (c.key === 'c3_sedang_gmp_bn') {{
    return 'Temuan Nyata: BatchNorm dengan batch kecil (16) cepat menghafal 8 lokasi Train namun gagal pindah ke 3 lokasi Val baru (domain shift, Val F1 ' + p07FmtPct(c.val_macro_f1) + ').';
  }}
  if (c.key === 'c4_bad_lr') {{
    return 'Temuan Nyata: Learning Rate 1e-2 terlalu besar — langkah pembaruan bobot melompat melewati titik optimal (val_loss tidak stabil, Val F1 ' + p07FmtPct(c.val_macro_f1) + ').';
  }}
  if (c.key === 'c5_besar_flat') {{
    return 'Temuan Nyata: Overfitting cepat — Flatten+Dense meledakkan bobot jadi 2,2 juta (22× lebih besar dari C2) sehingga mulai menghafal setelah Epoch ' + c.best_epoch + '.';
  }}
  return 'Temuan Nyata: Val Macro-F1 ' + p07FmtPct(c.val_macro_f1) + ' pada Epoch ' + c.best_epoch + '/' + c.epochs_ran + '.';
}}

function setP07Cand(key) {{
  p07CandKey = key;
  renderP07Cand();
}}

function renderP07Cand() {{
  const c = P07.candidates.find((x) => x.key === p07CandKey) || P07.candidates[0];
  if (!c) return;
  P07.candidates.forEach((item) => {{
    const card = document.getElementById('cand-card-' + item.key);
    if (!card) return;
    if (item.key === c.key) {{
      card.style.borderColor = item.selected ? '#137333' : '#1A73E8';
      card.style.background = item.selected ? '#E6F4EA' : '#E8F0FE';
      card.style.boxShadow = '0 6px 16px rgba(26,115,232,0.16)';
    }} else {{
      card.style.borderColor = '#DADCE0';
      card.style.background = '#FFFFFF';
      card.style.boxShadow = 'none';
    }}
  }});

  const ttl = document.getElementById('cand-det-title');
  const badge = document.getElementById('cand-det-badge');
  const lesson = document.getElementById('cand-det-lesson');
  const kpi = document.getElementById('cand-det-kpi');
  const stack = document.getElementById('cand-det-stack');
  if (!ttl) return;

  ttl.textContent = c.code + ' · ' + c.label;
  if (c.selected) {{
    badge.textContent = '★ PEMENANG VALIDATION';
    badge.className = 'pill green';
  }} else if (c.key === 'c1_kecil') {{
    badge.textContent = 'Underfit (3 Blok)';
    badge.className = 'pill red';
  }} else if (c.key === 'c3_sedang_gmp_bn') {{
    badge.textContent = 'BN Domain Shift';
    badge.className = 'pill yellow';
  }} else if (c.key === 'c4_bad_lr') {{
    badge.textContent = 'LR Terlalu Besar';
    badge.className = 'pill red';
  }} else if (c.key === 'c5_besar_flat') {{
    badge.textContent = 'Overfit (22× Params)';
    badge.className = 'pill red';
  }} else {{
    badge.textContent = 'Kandidat Pembanding';
    badge.className = 'pill blue';
  }}

  lesson.innerHTML = '<strong>Tujuan Uji:</strong> ' + c.lesson + '<br/><span style="color:#137333; font-weight:600;">' + p07CandFinding(c) + '</span>';
  const bnTxt = c.use_bn ? 'Ya (+BN)' : 'Tidak';
  const l2Txt = (Number(c.l2) > 0) ? (' · L2=' + Number(c.l2).toExponential(0)) : '';
  const headTxt = c.head === 'gap' ? 'GlobalAvgPool2D' : (c.head === 'gap_gmp' ? 'GAP + GMP Concat' : ('Flatten + Dense ' + c.dense_units));
  kpi.innerHTML = `
    <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:9px; padding:8px 11px;">
      <div style="font-size:9.3px; color:#5F6368; font-weight:700;">PARAMETERS</div>
      <div style="font-family:var(--font-code); font-size:14px; font-weight:700; color:#202124;">${{p07FmtInt(c.params)}}</div>
      <div style="font-size:9.3px; color:#5F6368;">Bobot ${{Number(c.size_mb).toFixed(2)}} MB</div>
    </div>
    <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:9px; padding:8px 11px;">
      <div style="font-size:9.3px; color:#1A73E8; font-weight:700;">VAL ACCURACY</div>
      <div style="font-family:var(--font-code); font-size:14px; font-weight:700; color:#1A73E8;">${{p07FmtPct(c.val_acc)}}</div>
      <div style="font-size:9.3px; color:#3C4043;">Best Ep ${{c.best_epoch}}/${{c.epochs_ran}}</div>
    </div>
    <div style="background:#E6F4EA; border:1px solid #A8DAB5; border-radius:9px; padding:8px 11px;">
      <div style="font-size:9.3px; color:#137333; font-weight:700;">VAL MACRO-F1</div>
      <div style="font-family:var(--font-code); font-size:14px; font-weight:700; color:#137333;">${{p07FmtPct(c.val_macro_f1)}}</div>
      <div style="font-size:9.3px; color:#3C4043;">Train Acc ${{p07FmtPct(c.best_train_acc)}}</div>
    </div>
    <div style="background:#FEF7E0; border:1px solid #FDE293; border-radius:9px; padding:8px 11px;">
      <div style="font-size:9.3px; color:#B06000; font-weight:700;">HYPERPARAMS</div>
      <div style="font-family:var(--font-code); font-size:11.6px; font-weight:700; color:#202124;">LR=${{Number(c.lr).toExponential(0)}}${{l2Txt}}</div>
      <div style="font-size:9.3px; color:#3C4043;">BN: ${{bnTxt}}</div>
    </div>
  `;

  const blocks = c.blocks === 3 ? ['16 (s2)', '32 (s2)', '64'] : ['16 (s2)', '32 (s2)', '64', '128'];
  const blkHtml = blocks.map((b, i) =>
    `<span style="background:#E8F0FE; color:#1A73E8; border:1px solid #C6DAFC; border-radius:7px; padding:3px 7px; font-family:var(--font-code); font-size:9.4px; font-weight:700;">Conv${{i+1}}:${{b}}${{c.use_bn ? '+BN' : ''}}</span>`
  ).join('<span style="color:#9AA0A6; font-weight:700;">&rarr;</span>');
  stack.innerHTML = blkHtml
    + `<span style="color:#9AA0A6; font-weight:700;">&rarr;</span><span style="background:#FEF7E0; color:#B06000; border:1px solid #FDE293; border-radius:7px; padding:3px 7px; font-family:var(--font-code); font-size:9.4px; font-weight:700;">${{headTxt}}</span>`
    + `<span style="color:#9AA0A6; font-weight:700;">&rarr;</span><span style="background:#E6F4EA; color:#137333; border:1px solid #A8DAB5; border-radius:7px; padding:3px 7px; font-family:var(--font-code); font-size:9.4px; font-weight:700;">Softmax 5</span>`;
}}

// ============================================================================
// WIDGET #2 (S23): RUN A vs RUN B EPOCH SLIDER (WIDE 860x245 VIEWBOX)
// ============================================================================
const maxEpA = P07.training.history_runA.epochs.length;
const maxEpB = P07.training.history_runB.epochs.length;
const maxEpBoth = Math.max(maxEpA, maxEpB);
const bestEpSelected = P07.training[P07.training.selected_run].best_epoch;
let p07RunEp = bestEpSelected;

function setP07RunEpoch(ep) {{
  p07RunEp = Math.max(1, Math.min(maxEpBoth, Number(ep) || 1));
  const sl = document.getElementById('run-ep-slider');
  if (sl) sl.value = String(p07RunEp);
  renderP07RunChart();
}}

function renderP07RunChart() {{
  const svg = document.getElementById('run-compare-svg');
  const lbl = document.getElementById('run-ep-label');
  const boxA = document.getElementById('run-kpi-a');
  const boxB = document.getElementById('run-kpi-b');
  if (!svg) return;

  const hA = P07.training.history_runA;
  const hB = P07.training.history_runB;
  const iA = Math.min(p07RunEp, hA.epochs.length) - 1;
  const iB = Math.min(p07RunEp, hB.epochs.length) - 1;

  if (lbl) lbl.textContent = 'Epoch ' + p07RunEp + ' / ' + maxEpBoth;
  if (boxA) {{
    const stoppedA = p07RunEp > hA.epochs.length ? ' (selesai di Ep ' + hA.epochs.length + ')' : '';
    boxA.innerHTML = `<strong style="color:#1A73E8;">Run A · Tanpa Augmentasi${{stoppedA}}</strong><br/>`
      + `Train Acc: <code>${{hA.accuracy[iA].toFixed(1)}}%</code> &middot; Val Acc: <strong style="color:#1A73E8;">${{hA.val_accuracy[iA].toFixed(1)}}%</strong> &middot; `
      + `Val Loss: <code>${{hA.val_loss[iA].toFixed(3)}}</code> &middot; LR: <code>${{hA.lr[iA].toExponential(1)}}</code>`;
  }}
  if (boxB) {{
    const stoppedB = p07RunEp > hB.epochs.length ? ' (berhenti EarlyStopping di Ep ' + hB.epochs.length + ')' : '';
    boxB.innerHTML = `<strong style="color:#137333;">Run B · Augmentasi EDA P06${{stoppedB}}</strong><br/>`
      + `Train Acc: <code>${{hB.accuracy[iB].toFixed(1)}}%</code> &middot; Val Acc: <strong style="color:#137333;">${{hB.val_accuracy[iB].toFixed(1)}}%</strong> &middot; `
      + `Val Loss: <code>${{hB.val_loss[iB].toFixed(3)}}</code> &middot; LR: <code>${{hB.lr[iB].toExponential(1)}}</code>`;
  }}

  const W = 860, H = 245, padL = 48, padR = 24, padT = 24, padB = 32;
  const plotW = W - padL - padR, plotH = H - padT - padB;
  const xOf = (ep) => padL + ((ep - 1) / Math.max(1, maxEpBoth - 1)) * plotW;
  const yOf = (pct) => padT + (1 - Math.max(0, Math.min(100, pct)) / 100) * plotH;
  const pts = (arr) => arr.map((v, idx) => `${{xOf(idx + 1).toFixed(1)}},${{yOf(v).toFixed(1)}}`).join(' ');

  let out = `<rect x="0" y="0" width="${{W}}" height="${{H}}" rx="10" fill="#FFFFFF"/>`;
  [0, 25, 50, 75, 100].forEach((g) => {{
    const yy = yOf(g);
    out += `<line x1="${{padL}}" y1="${{yy}}" x2="${{W - padR}}" y2="${{yy}}" stroke="#ECEFF1" stroke-width="1"/>`;
    out += `<text x="${{padL - 8}}" y="${{yy + 4}}" text-anchor="end" font-family="Roboto Mono, monospace" font-size="10.5" fill="#5F6368">${{g}}%</text>`;
  }});
  out += `<line x1="${{padL}}" y1="${{padT}}" x2="${{padL}}" y2="${{H - padB}}" stroke="#DADCE0"/>`;
  out += `<line x1="${{padL}}" y1="${{H - padB}}" x2="${{W - padR}}" y2="${{H - padB}}" stroke="#DADCE0"/>`;

  out += `<polyline fill="none" stroke="#8AB4F8" stroke-width="1.8" stroke-dasharray="5,3" points="${{pts(hA.accuracy)}}"/>`;
  out += `<polyline fill="none" stroke="#1A73E8" stroke-width="2.8" points="${{pts(hA.val_accuracy)}}"/>`;
  out += `<polyline fill="none" stroke="#81C995" stroke-width="1.8" stroke-dasharray="5,3" points="${{pts(hB.accuracy)}}"/>`;
  out += `<polyline fill="none" stroke="#137333" stroke-width="2.8" points="${{pts(hB.val_accuracy)}}"/>`;

  const cx = xOf(p07RunEp);
  const yA = yOf(hA.val_accuracy[iA]);
  const yB = yOf(hB.val_accuracy[iB]);
  out += `<line x1="${{cx.toFixed(1)}}" y1="${{padT}}" x2="${{cx.toFixed(1)}}" y2="${{H - padB}}" stroke="#EA4335" stroke-width="2" stroke-dasharray="5,3"/>`;
  out += `<circle cx="${{xOf(iA + 1).toFixed(1)}}" cy="${{yA.toFixed(1)}}" r="5.5" fill="#1A73E8" stroke="#FFF" stroke-width="1.8"/>`;
  out += `<circle cx="${{xOf(iB + 1).toFixed(1)}}" cy="${{yB.toFixed(1)}}" r="5.5" fill="#137333" stroke="#FFF" stroke-width="1.8"/>`;

  const txOff = (cx > W - 140) ? -10 : 10;
  const anchor = (cx > W - 140) ? 'end' : 'start';
  out += `<text x="${{(cx + txOff).toFixed(1)}}" y="${{Math.max(padT + 12, yB - 8).toFixed(1)}}" text-anchor="${{anchor}}" font-family="Roboto Mono, monospace" font-size="10.5" font-weight="700" fill="#137333">B: ${{hB.val_accuracy[iB].toFixed(1)}}%</text>`;
  out += `<text x="${{(cx + txOff).toFixed(1)}}" y="${{Math.min(H - padB - 6, yA + 16).toFixed(1)}}" text-anchor="${{anchor}}" font-family="Roboto Mono, monospace" font-size="10.5" font-weight="700" fill="#1A73E8">A: ${{hA.val_accuracy[iA].toFixed(1)}}%</text>`;

  out += `<text x="${{(padL + W - padR) / 2}}" y="${{H - 7}}" text-anchor="middle" font-family="Roboto, Arial" font-size="11" font-weight="700" fill="#5F6368">Epoch (1 s.d. ${{maxEpBoth}})</text>`;
  out += `<rect x="${{padL + 8}}" y="6" width="16" height="4.5" rx="2" fill="#1A73E8"/><text x="${{padL + 30}}" y="12" font-size="10.5" font-weight="700" fill="#1A73E8">Run A Val (Tanpa Aug)</text>`;
  out += `<rect x="${{padL + 185}}" y="6" width="16" height="4.5" rx="2" fill="#137333"/><text x="${{padL + 207}}" y="12" font-size="10.5" font-weight="700" fill="#137333">Run B Val (Aug EDA P06)</text>`;
  out += `<text x="${{padL + 380}}" y="12" font-size="10" fill="#5F6368">(Garis putus-putus = Train Accuracy)</text>`;
  svg.innerHTML = out;
}}

// ============================================================================
// WIDGET #3 (S33): INSPEKSI PER-KELAS + ARTI PRAKTIS OTOMATIS
// ============================================================================
let p07ClsIdx = 0;

function p07ClsInsight(row) {{
  if (row.tp === 0) {{
    return 'Arti Praktis: Blind spot — dari ' + row.support + ' foto ' + row.label + ' di Test Set, belum ada yang berhasil dikenali (prioritas utama bedah Grad-CAM P08).';
  }}
  if (row.precision >= 85 && row.recall < 55) {{
    return 'Arti Praktis: Sangat hati-hati — setiap kali menebak ' + row.label + ' hampir selalu tepat (' + row.precision.toFixed(0) + '%), namun masih melewatkan ' + row.fn + ' foto asli.';
  }}
  if (row.recall >= 70 && row.precision < 55) {{
    return 'Arti Praktis: Daya tangkap tinggi (' + row.tp + '/' + row.support + ' ketemu), tetapi terlalu agresif menuduh ' + row.fp + ' foto karakter lain sebagai ' + row.label + '.';
  }}
  return 'Arti Praktis: Seimbang sedang — berhasil menemukan ' + row.tp + '/' + row.support + ' foto ' + row.label + ' dengan ' + row.fp + ' salah tuduh.';
}}

function setP07Cls(idx) {{
  p07ClsIdx = Math.max(0, Math.min(P07.per_class.length - 1, Number(idx) || 0));
  renderP07Cls();
}}

function renderP07Cls() {{
  const row = P07.per_class[p07ClsIdx];
  if (!row) return;
  P07.per_class.forEach((_, i) => {{
    const btn = document.getElementById('cls-btn-' + i);
    if (btn) btn.className = (i === p07ClsIdx) ? 'btn-ui' : 'btn-ui outline';
    const barRow = document.getElementById('cls-bar-row-' + i);
    if (barRow) {{
      barRow.style.background = (i === p07ClsIdx) ? '#E8F0FE' : '#FFFFFF';
      barRow.style.borderColor = (i === p07ClsIdx) ? '#4285F4' : '#E0E3E7';
    }}
  }});

  const img = document.getElementById('cls-det-img');
  const ttl = document.getElementById('cls-det-title');
  const mat = document.getElementById('cls-det-mat');
  const frm = document.getElementById('cls-det-formula');
  if (!ttl) return;

  if (img) img.src = 'assets/P07/thumb_' + row.class_name + '.jpg';
  ttl.textContent = row.label + ' (Support = ' + row.support + ' foto Test)';
  mat.innerHTML = `
    <div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:9px; padding:7px; text-align:center;">
      <div style="font-size:9.2px; font-weight:700; color:#137333;">TP (Benar ${{row.label}})</div>
      <div style="font-family:var(--font-code); font-size:19px; font-weight:700; color:#137333;">${{row.tp}}</div>
    </div>
    <div style="background:#FCE8E6; border:1.5px solid #EA4335; border-radius:9px; padding:7px; text-align:center;">
      <div style="font-size:9.2px; font-weight:700; color:#C5221F;">FP (Salah Tuduh)</div>
      <div style="font-family:var(--font-code); font-size:19px; font-weight:700; color:#C5221F;">${{row.fp}}</div>
    </div>
    <div style="background:#FEF7E0; border:1.5px solid #FBBC04; border-radius:9px; padding:7px; text-align:center;">
      <div style="font-size:9.2px; font-weight:700; color:#B06000;">FN (Terlewat)</div>
      <div style="font-family:var(--font-code); font-size:19px; font-weight:700; color:#B06000;">${{row.fn}}</div>
    </div>
    <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:9px; padding:7px; text-align:center;">
      <div style="font-size:9.2px; font-weight:700; color:#5F6368;">TN (Benar Bukan)</div>
      <div style="font-family:var(--font-code); font-size:19px; font-weight:700; color:#3C4043;">${{row.tn}}</div>
    </div>
  `;
  frm.innerHTML = `
    <div><strong style="color:#1A73E8;">Precision</strong> = TP / (TP+FP) = <code>${{row.tp}} / (${{row.tp}}+${{row.fp}})</code> = <strong>${{row.precision.toFixed(1)}}%</strong></div>
    <div><strong style="color:#B06000;">Recall</strong> = TP / (TP+FN) = <code>${{row.tp}} / (${{row.tp}}+${{row.fn}})</code> = <strong>${{row.recall.toFixed(1)}}%</strong></div>
    <div><strong style="color:#137333;">F1-Score</strong> = 2&times;P&times;R / (P+R) = <strong style="font-size:12.5px;">${{row.f1.toFixed(1)}}%</strong></div>
    <div style="margin-top:6px; padding-top:6px; border-top:1px dashed #DADCE0; font-size:10.8px; color:#202124; line-height:1.45;">${{p07ClsInsight(row)}}</div>
  `;
}}

(function initP07Widgets() {{
  renderP07Cand();
  setP07RunEpoch(bestEpSelected);
  let bestC = 0;
  P07.per_class.forEach((r, i) => {{ if (r.f1 > P07.per_class[bestC].f1) bestC = i; }});
  setP07Cls(bestC);
}})();

// ============================================================================
// PDF / PPTX INTERACTIVE EXPANDERS (Generic Exporter Contract)
// ============================================================================
window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-cand-slide');
  if (!slide) return;
  const pickKeys = Array.from(new Set(['c1_kecil', 'c3_sedang_gmp_bn', 'c4_bad_lr', P07.winner_key]));
  const clones = pickKeys.map((k) => {{
    setP07Cand(k);
    return cloneSlideWithCanvases(slide, 'cand-' + k);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-run-slide');
  if (!slide) return;
  const pickEps = Array.from(new Set([bestEpSelected, maxEpBoth]));
  const clones = pickEps.map((ep) => {{
    setP07RunEpoch(ep);
    return cloneSlideWithCanvases(slide, 'ep-' + ep);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-cls-slide');
  if (!slide) return;
  let bestI = 0, worstI = 0;
  P07.per_class.forEach((r, i) => {{
    if (r.f1 > P07.per_class[bestI].f1) bestI = i;
    if (r.f1 < P07.per_class[worstI].f1) worstI = i;
  }});
  const pickCls = Array.from(new Set([bestI, worstI]));
  const clones = pickCls.map((ci) => {{
    setP07Cls(ci);
    return cloneSlideWithCanvases(slide, 'cls-' + ci);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});
"""
