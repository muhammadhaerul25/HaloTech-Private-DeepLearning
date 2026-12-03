"""Interactive JavaScript for 6 high-impact simulators + slide micro-interactions + PDF/PPTX expanders."""

from __future__ import annotations


def build_sim_js() -> str:
    return r"""
function _syncCards(ids, activeId, colorCls) {
  ids.forEach((id) => {
    const el = document.getElementById(id);
    if (!el) return;
    el.classList.remove('sync-on', 'sync-dim', 'sync-blue', 'sync-yellow', 'sync-green', 'sync-red');
    if (!activeId) return; // Resting state: all left cards 100% bright
    if (id === activeId) el.classList.add('sync-on', colorCls || 'sync-blue');
    else el.classList.add('sync-dim');
  });
}

function _copyString(txt, btn) {
  const done = () => {
    if (!btn) return;
    const prev = btn.innerHTML;
    btn.innerHTML = '&#10003; Copied!';
    setTimeout(() => { btn.innerHTML = prev; }, 1600);
  };
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(txt).then(done).catch(() => { done(); });
  } else {
    const ta = document.createElement('textarea');
    ta.value = txt;
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta);
    done();
  }
}

function copyTextById(id, btn) {
  const el = document.getElementById(id);
  if (!el) return;
  _copyString(el.innerText || el.textContent || '', btn);
}

// ============================================================================
// SIM #1 (S07): LIVE TOGGLE HTML / CSS / JS
// ============================================================================
let webMode = 'js';
let webDark = false;
let webCopied = false;

function togglePreviewDark() {
  if (webMode !== 'js') return;
  webDark = !webDark;
  renderWebMode(true);
}

function triggerPreviewCopy() {
  if (webMode !== 'js') return;
  webCopied = true;
  renderWebMode(true);
  setTimeout(() => { webCopied = false; renderWebMode(false); }, 1800);
}

function setWebMode(mode) {
  webMode = mode;
  if (mode !== 'js') { webDark = false; webCopied = false; }
  renderWebMode(true);
}

function renderWebMode(highlight) {
  const pv = document.getElementById('wb-preview');
  const pill = document.getElementById('wb-pill');
  const note = document.getElementById('wb-note');
  if (!pv || !pill || !note) return;

  const btnMap = { html: 'wb-btn-html', css: 'wb-btn-css', js: 'wb-btn-js' };
  Object.entries(btnMap).forEach(([k, id]) => {
    const b = document.getElementById(id);
    if (!b) return;
    b.className = 'btn-ui ' + (k === webMode ? (k === 'js' ? 'green' : '') : 'outline');
  });

  if (webMode === 'html') {
    pv.style.background = '#FFFFFF';
    pv.style.borderColor = '#DADCE0';
    pv.style.color = '#000000';
    pv.innerHTML = `
      <div style="font-family:'Times New Roman', serif; color:#000; text-align:left; line-height:1.45;">
        <h3 style="margin:0 0 6px 0; font-size:20px; font-weight:700; font-family:'Times New Roman', serif;">Nadia Putri</h3>
        <p style="margin:0 0 8px 0; font-size:13.5px;">Data Analyst &amp; Workflow Automation Specialist. Membangun BI dashboard &amp; integrasi data lintas platform.</p>
        <ul style="margin:0 0 10px 18px; padding:0; font-size:13px;">
          <li>Project 1: E-Commerce BI &amp; Revenue Dashboard</li>
          <li>Project 2: Automated OCR &amp; Data Pipeline</li>
        </ul>
        <button type="button" style="font-family:sans-serif; font-size:12px; padding:2px 8px; margin-right:6px;">Dark Mode</button>
        <button type="button" style="font-family:sans-serif; font-size:12px; padding:2px 8px;">Salin Email</button>
        <div style="margin-top:8px; font-size:11.5px; color:#555;">(Klik tombol di atas — belum terjadi apa-apa karena belum ada JavaScript!)</div>
      </div>`;
    pill.className = 'pill blue';
    pill.textContent = 'Active: HTML Only';
    note.className = 'callout';
    note.innerHTML = '<strong>HTML Only:</strong> Semua text, list, dan button sudah ada di halaman, tapi tampilannya masih raw hitam-putih tanpa styling.';
    _syncCards(['sc-w-html','sc-w-css','sc-w-js'], highlight ? 'sc-w-html' : null, 'sync-blue');
  } else if (webMode === 'css') {
    pv.style.background = '#F8FAFF';
    pv.style.borderColor = '#C6DAFC';
    pv.style.color = '#202124';
    pv.innerHTML = `
      <div style="background:#FFFFFF; border:1.5px solid #D2E3FC; border-radius:14px; padding:16px 18px; box-shadow:0 6px 18px rgba(26,115,232,0.08); display:flex; flex-direction:column; gap:10px;">
        <div style="display:flex; align-items:center; gap:12px;">
          <div style="width:46px; height:46px; border-radius:50%; background:linear-gradient(135deg,#4285F4,#34A853); color:#FFF; font-family:var(--font-title); font-weight:700; display:grid; place-items:center; flex-shrink:0;">NP</div>
          <div>
            <div style="font-family:var(--font-title); font-size:16px; font-weight:700; color:#202124;">Nadia Putri</div>
            <div style="font-size:12px; color:#1A73E8; font-weight:600;">Data Analyst &amp; Workflow Automation Specialist</div>
          </div>
        </div>
        <div style="font-size:12.2px; color:#3C4043; line-height:1.48;">Mengolah data SQL, Python, &amp; REST API menjadi dashboard KPI yang actionable.</div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
          <div style="background:#E8F0FE; border-radius:8px; padding:8px 10px; font-size:11px; color:#174EA6;"><strong>Project 1</strong><br/>BI &amp; Revenue Dashboard</div>
          <div style="background:#E6F4EA; border-radius:8px; padding:8px 10px; font-size:11px; color:#137333;"><strong>Project 2</strong><br/>Automated OCR Pipeline</div>
        </div>
        <div style="display:flex; gap:8px; align-items:center;">
          <button type="button" style="background:#E8EAED; color:#5F6368; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:not-allowed;">&#9790; Dark Mode (Off)</button>
          <button type="button" style="background:#1A73E8; color:#FFF; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:not-allowed;">Salin Email (Static)</button>
        </div>
      </div>`;
    pill.className = 'pill red';
    pill.textContent = 'Active: HTML + CSS';
    note.className = 'callout red';
    note.innerHTML = '<strong>HTML + CSS:</strong> Langsung berubah jadi modern card dengan font rapi, spacing lega, dan warna clean — tapi button-nya belum bisa diklik!';
    _syncCards(['sc-w-html','sc-w-css','sc-w-js'], highlight ? 'sc-w-css' : null, 'sync-red');
  } else {
    const bgOuter = webDark ? '#202124' : '#F8FAFF';
    const bgCard = webDark ? '#2D2E31' : '#FFFFFF';
    const bdCard = webDark ? '#5F6368' : '#A8DAB5';
    const txtMain = webDark ? '#FFFFFF' : '#202124';
    const txtSub = webDark ? '#E8EAED' : '#3C4043';
    const p1Bg = webDark ? '#174EA6' : '#E8F0FE';
    const p1Col = webDark ? '#E8F0FE' : '#174EA6';
    const p2Bg = webDark ? '#137333' : '#E6F4EA';
    const p2Col = webDark ? '#E6F4EA' : '#137333';

    pv.style.background = bgOuter;
    pv.style.borderColor = bdCard;
    pv.style.color = txtMain;
    pv.innerHTML = `
      <div style="background:${bgCard}; border:1.5px solid ${bdCard}; border-radius:14px; padding:16px 18px; box-shadow:0 6px 18px rgba(0,0,0,0.12); display:flex; flex-direction:column; gap:10px; transition:all 0.25s;">
        <div style="display:flex; align-items:center; justify-content:space-between; gap:12px;">
          <div style="display:flex; align-items:center; gap:12px;">
            <div style="width:46px; height:46px; border-radius:50%; background:linear-gradient(135deg,#4285F4,#34A853); color:#FFF; font-family:var(--font-title); font-weight:700; display:grid; place-items:center; flex-shrink:0;">NP</div>
            <div>
              <div style="font-family:var(--font-title); font-size:16px; font-weight:700; color:${txtMain};">Nadia Putri</div>
              <div style="font-size:12px; color:${webDark ? '#8AB4F8' : '#1A73E8'}; font-weight:600;">Data Analyst &amp; Workflow Automation Specialist</div>
            </div>
          </div>
          <span style="font-size:10px; font-weight:700; padding:3px 8px; border-radius:999px; background:${webDark ? '#3C4043' : '#E6F4EA'}; color:${webDark ? '#81C995' : '#137333'};">${webDark ? 'Dark Mode On' : 'Light Mode On'}</span>
        </div>
        <div style="font-size:12.2px; color:${txtSub}; line-height:1.48;">Mengolah data SQL, Python, &amp; REST API menjadi dashboard KPI yang actionable.</div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
          <div style="background:${p1Bg}; border-radius:8px; padding:8px 10px; font-size:11px; color:${p1Col};"><strong>Project 1</strong><br/>BI &amp; Revenue Dashboard</div>
          <div style="background:${p2Bg}; border-radius:8px; padding:8px 10px; font-size:11px; color:${p2Col};"><strong>Project 2</strong><br/>Automated OCR Pipeline</div>
        </div>
        <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
          <button type="button" onclick="togglePreviewDark()" style="background:${webDark ? '#FBBC04' : '#202124'}; color:${webDark ? '#202124' : '#FFFFFF'}; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:pointer;">${webDark ? '&#9728; Light Mode' : '&#9790; Try Dark Mode'}</button>
          <button type="button" onclick="triggerPreviewCopy()" style="background:${webCopied ? '#34A853' : '#1A73E8'}; color:#FFF; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:pointer;">${webCopied ? '&#10003; Email Disalin!' : '&#128203; Salin Email'}</button>
        </div>
      </div>`;
    pill.className = 'pill green';
    pill.textContent = 'Active: HTML + CSS + JS';
    note.className = 'callout green';
    note.innerHTML = '<strong>HTML + CSS + JS Complete:</strong> Coba klik <strong>Try Dark Mode</strong> atau <strong>Salin Email</strong> di atas — Vanilla JS bikin halaman langsung interactive!';
    _syncCards(['sc-w-html','sc-w-css','sc-w-js'], highlight ? 'sc-w-js' : null, 'sync-green');
  }
}

// ============================================================================
// SIM #2 (S09): BREAKDOWN 6 ESSENTIAL SECTIONS
// ============================================================================
const SEC_DATA = [
  {
    title: '1. Hero Section (Above the Fold)',
    pill: 'Section 1 / 6 · First 6 Seconds',
    why: '<strong>Why it matters:</strong> Yang pertama dilihat HR/client dalam 6 detik awal. Jika kurang jelas, mereka langsung close tab.',
    doTxt: '<strong>Must have:</strong> Nama lengkap, peran spesifik, tagline nilai jual, foto/initial avatar, &amp; primary CTA (<em>View Projects</em>).',
    avoid: '<strong>Avoid:</strong> Paragraf panjang 10 baris atau salam klise <em>"Welcome to my website"</em>.',
    ex: '<strong>Benchmark (<code>muhammadhaerul.tech</code>):</strong> <em>"AI Full-Stack Specialist — I build, research and teach AI solutions"</em> + <code>View my work</code> + real metrics!',
  },
  {
    title: '2. About / Profile Summary',
    pill: 'Section 2 / 6 · Concise',
    why: '<strong>Why it matters:</strong> Memberi konteks latar belakang pendidikan, spesialisasi, dan positioning profesionalmu.',
    doTxt: '<strong>Must have:</strong> 3–4 kalimat padat: keahlian inti, domain pengalaman, dan peluang karier/kolaborasi yang dituju.',
    avoid: '<strong>Avoid:</strong> Biografi dari SD sampai sekarang atau menempel CV mentah penuh bullet panjang.',
    ex: '<strong>Example:</strong> <em>"Data Analytics &amp; Workflow Automation Specialist — mengolah SQL, Python &amp; REST API jadi KPI dashboard &amp; automasi bisnis."</em>',
  },
  {
    title: '3. Core Skills & Tools',
    pill: 'Section 3 / 6 · Categorized',
    why: '<strong>Why it matters:</strong> Recruiter scanning cepat kata kunci tools &amp; tech stack yang cocok dengan job description.',
    doTxt: '<strong>Must have:</strong> Dikelompokkan per kategori (Data Analytics, SQL, Programming, Automation, BI Tools) dalam bentuk clean badge/cards.',
    avoid: '<strong>Avoid:</strong> Fake progress bar seperti <em>"SQL 95%"</em> atau <em>"Python 82%"</em> — angka subjektif tanpa tolok ukur!',
    ex: '<strong>Benchmark (<code>muhammadhaerul.tech</code>):</strong> Seksi <code>04 — CORE SKILLS</code> pakai kartu kategori bertopi warna + tab filter tanpa persen palsu!',
  },
  {
    title: '4. Featured Projects (★ Core Proof)',
    pill: 'Section 4 / 6 · Highest Impact',
    why: '<strong>Why it matters:</strong> Bukti paling kuat bahwa kamu benar-benar bisa mengeksekusi solusi, bukan cuma teori.',
    doTxt: '<strong>Must have:</strong> Minimal 2–3 proyek terbaik: Masalah &rarr; Solusi &rarr; Tools &rarr; Hasil nyata &rarr; Link demo/repo (atau dummy demo jika NDA).',
    avoid: '<strong>Avoid:</strong> Mengarang angka dampak palsu atau membocorkan data rahasia klien/perusahaan.',
    ex: '<strong>Example:</strong> <em>"Automated OCR Pipeline (n8n, JS, PostgreSQL, LLM) — mengurangi input manual &amp; menstandarkan format dokumen otomatis."</em>',
  },
  {
    title: '5. Experience, Education & Certifications',
    pill: 'Section 5 / 6 · Credibility',
    why: '<strong>Why it matters:</strong> Menunjukkan rekam jejak nyata baik dari kantor, magang, organisasi kampus, maupun sertifikasi.',
    doTxt: '<strong>Must have:</strong> Peran, organisasi/perusahaan, periode, tanggung jawab utama, dan pencapaian terverifikasi.',
    avoid: '<strong>Avoid:</strong> Memajang 20 gambar sertifikat webinar sekaligus yang bikin halaman lambat &amp; berantakan.',
    ex: '<strong>Example:</strong> <em>"Senior Data Analyst (BI &amp; Automation) · S1 Geofisika Universitas Indonesia · Verified Certifications."</em>',
  },
  {
    title: '6. Contact & Closing CTA',
    pill: 'Section 6 / 6 · Conversion',
    why: '<strong>Why it matters:</strong> Memudahkan recruiter/client menghubungimu dalam 1 klik begitu mereka terkesan dengan karyamu.',
    doTxt: '<strong>Must have:</strong> Ajakan ramah (<em>Let\'s talk</em>), tombol <strong>Salin Email</strong>, LinkedIn, GitHub, Medium, &amp; footer ringkas.',
    avoid: '<strong>Avoid:</strong> Alamat rumah lengkap, NIK/KTM, password, atau nomor pribadi yang rawan spam.',
    ex: '<strong>Example:</strong> <em>"Open for collaboration &amp; opportunities — klik Salin Email atau connect via LinkedIn &amp; GitHub!"</em>',
  },
];
let secIdx = 0;
let secTimer = null;

function setSecIdx(i) {
  secIdx = i;
  const s = SEC_DATA[secIdx];
  const t = document.getElementById('sec-title');
  if (!t) return;
  t.textContent = s.title;
  document.getElementById('sec-pill').textContent = s.pill;
  document.getElementById('sec-why').innerHTML = s.why;
  document.getElementById('sec-do').innerHTML = s.doTxt;
  document.getElementById('sec-avoid').innerHTML = s.avoid;
  document.getElementById('sec-example').innerHTML = s.ex;
  for (let k = 0; k < 6; k++) {
    const b = document.getElementById('wf-' + k);
    if (b) b.classList.toggle('active', k === secIdx);
  }
}
function stepSec() { setSecIdx((secIdx + 1) % 6); }
function toggleSecPlay() {
  const btn = document.getElementById('sec-play-btn');
  if (secTimer) { clearInterval(secTimer); secTimer = null; if (btn) btn.innerHTML = '&#9654; Play Tour'; return; }
  if (btn) btn.innerHTML = '&#9632; Stop';
  setSecIdx(0);
  secTimer = setInterval(() => {
    if (secIdx >= 5) { clearInterval(secTimer); secTimer = null; if (btn) btn.innerHTML = '&#9654; Play Tour'; return; }
    setSecIdx(secIdx + 1);
  }, 1450);
}

// ============================================================================
// SIM #3 (S15): PROMPT LAB — WEAK VS 7-PHASE WIZARD
// ============================================================================
function setPromptLab(mode, highlight = true) {
  const pv = document.getElementById('pl-preview');
  const pill = document.getElementById('pl-pill');
  if (!pv || !pill) return;

  const bw = document.getElementById('pl-btn-weak');
  const bs = document.getElementById('pl-btn-strong');
  if (bw) bw.className = 'btn-ui ' + (mode === 'weak' ? '' : 'outline');
  if (bs) bs.className = 'btn-ui ' + (mode === 'strong' ? 'green' : 'outline');

  if (mode === 'weak') {
    pill.className = 'pill red';
    pill.textContent = 'Quality Score: 34 / 100';
    pv.style.borderColor = '#F6AEA9';
    pv.style.background = '#FFF8F7';
    pv.innerHTML = `
      <div style="background:#3B0764; color:#F5D0FE; border-radius:9px; padding:10px 13px; text-align:center;">
        <div style="font-size:14px; font-weight:700;">WELCOME TO JOHN DOE PORTFOLIO!!</div>
        <div style="font-size:10.5px; opacity:0.85;">Lorem ipsum dolor sit amet &middot; 999+ Happy Clients (Fake!)</div>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
        <div style="background:#FFF; border:1px dashed #EA4335; border-radius:8px; padding:8px; font-size:10.5px; color:#5F6368;">
          <strong style="color:#C5221F;">No Approval Gate</strong><br/>AI langsung generate React/Tailwind + teks palsu tanpa tanya desain!
        </div>
        <div style="background:#FFF; border:1px dashed #EA4335; border-radius:8px; padding:8px; font-size:10.5px; color:#5F6368;">
          <strong style="color:#C5221F;">Hard to Deploy</strong><br/>Pemula bingung error npm build &amp; layout HP pecah!
        </div>
      </div>
      <div style="font-size:11.3px; color:#C5221F; font-weight:600;">&#10005; Banyak buang waktu rombak ulang karena skip Phase 1–3!</div>`;
    ['20%', '40%', '30%', '35%'].forEach((v, i) => {
      const k = document.getElementById('pl-k' + (i + 1));
      if (k) { k.textContent = v; k.style.color = '#C5221F'; }
    });
    _syncCards(['sc-pr-weak','sc-pr-strong'], highlight ? 'sc-pr-weak' : null, 'sync-red');
  } else {
    pill.className = 'pill green';
    pill.textContent = 'Quality Score: 96 / 100';
    pv.style.borderColor = '#A8DAB5';
    pv.style.background = '#FFFFFF';
    pv.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #E8EAED; padding-bottom:6px;">
        <strong style="font-family:var(--font-title); font-size:12px; color:#1A73E8;">Design Spec APPROVED &#10003;</strong>
        <span style="font-size:10px; color:#5F6368;">Profile &middot; Skills &middot; Projects &middot; Contact</span>
      </div>
      <div style="background:#E8F0FE; border-radius:9px; padding:10px 12px; display:flex; justify-content:space-between; align-items:center; gap:10px;">
        <div>
          <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Data Analyst &amp; Automation Specialist</div>
          <div style="font-size:10.5px; color:#3C4043;">SQL, Python, BI Dashboard &amp; Workflow Automation (100% Real Data!)</div>
        </div>
        <span style="background:#202124; color:#FFF; font-size:9.5px; font-weight:700; padding:5px 9px; border-radius:999px; white-space:nowrap;">View Projects</span>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:6px;">
        <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:7px; font-size:9.8px;"><strong>BI Dashboard</strong><br/>SQL + Metabase</div>
        <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:7px; font-size:9.8px;"><strong>OCR Pipeline</strong><br/>n8n + LLM + API</div>
        <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:7px; font-size:9.8px;"><strong>Ads Analytics</strong><br/>Multi-Platform API</div>
      </div>
      <div style="font-size:11.3px; color:#137333; font-weight:600;">&#10003; Pure HTML5/CSS3/JS, CSS Tokens konsisten, 0 Lorem Ipsum, &amp; siap deploy Vercel!</div>`;
    ['98%', '95%', '96%', '95%'].forEach((v, i) => {
      const k = document.getElementById('pl-k' + (i + 1));
      if (k) { k.textContent = v; k.style.color = '#137333'; }
    });
    _syncCards(['sc-pr-weak','sc-pr-strong'], highlight ? 'sc-pr-strong' : null, 'sync-green');
  }
}

// ============================================================================
// SIM #4 (S16): INTERACTIVE DESIGN SPEC & CSS TOKEN BUILDER
// ============================================================================
const PB_STATE = { role: 'data', style: 'haerul', feat: 'copy' };
const PB_ROLES = {
  data: { style: 'Clean Minimal (Data-Inspired)', font: 'Sora / Inter + JetBrains Mono (Technical)', vibe: 'Analitis, rapi, cocok untuk Data Analyst / BI / Automation' },
  student: { style: 'Soft & Friendly', font: 'Poppins + Inter (Playful Rounded)', vibe: 'Ramah, modern, cocok untuk Mahasiswa / Fresh Graduate' },
  design: { style: 'Modern Editorial', font: 'Playfair Display + Inter (Editorial)', vibe: 'Ekspresif seperti majalah, cocok untuk UI/UX & Creative' },
  tech: { style: 'Dark Cinematic', font: 'Manrope + Roboto Mono (Geometric Tech)', vibe: 'Kontras tinggi futuristik, cocok untuk AI / Software Engineer' },
};
const PB_PALETTES = {
  haerul: {
    name: 'Clean Pro ★ (Benchmark muhammadhaerul.tech)',
    bg: '#F8F9FA', surf: '#FFFFFF', pri: '#1A73E8', acc: '#34A853', txt: '#202124', mut: '#5F6368', bd: '#DADCE0',
  },
  ocean: {
    name: 'Ocean Blue (Phase 1B)',
    bg: '#F0F9FF', surf: '#FFFFFF', pri: '#123B5D', acc: '#38BDF8', txt: '#0F172A', mut: '#475569', bd: '#BAE6FD',
  },
  forest: {
    name: 'Forest Green (Phase 1B)',
    bg: '#F5F3EA', surf: '#FFFFFF', pri: '#173D32', acc: '#8BAA91', txt: '#1C2B26', mut: '#4B5E57', bd: '#D6DEC9',
  },
};
const PB_FEATS = {
  copy: { layout: 'Split Hero + Grid Cards (Radius 16px, Soft Shadow)', js: 'Light/Dark Mode Toggle + Copy Email Button + Smooth Scroll' },
  bento: { layout: 'Bento Grid Modular + Sticky Navbar (Radius 12px, Border)', js: 'Interactive Project & Skills Category Filter + Mobile Drawer' },
};

function renderBuilderPrompt() {
  const pre = document.getElementById('pb-output');
  if (!pre) return;
  const r = PB_ROLES[PB_STATE.role];
  const p = PB_PALETTES[PB_STATE.style];
  const f = PB_FEATS[PB_STATE.feat];
  pre.textContent =
`=== PHASE 3 — DESIGN SPECIFICATION (READY TO APPROVE) ===
Website Style    : ${r.style}
Color Palette    : ${p.name}
Typography       : ${r.font} (fallback: system-ui, sans-serif)
Layout & Cards   : ${f.layout}
Personality Fit  : ${r.vibe}
Animation        : Subtle hover + prefers-reduced-motion (0 external lib)
Interactive JS   : ${f.js}

/* EXPLICIT CSS COLOR TOKENS (style.css :root) */
--color-background : ${p.bg};
--color-surface    : ${p.surf};
--color-primary    : ${p.pri};
--color-accent     : ${p.acc};
--color-text       : ${p.txt};
--color-muted      : ${p.mut};
--color-border     : ${p.bd};

/* PHASE 4 CONSTRAINTS */
- Pure Static HTML5 / CSS3 / Vanilla JS (NO React, Next.js, Tailwind, npm, DB)
- Data Source: Formulir Data Portofolio Phase 2 (0 Lorem Ipsum, 0 fake stats)
--> Ketik APPROVE untuk mulai membangun portfolio/index.html!`;
}

function setBuilderOpt(group, val, btn) {
  PB_STATE[group] = val;
  document.querySelectorAll(`.pb-opt[data-group="${group}"]`).forEach((el) => {
    el.classList.toggle('active', el === btn || el.dataset.val === val);
  });
  renderBuilderPrompt();
}

function copyBuilderPrompt(btn) {
  const pre = document.getElementById('pb-output');
  if (!pre) return;
  _copyString(pre.textContent || '', btn);
}

// ============================================================================
// SIM #5 (S22): ZERO-CODING DEBUGGING LAB
// ============================================================================
const DBG_CASES = [
  {
    title: 'Case 1: Cards & Navbar Overflow on Mobile (375px)',
    col: 'sync-red',
    before: 'Grid 3 kolom dipaksa muat di layar sempit HP &rarr; teks terpotong &amp; layar harus digeser ke samping (horizontal scroll).',
    after: 'Pada lebar &le; 768px semua grid otomatis jadi 1 kolom lega dengan <code>overflow-x: hidden</code>.',
    prompt: 'Di layar HP 375px, kartu proyek & navbar masih bergeser ke samping.\nPerbaiki style.css agar pada @media (max-width: 768px) semua grid\nmenjadi 1 kolom, padding 16px, dan 0 horizontal overflow.\nJangan ubah CSS tokens & teks Hero yang sudah disetujui.',
    tip: '<strong>Pro Tip:</strong> Ambil screenshot mode <code>F12 &rarr; 375px</code> lalu tempel langsung bersama prompt di atas!',
  },
  {
    title: 'Case 2: Broken / Stretched Profile Photo',
    col: 'sync-yellow',
    before: 'HTML masih memakai path <code>C:\\Users\\...</code> atau gambar ditarik paksa tanpa rasio sehingga wajah terlihat gepeng.',
    after: 'Memakai path relatif <code>assets/foto.jpg</code> dengan <code>object-fit: cover</code> &amp; fallback initial avatar jika gagal load.',
    prompt: 'Foto profil terlihat gepeng / tidak muncul saat dibuka.\nGanti src menjadi path relatif "assets/foto.jpg" (huruf kecil semua),\nset ukuran 220x220px bulat dengan object-fit: cover & object-position: top,\ndan tambahkan fallback initial avatar jika gambar gagal dimuat.',
    tip: '<strong>Folder Check:</strong> Pastikan file di <code>portfolio/assets/</code> tepat bernama <code>foto.jpg</code> (bukan <code>Foto.JPG</code>).',
  },
  {
    title: 'Case 3: Low Contrast / Faded Text',
    col: 'sync-blue',
    before: 'Teks abu-abu muda (<code>#AAAAAA</code>) di atas latar terang menyakiti mata pembaca di layar HP.',
    after: 'Token <code>--color-text</code> (#202124) &amp; <code>--color-muted</code> (#4B5563) lolos standar kontras WCAG AA.',
    prompt: 'Beberapa teks deskripsi dan tombol terasa terlalu pudar.\nPerbaiki token --color-text dan --color-muted di style.css agar lolos\nkontras WCAG AA (minimal 4.5:1) di mode terang maupun gelap.\nJangan ubah struktur HTML dan urutan section.',
    tip: '<strong>Audit Tool:</strong> Cek rasio warna cepat di <strong>WebAIM Contrast Checker</strong> (Slide 32)!',
  },
  {
    title: 'Case 4: Add Dark Mode & Copy Email (Vanilla JS)',
    col: 'sync-green',
    before: 'Website masih 100% statis — tombol kontak hanya memanggil mailto bawaan tanpa konfirmasi salin alamat email.',
    after: 'Tersedia tombol <strong>Dark/Light Mode</strong> (tersimpan di localStorage) &amp; tombol <strong>Salin Email</strong> ber-notifikasi!',
    prompt: 'Tambahkan 2 fitur Vanilla JS di script.js tanpa mengubah layout:\n1) Toggle Dark/Light Mode di Navbar memakai CSS variables + localStorage.\n2) Tombol "Salin Email" di seksi Kontak yang menyalin email ke clipboard\n   lalu menampilkan label "Email Disalin!" selama 2 detik.',
    tip: '<strong>Golden Rule:</strong> Tambahkan fitur ekstra setelah layout &amp; tampilan mobile 375px sudah 100% beres!',
  },
];

function setDbgCase(idx, highlight = true) {
  const c = DBG_CASES[idx];
  const t = document.getElementById('dbg-title');
  if (!t) return;
  t.textContent = c.title;
  document.getElementById('dbg-before').innerHTML = c.before;
  document.getElementById('dbg-after').innerHTML = c.after;
  document.getElementById('dbg-prompt').textContent = c.prompt;
  document.getElementById('dbg-tip').innerHTML = c.tip;
  _syncCards(['sc-db-0','sc-db-1','sc-db-2','sc-db-3'], highlight ? ('sc-db-' + idx) : null, c.col);
}

// ============================================================================
// SIM #6 (S23): RESPONSIVE DESIGN SIMULATOR
// ============================================================================
function setRespMode(mode) {
  const frame = document.getElementById('rp-frame');
  const grid = document.getElementById('rp-grid');
  const nav = document.getElementById('rp-nav');
  const pill = document.getElementById('rp-pill');
  const note = document.getElementById('rp-note');
  if (!frame || !grid) return;

  ['desk','tab','mob'].forEach((m) => {
    const b = document.getElementById('rp-btn-' + m);
    if (b) b.className = 'btn-ui ' + (m === mode ? (m === 'mob' ? 'green' : '') : 'outline');
  });

  if (mode === 'desk') {
    frame.style.maxWidth = '520px';
    grid.style.gridTemplateColumns = 'repeat(3, 1fr)';
    nav.textContent = 'Profile · Skills · Projects · Contact';
    pill.className = 'pill blue';
    pill.textContent = 'Desktop · 1280px (3-Col Grid)';
    note.style.color = '#1A73E8';
    note.innerHTML = '&#10003; Di layar Laptop 1280px, 3 kartu proyek berjajar lapang 3 kolom dengan menu navigasi lengkap.';
  } else if (mode === 'tab') {
    frame.style.maxWidth = '360px';
    grid.style.gridTemplateColumns = 'repeat(2, 1fr)';
    nav.textContent = 'Profile · Projects · Contact';
    pill.className = 'pill yellow';
    pill.textContent = 'Tablet · 768px (2-Col Grid)';
    note.style.color = '#B06000';
    note.innerHTML = '&#10003; Di layar Tablet 768px, kartu otomatis menyusun ulang menjadi 2 kolom agar tetap lega.';
  } else {
    frame.style.maxWidth = '215px';
    grid.style.gridTemplateColumns = '1fr';
    nav.textContent = '☰ Menu';
    pill.className = 'pill green';
    pill.textContent = 'HP · 375px (1-Col · 0 Overflow)';
    note.style.color = '#137333';
    note.innerHTML = '&#10003; Di layar HP 375px, menu jadi ringkas &amp; kartu menumpuk 1 kolom tanpa scroll samping!';
  }
}

// ============================================================================
// MICRO-INTERACTIONS FOR UPGRADED CONTENT SLIDES (S03, S15, S16, S26)
// ============================================================================
const INTRO_PHASE_TIPS = [
  '<strong>Phase 1 — Design Selection:</strong> AI menuntunmu memilih 10 dimensi desain (A–J) bertahap sebelum menulis kode.',
  '<strong>Phase 2 — Data Collection:</strong> Isi Formulir Data Portofolio (A–C) dengan biodata &amp; proyek asli — 0 Lorem Ipsum!',
  '<strong>Phase 3 — APPROVE Gate:</strong> Review Design Spec + 7 CSS Color Tokens. Ketik <code>APPROVE</code> untuk lanjut atau <code>REVISE</code>!',
  '<strong>Phase 4 — Static Dev:</strong> AI menulis <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> murni tanpa React/npm/database.',
  '<strong>Phase 5 — QA &amp; Mobile:</strong> Uji layar HP <code>375px</code> + Console 0 error + WCAG contrast &amp; perbaiki 1 fokus per prompt.',
  '<strong>Phase 6 — GitHub Push:</strong> Cek <code>.gitignore</code> (0 secrets), buat commit deskriptif, &amp; push aman ke repositori GitHub.',
  '<strong>Phase 7 — Vercel Live:</strong> Import repo GitHub (Preset: <code>Other</code>, Build kosong) &rarr; URL HTTPS aktif 24/7 + Final Report!',
];

function selectIntroPhase(idx) {
  const tip = document.getElementById('s03-phase-tip');
  if (tip && INTRO_PHASE_TIPS[idx]) tip.innerHTML = INTRO_PHASE_TIPS[idx];
  for (let i = 0; i < 7; i++) {
    const c = document.getElementById('s03-p' + i);
    if (c) c.classList.toggle('is-active', i === idx);
  }
}

function selectDimCard(letter) {
  const letters = ['A','B','C','D','E','F','G','H','I','J'];
  letters.forEach((L) => {
    const el = document.getElementById('dim-' + L);
    if (el) el.classList.toggle('is-active', L === letter);
  });
}

const GATE_SIM_STATES = {
  approve: {
    cls: 'callout green',
    html: '<strong>&#10003; APPROVE Dipilih:</strong> Design Spec &amp; 7 CSS Tokens terkunci! AI Coding Agent resmi membuka <strong>Phase 4</strong> dan mulai membuat <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code>.',
  },
  revise: {
    cls: 'callout yellow',
    html: '<strong>&#9998; REVISE Dipilih:</strong> AI <em>tidak</em> menulis kode dulu &mdash; hanya memperbarui bagian yang kamu minta (mis. ganti <code>--color-primary</code> ke Forest Green), lalu menampilkan ulang Design Spec!',
  },
  reset: {
    cls: 'callout red',
    html: '<strong>&#8634; RESET Dipilih:</strong> Semua pilihan desain Phase 1 diulang bersih dari <em>A. Website Style</em>. <strong>0 file proyek diubah</strong> sampai kamu mengetik <code>APPROVE</code>!',
  },
};

function setGateSim(mode) {
  const out = document.getElementById('gate-sim-out');
  if (!out || !GATE_SIM_STATES[mode]) return;
  out.className = GATE_SIM_STATES[mode].cls;
  out.innerHTML = GATE_SIM_STATES[mode].html;
  ['approve', 'revise', 'reset'].forEach((k) => {
    const b = document.getElementById('gate-btn-' + k);
    if (b) b.classList.toggle('is-active', k === mode);
  });
}

const launchChecked = [true, true, true, true, true, true, true, true, true, true];
function renderLaunchChk() {
  let count = 0;
  for (let i = 0; i < 10; i++) {
    const row = document.getElementById('lchk-r' + i);
    if (row) row.classList.toggle('checked', launchChecked[i]);
    if (launchChecked[i]) count++;
  }
  const pct = count * 10;
  const lbl = document.getElementById('lchk-score');
  const bar = document.getElementById('lchk-bar');
  if (lbl) lbl.textContent = `Launch Readiness: ${pct}% (${count}/10)${count === 10 ? ' — READY FOR CV & LINKEDIN!' : ''}`;
  if (bar) bar.style.width = `${pct}%`;
}
function toggleLaunchChk(i) { launchChecked[i] = !launchChecked[i]; renderLaunchChk(); }
function setAllLaunchChk(val) { for (let i = 0; i < 10; i++) launchChecked[i] = val; renderLaunchChk(); }

// ============================================================================
// INIT ALL 6 SIMULATORS + SLIDE MICRO-INTERACTIONS
// ============================================================================
window.addEventListener('DOMContentLoaded', () => {
  renderWebMode(false);
  setSecIdx(0);
  setPromptLab('strong', false);
  renderBuilderPrompt();
  setDbgCase(0, false);
  setRespMode('desk');
  selectIntroPhase(0);
  setGateSim('approve');
  renderLaunchChk();
});

// ============================================================================
// PDF / PPTX EXPANDERS (Multi-state visual snapshots)
// ============================================================================
window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];

window.SLIDE_PDF_EXPANDERS.push(({ cloneSlideWithCanvases }) => {
  const slide = document.getElementById('sim-web-slide');
  if (!slide) return;
  const clones = ['html', 'js'].map((m) => {
    webMode = m; webDark = false; webCopied = false; renderWebMode(true);
    return cloneSlideWithCanvases(slide, 'web-' + m);
  });
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
});

window.SLIDE_PDF_EXPANDERS.push(({ cloneSlideWithCanvases }) => {
  const slide = document.getElementById('sim-prompt-slide');
  if (!slide) return;
  const clones = ['weak', 'strong'].map((m) => {
    setPromptLab(m, true);
    return cloneSlideWithCanvases(slide, 'prompt-' + m);
  });
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
});

window.SLIDE_PDF_EXPANDERS.push(({ cloneSlideWithCanvases }) => {
  const slide = document.getElementById('sim-dbg-slide');
  if (!slide) return;
  const clones = [0, 3].map((idx) => {
    setDbgCase(idx, true);
    return cloneSlideWithCanvases(slide, 'dbg-' + idx);
  });
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
});

window.SLIDE_PDF_EXPANDERS.push(({ cloneSlideWithCanvases }) => {
  const slide = document.getElementById('sim-resp-slide');
  if (!slide) return;
  const clones = ['desk', 'mob'].map((m) => {
    setRespMode(m);
    return cloneSlideWithCanvases(slide, 'resp-' + m);
  });
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
});
"""
