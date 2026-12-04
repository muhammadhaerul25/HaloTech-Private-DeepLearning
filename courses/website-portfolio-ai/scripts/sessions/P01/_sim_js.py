"""Interactive JavaScript for 5 focused simulators + slide micro-interactions + PDF/PPTX expanders."""

from __future__ import annotations


def build_sim_js() -> str:
    return r"""
function _syncCards(ids, activeId, colorCls) {
  ids.forEach((id) => {
    const el = document.getElementById(id);
    if (!el) return;
    el.classList.remove('sync-on', 'sync-dim', 'sync-blue', 'sync-yellow', 'sync-green', 'sync-red');
    if (!activeId) return;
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
// SIM #1 (S07): LIVE MINI WEBSITE PREVIEW (HTML / CSS / JS)
// ============================================================================
let webMode = 'js';
let webDark = false;
let webCopied = false;
let webFilter = 'all';
let webStaticHint = false;

const WEB_DEMO_PROJECTS = [
  { cat: 'web', badge: 'Web', title: 'Personal Portfolio', desc: 'Static HTML/CSS/JS live di Vercel.', tag: 'HTML · CSS · JS', bgL: '#E8F0FE', colL: '#174EA6', bgD: '#1E3A5F', colD: '#93C5FD' },
  { cat: 'data', badge: 'Data', title: 'Sales Dashboard', desc: 'Analisis tren & KPI interaktif.', tag: 'Python · SQL', bgL: '#E6F4EA', colL: '#137333', bgD: '#143D2B', colD: '#86EFAC' },
  { cat: 'web', badge: 'Web', title: 'Product Landing', desc: 'Skor mobile 375px & loading cepat.', tag: 'Responsive UI', bgL: '#FEF7E0', colL: '#B06000', bgD: '#423315', colD: '#FCD34D' },
];

function togglePreviewDark() {
  if (webMode !== 'js') { webStaticHint = true; renderWebMode(true); return; }
  webDark = !webDark;
  renderWebMode(true);
}

function setPreviewFilter(cat) {
  if (webMode !== 'js') { webStaticHint = true; renderWebMode(true); return; }
  webFilter = cat;
  renderWebMode(true);
}

function triggerPreviewCopy() {
  if (webMode !== 'js') { webStaticHint = true; renderWebMode(true); return; }
  webCopied = true;
  renderWebMode(true);
  setTimeout(() => { webCopied = false; renderWebMode(false); }, 2000);
}

function setWebMode(mode) {
  webMode = mode;
  webStaticHint = false;
  if (mode !== 'js') { webDark = false; webCopied = false; webFilter = 'all'; }
  renderWebMode(true);
}

function _wbBrowserBar(filesLabel, isDark) {
  const barBg = isDark ? '#18191C' : '#F1F3F4';
  const barBd = isDark ? '#3C4043' : '#E0E3E7';
  const urlBg = isDark ? '#282A2E' : '#FFFFFF';
  const urlCol = isDark ? '#81C995' : '#137333';
  const chipBg = isDark ? '#2D2E31' : '#FFFFFF';
  const chipCol = isDark ? '#BDC1C6' : '#5F6368';
  return `
    <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; padding:6px 11px; background:${barBg}; border-bottom:1px solid ${barBd}; flex-shrink:0;">
      <div style="display:flex; align-items:center; gap:5px;">
        <span style="width:8px; height:8px; border-radius:50%; background:#EA4335; display:inline-block;"></span>
        <span style="width:8px; height:8px; border-radius:50%; background:#FBBC04; display:inline-block;"></span>
        <span style="width:8px; height:8px; border-radius:50%; background:#34A853; display:inline-block;"></span>
      </div>
      <div style="flex:1; max-width:210px; text-align:center; background:${urlBg}; border:1px solid ${barBd}; border-radius:999px; padding:1.5px 9px; font-family:var(--font-code); font-size:9.8px; font-weight:700; color:${urlCol};">&#128274; nadiaputri.vercel.app</div>
      <span style="font-family:var(--font-code); font-size:9.2px; font-weight:700; color:${chipCol}; background:${chipBg}; border:1px solid ${barBd}; border-radius:6px; padding:1.5px 6px;">${filesLabel}</span>
    </div>`;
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
      ${_wbBrowserBar('index.html', false)}
      <div style="flex:1; padding:14px 18px; font-family:'Times New Roman', serif; color:#000; text-align:left; line-height:1.45; overflow:hidden; display:flex; flex-direction:column; justify-content:space-between;">
        <div>
          <div style="font-size:12px; margin-bottom:8px;"><a href="javascript:void(0)" style="color:#0000EE; text-decoration:underline;">About</a> | <a href="javascript:void(0)" style="color:#0000EE; text-decoration:underline;">Projects</a> | <a href="javascript:void(0)" style="color:#0000EE; text-decoration:underline;">Contact</a></div>
          <h3 style="margin:0 0 4px 0; font-size:21px; font-weight:700; font-family:'Times New Roman', serif;">Nadia Putri</h3>
          <p style="margin:0 0 8px 0; font-size:13px;"><b>Digital Product &amp; Analytics Enthusiast</b> — Menyajikan karya, studi kasus, dan proyek nyata untuk HR &amp; klien.</p>
          <div style="margin:0 0 8px 0;">
            <button type="button" onclick="togglePreviewDark()" style="font-family:sans-serif; font-size:11.5px; padding:2px 8px; margin-right:4px;">Dark Mode</button>
            <button type="button" onclick="triggerPreviewCopy()" style="font-family:sans-serif; font-size:11.5px; padding:2px 8px;">Salin Email</button>
          </div>
          <h4 style="margin:6px 0 4px 0; font-size:14px; font-family:'Times New Roman', serif;">Selected Projects</h4>
          <ul style="margin:0 0 8px 18px; padding:0; font-size:12.5px;">
            <li><b>Personal Portfolio</b> (Web) — Static HTML/CSS/JS live di Vercel.</li>
            <li><b>Sales Dashboard</b> (Data) — Analisis tren &amp; KPI interaktif.</li>
            <li><b>Product Landing</b> (Web) — Skor mobile 375px &amp; loading cepat.</li>
          </ul>
        </div>
        <div style="font-family:sans-serif; font-size:11px; color:${webStaticHint ? '#C5221F' : '#5F6368'}; background:${webStaticHint ? '#FCE8E6' : '#F8F9FA'}; border:1px dashed ${webStaticHint ? '#EA4335' : '#DADCE0'}; border-radius:6px; padding:6px 10px;">
          ${webStaticHint ? '<strong>Belum bereaksi!</strong> Tombol hanya tampil mentah karena <code>style.css</code> &amp; <code>script.js</code> belum aktif.' : '<em>Tampilan default browser tanpa CSS:</em> semua isi &amp; tombol ada, tapi masih hitam-putih polos.'}
        </div>
      </div>`;
    pill.className = 'pill blue';
    pill.textContent = 'Active: HTML Only';
    note.className = 'callout';
    note.innerHTML = '<strong>HTML Only:</strong> Semua teks, daftar proyek, &amp; tombol sudah ada di <code>index.html</code>, tapi masih polos tanpa layout.';
    _syncCards(['sc-w-html','sc-w-css','sc-w-js'], highlight ? 'sc-w-html' : null, 'sync-blue');
  } else {
    const isJs = webMode === 'js';
    const dk = isJs && webDark;
    const bgPage = dk ? '#111827' : '#F8FAFF';
    const bgNav = dk ? '#1F2937' : '#FFFFFF';
    const bgCard = dk ? '#1F2937' : '#FFFFFF';
    const bdCol = dk ? '#374151' : '#E2E8F0';
    const txtMain = dk ? '#F9FAFB' : '#111827';
    const txtSub = dk ? '#D1D5DB' : '#4B5563';
    const accent = dk ? '#60A5FA' : '#1A73E8';
    const visibleProjects = isJs && webFilter !== 'all'
      ? WEB_DEMO_PROJECTS.filter((p) => p.cat === webFilter)
      : WEB_DEMO_PROJECTS;

    const projHtml = visibleProjects.map((p) => {
      const cBg = dk ? p.bgD : p.bgL;
      const cCol = dk ? p.colD : p.colL;
      return `
        <div style="background:${bgCard}; border:1px solid ${bdCol}; border-radius:9px; padding:8px 9px; display:flex; flex-direction:column; justify-content:space-between; gap:5px; box-shadow:0 1px 3px rgba(0,0,0,${dk ? '0.25' : '0.04'});">
          <div>
            <span style="display:inline-block; font-size:8.6px; font-weight:700; padding:1px 6px; border-radius:999px; background:${cBg}; color:${cCol};">${p.badge}</span>
            <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:${txtMain}; margin-top:4px; line-height:1.25;">${p.title}</div>
            <div style="font-size:9.6px; color:${txtSub}; margin-top:2px; line-height:1.3;">${p.desc}</div>
          </div>
          <div style="font-family:var(--font-code); font-size:8.6px; font-weight:600; color:${accent};">${p.tag}</div>
        </div>`;
    }).join('');

    const filterBtns = [
      { k: 'all', lbl: 'Semua (3)' },
      { k: 'web', lbl: 'Web (2)' },
      { k: 'data', lbl: 'Data (1)' },
    ].map((f) => {
      const active = isJs ? webFilter === f.k : f.k === 'all';
      const bBg = active ? (isJs ? '#1A73E8' : '#E8EAED') : (dk ? '#374151' : '#FFFFFF');
      const bCol = active ? (isJs ? '#FFFFFF' : '#5F6368') : txtSub;
      const bBd = active ? (isJs ? '#1A73E8' : '#DADCE0') : bdCol;
      return `<button type="button" onclick="setPreviewFilter('${f.k}')" style="background:${bBg}; color:${bCol}; border:1px solid ${bBd}; border-radius:999px; padding:2px 8px; font-size:9.4px; font-weight:700; cursor:${isJs ? 'pointer' : 'not-allowed'};">${f.lbl}</button>`;
    }).join('');

    pv.style.background = bgPage;
    pv.style.borderColor = isJs ? (dk ? '#4B5563' : '#A8DAB5') : '#C6DAFC';
    pv.style.color = txtMain;
    pv.innerHTML = `
      ${_wbBrowserBar(isJs ? 'HTML + CSS + JS' : 'HTML + CSS', dk)}
      <div style="flex:1; display:flex; flex-direction:column; justify-content:space-between; background:${bgPage}; transition:all 0.25s; overflow:hidden;">
        <!-- Mini Website Navbar -->
        <div style="display:flex; align-items:center; justify-content:space-between; padding:7px 14px; background:${bgNav}; border-bottom:1px solid ${bdCol};">
          <div style="display:flex; align-items:center; gap:6px;">
            <span style="width:20px; height:20px; border-radius:6px; background:linear-gradient(135deg,#1A73E8,#34A853); color:#FFF; font-family:var(--font-title); font-size:9px; font-weight:700; display:grid; place-items:center;">NP</span>
            <span style="font-family:var(--font-title); font-size:11px; font-weight:700; color:${txtMain};">Nadia.dev</span>
          </div>
          <div style="display:flex; align-items:center; gap:10px; font-size:10px; color:${txtSub}; font-weight:600;">
            <span>About</span><span>Projects</span><span>Contact</span>
            <button type="button" onclick="togglePreviewDark()" style="background:${isJs ? (dk ? '#FBBC04' : '#202124') : '#E8EAED'}; color:${isJs ? (dk ? '#202124' : '#FFFFFF') : '#5F6368'}; border:none; border-radius:999px; padding:3px 9px; font-size:9.6px; font-weight:700; cursor:${isJs ? 'pointer' : 'not-allowed'};">${isJs ? (dk ? '&#9728; Light' : '&#9790; Dark') : '&#9790; Dark (Off)'}</button>
          </div>
        </div>

        <!-- Mini Hero Banner -->
        <div style="padding:11px 14px 8px 14px; display:flex; align-items:center; justify-content:space-between; gap:12px;">
          <div style="flex:1; min-width:0;">
            <span style="display:inline-block; font-size:8.8px; font-weight:700; padding:2px 7px; border-radius:999px; background:${dk ? '#143D2B' : '#E6F4EA'}; color:${dk ? '#86EFAC' : '#137333'};">&#9679; Open to Work</span>
            <div style="font-family:var(--font-title); font-size:16px; font-weight:700; color:${txtMain}; margin-top:3px; line-height:1.18;">Nadia Putri</div>
            <div style="font-size:10.6px; color:${accent}; font-weight:700;">Digital Product &amp; Analytics Enthusiast</div>
            <div style="font-size:10.2px; color:${txtSub}; margin-top:3px; line-height:1.35;">Menyajikan karya, studi kasus, &amp; proyek nyata secara rapi dan mudah diakses HR maupun klien.</div>
          </div>
          <div style="display:flex; flex-direction:column; align-items:flex-end; gap:6px; flex-shrink:0;">
            <div style="width:44px; height:44px; border-radius:50%; background:linear-gradient(135deg,#1A73E8,#34A853); color:#FFF; font-family:var(--font-title); font-size:14px; font-weight:700; display:grid; place-items:center; box-shadow:0 4px 10px rgba(26,115,232,0.22);">NP</div>
            <button type="button" onclick="triggerPreviewCopy()" style="background:${isJs ? (webCopied ? '#34A853' : '#1A73E8') : '#9AA0A6'}; color:#FFFFFF; border:none; border-radius:7px; padding:4px 9px; font-size:10px; font-weight:700; cursor:${isJs ? 'pointer' : 'not-allowed'}; white-space:nowrap;">${isJs ? (webCopied ? '&#10003; Email Disalin!' : '&#128203; Salin Email') : 'Salin Email (Static)'}</button>
          </div>
        </div>

        <!-- Mini Projects Section + Interactive Filter -->
        <div style="padding:0 14px 8px 14px; flex:1; display:flex; flex-direction:column; gap:6px; justify-content:center;">
          <div style="display:flex; align-items:center; justify-content:space-between; gap:8px;">
            <span style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:${txtMain};">Selected Projects</span>
            <div style="display:flex; gap:4px;">${filterBtns}</div>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:7px; min-height:86px;">
            ${projHtml}
          </div>
        </div>

        <!-- Mini Footer / Live Feedback Toast Bar -->
        <div style="padding:5.5px 14px; background:${webCopied ? '#137333' : (webStaticHint && !isJs ? '#FCE8E6' : bgNav)}; border-top:1px solid ${bdCol}; display:flex; align-items:center; justify-content:space-between; font-size:9.6px; color:${webCopied ? '#FFFFFF' : (webStaticHint && !isJs ? '#C5221F' : txtSub)}; transition:all 0.2s;">
          ${webCopied
            ? '<strong>&#10003; nadia.putri@email.com berhasil disalin ke clipboard!</strong><span>JS Event Active</span>'
            : (webStaticHint && !isJs
              ? '<strong>&#9888; Mode CSS-only: tombol masih statis! Klik "+ JS Full" di kiri untuk mengaktifkan interaksi.</strong><span>Static</span>'
              : `<span>nadia.putri@email.com &middot; LinkedIn &middot; GitHub</span><span style="font-weight:700; color:${isJs ? '#34A853' : '#5F6368'};">${isJs ? (dk ? 'Dark Mode On' : 'Interactive Ready &#10003;') : 'Visual Only (Static)'}</span>`)}
        </div>
      </div>`;

    if (!isJs) {
      pill.className = 'pill red';
      pill.textContent = 'Active: HTML + CSS';
      note.className = 'callout red';
      note.innerHTML = '<strong>HTML + CSS:</strong> Langsung berubah jadi website portfolio modern (navbar, hero, kartu proyek) &mdash; tapi tombol &amp; filter masih statis!';
      _syncCards(['sc-w-html','sc-w-css','sc-w-js'], highlight ? 'sc-w-css' : null, 'sync-red');
    } else {
      pill.className = 'pill green';
      pill.textContent = 'Active: HTML + CSS + JS';
      note.className = 'callout green';
      note.innerHTML = '<strong>HTML + CSS + JS Lengkap:</strong> Coba klik <strong>&#9790; Dark</strong>, tab <strong>Web / Data</strong>, &amp; <strong>Salin Email</strong> di browser atas &mdash; semua langsung hidup!';
      _syncCards(['sc-w-html','sc-w-css','sc-w-js'], highlight ? 'sc-w-js' : null, 'sync-green');
    }
  }
}

// ============================================================================
// SIM #2 (S10): BREAKDOWN 7 ESSENTIAL SECTIONS + LIVE SCREENSHOTS + RED ARROWS
// ============================================================================
const SEC_DATA = [
  {
    title: '1. Hero Section',
    pill: 'Section 1 / 7 · 10 Detik Pertama',
    views: [
      {
        label: 'Hero',
        img: 'assets/P01/ref_haerul_hero.png',
        url: '&#128274; muhammadhaerul.tech/#hero',
        cropHero: true,
        stageW: 416,
        vbH: 338,
        ann: [
          { box: [241, 59, 114, 18], pill: [-78, 56, 134, 24], label: '1 · Peran Spesifik', path: 'M 58 68 L 235 68' },
          { box: [128, 83, 336, 97], pill: [534, 48, 134, 24], label: '2 · Tagline Kuat', path: 'M 532 61 Q 495 65 469 94' },
          { box: [250, 182, 98, 51], pill: [524, 195, 144, 24], label: '3 · CTA & Sosial', path: 'M 522 207 L 354 207' },
          { box: [128, 241, 338, 55], pill: [-78, 256, 126, 24], label: '4 · Bukti Jujur', path: 'M 50 268 L 122 268' },
        ],
      },
    ],
    why: '<strong>Kenapa penting:</strong> Bagian pertama yang dilihat HR dalam 10 detik pertama — menentukan apakah mereka lanjut scroll.',
    doTxt: '<strong>Wajib ada:</strong> Nama, role/target karier, tagline kuat, &amp; button <em>View Projects</em>.',
    avoid: '<strong>Hindari:</strong> Paragraf panjang 10 baris atau salam klise <em>"Welcome to my web"</em>.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Buat Hero section 1 layar penuh berisi nama, target karier, tagline 1 kalimat, CTA button View Projects, &amp; social icons."</em>',
  },
  {
    title: '2. Profile (Ringkasan Diri)',
    pill: 'Section 2 / 7 · Singkat & Padat',
    views: [
      {
        label: 'Profile',
        img: 'assets/P01/ref_haerul_about.png',
        url: '&#128274; muhammadhaerul.tech/#about',
        stageW: 440,
        vbH: 319,
        ann: [
          { box: [41, 73, 164, 171], pill: [104, 16, 108, 24], label: '1 · Foto Rapi', path: 'M 156 42 L 156 68' },
          { box: [224, 55, 284, 53], pill: [536, 69, 132, 24], label: '2 · Spesialisasi', path: 'M 534 81 L 513 81' },
          { box: [224, 117, 332, 155], pill: [576, 180, 100, 24], label: '3 · Bio Ringkas', path: 'M 574 192 L 560 192' },
          { box: [224, 279, 334, 37], pill: [576, 285, 100, 24], label: '4 · Kotak Misi', path: 'M 574 297 L 562 297' },
        ],
      },
    ],
    why: '<strong>Kenapa penting:</strong> Memberi gambaran cepat latar belakang, spesialisasi, misi kerja, dan peran yang kamu tuju.',
    doTxt: '<strong>Wajib ada:</strong> Foto rapi + 2–3 paragraf ringkas (keahlian inti, fokus, &amp; target karier).',
    avoid: '<strong>Hindari:</strong> Cerita panjang dari SD sampai sekarang atau menempel teks CV mentah.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Ringkas biodata saya menjadi 3 kalimat profesional + mission callout card di section Profile."</em>',
  },
  {
    title: '3. Educations (Riwayat Pendidikan)',
    pill: 'Section 3 / 7 · Dasar Akademik',
    views: [
      {
        label: 'Educations',
        img: 'assets/P01/ref_haerul_education.png',
        url: '&#128274; muhammadhaerul.tech/#education',
        stageW: 440,
        vbH: 319,
        ann: [
          { box: [60, 180, 224, 46], pill: [-76, 191, 114, 24], label: '1 · Gelar & Kampus', path: 'M 40 203 L 56 203' },
          { box: [60, 242, 288, 75], pill: [-76, 268, 114, 24], label: '2 · Fokus & Skripsi', path: 'M 40 280 L 56 280' },
          { box: [378, 179, 120, 108], pill: [534, 220, 134, 24], label: '3 · IPK & Prestasi', path: 'M 532 232 L 502 232' },
        ],
      },
    ],
    why: '<strong>Kenapa penting:</strong> Menunjukkan fondasi akademik, bidang spesialisasi, tugas akhir, dan prestasi belajarmu.',
    doTxt: '<strong>Wajib ada:</strong> Jurusan/gelar, kampus, tahun lulus, fokus/skripsi, &amp; highlight prestasi (jika kuat).',
    avoid: '<strong>Hindari:</strong> Mencantumkan TK/SD/SMP atau daftar seluruh mata kuliah tanpa konteks.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Buat Education card rapi berisi gelar, kampus, periode, topik skripsi, &amp; highlight prestasi utama."</em>',
  },
  {
    title: '4. Experiences (Pengalaman Kerja & Organisasi)',
    pill: 'Section 4 / 7 · Rekam Jejak',
    views: [
      {
        label: 'Experiences',
        img: 'assets/P01/ref_haerul_experience.png',
        url: '&#128274; muhammadhaerul.tech/#experience',
        stageW: 440,
        vbH: 319,
        ann: [
          { box: [39, 116, 14, 178], pill: [-76, 190, 96, 24], label: '1 · Timeline', path: 'M 22 202 L 35 202' },
          { box: [72, 129, 214, 33], pill: [294, 92, 138, 24], label: '2 · Peran & Instansi', path: 'M 292 104 Q 266 108 256 124' },
          { box: [469, 131, 78, 20], pill: [446, 82, 138, 24], label: '3 · Periode Terbaru', path: 'M 510 108 L 510 126' },
          { box: [72, 166, 470, 59], pill: [570, 184, 106, 24], label: '4 · Dampak Utama', path: 'M 568 196 L 547 196' },
        ],
      },
    ],
    why: '<strong>Kenapa penting:</strong> Membuktikan rekam jejak nyata dari kerja, magang, freelance, maupun organisasi kampus.',
    doTxt: '<strong>Wajib ada:</strong> Timeline terbaru di atas: peran, organisasi, periode, &amp; dampak utama.',
    avoid: '<strong>Hindari:</strong> Hanya menyalin daftar jobdesc pasif tanpa menjelaskan hasil kontribusimu.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Susun pengalaman kerja &amp; magang saya dalam timeline vertikal ringkas (terbaru di atas) fokus pada dampak."</em>',
  },
  {
    title: '5. Skills & Projects (★ Bukti Utama)',
    pill: 'Section 5 / 7 · Bukti Nyata',
    views: [
      {
        label: 'Skills',
        img: 'assets/P01/ref_haerul_skills.png',
        url: '&#128274; muhammadhaerul.tech/#skills',
        stageW: 440,
        vbH: 319,
        ann: [
          { box: [44, 113, 514, 26], pill: [436, 62, 140, 24], label: '1 · Filter Kategori', path: 'M 506 88 L 506 108' },
          { box: [392, 151, 166, 123], pill: [576, 198, 102, 24], label: '2 · Per Kategori', path: 'M 574 210 L 562 210' },
          { box: [50, 196, 146, 70], pill: [-76, 219, 104, 24], label: '3 · Tanpa Bar %', path: 'M 30 231 L 46 231' },
        ],
      },
      {
        label: 'Projects',
        img: 'assets/P01/ref_haerul_projects.png',
        url: '&#128274; muhammadhaerul.tech/#projects',
        stageW: 440,
        vbH: 319,
        ann: [
          { box: [45, 135, 512, 25], pill: [442, 82, 132, 24], label: '1 · Filter Proyek', path: 'M 508 108 L 508 130' },
          { box: [42, 172, 165, 97], pill: [-76, 208, 100, 24], label: '2 · Video Demo', path: 'M 26 220 L 38 220' },
          { box: [393, 271, 163, 45], pill: [574, 281, 104, 24], label: '3 · Judul & Info', path: 'M 572 293 L 560 293' },
        ],
      },
    ],
    why: '<strong>Kenapa penting:</strong> Bukti paling kuat bahwa kamu punya keahlian relevan sekaligus mampu mengeksekusi proyek nyata.',
    doTxt: '<strong>Wajib ada:</strong> Skill dikelompokkan per category card (tanpa %) + min. 2–3 featured projects lengkap preview/demo.',
    avoid: '<strong>Hindari:</strong> Percentage progress bar subjektif (<em>"Excel 95%"</em>), angka karangan, atau bocoran data rahasia kantor.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Buat section Skills per category card tanpa progress bar % diikuti 3 Featured Project cards lengkap tech badge &amp; button Demo."</em>',
  },
  {
    title: '6. Awards & Certifications (Kredibilitas)',
    pill: 'Section 6 / 7 · Validasi Eksternal',
    views: [
      {
        label: 'Awards',
        img: 'assets/P01/ref_haerul_awards.png',
        url: '&#128274; muhammadhaerul.tech/#awards',
        stageW: 440,
        vbH: 319,
        ann: [
          { box: [51, 170, 147, 98], pill: [-78, 206, 108, 24], label: '1 · Bukti Asli', path: 'M 32 218 L 47 218' },
          { box: [221, 165, 158, 148], pill: [424, 110, 146, 24], label: '2 · Kurasi Terbaik', path: 'M 422 122 Q 368 126 345 161' },
          { box: [400, 273, 152, 42], pill: [572, 282, 108, 24], label: '3 · Judul & Tahun', path: 'M 570 294 L 556 294' },
        ],
      },
      {
        label: 'Certifications',
        img: 'assets/P01/ref_haerul_certifications.png',
        url: '&#128274; muhammadhaerul.tech/#certifications',
        stageW: 440,
        vbH: 319,
        ann: [
          { box: [45, 163, 506, 26], pill: [428, 114, 144, 24], label: '1 · Filter Sertifikat', path: 'M 500 140 L 500 159' },
          { box: [51, 211, 148, 45], pill: [-78, 221, 110, 24], label: '2 · Penerbit & Tgl', path: 'M 34 233 L 47 233' },
          { box: [403, 261, 146, 56], pill: [570, 277, 110, 24], label: '3 · Preview Bukti', path: 'M 568 289 L 553 289' },
        ],
      },
    ],
    why: '<strong>Kenapa penting:</strong> Validasi dari pihak ketiga (kompetisi, beasiswa, lembaga resmi) yang langsung menaikkan kepercayaan HR.',
    doTxt: '<strong>Wajib ada:</strong> Pilih penghargaan &amp; sertifikasi paling relevan, cantumkan penerbit, tahun, &amp; bukti/link verifikasi.',
    avoid: '<strong>Hindari:</strong> Memajang 20 gambar sertifikat webinar umum sekaligus yang membuat halaman berat &amp; tidak fokus.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Tampilkan 3–6 Awards &amp; Certifications cards paling relevan berisi judul, penerbit, tahun, &amp; button lihat bukti."</em>',
  },
  {
    title: '7. Contact & Closing CTA',
    pill: 'Section 7 / 7 · Konversi 1-Klik',
    views: [
      {
        label: 'Contact',
        img: 'assets/P01/ref_haerul_contact.png',
        url: '&#128274; muhammadhaerul.tech/#contact',
        stageW: 440,
        vbH: 319,
        ann: [
          { box: [40, 60, 156, 49], pill: [186, 28, 126, 24], label: '1 · Ajakan Ramah', path: 'M 220 54 Q 212 72 200 76' },
          { box: [40, 182, 258, 24], pill: [-78, 182, 98, 24], label: '2 · Salin Email', path: 'M 22 194 L 36 194' },
          { box: [40, 218, 258, 48], pill: [-78, 230, 98, 24], label: '3 · Sosial Link', path: 'M 22 242 L 36 242' },
          { box: [326, 38, 232, 232], pill: [576, 142, 102, 24], label: '4 · Form Pesan', path: 'M 574 154 L 562 154' },
        ],
      },
    ],
    why: '<strong>Kenapa penting:</strong> Memudahkan HR atau klien menghubungimu dalam 1 klik begitu mereka tertarik dengan karyamu.',
    doTxt: '<strong>Wajib ada:</strong> Ajakan ramah (<em>Let\'s Connect</em>), button <strong>Copy Email</strong>, LinkedIn, &amp; GitHub.',
    avoid: '<strong>Hindari:</strong> Alamat rumah lengkap, NIK/KTM, password, atau nomor pribadi rawan spam.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Buat section Contact bersih dengan button Copy Email otomatis + link LinkedIn &amp; GitHub."</em>',
  },
];
let secIdx = 0;
let secSubIdx = 0;

function renderSecAnn(svgEl, annList, vbH) {
  if (!svgEl) return;
  svgEl.setAttribute('viewBox', '0 0 600 ' + (vbH || 319));
  let html = '<defs><marker id="secRedArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.2" markerHeight="5.2" orient="auto-start-reverse"><path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="#EA4335"/></marker></defs>';
  (annList || []).forEach((a) => {
    const [bx, by, bw, bh] = a.box;
    const [px, py, pw, ph] = a.pill;
    const tx = px + pw / 2;
    const ty = py + ph / 2 + 3.8;
    html += '<g>'
      + '<rect x="' + bx + '" y="' + by + '" width="' + bw + '" height="' + bh + '" rx="6" fill="rgba(234,67,53,0.06)" stroke="#EA4335" stroke-width="2" stroke-dasharray="5 3"/>'
      + '<path d="' + a.path + '" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity="0.9"/>'
      + '<path d="' + a.path + '" fill="none" stroke="#EA4335" stroke-width="2.6" stroke-linecap="round" marker-end="url(#secRedArr)"/>'
      + '<rect x="' + px + '" y="' + py + '" width="' + pw + '" height="' + ph + '" rx="12" fill="#EA4335" stroke="#FFFFFF" stroke-width="1.6"/>'
      + '<text x="' + tx + '" y="' + ty + '" text-anchor="middle" font-family="Poppins, sans-serif" font-size="10.4" font-weight="700" fill="#FFFFFF">' + a.label + '</text>'
      + '</g>';
  });
  svgEl.innerHTML = html;
}

function renderSecView() {
  const s = SEC_DATA[secIdx];
  if (!s) return;
  const views = s.views || [];
  const v = views[secSubIdx] || views[0];
  const stage = document.getElementById('sec-ss-stage');
  const img = document.getElementById('sec-ss-img');
  const annSvg = document.getElementById('sec-ss-ann');
  const url = document.getElementById('sec-ss-url');
  const subtabs = document.getElementById('sec-subtabs');
  if (stage && v && v.stageW) stage.style.width = v.stageW + 'px';
  if (img && v && v.img) {
    img.src = v.img;
    img.alt = 'Sample nyata ' + s.title + ' dari muhammadhaerul.tech';
    img.style.width = '100%';
    img.style.height = '100%';
    img.style.objectFit = 'fill';
    img.style.clipPath = v.cropHero ? 'inset(0 1.2% 0 0)' : 'none';
  }
  if (v) renderSecAnn(annSvg, v.ann, v.vbH);
  if (url && v && v.url) url.innerHTML = v.url;
  if (subtabs) {
    if (views.length > 1) {
      subtabs.innerHTML = views.map((vw, k) => {
        const active = k === secSubIdx;
        return '<button type="button" onclick="setSecSubIdx(' + k + ')" style="font-family:var(--font-title); font-size:9px; font-weight:700; padding:1.5px 8px; border-radius:999px; cursor:pointer; border:1px solid '
          + (active ? '#1A73E8' : '#DADCE0') + '; background:' + (active ? '#1A73E8' : '#FFFFFF') + '; color:' + (active ? '#FFFFFF' : '#5F6368') + ';">' + vw.label + '</button>';
      }).join('');
    } else {
      subtabs.innerHTML = '<span style="font-size:9px; font-weight:700; color:#174EA6; background:#E8F0FE; border-radius:999px; padding:1px 7px;">Sample Nyata</span>';
    }
  }
}

function setSecSubIdx(k) {
  secSubIdx = k;
  renderSecView();
}

function setSecIdx(i) {
  secIdx = i;
  secSubIdx = 0;
  const s = SEC_DATA[secIdx];
  const t = document.getElementById('sec-title');
  if (!t || !s) return;
  t.textContent = s.title;
  document.getElementById('sec-pill').textContent = s.pill;
  renderSecView();
  document.getElementById('sec-why').innerHTML = s.why;
  document.getElementById('sec-do').innerHTML = s.doTxt;
  document.getElementById('sec-avoid').innerHTML = s.avoid;
  const pr = document.getElementById('sec-prompt');
  if (pr) pr.innerHTML = s.prompt || '';
  for (let k = 0; k < SEC_DATA.length; k++) {
    const b = document.getElementById('wf-' + k);
    if (b) b.classList.toggle('active', k === secIdx);
  }
}

// ============================================================================
// SIM #3 (S12): PROMPT LAB — WEAK VS 7-PHASE WIZARD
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
      <div style="border:1.5px solid #F6AEA9; border-radius:10px; overflow:hidden; background:#FFFFFF;">
        <div style="background:#FCE8E6; padding:5px 10px; display:flex; align-items:center; justify-content:space-between; font-family:var(--font-code); font-size:9.5px; color:#C5221F; font-weight:700;">
          <span>&#9888; preview-asal.html (Tanpa Persetujuan)</span>
          <span>Status: Perlu Rombak!</span>
        </div>
        <div style="padding:12px 14px; display:flex; flex-direction:column; gap:10px;">
          <div style="background:#3B0764; color:#F5D0FE; border-radius:9px; padding:12px 14px; text-align:center;">
            <div style="font-size:14.5px; font-weight:700;">WELCOME TO JOHN DOE PORTFOLIO!!</div>
            <div style="font-size:11px; opacity:0.88; margin-top:3px;">Lorem ipsum dolor sit amet &middot; 999+ Happy Clients (Data Palsu!)</div>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
            <div style="background:#FFF8F7; border:1px dashed #EA4335; border-radius:8px; padding:9px 10px; font-size:11px; color:#5F6368;">
              <strong style="color:#C5221F;">Tanpa Cek Desain</strong><br/>AI menebak warna acak &amp; menulis teks karangan!
            </div>
            <div style="background:#FFF8F7; border:1px dashed #EA4335; border-radius:8px; padding:9px 10px; font-size:11px; color:#5F6368;">
              <strong style="color:#C5221F;">Sulit Online</strong><br/>Sering memakai React/npm sehingga pemula bingung deploy!
            </div>
          </div>
          <div style="font-size:11.4px; color:#C5221F; font-weight:600;">&#10005; Banyak buang waktu revisi ulang karena melewatkan Phase 1–3!</div>
        </div>
      </div>`;
    ['20%', '40%', '30%', '35%'].forEach((v, i) => {
      const k = document.getElementById('pl-k' + (i + 1));
      if (k) { k.textContent = v; k.style.color = '#C5221F'; }
    });
    _syncCards(['sc-pr-weak','sc-pr-strong'], highlight ? 'sc-pr-weak' : null, 'sync-red');
  } else {
    pill.className = 'pill green';
    pill.textContent = 'Quality Score: 96 / 100';
    pv.style.borderColor = '#A8DAB5';
    pv.style.background = '#F8FBF9';
    pv.innerHTML = `
      <div style="border:1.5px solid #A8DAB5; border-radius:10px; overflow:hidden; background:#FFFFFF;">
        <div style="background:#E6F4EA; padding:5px 10px; display:flex; align-items:center; justify-content:space-between; font-family:var(--font-code); font-size:9.5px; color:#137333; font-weight:700;">
          <span>&#128274; https://yourname.vercel.app</span>
          <span>Desain Disetujui (APPROVE) &#10003;</span>
        </div>
        <div style="padding:12px 14px; display:flex; flex-direction:column; gap:10px;">
          <div style="background:#E8F0FE; border-radius:9px; padding:11px 13px; display:flex; justify-content:space-between; align-items:center; gap:10px;">
            <div>
              <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Nadia Putri &mdash; Digital Product &amp; Analytics</div>
              <div style="font-size:11px; color:#3C4043; margin-top:2px;">100% Data Asli dari Formulir Phase 2 &middot; Tanpa Lorem Ipsum!</div>
            </div>
            <span style="background:#202124; color:#FFF; font-size:10px; font-weight:700; padding:6px 10px; border-radius:999px; white-space:nowrap;">View Projects</span>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:7px;">
            <div style="background:#F8F9FA; border:1px solid #C6DAFC; border-radius:8px; padding:8px 9px; font-size:10.3px;"><strong style="color:#174EA6;">Website Portfolio</strong><br/>HTML/CSS/JS + Vercel</div>
            <div style="background:#F8F9FA; border:1px solid #A8DAB5; border-radius:8px; padding:8px 9px; font-size:10.3px;"><strong style="color:#137333;">Studi Kasus</strong><br/>Format P &rarr; A &rarr; R</div>
            <div style="background:#F8F9FA; border:1px solid #FDE293; border-radius:8px; padding:8px 9px; font-size:10.3px;"><strong style="color:#B06000;">Proyek &amp; Riset</strong><br/>Link Demo + HP 375px</div>
          </div>
          <div style="font-size:11.4px; color:#137333; font-weight:600;">&#10003; Pure HTML/CSS/JS, rapi di HP, &amp; langsung siap publish di GitHub + Vercel!</div>
        </div>
      </div>`;
    ['98%', '95%', '96%', '95%'].forEach((v, i) => {
      const k = document.getElementById('pl-k' + (i + 1));
      if (k) { k.textContent = v; k.style.color = '#137333'; }
    });
    _syncCards(['sc-pr-weak','sc-pr-strong'], highlight ? 'sc-pr-strong' : null, 'sync-green');
  }
}

// ============================================================================
// SIM #4 (S16): ZERO-CODING DEBUGGING LAB
// ============================================================================
const DBG_CASES = [
  {
    title: 'Case 1: Mobile Horizontal Overflow (375px)',
    col: 'sync-red',
    before: 'Grid 3 kolom dipaksa muat di layar sempit HP &rarr; teks terpotong &amp; horizontal overflow.',
    after: 'Pada layar HP semua card otomatis menumpuk rapi dalam 1-column grid tanpa horizontal overflow.',
    prompt: 'Di layar HP 375px, project card & header navbar masih horizontal overflow.\nPerbaiki style.css agar di mobile semua grid menjadi 1 kolom,\npadding 16px, dan 0 horizontal overflow.\nJangan ubah color & teks Hero section yang sudah disetujui.',
    target: '<code>style.css</code> (@media max-width: 768px)',
    lock: 'Hero section &amp; approved color',
    tip: '<strong>Tips:</strong> Ambil screenshot mode <code>F12 &rarr; 375px</code> lalu tempel langsung bersama prompt di atas!',
  },
  {
    title: 'Case 2: Profile Photo Tidak Muncul / Gepeng',
    col: 'sync-yellow',
    before: 'HTML memakai path lokal <code>C:\\Users\\...</code> atau gambar ditarik paksa sehingga wajah terlihat gepeng.',
    after: 'Memakai path relatif <code>assets/foto.jpg</code> dengan <code>object-fit: cover</code> &amp; fallback initial avatar.',
    prompt: 'Foto profil terlihat gepeng / tidak muncul saat dibuka.\nGanti src menjadi path relatif "assets/foto.jpg" (huruf kecil semua),\nset bulat dengan object-fit: cover & object-position: top,\ndan tambahkan fallback initial avatar jika foto gagal dimuat.',
    target: '<code>index.html</code> + <code>style.css</code> (Avatar)',
    lock: 'Card layout &amp; text bio',
    tip: '<strong>Cek Folder:</strong> Pastikan file di <code>portfolio/assets/</code> tepat bernama <code>foto.jpg</code> (bukan <code>Foto.JPG</code>).',
  },
  {
    title: 'Case 3: Kontras Teks Terlalu Pudar',
    col: 'sync-blue',
    before: 'Teks abu-abu muda (<code>#AAAAAA</code>) di atas latar terang menyulitkan mata pembaca di layar HP.',
    after: 'Warna teks utama gelap tajam (#202124) &amp; teks sekunder nyaman dibaca di Light maupun Dark Mode.',
    prompt: 'Beberapa teks deskripsi dan button terasa terlalu pudar.\nPerbaiki warna teks di style.css agar kontrasnya tajam dan nyaman dibaca\ndi Light maupun Dark Mode.\nJangan ubah struktur HTML dan urutan section.',
    target: '<code>style.css</code> (Color tokens)',
    lock: 'Struktur HTML &amp; urutan section',
    tip: '<strong>Tips Cepat:</strong> Pastikan semua teks langsung terbaca jelas tanpa harus menyipitkan mata di layar HP!',
  },
  {
    title: 'Case 4: Tambah Dark Mode & Copy Email Button',
    col: 'sync-green',
    before: 'Website masih 100% statis — belum ada toggle theme maupun konfirmasi Copy Email.',
    after: 'Tersedia toggle <strong>Dark/Light Mode</strong> &amp; button <strong>Copy Email</strong> ber-toast notif 2 detik!',
    prompt: 'Tambahkan 2 fitur JavaScript di script.js tanpa mengubah layout:\n1) Dark/Light Mode toggle button di Header Navbar.\n2) Button "Copy Email" di section Contact yang menyalin email ke clipboard\n   lalu menampilkan label "Email Copied!" selama 2 detik.',
    target: '<code>script.js</code> (Event listeners)',
    lock: 'Existing layout &amp; responsive grid',
    tip: '<strong>Aturan Emas:</strong> Tambahkan fitur ekstra setelah layout &amp; tampilan HP 375px sudah 100% beres!',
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
  const tg = document.getElementById('dbg-target');
  const lk = document.getElementById('dbg-lock');
  if (tg && c.target) tg.innerHTML = c.target;
  if (lk && c.lock) lk.innerHTML = c.lock;
  document.getElementById('dbg-tip').innerHTML = c.tip;
  _syncCards(['sc-db-0','sc-db-1','sc-db-2','sc-db-3'], highlight ? ('sc-db-' + idx) : null, c.col);
}

// ============================================================================
// SIM #5 (S17): RESPONSIVE DESIGN SIMULATOR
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

  const cons = document.getElementById('rp-console');
  if (mode === 'desk') {
    frame.style.maxWidth = '520px';
    grid.style.gridTemplateColumns = 'repeat(3, 1fr)';
    nav.textContent = 'Profile · Skills · Projects · Contact';
    pill.className = 'pill blue';
    pill.textContent = 'Laptop · 1280px (3-Col Grid)';
    if (cons) cons.innerHTML = '&#10003; 0 Errors &middot; Overflow: 0px &middot; Laptop 1280px';
    note.style.color = '#1A73E8';
    note.innerHTML = '&#10003; Di Laptop 1280px, 3 project card berjajar lapang dalam 3-column grid dengan header navbar lengkap.';
  } else if (mode === 'tab') {
    frame.style.maxWidth = '360px';
    grid.style.gridTemplateColumns = 'repeat(2, 1fr)';
    nav.textContent = 'Profile · Projects · Contact';
    pill.className = 'pill yellow';
    pill.textContent = 'iPad · 768px (2-Col Grid)';
    if (cons) cons.innerHTML = '&#10003; 0 Errors &middot; Overflow: 0px &middot; iPad 768px';
    note.style.color = '#B06000';
    note.innerHTML = '&#10003; Di iPad 768px, card otomatis menyusun ulang menjadi 2-column grid agar tetap nyaman disentuh &amp; dibaca.';
  } else {
    frame.style.maxWidth = '215px';
    grid.style.gridTemplateColumns = '1fr';
    nav.textContent = '☰ Menu';
    pill.className = 'pill green';
    pill.textContent = 'Mobile · 375px (PWA App-Like)';
    if (cons) cons.innerHTML = '&#10003; 0 Errors &middot; Overflow: 0px &middot; Mobile 375px · PWA OK';
    note.style.color = '#137333';
    note.innerHTML = '&#10003; Di Mobile 375px, header jadi ringkas, card menumpuk 1-column, &amp; siap Add to Home Screen (PWA)!';
  }
}

// ============================================================================
// MICRO-INTERACTIONS (S04 7-Phase Interactive Tour, S16 APPROVE Gate, S23 6-Point Checklist)
// ============================================================================
const INTRO_PHASE_DATA = [
  { role: 'KAMU MEMILIH', cls: 'pill blue', out: 'Output: Style & Color', grp: 1, tip: '<strong>Phase 1 — Design Selection:</strong> AI menuntunmu memilih style, color, &amp; layout bertahap sebelum menulis kode.' },
  { role: 'DATA ASLIMU', cls: 'pill red', out: 'Output: Formulir A–C', grp: 1, tip: '<strong>Phase 2 — Isi Data Asli:</strong> Isi Formulir Data Portofolio dengan biodata &amp; proyek asli — 0 Lorem Ipsum!' },
  { role: 'CEK & SETUJUI', cls: 'pill yellow', out: 'Output: APPROVE ✓', grp: 2, tip: '<strong>Phase 3 — APPROVE:</strong> Cek ringkasan rancangan AI. Ketik <code>APPROVE</code> untuk lanjut atau <code>REVISE</code>!' },
  { role: 'GEN AI BUILD', cls: 'pill blue', out: 'Output: 3 File Static', grp: 3, tip: '<strong>Phase 4 — AI Build:</strong> AI menulis <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> murni tanpa framework rumit.' },
  { role: 'CEK DI BROWSER', cls: 'pill green', out: 'Output: Mulus HP 375px', grp: 3, tip: '<strong>Phase 5 — Cek &amp; Rapikan:</strong> Uji layar HP <code>375px</code> + Console 0 error &amp; perbaiki 1 fokus per prompt.' },
  { role: 'SIMPAN CLOUD', cls: 'pill dark', out: 'Output: Repo GitHub', grp: 3, tip: '<strong>Phase 6 — Simpan GitHub:</strong> Pastikan 0 data rahasia, lalu upload file proyek aman ke repositori GitHub.' },
  { role: 'ONLINE GRATIS', cls: 'pill green', out: 'Output: Live HTTPS ✓', grp: 3, tip: '<strong>Phase 7 — Vercel Live:</strong> Import repo GitHub (Preset <code>Other</code>, Build kosong) &rarr; URL HTTPS aktif 24 jam!' },
];
let introPhaseIdx = 0;

function selectIntroPhase(idx, highlightSvg = true) {
  introPhaseIdx = idx;
  const d = INTRO_PHASE_DATA[idx];
  if (!d) return;
  const tip = document.getElementById('s03-phase-tip');
  const rp = document.getElementById('s03-role-pill');
  const op = document.getElementById('s03-out-pill');
  if (tip) tip.innerHTML = d.tip;
  if (rp) { rp.className = d.cls; rp.textContent = d.role; }
  if (op) op.textContent = d.out;
  for (let i = 0; i < 7; i++) {
    const c = document.getElementById('s03-p' + i);
    if (c) c.classList.toggle('is-active', i === idx);
  }
  // Sync highlight inside right Design Wizard SVG diagram (per-group + per-phase 1..7!)
  for (let g = 1; g <= 3; g++) {
    const el = document.getElementById('s04-svg-g' + g);
    if (!el) continue;
    el.style.opacity = (!highlightSvg || g === d.grp) ? '1' : '0.38';
  }
  const subIds = ['s04-svg-p1', 's04-svg-p2', null, 's04-svg-p4', 's04-svg-p5', 's04-svg-p6', 's04-svg-p7'];
  subIds.forEach((id, sIdx) => {
    if (!id) return;
    const el = document.getElementById(id);
    if (!el) return;
    const sameGroup = INTRO_PHASE_DATA[sIdx].grp === d.grp;
    el.style.opacity = (!highlightSvg || !sameGroup || sIdx === idx) ? '1' : '0.42';
  });
}

const ARCH_STEPS = [
  {
    url: 'file:///portfolio/index.html',
    urlBg: '#E8F0FE', urlCol: '#174EA6', urlBd: '#C6DAFC',
    calloutCls: 'callout', badgeCls: 'pill blue', badge: 'TAHAP 1 / 4 · LAPTOP',
    btnCls: '',
    tip: '<strong>1. Folder di Laptop:</strong> Semua file hasil AI (<code>index.html</code>, <code>style.css</code>, <code>script.js</code>, &amp; <code>assets/</code>) tersimpan rapi dalam 1 folder ringan (&lt;2 MB).',
  },
  {
    url: 'Chrome Preview · HP 375px OK',
    urlBg: '#F1F3F4', urlCol: '#202124', urlBd: '#DADCE0',
    calloutCls: 'callout', badgeCls: 'pill dark', badge: 'TAHAP 2 / 4 · BROWSER',
    btnCls: '',
    tip: '<strong>2. Browser Lokal:</strong> Cukup klik-ganda <code>index.html</code> — Chrome/Edge langsung merender tampilan Laptop &amp; HP 375px tanpa perlu install server!',
  },
  {
    url: 'github.com/yourname/portfolio (main)',
    urlBg: '#FEF7E0', urlCol: '#B06000', urlBd: '#FDE293',
    calloutCls: 'callout yellow', badgeCls: 'pill yellow', badge: 'TAHAP 3 / 4 · GITHUB',
    btnCls: '',
    tip: '<strong>3. Simpan di GitHub:</strong> Upload folder ke repositori publik via Drag &amp; Drop atau Push — riwayat versi v1.0 &rarr; v1.2 tersimpan aman 100% gratis!',
  },
  {
    url: '&#128274; yourname.vercel.app · LIVE!',
    urlBg: '#E6F4EA', urlCol: '#137333', urlBd: '#A8DAB5',
    calloutCls: 'callout green', badgeCls: 'pill green', badge: 'TAHAP 4 / 4 · LIVE HTTPS',
    btnCls: 'green',
    tip: '<strong>4. Vercel Live (Auto-Deploy 30 dtk):</strong> Import repo GitHub (Preset <code>Other</code>, Build kosong) &rarr; link HTTPS aktif 24 jam siap pajang di CV &amp; LinkedIn!',
  },
];
let archStepIdx = 0;

function selectArchStep(idx, focusSvg = true) {
  archStepIdx = idx;
  const d = ARCH_STEPS[idx];
  if (!d) return;
  const urlPill = document.getElementById('arch-url-pill');
  const tipBox = document.getElementById('arch-live-tip');
  const tipText = document.getElementById('arch-tip-text');
  const tipBadge = document.getElementById('arch-tip-badge');
  if (urlPill) {
    urlPill.innerHTML = d.url;
    urlPill.style.background = d.urlBg;
    urlPill.style.color = d.urlCol;
    urlPill.style.borderColor = d.urlBd;
  }
  if (tipBox) tipBox.className = d.calloutCls;
  if (tipText) tipText.innerHTML = d.tip;
  if (tipBadge) { tipBadge.className = d.badgeCls; tipBadge.textContent = d.badge; }
  for (let i = 0; i < 4; i++) {
    const t = document.getElementById('arch-tab-' + i);
    if (t) t.className = 'btn-ui ' + (focusSvg && i === idx ? (i === 3 ? 'green' : '') : 'outline');
    const sg = document.getElementById('arch-s' + i);
    if (sg) sg.style.opacity = (!focusSvg || i === idx) ? '1' : '0.38';
  }
  for (let c = 0; c < 3; c++) {
    const cg = document.getElementById('arch-c' + c);
    if (cg) cg.style.opacity = (!focusSvg || c < idx) ? '1' : '0.35';
  }
}

let activeHeroCallout = 0;
function selectHeroCallout(num) {
  activeHeroCallout = (num === 0 || activeHeroCallout === num) ? 0 : num;
  const resetBtn = document.getElementById('hero-ann-reset');
  if (resetBtn) resetBtn.style.display = activeHeroCallout ? 'inline-flex' : 'none';
  for (let i = 1; i <= 4; i++) {
    const ann = document.getElementById('hero-ann-' + i);
    const card = document.getElementById('hero-card-' + i);
    const on = activeHeroCallout === 0 || activeHeroCallout === i;
    if (ann) ann.style.opacity = on ? '1' : '0.22';
    if (card) {
      card.style.borderColor = (activeHeroCallout === i) ? '#EA4335' : '';
      card.style.background = (activeHeroCallout === i) ? '#FCE8E6' : '';
      card.style.opacity = on ? '1' : '0.55';
    }
  }
}

const GATE_SIM_STATES = {
  approve: {
    cls: 'callout green',
    bd: '#A8DAB5',
    userBg: '#137333',
    userMsg: 'Kamu: APPROVE',
    svg: '<svg viewBox="0 0 430 66" style="width:100%; height:auto; max-height:74px; display:block;" role="img" aria-label="Ilustrasi gerbang APPROVE membuka Phase 4 Static Build">'
      + '<rect x="2" y="3" width="426" height="60" rx="9" fill="#F4FBF6" stroke="#A8DAB5" stroke-width="1.3"/>'
      + '<rect x="12" y="12" width="114" height="42" rx="7" fill="#FFFFFF" stroke="#34A853"/>'
      + '<text x="69" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#137333">Design Summary</text>'
      + '<text x="69" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" fill="#3C4043">Style + Data &#10003;</text>'
      + '<path d="M 130 33 L 154 33" stroke="#34A853" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>'
      + '<polygon points="152,29 160,33 152,37" fill="#34A853"/>'
      + '<rect x="163" y="12" width="104" height="42" rx="21" fill="#137333"/>'
      + '<text x="215" y="30" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#FFFFFF">&#10003; APPROVE</text>'
      + '<text x="215" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.0" fill="#CEEAD6">Gate Open!</text>'
      + '<path d="M 271 33 L 295 33" stroke="#1A73E8" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>'
      + '<polygon points="293,29 301,33 293,37" fill="#1A73E8"/>'
      + '<rect x="304" y="12" width="114" height="42" rx="7" fill="#E8F0FE" stroke="#4285F4"/>'
      + '<text x="361" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#174EA6">Phase 4 Build</text>'
      + '<text x="361" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" fill="#202124">html · css · js</text>'
      + '</svg>',
    aiMsg: '<strong style="color:#137333;">AI Assistant:</strong> Siap! Desain &amp; data asli terkunci. Memulai <strong>Phase 4</strong> &mdash; menulis <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code>...',
    html: '<strong>&#10003; APPROVE Dipilih:</strong> Rancangan disetujui! AI (ChatGPT / Gemini / Claude) resmi membuka <strong>Phase 4</strong> dan mulai membuat <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code>.',
  },
  revise: {
    cls: 'callout yellow',
    bd: '#FDE293',
    userBg: '#B06000',
    userMsg: 'Kamu: REVISE: ganti primary color ke Forest Green',
    svg: '<svg viewBox="0 0 430 66" style="width:100%; height:auto; max-height:74px; display:block;" role="img" aria-label="Ilustrasi REVISE hanya mengubah 1 poin tanpa menulis file kode">'
      + '<rect x="2" y="3" width="426" height="60" rx="9" fill="#FFFDF5" stroke="#FDE293" stroke-width="1.3"/>'
      + '<rect x="12" y="12" width="114" height="42" rx="7" fill="#FFFFFF" stroke="#FBBC04"/>'
      + '<text x="69" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#B06000">Draft Summary</text>'
      + '<text x="69" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" fill="#3C4043">Ocean Blue</text>'
      + '<path d="M 130 33 L 154 33" stroke="#FBBC04" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>'
      + '<polygon points="152,29 160,33 152,37" fill="#FBBC04"/>'
      + '<rect x="163" y="12" width="104" height="42" rx="21" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.6"/>'
      + '<text x="215" y="30" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#B06000">&#9998; REVISE</text>'
      + '<text x="215" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.0" fill="#5F6368">Patch 1 Poin</text>'
      + '<path d="M 271 33 L 295 33" stroke="#34A853" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>'
      + '<polygon points="293,29 301,33 293,37" fill="#34A853"/>'
      + '<rect x="304" y="12" width="114" height="42" rx="7" fill="#E6F4EA" stroke="#34A853"/>'
      + '<text x="361" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#137333">Updated Draft</text>'
      + '<text x="361" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" fill="#202124">Forest Green &#10003;</text>'
      + '</svg>',
    aiMsg: '<strong style="color:#B06000;">AI Assistant:</strong> Primary color diperbarui ke <em>Forest Green (#137333)</em>! Layout &amp; section lain tetap sama. Silakan cek ringkasan baru lalu ketik <code>APPROVE</code>.',
    html: '<strong>&#9998; REVISE Dipilih:</strong> AI <em>tidak</em> menulis kode dulu &mdash; hanya memperbarui 1 poin yang kamu minta, lalu menampilkan ulang ringkasan!',
  },
  reset: {
    cls: 'callout red',
    bd: '#F6AEA9',
    userBg: '#C5221F',
    userMsg: 'Kamu: RESET',
    svg: '<svg viewBox="0 0 430 66" style="width:100%; height:auto; max-height:74px; display:block;" role="img" aria-label="Ilustrasi RESET mengulang pilihan desain Phase 1 tanpa mengubah file">'
      + '<rect x="2" y="3" width="426" height="60" rx="9" fill="#FFF8F7" stroke="#F6AEA9" stroke-width="1.3"/>'
      + '<rect x="12" y="12" width="114" height="42" rx="7" fill="#FFFFFF" stroke="#EA4335"/>'
      + '<text x="69" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#C5221F">Draft Lama</text>'
      + '<text x="69" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.4" fill="#5F6368">Cleared &#10005;</text>'
      + '<path d="M 130 33 L 154 33" stroke="#EA4335" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>'
      + '<polygon points="152,29 160,33 152,37" fill="#EA4335"/>'
      + '<rect x="163" y="12" width="104" height="42" rx="21" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.6"/>'
      + '<text x="215" y="30" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.6" font-weight="700" fill="#C5221F">&#8634; RESET</text>'
      + '<text x="215" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.0" fill="#C5221F">0 Files Edited</text>'
      + '<path d="M 271 33 L 295 33" stroke="#4285F4" stroke-width="2" stroke-dasharray="4 2" class="anim-flow"/>'
      + '<polygon points="293,29 301,33 293,37" fill="#4285F4"/>'
      + '<rect x="304" y="12" width="114" height="42" rx="7" fill="#E8F0FE" stroke="#4285F4"/>'
      + '<text x="361" y="29" text-anchor="middle" font-family="Poppins, sans-serif" font-size="8.2" font-weight="700" fill="#174EA6">Back to Phase 1</text>'
      + '<text x="361" y="43" text-anchor="middle" font-family="Roboto Mono, monospace" font-size="7.2" fill="#202124">A. Visual Style</text>'
      + '</svg>',
    aiMsg: '<strong style="color:#C5221F;">AI Assistant:</strong> Rancangan di-reset bersih! Mari mulai ulang dari <strong>Phase 1 (A. Visual Style)</strong> tanpa mengubah 1 file pun.',
    html: '<strong>&#8634; RESET Dipilih:</strong> Semua pilihan desain Phase 1 diulang bersih dari awal. <strong>0 file proyek diubah</strong> sampai kamu mengetik <code>APPROVE</code>!',
  },
};

function setGateSim(mode) {
  const out = document.getElementById('gate-sim-out');
  const chat = document.getElementById('gate-chat-preview');
  const st = GATE_SIM_STATES[mode];
  if (!out || !st) return;
  out.className = st.cls;
  out.innerHTML = st.html;
  if (chat) {
    chat.style.borderColor = st.bd;
    chat.innerHTML = (st.svg || '')
      + '<div style="display:flex; justify-content:flex-end;">'
      + '<span style="background:' + st.userBg + '; color:#FFFFFF; font-family:var(--font-code); font-size:10.2px; font-weight:700; padding:4px 10px; border-radius:10px 10px 2px 10px;">' + st.userMsg + '</span>'
      + '</div>'
      + '<div style="background:#F8FAFF; border:1px solid #DADCE0; border-radius:10px 10px 10px 2px; padding:6.5px 10px; font-size:10.9px; color:#202124; line-height:1.4;">' + st.aiMsg + '</div>';
  }
  ['approve', 'revise', 'reset'].forEach((k) => {
    const b = document.getElementById('gate-btn-' + k);
    if (b) b.classList.toggle('is-active', k === mode);
  });
}

const launchChecked = [true, true, true, true, true, true];
function renderLaunchChk() {
  let count = 0;
  for (let i = 0; i < 6; i++) {
    const row = document.getElementById('lchk-r' + i);
    if (row) row.classList.toggle('checked', launchChecked[i]);
    if (launchChecked[i]) count++;
  }
  const pct = Math.round((count / 6) * 100);
  const lbl = document.getElementById('lchk-score');
  const bar = document.getElementById('lchk-bar');
  if (lbl) lbl.textContent = `Siap Rilis: ${pct}% (${count}/6)${count === 6 ? ' — READY FOR CV & LINKEDIN!' : ''}`;
  if (bar) bar.style.width = `${pct}%`;
}
function toggleLaunchChk(i) { launchChecked[i] = !launchChecked[i]; renderLaunchChk(); }
function setAllLaunchChk(val) { for (let i = 0; i < 6; i++) launchChecked[i] = val; renderLaunchChk(); }

// ============================================================================
// INIT ALL 5 SIMULATORS + MICRO-INTERACTIONS
// ============================================================================
window.addEventListener('DOMContentLoaded', () => {
  renderWebMode(false);
  setSecIdx(0);
  setPromptLab('strong', false);
  setDbgCase(0, false);
  setRespMode('desk');
  selectIntroPhase(0, false);
  selectArchStep(0, false);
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
    webMode = m; webDark = false; webCopied = false; webFilter = 'all'; webStaticHint = false; renderWebMode(true);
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
