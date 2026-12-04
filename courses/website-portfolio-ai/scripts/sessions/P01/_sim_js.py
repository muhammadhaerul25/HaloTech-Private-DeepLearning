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
// SIM #2 (S10): BREAKDOWN 6 ESSENTIAL SECTIONS + LIVE SCREENSHOTS
// ============================================================================
const SEC_DATA = [
  {
    title: '1. Hero Section (Layar Pembuka)',
    pill: 'Section 1 / 6 · 10 Detik Pertama',
    img: 'assets/P01/ref_haerul_hero.png',
    url: '&#128274; muhammadhaerul.tech/#hero',
    cropHero: true,
    why: '<strong>Kenapa penting:</strong> Bagian pertama yang dilihat HR dalam 10 detik pertama — menentukan apakah mereka lanjut scroll.',
    doTxt: '<strong>Wajib ada:</strong> Nama, peran/target karier, tagline kuat, &amp; tombol <em>View Projects</em>.',
    avoid: '<strong>Hindari:</strong> Paragraf panjang 10 baris atau salam klise <em>"Welcome to my web"</em>.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Buat Hero 1 layar penuh berisi nama, target karier, tagline 1 kalimat, tombol View Projects, &amp; ikon LinkedIn/Email."</em>',
  },
  {
    title: '2. About / Profile Summary',
    pill: 'Section 2 / 6 · Singkat & Padat',
    img: 'assets/P01/ref_haerul_about.png',
    url: '&#128274; muhammadhaerul.tech/#about',
    why: '<strong>Kenapa penting:</strong> Memberi gambaran cepat latar belakang, spesialisasi, misi kerja, dan peran yang kamu tuju.',
    doTxt: '<strong>Wajib ada:</strong> Foto rapi + 2–3 paragraf ringkas (keahlian inti, fokus, &amp; target karier).',
    avoid: '<strong>Hindari:</strong> Cerita panjang dari SD sampai sekarang atau menempel teks CV mentah.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Ringkas biodata saya menjadi 3 kalimat profesional + kotak misi singkat di seksi About."</em>',
  },
  {
    title: '3. Core Skills & Tools',
    pill: 'Section 3 / 6 · Per Kategori',
    img: 'assets/P01/ref_haerul_skills.png',
    url: '&#128274; muhammadhaerul.tech/#skills',
    why: '<strong>Kenapa penting:</strong> HR melakukan scan cepat kata kunci tools &amp; spesialisasi yang cocok dengan posisi lowongan.',
    doTxt: '<strong>Wajib ada:</strong> Kelompokkan ke kartu per kategori + filter/badge bersih tanpa persen.',
    avoid: '<strong>Hindari:</strong> Progress bar persentase subjektif seperti <em>"Excel 95%"</em> atau <em>"Figma 82%"</em>!',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Kelompokkan skill saya ke 3 kartu kategori bersih bertopi warna (tanpa progress bar persentase)."</em>',
  },
  {
    title: '4. Featured Projects (★ Bukti Utama)',
    pill: 'Section 4 / 6 · Paling Berdampak',
    img: 'assets/P01/ref_haerul_projects.png',
    url: '&#128274; muhammadhaerul.tech/#projects',
    why: '<strong>Kenapa penting:</strong> Bukti paling kuat bahwa kamu benar-benar bisa mengeksekusi solusi nyata, bukan cuma teori.',
    doTxt: '<strong>Wajib ada:</strong> Min. 2–3 proyek terbaik: Masalah &rarr; Solusi &rarr; Tools &rarr; Hasil + Preview/Demo.',
    avoid: '<strong>Hindari:</strong> Mengarang angka palsu atau membocorkan data rahasia kantor/klien.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Tampilkan 3 kartu proyek saya dalam format Problem–Action–Result lengkap dengan badge tools &amp; tombol Demo."</em>',
  },
  {
    title: '5. Experience, Education & Certs',
    pill: 'Section 5 / 6 · Kredibilitas',
    img: 'assets/P01/ref_haerul_experience.png',
    url: '&#128274; muhammadhaerul.tech/#experience',
    why: '<strong>Kenapa penting:</strong> Menunjukkan rekam jejak nyata dari kerja, magang, organisasi kampus, maupun sertifikasi.',
    doTxt: '<strong>Wajib ada:</strong> Timeline terbaru di atas: peran, organisasi, periode, &amp; dampak utama.',
    avoid: '<strong>Hindari:</strong> Memajang 20 gambar sertifikat webinar sekaligus yang bikin web berat.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Susun pengalaman, pendidikan, &amp; sertifikasi saya dalam timeline vertikal ringkas (terbaru di atas)."</em>',
  },
  {
    title: '6. Contact & Closing CTA',
    pill: 'Section 6 / 6 · Konversi 1-Klik',
    img: 'assets/P01/ref_haerul_contact.png',
    url: '&#128274; muhammadhaerul.tech/#contact',
    why: '<strong>Kenapa penting:</strong> Memudahkan HR atau klien menghubungimu dalam 1 klik begitu mereka tertarik dengan karyamu.',
    doTxt: '<strong>Wajib ada:</strong> Ajakan ramah (<em>Let\'s Connect</em>), tombol <strong>Salin Email</strong>, LinkedIn, &amp; GitHub.',
    avoid: '<strong>Hindari:</strong> Alamat rumah lengkap, NIK/KTM, password, atau nomor pribadi rawan spam.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Buat seksi Contact bersih dengan tombol Salin Email otomatis + link LinkedIn &amp; GitHub."</em>',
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
  const img = document.getElementById('sec-ss-img');
  const url = document.getElementById('sec-ss-url');
  if (img && s.img) {
    img.src = s.img;
    img.alt = 'Sample nyata ' + s.title + ' dari muhammadhaerul.tech';
    img.style.width = '100%';
    img.style.maxWidth = '100%';
    img.style.objectFit = 'contain';
    img.style.objectPosition = 'center center';
    img.style.clipPath = s.cropHero ? 'inset(0 1.2% 0 0)' : 'none';
  }
  if (url && s.url) url.innerHTML = s.url;
  document.getElementById('sec-why').innerHTML = s.why;
  document.getElementById('sec-do').innerHTML = s.doTxt;
  document.getElementById('sec-avoid').innerHTML = s.avoid;
  const pr = document.getElementById('sec-prompt');
  if (pr) pr.innerHTML = s.prompt || '';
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
          <span>&#128274; https://namamu.vercel.app</span>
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
    title: 'Case 1: Tampilan HP Kepotong / Geser Samping (375px)',
    col: 'sync-red',
    before: 'Grid 3 kolom dipaksa muat di layar sempit HP &rarr; teks terpotong &amp; layar harus digeser ke samping.',
    after: 'Pada layar HP semua kartu otomatis menumpuk rapi 1 kolom tanpa geser samping.',
    prompt: 'Di layar HP 375px, kartu proyek & navbar masih bergeser ke samping.\nPerbaiki style.css agar pada layar HP semua grid menjadi 1 kolom,\npadding 16px, dan 0 geser samping.\nJangan ubah warna & teks Hero yang sudah disetujui.',
    tip: '<strong>Tips:</strong> Ambil screenshot mode <code>F12 &rarr; 375px</code> lalu tempel langsung bersama prompt di atas!',
  },
  {
    title: 'Case 2: Foto Profil Tidak Muncul / Gepeng',
    col: 'sync-yellow',
    before: 'HTML memakai path lokal <code>C:\\Users\\...</code> atau gambar ditarik paksa sehingga wajah terlihat gepeng.',
    after: 'Memakai path relatif <code>assets/foto.jpg</code> dengan <code>object-fit: cover</code> &amp; fallback initial avatar.',
    prompt: 'Foto profil terlihat gepeng / tidak muncul saat dibuka.\nGanti src menjadi path relatif "assets/foto.jpg" (huruf kecil semua),\nset bulat dengan object-fit: cover & object-position: top,\ndan tambahkan fallback initial avatar jika foto gagal dimuat.',
    tip: '<strong>Cek Folder:</strong> Pastikan file di <code>portfolio/assets/</code> tepat bernama <code>foto.jpg</code> (bukan <code>Foto.JPG</code>).',
  },
  {
    title: 'Case 3: Teks Terlalu Pudar / Kurang Kontras',
    col: 'sync-blue',
    before: 'Teks abu-abu muda (<code>#AAAAAA</code>) di atas latar terang menyulitkan mata pembaca di layar HP.',
    after: 'Warna teks utama gelap tajam (#202124) &amp; teks sekunder nyaman dibaca di terang maupun gelap.',
    prompt: 'Beberapa teks deskripsi dan tombol terasa terlalu pudar.\nPerbaiki warna teks di style.css agar kontrasnya tajam dan nyaman dibaca\ndi mode terang maupun gelap.\nJangan ubah struktur HTML dan urutan seksi.',
    tip: '<strong>Tips Cepat:</strong> Pastikan semua teks langsung terbaca jelas tanpa harus menyipitkan mata di layar HP!',
  },
  {
    title: 'Case 4: Tambah Dark Mode & Tombol Salin Email',
    col: 'sync-green',
    before: 'Website masih 100% statis — belum ada tombol ganti tema maupun konfirmasi salin alamat email.',
    after: 'Tersedia tombol <strong>Dark/Light Mode</strong> &amp; tombol <strong>Salin Email</strong> ber-notifikasi 2 detik!',
    prompt: 'Tambahkan 2 fitur JavaScript di script.js tanpa mengubah layout:\n1) Tombol Dark/Light Mode di Navbar.\n2) Tombol "Salin Email" di seksi Kontak yang menyalin email ke clipboard\n   lalu menampilkan label "Email Disalin!" selama 2 detik.',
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
// MICRO-INTERACTIONS (S04 7-Phase Interactive Tour, S16 APPROVE Gate, S23 6-Point Checklist)
// ============================================================================
const INTRO_PHASE_DATA = [
  { role: 'KAMU MEMILIH', cls: 'pill blue', out: 'Output: Gaya & Warna', grp: 1, tip: '<strong>Phase 1 — Pilih Desain:</strong> AI menuntunmu memilih gaya, warna, &amp; layout bertahap sebelum menulis kode.' },
  { role: 'DATA ASLIMU', cls: 'pill red', out: 'Output: Formulir A–C', grp: 1, tip: '<strong>Phase 2 — Isi Data Asli:</strong> Isi Formulir Data Portofolio dengan biodata &amp; proyek asli — 0 Lorem Ipsum!' },
  { role: 'CEK & SETUJUI', cls: 'pill yellow', out: 'Output: APPROVE ✓', grp: 2, tip: '<strong>Phase 3 — APPROVE:</strong> Cek ringkasan rancangan AI. Ketik <code>APPROVE</code> untuk lanjut atau <code>REVISE</code>!' },
  { role: 'GEN AI BUILD', cls: 'pill blue', out: 'Output: 3 File Static', grp: 3, tip: '<strong>Phase 4 — AI Build:</strong> AI menulis <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code> murni tanpa framework rumit.' },
  { role: 'CEK DI BROWSER', cls: 'pill green', out: 'Output: Mulus HP 375px', grp: 3, tip: '<strong>Phase 5 — Cek &amp; Rapikan:</strong> Uji layar HP <code>375px</code> + Console 0 error &amp; perbaiki 1 fokus per prompt.' },
  { role: 'SIMPAN CLOUD', cls: 'pill dark', out: 'Output: Repo GitHub', grp: 3, tip: '<strong>Phase 6 — Simpan GitHub:</strong> Pastikan 0 data rahasia, lalu upload file proyek aman ke repositori GitHub.' },
  { role: 'ONLINE GRATIS', cls: 'pill green', out: 'Output: Live HTTPS ✓', grp: 3, tip: '<strong>Phase 7 — Vercel Live:</strong> Import repo GitHub (Preset <code>Other</code>, Build kosong) &rarr; URL HTTPS aktif 24 jam!' },
];
let introPhaseIdx = 0;
let introTourTimer = null;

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

function stepIntroPhase() {
  selectIntroPhase((introPhaseIdx + 1) % 7, true);
}

function toggleIntroTour() {
  const btn = document.getElementById('s03-play-btn');
  if (introTourTimer) {
    clearInterval(introTourTimer);
    introTourTimer = null;
    if (btn) btn.innerHTML = '&#9654; Play Tour';
    return;
  }
  if (btn) btn.innerHTML = '&#9632; Stop';
  selectIntroPhase(0, true);
  introTourTimer = setInterval(() => {
    if (introPhaseIdx >= 6) {
      clearInterval(introTourTimer);
      introTourTimer = null;
      if (btn) btn.innerHTML = '&#9654; Play Tour';
      return;
    }
    selectIntroPhase(introPhaseIdx + 1, true);
  }, 1500);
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
    url: 'github.com/kamu/portfolio (main)',
    urlBg: '#FEF7E0', urlCol: '#B06000', urlBd: '#FDE293',
    calloutCls: 'callout yellow', badgeCls: 'pill yellow', badge: 'TAHAP 3 / 4 · GITHUB',
    btnCls: '',
    tip: '<strong>3. Simpan di GitHub:</strong> Upload folder ke repositori publik via Drag &amp; Drop atau Push — riwayat versi v1.0 &rarr; v1.2 tersimpan aman 100% gratis!',
  },
  {
    url: '&#128274; namamu.vercel.app · LIVE!',
    urlBg: '#E6F4EA', urlCol: '#137333', urlBd: '#A8DAB5',
    calloutCls: 'callout green', badgeCls: 'pill green', badge: 'TAHAP 4 / 4 · LIVE HTTPS',
    btnCls: 'green',
    tip: '<strong>4. Vercel Live (Auto-Deploy 30 dtk):</strong> Import repo GitHub (Preset <code>Other</code>, Build kosong) &rarr; link HTTPS aktif 24 jam siap pajang di CV &amp; LinkedIn!',
  },
];
let archStepIdx = 0;
let archTourTimer = null;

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

function stepArchStep() {
  selectArchStep((archStepIdx + 1) % 4, true);
}

function toggleArchTour() {
  const btn = document.getElementById('arch-play-btn');
  if (archTourTimer) {
    clearInterval(archTourTimer);
    archTourTimer = null;
    if (btn) btn.innerHTML = '&#9654; Simulasikan Alur';
    return;
  }
  if (btn) btn.innerHTML = '&#9632; Stop';
  selectArchStep(0, true);
  archTourTimer = setInterval(() => {
    if (archStepIdx >= 3) {
      clearInterval(archTourTimer);
      archTourTimer = null;
      if (btn) btn.innerHTML = '&#9654; Simulasikan Alur';
      return;
    }
    selectArchStep(archStepIdx + 1, true);
  }, 1600);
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
    html: '<strong>&#10003; APPROVE Dipilih:</strong> Rancangan disetujui! AI (ChatGPT / Gemini / Claude) resmi membuka <strong>Phase 4</strong> dan mulai membuat <code>index.html</code>, <code>style.css</code>, &amp; <code>script.js</code>.',
  },
  revise: {
    cls: 'callout yellow',
    html: '<strong>&#9998; REVISE Dipilih:</strong> AI <em>tidak</em> menulis kode dulu &mdash; hanya memperbarui 1 poin yang kamu minta (mis. ganti warna utama ke hijau hutan), lalu menampilkan ulang ringkasan!',
  },
  reset: {
    cls: 'callout red',
    html: '<strong>&#8634; RESET Dipilih:</strong> Semua pilihan desain Phase 1 diulang bersih dari awal. <strong>0 file proyek diubah</strong> sampai kamu mengetik <code>APPROVE</code>!',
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
