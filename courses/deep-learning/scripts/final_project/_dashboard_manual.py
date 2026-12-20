"""Generator Panduan Penggunaan Aplikasi Dashboard FrozenVision (A4 PDF 5 Halaman + Markdown).

Dirancang ramah pengguna awam / non-IT, visual-first dengan screenshot live terbaru
dari seluruh 4 Tab (Beranda, Training, Validasi, Pengujian) + 4 Bahasa (ID/EN/DE/FR),
aturan membaca setiap grafik & Grad-CAM, serta panduan deploy link permanen (fixed).
"""

from __future__ import annotations

from pathlib import Path
from typing import Callable


def build_dashboard_manual_html(
    m: dict,
    common_css: str,
    img_b64: Callable[[Path], str],
    p08_assets: Path,
) -> str:
    cp1 = m["cp"]["CP1"]["metrics"]
    cp2 = m["cp"]["CP2"]["metrics"]
    cp3 = m["cp"]["CP3"]["metrics"]
    cp4 = m["cp"]["CP4"]["metrics"]
    cp6 = m["cp"]["CP6"]["metrics"]
    ev = m["eval"]
    ci_acc = ev["bootstrap_ci95"]["overall_accuracy"]
    ci_f1 = ev["bootstrap_ci95"]["overall_macro_f1"]
    cstats = ev["confidence_stats"]

    img_home = img_b64(p08_assets / "ui_tab1_home.png")
    img_train = img_b64(p08_assets / "ui_tab2_train.png")
    img_val = img_b64(p08_assets / "ui_tab3_validation.png")
    img_exp = img_b64(p08_assets / "ui_tab4_explorer.png")
    img_mat = img_b64(p08_assets / "ui_tab4_test.png")
    img_fr = img_b64(p08_assets / "ui_lang_fr.png")
    img_de = img_b64(p08_assets / "ui_lang_de.png")

    extra_css = """
    .step-badge {
      display: inline-flex; align-items: center; justify-content: center;
      width: 18px; height: 18px; border-radius: 50%;
      background: #1A73E8; color: #FFFFFF; font-size: 9px; font-weight: 800;
      margin-right: 5px; flex-shrink: 0;
    }
    .step-badge.g { background: #34A853; }
    .step-badge.r { background: #EA4335; }
    .step-badge.y { background: #FBBC04; color: #202124; }
    .step-row { display: flex; align-items: flex-start; gap: 4px; margin-bottom: 5px; }
    .step-row:last-child { margin-bottom: 0; }
    .shot-frame {
      border: 1.2px solid #DADCE0; border-radius: 9px; padding: 5px;
      background: #F8F9FA; text-align: center;
    }
    .shot-frame img {
      width: 100%; height: auto; object-fit: contain; display: block;
      margin: 0 auto; border-radius: 5px; border: 1px solid #E8EAED;
    }
    .shot-cap {
      font-size: 8.4px; font-weight: 700; color: #5F6368; margin-top: 4px;
    }
    .tag-row { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 4px; }
    """

    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8"/>
<title>FrozenVision — Panduan Penggunaan Aplikasi Dashboard</title>
<style>{common_css}{extra_css}</style>
</head>
<body>

<!-- ===================== HALAMAN 1: PENGENALAN, 4 TAB, SIDEBAR & 4 BAHASA ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div style="background:linear-gradient(135deg,#F4F8FF 0%,#F1FAF4 100%); border:1.5px solid #C6DAFC; border-radius:14px; padding:13px 16px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
        <span class="pill blue">PANDUAN PENGGUNA APLIKASI WEB</span>
        <span class="pill green">4 BAHASA (ID &middot; EN &middot; DE &middot; FR) &middot; 100% PURE CNN</span>
      </div>
      <h1>&#10052;&#65039; <span class="hl-b">Frozen</span><span class="hl-g">Vision</span> &mdash; Panduan Penggunaan Dashboard</h1>
      <p style="font-size:10.3px; color:#202124;">
        Buku panduan praktis untuk menggunakan aplikasi web &amp; dashboard analisis <strong>FrozenVision</strong> &mdash; mulai dari memprediksi foto figurin Frozen secara langsung, mengatur batas kepercayaan (<em>Guardrail Threshold</em>), membaca peta panas <strong>Grad-CAM</strong>, hingga menelusuri performa <em>Training</em>, <em>Validation</em>, dan <em>Test Set</em> dalam <strong>4 bahasa</strong>.
      </p>
      <div class="grid-4" style="margin-top:9px;">
        <div class="kpi"><div class="kpi-lbl">Tab 1 &middot; Beranda</div><div class="kpi-val">Live AI</div><div class="kpi-sub">Upload / Kamera / 1-Klik</div></div>
        <div class="kpi g"><div class="kpi-lbl">Tab 2 &middot; Training</div><div class="kpi-val">240 Foto</div><div class="kpi-sub">Kurva Epoch, LR &amp; Bobot</div></div>
        <div class="kpi y"><div class="kpi-lbl">Tab 3 &middot; Validasi</div><div class="kpi-val">63 Foto</div><div class="kpi-sub">Good Fit &amp; Seleksi C1&ndash;C5</div></div>
        <div class="kpi r"><div class="kpi-lbl">Tab 4 &middot; Pengujian</div><div class="kpi-val">40 Foto</div><div class="kpi-sub">Explorer 5/5 &amp; Matrix</div></div>
      </div>
    </div>

    <div>
      <div class="kicker">PANEL KONTROL UTAMA</div>
      <h2>1. Mengenal Sidebar (Panel Pengaturan di Sisi Kiri)</h2>
      <table class="tbl">
        <thead>
          <tr><th style="width:28%;">Kontrol Sidebar</th><th style="width:44%;">Fungsi &amp; Cara Pakai</th><th style="width:28%;">Nilai Default / Catatan</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>&#127760; Pemilih Bahasa</strong></td>
            <td>Mengubah 100% teks antarmuka, judul grafik, label tabel, dan label latar (<em>Polos/Ramai &rarr; Plain/Busy &rarr; Schlicht/Unruhig &rarr; Uni/Charg&eacute;</em>) secara instan.</td>
            <td><strong>4 Bahasa:</strong> ID, EN, DE, FR<br/><em>({cp6['i18n_keys']} kunci terjemahan)</em></td>
          </tr>
          <tr>
            <td><strong>Info Model Ringkas</strong></td>
            <td>Menampilkan identitas model CNN aktif, ukuran file bobot, dan jumlah parameter yang dimuat ke memori.</td>
            <td><code>FrozenVision-CNN-v1</code><br/><code>{cp3['model_size_mb']} MB</code> &middot; <code>{cp2['params']:,}</code> params</td>
          </tr>
          <tr>
            <td><strong>Batas Yakin / Threshold</strong></td>
            <td>Menggeser ambang batas minimum (<code>30%&ndash;85%</code>) agar model hanya menjawab yakin jika probabilitasnya melewati garis merah.</td>
            <td>Default <strong>50%</strong><br/><em>(Lebih tinggi = lebih hati-hati)</em></td>
          </tr>
          <tr>
            <td><strong>Toggle Fokus Grad-CAM</strong></td>
            <td>Menyalakan/mematikan peta panas visual (<em>layer</em> <code>relu_4</code>) untuk melihat area piksel yang paling memengaruhi CNN.</td>
            <td>Default <strong>Aktif (ON)</strong></td>
          </tr>
          <tr>
            <td><strong>Toggle Letterbox 512&times;512</strong></td>
            <td>Menampilkan wujud persis gambar persegi <code>512&times;512</code> berbingkai hitam yang diterima CNN (pencegahan distorsi &amp; <em>anti-skew</em>).</td>
            <td>Default <strong>Mati (OFF)</strong><br/><em>(Aktifkan untuk inspeksi teknis)</em></td>
          </tr>
          <tr>
            <td><strong>Expander Batasan Closed-Set</strong></td>
            <td>Klik untuk membaca pengingat bahwa model hanya mengenali 5 figurin (<em>Anna, Christoph, Elsa, Olaf, Sven</em>) dan tidak mengenal objek di luar 5 kelas tersebut.</td>
            <td>Terlipat rapi agar layar tetap bersih</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div>
      <div class="kicker">DUKUNGAN INTERNASIONAL</div>
      <h2>2. Tampilan Otomatis 4 Bahasa (Indonesia &middot; English &middot; Deutsch &middot; Fran&ccedil;ais)</h2>
      <div class="grid-2">
        <div class="shot-frame">
          <img src="{img_de}" style="max-height:175px;"/>
          <div class="shot-cap">Mode Bahasa Jerman (Deutsch) &mdash; Seluruh Tab, Grafik &amp; Sidebar Terjemahan Penuh</div>
        </div>
        <div class="shot-frame">
          <img src="{img_fr}" style="max-height:175px;"/>
          <div class="shot-cap">Mode Bahasa Prancis (Fran&ccedil;ais) &mdash; Label Latar Uni/Charg&eacute; &amp; Narasi Visual Lengkap</div>
        </div>
      </div>
    </div>

    <div class="card blue" style="padding:8px 12px;">
      <p style="font-size:9.3px; color:#202124;">
        <strong>Tips Navigasi Cepat:</strong> Di layar laptop kecil atau ponsel, klik ikon panah <code>&gt;</code> di pojok kiri atas untuk membuka/menutup sidebar. Seluruh perubahan bahasa maupun slider <em>Threshold</em> langsung memperbarui <strong>Tab 1 (Beranda)</strong> dan <strong>Tab 4 (Pengujian)</strong> tanpa perlu memuat ulang halaman.
      </p>
    </div>
  </div>
  <div class="ftr">
    <span>FrozenVision &middot; Panduan Penggunaan Aplikasi Dashboard</span>
    <span>Halaman 1 / 5</span>
  </div>
</section>

<!-- ===================== HALAMAN 2: TAB 1 BERANDA (LIVE CLASSIFIER) ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div class="hdr">
      <div><div class="kicker">TAB 1 &middot; LIVE CLASSIFIER</div><h2 style="margin:0;">3. Menggunakan Halaman Beranda (Prediksi Foto Langsung)</h2></div>
      <span class="pill blue">CONTOH 1-KLIK &middot; UPLOAD &middot; KAMERA</span>
    </div>

    <div class="shot-frame">
      <img src="{img_home}" style="max-height:295px;"/>
      <div class="shot-cap">Tampilan Tab 1 (Beranda) &mdash; Strip 5 Figurin 1-Klik, Foto Asli vs Fokus Grad-CAM, Kartu Keputusan Guardrail &amp; Grafik Probabilitas Softmax</div>
    </div>

    <div class="grid-2">
      <div class="card surface">
        <h3>A. 3 Cara Memasukkan Foto</h3>
        <div class="step-row"><span class="step-badge">1</span><p><strong>Contoh 1-Klik (Paling Cepat):</strong> Klik tombol nama karakter (<em>Anna, Christoph, Elsa, Olaf, Sven</em>) di bawah galeri mini. Tombol biru menandai foto yang sedang diuji.</p></div>
        <div class="step-row"><span class="step-badge g">2</span><p><strong>Upload Foto:</strong> Pilih radio <em>Upload Foto</em>, lalu seret atau pilih file <code>JPG / JPEG / PNG</code> dari komputer atau galeri HP.</p></div>
        <div class="step-row"><span class="step-badge y">3</span><p><strong>Kamera Langsung:</strong> Pilih radio <em>Kamera</em>, izinkan akses kamera browser, arahkan ke figurin, lalu klik tombol potret.</p></div>
      </div>

      <div class="card surface">
        <h3>B. Memahami Kartu Keputusan &amp; Guardrail</h3>
        <div class="step-row"><span class="step-badge g">&#10003;</span><p><strong>Kartu Aksen Hijau (<code>YAKIN &middot; &ge; 50%</code>):</strong> Probabilitas tertinggi melewati batas <em>Threshold</em>. Menampilkan nama karakter, skor persen, dan waktu proses CPU (ms).</p></div>
        <div class="step-row"><span class="step-badge y">!</span><p><strong>Kartu Aksen Kuning (<code>TIDAK YAKIN &middot; &lt; 50%</code>):</strong> Model ragu (misalnya latar terlalu ramai atau bukan 5 figurin). Sistem sengaja <strong>menahan tebakan</strong> dan tetap memberi info tebakan teratas secara transparan.</p></div>
      </div>
    </div>

    <div>
      <div class="kicker">CARA MEMBACA VISUAL DI TAB 1</div>
      <h2>4. Memahami 3 Visual Utama di Halaman Beranda</h2>
      <div class="grid-3">
        <div class="card blue">
          <h3>&#128293; Fokus CNN (Grad-CAM)</h3>
          <p>Warna <strong>merah/kuning</strong> menandai area piksel yang paling kuat memengaruhi prediksi CNN pada layer <code>relu_4</code>; warna ungu berarti latar diabaikan.</p>
          <p style="margin-top:4px; font-size:8.8px; color:#1A73E8;"><strong>Penting:</strong> Ini adalah <em>indikasi fokus kasar</em>, <strong>bukan bukti kausal</strong> mutlak.</p>
        </div>
        <div class="card green">
          <h3>&#128202; Grafik Probabilitas Softmax</h3>
          <p>Menampilkan peluang untuk kelima karakter (total <code>100%</code>). <strong>Garis merah putus-putus</strong> adalah posisi <em>Threshold</em> dari sidebar.</p>
          <p style="margin-top:4px; font-size:8.8px; color:#137333;">Batang di sebelah kanan garis merah berarti lolos <em>Guardrail</em>. Klik <strong>Lihat rincian tabel Top-3</strong> untuk angka detail.</p>
        </div>
        <div class="card yellow">
          <h3>&#128444;&#65039; Input Letterbox 512&times;512</h3>
          <p>Jika toggle <em>Letterbox</em> diaktifkan, Anda melihat gambar asli yang dipadatkan proporsional ke kanvas persegi <code>512&times;512</code> dengan bingkai hitam + rotasi EXIF otomatis.</p>
          <p style="margin-top:4px; font-size:8.8px; color:#9A5500;">Menjamin input produksi 100% identik dengan tahap latih (<em>anti Training-Serving Skew</em>).</p>
        </div>
      </div>
    </div>
  </div>
  <div class="ftr">
    <span>FrozenVision &middot; Panduan Penggunaan Aplikasi Dashboard</span>
    <span>Halaman 2 / 5</span>
  </div>
</section>

<!-- ===================== HALAMAN 3: TAB 2 (TRAINING) & TAB 3 (VALIDASI) ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div class="hdr">
      <div><div class="kicker">TAB 2 &amp; TAB 3 &middot; ANALITIK PROSES BELAJAR MODEL</div><h2 style="margin:0;">5. Membaca Halaman Training &amp; Validasi</h2></div>
      <span class="pill green">240 TRAIN &middot; 63 VALIDASI &middot; 5 KANDIDAT CNN</span>
    </div>

    <div class="card" style="padding:9px 11px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
        <h3 style="margin:0; font-size:12px;">&#127947;&#65039; Tab 2 &mdash; Halaman Training (Rekam Jejak Belajar Model)</h3>
        <span class="pill blue">Run A (Tanpa Aug &#9733;) vs Run B (Augmentasi)</span>
      </div>
      <div class="grid-2" style="align-items:center;">
        <div class="shot-frame">
          <img src="{img_train}" style="max-height:195px;"/>
          <div class="shot-cap">Tab 2: 4 Kartu KPI, Kurva Train Loss &amp; Accuracy, Jadwal LR &amp; Bobot Kelas</div>
        </div>
        <div style="display:flex; flex-direction:column; gap:5px;">
          <p><strong>4 Kartu KPI Atas:</strong> Meringkas jumlah data latih (<code>240</code> foto: 182 Polos, 58 Ramai), arsitektur pemenang (<code>C2 &middot; 4-Blok GAP</code>, <code>{cp2['params']:,}</code> parameter), durasi epoch (<code>44</code> epoch, titik terbaik di <strong>Epoch 32</strong>), serta optimizer <code>Adam 1e-3</code>.</p>
          <p><strong>Tombol Pilihan Eksperimen:</strong> Gunakan tombol radio untuk meninjau <code>Run A &middot; Tanpa Aug (&#9733;)</code>, <code>Run B &middot; Augmentasi</code>, atau <code>Bandingkan A vs B</code> secara berdampingan.</p>
          <p><strong>Cara Membaca Grafik:</strong></p>
          <ul class="clean" style="margin-top:0;">
            <li><strong>Train Loss &amp; Accuracy:</strong> Garis vertikal putus-putus menandai <em>Best Epoch</em>. Penurunan Loss stabil menunjukkan CNN benar-benar mempelajari pola warna &amp; siluet figurin.</li>
            <li><strong>Jadwal Learning Rate:</strong> Tangga turun otomatis (<code>ReduceLROnPlateau</code>) saat perbaikan mulai melambat agar pembaruan bobot lebih halus.</li>
            <li><strong>Bobot Kelas (<code>class_weight</code>):</strong> Karakter dengan foto lebih sedikit mendapat bobot penalti lebih tinggi agar model adil. Klik expander bawah untuk melihat tabel layer CNN.</li>
          </ul>
        </div>
      </div>
    </div>

    <div class="card" style="padding:9px 11px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:5px;">
        <h3 style="margin:0; font-size:12px;">&#9989; Tab 3 &mdash; Halaman Validasi (Diagnosis Fit &amp; Seleksi Model)</h3>
        <span class="pill green">Val Acc 54.0% &middot; Val Macro-F1 49.5%</span>
      </div>
      <div class="grid-2" style="align-items:center;">
        <div class="shot-frame">
          <img src="{img_val}" style="max-height:195px;"/>
          <div class="shot-cap">Tab 3: Perbandingan Train vs Val Loss/Acc &amp; Seleksi 5 Kandidat CNN (C1&ndash;C5)</div>
        </div>
        <div style="display:flex; flex-direction:column; gap:5px;">
          <p><strong>4 Kartu KPI Validasi:</strong> Menampilkan ukuran set validasi (<code>63</code> foto), <code>Val Accuracy 54.0%</code> (<code>+31.8 pp</code> di atas baseline tebakan acak), <code>Val Macro-F1 49.5%</code>, dan <code>Best Val Loss 1.1973</code> yang memicu <em>EarlyStopping</em>.</p>
          <p><strong>Cara Membaca Kurva Train vs Val:</strong></p>
          <ul class="clean" style="margin-top:0;">
            <li><strong>Run A (&#9733; Good Fit):</strong> Kurva <code>Val Loss</code> turun selaras bersama <code>Train Loss</code> hingga Epoch 32 tanpa jarak overfit ekstrem.</li>
            <li><strong>Run B (Underfitting):</strong> Augmentasi terlalu agresif untuk dataset kecil membuat <code>Val Loss</code> tertahan tinggi &mdash; inilah bukti objektif mengapa <strong>Run A</strong> dipilih.</li>
          </ul>
          <p><strong>Seleksi 5 Kandidat (C1&ndash;C5):</strong> Grafik batang &amp; tabel di bagian bawah membandingkan 5 rancangan CNN murni. Batang <strong>hijau (C2)</strong> menang telak (<code>Val F1 41.8%</code> saat seleksi cepat) sekaligus sangat ringan.</p>
        </div>
      </div>
    </div>

    <div class="card yellow" style="padding:8px 12px;">
      <p style="font-size:9.3px; color:#202124;">
        <strong>Mengapa Validasi &amp; Test Dipisah?</strong> Data <em>Validation</em> (<code>63</code> foto) dipakai selama eksperimen untuk memilih arsitektur terbaik (<code>C2</code>) dan waktu berhenti terbaik (<code>Epoch 32</code>). Data <em>Test</em> (<code>40</code> foto di Tab 4) baru disentuh <strong>sekali di akhir</strong> agar penilaian performa benar-benar jujur seperti ujian sungguhan.
      </p>
    </div>
  </div>
  <div class="ftr">
    <span>FrozenVision &middot; Panduan Penggunaan Aplikasi Dashboard</span>
    <span>Halaman 3 / 5</span>
  </div>
</section>

<!-- ===================== HALAMAN 4: TAB 4 PENGUJIAN (2 MODE LENGKAP) ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div class="hdr">
      <div><div class="kicker">TAB 4 &middot; EVALUASI JUJUR TEST SET (40 FOTO)</div><h2 style="margin:0;">6. Menggunakan Halaman Pengujian (2 Mode Analisis)</h2></div>
      <span class="pill red">5/5 KARAKTER SEIMBANG (8 FOTO / KARAKTER)</span>
    </div>

    <div class="card surface" style="padding:7px 11px;">
      <p style="font-size:9.4px;">
        <strong>4 Kartu KPI Atas</strong> merangkum hasil ujian akhir pada <code>40</code> foto Test (<strong>seimbang 5/5 karakter:</strong> masing-masing <code>8</code> foto = <code>4 Polos + 4 Ramai</code>): <strong>Test Accuracy {cp4['test_acc']:.1f}%</strong> (<em>CI 95%: [{ci_acc['ci_low']}%, {ci_acc['ci_high']}%]</em>), <strong>Test Macro-F1 {cp4['test_macro_f1']:.1f}%</strong> (<em>CI 95%: [{ci_f1['ci_low']}%, {ci_f1['ci_high']}%]</em>), jurang <strong>Polos {cp4['polos_acc']:.0f}% vs Ramai {cp4['ramai_acc']:.0f}%</strong> (<em>Gap +25 pp</em>), dan rata-rata <strong>Confidence Benar {cstats['correct_mean']:.1f}% vs Salah {cstats['wrong_mean']:.1f}%</strong>. Di bawah KPI terdapat <strong>2 tombol mode tampilan</strong> agar halaman tetap ringkas:
      </p>
    </div>

    <div class="grid-2">
      <div class="card" style="padding:9px 10px;">
        <h3 style="color:#1A73E8;">Mode 1 &middot; &#128300; Eksplorasi 40 Foto Test</h3>
        <div class="shot-frame" style="margin:5px 0;">
          <img src="{img_exp}" style="max-height:185px;"/>
          <div class="shot-cap">Filter Karakter/Latar/Status, Tombol &lsaquo;/&rsaquo;, Grad-CAM &amp; Analisis Otomatis</div>
        </div>
        <ul class="clean">
          <li><strong>Strip Cakupan 5/5:</strong> Memastikan kelima karakter (<em>Anna, Christoph, Elsa, Olaf, Sven</em>) masing-masing hadir <code>8</code> foto (<code>4P/4R</code>).</li>
          <li><strong>3 Filter Instan:</strong> Saring berdasarkan <em>Karakter Asli</em>, <em>Kondisi Latar</em> (Polos/Ramai), atau <em>Status Hasil</em> (Benar/Salah).</li>
          <li><strong>Navigasi Cepat:</strong> Pilih foto dari dropdown atau klik tombol <code>&#9664; Sebelumnya</code> / <code>Berikutnya &#9654;</code>.</li>
          <li><strong>Ringkasan Analisis Otomatis:</strong> Mengelompokkan tiap foto ke 4 diagnosis (<em>Benar &amp; Yakin</em>, <em>Benar tapi Ragu</em>, <em>Salah tapi Ditahan Guardrail</em>, atau <em>Salah &amp; Overconfident</em>) beserta alasan visualnya.</li>
        </ul>
      </div>

      <div class="card" style="padding:9px 10px;">
        <h3 style="color:#137333;">Mode 2 &middot; &#128202; Matrix, F1 &amp; Guardrail</h3>
        <div class="shot-frame" style="margin:5px 0;">
          <img src="{img_mat}" style="max-height:185px;"/>
          <div class="shot-cap">Toggle Semua/Polos/Ramai, Confusion Matrix 5&times;5 &amp; F1-Score per Karakter</div>
        </div>
        <ul class="clean">
          <li><strong>Filter Kondisi Grafik:</strong> Klik <code>Semua (40)</code>, <code>Polos (20)</code>, atau <code>Ramai (20)</code> untuk melihat perubahan kesalahan di latar sulit.</li>
          <li><strong>Confusion Matrix 5&times;5:</strong> Angka di <strong>garis diagonal</strong> adalah tebakan benar; angka di luar diagonal menunjukkan pasangan karakter yang tertukar (mis. <em>Sven</em> sering dikira <em>Olaf</em>).</li>
          <li><strong>F1-Score per Karakter:</strong> Hijau (<code>&ge;50%</code>) kuat, kuning sedang, merah (<code>0%</code>) menandai <em>blind spot</em> model v1 (<em>Elsa &amp; Sven</em>).</li>
          <li><strong>Simulator Guardrail &amp; Expander:</strong> Geser slider sidebar untuk melihat perubahan <em>Coverage</em> (foto terjawab) vs akurasi efektif. Klik expander bawah untuk tabel lengkap Precision/Recall/F1 &amp; rencana perbaikan v2.</li>
        </ul>
      </div>
    </div>

    <div class="card red" style="padding:8px 12px;">
      <p style="font-size:9.3px; color:#202124;">
        <strong>Cara Cepat Menemukan Kelemahan Model:</strong> Di <strong>Mode 1</strong>, ubah filter <em>Status Hasil</em> ke <strong>Salah</strong> dan <em>Kondisi Latar</em> ke <strong>Ramai</strong> &rarr; amati peta panas <strong>Grad-CAM</strong>: warna merah sering menyebar ke benda-benda latar belakang, membuktikan mengapa model v1 butuh tambahan foto latar beragam pada iterasi v2.
      </p>
    </div>
  </div>
  <div class="ftr">
    <span>FrozenVision &middot; Panduan Penggunaan Aplikasi Dashboard</span>
    <span>Halaman 4 / 5</span>
  </div>
</section>

<!-- ===================== HALAMAN 5: CARA MENJALANKAN, DEPLOY PERMANEN & TROUBLESHOOTING ===================== -->
<section class="page">
  <div class="top-ribbon"></div>
  <div class="page-body">
    <div class="hdr">
      <div><div class="kicker">PUBLIKASI &amp; OPERASIONAL</div><h2 style="margin:0;">7. Cara Menjalankan, Deploy Link Permanen (Fixed) &amp; Troubleshooting</h2></div>
      <span class="pill dark">LOKAL &middot; COLAB &middot; CLOUD 24/7</span>
    </div>

    <div class="grid-3">
      <div class="card surface">
        <span class="pill yellow" style="margin-bottom:5px;">TEMPORARY LINK</span>
        <h3>1. Preview di Google Colab</h3>
        <p>Cocok untuk demonstrasi cepat saat praktikum tanpa instalasi apa pun di laptop.</p>
        <ul class="clean">
          <li>Jalankan notebook di Google Colab hingga tahap deployment.</li>
          <li>Aktifkan <code>LAUNCH_COLAB_PREVIEW = True</code> lalu klik tombol <code>Buka FrozenVision Live</code>.</li>
          <li><strong>Sifat URL:</strong> Sementara (<code>*.trycloudflare.com</code>), mati otomatis saat sesi Colab selesai.</li>
        </ul>
      </div>

      <div class="card blue">
        <span class="pill blue" style="margin-bottom:5px;">OFFLINE / LAPTOP</span>
        <h3>2. Jalankan di Laptop Lokal</h3>
        <p>Cocok untuk pemakaian pribadi tanpa internet setelah paket terpasang.</p>
        <pre style="margin-top:6px;"><code>cd 04_web_app/FrozenVision
pip install -r requirements.txt
streamlit run app.py</code></pre>
        <p style="margin-top:5px; font-size:8.7px;">Buka <code>http://localhost:8501</code> di browser. File <code>requirements.txt</code> otomatis memilih <code>tensorflow-cpu</code> (Win/Linux) atau <code>tensorflow</code> (macOS).</p>
      </div>

      <div class="card green">
        <span class="pill green" style="margin-bottom:5px;">FIXED LINK 24/7 GRATIS</span>
        <h3>3. Deploy Permanen ke Cloud</h3>
        <p>URL <strong>tetap/permanen</strong> dan bisa dibuka dari HP siapa saja:</p>
        <ul class="clean">
          <li><strong>Streamlit Cloud:</strong> Upload isi <code>FrozenVision.zip</code> ke GitHub &rarr; konek di <code>share.streamlit.io</code> &rarr; <strong>wajib Python 3.11</strong> &rarr; dapat <code>https://&lt;nama&gt;.streamlit.app</code>.</li>
          <li><strong>Hugging Face Spaces (16 GB RAM):</strong> Buat Space SDK <strong>Docker</strong> &rarr; upload isi folder <code>FrozenVision/</code> (termasuk <code>Dockerfile</code>).</li>
        </ul>
      </div>
    </div>

    <div>
      <div class="kicker">TIPS KUALITAS FOTO &amp; PEMECAHAN MASALAH</div>
      <h2>8. Checklist Foto Optimal &amp; Troubleshooting Cepat</h2>
      <div class="grid-2">
        <div class="card green">
          <h3>&#128248; Tips Foto agar Prediksi Paling Akurat</h3>
          <ul class="clean">
            <li><strong>Gunakan latar polos terang</strong> (dinding putih/krem atau kertas polos) &mdash; akurasi model di latar polos <code>2&times;</code> lebih tinggi (<code>50%</code> vs <code>25%</code>).</li>
            <li><strong>Posisikan figurin tegak di tengah</strong> dan pastikan figurin terlihat jelas (tidak terlalu jauh/kecil atau terpotong).</li>
            <li><strong>Pencahayaan merata:</strong> hindari bayangan keras tepat di wajah/kostum figurin.</li>
            <li><strong>Ingat Closed-Set:</strong> hanya potret 5 karakter Frozen (<em>Anna, Christoph, Elsa, Olaf, Sven</em>).</li>
          </ul>
        </div>
        <div class="card surface">
          <h3>&#128736;&#65039; Pertanyaan &amp; Solusi Cepat (FAQ)</h3>
          <table class="tbl" style="margin-top:3px;">
            <tbody>
              <tr><td style="width:38%;"><strong>Kenapa status &ldquo;TIDAK YAKIN&rdquo;?</strong></td><td>Skor di bawah <em>Threshold</em> (default 50%). Coba foto ulang dengan latar polos atau turunkan slider di sidebar.</td></tr>
              <tr><td><strong>Deploy Streamlit Cloud gagal install TF?</strong></td><td>Pastikan pada menu <em>Advanced settings</em> dipilih <strong>Python 3.11</strong> (bukan 3.13).</td></tr>
              <tr><td><strong>Web Cloud terasa tidur (<em>sleep</em>)?</strong></td><td>Layanan gratis tidur saat lama tidak dibuka. Klik tombol <strong>Yes, get this app back up!</strong> &mdash; link permanen tetap sama.</td></tr>
              <tr><td><strong>Bahasa tidak berubah penuh?</strong></td><td>Tunggu 1&ndash;2 detik hingga indikator kanan atas selesai berputar; seluruh 4 tab akan terjemah otomatis.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <div class="card blue" style="padding:8px 12px;">
      <p style="font-size:9.3px; color:#202124;">
        <strong>Lokasi File Paket Aplikasi:</strong> Folder siap pakai berada di <code>04_web_app/FrozenVision/</code> dan arsip siap upload GitHub/Cloud berada di <code>03_outputs/FrozenVision.zip</code> (<code>~2.95 MB</code>, <code>66</code> file). Untuk panduan lengkap proses data &amp; training CNN dari awal hingga akhir, buka <code>00_README_PANDUAN.pdf</code>.
      </p>
    </div>
  </div>
  <div class="ftr">
    <span>FrozenVision &middot; Panduan Penggunaan Aplikasi Dashboard</span>
    <span>Halaman 5 / 5</span>
  </div>
</section>

</body>
</html>
"""


def build_dashboard_manual_md(m: dict) -> str:
    cp2 = m["cp"]["CP2"]["metrics"]
    cp3 = m["cp"]["CP3"]["metrics"]
    cp4 = m["cp"]["CP4"]["metrics"]
    cp6 = m["cp"]["CP6"]["metrics"]
    cstats = m["eval"]["confidence_stats"]

    return f"""# ❄️ FrozenVision — Panduan Penggunaan Aplikasi Dashboard

> **Versi PDF cetak rapi (5 halaman A4 bergambar):** buka **`00_PANDUAN_DASHBOARD_FROZENVISION.pdf`** (atau salinannya di `04_web_app/PANDUAN_DASHBOARD_FROZENVISION.pdf`).

**FrozenVision** adalah aplikasi web & dashboard analitik berbasis **100% Pure CNN** (`{cp3['model_size_mb']} MB`, `{cp2['params']:,}` parameter) untuk mengklasifikasikan 5 figur karakter Frozen (*Anna, Christoph, Elsa, Olaf, Sven*) sekaligus menelusuri performa *Training*, *Validation*, dan *Test Set* dalam **4 bahasa (`🇮🇩 Indonesia · 🇬🇧 English · 🇩🇪 Deutsch · 🇫🇷 Français`)**.

---

## 1. Panel Kontrol Sidebar (Sisi Kiri)
| Kontrol | Fungsi | Default |
|---|---|---|
| **🌐 Bahasa** | Mengubah 100% teks UI, judul grafik, tabel, & label kondisi latar (`Polos/Ramai` ↔ `Plain/Busy` ↔ `Schlicht/Unruhig` ↔ `Uni/Chargé`). | 4 Bahasa (`{cp6['i18n_keys']}` kunci) |
| **Info Model** | Menampilkan identitas model aktif, ukuran file, dan jumlah parameter. | `FrozenVision-CNN-v1` (`{cp3['model_size_mb']} MB`) |
| **Batas Yakin / Threshold** | Slider `30%–85%` untuk mengatur ambang minimal *Guardrail*. | `50%` |
| **Fokus Grad-CAM** | Menampilkan peta panas visual (`relu_4`) area piksel yang paling memengaruhi CNN. | Aktif (`ON`) |
| **Input Letterbox 512×512** | Menampilkan gambar persegi `512×512` berbingkai hitam yang diterima CNN (*anti-skew*). | Mati (`OFF`) |
| **Batasan Closed-Set** | Expander ringkas mengenai batas 5 kelas karakter Frozen. | Terlipat rapi |

---

## 2. Panduan 4 Halaman (Tab) Dashboard

### Tab 1 — 🏠 Beranda (Live Classifier)
1. **Pilih sumber foto:**
   - **Contoh 1-Klik:** klik tombol nama karakter (*Anna, Christoph, Elsa, Olaf, Sven*) di bawah galeri mini.
   - **Upload Foto:** unggah file `JPG / JPEG / PNG` dari perangkat.
   - **Kamera:** potret langsung menggunakan kamera HP atau webcam.
2. **Baca Kartu Keputusan Guardrail:**
   - **Hijau (`YAKIN · ≥ Threshold`):** prediksi melampaui batas kepercayaan.
   - **Kuning (`TIDAK YAKIN · < Threshold`):** model ragu dan menahan tebakan demi keamanan.
3. **Baca 3 Visual:**
   - **Grad-CAM (`relu_4`):** warna merah/kuning menunjukkan area fokus piksel CNN (*indikasi kasar, bukan bukti kausal*).
   - **Grafik Probabilitas Softmax:** batang di kanan garis merah putus-putus berarti lolos *Guardrail*. Buka expander **Top-3** untuk rincian skor.
   - **Input Letterbox 512×512:** memastikan input produksi identik dengan tahap latih (*anti Training-Serving Skew*).

### Tab 2 — 🏋️ Training
- **4 Kartu KPI:** `240` foto latih (`182` Polos, `58` Ramai), arsitektur `C2 · 4-Blok GAP`, `44` epoch (terbaik `Epoch 32`), dan optimizer `Adam 1e-3`.
- **Pilihan Run:** bandingkan **`Run A · Tanpa Aug (★)`**, **`Run B · Augmentasi`**, atau **`Bandingkan A vs B`**.
- **Grafik:** Kurva *Train Loss & Accuracy* (garis vertikal = *Best Epoch*), jadwal penurunan *Learning Rate* (`ReduceLROnPlateau`), tabel *Bobot Kelas* (`class_weight`), dan expander spesifikasi layer CNN.

### Tab 3 — ✅ Validasi
- **4 Kartu KPI:** `63` foto validasi, `Val Accuracy 54.0%`, `Val Macro-F1 49.5%`, dan `Best Val Loss 1.1973` (*EarlyStopping* di Epoch 32).
- **Kurva Train vs Val:** membuktikan **Run A** (*Good Fit*) unggul atas **Run B** (*Underfitting*).
- **Seleksi 5 Kandidat (`C1–C5`):** membandingkan 5 variasi CNN murni; kandidat **`C2`** (hijau) menang dengan keseimbangan akurasi dan ukuran paling ringan.

### Tab 4 — 🧪 Pengujian (2 Mode Analisis)
Menampilkan evaluasi jujur pada **`40` foto Test Set seimbang 5/5 karakter** (`8` foto per karakter = `4` Polos + `4` Ramai):
- **KPI Utama:** Test Accuracy `{cp4['test_acc']:.1f}%`, Macro-F1 `{cp4['test_macro_f1']:.1f}%`, Polos `{cp4['polos_acc']:.0f}%` vs Ramai `{cp4['ramai_acc']:.0f}%`, Confidence Benar `{cstats['correct_mean']:.1f}%` vs Salah `{cstats['wrong_mean']:.1f}%`.
- **Mode 1 (`🔬 Eksplorasi 40 Foto Test`):** filter berdasarkan *Karakter Asli*, *Kondisi Latar*, dan *Status Hasil* + tombol `◀ Sebelumnya / Berikutnya ▶`, Grad-CAM live, dan **Ringkasan Analisis Otomatis**.
- **Mode 2 (`📊 Matrix, F1 & Guardrail`):** toggle `Semua (40) / Polos (20) / Ramai (20)`, **Confusion Matrix 5×5** (diagonal = benar), **F1-Score per Karakter**, **Simulator Guardrail**, serta expander tabel lengkap Precision/Recall/F1 & keterbatasan v1.

---

## 3. Cara Menjalankan & Deploy Link Permanen (Fixed)

### A. Preview Cepat di Google Colab *(Link Temporary)*
Jalankan notebook di Google Colab lalu aktifkan `LAUNCH_COLAB_PREVIEW = True`. URL `https://*.trycloudflare.com` hanya aktif selama sesi Colab berjalan.

### B. Menjalankan di Laptop Lokal
```bash
cd 04_web_app/FrozenVision
pip install -r requirements.txt
streamlit run app.py
```

### C. Deploy Permanen Gratis *(Link Fixed 24/7)*
1. **Streamlit Community Cloud (`https://<nama>.streamlit.app`):**
   - Ekstrak `03_outputs/FrozenVision.zip` dan unggah isi folder `FrozenVision/` ke repositori GitHub baru.
   - Buka [share.streamlit.io](https://share.streamlit.io/) → **Create app** → pilih repo & `app.py` → di **Advanced settings** wajib pilih **Python 3.11** → **Deploy**.
2. **Hugging Face Spaces (`https://huggingface.co/spaces/<user>/FrozenVision` · 16 GB RAM Gratis):**
   - Buat Space baru di [huggingface.co/new-space](https://huggingface.co/new-space) dengan **SDK: Docker**.
   - Unggah seluruh isi folder `FrozenVision/` (sudah lengkap dengan `Dockerfile` dan header `README.md`).

---

## 4. Tips Foto Terbaik & Troubleshooting Cepat
- **Latar polos terang & posisi figurin tegak di tengah** memberi peluang prediksi paling akurat (akurasi Polos `50%` vs Ramai `25%`).
- **Status `TIDAK YAKIN`:** probabilitas berada di bawah batas *Threshold* (default `50%`) — bukan error, melainkan mekanisme pengaman *Guardrail*.
- **Error instalasi TensorFlow di Streamlit Cloud:** pastikan versi Python di *Advanced settings* adalah **`3.11`**.
- **Aplikasi Cloud masuk mode sleep:** cukup klik tombol **Yes, get this app back up!**; URL permanen tidak pernah berubah.
"""
