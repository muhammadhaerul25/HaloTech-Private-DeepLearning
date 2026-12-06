"""Interactive JavaScript for all 9 simulators + Ultimate Simulator + PDF/PPTX expanders for P04."""

from __future__ import annotations

import json


def build_sim_js(d: dict) -> str:
    # Compact JS payload containing all genuine experiment numbers from p04_data.json
    js_payload = {
        "classes": d["classes"],
        "elsa16": d["e1_conv"].get("elsa_28_gray", d["e1_conv"]["elsa_16_gray"]),
        "elsaRgb": d["e1_conv"].get("elsa_28_rgb"),
        "cnnScratchProbs": d["transfer"]["scratch"]["show_probs"],
        "fmap": d["pretrained"]["feature_maps"],
        "zeroshot": d["pretrained"]["zeroshot"],
        "pca": d["e5_pca"],
        "unfreeze": d["e6_unfreeze"],
        "pre": {
            "full_params": d["pretrained"]["full_imagenet_params"],
            "base_params": d["pretrained"]["base_params"],
            "fe_total": d["transfer"]["feature_extraction"]["total_params"],
            "fe_frozen": d["transfer"]["feature_extraction"]["frozen_params"],
            "fe_trainable": d["transfer"]["feature_extraction"]["trainable_params"],
        },
        "race": {
            "scr_val": d["transfer"]["scratch"]["val_acc"],
            "fe_val": d["transfer"]["feature_extraction"]["val_acc"],
            "ft_val": d["transfer"]["fine_tuning"]["val_acc"],
        },
        "prep": d["traps"]["preprocess"],
        "snaps": d["transfer"]["epoch_snapshots"],
    }
    data_str = json.dumps(js_payload, ensure_ascii=False, separators=(",", ":"))

    return f"""
const P04 = {data_str};
const CLS_COLORS = {{ anna: '#EA4335', elsa: '#4285F4', christoph: '#FBBC04', olaf: '#34A853', sven: '#8E24AA' }};
const fmtNum = (n) => Number(n).toLocaleString('id-ID');

function _syncCards(ids, activeId, colorCls) {{
  ids.forEach((id) => {{
    const el = document.getElementById(id);
    if (!el) return;
    el.classList.remove('sync-on', 'sync-dim', 'sync-blue', 'sync-yellow', 'sync-green', 'sync-red');
    if (!activeId) return; // Resting state: 100% bright!
    if (id === activeId) el.classList.add('sync-on', colorCls || 'sync-blue');
    else el.classList.add('sync-dim');
  }});
}}

function _renderProbBars(hostId, probs, targetCls, accentCol) {{
  const host = document.getElementById(hostId);
  if (!host) return;
  const maxIdx = probs.indexOf(Math.max(...probs));
  host.innerHTML = P04.classes.map((c, i) => {{
    const p = probs[i] || 0;
    const isTop = i === maxIdx;
    const isTgt = c === targetCls;
    const col = isTgt ? (accentCol || '#34A853') : (isTop ? '#EA4335' : '#9AA0A6');
    const lblStyle = isTgt ? 'font-weight:700; color:#137333;' : 'color:#3C4043;';
    return `<div class="prob-row"><span style="text-transform:capitalize; ${{lblStyle}}">${{c}}${{isTgt ? ' ★' : ''}}</span>` +
      `<div class="prob-track"><div class="prob-fill" style="width:${{Math.max(2, p)}}%; background:${{col}};"></div></div>` +
      `<span style="font-family:var(--font-code); font-weight:700; text-align:right; color:${{isTop ? col : '#5F6368'}};">${{p.toFixed(1)}}%</span></div>`;
  }}).join('');
}}

// ============================================================================
// SIM #1 (S07): KERNEL & KONVOLUSI LIVE ON REAL 28x28 ELSA RGB + GRAYSCALE
// ============================================================================
const CONV_KERNELS = {{
  sobel_v: {{ name: 'Sobel Vertikal', m: [[-1,0,1],[-2,0,2],[-1,0,1]] }},
  sobel_h: {{ name: 'Sobel Horizontal', m: [[-1,-2,-1],[0,0,0],[1,2,1]] }},
  sharp:   {{ name: 'Pertajam', m: [[0,-1,0],[-1,5,-1],[0,-1,0]] }},
}};
const CONV_N = P04.elsa16.length;
const CONV_OUT = CONV_N - 2;
let convKey = 'sobel_v', convR = 10, convC = 13, convTimer = null;
let convVisR = 10, convVisC = 13, convRaf = null;

function _convComputeMap(key) {{
  const g = P04.elsa16, k = CONV_KERNELS[key].m;
  const out = [];
  let mx = 0.01;
  for (let r = 0; r < CONV_OUT; r++) {{
    const row = [];
    for (let c = 0; c < CONV_OUT; c++) {{
      let s = 0;
      for (let kr = 0; kr < 3; kr++) for (let kc = 0; kc < 3; kc++) s += g[r+kr][c+kc] * k[kr][kc];
      const rv = Math.max(0, s);
      if (rv > mx) mx = rv;
      row.push({{ raw: s, relu: rv }});
    }}
    out.push(row);
  }}
  return {{ out, mx }};
}}

function _drawConvCanvases(boxR, boxC, mapData) {{
  const inCv = document.getElementById('conv-in-cv');
  const outCv = document.getElementById('conv-out-cv');
  if (!inCv || !outCv) return;
  const ctxIn = inCv.getContext('2d');
  const cellIn = inCv.width / CONV_N;
  const rgb = P04.elsaRgb;
  for (let r = 0; r < CONV_N; r++) {{
    for (let c = 0; c < CONV_N; c++) {{
      if (rgb) {{
        const px = rgb[r][c];
        ctxIn.fillStyle = `rgb(${{px[0]}},${{px[1]}},${{px[2]}})`;
      }} else {{
        const v = Math.round(P04.elsa16[r][c] * 255);
        ctxIn.fillStyle = `rgb(${{v}},${{v}},${{v}})`;
      }}
      ctxIn.fillRect(c * cellIn, r * cellIn, cellIn + 0.4, cellIn + 0.4);
    }}
  }}
  // Subtle crisp pixel grid
  ctxIn.strokeStyle = 'rgba(255,255,255,0.22)';
  ctxIn.lineWidth = 0.6;
  ctxIn.beginPath();
  for (let i = 1; i < CONV_N; i++) {{
    const p = i * cellIn;
    ctxIn.moveTo(p, 0); ctxIn.lineTo(p, inCv.height);
    ctxIn.moveTo(0, p); ctxIn.lineTo(inCv.width, p);
  }}
  ctxIn.stroke();
  // Soft highlight + crisp 3x3 sliding window box
  ctxIn.fillStyle = 'rgba(234, 67, 53, 0.18)';
  ctxIn.fillRect(boxC * cellIn, boxR * cellIn, 3 * cellIn, 3 * cellIn);
  ctxIn.strokeStyle = '#EA4335';
  ctxIn.lineWidth = 2.6;
  ctxIn.strokeRect(boxC * cellIn + 1, boxR * cellIn + 1, 3 * cellIn - 2, 3 * cellIn - 2);

  const {{ out, mx }} = mapData;
  const ctxOut = outCv.getContext('2d');
  const cellOut = outCv.width / CONV_OUT;
  for (let r = 0; r < CONV_OUT; r++) {{
    for (let c = 0; c < CONV_OUT; c++) {{
      const t = out[r][c].relu / mx;
      const rr = Math.round(32 + t * (251 - 32));
      const gg = Math.round(45 + t * (210 - 45));
      const bb = Math.round(115 + (1 - t) * 70);
      ctxOut.fillStyle = `rgb(${{rr}},${{gg}},${{bb}})`;
      ctxOut.fillRect(c * cellOut, r * cellOut, cellOut + 0.4, cellOut + 0.4);
    }}
  }}
  ctxOut.strokeStyle = '#FBBC04';
  ctxOut.lineWidth = 2.6;
  ctxOut.strokeRect(boxC * cellOut + 1, boxR * cellOut + 1, cellOut - 2, cellOut - 2);
}}

function renderConvSim(highlight, forceCardId, instant) {{
  const inCv = document.getElementById('conv-in-cv');
  const outCv = document.getElementById('conv-out-cv');
  const kGrid = document.getElementById('conv-kernel-grid');
  const pGrid = document.getElementById('conv-patch-grid');
  if (!inCv || !outCv || !kGrid) return;

  const kObj = CONV_KERNELS[convKey];
  if (pGrid) {{
    const pCells = [];
    for (let kr = 0; kr < 3; kr++) {{
      for (let kc = 0; kc < 3; kc++) {{
        const pv = P04.elsa16[convR + kr][convC + kc];
        const rgb = P04.elsaRgb;
        let bg, fg;
        if (rgb) {{
          const px = rgb[convR + kr][convC + kc];
          bg = `rgb(${{px[0]}},${{px[1]}},${{px[2]}})`;
          fg = pv < 0.50 ? '#FFFFFF' : '#202124';
        }} else {{
          bg = `rgb(${{Math.round(pv*235+20)}},${{Math.round(pv*235+20)}},${{Math.round(pv*235+20)}})`;
          fg = pv < 0.48 ? '#FFFFFF' : '#202124';
        }}
        pCells.push(`<div style="height:22px; border-radius:5px; border:1px solid #C6DAFC; background:${{bg}}; color:${{fg}}; text-shadow:${{fg==='#FFFFFF'?'0 1px 2px rgba(0,0,0,0.6)':'none'}}; font-family:var(--font-code); font-size:9.8px; font-weight:700; display:grid; place-items:center;">${{pv.toFixed(2)}}</div>`);
      }}
    }}
    pGrid.innerHTML = pCells.join('');
  }}

  kGrid.innerHTML = kObj.m.flat().map((v) => {{
    const bg = v > 0 ? '#E6F4EA' : (v < 0 ? '#FCE8E6' : '#F8F9FA');
    const fg = v > 0 ? '#137333' : (v < 0 ? '#C5221F' : '#5F6368');
    return `<div style="height:30px; border-radius:6px; border:1px solid #DADCE0; background:${{bg}}; color:${{fg}}; font-family:var(--font-code); font-size:12px; font-weight:700; display:grid; place-items:center;">${{v}}</div>`;
  }}).join('');

  const mapData = _convComputeMap(convKey);
  if (instant || (Math.abs(convVisR - convR) < 0.01 && Math.abs(convVisC - convC) < 0.01)) {{
    if (convRaf) cancelAnimationFrame(convRaf);
    convVisR = convR; convVisC = convC;
    _drawConvCanvases(convR, convC, mapData);
  }} else {{
    if (convRaf) cancelAnimationFrame(convRaf);
    const sr = convVisR, sc = convVisC, tr = convR, tc = convC;
    const t0 = performance.now(), dur = 420;
    const stepAnim = (now) => {{
      const u = Math.min(1, (now - t0) / dur);
      const ease = 1 - Math.pow(1 - u, 3);
      convVisR = sr + (tr - sr) * ease;
      convVisC = sc + (tc - sc) * ease;
      _drawConvCanvases(convVisR, convVisC, mapData);
      if (u < 1) convRaf = requestAnimationFrame(stepAnim);
    }};
    convRaf = requestAnimationFrame(stepAnim);
  }}

  const cur = mapData.out[convR][convC];
  const rowSums = [0, 1, 2].map((kr) => {{
    let rs = 0;
    for (let kc = 0; kc < 3; kc++) rs += P04.elsa16[convR + kr][convC + kc] * kObj.m[kr][kc];
    return rs;
  }});
  document.getElementById('conv-pos-pill').textContent = `Posisi: (r=${{convR}}, c=${{convC}}) · ${{kObj.name}}`;
  document.getElementById('conv-out-val').innerHTML = `Mentah: ${{cur.raw.toFixed(2)}}<br/>ReLU: <strong>${{cur.relu.toFixed(2)}}</strong>`;
  document.getElementById('conv-math-live').innerHTML =
    `B1: <strong>${{rowSums[0].toFixed(2)}}</strong> &nbsp;|&nbsp; B2: <strong>${{rowSums[1].toFixed(2)}}</strong> &nbsp;|&nbsp; B3: <strong>${{rowSums[2].toFixed(2)}}</strong><br/>` +
    `&Sigma; = <strong>${{cur.raw.toFixed(2)}}</strong> &rarr; ReLU(max 0) = <strong style="color:#137333;">${{cur.relu.toFixed(2)}}</strong>`;

  ['sobel_v','sobel_h','sharp'].forEach((k) => {{
    const b = document.getElementById('ck-' + k);
    if (b) b.className = (k === convKey) ? 'btn-ui' : 'btn-ui outline';
  }});
  if (highlight) {{
    const cardIds = ['sc-conv-1','sc-conv-2','sc-conv-3'];
    const targetId = forceCardId || cardIds[(convR + convC) % 3];
    const colMap = {{ 'sc-conv-1': 'sync-blue', 'sc-conv-2': 'sync-yellow', 'sc-conv-3': 'sync-green' }};
    _syncCards(cardIds, targetId, colMap[targetId] || 'sync-blue');
  }} else {{
    _syncCards(['sc-conv-1','sc-conv-2','sc-conv-3'], null);
  }}
}}

function setConvKernel(k) {{ convKey = k; renderConvSim(true, 'sc-conv-3', true); }}
function stepConvOne() {{
  // Smoothly scan across Elsa's figurine zone (r=5..22, c=7..20)
  convC++;
  if (convC > 20) {{ convC = 7; convR = (convR >= 22 || convR < 5) ? 5 : convR + 1; }}
  renderConvSim(true);
}}
function toggleConvPlay() {{
  const btn = document.getElementById('conv-play-btn');
  if (convTimer) {{
    clearInterval(convTimer); convTimer = null;
    if (btn) btn.innerHTML = '&#9654; Play';
    _syncCards(['sc-conv-1','sc-conv-2','sc-conv-3'], null);
    return;
  }}
  if (btn) btn.innerHTML = '&#9208; Pause';
  convTimer = setInterval(stepConvOne, 850);
}}
function resetConvSim() {{
  if (convTimer) toggleConvPlay();
  if (convRaf) cancelAnimationFrame(convRaf);
  convKey = 'sobel_v'; convR = 10; convC = 13; convVisR = 10; convVisC = 13;
  renderConvSim(false, null, true);
}}

// ============================================================================
// ZOOM-IN S08: STRIDE & PADDING CALCULATOR + LIVE GRID VISUALIZER
// ============================================================================
function _drawSPGrid(N, K, S, P, out) {{
  const cv = document.getElementById('sp-vis-canvas');
  if (!cv) return;
  const ctx = cv.getContext('2d');
  const W = cv.width, H = cv.height;
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = '#FFFFFF';
  ctx.fillRect(0, 0, W, H);

  // Use a clean visual proxy grid (6x6 or 8x8) when N is large so cells remain crystal clear
  const visN = N <= 8 ? N : (S === 2 ? 6 : 8);
  const visP = Math.min(2, P);
  const visK = Math.min(visN, K === 7 ? 5 : 3);
  const totIn = visN + 2 * visP;
  const visOut = Math.max(1, Math.floor((visN - visK + 2 * visP) / S) + 1);

  const maxGridH = H - 30;
  const cSizeIn = Math.max(10, Math.min(18, Math.floor(maxGridH / totIn)));
  const inGridW = totIn * cSizeIn;
  const cSizeOut = Math.max(11, Math.min(20, Math.floor(maxGridH / visOut)));
  const outGridW = visOut * cSizeOut;
  const gapMid = 118;
  const inX0 = Math.max(18, Math.round((W - (inGridW + gapMid + outGridW)) / 2));
  const inY0 = Math.round((H - inGridW) / 2) + 8;

  ctx.font = '700 10.5px Poppins, Arial';
  ctx.fillStyle = '#1A73E8';
  ctx.textAlign = 'center';
  ctx.fillText(`Input (${{N}}×${{N}})${{P > 0 ? ' + Pad ' + P : ' (Valid)'}}`, inX0 + inGridW / 2, inY0 - 6);

  for (let r = 0; r < totIn; r++) {{
    for (let c = 0; c < totIn; c++) {{
      const isPad = r < visP || r >= visP + visN || c < visP || c >= visP + visN;
      const x = inX0 + c * cSizeIn, y = inY0 + r * cSizeIn;
      ctx.fillStyle = isPad ? '#F1F3F4' : '#E8F0FE';
      ctx.fillRect(x, y, cSizeIn - 1, cSizeIn - 1);
      ctx.strokeStyle = isPad ? '#BDC1C6' : '#AECBFA';
      ctx.lineWidth = 0.8;
      ctx.strokeRect(x + 0.5, y + 0.5, cSizeIn - 2, cSizeIn - 2);
      if (isPad && cSizeIn >= 12) {{
        ctx.fillStyle = '#80868B';
        ctx.font = '600 8px Roboto Mono, monospace';
        ctx.fillText('0', x + (cSizeIn - 1) / 2, y + (cSizeIn + 4) / 2);
      }}
    }}
  }}

  // Window 1 (Red) & Window 2 shifted by S (Orange dashed)
  ctx.strokeStyle = '#EA4335';
  ctx.lineWidth = 2.2;
  ctx.strokeRect(inX0 + 1, inY0 + 1, visK * cSizeIn - 3, visK * cSizeIn - 3);
  if (S < totIn - visK + 1) {{
    ctx.save();
    ctx.setLineDash([4, 3]);
    ctx.strokeStyle = '#E37400';
    ctx.lineWidth = 2.0;
    ctx.strokeRect(inX0 + S * cSizeIn + 1, inY0 + 1, visK * cSizeIn - 3, visK * cSizeIn - 3);
    ctx.restore();
  }}

  // Middle Arrow + Stride / Kernel badge
  const arrowX1 = inX0 + inGridW + 18;
  const arrowX2 = arrowX1 + 78;
  const midY = H / 2 + 4;
  ctx.strokeStyle = '#1A73E8';
  ctx.lineWidth = 2.5;
  ctx.beginPath();
  ctx.moveTo(arrowX1, midY);
  ctx.lineTo(arrowX2 - 8, midY);
  ctx.stroke();
  ctx.fillStyle = '#1A73E8';
  ctx.beginPath();
  ctx.moveTo(arrowX2, midY);
  ctx.lineTo(arrowX2 - 10, midY - 5);
  ctx.lineTo(arrowX2 - 10, midY + 5);
  ctx.closePath();
  ctx.fill();

  ctx.font = '700 10px Roboto Mono, monospace';
  ctx.fillStyle = '#C5221F';
  ctx.textAlign = 'center';
  ctx.fillText(`Kernel ${{K}}×${{K}}`, (arrowX1 + arrowX2) / 2, midY - 11);
  ctx.fillStyle = '#B06000';
  ctx.fillText(`Stride S=${{S}}`, (arrowX1 + arrowX2) / 2, midY + 18);

  // Output grid on the right
  const outX0 = arrowX2 + 22;
  const outY0 = Math.round((H - outGridW) / 2) + 8;
  ctx.font = '700 10.5px Poppins, Arial';
  ctx.fillStyle = '#137333';
  ctx.textAlign = 'center';
  ctx.fillText(`Feature Map (${{out}}×${{out}})`, outX0 + outGridW / 2, outY0 - 6);

  for (let r = 0; r < visOut; r++) {{
    for (let c = 0; c < visOut; c++) {{
      const x = outX0 + c * cSizeOut, y = outY0 + r * cSizeOut;
      const isFirst = r === 0 && c === 0;
      const isSecond = r === 0 && c === 1;
      ctx.fillStyle = isFirst ? '#34A853' : (isSecond ? '#A8DAB5' : '#E6F4EA');
      ctx.fillRect(x, y, cSizeOut - 1, cSizeOut - 1);
      ctx.strokeStyle = '#81C995';
      ctx.lineWidth = 0.9;
      ctx.strokeRect(x + 0.5, y + 0.5, cSizeOut - 2, cSizeOut - 2);
    }}
  }}
}}

function renderSP() {{
  const nEl = document.getElementById('sp-n');
  if (!nEl) return;
  const N = parseInt(nEl.value, 10);
  const K = parseInt(document.getElementById('sp-k').value, 10);
  const S = parseInt(document.getElementById('sp-s').value, 10);
  const P = parseInt(document.getElementById('sp-p').value, 10);
  document.getElementById('sp-n-v').textContent = N;
  document.getElementById('sp-k-v').textContent = K;
  document.getElementById('sp-s-v').textContent = S;
  document.getElementById('sp-p-v').textContent = P;
  const out = Math.max(1, Math.floor((N - K + 2 * P) / S) + 1);
  document.getElementById('sp-in-box').innerHTML = `${{N}} &times; ${{N}}`;
  document.getElementById('sp-pad-sub').textContent = P > 0 ? `dengan P=${{P}} → ${{N+2*P}}×${{N+2*P}}` : 'Valid (tanpa padding)';
  document.getElementById('sp-out-box').innerHTML = `${{out}} &times; ${{out}}`;
  document.getElementById('sp-calc-sub').textContent = `(${{N}}−${{K}}+${{2*P}})/${{S}} + 1 = ${{out}}`;

  const preMap = [
    ['sp-pre-valid', N === 28 && K === 3 && S === 1 && P === 0],
    ['sp-pre-same1', N === 224 && K === 3 && S === 1 && P === 1],
    ['sp-pre-same2', N === 224 && K === 3 && S === 2 && P === 1],
  ];
  preMap.forEach(([id, act]) => {{
    const b = document.getElementById(id);
    if (b) b.className = act ? 'btn-ui' : 'btn-ui outline';
  }});
  _drawSPGrid(N, K, S, P, out);
}}
function setSPPreset(n, k, s, p) {{
  document.getElementById('sp-n').value = n;
  document.getElementById('sp-k').value = k;
  document.getElementById('sp-s').value = s;
  document.getElementById('sp-p').value = p;
  renderSP();
}}

// ============================================================================
// SIM #2 (S13): FULL CNN DARI NOL FLOW
// ============================================================================
let cnnChar = 'elsa', cnnStep = -1, cnnTimer = null;
function renderCnnSim() {{
  const img = document.getElementById('cnn-char-img');
  if (!img) return;
  img.src = `assets/P04/thumb_${{cnnChar}}.jpg`;
  const niceTgt = cnnChar.charAt(0).toUpperCase() + cnnChar.slice(1);
  document.getElementById('cnn-char-lbl').innerHTML = `Target: ${{niceTgt}} &#9733;`;
  P04.classes.forEach((c) => {{
    const el = document.getElementById('cnn-chip-' + c);
    if (el) el.classList.toggle('active', c === cnnChar);
  }});
  for (let i = 0; i < 6; i++) {{
    const nd = document.getElementById('cn-' + i);
    if (!nd) continue;
    nd.classList.toggle('active-node', cnnStep === i);
    nd.classList.toggle('done-node', cnnStep > i);
  }}
  const probs = P04.cnnScratchProbs[cnnChar];
  const topIdx = probs.indexOf(Math.max(...probs));
  const topCls = P04.classes[topIdx];
  const topNice = topCls.charAt(0).toUpperCase() + topCls.slice(1);
  const isRight = topCls === cnnChar;
  _renderProbBars('cnn-prob-bars', probs, cnnChar, isRight ? '#34A853' : '#1A73E8');

  const badge = document.getElementById('cnn-pred-badge');
  if (badge) {{
    badge.className = isRight ? 'pill green' : 'pill red';
    badge.innerHTML = `Prediksi: ${{topNice}} ${{probs[topIdx].toFixed(1)}}% ${{isRight ? '&#10003;' : '&#10005;'}}`;
  }}

  const stageLabels = ['Input 224×224×3','Conv1+Pool (112×112×32)','Conv2+Pool (56×56×64)','Conv3+Pool (28×28×128)','GAP (128) → Dense(64)','Output Softmax 5 Kelas'];
  const stageDetails = [
    '<strong>Tahap 1/6 (Input):</strong> Foto RGB <code>224&times;224&times;3</code> masuk utuh (<code>150.528</code> angka) tanpa di-Flatten.',
    '<strong>Tahap 2/6 (Conv1+Pool):</strong> 32 filter <code>3&times;3</code> (896 param) mencari tepi awal &rarr; MaxPool menyusutkan peta ke <code>112&times;112&times;32</code>.',
    '<strong>Tahap 3/6 (Conv2+Pool):</strong> 64 filter (18.496 param) menggabungkan tepi &rarr; menyusut ke <code>56&times;56&times;64</code>.',
    '<strong>Tahap 4/6 (Conv3+Pool):</strong> 128 filter (73.856 param) memproses fitur acak &rarr; menyusut ke <code>28&times;28&times;128</code>.',
    '<strong>Tahap 5/6 (GAP &rarr; Dense 64):</strong> 128 peta dirata-rata jadi 128 angka lalu dipadatkan ke 64 unit (8.256 param).',
    `<strong>Tahap 6/6 (Softmax 5):</strong> Bobot acak setelah 12 epoch belum mampu memisahkan kelas (~20% merata) dan keliru menebak <strong>${{topNice}}</strong>!`,
  ];
  document.getElementById('cnn-stage-pill').textContent = cnnStep < 0 ? 'Siap · 101.829 param' : `Tahap ${{cnnStep+1}}/6: ${{stageLabels[cnnStep]}}`;
  const infoBox = document.getElementById('cnn-stage-info');
  if (infoBox) {{
    const spanEl = infoBox.querySelector('span:first-child');
    if (spanEl) {{
      spanEl.innerHTML = cnnStep < 0
        ? '<strong>Aliran Tensor:</strong> Klik <code>Play</code> atau <code>Next</code> untuk melacak penyusutan dimensi foto hingga prediksi Softmax.'
        : stageDetails[cnnStep];
    }}
  }}
  if (cnnStep < 0) _syncCards(['sc-cnn-0','sc-cnn-1','sc-cnn-2'], null);
  else if (cnnStep <= 3) _syncCards(['sc-cnn-0','sc-cnn-1','sc-cnn-2'], 'sc-cnn-0', 'sync-blue');
  else if (cnnStep === 4) _syncCards(['sc-cnn-0','sc-cnn-1','sc-cnn-2'], 'sc-cnn-1', 'sync-yellow');
  else _syncCards(['sc-cnn-0','sc-cnn-1','sc-cnn-2'], 'sc-cnn-2', 'sync-red');
}}
function setCnnChar(c) {{ cnnChar = c; renderCnnSim(); }}
function stepCnnOne() {{ cnnStep = (cnnStep + 1) % 6; renderCnnSim(); }}
function toggleCnnPlay() {{
  const btn = document.getElementById('cnn-play-btn');
  if (cnnTimer) {{ clearInterval(cnnTimer); cnnTimer = null; if (btn) btn.innerHTML = '&#9654; Play'; return; }}
  if (btn) btn.innerHTML = '&#9208; Pause';
  stepCnnOne();
  cnnTimer = setInterval(() => {{
    if (cnnStep >= 5) {{ clearInterval(cnnTimer); cnnTimer = null; if (btn) btn.innerHTML = '&#9654; Play'; return; }}
    stepCnnOne();
  }}, 1600);
}}
function resetCnnSim() {{ if (cnnTimer) toggleCnnPlay(); cnnStep = -1; renderCnnSim(); }}

// ============================================================================
// SIM #3 (S17): HIERARKI FEATURE MAP PRETRAINED CNN (4 DEPTHS x 5 CHARS)
// ============================================================================
const FM_KEYS = ['d1','d2','d3','d4'];
const FM_COLS = {{ d1: 'sync-blue', d2: 'sync-yellow', d3: 'sync-red', d4: 'sync-green' }};
let fmChar = 'elsa', fmDepth = 'd1', fmTimer = null, fmActive = false;

const FM_INTERP = {{
  d1: (c, s) => `Spasial <code>112&times;112</code>: tepi tubuh &amp; kontras warna <strong>${{c}}</strong> masih terlihat sangat tajam.`,
  d2: (c, s) => `Spasial <code>28&times;28</code>: 192 filter menggabungkan tepi menjadi tekstur permukaan &amp; lekukan figurin <strong>${{c}}</strong>.`,
  d3: (c, s) => `Spasial <code>14&times;14</code>: 576 filter mulai menyala terpusat di area objek <strong>${{c}}</strong>, latar belakang meredup.`,
  d4: (c, s) => `Spasial <code>7&times;7</code>: 1.280 fitur semantik abstrak (<code>${{s.zero_pct}}%</code> sel nol karena ReLU) — siap masuk GAP &amp; Grad-CAM!`,
}};

function renderFmSim() {{
  const gridImg = document.getElementById('fm-grid-img');
  if (!gridImg) return;
  const info = P04.fmap.by_char[fmChar][fmDepth];
  const dMeta = P04.fmap.depths.find((x) => x.key === fmDepth);
  const niceChar = fmChar.charAt(0).toUpperCase() + fmChar.slice(1);
  document.getElementById('fm-src-img').src = `assets/P04/thumb_${{fmChar}}.jpg`;
  gridImg.src = info.img;
  document.getElementById('fm-badge').textContent = `${{niceChar}} · ${{dMeta.layer}} (${{dMeta.shape}})`;
  document.getElementById('fm-k-shape').textContent = dMeta.shape;
  document.getElementById('fm-k-mean').textContent = info.mean_act;
  document.getElementById('fm-k-zero').textContent = info.zero_pct + '%';
  const interp = document.getElementById('fm-interp-txt');
  if (interp && FM_INTERP[fmDepth]) interp.innerHTML = FM_INTERP[fmDepth](niceChar, info);
  P04.classes.forEach((c) => {{
    const el = document.getElementById('fm-chip-' + c);
    if (el) el.classList.toggle('active', c === fmChar);
  }});
  _syncCards(['sc-fm-d1','sc-fm-d2','sc-fm-d3','sc-fm-d4'], fmActive ? ('sc-fm-' + fmDepth) : null, FM_COLS[fmDepth]);
}}
function setFmChar(c) {{ fmChar = c; fmActive = true; renderFmSim(); }}
function setFmDepth(dk) {{ fmDepth = dk; fmActive = true; renderFmSim(); }}
function stepFmDepth() {{
  const idx = (FM_KEYS.indexOf(fmDepth) + 1) % FM_KEYS.length;
  fmDepth = FM_KEYS[idx]; fmActive = true; renderFmSim();
}}
function toggleFmPlay() {{
  const btn = document.getElementById('fm-play-btn');
  if (fmTimer) {{ clearInterval(fmTimer); fmTimer = null; if (btn) btn.innerHTML = '&#9654; Play'; return; }}
  if (btn) btn.innerHTML = '&#9208; Pause';
  fmActive = true; renderFmSim();
  fmTimer = setInterval(stepFmDepth, 2200);
}}
function resetFmSim() {{ if (fmTimer) toggleFmPlay(); fmChar = 'elsa'; fmDepth = 'd1'; fmActive = false; renderFmSim(); }}

// ============================================================================
// SIM #4 (S18): ZERO-SHOT IMAGENET
// ============================================================================
let zsKey = 'christoph';
function setZsChar(k) {{
  zsKey = k;
  const rec = P04.zeroshot[k];
  const img = document.getElementById('zs-img');
  if (!rec || !img) return;
  img.src = `assets/P04/thumb_${{k}}.jpg`;
  const niceCls = rec.kelas.charAt(0).toUpperCase() + rec.kelas.slice(1);
  const niceKond = rec.kondisi === 'ramai' ? 'Latar Ramai' : 'Polos';
  document.getElementById('zs-title').textContent = `Foto Asli: ${{niceCls}} (${{niceKond}})`;
  P04.classes.forEach((c) => {{
    const el = document.getElementById('zs-chip-' + c);
    if (el) el.classList.toggle('active', c === k);
  }});
  ['elsa_ramai','olaf_ramai'].forEach((rk) => {{
    const b = document.getElementById('zs-btn-' + rk);
    if (b) b.className = (rk === k) ? 'btn-ui' : 'btn-ui outline';
  }});
  document.getElementById('zs-bars').innerHTML = rec.top3.map((item, idx) => {{
    const col = idx === 0 ? '#EA4335' : (idx === 1 ? '#FBBC04' : '#9AA0A6');
    return `<div style="display:flex; flex-direction:column; gap:3px;">` +
      `<div style="display:flex; justify-content:space-between; font-size:12px;">` +
      `<span><strong>#${{idx+1}}</strong> <code>${{item.label}}</code></span><strong style="font-family:var(--font-code); color:${{idx===0?'#C5221F':'#5F6368'}};">${{item.prob.toFixed(1)}}%</strong></div>` +
      `<div class="prob-track" style="height:13px;"><div class="prob-fill" style="width:${{Math.max(4, item.prob)}}%; background:${{col}};"></div></div></div>`;
  }}).join('');
  const condPill = document.getElementById('zs-cond-pill');
  if (condPill) {{
    condPill.className = rec.kondisi === 'ramai' ? 'pill yellow' : 'pill red';
    condPill.textContent = rec.kondisi === 'ramai' ? 'Uji Latar Ramai · 1.000 Kelas ImageNet' : 'Uji Polos · 1.000 Kelas ImageNet';
  }}
  document.getElementById('zs-explain').innerHTML = rec.kondisi === 'ramai'
    ? `<strong>Dampak Latar Ramai:</strong> Selain tidak ada kelas <strong>${{niceCls}}</strong>, objek rak/ruangan ikut terbaca sehingga classifier ImageNet menebak <code>${{rec.top3[0].label}}</code> &amp; <code>${{rec.top3[1].label}}</code>.`
    : `<strong>Mengapa menebak <code>${{rec.top3[0].label}}</code>?</strong> Di 1.000 kelas ImageNet tidak ada <strong>${{niceCls}}</strong>, sehingga classifier ImageNet mencocokkan bentuk siluet/tekstur figurin dengan benda terdekat.`;
}}

// ============================================================================
// SIM #5 (S19): RUANG FITUR PCA 2D (RAW PIXELS <-> IMAGENET 1280-d)
// ============================================================================
let pcaT = 1.0, pcaTarget = 1.0, pcaRaf = null, pcaLoopTimer = null;

function drawPcaCanvas(t) {{
  const cv = document.getElementById('pca-canvas');
  if (!cv) return;
  const ctx = cv.getContext('2d');
  const W = cv.width, H = cv.height, pad = 32;
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = '#FAFBFD';
  ctx.fillRect(0, 0, W, H);

  // Subtle axes + PC1/PC2 labels
  ctx.strokeStyle = '#E8EAED'; ctx.lineWidth = 1;
  ctx.beginPath();
  ctx.moveTo(W/2, pad); ctx.lineTo(W/2, H-pad);
  ctx.moveTo(pad, H/2); ctx.lineTo(W-pad, H/2);
  ctx.stroke();
  ctx.fillStyle = '#80868B';
  ctx.font = '600 9.5px Roboto Mono, monospace';
  ctx.textAlign = 'right';
  ctx.fillText('PC 1 →', W - 10, H / 2 - 5);
  ctx.textAlign = 'left';
  ctx.fillText('↑ PC 2', W / 2 + 5, pad + 4);

  const ease = t < 0.5 ? 2*t*t : -1 + (4 - 2*t)*t;

  // In Feature space, draw Polos vs Ramai zone separator
  if (ease > 0.72) {{
    const sepX = pad + (0.25 + 1) * 0.5 * (W - 2 * pad);
    ctx.save();
    ctx.globalAlpha = Math.min(1, (ease - 0.72) / 0.28);
    ctx.strokeStyle = '#BDC1C6';
    ctx.lineWidth = 1.3;
    ctx.setLineDash([5, 4]);
    ctx.beginPath(); ctx.moveTo(sepX, pad + 14); ctx.lineTo(sepX, H - pad + 4); ctx.stroke();
    ctx.setLineDash([]);
    ctx.font = '700 10px Poppins, Arial';
    ctx.fillStyle = '#137333';
    ctx.textAlign = 'right';
    ctx.fillText('● Polos: Terpisah per Karakter', sepX - 10, H - 10);
    ctx.fillStyle = '#C5221F';
    ctx.textAlign = 'left';
    ctx.fillText('▲ Ramai: Bergeser oleh Latar', sepX + 10, H - 10);
    ctx.restore();
  }}

  // Plot all real points from PCA_2D
  P04.pca.points.forEach((pt) => {{
    const nx = pt.rx * (1 - ease) + pt.fx * ease;
    const ny = pt.ry * (1 - ease) + pt.fy * ease;
    const x = pad + (nx + 1) * 0.5 * (W - 2*pad);
    const y = H - pad - (ny + 1) * 0.5 * (H - 2*pad);
    ctx.fillStyle = CLS_COLORS[pt.kelas] || '#5F6368';
    ctx.strokeStyle = '#FFFFFF';
    ctx.lineWidth = 1.2;
    if (pt.kondisi === 'ramai') {{
      ctx.beginPath();
      ctx.moveTo(x, y - 5.5); ctx.lineTo(x + 5, y + 4.5); ctx.lineTo(x - 5, y + 4.5); ctx.closePath();
      ctx.fill(); ctx.stroke();
    }} else {{
      ctx.beginPath(); ctx.arc(x, y, 4.9, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
    }}
  }});

  // In Feature space, draw non-overlapping Polos cluster pill labels
  if (ease > 0.78) {{
    ctx.save();
    ctx.globalAlpha = Math.min(1, (ease - 0.78) / 0.22);
    const sideCfg = {{ elsa: [24, -4], anna: [-64, 4], christoph: [-76, 0], olaf: [24, 0], sven: [-64, 0] }};
    P04.classes.forEach((cls) => {{
      const sub = P04.pca.points.filter((p) => p.kelas === cls && p.kondisi === 'polos');
      if (!sub.length) return;
      const mx = sub.reduce((a, b) => a + b.fx, 0) / sub.length;
      const my = sub.reduce((a, b) => a + b.fy, 0) / sub.length;
      const cx = pad + (mx + 1) * 0.5 * (W - 2 * pad);
      const cy = H - pad - (my + 1) * 0.5 * (H - 2 * pad);
      const [dx, dy] = sideCfg[cls] || [20, 0];
      const lbl = cls.charAt(0).toUpperCase() + cls.slice(1);
      ctx.font = '700 10.5px Poppins, Arial';
      const tw = ctx.measureText(lbl).width + 12;
      const bx = dx > 0 ? cx + dx : cx + dx;
      const by = cy + dy - 9;
      ctx.fillStyle = 'rgba(255,255,255,0.92)';
      ctx.strokeStyle = CLS_COLORS[cls];
      ctx.lineWidth = 1.3;
      ctx.beginPath();
      if (ctx.roundRect) ctx.roundRect(bx, by, tw, 18, 6);
      else ctx.rect(bx, by, tw, 18);
      ctx.fill(); ctx.stroke();
      ctx.fillStyle = CLS_COLORS[cls] === '#FBBC04' ? '#B06000' : CLS_COLORS[cls];
      ctx.textAlign = 'left';
      ctx.fillText(lbl, bx + 6, by + 12.5);
    }});
    ctx.restore();
  }}

  ctx.fillStyle = '#202124';
  ctx.font = '700 12.5px Poppins, Arial';
  ctx.textAlign = 'left';
  const lbl = ease < 0.5
    ? `Piksel Mentah (${{P04.pca.raw_dim}}-d) · 1-NN: ${{P04.pca.raw_1nn_acc}}%`
    : `Fitur Pretrained CNN (${{P04.pca.feat_dim}}-d) · 1-NN: ${{P04.pca.feat_1nn_acc}}% (0 Epoch!)`;
  ctx.fillText(lbl, 14, 19);
}}

function setPcaMode(mode, instant) {{
  pcaTarget = mode === 'feat' ? 1.0 : 0.0;
  document.getElementById('pca-btn-raw').className = mode === 'raw' ? 'btn-ui' : 'btn-ui outline';
  document.getElementById('pca-btn-feat').className = mode === 'feat' ? 'btn-ui green' : 'btn-ui outline';
  _syncCards(['sc-pca-raw','sc-pca-feat'], mode === 'feat' ? 'sc-pca-feat' : 'sc-pca-raw', mode === 'feat' ? 'sync-green' : 'sync-red');
  if (instant) {{ pcaT = pcaTarget; drawPcaCanvas(pcaT); return; }}
  if (pcaRaf) cancelAnimationFrame(pcaRaf);
  const startT = pcaT, t0 = performance.now(), dur = 1600;
  function tick(now) {{
    const u = Math.min(1, (now - t0) / dur);
    const e = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
    pcaT = startT + (pcaTarget - startT) * e;
    drawPcaCanvas(pcaT);
    if (u < 1) pcaRaf = requestAnimationFrame(tick);
  }}
  pcaRaf = requestAnimationFrame(tick);
}}

function stepPcaMode() {{
  setPcaMode(pcaTarget > 0.5 ? 'raw' : 'feat');
}}
function togglePcaAnim() {{
  const btn = document.getElementById('pca-play-btn');
  if (pcaLoopTimer) {{ clearInterval(pcaLoopTimer); pcaLoopTimer = null; if (btn) btn.innerHTML = '&#9654; Play'; return; }}
  if (btn) btn.innerHTML = '&#9208; Pause';
  setPcaMode(pcaTarget > 0.5 ? 'raw' : 'feat');
  pcaLoopTimer = setInterval(() => setPcaMode(pcaTarget > 0.5 ? 'raw' : 'feat'), 3600);
}}
function resetPcaSim() {{
  if (pcaLoopTimer) togglePcaAnim();
  setPcaMode('feat', true);
}}

// ============================================================================
// SIM #6 (S24): RAKIT TRANSFER LEARNING (BIG SIM)
// ============================================================================
let surgStep = 3, surgTimer = null, surgActive = false;
const SURG_DATA = [
  {{
    pill: 'Tahap 1/4 · Model Utuh ImageNet (1.000 Kelas)',
    baseTxt: 'BASE PRETRAINED CNN (154 Layer)',
    baseBg: '#FCE8E6', baseBd: '#EA4335',
    headTxt: 'HEAD LAMA IMAGENET', headSub: 'Dense(1000, softmax)<br/>Tidak kenal Frozen!', headBg: '#FCE8E6', headBd: '#EA4335',
    outDim: '(1000,) ImageNet', badge: 'Head Lama ✕', badgeCol: '#C5221F',
    tot: P04.pre.full_params, frz: 0, trn: P04.pre.full_params,
    code: 'model = MobileNetV2(weights="imagenet", include_top=True)  # 1.000 kelas ImageNet',
    interpCls: 'callout red',
    interp: '<strong>Belum cocok untuk Frozen:</strong> Ujung model masih berakhiran <code>Dense(1000)</code> ImageNet — harus dilepas dan diganti 5 kelas Frozen.',
    col: 'sync-red',
  }},
  {{
    pill: 'Tahap 2/4 · Lepas Head Lama (include_top=False)',
    baseTxt: 'BASE PRETRAINED CNN (154 Layer)',
    baseBg: '#FEF7E0', baseBd: '#FBBC04',
    headTxt: 'HEAD LAMA DILEPAS', headSub: 'Output fitur: 7×7×1280<br/>Siap disambung head baru', headBg: '#F8F9FA', headBd: '#DADCE0',
    outDim: '(7,7,1280) Fitur', badge: 'Tanpa Head', badgeCol: '#B06000',
    tot: P04.pre.base_params, frz: 0, trn: P04.pre.base_params,
    code: 'base = MobileNetV2(input_shape=(224,224,3), include_top=False, weights="imagenet")',
    interpCls: 'callout yellow',
    interp: '<strong>Head lama dilepas:</strong> Kini tersisa ekstraktor fitur <code>154</code> layer dengan keluaran tensor <code>7&times;7&times;1280</code> (= 62.720 angka fitur).',
    col: 'sync-yellow',
  }},
  {{
    pill: 'Tahap 3/4 · Bekukan Base (base.trainable = False)',
    baseTxt: '🔒 BASE PRETRAINED CNN (BEKU)',
    baseBg: '#E8F0FE', baseBd: '#4285F4',
    headTxt: 'BELUM ADA HEAD', headSub: 'Bobot ImageNet terkunci aman<br/>0 param dilatih sementara', headBg: '#F8F9FA', headBd: '#DADCE0',
    outDim: '(7,7,1280) Terkunci', badge: 'Base Terkunci 🔒', badgeCol: '#1A73E8',
    tot: P04.pre.base_params, frz: P04.pre.base_params, trn: 0,
    code: 'base.trainable = False  # Kunci 2.257.984 bobot ImageNet!',
    interpCls: 'callout',
    interp: '<strong>Base dibekukan:</strong> Semua <code>2.257.984</code> bobot pretrained tidak ikut berubah saat training awal, mencegah kerusakan fitur di dataset kecil.',
    col: 'sync-blue',
  }},
  {{
    pill: 'Tahap 4/4 · Pasang Head Baru 5 Karakter Frozen ✓',
    baseTxt: '🔒 BASE PRETRAINED CNN (BEKU)',
    baseBg: '#E8F0FE', baseBd: '#4285F4',
    headTxt: '✨ HEAD BARU (DILATIH)', headSub: 'GAP (1280) → Dropout(0.25)<br/>→ Dense(5, softmax)', headBg: '#E6F4EA', headBd: '#34A853',
    outDim: '(5,) Frozen ✓', badge: 'Siap Tahap 1 ✓', badgeCol: '#137333',
    tot: P04.pre.fe_total, frz: P04.pre.fe_frozen, trn: P04.pre.fe_trainable,
    code: 'x = base(x, training=False)\\nx = GlobalAveragePooling2D()(x)\\nout = Dense(5, activation="softmax")(Dropout(0.25)(x))',
    interpCls: 'callout green',
    interp: `<strong>Siap Tahap 1 (Feature Extraction):</strong> Hanya <code>${{fmtNum(P04.pre.fe_trainable)}}</code> bobot head (0,28%) yang belajar; <code>${{fmtNum(P04.pre.fe_frozen)}}</code> bobot base aman!`,
    col: 'sync-green',
  }},
];

function renderSurg() {{
  const pill = document.getElementById('sg-pill');
  if (!pill) return;
  const s = SURG_DATA[surgStep];
  pill.textContent = s.pill;
  document.getElementById('sg-base-lock').textContent = s.baseTxt;
  const bb = document.getElementById('sg-base-box');
  bb.style.background = s.baseBg; bb.style.borderColor = s.baseBd;
  const hb = document.getElementById('sg-head-box');
  hb.style.background = s.headBg; hb.style.borderColor = s.headBd;
  document.getElementById('sg-head-ttl').textContent = s.headTxt;
  document.getElementById('sg-head-sub').innerHTML = s.headSub;
  document.getElementById('sg-code').textContent = s.code;
  const outDim = document.getElementById('sg-out-dim');
  if (outDim) outDim.textContent = s.outDim;
  const stBadge = document.getElementById('sg-step-badge');
  if (stBadge) {{ stBadge.textContent = s.badge; stBadge.style.color = s.badgeCol; }}
  const interp = document.getElementById('sg-interp');
  if (interp) {{ interp.className = s.interpCls; interp.innerHTML = s.interp; }}
  document.getElementById('sg-k-tot').textContent = fmtNum(s.tot);
  document.getElementById('sg-k-frz').textContent = fmtNum(s.frz);
  document.getElementById('sg-k-trn').textContent = fmtNum(s.trn);
  _syncCards(['sc-sg-0','sc-sg-1','sc-sg-2','sc-sg-3'], surgActive ? ('sc-sg-' + surgStep) : null, s.col);
}}
function setSurgStep(idx) {{ surgStep = idx; surgActive = true; renderSurg(); }}
function stepSurg() {{ surgStep = (surgStep + 1) % 4; surgActive = true; renderSurg(); }}
function toggleSurgPlay() {{
  const btn = document.getElementById('sg-play-btn');
  if (surgTimer) {{ clearInterval(surgTimer); surgTimer = null; if (btn) btn.innerHTML = '&#9654; Play'; return; }}
  if (btn) btn.innerHTML = '&#9208; Pause';
  surgStep = 0; surgActive = true; renderSurg();
  surgTimer = setInterval(() => {{
    if (surgStep >= 3) {{ clearInterval(surgTimer); surgTimer = null; if (btn) btn.innerHTML = '&#9654; Play'; return; }}
    surgStep++; renderSurg();
  }}, 2000);
}}
function resetSurg() {{ if (surgTimer) toggleSurgPlay(); surgStep = 3; surgActive = false; renderSurg(); }}

// ============================================================================
// SIM #7 (S29): FEATURE EXTRACTION VS FINE-TUNING SLIDER
// ============================================================================
function renderFtSim(highlight) {{
  const sl = document.getElementById('ft-slider');
  if (!sl) return;
  const idx = parseInt(sl.value, 10);
  const row = P04.unfreeze[idx];
  const n = row.unfrozen_layers;
  document.getElementById('ft-n-lbl').textContent = n + ' layer';
  document.getElementById('ft-k-trn').textContent = fmtNum(row.trainable_params);
  document.getElementById('ft-k-pct').textContent = row.trainable_pct.toFixed(1) + '%';
  const openPct = Math.round((n / 154) * 100);
  const frzPct = 100 - openPct;
  const fb = document.getElementById('ft-bar-frz');
  const ob = document.getElementById('ft-bar-open');
  fb.style.width = frzPct + '%';
  fb.textContent = frzPct > 18 ? `🔒 Beku (${{154-n}})` : '';
  ob.style.width = openPct + '%';
  ob.textContent = openPct > 16 ? `🔓 Buka (${{n}})` : '';

  const lrEl = document.getElementById('ft-k-lr');
  const box = document.getElementById('ft-status-box');
  const codeBox = document.getElementById('ft-code-box');
  const btns = document.querySelectorAll('#sim-ft-slide [onclick^="setFtPreset("]');
  if (btns.length >= 3) {{
    btns[0].className = idx === 0 ? 'btn-ui' : 'btn-ui outline';
    btns[1].className = (idx >= 1 && n <= 50) ? 'btn-ui green' : 'btn-ui outline';
    btns[2].className = n > 50 ? 'btn-ui red' : 'btn-ui outline';
  }}
  let activeCard = null, col = 'sync-blue';
  if (n === 0) {{
    lrEl.textContent = '1e-3';
    box.className = 'callout';
    box.innerHTML = '<strong>Tahap 1 — Feature Extraction:</strong> Seluruh base beku, hanya <strong>6.405 param</strong> head yang belajar. Aman &amp; wajib jadi tahap pertama!';
    if (codeBox) codeBox.textContent = `# Tahap 1: Feature Extraction (Seluruh 154 layer base dibekukan!)
base_model.trainable = False
x = base_model(inputs, training=False)
# Hanya melatih GAP -> Dropout(0.25) -> Dense(5): 6.405 param
model.compile(optimizer=tf.keras.optimizers.Adam(1e-3), ...)`;
    activeCard = 'sc-ft-fe'; col = 'sync-blue';
  }} else if (n <= 50) {{
    lrEl.textContent = '2e-5';
    box.className = 'callout green';
    box.innerHTML = `<strong>Tahap 2 — Fine-Tuning Ideal (${{n}} layer atas):</strong> Menyesuaikan fitur abstrak dengan <strong>LR kecil (2e-5)</strong> sambil menjaga BatchNorm tetap beku!`;
    if (codeBox) codeBox.textContent = `# Tahap 2: Buka ${{n}} layer teratas, tetapi tetap kunci BatchNormalization!
base_model.trainable = True
for layer in base_model.layers[:-${{n}}]:
    layer.trainable = False
for layer in base_model.layers:
    if isinstance(layer, tf.keras.layers.BatchNormalization):
        layer.trainable = False
model.compile(optimizer=tf.keras.optimizers.Adam(2e-5), ...)`;
    activeCard = 'sc-ft-ft'; col = 'sync-green';
  }} else {{
    lrEl.textContent = '1e-5 ⚠';
    box.className = 'callout red';
    box.innerHTML = `<strong>Peringatan (${{n}} layer dibuka = ${{fmtNum(row.trainable_params)}} param):</strong> Terlalu banyak bobot dilatih untuk dataset kecil — risiko overfitting tinggi!`;
    const sliceLine = n < 154 ? ('for layer in base_model.layers[:-' + n + ']: layer.trainable = False\\n') : '';
    if (codeBox) codeBox.textContent = `# HATI-HATI: Membuka ${{n}} layer (${{fmtNum(row.trainable_params)}} param) berisiko overfit!
base_model.trainable = True
${{sliceLine}}for layer in base_model.layers:
    if isinstance(layer, tf.keras.layers.BatchNormalization):
        layer.trainable = False
model.compile(optimizer=tf.keras.optimizers.Adam(1e-5), ...)  # LR sangat kecil`;
    activeCard = 'sc-ft-all'; col = 'sync-red';
  }}
  _syncCards(['sc-ft-fe','sc-ft-ft','sc-ft-all'], highlight ? activeCard : null, col);
}}
function setFtPreset(idx) {{
  const sl = document.getElementById('ft-slider');
  if (!sl) return;
  sl.value = idx;
  renderFtSim(true);
}}

// ============================================================================
// SIM #8 (S31): BALAPAN KURVA TRAINING NYATA (TRAIN/VAL ONLY)
// ============================================================================
let raceMode = 'all', raceEp = 16, raceTimer = null;
function drawRaceCanvas() {{
  const cv = document.getElementById('race-canvas');
  if (!cv) return;
  const ctx = cv.getContext('2d');
  const W = cv.width, H = cv.height, pl = 44, pr = 18, pt = 22, pb = 32;
  const pw = W - pl - pr, ph = H - pt - pb;
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = '#FAFBFD'; ctx.fillRect(0, 0, W, H);

  // Horizontal grid 0..100%
  ctx.font = '10px Roboto Mono, monospace';
  ctx.textAlign = 'left';
  for (let v = 0; v <= 100; v += 20) {{
    const y = pt + ph * (1 - v / 100);
    ctx.strokeStyle = v === 20 ? '#F6AEA9' : '#E8EAED';
    ctx.lineWidth = 1;
    ctx.setLineDash(v === 20 ? [4,4] : []);
    ctx.beginPath(); ctx.moveTo(pl, y); ctx.lineTo(W - pr, y); ctx.stroke();
    ctx.fillStyle = v === 20 ? '#C5221F' : '#5F6368';
    ctx.fillText(v + '%', 6, y + 3);
  }}
  ctx.setLineDash([]);
  // Baseline guess label cleanly in the 0-12% bottom strip so it never collides with curves
  ctx.fillStyle = '#C5221F'; ctx.font = '700 9px Poppins, Arial';
  ctx.fillText('Tebak Acak (5 Kelas = 20%)', pl + 6, pt + ph * 0.94);

  // Divider line at epoch 10 (FE -> FT) at 70% height so it stays clear of both curves
  const x10 = pl + (9 / 15) * pw;
  ctx.strokeStyle = '#A8DAB5'; ctx.lineWidth = 1.6; ctx.setLineDash([4,4]);
  ctx.beginPath(); ctx.moveTo(x10, pt); ctx.lineTo(x10, H - pb); ctx.stroke();
  ctx.setLineDash([]);
  const divY = pt + ph * 0.30;
  ctx.fillStyle = '#E6F4EA'; ctx.strokeStyle = '#A8DAB5'; ctx.lineWidth = 1;
  ctx.beginPath();
  if (ctx.roundRect) ctx.roundRect(x10 - 64, divY - 10, 128, 20, 6); else ctx.rect(x10 - 64, divY - 10, 128, 20);
  ctx.fill(); ctx.stroke();
  ctx.fillStyle = '#137333'; ctx.font = '700 9.5px Poppins, Arial'; ctx.textAlign = 'center';
  ctx.fillText('Mulai Fine-Tune (Ep 11)', x10, divY + 3.5);
  ctx.textAlign = 'left';

  const xOf = (epIdx) => pl + (epIdx / 15) * pw;
  const yOf = (val) => pt + ph * (1 - val / 100);

  function _drawBadge(txt, cx, cy, col, bg) {{
    ctx.font = '700 9.8px Roboto Mono, monospace';
    const bw = ctx.measureText(txt).width + 10;
    const bx = Math.max(pl + 2, Math.min(W - pr - bw, cx - bw / 2));
    const by = Math.max(4, Math.min(H - pb - 18, cy - 9));
    ctx.fillStyle = bg; ctx.strokeStyle = col; ctx.lineWidth = 1.2;
    ctx.beginPath();
    if (ctx.roundRect) ctx.roundRect(bx, by, bw, 17, 5); else ctx.rect(bx, by, bw, 17);
    ctx.fill(); ctx.stroke();
    ctx.fillStyle = col; ctx.textAlign = 'center';
    ctx.fillText(txt, bx + bw / 2, by + 11.8);
    ctx.textAlign = 'left';
  }}

  function plotSeries(arr, offset, color, bgCol, badgePrefix, yBias, xBias, maxEp) {{
    const pts = [];
    for (let i = 0; i < arr.length; i++) {{
      if (offset + i + 1 > maxEp) break;
      pts.push([xOf(offset + i), yOf(arr[i]), arr[i]]);
    }}
    if (!pts.length) return;
    ctx.strokeStyle = color; ctx.lineWidth = 2.8;
    ctx.beginPath();
    pts.forEach((p, idx) => idx === 0 ? ctx.moveTo(p[0], p[1]) : ctx.lineTo(p[0], p[1]));
    ctx.stroke();
    pts.forEach((p) => {{
      ctx.fillStyle = color; ctx.beginPath(); ctx.arc(p[0], p[1], 3.5, 0, Math.PI*2); ctx.fill();
    }});
    const last = pts[pts.length - 1];
    _drawBadge(`${{badgePrefix}} ${{last[2].toFixed(1)}}%`, last[0] + xBias, last[1] + yBias, color, bgCol);
  }}

  plotSeries(P04.race.scr_val, 0, '#C5221F', '#FCE8E6', 'Scratch', -15, 22, raceEp);
  if (raceMode === 'fe' || raceMode === 'all') plotSeries(P04.race.fe_val, 0, '#1A73E8', '#E8F0FE', 'FE', 18, -32, raceEp);
  if (raceMode === 'all' && raceEp >= 11) {{
    const bridged = [P04.race.fe_val[P04.race.fe_val.length - 1]].concat(P04.race.ft_val);
    plotSeries(bridged, 9, '#137333', '#E6F4EA', 'FT', 20, -28, raceEp);
  }}

  ctx.fillStyle = '#5F6368'; ctx.font = '10px Roboto Mono, monospace';
  for (let e = 1; e <= 16; e += 3) ctx.fillText('Ep' + e, xOf(e - 1) - 10, H - 10);
  document.getElementById('rc-ep-pill').textContent = `Epoch ${{raceEp}} / 16`;
}}

function setRaceMode(mode) {{
  raceMode = mode;
  raceEp = mode === 'scratch' ? 12 : (mode === 'fe' ? 10 : 16);
  const map = {{ scratch: ['sc-rc-scr','sync-red'], fe: ['sc-rc-fe','sync-blue'], all: ['sc-rc-ft','sync-green'] }};
  _syncCards(['sc-rc-scr','sc-rc-fe','sc-rc-ft'], map[mode][0], map[mode][1]);
  drawRaceCanvas();
}}
function stepRace() {{
  raceMode = 'all';
  raceEp = raceEp >= 16 ? 1 : raceEp + 1;
  drawRaceCanvas();
}}
function toggleRacePlay() {{
  const btn = document.getElementById('rc-play-btn');
  if (raceTimer) {{ clearInterval(raceTimer); raceTimer = null; if (btn) btn.innerHTML = '&#9654; Play'; return; }}
  if (btn) btn.innerHTML = '&#9208; Pause';
  raceMode = 'all'; raceEp = 1; drawRaceCanvas();
  raceTimer = setInterval(() => {{
    if (raceEp >= 16) {{ clearInterval(raceTimer); raceTimer = null; if (btn) btn.innerHTML = '&#9654; Play'; return; }}
    raceEp++; drawRaceCanvas();
  }}, 700);
}}
function resetRace() {{
  if (raceTimer) toggleRacePlay();
  raceMode = 'all'; raceEp = 16;
  _syncCards(['sc-rc-scr','sc-rc-fe','sc-rc-ft'], null);
  drawRaceCanvas();
}}

// ============================================================================
// SIM #9 (S33): LAB PREPROCESS_INPUT
// ============================================================================
let prepMode = 'm11';
function setPrepMode(mode, highlight) {{
  prepMode = mode;
  const rec = P04.prep[mode];
  if (!rec || !document.getElementById('pr-bars')) return;
  const e = rec.elsa;
  const ok = mode === 'm11';
  const warn = mode === '01';
  document.getElementById('pr-pill').textContent = rec.label;
  document.getElementById('pr-pill').className = ok ? 'pill green' : (warn ? 'pill yellow' : 'pill red');
  document.getElementById('pr-k-min').textContent = e.min;
  document.getElementById('pr-k-mean').textContent = e.mean;
  document.getElementById('pr-k-max').textContent = e.max;
  const accEl = document.getElementById('pr-k-acc');
  accEl.textContent = rec.val_acc + '%';
  accEl.style.color = ok ? '#137333' : (warn ? '#B06000' : '#C5221F');
  const lbl = document.getElementById('pr-pred-lbl');
  lbl.textContent = `Tebak: ${{e.pred}} (${{e.conf}}%)`;
  lbl.style.color = e.pred === 'elsa' ? '#137333' : '#C5221F';
  document.getElementById('pr-img').style.borderColor = ok ? '#34A853' : (warn ? '#FBBC04' : '#EA4335');
  _renderProbBars('pr-bars', e.probs, 'elsa', ok ? '#34A853' : (warn ? '#FBBC04' : '#EA4335'));
  const strip = document.getElementById('pr-scale-strip');
  if (strip) {{
    const cells = ok ? [
      ['Rentang Input', '<code>[-1.0, +1.0]</code>', '#137333'],
      ['Titik Pusat Nol', 'Rata-rata <code>' + e.mean + '</code> (seimbang)', '#137333'],
      ['Respon Filter ImageNet', 'Aktif normal &rarr; <strong>Elsa ' + e.conf + '%</strong>', '#137333'],
    ] : (warn ? [
      ['Rentang Input', '<code>[0.0, +1.0]</code> (tanpa minus)', '#B06000'],
      ['Titik Pusat Bergeser', 'Rata-rata <code>' + e.mean + '</code> (bias positif)', '#B06000'],
      ['Respon Filter ImageNet', 'Aktivasi miring &rarr; Val <strong>' + rec.val_acc + '%</strong>', '#B06000'],
    ] : [
      ['Rentang Input', '<code>[0, 255]</code> (mentah ratusan&times;)', '#C5221F'],
      ['Titik Pusat Meluap', 'Rata-rata <code>' + e.mean + '</code> (jauh &gt; 1)', '#C5221F'],
      ['Respon Filter ImageNet', 'Jenuh &amp; rusak &rarr; Tebak <strong>' + e.pred + '</strong>', '#C5221F'],
    ]);
    strip.innerHTML = cells.map(([k, v, col]) =>
      `<div style="background:#FFF; border:1px solid #DADCE0; border-radius:7px; padding:6px 8px;">` +
      `<div style="font-size:9.6px; color:#5F6368; font-weight:700;">${{k}}</div>` +
      `<div style="font-size:10.6px; color:${{col}}; margin-top:2px;">${{v}}</div></div>`
    ).join('');
  }}
  const call = document.getElementById('pr-callout');
  if (ok) {{
    call.className = 'callout green';
    call.innerHTML = `<strong>Skala Benar [-1, +1]:</strong> Distribusi piksel terpusat di sekitar nol &rarr; Val Acc nyata mencapai <strong>${{rec.val_acc}}%</strong>!`;
  }} else if (warn) {{
    call.className = 'callout yellow';
    call.innerHTML = `<strong>Skala Salah [0, +1]:</strong> Lupa menggeser ke negatif membuat bobot ImageNet bergeser &rarr; Val Acc turun ke <strong>${{rec.val_acc}}%</strong>!`;
  }} else {{
    call.className = 'callout red';
    call.innerHTML = `<strong>Fatal [0, 255]:</strong> Angka mentah raksasa langsung menghancurkan aktivasi MobileNetV2 &rarr; Val Acc anjlok ke <strong>${{rec.val_acc}}%</strong>!`;
  }}
  if (highlight) {{
    const map = {{ m11: ['sc-pr-m11','sync-green'], '01': ['sc-pr-01','sync-yellow'], '255': ['sc-pr-255','sync-red'] }};
    _syncCards(['sc-pr-m11','sc-pr-01','sc-pr-255'], map[mode][0], map[mode][1]);
  }} else {{
    _syncCards(['sc-pr-m11','sc-pr-01','sc-pr-255'], null);
  }}
}}
function resetPrepSim() {{ setPrepMode('m11', false); }}

// ============================================================================
// ULTIMATE SIM (S36): FULL TRANSFER LEARNING EPOCH 0 -> 16
// ============================================================================
let ultChar = 'elsa', ultEp = 16, ultPipeIdx = -1, ultTimer = null;

function drawUltCanvas() {{
  const cv = document.getElementById('ult-canvas');
  if (!cv) return;
  const ctx = cv.getContext('2d');
  const W = cv.width, H = cv.height, pl = 38, pr = 14, pt = 14, pb = 24;
  const pw = W - pl - pr, ph = H - pt - pb;
  ctx.clearRect(0, 0, W, H);
  ctx.fillStyle = '#FAFBFD'; ctx.fillRect(0, 0, W, H);

  for (let v = 0; v <= 100; v += 25) {{
    const y = pt + ph * (1 - v / 100);
    ctx.strokeStyle = '#E8EAED'; ctx.beginPath(); ctx.moveTo(pl, y); ctx.lineTo(W-pr, y); ctx.stroke();
    ctx.fillStyle = '#5F6368'; ctx.font = '9.5px Roboto Mono, monospace'; ctx.fillText(v + '%', 4, y + 3);
  }}
  const xOf = (ep) => pl + (ep / 16) * pw;
  const yAcc = (a) => pt + ph * (1 - a / 100);

  // Plot Val Acc curve up to ultEp
  ctx.strokeStyle = '#137333'; ctx.lineWidth = 2.6;
  ctx.beginPath();
  for (let i = 0; i <= ultEp; i++) {{
    const s = P04.snaps[i];
    const x = xOf(s.epoch), y = yAcc(s.val_acc);
    if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
  }}
  ctx.stroke();
  for (let i = 0; i <= ultEp; i++) {{
    const s = P04.snaps[i];
    ctx.fillStyle = s.epoch === 0 ? '#EA4335' : (s.epoch <= 10 ? '#1A73E8' : '#137333');
    ctx.beginPath(); ctx.arc(xOf(s.epoch), yAcc(s.val_acc), i === ultEp ? 5 : 3, 0, Math.PI*2); ctx.fill();
  }}
  ctx.fillStyle = '#5F6368'; ctx.font = '9.5px Roboto Mono, monospace';
  [0,4,8,10,13,16].forEach((e) => ctx.fillText('E'+e, xOf(e)-7, H-7));
}}

function renderUlt() {{
  if (!document.getElementById('ult-prob-bars')) return;
  const snap = P04.snaps[ultEp] || P04.snaps[P04.snaps.length - 1];
  document.getElementById('ult-ep-slider').value = ultEp;
  document.getElementById('ult-ep-pill').textContent = `Ep ${{snap.epoch}} · Val ${{snap.val_acc}}%`;
  document.getElementById('ult-stage-badge').textContent = snap.stage;
  document.getElementById('ult-loss-txt').textContent = `Val Loss: ${{snap.val_loss.toFixed(2)}}`;
  P04.classes.forEach((c) => {{
    const el = document.getElementById('ult-chip-' + c);
    if (el) el.classList.toggle('active', c === ultChar);
  }});
  for (let i = 0; i < 6; i++) {{
    const nd = document.getElementById('up-' + i);
    if (!nd) continue;
    nd.classList.toggle('active-node', ultPipeIdx === i);
    nd.classList.toggle('done-node', ultPipeIdx > i);
  }}
  const probs = snap.show_probs[ultChar];
  _renderProbBars('ult-prob-bars', probs, ultChar, '#34A853');
  let okCnt = 0;
  const badges = P04.classes.map((c, idx) => {{
    const pr = snap.show_probs[c];
    const win = pr.indexOf(Math.max(...pr)) === idx;
    if (win) okCnt++;
    return `<span style="padding:1px 6px; border-radius:5px; background:${{win?'#E6F4EA':'#FCE8E6'}}; color:${{win?'#137333':'#C5221F'}}; font-weight:700;">${{c[0].toUpperCase()}} ${{win?'✓':'✕'}}</span>`;
  }}).join(' ');
  document.getElementById('ult-score-strip').innerHTML = `Showcase 5 Karakter: ${{badges}} &nbsp;&rarr;&nbsp; <strong>${{okCnt}}/5 Benar</strong>`;
  drawUltCanvas();
}}
function setUltChar(c) {{ ultChar = c; renderUlt(); }}
function setUltEpoch(ep) {{ ultEp = ep; renderUlt(); }}
function stepUltStage() {{ ultPipeIdx = (ultPipeIdx + 1) % 6; renderUlt(); }}
function toggleUltPlay() {{
  const btn = document.getElementById('ult-play-btn');
  if (ultTimer) {{ clearInterval(ultTimer); ultTimer = null; if (btn) btn.innerHTML = '&#9654; Play'; return; }}
  if (btn) btn.innerHTML = '&#9208; Pause';
  ultEp = 0; ultPipeIdx = 0; renderUlt();
  ultTimer = setInterval(() => {{
    ultEp++;
    ultChar = P04.classes[ultEp % P04.classes.length];
    ultPipeIdx = ultEp % 6;
    if (ultEp >= 16) {{
      ultEp = 16; ultPipeIdx = 5; renderUlt();
      clearInterval(ultTimer); ultTimer = null;
      if (btn) btn.innerHTML = '&#9654; Play';
      return;
    }}
    renderUlt();
  }}, 1200);
}}
function resetUltSim() {{ if (ultTimer) toggleUltPlay(); ultEp = 16; ultChar = 'elsa'; ultPipeIdx = -1; renderUlt(); }}

// Initial render on load
(function initP04Sims() {{
  renderConvSim(false, null, true);
  renderSP();
  renderCnnSim();
  renderFmSim();
  setZsChar('christoph');
  drawPcaCanvas(1.0);
  renderSurg();
  renderFtSim(false);
  drawRaceCanvas();
  setPrepMode('m11', false);
  renderUlt();

  const inCv = document.getElementById('conv-in-cv');
  if (inCv) {{
    inCv.addEventListener('click', (ev) => {{
      const rect = inCv.getBoundingClientRect();
      const c = Math.max(0, Math.min(CONV_OUT - 1, Math.floor(((ev.clientX - rect.left) / rect.width) * CONV_N) - 1));
      const r = Math.max(0, Math.min(CONV_OUT - 1, Math.floor(((ev.clientY - rect.top) / rect.height) * CONV_N) - 1));
      convR = r; convC = c; renderConvSim(true);
    }});
  }}
}})();

// ============================================================================
// PDF / PPTX INTERACTIVE EXPANDERS (100% Generic Exporter Contract)
// ============================================================================
window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];

// Expander 1: Sim #1 Conv Kernel (Sobel V on real dress edge r=10,c=13 vs Pertajam r=11,c=13)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-conv-slide');
  if (!slide) return;
  const states = [['sobel_v', 10, 13], ['sharp', 11, 13]];
  const clones = states.map(([k, r, c]) => {{
    convKey = k; convR = r; convC = c; renderConvSim(true, 'sc-conv-3', true);
    return cloneSlideWithCanvases(slide, 'conv-' + k);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 1b: S08 Stride & Padding Visualizer (Valid S=1 vs Same S=2)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-sp-slide');
  if (!slide) return;
  const states = [[28, 3, 1, 0, 'valid'], [224, 3, 2, 1, 'same2']];
  const clones = states.map(([n, k, s, p, tag]) => {{
    setSPPreset(n, k, s, p);
    return cloneSlideWithCanvases(slide, 'sp-' + tag);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 1c: S13 Sim #2 Full CNN Flow (capture completed 6-stage state in PDF/PPTX)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-cnn-slide');
  if (!slide) return;
  cnnChar = 'elsa'; cnnStep = 5; renderCnnSim();
  const cl = cloneSlideWithCanvases(slide, 'cnn-done');
  slide.parentNode.insertBefore(cl, slide);
  slide.remove();
}});

// Expander 2: Sim #3 Feature Map Depths (d1 Conv1_relu vs d4 out_relu)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-fmap-slide');
  if (!slide) return;
  const clones = ['d1', 'd4'].map((dk) => {{
    fmChar = 'elsa'; fmDepth = dk; fmActive = true; renderFmSim();
    return cloneSlideWithCanvases(slide, 'fmap-' + dk);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 2b: Sim #4 Zero-Shot (Christoph Polos vs Elsa Latar Ramai)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-zs-slide');
  if (!slide) return;
  const clones = ['christoph', 'elsa_ramai'].map((k) => {{
    setZsChar(k);
    return cloneSlideWithCanvases(slide, 'zs-' + k);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 3: Sim #5 PCA Space (Raw Pixels vs ImageNet 1280-d)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-pca-slide');
  if (!slide) return;
  const clones = ['raw', 'feat'].map((m) => {{
    setPcaMode(m, true);
    return cloneSlideWithCanvases(slide, 'pca-' + m);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 4: Sim #6 Bedah Kepala (Tahap 1 Full ImageNet vs Tahap 4 Base Beku + Head Baru)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-surg-slide');
  if (!slide) return;
  const clones = [0, 3].map((st) => {{
    setSurgStep(st);
    return cloneSlideWithCanvases(slide, 'surg-' + st);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 5: Sim #7 Feature Extraction (0) vs Fine-Tuning (30)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-ft-slide');
  if (!slide) return;
  const clones = [0, 3].map((idx) => {{
    setFtPreset(idx);
    return cloneSlideWithCanvases(slide, 'ft-' + idx);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 6: Sim #9 Preprocess Trap ([-1,+1] Benar vs [0,255] Fatal)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-prep-slide');
  if (!slide) return;
  const clones = ['m11', '255'].map((m) => {{
    setPrepMode(m, true);
    return cloneSlideWithCanvases(slide, 'prep-' + m);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 7: Ultimate Sim (Epoch 0 Acak vs Epoch 16 Terlatih)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-ult-slide');
  if (!slide) return;
  const clones = [0, 16].map((ep) => {{
    ultChar = 'elsa'; ultEp = ep; ultPipeIdx = ep === 0 ? 0 : 5; renderUlt();
    return cloneSlideWithCanvases(slide, 'ult-ep' + ep);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});
"""
