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
// SIM #1 (S06): LIVE TOGGLE HTML / CSS / JS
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
        <p style="margin:0 0 8px 0; font-size:13.5px;">Digital Product &amp; Analytics Enthusiast. Membangun solusi digital &amp; presentasi karya yang mudah dipahami.</p>
        <ul style="margin:0 0 10px 18px; padding:0; font-size:13px;">
          <li>Project 1: Personal Website Portfolio (Static AI)</li>
          <li>Project 2: Studi Kasus &amp; Interactive Dashboard</li>
        </ul>
        <button type="button" style="font-family:sans-serif; font-size:12px; padding:2px 8px; margin-right:6px;">Dark Mode</button>
        <button type="button" style="font-family:sans-serif; font-size:12px; padding:2px 8px;">Salin Email</button>
        <div style="margin-top:8px; font-size:11.5px; color:#555;">(Klik tombol di atas — belum terjadi apa-apa karena belum ada JavaScript!)</div>
      </div>`;
    pill.className = 'pill blue';
    pill.textContent = 'Active: HTML Only';
    note.className = 'callout';
    note.innerHTML = '<strong>HTML Only:</strong> Semua teks, daftar, dan tombol sudah ada, tapi tampilannya masih hitam-putih polos tanpa styling.';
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
            <div style="font-size:12px; color:#1A73E8; font-weight:600;">Digital Product &amp; Analytics Enthusiast</div>
          </div>
        </div>
        <div style="font-size:12.2px; color:#3C4043; line-height:1.48;">Menyajikan karya, studi kasus, dan proyek nyata secara rapi dan mudah diakses HR maupun klien.</div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
          <div style="background:#E8F0FE; border-radius:8px; padding:8px 10px; font-size:11px; color:#174EA6;"><strong>Project 1</strong><br/>Personal Website Portfolio</div>
          <div style="background:#E6F4EA; border-radius:8px; padding:8px 10px; font-size:11px; color:#137333;"><strong>Project 2</strong><br/>Studi Kasus &amp; Dashboard</div>
        </div>
        <div style="display:flex; gap:8px; align-items:center;">
          <button type="button" style="background:#E8EAED; color:#5F6368; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:not-allowed;">&#9790; Dark Mode (Off)</button>
          <button type="button" style="background:#1A73E8; color:#FFF; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:not-allowed;">Salin Email (Static)</button>
        </div>
      </div>`;
    pill.className = 'pill red';
    pill.textContent = 'Active: HTML + CSS';
    note.className = 'callout red';
    note.innerHTML = '<strong>HTML + CSS:</strong> Langsung jadi kartu modern dengan font rapi, spasi lega, dan warna clean — tapi tombolnya belum bisa diklik!';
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
              <div style="font-size:12px; color:${webDark ? '#8AB4F8' : '#1A73E8'}; font-weight:600;">Digital Product &amp; Analytics Enthusiast</div>
            </div>
          </div>
          <span style="font-size:10px; font-weight:700; padding:3px 8px; border-radius:999px; background:${webDark ? '#3C4043' : '#E6F4EA'}; color:${webDark ? '#81C995' : '#137333'};">${webDark ? 'Dark Mode On' : 'Light Mode On'}</span>
        </div>
        <div style="font-size:12.2px; color:${txtSub}; line-height:1.48;">Menyajikan karya, studi kasus, dan proyek nyata secara rapi dan mudah diakses HR maupun klien.</div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
          <div style="background:${p1Bg}; border-radius:8px; padding:8px 10px; font-size:11px; color:${p1Col};"><strong>Project 1</strong><br/>Personal Website Portfolio</div>
          <div style="background:${p2Bg}; border-radius:8px; padding:8px 10px; font-size:11px; color:${p2Col};"><strong>Project 2</strong><br/>Studi Kasus &amp; Dashboard</div>
        </div>
        <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
          <button type="button" onclick="togglePreviewDark()" style="background:${webDark ? '#FBBC04' : '#202124'}; color:${webDark ? '#202124' : '#FFFFFF'}; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:pointer;">${webDark ? '&#9728; Light Mode' : '&#9790; Try Dark Mode'}</button>
          <button type="button" onclick="triggerPreviewCopy()" style="background:${webCopied ? '#34A853' : '#1A73E8'}; color:#FFF; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:pointer;">${webCopied ? '&#10003; Email Disalin!' : '&#128203; Salin Email'}</button>
        </div>
      </div>`;
    pill.className = 'pill green';
    pill.textContent = 'Active: HTML + CSS + JS';
    note.className = 'callout green';
    note.innerHTML = '<strong>HTML + CSS + JS Lengkap:</strong> Coba klik <strong>Try Dark Mode</strong> atau <strong>Salin Email</strong> di atas — JavaScript bikin halaman langsung interaktif!';
    _syncCards(['sc-w-html','sc-w-css','sc-w-js'], highlight ? 'sc-w-js' : null, 'sync-green');
  }
}

// ============================================================================
// SIM #2 (S09): BREAKDOWN 6 ESSENTIAL SECTIONS
// ============================================================================
const SEC_DATA = [
  {
    title: '1. Hero Section (Layar Pembuka)',
    pill: 'Section 1 / 6 · 6 Detik Pertama',
    why: '<strong>Kenapa penting:</strong> Bagian pertama yang dilihat HR dalam 6 detik awal. Jika kurang jelas, mereka langsung tutup tab.',
    doTxt: '<strong>Wajib ada:</strong> Nama lengkap, peran/target karier, tagline singkat, foto/initial avatar, &amp; tombol <em>View Projects</em>.',
    avoid: '<strong>Hindari:</strong> Paragraf panjang 10 baris atau salam klise <em>"Welcome to my website"</em>.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Buat Hero 1 layar penuh berisi nama, target karier, tagline 1 kalimat, tombol View Projects, &amp; ikon LinkedIn/Email."</em>',
    ex: '<strong>Contoh (<code>muhammadhaerul.tech</code>):</strong> <em>"AI Full-Stack Specialist — I build, research and teach AI solutions"</em> + <code>View my work</code>!',
  },
  {
    title: '2. About / Profile Summary',
    pill: 'Section 2 / 6 · Singkat & Padat',
    why: '<strong>Kenapa penting:</strong> Memberi gambaran singkat latar belakang, spesialisasi, dan peluang karier yang kamu tuju.',
    doTxt: '<strong>Wajib ada:</strong> 3–4 kalimat padat: keahlian inti, pengalaman utama, dan peran yang sedang dicari.',
    avoid: '<strong>Hindari:</strong> Cerita panjang dari SD sampai sekarang atau menempel seluruh teks CV mentah.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Ringkas biodata saya menjadi 3 kalimat profesional yang ramah dibaca recruiter di seksi About."</em>',
    ex: '<strong>Contoh:</strong> <em>"Lulusan/profesional di bidang [bidangmu] yang fokus membangun solusi praktis &amp; kolaborasi proyek nyata."</em>',
  },
  {
    title: '3. Core Skills & Tools',
    pill: 'Section 3 / 6 · Per Kategori',
    why: '<strong>Kenapa penting:</strong> HR melakukan scan cepat kata kunci tools yang cocok dengan lowongan.',
    doTxt: '<strong>Wajib ada:</strong> Dikelompokkan rapi per kategori (Keahlian Inti, Tools, Bahasa) dalam bentuk kartu/badge bersih.',
    avoid: '<strong>Hindari:</strong> Bar persentase subjektif seperti <em>"Excel 95%"</em> atau <em>"Figma 82%"</em> tanpa tolok ukur!',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Kelompokkan skill saya ke 3 kartu kategori bersih (tanpa progress bar persentase)."</em>',
    ex: '<strong>Contoh (<code>muhammadhaerul.tech</code>):</strong> Kartu kategori bertopi warna + tab filter tanpa persen palsu!',
  },
  {
    title: '4. Featured Projects (★ Bukti Utama)',
    pill: 'Section 4 / 6 · Paling Berdampak',
    why: '<strong>Kenapa penting:</strong> Bukti paling kuat bahwa kamu benar-benar bisa mengeksekusi solusi, bukan cuma teori.',
    doTxt: '<strong>Wajib ada:</strong> Min. 2–3 proyek terbaik: Masalah &rarr; Solusi &rarr; Tools &rarr; Hasil nyata &rarr; Link demo/preview.',
    avoid: '<strong>Hindari:</strong> Mengarang angka palsu atau membocorkan data rahasia klien/perusahaan.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Tampilkan 3 kartu proyek saya dalam format Problem–Action–Result lengkap dengan badge tools &amp; tombol Demo."</em>',
    ex: '<strong>Contoh:</strong> <em>"Personal Website Portfolio (HTML/CSS/JS + Vercel) — live HTTPS 24 jam &amp; mulus di layar HP 375px."</em>',
  },
  {
    title: '5. Experience, Education & Certifications',
    pill: 'Section 5 / 6 · Kredibilitas',
    why: '<strong>Kenapa penting:</strong> Menunjukkan rekam jejak nyata dari kerja, magang, organisasi kampus, maupun sertifikasi.',
    doTxt: '<strong>Wajib ada:</strong> Peran, organisasi/perusahaan, periode, tanggung jawab utama, dan pencapaian terverifikasi.',
    avoid: '<strong>Hindari:</strong> Memajang 20 gambar sertifikat webinar sekaligus yang bikin halaman lambat.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Susun pengalaman, pendidikan, &amp; sertifikasi saya dalam timeline vertikal ringkas (terbaru di atas)."</em>',
    ex: '<strong>Contoh:</strong> <em>"Magang / Organisasi / Proyek Kampus (Periode) · Pendidikan Terakhir · Sertifikasi Relevan."</em>',
  },
  {
    title: '6. Contact & Closing CTA',
    pill: 'Section 6 / 6 · Konversi',
    why: '<strong>Kenapa penting:</strong> Memudahkan HR/klien menghubungimu dalam 1 klik begitu mereka tertarik.',
    doTxt: '<strong>Wajib ada:</strong> Ajakan ramah (<em>Let\'s talk</em>), tombol <strong>Salin Email</strong>, LinkedIn, GitHub, &amp; footer ringkas.',
    avoid: '<strong>Hindari:</strong> Alamat rumah lengkap, NIK/KTM, password, atau nomor pribadi yang rawan spam.',
    prompt: '<strong>Contoh Prompt ke AI:</strong> <em>"Buat seksi Contact bersih dengan tombol Salin Email otomatis + link LinkedIn &amp; GitHub (tanpa form server)."</em>',
    ex: '<strong>Contoh:</strong> <em>"Open for collaboration &amp; opportunities — klik Salin Email atau connect via LinkedIn!"</em>',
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
  const pr = document.getElementById('sec-prompt');
  if (pr) pr.innerHTML = s.prompt || '';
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
