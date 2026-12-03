"""Interactive JavaScript for all 8 simulators (including 7-Phase End-to-End Studio) + PDF/PPTX expanders."""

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
    tip: '<strong>Audit Tool:</strong> Cek rasio warna cepat di <strong>WebAIM Contrast Checker</strong> (Slide 39)!',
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
// SIM #7 (S29): FREE DEPLOY SIMULATOR (GITHUB -> VERCEL)
// ============================================================================
const DEP_DATA = [
  {
    pill: 'Step 1/4 · Verify index.html',
    pillCls: 'pill blue',
    col: 'sync-blue',
    html: `<div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#1A73E8;">1. Halaman Utama Wajib Bernama <code>index.html</code></div>
           <div style="font-size:12px; color:#3C4043;">Vercel &amp; GitHub Pages otomatis mencari <code>index.html</code> di root folder. Jika bernama <code>home.html</code> atau <code>Portfolio.HTML</code>, pengunjung akan melihat error <strong>404 Not Found</strong>!</div>
           <div style="font-family:var(--font-code); font-size:11px; background:#E8F0FE; border-radius:7px; padding:7px 10px; color:#174EA6;">&#10003; portfolio/index.html &nbsp;|&nbsp; &#10005; portfolio/my_web.html</div>`,
  },
  {
    pill: 'Step 2/4 · Relative Paths',
    pillCls: 'pill yellow',
    col: 'sync-yellow',
    html: `<div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#B06000;">2. Case-Sensitive Linux &amp; Relative Paths</div>
           <div style="font-size:12px; color:#3C4043;">Server cloud berjalan di Linux yang <strong>peka huruf besar-kecil</strong> dan tidak bisa membaca drive <code>C:\\Users\\...</code> di laptop lokalmu.</div>
           <div style="font-family:var(--font-code); font-size:11px; background:#FEF7E0; border-radius:7px; padding:7px 10px; color:#202124;">&#10003; src="assets/foto.jpg" &nbsp;|&nbsp; &#10005; src="C:\\Users\\User\\Foto.JPG"</div>`,
  },
  {
    pill: 'Step 3/4 · Phase 6 GitHub',
    pillCls: 'pill red',
    col: 'sync-red',
    html: `<div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#C5221F;">3. Phase 6: Safe Commit &amp; Push to GitHub</div>
           <div style="font-size:12px; color:#3C4043;">Cek <code>git status</code> &amp; <code>.gitignore</code> (pastikan 0 credentials!), buat commit deskriptif, lalu <code>git push -u origin main</code> (tanpa force-push!) &amp; verifikasi file muncul di GitHub.</div>
           <div style="font-family:var(--font-code); font-size:11px; background:#FCE8E6; border-radius:7px; padding:7px 10px; color:#C5221F;">git add . &rarr; git commit -m "Initial portfolio" &rarr; git push</div>`,
  },
  {
    pill: 'Step 4/4 · Phase 7 Vercel LIVE!',
    pillCls: 'pill green',
    col: 'sync-green',
    html: `<div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#137333;">4. Phase 7: Vercel Static Deploy (Preset: Other) &rarr; LIVE!</div>
           <div style="font-size:12px; color:#3C4043;">Import repo GitHub di <code>vercel.com</code> &rarr; Preset <strong>Other</strong> &rarr; <strong>Build Command kosong</strong> &rarr; Output root &rarr; Deploy! Dalam ~30 detik link HTTPS aktif &amp; auto-update tiap kali push baru.</div>
           <div style="font-family:var(--font-code); font-size:11.3px; background:#E6F4EA; border-radius:7px; padding:7px 10px; color:#137333; font-weight:700;">&#128274; https://namamu.vercel.app &mdash; 200 OK (Verified Live!)</div>`,
  },
];
let depStep = 3;
let depActive = false;
let depTimer = null;

function renderDep() {
  const pill = document.getElementById('dp-pill');
  const card = document.getElementById('dp-status-card');
  if (!pill || !card) return;
  const d = DEP_DATA[depStep];
  pill.className = d.pillCls;
  pill.textContent = d.pill;
  card.innerHTML = d.html;
  for (let i = 0; i < 4; i++) {
    const n = document.getElementById('dp-n' + i);
    if (!n) continue;
    n.classList.remove('active-node', 'done-node');
    if (i < depStep) n.classList.add('done-node');
    else if (i === depStep) n.classList.add('active-node');
  }
  _syncCards(['sc-dp-0','sc-dp-1','sc-dp-2','sc-dp-3'], depActive ? ('sc-dp-' + depStep) : null, d.col);
}
function setDepStep(idx) { depStep = idx; depActive = true; renderDep(); }
function stepDep() { depStep = (depStep + 1) % 4; depActive = true; renderDep(); }
function resetDep() { if (depTimer) toggleDepPlay(); depStep = 3; depActive = false; renderDep(); }
function toggleDepPlay() {
  const btn = document.getElementById('dp-play-btn');
  if (depTimer) { clearInterval(depTimer); depTimer = null; if (btn) btn.innerHTML = '&#9654; Play Deploy'; return; }
  if (btn) btn.innerHTML = '&#9632; Stop';
  depStep = 0; depActive = true; renderDep();
  depTimer = setInterval(() => {
    if (depStep >= 3) { clearInterval(depTimer); depTimer = null; if (btn) btn.innerHTML = '&#9654; Play Deploy'; return; }
    depStep++; renderDep();
  }, 1300);
}

// ============================================================================
// ULTIMATE SIM (S31): 7-PHASE END-TO-END PORTFOLIO AI STUDIO
// ============================================================================
const STUDIO_DATA = [
  {
    pill: 'Phase 1/7 · Design Selection (A–J)',
    badge: 'PHASE 1 · DESIGN SELECTION',
    badgeCls: 'pill blue',
    ttl: 'Pilih 10 Dimensi Visual Secara Interaktif',
    desc: 'AI Wizard bertanya bertahap mulai dari Website Style (10 opsi), Color Palette (10), Typography (7), Layout (7), Personality, Component Style, Animation, Photo, Project View, &amp; Mode/Language.',
    out: '<strong>Output Phase 1:</strong> Preferensi desain lengkap tersimpan (belum ada file kode dibuat!).',
    outCls: 'callout',
    vis: `<div style="display:grid; grid-template-columns:repeat(5,1fr); gap:5px; text-align:center; font-size:9.8px;">
            <div style="background:#E8F0FE; border-radius:7px; padding:7px 3px;"><strong>A. Style</strong><br/>Clean Min</div>
            <div style="background:#E6F4EA; border-radius:7px; padding:7px 3px;"><strong>B. Color</strong><br/>Clean Pro</div>
            <div style="background:#FEF7E0; border-radius:7px; padding:7px 3px;"><strong>C. Font</strong><br/>Sora+Inter</div>
            <div style="background:#FCE8E6; border-radius:7px; padding:7px 3px;"><strong>D. Layout</strong><br/>Split Hero</div>
            <div style="background:#F1F3F4; border-radius:7px; padding:7px 3px;"><strong>E–J</strong><br/>Soft+Dark</div>
          </div>`,
  },
  {
    pill: 'Phase 2/7 · Personal Data Form (A–C)',
    badge: 'PHASE 2 · DATA COLLECTION',
    badgeCls: 'pill red',
    ttl: 'Isi Formulir Data Portofolio (Data Asli)',
    desc: 'Mengumpulkan data asli: <strong>A. Personal</strong> (nama, profesi, bio, edu, exp, skills, kontak), <strong>B. Proyek</strong> (min. 2–3 proyek P-A-R; data dummy untuk NDA), &amp; <strong>C. Target Audiens</strong>.',
    out: '<strong>Output Phase 2:</strong> 100% fakta asli tanpa Lorem Ipsum &amp; tanpa credentials/API key.',
    outCls: 'callout red',
    vis: `<div style="font-family:var(--font-code); font-size:10.6px; background:#F8F9FA; border:1px solid #DADCE0; border-radius:9px; padding:10px; line-height:1.5; color:#202124;">
            <strong style="color:#C5221F;"># FORMULIR DATA PORTOFOLIO</strong><br/>
            A. Personal : Data Analyst &amp; Automation | SQL, Python, n8n<br/>
            B. Projects : 1) BI Revenue Dashboard &middot; 2) OCR Pipeline &middot; 3) Ads API<br/>
            C. Privacy  : Dummy data for NDA &middot; 0 Credentials &#10003;
          </div>`,
  },
  {
    pill: 'Phase 3/7 · Design Spec & APPROVE Gate',
    badge: 'PHASE 3 · CONFIRMATION GATE',
    badgeCls: 'pill yellow',
    ttl: 'Review CSS Tokens & Ketik APPROVE / REVISE / RESET',
    desc: 'AI menampilkan ringkasan Design Specification eksplisit (7 CSS color tokens, font scale, section list, interactive features) dan <strong>menunggu persetujuan</strong> sebelum coding.',
    out: '<strong>Output Phase 3:</strong> User mengetik <code>APPROVE</code> &rarr; Phase 4 langsung dimulai!',
    outCls: 'callout yellow',
    vis: `<div style="display:grid; grid-template-columns:1.3fr 0.7fr; gap:8px; align-items:center;">
            <div style="font-family:var(--font-code); font-size:10px; background:#F8F9FA; border:1px solid #DADCE0; border-radius:8px; padding:8px; line-height:1.45;">
              --color-background: #F8F9FA;<br/>--color-primary: #1A73E8;<br/>--color-accent: #34A853;<br/>--color-text: #202124;
            </div>
            <div style="background:#137333; color:#FFF; border-radius:9px; padding:12px 8px; text-align:center; font-family:var(--font-title); font-size:12px; font-weight:700;">&#10003; APPROVE!<br/><span style="font-size:9.5px; font-weight:400;">Lanjut Coding</span></div>
          </div>`,
  },
  {
    pill: 'Phase 4/7 · Pure Static Development',
    badge: 'PHASE 4 · STATIC BUILD',
    badgeCls: 'pill blue',
    ttl: 'AI Agent Bangun HTML5 + CSS3 + Vanilla JS Murni',
    desc: 'AI membangun folder <code>portfolio/</code> berisi <code>index.html</code>, <code>style.css</code> (CSS variables Phase 3), <code>script.js</code>, &amp; <code>assets/</code> — <strong>NO React, NO Next.js, NO Tailwind, NO npm</strong>.',
    out: '<strong>Output Phase 4:</strong> Static website bersih langsung terbuka klik-ganda di browser lokal!',
    outCls: 'callout',
    vis: `<div style="font-family:var(--font-code); font-size:10.8px; background:#202124; color:#81C995; border-radius:9px; padding:11px; line-height:1.55;">
            &#10003; portfolio/index.html &nbsp;(Semantic HTML5)<br/>
            &#10003; portfolio/style.css &nbsp;&nbsp;(CSS Tokens + Media Query)<br/>
            &#10003; portfolio/script.js &nbsp;&nbsp;(Vanilla JS: Dark + Copy)<br/>
            &#10003; portfolio/assets/ &nbsp;&nbsp;&nbsp;&nbsp;(Lowercase relative paths)
          </div>`,
  },
  {
    pill: 'Phase 5/7 · Quality Assurance & Mobile 375px',
    badge: 'PHASE 5 · QUALITY ASSURANCE',
    badgeCls: 'pill green',
    ttl: '10-Point QA Audit: HP 375px, WCAG & Fallback',
    desc: 'Uji langsung di <code>F12 &rarr; 375px</code> + Console (0 error JS), cek kontras WCAG AA, <code>prefers-reduced-motion</code>, fallback font/foto, dan revisi presisi <code>1 Prompt = 1 Focus</code>.',
    out: '<strong>Output Phase 5:</strong> Tampilan Desktop &amp; Mobile 100% rapi, 0 overflow, &amp; sesuai Design Spec.',
    outCls: 'callout green',
    vis: `<div style="display:grid; grid-template-columns:1.2fr 0.8fr; gap:9px;">
            <div style="background:#FFF; border:1.5px solid #DADCE0; border-radius:9px; padding:9px; font-size:10.5px;">
              <strong>Desktop 1280px &#10003;</strong><br/>0 Console JS errors &middot; WCAG AA &middot; Reduced Motion OK
            </div>
            <div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:9px; padding:9px; font-size:10.5px; color:#137333;">
              <strong>HP 375px &#10003;</strong><br/>1 kolom &middot; 0 overflow!
            </div>
          </div>`,
  },
  {
    pill: 'Phase 6/7 · Safe GitHub Push',
    badge: 'PHASE 6 · GITHUB REPO',
    badgeCls: 'pill dark',
    ttl: 'Commit Deskriptif & Push Aman ke GitHub',
    desc: 'Cek <code>git status</code> &amp; <code>.gitignore</code> (0 credentials!), buat repo publik di GitHub, commit deskriptif, dan push ke branch <code>main</code> tanpa force-push.',
    out: '<strong>Output Phase 6:</strong> Repositori GitHub terverifikasi dengan <code>index.html</code> di root.',
    outCls: 'callout',
    vis: `<div style="font-family:var(--font-code); font-size:10.8px; background:#F8F9FA; border:1.5px solid #202124; border-radius:9px; padding:11px; line-height:1.55;">
            $ git status &rarr; clean (.gitignore OK, 0 secrets)<br/>
            $ git commit -m "Initial personal portfolio website"<br/>
            $ git push -u origin main &rarr; <strong style="color:#137333;">Verified on GitHub &#10003;</strong>
          </div>`,
  },
  {
    pill: 'Phase 7/7 · Vercel HTTPS Live & Final Report!',
    badge: 'PHASE 7 · VERCEL LIVE',
    badgeCls: 'pill green',
    ttl: 'Deploy Gratis Vercel (Preset: Other) & Final Report',
    desc: 'Import repo di <code>vercel.com</code> &rarr; Preset <strong>Other</strong>, <strong>Build Command kosong</strong>, Output root &rarr; Deploy! Verifikasi live URL di HP (Incognito) + simpan Final Report.',
    out: '<strong>Final Output:</strong> URL <code>https://namamu.vercel.app</code> aktif 24/7 &amp; 10/10 Launch Checklist lulus!',
    outCls: 'callout green',
    vis: `<div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:10px; padding:12px; display:flex; flex-direction:column; gap:7px;">
            <div style="font-family:var(--font-code); font-size:11.5px; font-weight:700; color:#137333;">&#128274; https://namamu.vercel.app &mdash; 200 OK</div>
            <div style="display:flex; gap:6px; flex-wrap:wrap; font-size:10px;">
              <span style="background:#FFF; border:1px solid #A8DAB5; border-radius:999px; padding:2px 8px; color:#137333; font-weight:700;">&#10003; Preset: Other</span>
              <span style="background:#FFF; border:1px solid #A8DAB5; border-radius:999px; padding:2px 8px; color:#137333; font-weight:700;">&#10003; 10/10 Checklist</span>
              <span style="background:#FFF; border:1px solid #A8DAB5; border-radius:999px; padding:2px 8px; color:#137333; font-weight:700;">&#10003; Final Report OK</span>
            </div>
          </div>`,
  },
];
let studioStep = 6;
let studioTimer = null;

function renderStudio() {
  const pill = document.getElementById('st-pill');
  if (!pill) return;
  const s = STUDIO_DATA[studioStep];
  pill.textContent = s.pill;
  pill.className = s.badgeCls;
  const b = document.getElementById('st-badge');
  b.className = s.badgeCls;
  b.textContent = s.badge;
  document.getElementById('st-ttl').textContent = s.ttl;
  document.getElementById('st-desc').innerHTML = s.desc;
  const op = document.getElementById('st-out-pill');
  op.className = s.outCls;
  op.innerHTML = s.out;
  document.getElementById('st-vis').innerHTML = s.vis;
  for (let i = 0; i < 7; i++) {
    const n = document.getElementById('st-n' + i);
    if (!n) continue;
    n.classList.remove('active-node', 'done-node');
    if (i < studioStep) n.classList.add('done-node');
    else if (i === studioStep) n.classList.add('active-node');
  }
}
function setStudioStep(idx) { studioStep = idx; renderStudio(); }
function stepStudio() { studioStep = (studioStep + 1) % 7; renderStudio(); }
function resetStudio() { if (studioTimer) toggleStudioPlay(); studioStep = 6; renderStudio(); }
function toggleStudioPlay() {
  const btn = document.getElementById('st-play-btn');
  if (studioTimer) { clearInterval(studioTimer); studioTimer = null; if (btn) btn.innerHTML = '&#9654; Play 7 Phases'; return; }
  if (btn) btn.innerHTML = '&#9632; Stop';
  studioStep = 0; renderStudio();
  studioTimer = setInterval(() => {
    if (studioStep >= 6) { clearInterval(studioTimer); studioTimer = null; if (btn) btn.innerHTML = '&#9654; Play 7 Phases'; return; }
    studioStep++; renderStudio();
  }, 1350);
}

// ============================================================================
// MICRO-INTERACTIONS FOR UPGRADED CONTENT SLIDES (S03, S16, S19, S26, S32)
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

const qa5Checked = [true, true, true, true, true, true, true, true, true, true];
function renderQa5() {
  let count = 0;
  for (let i = 0; i < 10; i++) {
    const row = document.getElementById('qa5-r' + i);
    if (row) row.classList.toggle('checked', qa5Checked[i]);
    if (qa5Checked[i]) count++;
  }
  const score = document.getElementById('qa5-score');
  const bar = document.getElementById('qa5-bar');
  if (score) score.textContent = `QA Score: ${count} / 10 ${count === 10 ? '— READY FOR GITHUB!' : 'Passed'}`;
  if (bar) bar.style.width = `${count * 10}%`;
}
function toggleQa5(i) { qa5Checked[i] = !qa5Checked[i]; renderQa5(); }
function setAllQa5(val) { for (let i = 0; i < 10; i++) qa5Checked[i] = val; renderQa5(); }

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
// INIT ALL 8 SIMULATORS (RESTING STATE: ALL LEFT CARDS 100% BRIGHT)
// ============================================================================
window.addEventListener('DOMContentLoaded', () => {
  renderWebMode(false);
  setSecIdx(0);
  setPromptLab('strong', false);
  renderBuilderPrompt();
  setDbgCase(0, false);
  setRespMode('desk');
  renderDep();
  renderStudio();
  selectIntroPhase(0);
  setGateSim('approve');
  renderQa5();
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

window.SLIDE_PDF_EXPANDERS.push(({ cloneSlideWithCanvases }) => {
  const slide = document.getElementById('sim-dep-slide');
  if (!slide) return;
  const clones = [0, 3].map((st) => {
    setDepStep(st);
    return cloneSlideWithCanvases(slide, 'dep-' + st);
  });
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
});

window.SLIDE_PDF_EXPANDERS.push(({ cloneSlideWithCanvases }) => {
  const slide = document.getElementById('sim-studio-slide');
  if (!slide) return;
  const clones = [0, 2, 6].map((st) => {
    setStudioStep(st);
    return cloneSlideWithCanvases(slide, 'studio-' + st);
  });
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
});
"""
