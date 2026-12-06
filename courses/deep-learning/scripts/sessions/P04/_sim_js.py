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
        "fullCnn": d["e2_arch"]["full_cnn_demo"],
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
// SIM #2 (S14): FULL CNN END-TO-END (TAHAP 1 -> 2 -> 3 -> 4 -> 5, P02 STANDARD)
// ============================================================================
const FCNN_CLS_COLS = ['#EA4335', '#4285F4', '#FBBC04', '#34A853', '#8E24AA'];
let fcnnPhotoIdx = 1;     // Default: Elsa (index 1 in Anna, Elsa, Christoph, Olaf, Sven)
let fcnnEpochIdx = 7;     // Default: Checkpoint 8/8 (Step 85, 5/5 tepat!)
let fcnnStage = 0;        // 0 = overview, 1..5 = active stage highlight
let fcnnMode = 'idle';    // 'idle' | 'single' | 'full'
let fcnnFullDone = false;
let fcnnProg = 0;
let fcnnRaf = null;
let fcnnLastTs = 0;
let fcnnCache = null;
const fcnnPlayEpochs = [0, 2, 5, 7];
let fcnnPlayEpPos = 0;

function _fcnnHexRgba(hex, a) {{
  const h = hex.replace('#', '');
  const n = parseInt(h, 16);
  return `rgba(${{(n >> 16) & 255}},${{(n >> 8) & 255}},${{n & 255}},${{a}})`;
}}

function _fcnnSetBtns() {{
  const bFull = document.getElementById('fcnn-btn-full');
  const bPlay = document.getElementById('fcnn-btn-play');
  if (bFull) {{
    const isFull = fcnnMode === 'full';
    bFull.textContent = isFull ? '■ Stop Full' : '▶ Full 8 Tahap';
    bFull.style.background = isFull ? '#EA4335' : '#1A73E8';
    bFull.style.borderColor = isFull ? '#EA4335' : '#1A73E8';
  }}
  if (bPlay) {{
    const isSingle = fcnnMode === 'single';
    bPlay.textContent = isSingle ? '■ Stop' : '▶ 1 Foto';
    bPlay.style.background = isSingle ? '#EA4335' : '#34A853';
    bPlay.style.borderColor = isSingle ? '#EA4335' : '#34A853';
  }}
}}

function _fcnnClearCanvas() {{
  const c = document.getElementById('fcnn-motion-canvas');
  if (!c) return;
  const ctx = c.getContext('2d');
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, c.width, c.height);
}}

function _stopFcnnAnim() {{
  if (fcnnRaf !== null) {{ cancelAnimationFrame(fcnnRaf); fcnnRaf = null; }}
  fcnnMode = 'idle';
  _fcnnSetBtns();
}}

function _fcnnBuildCharBar() {{
  const host = document.getElementById('fcnn-char-bar');
  if (!host || !P04.fullCnn) return;
  const D = P04.fullCnn;
  const epObj = D.epochs[fcnnEpochIdx];
  if (host.children.length === 0) {{
    host.innerHTML = D.classes.map((cls, idx) => `
      <button type="button" id="fcnn-ch-${{idx}}" class="fcnn-char-btn${{idx === fcnnPhotoIdx ? ' active' : ''}}" onclick="selectFcnnChar(${{idx}})" title="Uji foto nyata ${{cls}} di Full CNN!">
        <img src="${{D.thumbs[idx]}}" alt="${{cls}}" style="border-color:${{FCNN_CLS_COLS[idx]}};"/>
        <span>${{cls}}</span>
        <span id="fcnn-ch-dot-${{idx}}" class="fcnn-char-dot"></span>
      </button>
    `).join('');
  }}
  for (let i = 0; i < 5; i++) {{
    const btn = document.getElementById(`fcnn-ch-${{i}}`);
    if (btn) btn.classList.toggle('active', i === fcnnPhotoIdx);
    const dot = document.getElementById(`fcnn-ch-dot-${{i}}`);
    if (dot) {{
      const row = epObj.photos[i];
      const pT = row.probs[i];
      dot.style.background = !row.ok ? '#EA4335' : (pT >= 60 ? '#34A853' : '#FBBC04');
      dot.title = `${{D.classes[i]}}: ${{pT.toFixed(1)}}% (${{row.ok ? (pT >= 60 ? 'Yakin' : 'Benar/Ragu') : 'Salah'}})`;
    }}
  }}
}}

function _fcnnRenderSvg() {{
  if (!P04.fullCnn) return;
  _fcnnBuildCharBar();
  const svg = document.getElementById('fcnn-svg');
  if (!svg) return;
  const D = P04.fullCnn;
  const epObj = D.epochs[fcnnEpochIdx];
  const ph = epObj.photos[fcnnPhotoIdx];
  const epNum = epObj.epoch;
  const realStep = epObj.real_step;
  const clsName = D.classes[fcnnPhotoIdx];
  const cNames = D.classes;
  const isCorrect = ph.ok;
  const winPct = ph.probs[ph.pred];
  const isConf = isCorrect && winPct >= 60;
  const st = fcnnStage;
  const isBackprop = st === 5;
  const isFullRunning = fcnnMode === 'full';

  const sl = document.getElementById('fcnn-ep-slider');
  if (sl) sl.value = String(epNum);
  const pill = document.getElementById('fcnn-ep-pill');
  if (pill) {{
    pill.textContent = `T${{epNum}}/8 · ${{epObj.acc}}/5 · ${{epObj.avg_loss.toFixed(2)}}`;
    pill.style.color = epObj.acc < 3 ? '#C5221F' : (epObj.acc === 5 && epObj.avg_loss < 0.45 ? '#137333' : '#B06000');
  }}

  const stageCardIds = ['fcnn-card-1', 'fcnn-card-2', 'fcnn-card-3', 'fcnn-card-4', 'fcnn-card-5'];
  const stageCols = ['sync-blue', 'sync-blue', 'sync-yellow', 'sync-green', 'sync-red'];
  if (st >= 1 && st <= 5) _syncCards(stageCardIds, stageCardIds[st - 1], stageCols[st - 1]);
  else _syncCards(stageCardIds, null);

  const rowY = [82, 112, 142, 172, 202];
  const colStroke = (colStage, baseCol) => (st === colStage ? baseCol : (st === 0 ? baseCol : '#DADCE0'));
  const colSw = (colStage) => (st === colStage ? '2.8' : '1.7');
  const colOp = (colStage) => (st === 0 || st === colStage ? '1' : '0.78');

  let h = '';
  // Top Backpropagation return arc -> points to BOTH Kernel Conv2D (x=254) & Head W,b (x=479)
  const bpArcCol = isBackprop ? '#EA4335' : '#E0E3E7';
  const bpArcSw = isBackprop ? '2.8' : '1.4';
  const bpArcOp = isBackprop ? '1' : '0.72';
  h += `<path d="M 946 22 C 946 4, 254 4, 254 22" fill="none" stroke="${{bpArcCol}}" stroke-width="${{bpArcSw}}" stroke-dasharray="6,4" opacity="${{bpArcOp}}"/>`;
  h += `<path d="M 479 9 L 479 22" fill="none" stroke="${{bpArcCol}}" stroke-width="${{bpArcSw}}" stroke-dasharray="4,3" opacity="${{bpArcOp}}"/>`;
  h += `<polygon points="249,20 259,20 254,29" fill="${{bpArcCol}}" opacity="${{bpArcOp}}"/>`;
  h += `<polygon points="474,20 484,20 479,29" fill="${{bpArcCol}}" opacity="${{bpArcOp}}"/>`;
  h += `<rect x="526" y="1" width="332" height="16" rx="8" fill="${{isBackprop ? '#FCE8E6' : '#F8F9FA'}}" stroke="${{isBackprop ? '#EA4335' : '#DADCE0'}}" stroke-width="1.3"/>`;
  h += `<text x="692" y="11.8" text-anchor="middle" font-family="Poppins, Arial" font-size="7.6" font-weight="800" fill="${{isBackprop ? '#C5221F' : '#5F6368'}}">↩ BACKPROPAGATION + GD (Koreksi Kernel Conv2D &amp; Head W, b)</text>`;

  // COL 1: INPUT FOTO (x=4..124, w=120)
  h += `<g opacity="${{colOp(1)}}">`;
  h += `<rect x="4" y="28" width="120" height="250" rx="13" fill="#F8F9FA" stroke="${{colStroke(1, '#4285F4')}}" stroke-width="${{colSw(1)}}"/>`;
  h += `<rect x="16" y="36" width="96" height="16" rx="8" fill="#E8F0FE"/><text x="64" y="47" text-anchor="middle" font-family="Poppins, Arial" font-size="7.6" font-weight="800" fill="#1A73E8">LANGKAH 1 · PIKSEL</text>`;
  h += `<text x="64" y="65" text-anchor="middle" font-family="Poppins, Arial" font-size="9.6" font-weight="700" fill="#202124">Foto ${{clsName}}</text>`;
  h += `<defs><clipPath id="fcnn-ph-clip"><rect x="18" y="74" width="92" height="92" rx="10"/></clipPath></defs>`;
  h += `<image href="${{D.thumbs[fcnnPhotoIdx]}}" x="18" y="74" width="92" height="92" preserveAspectRatio="xMidYMid slice" clip-path="url(#fcnn-ph-clip)"/>`;
  for (let g = 1; g < 4; g++) {{
    h += `<line x1="${{18 + g * 23}}" y1="74" x2="${{18 + g * 23}}" y2="166" stroke="rgba(255,255,255,0.45)" stroke-width="0.9"/>`;
    h += `<line x1="18" y1="${{74 + g * 23}}" x2="110" y2="${{74 + g * 23}}" stroke="rgba(255,255,255,0.45)" stroke-width="0.9"/>`;
  }}
  h += `<rect x="18" y="74" width="92" height="92" rx="10" fill="none" stroke="${{FCNN_CLS_COLS[fcnnPhotoIdx]}}" stroke-width="2.4"/>`;
  if (isFullRunning) {{
    h += `<rect x="22" y="78" width="84" height="14" rx="5" fill="rgba(26,115,232,0.92)"/>`;
    h += `<text x="64" y="87.8" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.1" font-weight="800" fill="#FFFFFF">T${{epNum}}/8 · Foto ${{fcnnPhotoIdx + 1}}/5</text>`;
  }}
  h += `<rect x="20" y="176" width="88" height="18" rx="6" fill="#E8F0FE" stroke="#C6DAFC" stroke-width="1"/><text x="64" y="188" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="#1A73E8">224 × 224 × 3</text>`;
  h += `<text x="64" y="210" text-anchor="middle" font-family="Roboto, Arial" font-size="7.8" fill="#5F6368">Bentuk 2D utuh [0–1]</text>`;
  h += `<rect x="12" y="222" width="104" height="44" rx="8" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.2"/>`;
  h += `<text x="64" y="237" text-anchor="middle" font-family="Roboto, Arial" font-size="7.4" fill="#5F6368">Label Asli (Ground Truth)</text>`;
  h += `<text x="64" y="254" text-anchor="middle" font-family="Poppins, Arial" font-size="9.6" font-weight="800" fill="#202124">${{clsName}} (y${{fcnnPhotoIdx + 1}}=1)</text>`;
  h += `</g>`;

  // Arrow 1 -> 2 (Conv2D, gap x=124..158)
  const a12Col = st === 1 || st === 2 ? '#4285F4' : '#9AA0A6';
  h += `<text x="141" y="140" text-anchor="middle" font-family="Poppins, Arial" font-size="6.8" font-weight="700" fill="${{a12Col}}">Conv2D</text>`;
  h += `<line x1="126" y1="150" x2="149" y2="150" stroke="${{a12Col}}" stroke-width="2.4"/><polygon points="147,145.5 155,150 147,154.5" fill="${{a12Col}}"/>`;

  // COL 2: BADAN CNN — 3 BLOK CONV2D + RELU + MAXPOOL (x=158..350, w=192)
  h += `<g opacity="${{colOp(2)}}">`;
  h += `<rect x="158" y="28" width="192" height="250" rx="13" fill="#E8F0FE" stroke="${{colStroke(2, isBackprop ? '#EA4335' : '#4285F4')}}" stroke-width="${{colSw(2)}}"/>`;
  h += `<rect x="178" y="36" width="152" height="16" rx="8" fill="#FFFFFF" stroke="${{isBackprop ? '#EA4335' : '#C6DAFC'}}" stroke-width="1"/><text x="254" y="47" text-anchor="middle" font-family="Poppins, Arial" font-size="7.4" font-weight="800" fill="${{isBackprop ? '#C5221F' : '#1A73E8'}}">LANGKAH 2 · CONV2D + POOL</text>`;
  h += `<text x="254" y="62.5" text-anchor="middle" font-family="Roboto, Arial" font-size="7.2" fill="#5F6368">Ekstrak Feature Map (Tanpa Flatten Awal!)</text>`;

  // Blok 1 + FMap 1
  h += `<rect x="166" y="69" width="176" height="49" rx="9" fill="#FFFFFF" stroke="${{isBackprop ? '#F6AEA9' : '#C6DAFC'}}" stroke-width="1.3"/>`;
  h += `<text x="174" y="84" font-family="Poppins, Arial" font-size="8.3" font-weight="800" fill="#1A73E8">Blok 1 · 32 Kernel 3×3</text>`;
  h += `<text x="174" y="96.5" font-family="Roboto Mono, monospace" font-size="7.2" fill="#3C4043">ReLU + Pool → 112×112×32</text>`;
  h += `<text x="174" y="109" font-family="Roboto, Arial" font-size="7.0" fill="#5F6368">Tepi &amp; garis awal</text>`;
  h += `<image href="${{D.fmaps_b1[fcnnPhotoIdx]}}" x="297" y="73.5" width="40" height="40" preserveAspectRatio="xMidYMid cover"/>`;
  h += `<rect x="297" y="73.5" width="40" height="40" rx="5" fill="none" stroke="#4285F4" stroke-width="1.4"/>`;

  // Blok 2
  h += `<rect x="166" y="124" width="176" height="45" rx="9" fill="#FFFFFF" stroke="${{isBackprop ? '#F6AEA9' : '#C6DAFC'}}" stroke-width="1.3"/>`;
  h += `<text x="174" y="139" font-family="Poppins, Arial" font-size="8.3" font-weight="800" fill="#B06000">Blok 2 · 64 Kernel 3×3</text>`;
  h += `<text x="174" y="151.5" font-family="Roboto Mono, monospace" font-size="7.2" fill="#3C4043">ReLU + Pool → 56×56×64</text>`;
  h += `<text x="174" y="163.5" font-family="Roboto, Arial" font-size="7.0" fill="#5F6368">Tekstur &amp; lekuk warna</text>`;
  h += `<rect x="293" y="135" width="44" height="22" rx="6" fill="#FEF7E0" stroke="#FDE293" stroke-width="1"/><text x="315" y="149" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" font-weight="800" fill="#B06000">64 peta</text>`;

  // Blok 3 + FMap 3
  h += `<rect x="166" y="175" width="176" height="50" rx="9" fill="#FFFFFF" stroke="${{isBackprop ? '#F6AEA9' : '#A8DAB5'}}" stroke-width="1.3"/>`;
  h += `<text x="174" y="190" font-family="Poppins, Arial" font-size="8.3" font-weight="800" fill="#137333">Blok 3 · 128 Kernel 3×3</text>`;
  h += `<text x="174" y="202.5" font-family="Roboto Mono, monospace" font-size="7.2" fill="#3C4043">ReLU + Pool → 28×28×128</text>`;
  h += `<text x="174" y="215" font-family="Roboto, Arial" font-size="7.0" fill="#5F6368">Bentuk objek figurin</text>`;
  h += `<image href="${{D.fmaps_b3[fcnnPhotoIdx]}}" x="297" y="180" width="40" height="40" preserveAspectRatio="xMidYMid cover"/>`;
  h += `<rect x="297" y="180" width="40" height="40" rx="5" fill="none" stroke="#34A853" stroke-width="1.4"/>`;

  h += `<rect x="170" y="233" width="168" height="36" rx="8" fill="${{isBackprop ? '#FCE8E6' : '#FFFFFF'}}" stroke="${{isBackprop ? '#EA4335' : '#C6DAFC'}}" stroke-width="1.2"/>`;
  h += `<text x="254" y="248" text-anchor="middle" font-family="Poppins, Arial" font-size="7.9" font-weight="800" fill="${{isBackprop ? '#C5221F' : '#1A73E8'}}">${{isBackprop ? '↩ Update Kernel Weights!' : 'Base Model (3 Blocks)'}}</text>`;
  h += `<text x="254" y="261" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" fill="#5F6368">${{fmtNum(D.base_params)}} Kernel weights</text>`;
  h += `</g>`;

  // Arrow 2 -> 3 (GAP, gap x=350..382)
  const a23Col = st === 2 || st === 3 ? '#FBBC04' : '#9AA0A6';
  h += `<text x="366" y="140" text-anchor="middle" font-family="Poppins, Arial" font-size="7.4" font-weight="800" fill="${{a23Col}}">GAP</text>`;
  h += `<line x1="352" y1="150" x2="374" y2="150" stroke="${{a23Col}}" stroke-width="2.4"/><polygon points="372,145.5 380,150 372,154.5" fill="${{a23Col}}"/>`;

  // COL 3: KEPALA CNN — GAP -> DENSE (5 SKOR MENTAH) (x=382..576, w=194)
  h += `<g opacity="${{colOp(3)}}">`;
  h += `<rect x="382" y="28" width="194" height="250" rx="13" fill="#FEF7E0" stroke="${{colStroke(3, isBackprop ? '#EA4335' : '#FBBC04')}}" stroke-width="${{colSw(3)}}"/>`;
  h += `<rect x="403" y="36" width="152" height="16" rx="8" fill="#FFFFFF" stroke="${{isBackprop ? '#EA4335' : '#FDE293'}}" stroke-width="1"/><text x="479" y="47" text-anchor="middle" font-family="Poppins, Arial" font-size="7.4" font-weight="800" fill="${{isBackprop ? '#C5221F' : '#B06000'}}">LANGKAH 3 · GAP &rarr; DENSE</text>`;
  h += `<text x="479" y="63" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.1" fill="#5F6368">128 rata² → Dense(64) → z₁..z₅</text>`;

  let maxZIdx = 0;
  for (let j = 1; j < 5; j++) {{ if (ph.z[j] > ph.z[maxZIdx]) maxZIdx = j; }}
  const fmtS = (v) => (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(2);
  for (let j = 0; j < 5; j++) {{
    const zv = ph.z[j];
    const isTgt = j === fcnnPhotoIdx;
    const isTop = j === maxZIdx;
    const rFill = isTop ? (isTgt ? '#E6F4EA' : '#FCE8E6') : '#FFFFFF';
    const rStr = isTgt ? (isTop ? '#34A853' : '#FBBC04') : (isTop ? '#EA4335' : '#E0E3E7');
    h += `<rect x="390" y="${{rowY[j] - 12}}" width="178" height="24" rx="7" fill="${{rFill}}" stroke="${{rStr}}" stroke-width="${{isTgt || isTop ? '1.7' : '1.0'}}"/>`;
    h += `<circle cx="403" cy="${{rowY[j]}}" r="8.2" fill="${{FCNN_CLS_COLS[j]}}"/>`;
    h += `<text x="403" y="${{rowY[j] + 2.8}}" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.1" font-weight="700" fill="${{j === 2 ? '#202124' : '#FFFFFF'}}">z${{j + 1}}</text>`;
    h += `<text x="416" y="${{rowY[j] + 3.0}}" font-family="Poppins, Arial" font-size="8.0" font-weight="700" fill="#202124">${{cNames[j]}}</text>`;
    h += `<text x="561" y="${{rowY[j] + 3.0}}" text-anchor="end" font-family="Roboto Mono, monospace" font-size="8.4" font-weight="800" fill="${{zv >= 0 ? '#137333' : '#C5221F'}}">=${{fmtS(zv)}}${{isTgt ? '★' : ''}}</text>`;
  }}
  h += `<rect x="390" y="232" width="178" height="36" rx="8" fill="${{isBackprop ? '#FCE8E6' : '#FFFFFF'}}" stroke="${{isBackprop ? '#EA4335' : '#FDE293'}}" stroke-width="1.3"/>`;
  h += `<text x="479" y="247" text-anchor="middle" font-family="Poppins, Arial" font-size="8.0" font-weight="800" fill="${{isBackprop ? '#C5221F' : '#B06000'}}">${{isBackprop ? '↩ Update Head W & b!' : `Skor Tertinggi: z${{maxZIdx + 1}} = ${{fmtS(ph.z[maxZIdx])}}`}}</text>`;
  h += `<text x="479" y="260" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" fill="#5F6368">Head: ${{fmtNum(D.head_params)}} weights</text>`;
  h += `</g>`;

  // Arrow 3 -> 4 (Softmax, gap x=576..614 = 38px)
  const a34Col = st === 3 || st === 4 ? '#34A853' : '#9AA0A6';
  h += `<text x="595" y="140" text-anchor="middle" font-family="Poppins, Arial" font-size="6.8" font-weight="800" fill="${{a34Col}}">Softmax</text>`;
  h += `<line x1="579" y1="150" x2="606" y2="150" stroke="${{a34Col}}" stroke-width="2.4"/><polygon points="604,145.5 612,150 604,154.5" fill="${{a34Col}}"/>`;

  // COL 4: OUTPUT LAYER (SOFTMAX + ARGMAX) (x=614..818, w=204)
  h += `<g opacity="${{colOp(4)}}">`;
  h += `<rect x="614" y="28" width="204" height="250" rx="13" fill="#E6F4EA" stroke="${{colStroke(4, '#34A853')}}" stroke-width="${{colSw(4)}}"/>`;
  h += `<rect x="642" y="36" width="148" height="16" rx="8" fill="#FFFFFF" stroke="#A8DAB5" stroke-width="1"/><text x="716" y="47" text-anchor="middle" font-family="Poppins, Arial" font-size="7.4" font-weight="800" fill="#137333">LANGKAH 4 · OUTPUT (SOFTMAX)</text>`;
  h += `<text x="716" y="63" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.3" fill="#5F6368">e^z / Σe^z (100%) → Argmax</text>`;
  for (let j = 0; j < 5; j++) {{
    const pct = ph.probs[j];
    const isWin = j === ph.pred;
    const isTgt = j === fcnnPhotoIdx;
    const rowFill = isWin ? (isCorrect ? '#D4F0DC' : '#FCE8E6') : '#FFFFFF';
    const rowStr = isWin ? (isCorrect ? '#34A853' : '#EA4335') : (isTgt ? '#FBBC04' : '#DADCE0');
    const barW = Math.max(2, Math.round((pct / 100) * 58));
    h += `<rect x="621" y="${{rowY[j] - 12}}" width="190" height="24" rx="7" fill="${{rowFill}}" stroke="${{rowStr}}" stroke-width="${{isWin || isTgt ? '1.8' : '1'}}"/>`;
    h += `<circle cx="634" cy="${{rowY[j]}}" r="8.2" fill="${{FCNN_CLS_COLS[j]}}"/>`;
    h += `<text x="634" y="${{rowY[j] + 2.8}}" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.3" font-weight="700" fill="${{j === 2 ? '#202124' : '#FFFFFF'}}">y${{j + 1}}</text>`;
    h += `<text x="647" y="${{rowY[j] + 3.0}}" font-family="Poppins, Arial" font-size="8.1" font-weight="700" fill="#202124">${{cNames[j]}}${{isTgt ? ' ★' : ''}}</text>`;
    h += `<rect x="709" y="${{rowY[j] - 3.8}}" width="58" height="7.6" rx="3.8" fill="${{isWin ? '#FFFFFF' : '#F1F3F4'}}"/>`;
    h += `<rect x="709" y="${{rowY[j] - 3.8}}" width="${{barW}}" height="7.6" rx="3.8" fill="${{FCNN_CLS_COLS[j]}}"/>`;
    h += `<text x="805" y="${{rowY[j] + 3.0}}" text-anchor="end" font-family="Roboto Mono, monospace" font-size="8.0" font-weight="800" fill="${{isWin ? (isCorrect ? '#137333' : '#C5221F') : '#3C4043'}}">${{pct.toFixed(1)}}%</text>`;
  }}
  const vBg = !isCorrect ? '#FCE8E6' : (isConf ? '#137333' : '#FEF7E0');
  const vStr = !isCorrect ? '#EA4335' : (isConf ? '#137333' : '#FBBC04');
  const vTxtCol = !isCorrect ? '#C5221F' : (isConf ? '#FFFFFF' : '#B06000');
  const vLbl = !isCorrect
    ? `❌ Argmax: ${{cNames[ph.pred]}} (${{winPct.toFixed(1)}}%)`
    : (isConf ? `✅ YAKIN: ${{clsName.toUpperCase()}} (${{winPct.toFixed(1)}}%)` : `⚠ RAGU: ${{clsName}} (${{winPct.toFixed(1)}}%)`);
  h += `<rect x="621" y="232" width="190" height="36" rx="8" fill="${{vBg}}" stroke="${{vStr}}" stroke-width="1.6"/>`;
  h += `<text x="716" y="247" text-anchor="middle" font-family="Poppins, Arial" font-size="8.5" font-weight="800" fill="${{vTxtCol}}">${{vLbl}}</text>`;
  h += `<text x="716" y="260" text-anchor="middle" font-family="Roboto, Arial" font-size="7.1" font-weight="600" fill="${{isConf ? '#E6F4EA' : '#5F6368'}}">${{!isCorrect ? `Padahal asli: ${{clsName}} (${{ph.probs[fcnnPhotoIdx].toFixed(1)}}%)` : (isConf ? 'Lolos ambang yakin ≥ 60%!' : 'Benar, tapi masih di bawah 60%')}}</text>`;
  h += `</g>`;

  // Arrow 4 -> 5 (Loss)
  const a45Col = st === 4 || st === 5 ? '#EA4335' : '#9AA0A6';
  h += `<line x1="819" y1="150" x2="837" y2="150" stroke="${{a45Col}}" stroke-width="2.4"/><polygon points="835,145.5 843,150 835,154.5" fill="${{a45Col}}"/>`;

  // COL 5: LOSS -> BACKPROP + EPOCH CURVE (x=844..1046)
  const c5Fill = !isCorrect ? '#FCE8E6' : (isConf ? '#E6F4EA' : '#FEF7E0');
  const c5Base = !isCorrect ? '#EA4335' : (isConf ? '#34A853' : '#FBBC04');
  h += `<g opacity="${{colOp(5)}}">`;
  h += `<rect x="844" y="28" width="202" height="250" rx="13" fill="${{c5Fill}}" stroke="${{colStroke(5, isBackprop ? '#EA4335' : c5Base)}}" stroke-width="${{colSw(5)}}"/>`;
  h += `<rect x="872" y="36" width="146" height="16" rx="8" fill="#FFFFFF" stroke="${{isBackprop ? '#EA4335' : '#DADCE0'}}" stroke-width="1"/><text x="945" y="47" text-anchor="middle" font-family="Poppins, Arial" font-size="7.4" font-weight="800" fill="${{isBackprop ? '#C5221F' : '#202124'}}">LANGKAH 5 · LOSS &amp; LATIH</text>`;
  const errPct = Math.max(0, 100 - ph.probs[fcnnPhotoIdx]);
  h += `<rect x="854" y="56" width="182" height="54" rx="9" fill="#FFFFFF" stroke="${{c5Base}}" stroke-width="1.5"/>`;
  h += `<text x="863" y="70" font-family="Roboto, Arial" font-size="7.4" fill="#5F6368">P(${{clsName}}) / Error:</text>`;
  h += `<text x="1028" y="70" text-anchor="end" font-family="Roboto Mono, monospace" font-size="8.0" font-weight="800" fill="${{!isCorrect ? '#C5221F' : (isConf ? '#137333' : '#B06000')}}">${{ph.probs[fcnnPhotoIdx].toFixed(1)}}% / ${{errPct.toFixed(1)}}%</text>`;
  h += `<text x="863" y="86" font-family="Roboto, Arial" font-size="7.4" font-weight="700" fill="#202124">Loss ${{clsName}}:</text>`;
  h += `<text x="1028" y="86" text-anchor="end" font-family="Roboto Mono, monospace" font-size="8.6" font-weight="800" fill="${{!isCorrect ? '#C5221F' : (isConf ? '#137333' : '#B06000')}}">${{ph.loss.toFixed(2)}}</text>`;
  h += `<text x="863" y="102" font-family="Roboto, Arial" font-size="7.3" font-weight="700" fill="#1A73E8">Mean Loss (5 Foto):</text>`;
  h += `<text x="1028" y="102" text-anchor="end" font-family="Roboto Mono, monospace" font-size="8.6" font-weight="800" fill="#1A73E8">${{epObj.avg_loss.toFixed(2)}}</text>`;

  h += `<rect x="854" y="116" width="182" height="90" rx="9" fill="#FFFFFF" stroke="#DADCE0" stroke-width="1.2"/>`;
  h += `<text x="945" y="129" text-anchor="middle" font-family="Poppins, Arial" font-size="7.3" font-weight="700" fill="#202124">Kurva Mean Loss 5 Foto (T1 → T8)</text>`;
  const lx0 = 874, lx1 = 1022, ly0 = 138, ly1 = 188;
  const meanLosses = D.epochs.map((e) => e.avg_loss);
  const maxL = Math.max(1.8, Math.ceil(meanLosses[0] * 10) / 10 + 0.15);
  for (const frac of [0.25, 0.6, 0.95]) {{
    const gy = ly1 - frac * (ly1 - ly0);
    h += `<line x1="${{lx0}}" y1="${{gy.toFixed(1)}}" x2="${{lx1}}" y2="${{gy.toFixed(1)}}" stroke="#F1F3F4" stroke-width="1"/>`;
  }}
  let ptsAll = [], ptsCur = [];
  for (let e = 0; e < 8; e++) {{
    const px = lx0 + (e / 7) * (lx1 - lx0);
    const py = ly1 - (Math.min(maxL, meanLosses[e]) / maxL) * (ly1 - ly0);
    ptsAll.push(`${{px.toFixed(1)}},${{py.toFixed(1)}}`);
    if (e <= fcnnEpochIdx) ptsCur.push({{ x: px, y: py, v: meanLosses[e], e }});
  }}
  h += `<polyline points="${{ptsAll.join(' ')}}" fill="none" stroke="#E0E3E7" stroke-width="1.6" stroke-dasharray="3,2"/>`;
  if (ptsCur.length > 1) {{
    h += `<polyline points="${{ptsCur.map((pt) => `${{pt.x.toFixed(1)}},${{pt.y.toFixed(1)}}`).join(' ')}}" fill="none" stroke="#34A853" stroke-width="2.6" stroke-linecap="round"/>`;
  }}
  ptsCur.forEach((pt, idxP) => {{
    const isNow = idxP === ptsCur.length - 1;
    const dc = idxP === 0 ? '#EA4335' : (isNow && epObj.acc === 5 && epObj.avg_loss < 0.45 ? '#34A853' : '#4285F4');
    h += `<circle cx="${{pt.x.toFixed(1)}}" cy="${{pt.y.toFixed(1)}}" r="${{isNow ? '4.5' : '2.6'}}" fill="${{dc}}" stroke="#FFFFFF" stroke-width="1.2"/>`;
    if (isNow) {{
      const lxTxt = idxP === 0 ? pt.x + 2 : (idxP === 7 ? pt.x - 1 : pt.x + 6);
      const lyTxt = pt.y < ly0 + 13 ? pt.y + 12 : pt.y - 7;
      const anch = idxP === 7 ? 'end' : 'start';
      h += `<text x="${{lxTxt.toFixed(1)}}" y="${{lyTxt.toFixed(1)}}" text-anchor="${{anch}}" font-family="Roboto Mono, monospace" font-size="7.4" font-weight="800" fill="${{dc}}">${{pt.v.toFixed(2)}}</text>`;
    }}
  }});
  for (let e = 1; e <= 8; e++) {{
    const ex = lx0 + ((e - 1) / 7) * (lx1 - lx0);
    h += `<text x="${{ex.toFixed(1)}}" y="200" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="6.3" font-weight="${{e === epNum ? '800' : '500'}}" fill="${{e === epNum ? '#1A73E8' : '#70757A'}}">T${{e}}</text>`;
  }}

  const initials = ['A', 'E', 'C', 'O', 'S'];
  for (let c = 0; c < 5; c++) {{
    const bx = 854 + c * 37;
    const rC = epObj.photos[c];
    const pC = rC.probs[c];
    const isActiveCh = c === fcnnPhotoIdx;
    const cBg = !rC.ok ? '#FCE8E6' : (pC >= 60 ? '#E6F4EA' : '#FEF7E0');
    const cTxt = !rC.ok ? '#C5221F' : (pC >= 60 ? '#137333' : '#B06000');
    const cStr = isActiveCh ? '#1A73E8' : (!rC.ok ? '#F6AEA9' : (pC >= 60 ? '#A8DAB5' : '#FDE293'));
    const sym = !rC.ok ? '✕' : '✓';
    h += `<rect x="${{bx}}" y="212" width="33" height="20" rx="6" fill="${{cBg}}" stroke="${{cStr}}" stroke-width="${{isActiveCh ? '2.0' : '1.1'}}"/>`;
    h += `<text x="${{bx + 16.5}}" y="225" text-anchor="middle" font-family="Poppins, Arial" font-size="7.6" font-weight="800" fill="${{cTxt}}">${{initials[c]}} ${{sym}}</text>`;
  }}

  const fbFill = isBackprop ? '#EA4335' : (epNum === 8 && epObj.acc === 5 ? '#34A853' : '#1A73E8');
  const fbTxt = isBackprop
    ? `↩ Backprop (Ep ${{realStep}}) · Update!`
    : (isFullRunning
        ? `Tahap ${{epNum}}/8 · Foto ${{fcnnPhotoIdx + 1}}/5 (${{clsName}})`
        : (epNum === 8 ? `✅ Ep ${{realStep}} · 5/5 Contoh Tepat!` : `Tahap ${{epNum}}/8 (Ep ${{realStep}}) · ${{epObj.acc}}/5`));
  h += `<rect x="854" y="238" width="182" height="32" rx="8" fill="${{fbFill}}"/>`;
  h += `<text x="945" y="257.5" text-anchor="middle" font-family="Poppins, Arial" font-size="7.7" font-weight="800" fill="#FFFFFF">${{fbTxt}}</text>`;
  h += `</g>`;

  svg.innerHTML = h;

  const nEl = document.getElementById('fcnn-narr-txt');
  if (nEl) {{
    const fullPrefix = isFullRunning
      ? `<span style="background:#1A73E8; color:#FFF; font-family:var(--font-code); font-size:8.6px; font-weight:700; padding:1px 6px; border-radius:999px; margin-right:5px;">Full T${{epNum}}/8 · Foto ${{fcnnPhotoIdx + 1}}/5</span>`
      : '';
    if (fcnnFullDone) {{
      nEl.innerHTML = `<strong style="color:#137333;">✅ Simulasi Full CNN Selesai!</strong> Pada 5 foto contoh Frozen, CNN belajar dari <code>${{D.epochs[0].acc}}/5</code> &rarr; <strong>5/5 tepat</strong> (Mean Loss <code>${{D.epochs[0].avg_loss.toFixed(2)}} &rarr; ${{D.epochs[7].avg_loss.toFixed(2)}}</code>)!`;
    }} else if (st === 1) {{
      nEl.innerHTML = `${{fullPrefix}}<strong style="color:#1A73E8;">Tahap 1/5 (Input Foto):</strong> Foto <strong>${{clsName}}</strong> (<code>224&times;224&times;3</code>) masuk utuh 2D dengan label asli <code>y${{fcnnPhotoIdx + 1}} = 1</code>.`;
    }} else if (st === 2) {{
      nEl.innerHTML = `${{fullPrefix}}<strong style="color:#1A73E8;">Tahap 2/5 (Conv2D + MaxPool):</strong> 3 Conv Blocks Kernel <code>3&times;3</code> menyaring <strong>Feature Map</strong> (${{fmtNum(D.base_params)}} weights) hingga ukuran <code>28&times;28&times;128</code>.`;
    }} else if (st === 3) {{
      nEl.innerHTML = `${{fullPrefix}}<strong style="color:#B06000;">Tahap 3/5 (GAP &rarr; Dense):</strong> 128 Feature Maps diringkas ke <code>Dense(64)</code> (${{fmtNum(D.head_params)}} Head weights) menghasilkan 5 logits &mdash; skor <strong>${{clsName}}</strong> = <code>${{(ph.z[fcnnPhotoIdx] >= 0 ? '+' : '') + ph.z[fcnnPhotoIdx].toFixed(2)}}</code>.`;
    }} else if (st === 4) {{
      nEl.innerHTML = `${{fullPrefix}}<strong style="color:#137333;">Tahap 4/5 (Output Softmax):</strong> 5 skor diubah menjadi persentase (<code>100%</code>) &rarr; <strong>${{clsName}} ${{ph.probs[fcnnPhotoIdx].toFixed(1)}}%</strong> (Argmax: <strong>${{cNames[ph.pred]}} ${{winPct.toFixed(1)}}%</strong> ${{isCorrect ? '✅' : '❌'}}).`;
    }} else if (st === 5) {{
      nEl.innerHTML = `${{fullPrefix}}<strong style="color:#C5221F;">Tahap 5/5 (Loss &rarr; Backprop + GD):</strong> <strong>Loss = <code>${{ph.loss.toFixed(2)}}</code></strong> mengirim sinyal koreksi mundur (panah merah) ke <strong>Kernel Conv2D</strong> dan <strong>Head W, b</strong>!`;
    }} else {{
      nEl.innerHTML = `<strong style="color:#137333;">Siap Simulasi (Tahap ${{epNum}}/8 · Ep ${{realStep}}):</strong> Klik <strong style="color:#1A73E8;">▶ Full 8 Tahap</strong> untuk melihat CNN belajar 5 karakter, atau klik <strong>▶ 1 Foto</strong> / geser slider!`;
    }}
  }}
}}

function _fcnnCacheLayout() {{
  const wrap = document.getElementById('fcnn-stage-wrap');
  const canvas = document.getElementById('fcnn-motion-canvas');
  const svg = document.getElementById('fcnn-svg');
  if (!wrap || !canvas || !svg) return null;
  const W = wrap.clientWidth, H = wrap.clientHeight;
  if (W < 10 || H < 10) return null;
  const dpr = Math.min(3, (window.devicePixelRatio || 1) * Math.max(1, window.__STAGE_SCALE__ || 1));
  const cw = Math.round(W * dpr), ch = Math.round(H * dpr);
  if (canvas.width !== cw || canvas.height !== ch) {{ canvas.width = cw; canvas.height = ch; }}
  const hR = wrap.getBoundingClientRect();
  const sR = svg.getBoundingClientRect();
  const sx = W / (hR.width || 1), sy = H / (hR.height || 1);
  const fit = Math.min(sR.width / 1050, sR.height / 284);
  const offX = (sR.left - hR.left + (sR.width - 1050 * fit) / 2) * sx;
  const offY = (sR.top - hR.top + (sR.height - 284 * fit) / 2) * sy;
  const toPt = (vx, vy) => ({{ x: offX + vx * fit * sx, y: offY + vy * fit * sy }});
  fcnnCache = {{ canvas, ctx: canvas.getContext('2d'), W, H, dpr, toPt }};
  return fcnnCache;
}}
window.addEventListener('resize', () => {{ fcnnCache = null; }});

function _fcnnDrawOverlay() {{
  const L = fcnnCache || _fcnnCacheLayout();
  if (!L || fcnnStage === 0) {{ _fcnnClearCanvas(); return; }}
  const {{ ctx, W, H, dpr, toPt }} = L;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, W, H);
  const t = Math.max(0, Math.min(1, fcnnProg));
  const easeIO = (u) => (u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2);
  const e = easeIO(t);
  const rowY = [82, 112, 142, 172, 202];

  const drawOrb = (vx, vy, r, col) => {{
    const pt = toPt(vx, vy);
    ctx.save();
    ctx.beginPath(); ctx.arc(pt.x, pt.y, r + 4, 0, Math.PI * 2);
    ctx.fillStyle = _fcnnHexRgba(col, 0.28); ctx.fill();
    ctx.beginPath(); ctx.arc(pt.x, pt.y, r, 0, Math.PI * 2);
    ctx.fillStyle = col; ctx.fill();
    ctx.strokeStyle = '#FFFFFF'; ctx.lineWidth = 1.6; ctx.stroke();
    ctx.restore();
  }};

  if (fcnnStage === 1) {{
    const p0 = toPt(18, 74 + 86 * e), p1 = toPt(110, 74 + 86 * e + 8);
    ctx.save(); ctx.fillStyle = 'rgba(251, 188, 4, 0.45)';
    ctx.fillRect(p0.x, p0.y, p1.x - p0.x, Math.max(4, p1.y - p0.y)); ctx.restore();
    drawOrb(64 + 62 * e, 150, 5.2, '#4285F4');
  }} else if (fcnnStage === 2) {{
    [121, 172, 229].forEach((yy, idx) => {{
      drawOrb(168 + (338 - 168) * e, yy, idx === 2 ? 5.2 : 4.2, idx === 2 ? '#34A853' : '#4285F4');
    }});
  }} else if (fcnnStage === 3) {{
    rowY.forEach((ry, i) => {{
      drawOrb(354 + (403 - 354) * e, 150 + (ry - 150) * e, i === fcnnPhotoIdx ? 5.8 : 4.4, '#FBBC04');
    }});
  }} else if (fcnnStage === 4) {{
    rowY.forEach((ry, i) => {{
      drawOrb(579 + (634 - 579) * e, ry, i === fcnnPhotoIdx ? 5.8 : 4.2, '#34A853');
    }});
  }} else if (fcnnStage === 5) {{
    // Red Backprop orbs travel RIGHT -> LEFT to BOTH Head (479) and Kernel Conv2D (254)!
    const bx = 946 - (946 - 254) * e;
    const by = 10 - Math.sin(Math.PI * e) * 4;
    drawOrb(bx, by, 6.6, '#EA4335');
    const bxHead = 946 - (946 - 479) * e;
    drawOrb(bxHead, 11, 5.0, '#EA4335');
  }}
}}

function _tickFcnn(ts) {{
  if (!fcnnLastTs) fcnnLastTs = ts;
  const dt = Math.min(0.033, Math.max(0.001, (ts - fcnnLastTs) / 1000));
  fcnnLastTs = ts;
  let speed;
  if (fcnnMode === 'full') {{
    speed = (fcnnEpochIdx === 0 && fcnnPhotoIdx === 0) ? (fcnnStage === 5 ? 1.15 : 1.55) : (fcnnStage === 5 ? 6.2 : 11.5);
  }} else {{
    speed = fcnnStage === 5 ? 0.58 : 0.78;
  }}
  fcnnProg += dt * speed;
  if (fcnnProg >= 1.0) {{
    fcnnProg = 0;
    if (fcnnStage < 5) {{
      fcnnStage += 1;
      _fcnnRenderSvg();
    }} else if (fcnnMode === 'full') {{
      if (fcnnPhotoIdx < 4) {{
        fcnnPhotoIdx += 1; fcnnStage = 1; _fcnnRenderSvg();
      }} else if (fcnnEpochIdx < 7) {{
        fcnnPhotoIdx = 0; fcnnEpochIdx += 1; fcnnStage = 1; _fcnnRenderSvg();
      }} else {{
        fcnnFullDone = true; fcnnStage = 0; _stopFcnnAnim(); _fcnnRenderSvg(); _fcnnClearCanvas(); return;
      }}
    }} else {{
      fcnnPlayEpPos += 1;
      if (fcnnPlayEpPos >= fcnnPlayEpochs.length) {{
        fcnnEpochIdx = 7; fcnnStage = 0; _stopFcnnAnim(); _fcnnRenderSvg(); _fcnnClearCanvas(); return;
      }}
      fcnnEpochIdx = fcnnPlayEpochs[fcnnPlayEpPos]; fcnnStage = 1; _fcnnRenderSvg();
    }}
  }}
  _fcnnDrawOverlay();
  fcnnRaf = requestAnimationFrame(_tickFcnn);
}}

function playFcnnFull() {{
  if (fcnnMode === 'full' && fcnnRaf !== null) {{ _stopFcnnAnim(); _fcnnRenderSvg(); _fcnnClearCanvas(); return; }}
  _stopFcnnAnim(); fcnnFullDone = false; fcnnMode = 'full';
  fcnnEpochIdx = 0; fcnnPhotoIdx = 0; fcnnStage = 1; fcnnProg = 0; fcnnLastTs = 0;
  _fcnnSetBtns(); _fcnnRenderSvg(); fcnnCache = _fcnnCacheLayout(); _fcnnDrawOverlay();
  fcnnRaf = requestAnimationFrame(_tickFcnn);
}}
function playFcnnSim() {{
  if (fcnnMode === 'single' && fcnnRaf !== null) {{ _stopFcnnAnim(); _fcnnRenderSvg(); _fcnnClearCanvas(); return; }}
  _stopFcnnAnim(); fcnnFullDone = false; fcnnMode = 'single';
  fcnnPlayEpPos = 0; fcnnEpochIdx = fcnnPlayEpochs[0]; fcnnStage = 1; fcnnProg = 0; fcnnLastTs = 0;
  _fcnnSetBtns(); _fcnnRenderSvg(); fcnnCache = _fcnnCacheLayout(); _fcnnDrawOverlay();
  fcnnRaf = requestAnimationFrame(_tickFcnn);
}}
function stepFcnnStage() {{
  _stopFcnnAnim(); fcnnFullDone = false;
  if (fcnnStage === 0) fcnnStage = 1;
  else if (fcnnStage < 5) fcnnStage += 1;
  else {{ fcnnEpochIdx = (fcnnEpochIdx + 1) % 8; fcnnStage = 1; }}
  fcnnProg = 0.52; _fcnnRenderSvg(); fcnnCache = _fcnnCacheLayout(); _fcnnDrawOverlay();
}}
function jumpFcnnStage(st) {{
  _stopFcnnAnim(); fcnnFullDone = false;
  fcnnStage = fcnnStage === st ? 0 : st;
  fcnnProg = 0.52; _fcnnRenderSvg(); fcnnCache = _fcnnCacheLayout();
  if (fcnnStage > 0) _fcnnDrawOverlay(); else _fcnnClearCanvas();
}}
function selectFcnnChar(idx) {{
  _stopFcnnAnim(); fcnnFullDone = false; fcnnPhotoIdx = idx;
  _fcnnRenderSvg(); fcnnCache = _fcnnCacheLayout();
  if (fcnnStage > 0) _fcnnDrawOverlay(); else _fcnnClearCanvas();
}}
function onFcnnEpochSlide() {{
  _stopFcnnAnim(); fcnnFullDone = false;
  const sl = document.getElementById('fcnn-ep-slider');
  if (!sl) return;
  fcnnEpochIdx = Math.max(0, Math.min(7, (parseInt(sl.value, 10) || 1) - 1));
  _fcnnRenderSvg(); if (fcnnStage > 0) _fcnnDrawOverlay();
}}
function resetFcnnSim() {{
  _stopFcnnAnim(); fcnnFullDone = false; fcnnPhotoIdx = 0; fcnnEpochIdx = 0; fcnnStage = 0; fcnnProg = 0;
  _fcnnRenderSvg(); _fcnnClearCanvas();
}}
function setFcnnPdfState(mode) {{
  _stopFcnnAnim(); fcnnFullDone = false; fcnnPhotoIdx = 1; // Elsa
  if (mode === 'ep1_bp') {{ fcnnEpochIdx = 0; fcnnStage = 5; fcnnProg = 0.52; }}
  else {{ fcnnEpochIdx = 7; fcnnStage = 4; fcnnProg = 0.52; }}
  _fcnnRenderSvg(); _fcnnClearCanvas();
}}

// ============================================================================
// SIM #3 (S17): HIERARKI FEATURE MAP PRETRAINED CNN (4 DEPTHS x 5 CHARS)
// ============================================================================
const FM_KEYS = ['d1','d2','d3','d4'];
const FM_COLS = {{ d1: 'sync-blue', d2: 'sync-yellow', d3: 'sync-red', d4: 'sync-green' }};
const FM_LABELS = {{
  d1: 'Early Layer (Garis & Tepi)',
  d2: 'Middle Layer (Tekstur)',
  d3: 'Deep Layer (Bagian Figurin)',
  d4: 'Final Layer (Bentuk Utuh)',
}};
let fmChar = 'elsa', fmDepth = 'd1', fmTimer = null, fmActive = false;

const FM_INTERP = {{
  d1: (c, s) => `Early layer (<code>112&times;112</code>): tepi &amp; garis bentuk <strong>${{c}}</strong> masih sangat tajam dan jelas.`,
  d2: (c, s) => `Middle layer (<code>28&times;28</code>): tepi digabungkan menjadi pola permukaan &amp; lekukan figurin <strong>${{c}}</strong>.`,
  d3: (c, s) => `Deep layer (<code>14&times;14</code>): filter aktif menyala di area figurin <strong>${{c}}</strong>, latar belakang meredup.`,
  d4: (c, s) => `Final layer (<code>7&times;7</code>): ringkasan <em>Feature Map</em> paling matang — siap dikirim ke <em>Classifier Head</em>!`,
}};

function renderFmSim() {{
  const gridImg = document.getElementById('fm-grid-img');
  if (!gridImg) return;
  const info = P04.fmap.by_char[fmChar][fmDepth];
  const dMeta = P04.fmap.depths.find((x) => x.key === fmDepth);
  const niceChar = fmChar.charAt(0).toUpperCase() + fmChar.slice(1);
  document.getElementById('fm-src-img').src = `assets/P04/thumb_${{fmChar}}.jpg`;
  gridImg.src = info.img;
  document.getElementById('fm-badge').textContent = `${{niceChar}} · ${{FM_LABELS[fmDepth] || dMeta.layer}}`;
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
    pill: 'Tahap 3/4 · Freeze Base (base.trainable = False)',
    baseTxt: '🔒 BASE MODEL (FROZEN)',
    baseBg: '#E8F0FE', baseBd: '#4285F4',
    headTxt: 'BELUM ADA HEAD', headSub: 'ImageNet weights terkunci aman<br/>0 trainable params sementara', headBg: '#F8F9FA', headBd: '#DADCE0',
    outDim: '(7,7,1280) Frozen', badge: 'Base Frozen 🔒', badgeCol: '#1A73E8',
    tot: P04.pre.base_params, frz: P04.pre.base_params, trn: 0,
    code: 'base.trainable = False  # Freeze 2.257.984 ImageNet weights!',
    interpCls: 'callout',
    interp: '<strong>Base Model di-freeze:</strong> Semua <code>2.257.984</code> pretrained weights tidak ikut berubah saat training awal, mencegah kerusakan fitur di dataset kecil.',
    col: 'sync-blue',
  }},
  {{
    pill: 'Tahap 4/4 · Pasang New Head 5 Karakter Frozen ✓',
    baseTxt: '🔒 BASE MODEL (FROZEN)',
    baseBg: '#E8F0FE', baseBd: '#4285F4',
    headTxt: '✨ NEW CLASSIFIER HEAD (TRAINABLE)', headSub: 'GAP (1280) → Dropout(0.25)<br/>→ Dense(5, softmax)', headBg: '#E6F4EA', headBd: '#34A853',
    outDim: '(5,) Frozen ✓', badge: 'Siap Tahap 1 ✓', badgeCol: '#137333',
    tot: P04.pre.fe_total, frz: P04.pre.fe_frozen, trn: P04.pre.fe_trainable,
    code: 'x = base(x, training=False)\\nx = GlobalAveragePooling2D()(x)\\nout = Dense(5, activation="softmax")(Dropout(0.25)(x))',
    interpCls: 'callout green',
    interp: `<strong>Siap Tahap 1 (Feature Extraction):</strong> Hanya <code>${{fmtNum(P04.pre.fe_trainable)}}</code> Head weights (0,28%) yang belajar; <code>${{fmtNum(P04.pre.fe_frozen)}}</code> Base weights aman!`,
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
  fb.textContent = frzPct > 18 ? `🔒 Frozen (${{154-n}})` : '';
  ob.style.width = openPct + '%';
  ob.textContent = openPct > 16 ? `🔓 Unfreeze (${{n}})` : '';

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
    box.innerHTML = '<strong>Tahap 1 — Feature Extraction:</strong> Seluruh Base Model di-freeze, hanya <strong>6.405 params</strong> Classifier Head yang belajar. Aman &amp; wajib jadi tahap pertama!';
    if (codeBox) codeBox.textContent = `# Tahap 1: Feature Extraction (Seluruh 154 layer base di-freeze!)
base_model.trainable = False
x = base_model(inputs, training=False)
# Hanya melatih GAP -> Dropout(0.25) -> Dense(5): 6.405 param
model.compile(optimizer=tf.keras.optimizers.Adam(1e-3), ...)`;
    activeCard = 'sc-ft-fe'; col = 'sync-blue';
  }} else if (n <= 50) {{
    lrEl.textContent = '2e-5';
    box.className = 'callout green';
    box.innerHTML = `<strong>Tahap 2 — Fine-Tuning Ideal (${{n}} Top Layers):</strong> Menyesuaikan fitur abstrak dengan <strong>LR kecil (2e-5)</strong> sambil menjaga BatchNorm tetap frozen!`;
    if (codeBox) codeBox.textContent = `# Tahap 2: Unfreeze ${{n}} top layers, tetapi tetap freeze BatchNormalization!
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
    box.innerHTML = `<strong>Peringatan (${{n}} layers unfreezed = ${{fmtNum(row.trainable_params)}} params):</strong> Terlalu banyak weights dilatih untuk dataset kecil — risiko overfitting tinggi!`;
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
    call.innerHTML = `<strong>Skala Salah [0, +1]:</strong> Lupa menggeser ke negatif membuat aktivasi <em>weights</em> ImageNet bergeser &rarr; Val Acc turun ke <strong>${{rec.val_acc}}%</strong>!`;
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

// ============================================================================
// DEMO ATRIBUT CNN (S11): STRIDE, PADDING & RELU LIVE PLAYGROUND
// ============================================================================
let attrPad = 'same', attrStride = 1, attrRelu = true;
function setAttrDemo(opts) {{
  if (opts.pad) attrPad = opts.pad;
  if (opts.stride) attrStride = opts.stride;
  renderAttrDemo();
}}
function toggleAttrRelu() {{
  attrRelu = !attrRelu;
  renderAttrDemo();
}}
function renderAttrDemo() {{
  const svg = document.getElementById('attr-svg');
  if (!svg) return;
  const pSame = document.getElementById('attr-pad-same');
  const pValid = document.getElementById('attr-pad-valid');
  const s1 = document.getElementById('attr-st-1');
  const s2 = document.getElementById('attr-st-2');
  const rb = document.getElementById('attr-relu-btn');
  if (pSame) pSame.className = attrPad === 'same' ? 'btn-ui' : 'btn-ui outline';
  if (pValid) pValid.className = attrPad === 'valid' ? 'btn-ui' : 'btn-ui outline';
  if (s1) s1.className = attrStride === 1 ? 'btn-ui' : 'btn-ui outline';
  if (s2) s2.className = attrStride === 2 ? 'btn-ui' : 'btn-ui outline';
  if (rb) {{
    rb.className = attrRelu ? 'btn-ui green' : 'btn-ui red';
    rb.textContent = attrRelu ? 'ReLU: ON' : 'ReLU: OFF';
  }}
  const N = 6, K = 3, P = attrPad === 'same' ? 1 : 0, S = attrStride;
  const effN = N + 2 * P;
  const outN = Math.floor((N + 2 * P - K) / S) + 1;
  const elsaOut = Math.floor((224 + 2 * P - K) / S) + 1;

  let h = '';
  const cell = 11.5, gx0 = 16, gy0 = 20;
  h += `<text x="${{gx0 + (effN * cell) / 2}}" y="12" text-anchor="middle" font-family="Poppins, Arial" font-size="8.6" font-weight="700" fill="#202124">Input 6×6${{P ? ' (+Pad 0)' : ' (Valid)'}}</text>`;
  for (let r = 0; r < effN; r++) {{
    for (let c = 0; c < effN; c++) {{
      const isPad = P === 1 && (r === 0 || c === 0 || r === effN - 1 || c === effN - 1);
      const x = gx0 + c * cell, y = gy0 + r * cell;
      h += `<rect x="${{x}}" y="${{y}}" width="${{cell - 1}}" height="${{cell - 1}}" rx="2" fill="${{isPad ? '#F1F3F4' : '#E8F0FE'}}" stroke="${{isPad ? '#BDBDBD' : '#90CAF9'}}" stroke-width="0.8"/>`;
      if (isPad) {{
        h += `<text x="${{x + (cell - 1) / 2}}" y="${{y + 7.8}}" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="6.4" fill="#70757A">0</text>`;
      }}
    }}
  }}
  // Highlight 3x3 Kernel position 0 (blue) & position 1 shifted by S (amber)
  h += `<rect x="${{gx0}}" y="${{gy0}}" width="${{3 * cell - 1}}" height="${{3 * cell - 1}}" rx="3" fill="rgba(26,115,232,0.16)" stroke="#1A73E8" stroke-width="1.8"/>`;
  h += `<rect x="${{gx0 + S * cell}}" y="${{gy0}}" width="${{3 * cell - 1}}" height="${{3 * cell - 1}}" rx="3" fill="none" stroke="#FBBC04" stroke-width="1.5" stroke-dasharray="3,2"/>`;

  // Middle stride arrow
  const ax0 = gx0 + effN * cell + 8, ax1 = 172;
  h += `<line x1="${{ax0}}" y1="62" x2="${{ax1 - 6}}" y2="62" stroke="#1A73E8" stroke-width="2.2"/><polygon points="${{ax1 - 7}},58.5 ${{ax1}},62 ${{ax1 - 7}},65.5" fill="#1A73E8"/>`;
  h += `<text x="${{(ax0 + ax1) / 2}}" y="53" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.0" font-weight="800" fill="#B06000">S=${{S}}</text>`;

  // Output grid
  const outCell = 12.5, ox0 = 180, oy0 = 26;
  h += `<text x="${{ox0 + (outN * outCell) / 2}}" y="12" text-anchor="middle" font-family="Poppins, Arial" font-size="8.6" font-weight="700" fill="#137333">Out ${{outN}}×${{outN}}</text>`;
  for (let r = 0; r < outN; r++) {{
    for (let c = 0; c < outN; c++) {{
      const is0 = r === 0 && c === 0;
      const is1 = r === 0 && c === 1;
      h += `<rect x="${{ox0 + c * outCell}}" y="${{oy0 + r * outCell}}" width="${{outCell - 1.2}}" height="${{outCell - 1.2}}" rx="2.5" fill="${{is0 ? '#1A73E8' : (is1 ? '#FBBC04' : '#E6F4EA')}}" stroke="#34A853" stroke-width="0.9"/>`;
    }}
  }}

  // Right: mini ReLU filter row
  const rx0 = 268;
  h += `<rect x="${{rx0}}" y="4" width="108" height="122" rx="9" fill="#F8F9FA" stroke="#E0E3E7" stroke-width="1"/>`;
  h += `<text x="${{rx0 + 54}}" y="18" text-anchor="middle" font-family="Poppins, Arial" font-size="8.2" font-weight="800" fill="${{attrRelu ? '#137333' : '#C5221F'}}">${{attrRelu ? 'ReLU ON: Negatif → 0' : 'ReLU OFF (Mentah)'}}</text>`;
  const rawVals = [-1.8, 2.4, -0.5, 0.9];
  rawVals.forEach((v, i) => {{
    const yy = 28 + i * 24;
    const after = attrRelu ? Math.max(0, v) : v;
    const isZeroed = attrRelu && v < 0;
    h += `<rect x="${{rx0 + 8}}" y="${{yy}}" width="38" height="18" rx="4" fill="${{v < 0 ? '#E8F0FE' : '#FCE8E6'}}" stroke="#DADCE0" stroke-width="0.8"/>`;
    h += `<text x="${{rx0 + 27}}" y="${{yy + 12}}" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="700" fill="${{v < 0 ? '#1A73E8' : '#C5221F'}}">${{v > 0 ? '+' : ''}}${{v.toFixed(1)}}</text>`;
    h += `<text x="${{rx0 + 54}}" y="${{yy + 12}}" text-anchor="middle" font-size="9" font-weight="700" fill="#5F6368">&rarr;</text>`;
    h += `<rect x="${{rx0 + 62}}" y="${{yy}}" width="38" height="18" rx="4" fill="${{isZeroed ? '#F1F3F4' : (after < 0 ? '#E8F0FE' : '#E6F4EA')}}" stroke="${{isZeroed ? '#9AA0A6' : (after < 0 ? '#1A73E8' : '#34A853')}}" stroke-width="1"/>`;
    h += `<text x="${{rx0 + 81}}" y="${{yy + 12}}" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="8.2" font-weight="800" fill="${{isZeroed ? '#5F6368' : (after < 0 ? '#1A73E8' : '#137333')}}">${{after > 0 ? '+' : ''}}${{after.toFixed(1)}}</text>`;
  }});
  svg.innerHTML = h;

  const info = document.getElementById('attr-info');
  if (info) {{
    info.textContent = `Grid 6×6 → ${{outN}}×${{outN}} | Elsa 224×224 → ${{elsaOut}}×${{elsaOut}} (${{attrPad}}, S=${{S}}) | ReLU ${{attrRelu ? 'ON' : 'OFF'}}`;
    info.style.color = attrStride === 2 ? '#B06000' : '#1A73E8';
    info.style.background = attrStride === 2 ? '#FEF7E0' : '#E8F0FE';
  }}
}}

// ============================================================================
// DEMO POOLING 2x2 (S12): MAX POOLING vs MIN POOLING vs AVERAGE POOLING
// ============================================================================
const POOL_MAT = [
  [0.1, 0.9, 0.3, 0.0],
  [0.2, 0.4, 0.7, 0.1],
  [0.2, 0.8, 0.0, 0.5],
  [0.1, 0.3, 0.2, 1.2],
];
const POOL_WINS = [
  {{ r0: 0, c0: 0, bg: '#E8F0FE', bd: '#4285F4', fg: '#1A73E8' }},
  {{ r0: 0, c0: 2, bg: '#FCE8E6', bd: '#EA4335', fg: '#C5221F' }},
  {{ r0: 2, c0: 0, bg: '#FEF7E0', bd: '#FBBC04', fg: '#B06000' }},
  {{ r0: 2, c0: 2, bg: '#E6F4EA', bd: '#34A853', fg: '#137333' }},
];
let poolMode = 'max', poolWin = 0, poolTimer = null;

function _poolCalc(vals, mode) {{
  if (mode === 'max') return Math.max(...vals);
  if (mode === 'min') return Math.min(...vals);
  return vals.reduce((a, b) => a + b, 0) / vals.length;
}}

function setPoolMode(m) {{
  poolMode = m;
  renderPoolDemo();
}}
function stepPoolWin() {{
  poolWin = (poolWin + 1) % 4;
  renderPoolDemo();
}}
function togglePoolPlay() {{
  const btn = document.getElementById('pool-play-btn');
  if (poolTimer) {{
    clearInterval(poolTimer); poolTimer = null;
    if (btn) btn.innerHTML = '&#9654; Play';
    return;
  }}
  if (btn) btn.innerHTML = '&#9208; Pause';
  poolTimer = setInterval(() => {{
    poolWin = (poolWin + 1) % 4;
    if (poolWin === 0) {{
      poolMode = poolMode === 'max' ? 'min' : (poolMode === 'min' ? 'avg' : 'max');
    }}
    renderPoolDemo();
  }}, 1100);
}}

function renderPoolDemo() {{
  const svg = document.getElementById('pool-svg');
  if (!svg) return;
  ['max', 'min', 'avg'].forEach((m) => {{
    const b = document.getElementById('pool-btn-' + m);
    if (!b) return;
    if (m === poolMode) {{
      b.className = m === 'min' ? 'btn-ui red' : (m === 'avg' ? 'btn-ui green' : 'btn-ui');
    }} else {{
      b.className = 'btn-ui outline';
    }}
  }});

  const modeLbl = poolMode === 'max' ? 'Max Pooling' : (poolMode === 'min' ? 'Min Pooling' : 'Avg Pooling');
  const modeCol = poolMode === 'max' ? '#1A73E8' : (poolMode === 'min' ? '#C5221F' : '#137333');
  const modeFn = poolMode === 'max' ? 'max' : (poolMode === 'min' ? 'min' : 'mean');

  let h = '';
  h += `<text x="112" y="13" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="#202124">Feature Map 4×4</text>`;
  const outs = [];
  const winDetails = [];
  POOL_WINS.forEach((w, wi) => {{
    const vals = [
      POOL_MAT[w.r0][w.c0], POOL_MAT[w.r0][w.c0 + 1],
      POOL_MAT[w.r0 + 1][w.c0], POOL_MAT[w.r0 + 1][w.c0 + 1],
    ];
    const res = _poolCalc(vals, poolMode);
    outs.push(res);
    winDetails.push({{ vals, res }});
    const isAct = wi === poolWin;
    const bx = 24 + (wi % 2) * 92;
    const by = 20 + Math.floor(wi / 2) * 70;
    h += `<rect x="${{bx}}" y="${{by}}" width="88" height="66" rx="7" fill="${{w.bg}}" stroke="${{isAct ? modeCol : w.bd}}" stroke-width="${{isAct ? '3.0' : '1.4'}}" opacity="${{isAct ? '1' : '0.82'}}"/>`;
    vals.forEach((v, vi) => {{
      const vx = bx + 23 + (vi % 2) * 42;
      const vy = by + 24 + Math.floor(vi / 2) * 28;
      const isWinner = (poolMode === 'max' && v === res) || (poolMode === 'min' && v === res);
      h += `<text x="${{vx}}" y="${{vy}}" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="${{isWinner ? '12.5' : '11.2'}}" font-weight="${{isWinner ? '800' : '500'}}" fill="${{isWinner ? w.fg : '#5F6368'}}">${{v.toFixed(1)}}</text>`;
    }});
  }});

  // Center arrow & formula
  const curD = winDetails[poolWin];
  h += `<path d="M214 88 L322 88" stroke="${{modeCol}}" stroke-width="2.8" stroke-linecap="round"/>`;
  h += `<polygon points="330,88 317,81 317,95" fill="${{modeCol}}"/>`;
  h += `<text x="268" y="69" text-anchor="middle" font-family="Poppins, Arial" font-size="10" font-weight="800" fill="${{modeCol}}">${{modeLbl}} 2×2</text>`;
  h += `<rect x="214" y="99" width="112" height="32" rx="6" fill="#F8F9FA" stroke="${{modeCol}}" stroke-width="1"/>`;
  h += `<text x="270" y="112" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.7" fill="#3C4043">${{modeFn}}(${{curD.vals.map(x => x.toFixed(1)).join(',')}})</text>`;
  h += `<text x="270" y="125" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="9.5" font-weight="800" fill="${{modeCol}}">= ${{poolMode === 'avg' ? curD.res.toFixed(2) : curD.res.toFixed(1)}}</text>`;

  // Output 2x2
  h += `<text x="430" y="16" text-anchor="middle" font-family="Poppins, Arial" font-size="10.5" font-weight="700" fill="${{modeCol}}">Output 2×2 (Hemat 75%)</text>`;
  POOL_WINS.forEach((w, wi) => {{
    const ox = 352 + (wi % 2) * 80;
    const oy = 26 + Math.floor(wi / 2) * 64;
    const isAct = wi === poolWin;
    h += `<rect x="${{ox}}" y="${{oy}}" width="74" height="58" rx="8" fill="${{w.bg}}" stroke="${{isAct ? modeCol : w.bd}}" stroke-width="${{isAct ? '3.0' : '1.6'}}"/>`;
    h += `<text x="${{ox + 37}}" y="${{oy + 35}}" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="15.5" font-weight="800" fill="${{w.fg}}">${{poolMode === 'avg' ? outs[wi].toFixed(2) : outs[wi].toFixed(1)}}</text>`;
  }});
  svg.innerHTML = h;

  // Live Pooling Canvas on Elsa 26x26 -> 13x13
  const cvIn = document.getElementById('pool-in-cv');
  const cvOut = document.getElementById('pool-out-cv');
  if (cvIn && cvOut) {{
    const {{ out, mx }} = _convComputeMap('sobel_v');
    const cIn = cvIn.getContext('2d');
    const cellIn = cvIn.width / CONV_OUT;
    for (let r = 0; r < CONV_OUT; r++) {{
      for (let c = 0; c < CONV_OUT; c++) {{
        const t = out[r][c].relu / mx;
        const rr = Math.round(32 + t * (251 - 32)), gg = Math.round(45 + t * (210 - 45)), bb = Math.round(115 + (1 - t) * 70);
        cIn.fillStyle = `rgb(${{rr}},${{gg}},${{bb}})`;
        cIn.fillRect(c * cellIn, r * cellIn, cellIn + 0.4, cellIn + 0.4);
      }}
    }}
    const pDim = Math.floor(CONV_OUT / 2); // 13
    const cOut = cvOut.getContext('2d');
    const cellOut = cvOut.width / pDim;
    for (let r = 0; r < pDim; r++) {{
      for (let c = 0; c < pDim; c++) {{
        const block = [
          out[r*2][c*2].relu, out[r*2][c*2+1].relu,
          out[r*2+1][c*2].relu, out[r*2+1][c*2+1].relu,
        ];
        const v = _poolCalc(block, poolMode);
        const t = Math.min(1, v / mx);
        const rr = Math.round(32 + t * (251 - 32)), gg = Math.round(45 + t * (210 - 45)), bb = Math.round(115 + (1 - t) * 70);
        cOut.fillStyle = `rgb(${{rr}},${{gg}},${{bb}})`;
        cOut.fillRect(c * cellOut, r * cellOut, cellOut + 0.4, cellOut + 0.4);
      }}
    }}
  }}
  const lbl = document.getElementById('pool-out-lbl');
  if (lbl) {{
    lbl.textContent = (poolMode === 'max' ? 'MaxPool' : (poolMode === 'min' ? 'MinPool' : 'AvgPool')) + ' (13×13)';
    lbl.style.color = modeCol;
  }}
  const info = document.getElementById('pool-elsa-info');
  if (info) {{
    if (poolMode === 'max') info.innerHTML = '<strong style="color:#1A73E8;">Max Pooling (Default CNN):</strong> Menjaga garis tepi terang gaun Elsa tetap tajam meski resolusi turun 75%!';
    else if (poolMode === 'min') info.innerHTML = '<strong style="color:#C5221F;">Min Pooling:</strong> Mengambil angka terkecil di tiap 2×2 — garis terang gaun menyusut karena tertekan nilai gelap di sebelahnya!';
    else info.innerHTML = '<strong style="color:#137333;">Average Pooling:</strong> Merata-ratakan 4 piksel tetangga — tampilan lebih halus, kontras tepi tajam sedikit melemah.';
  }}
}}

// ============================================================================
// EMBEDDED SLIDE VIDEO SWITCHER (LOCAL .WEBM ANIMATION / YOUTUBE MANIM / TIKTOK)
// ============================================================================
function setSlideVideo(prefix, mode, webmSrc, ytId, tkId, extUrl) {{
  const box = document.getElementById(prefix + '-vid-box');
  if (!box) return;
  ['local', 'yt', 'tk'].forEach((m) => {{
    const btn = document.getElementById(prefix + '-btn-' + m);
    if (btn) btn.className = (m === mode) ? 'btn-ui' : 'btn-ui outline';
  }});
  if (mode === 'local') {{
    box.innerHTML = `<video src="${{webmSrc}}" controls autoplay loop muted playsinline style="width:100%; height:100%; object-fit:contain; display:block;"></video>`;
    return;
  }}
  const isHttp = window.location.protocol.startsWith('http');
  if (!isHttp) {{
    const label = mode === 'yt' ? 'Manim Visual YouTube' : 'TikTok Intro CNN';
    box.innerHTML = `<div style="padding:16px; text-align:center; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:9px; height:100%; color:#202124;">
      <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#1A73E8;">${{label}} siap diputar online!</div>
      <div style="font-size:11px; color:#5F6368; line-height:1.4; max-width:340px;">Chrome memblokir embed iframe saat file dibuka lewat <code style="background:#E8F0FE; color:#1A73E8; padding:1px 5px; border-radius:4px;">file:///</code>. Gunakan <strong>Animasi Elsa</strong> untuk pemutaran offline di slide, atau klik tombol di bawah untuk membuka video:</div>
      <div style="display:flex; gap:6px; flex-wrap:wrap; justify-content:center;">
        <a href="${{extUrl}}" target="_blank" rel="noopener" class="btn-ui" style="text-decoration:none; padding:5px 12px; font-size:10.8px;">&#9654; Buka ${{label}} &#8599;</a>
        <button type="button" class="btn-ui outline" onclick="setSlideVideo('${{prefix}}','local','${{webmSrc}}','${{ytId}}','${{tkId}}','${{extUrl}}')" style="padding:5px 10px; font-size:10.8px;">Kembali ke Animasi Lokal</button>
      </div>
    </div>`;
    return;
  }}
  if (mode === 'yt') {{
    box.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${{ytId}}?rel=0&autoplay=1" title="Animasi Visual CNN" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="width:100%; height:100%; border:0;"></iframe>`;
  }} else if (mode === 'tk') {{
    box.innerHTML = `<iframe src="https://www.tiktok.com/embed/v2/${{tkId}}" title="TikTok Intro CNN" allowfullscreen style="width:100%; height:100%; border:0;"></iframe>`;
  }}
}}

let s11IsVideo = false;
function setS11View(mode) {{
  s11IsVideo = (mode === 'video');
  const dWrap = document.getElementById('s11-demo-wrap');
  const vWrap = document.getElementById('s11-vid-wrap');
  const vBtn = document.getElementById('s11-view-btn');
  if (dWrap) dWrap.style.display = s11IsVideo ? 'none' : 'flex';
  if (vWrap) vWrap.style.display = s11IsVideo ? 'flex' : 'none';
  if (vBtn) {{
    vBtn.className = s11IsVideo ? 'btn-ui' : 'btn-ui outline';
    vBtn.innerHTML = s11IsVideo ? 'Live Demo' : '&#9654; Video';
  }}
}}
function toggleS11Video() {{ setS11View(s11IsVideo ? 'demo' : 'video'); }}

let s12IsVideo = false;
function setS12View(mode) {{
  s12IsVideo = (mode === 'video');
  const dWrap = document.getElementById('s12-demo-wrap');
  const vWrap = document.getElementById('s12-vid-wrap');
  const vBtn = document.getElementById('s12-view-btn');
  if (dWrap) dWrap.style.display = s12IsVideo ? 'none' : 'flex';
  if (vWrap) vWrap.style.display = s12IsVideo ? 'flex' : 'none';
  if (vBtn) {{
    vBtn.className = s12IsVideo ? 'btn-ui' : 'btn-ui outline';
    vBtn.innerHTML = s12IsVideo ? 'Live Demo' : '&#9654; Video';
  }}
}}
function toggleS12Video() {{ setS12View(s12IsVideo ? 'demo' : 'video'); }}

// Initial render on load
(function initP04Sims() {{
  renderConvSim(false, null, true);
  renderAttrDemo();
  renderPoolDemo();
  renderSP();
  _fcnnRenderSvg();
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

// Expander 1b: Demo Atribut CNN (Padding Same S=1 vs Padding Valid S=2)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-attr-slide');
  if (!slide) return;
  setS11View('demo');
  const clones = [
    {{ pad: 'same', stride: 1, relu: true, tag: 'same-s1' }},
    {{ pad: 'valid', stride: 2, relu: true, tag: 'valid-s2' }},
  ].map((cfg) => {{
    attrPad = cfg.pad; attrStride = cfg.stride; attrRelu = cfg.relu; renderAttrDemo();
    return cloneSlideWithCanvases(slide, 'attr-' + cfg.tag);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 1d: Demo Pooling 2x2 (Max vs Min vs Average Pooling on Elsa)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-pool-slide');
  if (!slide) return;
  setS12View('demo');
  const clones = ['max', 'min', 'avg'].map((m) => {{
    poolMode = m; poolWin = 0; renderPoolDemo();
    return cloneSlideWithCanvases(slide, 'pool-' + m);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 1c: Sim #2 Full CNN End-to-End (Tahap 1 Backprop vs Tahap 8 Selesai 5/5)
window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
  const slide = document.getElementById('sim-cnn-slide');
  if (!slide) return;
  const clones = ['ep1_bp', 'ep8'].map((m) => {{
    setFcnnPdfState(m);
    return cloneSlideWithCanvases(slide, 'fcnn-' + m);
  }});
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
}});

// Expander 2: Sim #3 Feature Map Depths (Lapisan Awal vs Lapisan Ujung)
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

// Expander 3: Sim #5 Rakit Base Beku + Head Baru (Tahap 1 vs Tahap 4)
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

// Expander 4: Sim #7 Preprocess Trap ([-1,+1] Benar vs [0,255] Fatal)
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
"""
