"""Interactive JavaScript for all 8 simulators + PDF/PPTX expanders for Building Website Portfolio with AI."""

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
    btn.innerHTML = '&#10003; Tersalin!';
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
// SIM #1 (S07): SAKELAR LIVE HTML / CSS / JS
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
        <p style="margin:0 0 8px 0; font-size:13.5px;">Junior Data Analyst &amp; UI Enthusiast. Membantu UMKM mengubah data mentah menjadi dashboard visual.</p>
        <ul style="margin:0 0 10px 18px; padding:0; font-size:13px;">
          <li>Proyek 1: Dashboard Penjualan UMKM</li>
          <li>Proyek 2: Desain Ulang Aplikasi Kantin</li>
        </ul>
        <button type="button" style="font-family:sans-serif; font-size:12px; padding:2px 8px; margin-right:6px;">Dark Mode</button>
        <button type="button" style="font-family:sans-serif; font-size:12px; padding:2px 8px;">Salin Email</button>
        <div style="margin-top:8px; font-size:11.5px; color:#555;">(Klik tombol di atas — belum terjadi apa-apa karena belum ada JavaScript!)</div>
      </div>`;
    pill.className = 'pill blue';
    pill.textContent = 'Aktif: HTML Saja';
    note.className = 'callout';
    note.innerHTML = '<strong>HTML Saja:</strong> Semua teks, daftar, dan tombol sudah ada di halaman, tetapi tampilan masih mentah hitam-putih seperti dokumen ketikan lama.';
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
            <div style="font-size:12px; color:#1A73E8; font-weight:600;">Junior Data Analyst &amp; UI Enthusiast</div>
          </div>
        </div>
        <div style="font-size:12.2px; color:#3C4043; line-height:1.48;">Membantu UMKM mengubah data mentah menjadi dashboard keputusan yang jelas &amp; interaktif.</div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
          <div style="background:#E8F0FE; border-radius:8px; padding:8px 10px; font-size:11px; color:#174EA6;"><strong>Proyek 1</strong><br/>Dashboard UMKM</div>
          <div style="background:#E6F4EA; border-radius:8px; padding:8px 10px; font-size:11px; color:#137333;"><strong>Proyek 2</strong><br/>Redesign Kantin</div>
        </div>
        <div style="display:flex; gap:8px; align-items:center;">
          <button type="button" style="background:#E8EAED; color:#5F6368; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:not-allowed;">&#9790; Dark Mode (Mati)</button>
          <button type="button" style="background:#1A73E8; color:#FFF; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:not-allowed;">Salin Email (Statis)</button>
        </div>
      </div>`;
    pill.className = 'pill red';
    pill.textContent = 'Aktif: HTML + CSS';
    note.className = 'callout red';
    note.innerHTML = '<strong>HTML + CSS:</strong> Tampilan langsung berubah profesional dengan font modern, kartu berbayangan, dan warna rapi — tetapi tombol belum bisa diklik!';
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
              <div style="font-size:12px; color:${webDark ? '#8AB4F8' : '#1A73E8'}; font-weight:600;">Junior Data Analyst &amp; UI Enthusiast</div>
            </div>
          </div>
          <span style="font-size:10px; font-weight:700; padding:3px 8px; border-radius:999px; background:${webDark ? '#3C4043' : '#E6F4EA'}; color:${webDark ? '#81C995' : '#137333'};">${webDark ? 'Mode Gelap Aktif' : 'Mode Terang Aktif'}</span>
        </div>
        <div style="font-size:12.2px; color:${txtSub}; line-height:1.48;">Membantu UMKM mengubah data mentah menjadi dashboard keputusan yang jelas &amp; interaktif.</div>
        <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
          <div style="background:${p1Bg}; border-radius:8px; padding:8px 10px; font-size:11px; color:${p1Col};"><strong>Proyek 1</strong><br/>Dashboard UMKM</div>
          <div style="background:${p2Bg}; border-radius:8px; padding:8px 10px; font-size:11px; color:${p2Col};"><strong>Proyek 2</strong><br/>Redesign Kantin</div>
        </div>
        <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
          <button type="button" onclick="togglePreviewDark()" style="background:${webDark ? '#FBBC04' : '#202124'}; color:${webDark ? '#202124' : '#FFFFFF'}; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:pointer;">${webDark ? '&#9728; Mode Terang' : '&#9790; Coba Dark Mode'}</button>
          <button type="button" onclick="triggerPreviewCopy()" style="background:${webCopied ? '#34A853' : '#1A73E8'}; color:#FFF; border:none; border-radius:8px; padding:6px 12px; font-size:11.5px; font-weight:700; cursor:pointer;">${webCopied ? '&#10003; Email Disalin!' : '&#128203; Salin Email'}</button>
        </div>
      </div>`;
    pill.className = 'pill green';
    pill.textContent = 'Aktif: HTML + CSS + JS';
    note.className = 'callout green';
    note.innerHTML = '<strong>HTML + CSS + JS Lengkap:</strong> Coba klik tombol <strong>Coba Dark Mode</strong> atau <strong>Salin Email</strong> di atas — JavaScript membuat halaman bereaksi langsung!';
    _syncCards(['sc-w-html','sc-w-css','sc-w-js'], highlight ? 'sc-w-js' : null, 'sync-green');
  }
}

// ============================================================================
// SIM #2 (S09): BEDAH 6 SEKSI PORTFOLIO IDEAL
// ============================================================================
const SEC_DATA = [
  {
    title: '1. Hero Section (Layar Pertama)',
    pill: 'Seksi 1 / 6 · Wajib Kuat',
    why: '<strong>Kenapa penting?</strong> Ini yang pertama kali dilihat HR/klien dalam 6 detik awal (<em>Above the Fold</em>). Jika membingungkan, mereka langsung menutup tab.',
    doTxt: '<strong>Yang wajib ada:</strong> Nama lengkap, peran spesifik, 1 kalimat nilai jual, foto profil bersih, dan 1 tombol CTA utama (mis. <em>Lihat Proyek</em>).',
    avoid: '<strong>Hindari:</strong> Paragraf panjang 10 baris atau salam generik seperti <em>"Selamat datang di web saya"</em>.',
    ex: '<strong>Referensi Nyata (<code>muhammadhaerul.tech</code>):</strong> <em>"AI Full-Stack Specialist — I build, research and teach AI solutions"</em> + <code>View my work</code> + baris metrik nyata!',
  },
  {
    title: '2. Tentang Saya (About)',
    pill: 'Seksi 2 / 6 · Singkat',
    why: '<strong>Kenapa penting?</strong> Memberi konteks manusiawi tentang latar belakang pendidikan, minat bidang, dan gaya kerjamu.',
    doTxt: '<strong>Yang wajib ada:</strong> Maksimal 3–4 kalimat ringan: latar belakangmu, topik yang kamu kuasai, dan peluang apa yang sedang kamu cari (magang / proyek / kerja).',
    avoid: '<strong>Hindari:</strong> Menulis biografi dari SD sampai sekarang atau menempel CV mentah penuh daftar panjang.',
    ex: '<strong>Contoh:</strong> <em>"Mahasiswa Manajemen tingkat akhir yang fokus pada analisis data penjualan &amp; visualisasi Excel/Python."</em>',
  },
  {
    title: '3. Keahlian & Alat (Skills)',
    pill: 'Seksi 3 / 6 · Rapi',
    why: '<strong>Kenapa penting?</strong> Perekrut sering memindai cepat kata kunci alat (<em>tools</em>) yang relevan dengan posisi mereka.',
    doTxt: '<strong>Yang wajib ada:</strong> 5–8 keahlian terkuat ditampilkan dalam bentuk badge/pil kategori (mis. Alat Data, Desain, Komunikasi).',
    avoid: '<strong>Hindari:</strong> Progress bar palsu seperti <em>"Excel 95%"</em> atau <em>"Photoshop 72%"</em> — angka persentase diri tidak punya tolok ukur jelas!',
    ex: '<strong>Referensi Nyata (<code>muhammadhaerul.tech</code>):</strong> Bagian <code>04 — CORE SKILLS</code> memakai kartu kategori bertopi warna + tab filter (<code>All</code>, <code>Programming</code>, <code>Data</code>) tanpa persen palsu!',
  },
  {
    title: '4. Proyek Pilihan (Projects ★)',
    pill: 'Seksi 4 / 6 · Inti Utama',
    why: '<strong>Kenapa paling penting?</strong> Ini adalah bukti nyata bahwa kamu bukan sekadar teori, melainkan mampu menghasilkan karya konkret.',
    doTxt: '<strong>Yang wajib ada:</strong> Cukup 2–3 proyek terbaik, masing-masing berisi gambar/thumbnail, 3 kalimat rumus <strong>P-A-R</strong>, alat yang dipakai, &amp; tombol demo/detail.',
    avoid: '<strong>Hindari:</strong> Memajang 12 proyek setengah jadi atau cuma menaruh judul tanpa cerita masalah &amp; hasilnya.',
    ex: '<strong>Contoh:</strong> <em>"Otomasi Dashboard UMKM — Manual 5 jam/pekan → Template Pivot otomatis → Rekap turun jadi 30 menit."</em>',
  },
  {
    title: '5. Prestasi, Organisasi & Sertifikat',
    pill: 'Seksi 5 / 6 · Kredibilitas',
    why: '<strong>Kenapa penting?</strong> Sangat membantu mahasiswa &amp; <em>fresh graduate</em> membangun kepercayaan walau belum punya pengalaman kerja penuh waktu.',
    doTxt: '<strong>Yang wajib ada:</strong> 2–4 poin paling relevan: juara lomba, panitia/kepemimpinan kampus, magang singkat, atau sertifikasi kursus.',
    avoid: '<strong>Hindari:</strong> Memajang 20 gambar sertifikat webinar sekaligus yang membuat halaman berat dan sulit dibaca.',
    ex: '<strong>Contoh:</strong> <em>"Finalis Business Case Nasional · Kepala Divisi Publikasi BEM · Sertifikat Data Analytics."</em>',
  },
  {
    title: '6. Kontak & Call-to-Action Penutup',
    pill: 'Seksi 6 / 6 · Konversi',
    why: '<strong>Kenapa penting?</strong> Setelah HR terkesan melihat karyamu, mereka butuh jalur 1-klik untuk menghubungimu tanpa harus mencari lagi.',
    doTxt: '<strong>Yang wajib ada:</strong> Ajakan ramah, tombol <strong>Salin Email</strong>, tautan LinkedIn / GitHub / Behance, dan footer hak cipta namamu.',
    avoid: '<strong>Hindari:</strong> Memajang alamat rumah lengkap, NIK/KTM, atau nomor WhatsApp pribadi yang rawan spam.',
    ex: '<strong>Contoh:</strong> <em>"Tertarik berkolaborasi atau diskusi magang? Klik Salin Email atau terhubung di LinkedIn!"</em>',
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

function stepSec() {
  setSecIdx((secIdx + 1) % 6);
}

function toggleSecPlay() {
  const btn = document.getElementById('sec-play-btn');
  if (secTimer) {
    clearInterval(secTimer);
    secTimer = null;
    if (btn) btn.innerHTML = '&#9654; Play Tur';
    return;
  }
  if (btn) btn.innerHTML = '&#9632; Stop';
  setSecIdx(0);
  secTimer = setInterval(() => {
    if (secIdx >= 5) {
      clearInterval(secTimer);
      secTimer = null;
      if (btn) btn.innerHTML = '&#9654; Play Tur';
      return;
    }
    setSecIdx(secIdx + 1);
  }, 1500);
}

// ============================================================================
// SIM #3 (S15): LAB PROMPT LEMAH VS PROMPT R-C-S-D-C
// ============================================================================
let promptLabMode = 'strong';

function setPromptLab(mode, highlight = true) {
  promptLabMode = mode;
  const pv = document.getElementById('pl-preview');
  const pill = document.getElementById('pl-pill');
  if (!pv || !pill) return;

  const bw = document.getElementById('pl-btn-weak');
  const bs = document.getElementById('pl-btn-strong');
  if (bw) bw.className = 'btn-ui ' + (mode === 'weak' ? '' : 'outline');
  if (bs) bs.className = 'btn-ui ' + (mode === 'strong' ? 'green' : 'outline');

  if (mode === 'weak') {
    pill.className = 'pill red';
    pill.textContent = 'Skor Kualitas: 34 / 100';
    pv.style.borderColor = '#F6AEA9';
    pv.style.background = '#FFF8F7';
    pv.innerHTML = `
      <div style="background:#3B0764; color:#F5D0FE; border-radius:9px; padding:10px 13px; text-align:center;">
        <div style="font-size:14px; font-weight:700;">WELCOME TO JOHN DOE PORTFOLIO!!</div>
        <div style="font-size:10.5px; opacity:0.85;">Lorem ipsum dolor sit amet, consectetur adipiscing elit.</div>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
        <div style="background:#FFF; border:1px dashed #EA4335; border-radius:8px; padding:8px; font-size:10.5px; color:#5F6368;">
          <strong style="color:#C5221F;">Project #1 (Dummy)</strong><br/>Gambar pecah (404) &middot; Teks palsu tanpa hasil nyata.
        </div>
        <div style="background:#FFF; border:1px dashed #EA4335; border-radius:8px; padding:8px; font-size:10.5px; color:#5F6368;">
          <strong style="color:#C5221F;">Masalah Teknis</strong><br/>AI malah pakai React rumit &amp; berantakan di layar HP!
        </div>
      </div>
      <div style="font-size:11.4px; color:#C5221F; font-weight:600;">&#10005; Harus banyak merombak ulang karena instruksi awal terlalu kabur.</div>`;
    ['20%', '45%', '30%', '40%'].forEach((v, i) => {
      const k = document.getElementById('pl-k' + (i + 1));
      if (k) { k.textContent = v; k.style.color = '#C5221F'; }
    });
    _syncCards(['sc-pr-weak','sc-pr-strong'], highlight ? 'sc-pr-weak' : null, 'sync-red');
  } else {
    pill.className = 'pill green';
    pill.textContent = 'Skor Kualitas: 94 / 100';
    pv.style.borderColor = '#A8DAB5';
    pv.style.background = '#FFFFFF';
    pv.innerHTML = `
      <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #E8EAED; padding-bottom:6px;">
        <strong style="font-family:var(--font-title); font-size:12px; color:#1A73E8;">Nadia Putri</strong>
        <span style="font-size:10px; color:#5F6368;">About &middot; Skills &middot; Projects &middot; Contact</span>
      </div>
      <div style="background:#E8F0FE; border-radius:9px; padding:10px 12px; display:flex; justify-content:space-between; align-items:center; gap:10px;">
        <div>
          <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Junior Data &amp; UI Enthusiast</div>
          <div style="font-size:10.6px; color:#3C4043;">Mengubah data mentah UMKM jadi dashboard siap keputusan.</div>
        </div>
        <span style="background:#1A73E8; color:#FFF; font-size:9.5px; font-weight:700; padding:5px 9px; border-radius:6px; white-space:nowrap;">Lihat 3 Proyek</span>
      </div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:6px;">
        <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:7px; font-size:9.8px;"><strong>Dashboard UMKM</strong><br/>5 jam &rarr; 30 mnt</div>
        <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:7px; font-size:9.8px;"><strong>Redesign Kantin</strong><br/>Alur pesan 2x cepat</div>
        <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:7px; font-size:9.8px;"><strong>Riset Pasar</strong><br/>120 responden</div>
      </div>
      <div style="font-size:11.4px; color:#137333; font-weight:600;">&#10003; 100% konten asli, HTML/CSS/JS murni, responsif HP 375px &amp; langsung siap poles!</div>`;
    ['95%', '94%', '96%', '92%'].forEach((v, i) => {
      const k = document.getElementById('pl-k' + (i + 1));
      if (k) { k.textContent = v; k.style.color = '#137333'; }
    });
    _syncCards(['sc-pr-weak','sc-pr-strong'], highlight ? 'sc-pr-strong' : null, 'sync-green');
  }
}

// ============================================================================
// SIM #4 (S16): INTERACTIVE PROMPT BUILDER
// ============================================================================
const PB_STATE = { role: 'student', style: 'haerul', feat: 'copy' };
const PB_ROLES = {
  student: 'Nama: [Nama Kamu] | Peran: Mahasiswa & Junior [Bidang Minatmu] | Audiens: HR Magang & Beasiswa | 3 Proyek: tugas kuliah, kepanitiaan kampus, & proyek mandiri format P-A-R.',
  design: 'Nama: [Nama Kamu] | Peran: UI/UX & Graphic Designer | Audiens: Creative Lead & Klien Freelance | 3 Proyek: studi kasus desain visual, redesign aplikasi, & branding format P-A-R.',
  tech: 'Nama: [Nama Kamu] | Peran: Junior Data Analyst / AI & Web Enthusiast | Audiens: Tech Recruiter | 3 Proyek: dashboard analisis, aplikasi web mini, & eksperimen data format P-A-R.',
  biz: 'Nama: [Nama Kamu] | Peran: Digital Marketing & Business Analyst | Audiens: Hiring Manager & Pemilik Bisnis | 3 Proyek: kampanye konten, riset pasar, & optimasi penjualan format P-A-R.',
};
const PB_STYLES = {
  haerul: 'Gaya Clean Pro (Referensi muhammadhaerul.tech) — latar #F8F9FA, kartu putih #FFFFFF bertopi warna aksen (#4285F4/#34A853/#EA4335/#FBBC04), teks #202124, font Google Sora (judul) + Inter (isi), tombol pill gelap, tab filter kategori & whitespace lega.',
  dark: 'Gaya Dark Tech Elegan — latar #0F172A & kartu #1E293B, aksen cyan/hijau #38BDF8, teks terang #F8FAFC (kontras tinggi!), font Plus Jakarta Sans + Inter.',
  warm: 'Gaya Warm Editorial Modern — latar krem hangat #FAF8F5 & kartu #FFFFFF, aksen terakota/hijau #137333, font Outfit (judul) + Inter (isi), sudut kartu membulat rapi.',
};
const PB_FEATS = {
  copy: 'Tambahkan tombol Dark/Light Mode di Navbar + tombol "Salin Email" di seksi Kontak yang memunculkan notifikasi "Email Disalin!" selama 2 detik.',
  filter: 'Tambahkan tombol filter kategori proyek interaktif ("Semua", "Utama", "Kampus/Klien") dengan transisi mulus + smooth scroll antar seksi.',
};

function renderBuilderPrompt() {
  const pre = document.getElementById('pb-output');
  if (!pre) return;
  pre.textContent =
`[ROLE]
Bertindaklah sebagai Senior UI/UX Designer & Frontend Developer.

[CONTEXT]
${PB_ROLES[PB_STATE.role]}

[STRUCTURE]
Buat 1 halaman portfolio lengkap 6 seksi:
1) Navbar sticky, 2) Hero (nama, nilai jual, foto assets/foto.jpg, 2 CTA),
3) Tentang Saya (maks 3 kalimat), 4) Skills (badge rapi tanpa % bar),
5) 3 Kartu Proyek (Problem -> Action -> Result), 6) Prestasi + Kontak.

[DESIGN]
${PB_STYLES[PB_STATE.style]}

[INTERAKSI & CONSTRAINTS]
- ${PB_FEATS[PB_STATE.feat]}
- WAJIB HTML, CSS, & JS murni (index.html, style.css, script.js) — tanpa React/npm.
- 100% responsif HP 375px (0 horizontal scroll) & object-fit: cover pada foto.
- DILARANG memakai Lorem Ipsum atau data fiktif; sisakan tanda [ISI ...] jika perlu.`;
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
// SIM #5 (S21): LAB DEBUGGING 4 KASUS NYATA
// ============================================================================
const DBG_CASES = [
  {
    title: 'Kasus 1: Teks & Kartu Nabrak di Layar HP (375px)',
    col: 'sync-red',
    before: 'Grid 3 kolom dipaksa muat di layar sempit HP &rarr; teks terpotong &amp; layar harus digeser ke samping (horizontal scroll).',
    after: 'Pada lebar &le; 768px seluruh grid otomatis menumpuk jadi 1 kolom lega dengan <code>overflow-x: hidden</code>.',
    prompt: 'Di layar HP 375px, kartu proyek & navbar masih bergeser ke samping.\nPerbaiki style.css agar pada @media (max-width: 768px) semua grid\nmenjadi 1 kolom, padding 16px, dan 0 horizontal scroll.\nJangan ubah warna & teks Hero yang sudah bagus.',
    tip: '<strong>Tip Pro:</strong> Ambil screenshot mode <code>F12 &rarr; 375px</code> lalu tempelkan langsung bersama prompt di atas!',
  },
  {
    title: 'Kasus 2: Foto Profil Gepeng atau Muncul Ikon Pecah',
    col: 'sync-yellow',
    before: 'HTML masih memakai path <code>C:\\Users\\...</code> atau gambar ditarik paksa tanpa rasio sehingga wajah terlihat gepeng.',
    after: 'Memakai path relatif <code>assets/foto.jpg</code> dengan <code>object-fit: cover</code> &amp; <code>object-position: top</code>.',
    prompt: 'Foto profil saya terlihat penyet / tidak muncul saat dibuka.\nGanti src menjadi path relatif "assets/foto.jpg" (huruf kecil semua),\nset ukuran 220x220px bulat dengan object-fit: cover dan object-position: top.',
    tip: '<strong>Cek Folder:</strong> Pastikan file di folder <code>assets/</code> benar-benar bernama <code>foto.jpg</code> (bukan <code>foto.JPG</code> atau <code>foto.jpg.png</code>).',
  },
  {
    title: 'Kasus 3: Teks Pudar & Kontras Warna Sulit Dibaca',
    col: 'sync-blue',
    before: 'Teks abu-abu muda (<code>#AAAAAA</code>) di atas latar putih atau teks kuning terang menyakiti mata pembaca.',
    after: 'Teks utama kontras tinggi (<code>#202124</code>), teks sekunder tegas (<code>#4B5563</code>), &amp; tombol mudah dilihat.',
    prompt: 'Beberapa teks deskripsi dan tombol terasa terlalu pudar.\nPerbaiki kontras warna di style.css agar memenuhi standar WCAG AA:\nteks utama #202124, teks sekunder #4B5563, dan tombol CTA jelas terbaca.\nJangan ubah struktur HTML dan posisi seksi.',
    tip: '<strong>Alat Cek:</strong> Uji kombinasi warna cepat di <strong>WebAIM Contrast Checker</strong> (Slide 38) — target rasio minimal 4.5:1!',
  },
  {
    title: 'Kasus 4: Menambah Dark Mode & Tombol Salin Email',
    col: 'sync-green',
    before: 'Website masih 100% statis — tombol kontak hanya membuka aplikasi email bawaan yang kadang tidak terpasang di laptop.',
    after: 'Tersedia tombol <strong>Dark/Light Mode</strong> di Navbar &amp; tombol <strong>Salin Email</strong> dengan feedback <em>"Email Disalin!"</em>.',
    prompt: 'Tambahkan 2 fitur JavaScript ringan di script.js tanpa mengubah layout:\n1) Tombol Dark/Light Mode di Navbar memakai CSS variables.\n2) Tombol "Salin Email" di seksi Kontak yang menyalin email ke clipboard\n   lalu menampilkan label "Email Disalin!" selama 2 detik.',
    tip: '<strong>Aturan Emas:</strong> Selalu tambah fitur bonus SETELAH layout utama dan tampilan HP sudah rapi!',
  },
];
let dbgIdx = 0;

function setDbgCase(idx, highlight = true) {
  dbgIdx = idx;
  const c = DBG_CASES[dbgIdx];
  const t = document.getElementById('dbg-title');
  if (!t) return;
  t.textContent = c.title;
  document.getElementById('dbg-before').innerHTML = c.before;
  document.getElementById('dbg-after').innerHTML = c.after;
  document.getElementById('dbg-prompt').textContent = c.prompt;
  document.getElementById('dbg-tip').innerHTML = c.tip;
  _syncCards(['sc-db-0','sc-db-1','sc-db-2','sc-db-3'], highlight ? ('sc-db-' + dbgIdx) : null, c.col);
}

// ============================================================================
// SIM #6 (S22): RESPONSIVE DESIGN SIMULATOR
// ============================================================================
let respMode = 'desk';

function setRespMode(mode) {
  respMode = mode;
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
    nav.textContent = 'Tentang · Proyek · Kontak';
    pill.className = 'pill blue';
    pill.textContent = 'Desktop · 1280px (Grid 3 Kolom)';
    note.style.color = '#1A73E8';
    note.innerHTML = '&#10003; Di layar Laptop 1280px, 3 kartu proyek berjajar lapang 3 kolom dengan menu navigasi lengkap.';
  } else if (mode === 'tab') {
    frame.style.maxWidth = '360px';
    grid.style.gridTemplateColumns = 'repeat(2, 1fr)';
    nav.textContent = 'Tentang · Proyek · Kontak';
    pill.className = 'pill yellow';
    pill.textContent = 'Tablet · 768px (Grid 2 Kolom)';
    note.style.color = '#B06000';
    note.innerHTML = '&#10003; Di layar Tablet 768px, kartu otomatis menyusun ulang menjadi 2 kolom agar tetap lega.';
  } else {
    frame.style.maxWidth = '215px';
    grid.style.gridTemplateColumns = '1fr';
    nav.textContent = '☰ Menu';
    pill.className = 'pill green';
    pill.textContent = 'HP · 375px (1 Kolom · 0 Overflow)';
    note.style.color = '#137333';
    note.innerHTML = '&#10003; Di layar HP 375px, menu jadi ringkas &amp; kartu menumpuk 1 kolom tanpa scroll samping!';
  }
}

// ============================================================================
// SIM #7 (S28): DEPLOY GRATIS SIMULATOR
// ============================================================================
const DEP_DATA = [
  {
    pill: 'Langkah 1/4 · Cek index.html',
    pillCls: 'pill blue',
    col: 'sync-blue',
    html: `<div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#1A73E8;">1. Pintu Masuk Utama Wajib Bernama <code>index.html</code></div>
           <div style="font-size:12px; color:#3C4043;">Server hosting otomatis mencari file <code>index.html</code> di folder paling luar. Jika namanya <code>portfolio.html</code> atau <code>Home.HTML</code>, pengunjung akan melihat error <strong>404 Not Found</strong>!</div>
           <div style="font-family:var(--font-code); font-size:11px; background:#E8F0FE; border-radius:7px; padding:7px 10px; color:#174EA6;">&#10003; portfolio-ku/index.html &nbsp;|&nbsp; &#10005; portfolio-ku/web_saya.html</div>`,
  },
  {
    pill: 'Langkah 2/4 · Path Relatif',
    pillCls: 'pill yellow',
    col: 'sync-yellow',
    html: `<div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#B06000;">2. Samakan Nama File &amp; Pakai Path Relatif</div>
           <div style="font-size:12px; color:#3C4043;">Server Vercel &amp; GitHub berjalan di Linux yang <strong>peka huruf besar-kecil</strong>. Selain itu, server internet tidak bisa mengakses drive <code>C:\\Users\\...</code> di laptopmu.</div>
           <div style="font-family:var(--font-code); font-size:11px; background:#FEF7E0; border-radius:7px; padding:7px 10px; color:#202124;">&#10003; src="assets/foto.jpg" &nbsp;|&nbsp; &#10005; src="C:\\Users\\Budi\\Foto.JPG"</div>`,
  },
  {
    pill: 'Langkah 3/4 · Upload & Import',
    pillCls: 'pill red',
    col: 'sync-red',
    html: `<div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#C5221F;">3. Upload ke GitHub &rarr; Import ke Vercel (atau GitHub Pages)</div>
           <div style="font-size:12px; color:#3C4043;">Buat repositori publik baru di <code>github.com</code> (mis. <code>portfolio</code>) &rarr; unggah <code>index.html</code>, <code>style.css</code>, <code>script.js</code>, &amp; <code>assets/</code> &rarr; klik <strong>Import &rarr; Deploy</strong> di <code>vercel.com</code>!</div>
           <div style="font-family:var(--font-code); font-size:11px; background:#FCE8E6; border-radius:7px; padding:7px 10px; color:#C5221F;">GitHub Repo &rarr; Vercel Import (Framework: Other) &rarr; Klik Deploy!</div>`,
  },
  {
    pill: 'Langkah 4/4 · LIVE HTTPS!',
    pillCls: 'pill green',
    col: 'sync-green',
    html: `<div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#137333;">4. Website Resmi Online 24 Jam dengan Gembok HTTPS!</div>
           <div style="font-size:12px; color:#3C4043;">Dalam ~30 detik link <code>https://namamu.vercel.app</code> (atau <code>username.github.io</code>) langsung menyala! Setiap kali kamu mengunggah revisi baru, website otomatis ikut terbarui.</div>
           <div style="font-family:var(--font-code); font-size:11.5px; background:#E6F4EA; border-radius:7px; padding:7px 10px; color:#137333; font-weight:700;">&#128274; https://nadiaputri-portfolio.vercel.app &mdash; 200 OK (Online!)</div>`,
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
// ULTIMATE SIM (S30): END-TO-END PORTFOLIO AI STUDIO
// ============================================================================
const STUDIO_DATA = [
  {
    pill: 'Tahap 1/5 · Brief 6 Baris',
    badge: 'TAHAP 1 · CONTENT FIRST',
    badgeCls: 'pill blue',
    ttl: 'Menyiapkan Bahan Asli (Tanpa Coding)',
    desc: 'Menulis nama, peran spesifik, 1 kalimat nilai jual, 5 skill, 3 proyek P-A-R, dan menyimpan 1 foto profil asli ke folder <code>assets/foto.jpg</code>.',
    out: '<strong>Output Tahap 1:</strong> Folder <code>portfolio-ku/assets/</code> siap + Brief 6 Baris bebas data palsu.',
    outCls: 'callout',
    vis: `<div style="font-family:var(--font-code); font-size:11px; background:#F8F9FA; border:1px solid #DADCE0; border-radius:9px; padding:11px; line-height:1.55; color:#202124;">
            <strong style="color:#1A73E8;"># BRIEF DIRI 6 BARIS</strong><br/>
            Nama   : Nadia Putri<br/>
            Peran  : Junior Data &amp; UI Enthusiast<br/>
            Proyek : 1) Dashboard UMKM (5j &rarr; 30m) &middot; 2) Redesign Kantin &middot; 3) Riset<br/>
            Foto   : assets/foto.jpg &#10003;
          </div>`,
  },
  {
    pill: 'Tahap 2/5 · Formula R-C-S-D-C',
    badge: 'TAHAP 2 · PROMPT MASTER',
    badgeCls: 'pill red',
    ttl: 'Merakit Spesifikasi Prompt R-C-S-D-C',
    desc: 'Memasukkan Brief 6 Baris ke kerangka <strong>Role, Context, Structure, Design, Constraints</strong> agar AI tidak menghasilkan halaman generik atau teks <em>Lorem Ipsum</em>.',
    out: '<strong>Output Tahap 2:</strong> 1 prompt terstruktur siap tempel ke AI Coding Agent.',
    outCls: 'callout red',
    vis: `<div style="display:grid; grid-template-columns:repeat(5,1fr); gap:6px; text-align:center;">
            <div style="background:#E8F0FE; border-radius:8px; padding:9px 4px; font-size:10.5px; color:#174EA6;"><strong>R</strong><br/>UI/UX Dev</div>
            <div style="background:#FCE8E6; border-radius:8px; padding:9px 4px; font-size:10.5px; color:#C5221F;"><strong>C</strong><br/>Brief Asli</div>
            <div style="background:#FEF7E0; border-radius:8px; padding:9px 4px; font-size:10.5px; color:#B06000;"><strong>S</strong><br/>6 Seksi</div>
            <div style="background:#E6F4EA; border-radius:8px; padding:9px 4px; font-size:10.5px; color:#137333;"><strong>D</strong><br/>Clean Light</div>
            <div style="background:#202124; border-radius:8px; padding:9px 4px; font-size:10.5px; color:#FFF;"><strong>C</strong><br/>HTML/CSS/JS</div>
          </div>
          <div style="font-size:11px; color:#5F6368; text-align:center;">Semua syarat desain, responsif HP, &amp; keaslian data terkunci sejak prompt pertama!</div>`,
  },
  {
    pill: 'Tahap 3/5 · Generate v1',
    badge: 'TAHAP 3 · AI CODING AGENT',
    badgeCls: 'pill yellow',
    ttl: 'AI Agent Menulis 3 File dalam Detik',
    desc: 'AI Coding Agent (Antigravity / Cursor / Claude / Gemini) membuat <code>index.html</code>, <code>style.css</code>, dan <code>script.js</code> secara otomatis di folder lokal.',
    out: '<strong>Output Tahap 3:</strong> Website portfolio versi 1 langsung menyala di browser lokal (80% jadi)!',
    outCls: 'callout yellow',
    vis: `<div style="display:grid; grid-template-columns:1fr 1.2fr; gap:9px; align-items:center;">
            <div style="font-family:var(--font-code); font-size:10.5px; background:#202124; color:#81C995; border-radius:8px; padding:10px; line-height:1.5;">
              &#10003; index.html<br/>&#10003; style.css<br/>&#10003; script.js<br/>&#10003; assets/foto.jpg
            </div>
            <div style="background:#F8FAFF; border:1.5px solid #4285F4; border-radius:8px; padding:10px; font-size:10.8px;">
              <strong style="color:#1A73E8;">Draft v1 Terbuka!</strong><br/>6 seksi sudah berdiri rapi &mdash; tinggal dicek foto, kontras, &amp; tampilan HP.
            </div>
          </div>`,
  },
  {
    pill: 'Tahap 4/5 · Iterasi & Cek HP',
    badge: 'TAHAP 4 · POLISH & RESPONSIF',
    badgeCls: 'pill blue',
    ttl: 'Poles 1 Fokus, Cek HP 375px & Tambah JS',
    desc: 'Lakukan 2–3 putaran revisi presisi (melampirkan screenshot), uji tampilan HP lewat <code>F12 &rarr; 375px</code>, dan pasang tombol <strong>Salin Email / Dark Mode</strong>.',
    out: '<strong>Output Tahap 4:</strong> Tampilan rapi di Laptop &amp; HP (0 horizontal scroll) + interaksi aktif.',
    outCls: 'callout',
    vis: `<div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:9px; align-items:stretch;">
            <div style="background:#FFF; border:1.5px solid #DADCE0; border-radius:9px; padding:9px; font-size:10.5px;">
              <strong style="color:#202124;">Desktop 1280px</strong><br/>3 kartu proyek sejajar, foto bulat <code>object-fit: cover</code>, kontras tajam.
            </div>
            <div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:9px; padding:9px; font-size:10.5px; color:#137333;">
              <strong>HP 375px &#10003;</strong><br/>1 kolom lega &middot; 0 overflow!
            </div>
          </div>`,
  },
  {
    pill: 'Tahap 5/5 · Portfolio Live di Internet!',
    badge: 'TAHAP 5 · PUBLISH & AUDIT',
    badgeCls: 'pill green',
    ttl: 'Deploy Gratis HTTPS & Checklist 10 Poin!',
    desc: 'Unggah folder ke GitHub &rarr; Import di <strong>Vercel</strong> (atau aktifkan GitHub Pages) &rarr; uji link di HP sendiri &rarr; pasang di LinkedIn &amp; CV!',
    out: '<strong>Output Akhir:</strong> URL publik <code>https://namamu.vercel.app</code> aktif 24 jam &amp; 10/10 Checklist lulus!',
    outCls: 'callout green',
    vis: `<div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:10px; padding:12px; display:flex; flex-direction:column; gap:7px;">
            <div style="font-family:var(--font-code); font-size:11.5px; font-weight:700; color:#137333;">&#128274; https://nadiaputri-portfolio.vercel.app</div>
            <div style="display:flex; gap:6px; flex-wrap:wrap; font-size:10px;">
              <span style="background:#FFF; border:1px solid #A8DAB5; border-radius:999px; padding:2px 8px; color:#137333; font-weight:700;">&#10003; HTTPS Gratis</span>
              <span style="background:#FFF; border:1px solid #A8DAB5; border-radius:999px; padding:2px 8px; color:#137333; font-weight:700;">&#10003; Responsif HP</span>
              <span style="background:#FFF; border:1px solid #A8DAB5; border-radius:999px; padding:2px 8px; color:#137333; font-weight:700;">&#10003; 10/10 Checklist</span>
            </div>
          </div>`,
  },
];
let studioStep = 4;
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
  for (let i = 0; i < 5; i++) {
    const n = document.getElementById('st-n' + i);
    if (!n) continue;
    n.classList.remove('active-node', 'done-node');
    if (i < studioStep) n.classList.add('done-node');
    else if (i === studioStep) n.classList.add('active-node');
  }
}

function setStudioStep(idx) { studioStep = idx; renderStudio(); }
function stepStudio() { studioStep = (studioStep + 1) % 5; renderStudio(); }
function resetStudio() { if (studioTimer) toggleStudioPlay(); studioStep = 4; renderStudio(); }
function toggleStudioPlay() {
  const btn = document.getElementById('st-play-btn');
  if (studioTimer) { clearInterval(studioTimer); studioTimer = null; if (btn) btn.innerHTML = '&#9654; Play 5 Tahap'; return; }
  if (btn) btn.innerHTML = '&#9632; Stop';
  studioStep = 0; renderStudio();
  studioTimer = setInterval(() => {
    if (studioStep >= 4) { clearInterval(studioTimer); studioTimer = null; if (btn) btn.innerHTML = '&#9654; Play 5 Tahap'; return; }
    studioStep++; renderStudio();
  }, 1400);
}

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
});

// ============================================================================
// PDF / PPTX EXPANDERS (Multi-state visual snapshots)
// ============================================================================
window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];

// Expander 1: Sim #1 HTML polos vs HTML+CSS+JS lengkap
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

// Expander 2: Sim #3 Prompt Lemah vs Prompt R-C-S-D-C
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

// Expander 3: Sim #5 Debugging Kasus 1 (Layout HP) vs Kasus 4 (Dark Mode + Copy Email)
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

// Expander 4: Sim #6 Responsive Desktop vs Mobile 375px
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

// Expander 5: Sim #7 Deploy Step 0 (index.html) vs Step 3 (HTTPS Live)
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

// Expander 6: Ultimate Studio Step 0 (Brief) vs Step 4 (HTTPS Live)
window.SLIDE_PDF_EXPANDERS.push(({ cloneSlideWithCanvases }) => {
  const slide = document.getElementById('sim-studio-slide');
  if (!slide) return;
  const clones = [0, 4].map((st) => {
    setStudioStep(st);
    return cloneSlideWithCanvases(slide, 'studio-' + st);
  });
  clones.forEach((cl) => slide.parentNode.insertBefore(cl, slide));
  slide.remove();
});
"""
