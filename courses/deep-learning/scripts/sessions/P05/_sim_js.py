"""Interactive JS payload for P05 (100% Pure CNN): 4 interactive simulators + PDF/PPTX expanders."""

from __future__ import annotations

import json


def build_sim_js(d: dict) -> str:
    data_json = json.dumps(d, ensure_ascii=False)
    return f"""
const P05 = {data_json};
const P05_CLS = P05.classes;
const P05_LBL = P05.class_labels;
const CAND_MAP = {{}};
P05.candidates.forEach((c) => {{ CAND_MAP[c.key] = c; }});

function fmtDot(n) {{
  return Math.round(n).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, '.');
}}
function fmtIdNum(n, dec) {{
  const parts = n.toFixed(dec).split('.');
  parts[0] = parts[0].replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, '.');
  return dec > 0 ? parts.join(',') : parts[0];
}}

function pulseSyncCard(prefix, idx) {{
  document.querySelectorAll(`[id^="${{prefix}}-"]`).forEach((el) => el.classList.remove('active'));
  if (idx !== null && idx !== undefined) {{
    const t = document.getElementById(`${{prefix}}-${{idx}}`);
    if (t) t.classList.add('active');
  }}
}}

// ============================================================================
// MICRO-SIMULATOR S06: LIVE KERNEL & FILTER PARAMETER CALCULATOR
// ============================================================================
let k06Kernel = 3;
let k06Filters = 32;

function setK06Kernel(k) {{
  k06Kernel = k;
  renderK06Calc();
}}
function setK06Filters(f) {{
  k06Filters = f;
  renderK06Calc();
}}
function renderK06Calc() {{
  [3, 5].forEach((k) => {{
    const b = document.getElementById('k06-k-' + k);
    if (b) b.className = (k === k06Kernel) ? 'btn-ui' : 'btn-ui outline';
  }});
  [1, 16, 32, 64].forEach((f) => {{
    const b = document.getElementById('k06-f-' + f);
    if (b) b.className = (f === k06Filters) ? 'btn-ui' : 'btn-ui outline';
  }});
  const perF = k06Kernel * k06Kernel * 3 + 1;
  const tot = perF * k06Filters;
  const fEl = document.getElementById('k06-formula');
  const tEl = document.getElementById('k06-total');
  const cEl = document.getElementById('k06-code');
  if (fEl) fEl.innerHTML = `(${{k06Kernel}}&times;${{k06Kernel}}&times;3 + 1 Bias = ${{perF}}) &times; ${{k06Filters}} filter`;
  if (tEl) tEl.textContent = fmtDot(tot) + ' Parameters';
  if (cEl) cEl.textContent = `Conv2D(${{k06Filters}}, kernel_size=(${{k06Kernel}}, ${{k06Kernel}}))`;
}}

// ============================================================================
// SIMULATOR #1 (S11): LAB PARAMETERS & HYPERPARAMETERS CNN
// ============================================================================
const CAND_ORDER = ['cnn_kecil', 'cnn_bad_lr', 'cnn_sedang_gap', 'cnn_sweet_flat', 'cnn_raksasa'];
const E2E_WIN_KEY = P05.winner.key;
let selKey = E2E_WIN_KEY;
let selTimer = null;

function setSelectCand(k) {{
  selKey = k;
  renderSelectSim();
}}
function stepSelectCand() {{
  const i = (CAND_ORDER.indexOf(selKey) + 1) % CAND_ORDER.length;
  selKey = CAND_ORDER[i];
  renderSelectSim();
}}
function toggleSelectPlay() {{
  const btn = document.getElementById('sel-play-btn');
  if (selTimer) {{
    clearInterval(selTimer); selTimer = null;
    if (btn) btn.innerHTML = '&#9654; Play 5 Kandidat';
  }} else {{
    stepSelectCand();
    selTimer = setInterval(stepSelectCand, 1700);
    if (btn) btn.innerHTML = '&#10074;&#10074; Pause';
  }}
}}

function renderSelectSim() {{
  const c = CAND_MAP[selKey];
  if (!c) return;
  CAND_ORDER.forEach((k) => {{
    const b = document.getElementById('sel-btn-' + k);
    if (b) b.className = (k === selKey) ? 'btn-ui' : 'btn-ui outline';
  }});

  const ttl = document.getElementById('sel-title-pill');
  const vrd = document.getElementById('sel-verdict-pill');
  if (ttl) ttl.textContent = 'Kandidat: ' + c.label;
  if (vrd) {{
    if (c.selected) {{
      vrd.textContent = 'Pemenang Validation (Terpilih!)'; vrd.className = 'pill green';
    }} else if (c.key === 'cnn_kecil') {{
      vrd.textContent = 'Underfitting (Terlalu Mini)'; vrd.className = 'pill red';
    }} else if (c.key === 'cnn_bad_lr') {{
      vrd.textContent = 'Gagal Hyperparam (LR Terlalu Besar)'; vrd.className = 'pill yellow';
    }} else if (c.key === 'cnn_sedang_gap') {{
      vrd.textContent = 'Ringan (0,39 MB), Terkompresi GAP'; vrd.className = 'pill blue';
    }} else {{
      vrd.textContent = 'Overfitting (Terlalu Rakus)'; vrd.className = 'pill red';
    }}
  }}

  const kTot = document.getElementById('sel-k-tot');
  const kHyp = document.getElementById('sel-k-hyp');
  const kMb = document.getElementById('sel-k-mb');
  const kVal = document.getElementById('sel-k-val');
  if (kTot) kTot.textContent = c.total_params >= 1e6 ? (c.total_params / 1e6).toFixed(2).replace('.', ',') + 'M' : fmtDot(c.total_params);
  if (kHyp) kHyp.textContent = c.head_type + ' · LR ' + c.lr;
  if (kMb) kMb.textContent = c.size_mb.toFixed(2).replace('.', ',') + ' MB';
  if (kVal) kVal.textContent = c.val_acc.toFixed(1).replace('.', ',') + '%';

  const kValBox = kVal ? kVal.parentElement : null;
  if (kValBox) {{
    kValBox.style.background = c.selected ? '#E6F4EA' : (c.val_acc < 25 ? '#FCE8E6' : '#E8F0FE');
    kValBox.style.borderColor = c.selected ? '#A8DAB5' : (c.val_acc < 25 ? '#F6AEA9' : '#C6DAFC');
  }}
  if (kVal) kVal.style.color = c.selected ? '#137333' : (c.val_acc < 25 ? '#C5221F' : '#1A73E8');

  const ratio = fmtIdNum(c.trainable_params / P05.splits.train.total, 1);
  const pb = document.getElementById('sel-param-breakdown');
  if (pb) {{
    pb.innerHTML = `<strong>Arsitektur:</strong> <code>${{c.arch_desc}}</code><br/><strong>Hyperparameters:</strong> <code>${{c.hyper_desc}}</code><br/><strong>Parameters:</strong> <strong style="color:#1A73E8;">${{fmtDot(c.trainable_params)}}</strong> (<code>${{ratio}}</code> param/foto Train, <code>${{c.latency_ms}} ms</code>).`;
  }}
  const dg = document.getElementById('sel-diagnosis');
  if (dg) dg.innerHTML = c.note;

  const bn = document.getElementById('sel-bottom-note');
  if (bn) {{
    bn.textContent = c.selected
      ? `Pemenang Validation: ${{c.label}} (${{c.val_acc}}%) dengan ${{fmtDot(c.trainable_params)}} params (${{c.size_mb}} MB)!`
      : c.note;
  }}

  const svg = document.getElementById('sel-svg');
  if (!svg) return;
  const posMap = {{
    cnn_kecil: 88,
    cnn_bad_lr: 198,
    cnn_sedang_gap: 235,
    cnn_sweet_flat: 300,
    cnn_raksasa: 465,
  }};
  const mx = posMap[selKey] || 300;
  const mCol = c.selected ? '#137333' : (c.key === 'cnn_kecil' || c.key === 'cnn_raksasa' ? '#C5221F' : (c.key === 'cnn_bad_lr' ? '#B06000' : '#1A73E8'));

  let h = '';
  h += '<rect x="35" y="20" width="135" height="162" rx="8" fill="#FCE8E6" opacity="0.55"/>';
  h += '<rect x="175" y="20" width="175" height="162" rx="8" fill="#E6F4EA" opacity="0.65"/>';
  h += '<rect x="355" y="20" width="165" height="162" rx="8" fill="#FCE8E6" opacity="0.55"/>';
  h += '<text x="102" y="38" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#C5221F">Underfitting</text>';
  h += '<text x="262" y="38" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#137333">Sweet Spot CNN</text>';
  h += '<text x="438" y="38" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="700" fill="#C5221F">Overfit / Terlalu Berat</text>';

  h += '<path d="M 48 158 Q 190 120 300 84 T 505 56" fill="none" stroke="#EA4335" stroke-width="2.4" stroke-dasharray="5,4"/>';
  h += '<text x="502" y="76" text-anchor="end" font-family="Roboto, Arial" font-size="9.5" font-weight="700" fill="#EA4335">Akurasi Train</text>';
  h += '<path d="M 48 164 Q 160 156 262 110 Q 302 82 340 108 T 505 152" fill="none" stroke="#1A73E8" stroke-width="3"/>';
  h += '<text x="498" y="166" text-anchor="end" font-family="Roboto, Arial" font-size="9.5" font-weight="700" fill="#1A73E8">Generalisasi Validation</text>';

  h += '<line x1="35" y1="184" x2="520" y2="184" stroke="#5F6368" stroke-width="1.4"/>';
  h += '<text x="275" y="216" text-anchor="middle" font-family="Roboto, Arial" font-size="9.6" fill="#5F6368">Kapasitas Parameters CNN (5,7K &rarr; 102K &rarr; 2,45M &rarr; 9,53M) + Setelan Hyperparameters</text>';

  const markerY = c.key === 'cnn_kecil' ? 160 : (c.key === 'cnn_bad_lr' ? 156 : (c.key === 'cnn_sedang_gap' ? 120 : (c.key === 'cnn_sweet_flat' ? 92 : 142)));
  h += `<line x1="${{mx}}" y1="45" x2="${{mx}}" y2="184" stroke="${{mCol}}" stroke-width="2.4" stroke-dasharray="4,3"/>`;
  h += `<circle cx="${{mx}}" cy="${{markerY}}" r="6.5" fill="${{mCol}}" stroke="#FFF" stroke-width="2"/>`;
  h += `<rect x="${{Math.max(40, Math.min(358, mx - 82))}}" y="188" width="164" height="20" rx="10" fill="${{mCol}}"/>`;
  h += `<text x="${{Math.max(122, Math.min(440, mx))}}" y="201" text-anchor="middle" font-family="Poppins, Arial" font-size="9.3" font-weight="700" fill="#FFF">${{c.label.split(' (')[0]}} (${{c.val_acc}}%)</text>`;
  svg.innerHTML = h;
}}

// ============================================================================
// SIMULATOR #2 (S17): KURVA TRAINING EPOCH & CALLBACKS (REAL CNN HISTORIES)
// ============================================================================
let trnMode = 'cnn_sweet_flat';
let trnEp = 1;
let trnTimer = null;

function setTrainSimMode(m) {{
  trnMode = m;
  const hObj = P05.histories[trnMode];
  trnEp = hObj.epochs.length;
  const sl = document.getElementById('trn-ep-slider');
  if (sl) {{
    sl.max = hObj.epochs.length;
    sl.value = trnEp;
  }}
  renderTrainSim();
}}
function setTrainEpoch(ep) {{
  const hObj = P05.histories[trnMode];
  trnEp = Math.max(1, Math.min(hObj.epochs.length, ep));
  renderTrainSim();
}}
function stepTrainEpoch() {{
  const hObj = P05.histories[trnMode];
  trnEp = trnEp >= hObj.epochs.length ? 1 : trnEp + 1;
  renderTrainSim();
}}
function resetTrainSim() {{
  if (trnTimer) toggleTrainPlay();
  trnEp = 1;
  renderTrainSim();
}}
function toggleTrainPlay() {{
  const btn = document.getElementById('trn-play-btn');
  if (trnTimer) {{
    clearInterval(trnTimer); trnTimer = null;
    if (btn) btn.innerHTML = '&#9654; Play Epoch';
  }} else {{
    const hObj = P05.histories[trnMode];
    if (trnEp >= hObj.epochs.length) trnEp = 1;
    renderTrainSim();
    trnTimer = setInterval(() => {{
      const maxE = P05.histories[trnMode].epochs.length;
      if (trnEp >= maxE) {{
        toggleTrainPlay();
      }} else {{
        trnEp += 1;
        renderTrainSim();
      }}
    }}, 360);
    if (btn) btn.innerHTML = '&#10074;&#10074; Pause';
  }}
}}

function renderTrainSim() {{
  const hObj = P05.histories[trnMode];
  if (!hObj) return;
  ['cnn_kecil', 'cnn_sweet_flat', 'cnn_raksasa'].forEach((k) => {{
    const b = document.getElementById('trn-btn-' + k);
    if (b) b.className = (k === trnMode) ? 'btn-ui' : 'btn-ui outline';
  }});
  const sl = document.getElementById('trn-ep-slider');
  const elbl = document.getElementById('trn-ep-lbl');
  if (sl) {{ sl.max = hObj.epochs.length; sl.value = trnEp; }}
  if (elbl) elbl.textContent = trnEp + '/' + hObj.epochs.length;

  const idx = trnEp - 1;
  const tLoss = hObj.train_loss[idx], vLoss = hObj.val_loss[idx];
  const tAcc = hObj.train_acc[idx], vAcc = hObj.val_acc[idx];

  const pill = document.getElementById('trn-pill-mode');
  if (pill) {{
    pill.textContent = trnMode === 'cnn_kecil'
      ? 'CNN Kecil 5,7K (Underfitting)'
      : (trnMode === 'cnn_sweet_flat' ? 'CNN 3 Blok Flatten (Pemenang Val)' : 'CNN Raksasa 9,53M (Overfitting Parah!)');
    pill.className = trnMode === 'cnn_sweet_flat' ? 'pill green' : (trnMode === 'cnn_kecil' ? 'pill red' : 'pill yellow');
  }}
  const rd = document.getElementById('trn-epoch-readout');
  if (rd) {{
    rd.innerHTML = `<strong>Epoch ${{trnEp}}</strong>: Train Acc <code>${{tAcc}}%</code> vs Val Acc <code>${{vAcc}}%</code><br/>Train Loss <code>${{tLoss.toFixed(3)}}</code> vs Val Loss <code>${{vLoss.toFixed(3)}}</code>.`;
  }}
  const cb = document.getElementById('trn-cb-status');
  if (cb) {{
    const beIdx = hObj.best_epoch - 1;
    const beVa = hObj.val_acc[beIdx];
    const beVl = hObj.val_loss[beIdx];
    if (trnMode === 'cnn_kecil') {{
      cb.innerHTML = `Loss macet di sekitar <code>1,60</code>! Kapasitas <code>5.701</code> params terlalu sempit (Underfitting) walau berjalan penuh.`;
    }} else if (trnMode === 'cnn_sweet_flat') {{
      cb.innerHTML = `<strong>Perhatian:</strong> Epoch terakhir (Ep ${{hObj.epochs.length}}: <code>${{hObj.val_acc[hObj.epochs.length-1]}}%</code>, Val Loss <code>${{hObj.val_loss[hObj.epochs.length-1].toFixed(2)}}</code>) <em>&ne;</em> bobot disimpan! <code>EarlyStopping</code> memulihkan <strong>Ep ${{hObj.best_epoch}}</strong> (<code>Val Loss ${{beVl.toFixed(2)}}</code>, <code>Val ${{beVa}}%</code>).`;
    }} else {{
      cb.innerHTML = `Overfit terlihat jelas: Train naik ke <strong>${{tAcc}}%</strong> tapi Val Loss meledak ke <code>${{vLoss.toFixed(2)}}</code>! <code>EarlyStopping</code> stop &amp; pulihkan <strong>Ep ${{hObj.best_epoch}}</strong> (<code>Val ${{beVa}}%</code>).`;
    }}
  }}
  const bot = document.getElementById('trn-bottom-bar');
  if (bot) {{
    const beIdx = hObj.best_epoch - 1;
    bot.innerHTML = `<span>Bobot Tersimpan: Ep ${{hObj.best_epoch}} (Val ${{hObj.val_acc[beIdx]}}% &middot; Loss ${{hObj.val_loss[beIdx].toFixed(2)}})</span><span>Ep Aktif: ${{trnEp}} (Loss ${{vLoss.toFixed(2)}})</span>`;
  }}

  const svg = document.getElementById('trn-svg');
  if (!svg) return;
  const maxEp = hObj.epochs.length;
  const lossCap = Math.max(2.0, Math.ceil(Math.max(...hObj.val_loss) * 2) / 2);
  const pxL = (e) => 42 + ((e - 1) / Math.max(1, maxEp - 1)) * 218;
  const pyL = (val) => 205 - Math.min(lossCap, Math.max(0.0, val)) / lossCap * 175;
  const pxA = (e) => 318 + ((e - 1) / Math.max(1, maxEp - 1)) * 218;
  const pyA = (val) => 205 - (Math.min(100, Math.max(0, val)) / 100.0) * 175;

  let h = '';
  h += '<text x="150" y="15" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#202124">Kurva Loss (Turun = Baik)</text>';
  h += '<text x="427" y="15" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#202124">Kurva Accuracy (Naik = Baik)</text>';
  h += '<rect x="42" y="26" width="218" height="179" fill="#FFFFFF" stroke="#DADCE0"/>';
  h += '<rect x="318" y="26" width="218" height="179" fill="#FFFFFF" stroke="#DADCE0"/>';
  [0.5, 1.0, 1.5, lossCap >= 2.5 ? 2.5 : 2.0].forEach((g) => {{
    if (g > lossCap) return;
    const yy = pyL(g);
    h += `<line x1="42" y1="${{yy}}" x2="260" y2="${{yy}}" stroke="#F1F3F4" stroke-dasharray="3,2"/>`;
    h += `<text x="37" y="${{yy + 3}}" text-anchor="end" font-family="Roboto Mono, monospace" font-size="8" fill="#5F6368">${{g.toFixed(1)}}</text>`;
  }});
  [20, 50, 80, 100].forEach((g) => {{
    const yy = pyA(g);
    h += `<line x1="318" y1="${{yy}}" x2="536" y2="${{yy}}" stroke="#F1F3F4" stroke-dasharray="3,2"/>`;
    h += `<text x="313" y="${{yy + 3}}" text-anchor="end" font-family="Roboto Mono, monospace" font-size="8" fill="#5F6368">${{g}}%</text>`;
  }});

  if (hObj.best_epoch <= trnEp) {{
    const bxL = pxL(hObj.best_epoch), bxA = pxA(hObj.best_epoch);
    if (trnEp > hObj.best_epoch && trnMode !== 'cnn_kecil') {{
      const exL = pxL(trnEp), exA = pxA(trnEp);
      h += `<rect x="${{bxL}}" y="26" width="${{Math.max(0, exL - bxL)}}" height="179" fill="#FCE8E6" opacity="0.5"/>`;
      h += `<rect x="${{bxA}}" y="26" width="${{Math.max(0, exA - bxA)}}" height="179" fill="#FCE8E6" opacity="0.5"/>`;
    }}
    h += `<line x1="${{bxL}}" y1="26" x2="${{bxL}}" y2="205" stroke="#34A853" stroke-width="1.8" stroke-dasharray="4,2"/>`;
    h += `<line x1="${{bxA}}" y1="26" x2="${{bxA}}" y2="205" stroke="#34A853" stroke-width="1.8" stroke-dasharray="4,2"/>`;
  }}

  const pathOf = (arr, xFn, yFn) => arr.slice(0, trnEp).map((v, i) => `${{i === 0 ? 'M' : 'L'}} ${{xFn(i + 1).toFixed(1)}} ${{yFn(v).toFixed(1)}}`).join(' ');
  h += `<path d="${{pathOf(hObj.train_loss, pxL, pyL)}}" fill="none" stroke="#90CAF9" stroke-width="2" stroke-dasharray="4,2"/>`;
  h += `<path d="${{pathOf(hObj.val_loss, pxL, pyL)}}" fill="none" stroke="#1A73E8" stroke-width="2.6"/>`;
  h += `<path d="${{pathOf(hObj.train_acc, pxA, pyA)}}" fill="none" stroke="#F6AEA9" stroke-width="2" stroke-dasharray="4,2"/>`;
  h += `<path d="${{pathOf(hObj.val_acc, pxA, pyA)}}" fill="none" stroke="#137333" stroke-width="2.6"/>`;

  h += `<circle cx="${{pxL(trnEp)}}" cy="${{pyL(vLoss)}}" r="4.5" fill="#1A73E8" stroke="#FFF" stroke-width="1.5"/>`;
  h += `<circle cx="${{pxA(trnEp)}}" cy="${{pyA(vAcc)}}" r="4.5" fill="#137333" stroke="#FFF" stroke-width="1.5"/>`;

  h += '<text x="150" y="228" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#5F6368">Garis Putus = Train &middot; Garis Tebal = Validation</text>';
  h += '<text x="427" y="228" text-anchor="middle" font-family="Roboto, Arial" font-size="9.5" fill="#137333">Garis Hijau Tegak = Best ModelCheckpoint</text>';
  svg.innerHTML = h;
}}

// ============================================================================
// SIMULATOR #3 (S26): KALKULATOR CONFUSION MATRIX & PRECISION / RECALL / F1 LIVE
// ============================================================================
let metActiveCls = 2; // Default: Christoph

function setMetricClass(idx) {{
  metActiveCls = idx;
  const clsInfo = P05.test_eval.per_class[idx];
  document.getElementById('met-sl-tp').value = clsInfo.tp;
  document.getElementById('met-sl-fp').value = clsInfo.fp;
  document.getElementById('met-sl-fn').value = clsInfo.fn;
  P05_CLS.forEach((_, i) => {{
    const b = document.getElementById('met-cls-' + i);
    if (b) b.className = (i === idx) ? 'btn-ui' : 'btn-ui outline';
  }});
  renderMatrixGrid(idx);
  updateCustomMetric(clsInfo.label);
}}

function renderMatrixGrid(activeIdx) {{
  const host = document.getElementById('met-cm-grid');
  if (!host) return;
  const cm = P05.test_eval.all.cm;
  const shortN = ['Ann', 'Els', 'Chr', 'Ola', 'Sve'];
  let tbl = '<table style="width:100%; border-collapse:collapse; text-align:center; font-family:var(--font-code); font-size:10.5px;">';
  tbl += '<thead><tr><th style="font-size:8.8px; color:#5F6368; padding:3px;">Asli \\\\ Pred</th>';
  shortN.forEach((n, c) => {{
    const isC = c === activeIdx;
    tbl += `<th style="padding:3px; color:${{isC ? '#1A73E8' : '#202124'}}; background:${{isC ? '#E8F0FE' : 'transparent'}}; border-radius:4px;">${{n}}</th>`;
  }});
  tbl += '</tr></thead><tbody>';
  cm.forEach((row, r) => {{
    const isR = r === activeIdx;
    tbl += `<tr><td style="padding:3px; font-weight:700; color:${{isR ? '#B06000' : '#202124'}}; background:${{isR ? '#FEF7E0' : 'transparent'}};">${{shortN[r]}}</td>`;
    row.forEach((val, c) => {{
      let bg = '#FFFFFF', fg = '#3C4043', brd = '#DADCE0', fw = '600';
      if (r === activeIdx && c === activeIdx) {{
        bg = '#34A853'; fg = '#FFFFFF'; brd = '#137333'; fw = '800';
      }} else if (c === activeIdx) {{
        bg = '#E8F0FE'; fg = '#1A73E8'; brd = '#90CAF9'; fw = '700';
      }} else if (r === activeIdx) {{
        bg = '#FEF7E0'; fg = '#B06000'; brd = '#FDE293'; fw = '700';
      }} else if (r === c) {{
        bg = '#F1F3F4';
      }}
      tbl += `<td onclick="setMetricClass(${{r}})" style="cursor:pointer; padding:6px 4px; background:${{bg}}; color:${{fg}}; border:1px solid ${{brd}}; font-weight:${{fw}};">${{val}}</td>`;
    }});
    tbl += '</tr>';
  }});
  tbl += '</tbody></table>';
  host.innerHTML = tbl;
}}

function updateCustomMetric(clsName) {{
  const tp = Number((document.getElementById('met-sl-tp') || {{value:7}}).value);
  const fp = Number((document.getElementById('met-sl-fp') || {{value:7}}).value);
  const fn = Number((document.getElementById('met-sl-fn') || {{value:5}}).value);
  document.getElementById('met-v-tp').textContent = tp;
  document.getElementById('met-v-fp').textContent = fp;
  document.getElementById('met-v-fn').textContent = fn;

  const p = (tp + fp) > 0 ? (tp / (tp + fp)) * 100 : 0;
  const r = (tp + fn) > 0 ? (tp / (tp + fn)) * 100 : 0;
  const f1 = (p + r) > 0 ? (2 * p * r / (p + r)) : 0;

  document.getElementById('met-out-p').textContent = p.toFixed(1) + '%';
  document.getElementById('met-bar-p').style.width = Math.min(100, p) + '%';
  document.getElementById('met-eq-p').textContent = `${{tp}} / (${{tp}} + ${{fp}}) = ${{p.toFixed(1)}}%`;

  document.getElementById('met-out-r').textContent = r.toFixed(1) + '%';
  document.getElementById('met-bar-r').style.width = Math.min(100, r) + '%';
  document.getElementById('met-eq-r').textContent = `${{tp}} / (${{tp}} + ${{fn}}) = ${{r.toFixed(1)}}%`;

  document.getElementById('met-out-f1').textContent = f1.toFixed(1) + '%';
  document.getElementById('met-bar-f1').style.width = Math.min(100, f1) + '%';
  document.getElementById('met-eq-f1').textContent = `2xPxR/(P+R) = ${{f1.toFixed(1)}}%`;

  const interp = document.getElementById('met-interp');
  if (interp) {{
    const who = clsName || P05_LBL[metActiveCls] + ' (Custom)';
    if (tp === 0) {{
      interp.innerHTML = `<strong>${{who}}:</strong> <code>TP = 0</code>! Tanpa tebakan benar satu pun, Precision, Recall, dan F1 langsung jatuh ke <strong>0,0%</strong>.`;
    }} else if (p >= r + 15) {{
      interp.innerHTML = `<strong>${{who}}:</strong> Precision jauh lebih tinggi dari Recall &rarr; tebakan tepat saat menebak, tapi masih banyak foto asli terlewat (<code>FN=${{fn}}</code>).`;
    }} else if (r >= p + 15) {{
      interp.innerHTML = `<strong>${{who}}:</strong> Recall tinggi tetapi banyak <em>False Positive</em> (<code>FP=${{fp}}</code>) &rarr; terlalu agresif menebak kelas ini untuk tokoh lain!`;
    }} else {{
      interp.innerHTML = `<strong>${{who}}:</strong> Precision (<code>${{p.toFixed(1)}}%</code>) &amp; Recall (<code>${{r.toFixed(1)}}%</code>) cukup seimbang (<code>TP=${{tp}}, FP=${{fp}}, FN=${{fn}}</code>) &rarr; <strong>F1 = ${{f1.toFixed(1)}}%</strong>.`;
    }}
  }}
}}

// ============================================================================
// SIMULATOR #4 (S29): END-TO-END SELECTION -> TRAINING -> EVALUATION
// ============================================================================
let e2eKey = E2E_WIN_KEY;
let e2eStage = 3; // 0..3
let e2eTimer = null;

function setE2eModel(k) {{ e2eKey = k; renderE2eSim(); }}
function stepE2eStage() {{ e2eStage = (e2eStage + 1) % 4; renderE2eSim(); }}
function resetE2eSim() {{ if (e2eTimer) toggleE2ePlay(); e2eStage = 0; renderE2eSim(); }}
function toggleE2ePlay() {{
  const btn = document.getElementById('e2e-play-btn');
  if (e2eTimer) {{
    clearInterval(e2eTimer); e2eTimer = null;
    if (btn) btn.innerHTML = '&#9654; Play 4 Tahap';
  }} else {{
    e2eStage = 0;
    renderE2eSim();
    e2eTimer = setInterval(() => {{
      if (e2eStage >= 3) {{ toggleE2ePlay(); }}
      else {{ e2eStage += 1; renderE2eSim(); }}
    }}, 1400);
    if (btn) btn.innerHTML = '&#10074;&#10074; Pause';
  }}
}}

function renderE2eSim() {{
  const isWin = e2eKey === E2E_WIN_KEY;
  const bWk = document.getElementById('e2e-mdl-cnn_kecil');
  const bWin = document.getElementById('e2e-mdl-win');
  if (bWk) bWk.className = !isWin ? 'btn-ui' : 'btn-ui outline';
  if (bWin) bWin.className = isWin ? 'btn-ui' : 'btn-ui outline';
  pulseSyncCard('sc-e2e', e2eStage);

  const hp = document.getElementById('e2e-head-pill');
  const sp = document.getElementById('e2e-stage-pill');
  const stLine = document.getElementById('e2e-status-line');
  if (hp) hp.textContent = 'Model: ' + (isWin ? P05.winner.label : P05.test_eval.weak_compare.label);
  const stNames = ['Tahap 1/4 · Params & Hyper', 'Tahap 2/4 · Train/Val', 'Tahap 3/4 · Buka Test Vault', 'Tahap 4/4 · Matrix & Metrik'];
  if (sp) sp.textContent = stNames[e2eStage];

  const svg = document.getElementById('e2e-svg');
  if (!svg) return;

  const boxCols = ['#4285F4', '#EA4335', '#FBBC04', '#34A853'];
  const boxTints = ['#E8F0FE', '#FCE8E6', '#FEF7E0', '#E6F4EA'];
  const cObj = CAND_MAP[e2eKey] || CAND_MAP[E2E_WIN_KEY];
  const teAcc = isWin ? P05.test_eval.all.accuracy : P05.test_eval.weak_compare.test_acc;
  const teF1 = isWin ? P05.test_eval.all.f1_macro : P05.test_eval.weak_compare.test_f1_macro;
  const wkCm = P05.test_eval.weak_compare.cm;
  const colSums = P05_CLS.map((_, j) => wkCm.reduce((a, row) => a + row[j], 0));
  const domIdx = colSums.indexOf(Math.max(...colSums));
  const domLbl = P05_LBL[domIdx] || 'Elsa';
  const domCnt = colSums[domIdx];

  if (stLine) {{
    stLine.textContent = isWin
      ? `Params: ${{fmtDot(cObj.trainable_params)}} (${{cObj.head_type}}) -> Val ${{cObj.val_acc}}% -> Test ${{P05.splits.test.total}}: Acc ${{teAcc}}% | Macro F1 ${{teF1}}% (Polos ${{P05.test_eval.polos.accuracy}}% vs Ramai ${{P05.test_eval.ramai.accuracy}}%)`
      : `Params: ${{fmtDot(cObj.trainable_params)}} (terlalu mini) -> Val ${{cObj.val_acc}}% -> Test ${{P05.splits.test.total}}: Acc ${{teAcc}}% | Macro F1 ${{teF1}}% (Tebak ${{domCnt}}/${{P05.splits.test.total}} sebagai ${{domLbl}}!)`;
    stLine.style.background = isWin ? '#E6F4EA' : '#FCE8E6';
    stLine.style.color = isWin ? '#137333' : '#C5221F';
  }}

  const titles = ['1. SELECTION', '2. TRAIN / VAL', '3. TEST VAULT', '4. EVALUATION'];
  const bodies = [
    [fmtDot(cObj.trainable_params) + ' params', cObj.size_mb + ' MB | ' + cObj.head_type + ' LR ' + cObj.lr],
    ['Train: ' + P05.splits.train.total + ' foto', 'Val Acc: ' + cObj.val_acc + '%'],
    [e2eStage >= 2 ? 'Test: ' + P05.splits.test.total + ' foto' : 'TERKUNCI &#128274;', e2eStage >= 2 ? 'Evaluasi 1x saja' : 'Tunggu Val selesai'],
    ['Acc: ' + teAcc + '%', 'Macro F1: ' + teF1 + '%'],
  ];

  let h = '';
  for (let i = 0; i < 4; i++) {{
    const x = 14 + i * 136;
    const active = i <= e2eStage;
    const cur = i === e2eStage;
    h += `<rect x="${{x}}" y="20" width="120" height="106" rx="11" fill="${{active ? boxTints[i] : '#F8F9FA'}}" stroke="${{active ? boxCols[i] : '#DADCE0'}}" stroke-width="${{cur ? 2.6 : 1.3}}"/>`;
    h += `<text x="${{x + 60}}" y="42" text-anchor="middle" font-family="Poppins, Arial" font-size="10.2" font-weight="800" fill="${{active ? boxCols[i] : '#9AA0A6'}}">${{titles[i]}}</text>`;
    h += `<text x="${{x + 60}}" y="74" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="10.2" font-weight="700" fill="#202124">${{bodies[i][0]}}</text>`;
    h += `<text x="${{x + 60}}" y="96" text-anchor="middle" font-family="Roboto, Arial" font-size="9.3" fill="#5F6368">${{bodies[i][1]}}</text>`;
    if (i < 3) {{
      h += `<line x1="${{x + 121}}" y1="73" x2="${{x + 135}}" y2="73" stroke="${{i < e2eStage ? '#1A73E8' : '#DADCE0'}}" stroke-width="2.4"/>`;
    }}
  }}

  h += '<rect x="14" y="142" width="532" height="104" rx="12" fill="#FFFFFF" stroke="#DADCE0"/>';
  if (e2eStage < 3) {{
    h += `<text x="280" y="188" text-anchor="middle" font-family="Poppins, Arial" font-size="13" font-weight="700" fill="#5F6368">Tekan &#9654; atau &#9197; Next untuk membuka hasil Evaluasi Akhir pada Test Vault...</text>`;
    h += `<text x="280" y="210" text-anchor="middle" font-family="Roboto, Arial" font-size="11" fill="#5F6368">Ingat: Test Set baru dibuka pada Tahap 3 &amp; 4!</text>`;
  }} else if (isWin) {{
    h += `<text x="28" y="166" font-family="Poppins, Arial" font-size="11.3" font-weight="700" fill="#137333">Laporan Resmi ${{P05.winner.label}} pada ${{P05.splits.test.total}} Foto Test:</text>`;
    const bars = [
      ['Overall Accuracy', P05.test_eval.all.accuracy, '#4285F4'],
      ['Macro F1-Score', P05.test_eval.all.f1_macro, '#34A853'],
      ['Kondisi Polos Acc', P05.test_eval.polos.accuracy, '#137333'],
      ['Kondisi Ramai Acc', P05.test_eval.ramai.accuracy, '#EA4335'],
    ];
    bars.forEach(([lbl, val, col], bi) => {{
      const yy = 180 + bi * 16;
      h += `<text x="28" y="${{yy + 9}}" font-family="Roboto, Arial" font-size="9.5" font-weight="700" fill="#202124">${{lbl}}</text>`;
      h += `<rect x="165" y="${{yy}}" width="305" height="10" rx="5" fill="#F1F3F4"/>`;
      h += `<rect x="165" y="${{yy}}" width="${{Math.round(val * 3.05)}}" height="10" rx="5" fill="${{col}}"/>`;
      h += `<text x="480" y="${{yy + 9}}" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="700" fill="${{col}}">${{val}}%</text>`;
    }});
  }} else {{
    h += `<text x="28" y="168" font-family="Poppins, Arial" font-size="11.5" font-weight="700" fill="#C5221F">Kegagalan CNN Kecil (5,7K Params) Terbongkar oleh Macro F1!</text>`;
    h += `<text x="28" y="192" font-family="Roboto Mono, monospace" font-size="11" fill="#202124">&bull; Accuracy = ${{teAcc}}% (terlihat menebak lumayan dari tebak acak 20%)</text>`;
    h += `<text x="28" y="212" font-family="Roboto Mono, monospace" font-size="11" font-weight="700" fill="#C5221F">&bull; Macro F1 = ${{teF1}}% (karena ${{domCnt}}/${{P05.splits.test.total}} foto ditebak ${{domLbl}} &mdash; kelas lain 0%!)</text>`;
    h += `<text x="28" y="232" font-family="Roboto, Arial" font-size="10.5" fill="#5F6368">Model ini langsung ditolak sejak Tahap 2 (Val Acc ${{cObj.val_acc}}%).</text>`;
  }}
  svg.innerHTML = h;
}}

(function initP05Sims() {{
  renderK06Calc();
  renderSelectSim();
  setTrainSimMode('cnn_sweet_flat');
  setMetricClass(2);
  renderE2eSim();
}})();

// ============================================================================
// PDF / PPTX INTERACTIVE EXPANDERS (Generic Exporter Contract)
// ============================================================================
window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-select-slide');
  if (!slide) return;
  const clones = ['cnn_kecil', 'cnn_bad_lr', E2E_WIN_KEY, 'cnn_raksasa'].map((k) => {{
    setSelectCand(k);
    return cloneSlideWithCanvases(slide, 'sel-' + k);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-train-slide');
  if (!slide) return;
  const clones = ['cnn_kecil', 'cnn_sweet_flat', 'cnn_raksasa'].map((m) => {{
    setTrainSimMode(m);
    return cloneSlideWithCanvases(slide, 'trn-' + m);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-metrics-slide');
  if (!slide) return;
  const clones = [0, 2, 3].map((idx) => {{
    setMetricClass(idx);
    return cloneSlideWithCanvases(slide, 'met-' + idx);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-e2e-p05-slide');
  if (!slide) return;
  const clones = ['cnn_kecil', E2E_WIN_KEY].map((k) => {{
    e2eKey = k; e2eStage = 3; renderE2eSim();
    return cloneSlideWithCanvases(slide, 'e2e-' + k);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});
"""
