"""Slides 01–36 for P04: Pembuka + Bab 1 (CNN) + Bab 2 (Pretrained CNN) + Bab 3 (Transfer Learning) + Bab 4 (Jebakan & Keputusan)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import make_agenda_goals_slide, make_divider_slide, make_qa_slide  # noqa: E402


def _ds_chips(prefix: str, fn_name: str, default_cls: str = "elsa") -> str:
    items = [
        ("anna", "Anna"),
        ("elsa", "Elsa"),
        ("kristoff", "Kristoff"),
        ("olaf", "Olaf"),
        ("sven", "Sven"),
    ]
    out = []
    for k, lbl in items:
        act = " active" if k == default_cls else ""
        out.append(
            f'<button type="button" class="ds-chip{act}" data-cls="{k}" id="{prefix}-chip-{k}" '
            f'onclick="{fn_name}(\'{k}\')">'
            f'<img src="assets/P04/thumb_{k}.jpg" alt="{lbl}"/>'
            f'<span class="c-name">{lbl}</span></button>'
        )
    return f'<div class="ds-chip-row">{"".join(out)}</div>'


def build_teori_slides(d: dict, footer: str) -> list[str]:
    n_tot = d["total_images"]
    cond = d["condition_counts"]
    e1 = d["e1_conv"]
    e2 = d["e2_arch"]
    pre = d["pretrained"]
    zs = pre["zeroshot"]
    fmap = pre["feature_maps"]
    gap_st = pre["elsa_gap"]
    e5 = d["e5_pca"]
    tl = d["transfer"]
    scr = tl["scratch"]
    fe = tl["feature_extraction"]
    ft = tl["fine_tuning"]
    sp = tl["splits"]
    traps = d["traps"]
    prep = traps["preprocess"]
    bn = traps["batchnorm"]

    slides: list[str] = []

    # =========================================================================
    # S01 · COVER (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Cover P04 — CNN &amp; Transfer Learning" data-notes="Alokasi waktu: 1.0 menit. Sambut peserta di P04: CNN &amp; Transfer Learning. Sorot angka eksperimen nyata Frozen v1: CNN dari nol mentok {scr['final_val_acc']}%, sedangkan Pretrained CNN langsung melompat ke {fe['final_val_acc']}% lalu {ft['final_val_acc']}% pada validasi sementara.">
      <svg viewBox="0 0 960 540" style="position:absolute; inset:0; width:100%; height:100%; pointer-events:none; z-index:0;">
        <circle cx="892" cy="74" r="24" fill="#E6F4EA" stroke="#34A853" stroke-width="2" opacity="0.8"/>
        <circle cx="58" cy="462" r="15" fill="#E8F0FE" stroke="#4285F4" stroke-width="2" opacity="0.8"/>
        <polygon points="894,442 908,468 880,468" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2" opacity="0.84"/>
        <rect x="74" y="54" width="16" height="16" rx="5" transform="rotate(16 82 62)" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.8" opacity="0.72"/>
      </svg>
      <div style="position:relative; z-index:1; display:grid; grid-template-columns:1.18fr 0.82fr; gap:24px; align-items:center; flex:1; min-height:0;">
        <div style="display:flex; flex-direction:column; gap:13px;">
          <div style="display:inline-flex; align-items:center; gap:8px; background:#E6F4EA; border:1px solid #A8DAB5; color:#137333; font-family:var(--font-title); font-size:11px; font-weight:700; letter-spacing:0.8px; padding:5px 12px; border-radius:999px; width:fit-content;">
            <span>DEEP LEARNING TRACK &middot; FASE FONDASI (P04) &middot; 120 MENIT</span>
          </div>
          <h1 style="font-size:clamp(28px,3.0vw,37px); line-height:1.15; letter-spacing:-0.6px; margin:0; color:#202124;">
            <span style="background:linear-gradient(90deg,#1A73E8 0%,#34A853 55%,#B06000 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">CNN &amp; Transfer Learning</span>:<br/>Cara Mesin Melihat &amp; Meminjam Pengalaman
          </h1>
          <div style="height:4px; width:190px; border-radius:999px; background:linear-gradient(90deg,#4285F4 0%,#EA4335 35%,#FBBC04 70%,#34A853 100%);"></div>
          <p style="font-size:14px; color:#3C4043; line-height:1.52; margin:0; max-width:545px;">
            Membedah cara kerja <strong>CNN</strong> pada foto Frozen, membuktikan mengapa melatih CNN dari nol pada <code>{sp['train']} foto</code> mentok di <strong>{scr['final_val_acc']}%</strong>, lalu melompat ke <strong style="color:#137333;">{fe['final_val_acc']}% &rarr; {ft['final_val_acc']}%</strong> lewat <strong>Transfer Learning</strong>.
          </p>
          <div style="display:flex; align-items:center; gap:10px; margin-top:4px; flex-wrap:wrap;">
            <div style="display:inline-flex; align-items:center; gap:9px; background:#F8F9FA; border:1.4px solid #DADCE0; border-radius:999px; padding:5px 14px 5px 6px;">
              <span style="width:26px; height:26px; border-radius:50%; background:#137333; color:#FFF; font-family:var(--font-title); font-size:11px; font-weight:700; display:grid; place-items:center;">MH</span>
              <span style="font-size:12px; font-weight:600; color:#202124;">Presented by <strong>Muhammad Haerul</strong></span>
            </div>
            <span class="pill blue" style="font-size:10.5px;">&#128274; Base Beku + Head Baru</span>
            <span class="pill green" style="font-size:10.5px;">9 Simulator Interaktif</span>
          </div>
        </div>

        <div class="card surface" style="padding:13px; gap:9px; border-top:5px solid #34A853;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124;">Dataset Proyek Frozen v1 (Nyata)</span>
            <span class="pill green" style="font-size:9.5px; padding:2px 8px;">{n_tot} Foto &middot; 5 Kelas</span>
          </div>
          <div style="display:grid; grid-template-columns:1.15fr 0.85fr; gap:7px; height:228px;">
            <div style="position:relative; border-radius:10px; overflow:hidden; border:1.5px solid #A8DAB5;">
              <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:100%; height:100%; object-fit:cover;"/>
              <span style="position:absolute; bottom:6px; left:6px; background:rgba(32,33,36,0.86); color:#FFF; font-family:var(--font-code); font-size:8.8px; padding:2px 7px; border-radius:6px;">Elsa &middot; Zero-Shot: {zs['elsa']['top3'][0]['label']}</span>
            </div>
            <div style="display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:6px;">
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P04/thumb_anna.jpg" alt="Anna" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-code); font-size:7.6px; padding:1px 4px; border-radius:4px;">anna</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P04/thumb_olaf.jpg" alt="Olaf" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-code); font-size:7.6px; padding:1px 4px; border-radius:4px;">olaf</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P04/thumb_kristoff.jpg" alt="Kristoff" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-code); font-size:7.6px; padding:1px 4px; border-radius:4px;">kristoff</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P04/thumb_sven.jpg" alt="Sven" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-code); font-size:7.6px; padding:1px 4px; border-radius:4px;">sven</span>
              </div>
            </div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.6px; color:#202124; background:#FFF; border:1px solid #E0E3E7; border-radius:8px; padding:6px 9px; text-align:center;">
            Val Acc: Scratch <code>{scr['final_val_acc']}%</code> &rarr; Base Beku <code>{fe['final_val_acc']}%</code> &rarr; Fine-Tune <strong style="color:#137333;">{ft['final_val_acc']}%</strong>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S02 · AGENDA & LEARNING GOALS (2.0m)
    # =========================================================================
    slides.append(
        make_agenda_goals_slide(
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Jelaskan peta perjalanan 120 menit P04 mengikuti alur P02: Teori 4 Bab + Evaluasi Kuis/Kamus/Referensi + Hands-On 6 Langkah + Penutup.",
            steps=[
                ("0", "blue", "Pembuka & Recap P03", "6.0m", "Kenapa CNN dari nol belum cukup di ±100 foto + pemantik diskusi."),
                ("1", "blue", "Bab 1: Cara CNN Melihat Foto", "15.0m", "Kernel, Stride, Padding, Feature Map, ReLU, Pooling & batas CNN dari nol."),
                ("2", "red", "Bab 2: Pretrained CNN (ImageNet)", "10.0m", "Intip bobot ImageNet: Feature Map 4 kedalaman, Zero-Shot & Ruang Fitur PCA."),
                ("3", "green", "Bab 3: Transfer Learning", "16.5m", "Base beku + Head baru (GAP, Dropout, Dense 5), Feature Extraction vs Fine-Tuning."),
                ("4", "yellow", "Bab 4: Jebakan & Keputusan + Evaluasi", "17.0m", "preprocess_input [-1,+1], training=False, Simulasi Full + Kuis 5 Soal & Kamus."),
                ("5", "green", "Hands-On 6 Langkah & Penutup", "55.5m", "Praktik langsung di notebook Frozen v1 (8 # TODO) & rangkuman 3 poin utama."),
            ],
            goals=[
                ("Cara Kerja CNN pada Foto", "Menjelaskan konvolusi, stride, padding, pooling, Feature Map, dan parameter sharing."),
                ("Memanfaatkan Pretrained CNN", "Memahami isi bobot ImageNet dan mengapa fitur awalnya bisa dipindah ke foto Frozen."),
                ("Transfer Learning yang Benar", "Membangun base beku + head baru tanpa jatuh ke jebakan preprocess_input & training=False."),
            ],
            rhythm_callout="<strong>Ritme 120 Menit:</strong> 64,5 menit teori visual + kuis/kamus &rarr; 55,5 menit praktik notebook <em>Visual-First</em> + penutup.",
        )
    )

    # =========================================================================
    # S03 · RECAP P03 -> MASALAH HARI INI (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Recap P03 — Kenapa CNN dari Nol Masih Mentok?" data-notes="Alokasi waktu: 2.0 menit. Sambungkan langsung dari P02 dan P03: Dense meledak parameter, CNN Klasik jauh lebih hemat (101.829 param), tetapi dengan ~103 foto train saja akurasi validasi masih mentok {scr['final_val_acc']}%.">
      <div class="kicker">PEMBUKA &middot; JEMBATAN DARI P02 &amp; P03</div>
      <h2>Dari P03 ke P04: Hemat Parameter Saja <span class="hl-red">Belum Cukup</span></h2>
      <p class="subtitle">Di P03 kita melihat CNN jauh lebih cocok untuk gambar dibanding Dense/MLP. Namun muncul masalah baru saat foto kita terbatas.</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card surface">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">1. MODEL DENSE (P02–P03)</span>
          <div class="big-num" style="color:#C5221F; font-size:30px;">{e2['p03_mlp_params']/1e6:.2f} Juta</div>
          <div class="card-title" style="font-size:15px;">Terlalu Boros &amp; Buta Posisi</div>
          <div class="card-body" style="font-size:12.8px;">
            <ul>
              <li><em>Flatten</em> memutus hubungan piksel bertetangga.</li>
              <li>Model 1-layer P02 saja sudah <code>{e2['p02_1layer_params']:,}</code> param; MLP 2-hidden tembus <code>{e2['p03_mlp_params']:,}</code> param.</li>
            </ul>
          </div>
        </div>
        <div class="card surface">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">2. CNN DARI NOL (BASELINE P03)</span>
          <div class="big-num" style="color:#B06000; font-size:30px;">{e2['cnn_klasik_total_params']:,}</div>
          <div class="card-title" style="font-size:15px;">Hemat, Tapi "Baru Lahir"</div>
          <div class="card-body" style="font-size:12.8px;">
            <ul>
              <li>Hampir <strong>95&times; lebih hemat</strong> dari MLP karena memakai filter bersama.</li>
              <li>Tetapi saat dilatih dari bobot acak pada <code>{sp['train']} foto</code> Frozen, Val Acc mentok <strong style="color:#C5221F;">{scr['final_val_acc']}%</strong> (setara menebak acak!).</li>
            </ul>
          </div>
        </div>
        <div class="card tint-green">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">3. PERTANYAAN HARI INI (P04)</span>
          <div class="big-num" style="color:#137333; font-size:30px;">&gt; 1 Juta Foto</div>
          <div class="card-title" style="font-size:15px;">Bagaimana Jika Sudah Berpengalaman?</div>
          <div class="card-body" style="font-size:12.8px;">
            <ul>
              <li>Bagaimana cara CNN "melihat" foto Elsa dari piksel ke pola?</li>
              <li>Bisakah kita memakai <strong>CNN yang sudah pernah belajar</strong> jutaan foto, lalu cukup mengajari 5 karakter Frozen?</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="callout" style="margin-top:12px;">
        <strong>Catatan Metodologi P04:</strong> Seluruh eksperimen hari ini hanya memakai <strong>split sementara Train ({sp['train']}) &amp; Val ({sp['val']})</strong> per sesi foto. <strong>{sp['locked_test_p08']} foto Test dikunci rapat</strong> dan tidak disentuh sampai evaluasi resmi P08.
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S04 · TANYA-JAWAB #1 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa1",
            qa_num=1,
            kicker="PEMBUKA &middot; TANYA-JAWAB #1",
            title_html='Pemantik: Jika Foto Kita Sedikit, <span class="hl-blue">Apa Solusinya?</span>',
            question_html=f"Kita baru punya <code>{n_tot} foto</code> (<code>{sp['train']}</code> untuk latih) dengan latar polos &amp; ramai. Dari mana CNN bisa mendapat 'pengalaman melihat' tepi, tekstur, dan bentuk sebelum belajar karakter Frozen?",
            choices=[
                "A. Memperbesar ukuran foto jadi 4K agar jumlah piksel lebih banyak",
                "B. Meminjam bobot CNN yang sudah dilatih di jutaan foto umum (ImageNet)",
                "C. Mengulang training CNN dari nol selama 500 epoch tanpa ubah apa pun",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B.</strong> Meminjam bobot CNN yang sudah terlatih di jutaan foto (<em>Pretrained CNN</em> / <em>Transfer Learning</em>). Opsi A malah meledakkan beban komputasi tanpa menambah variasi foto, sedangkan opsi C hanya membuat model menghafal (<em>overfitting</em>) pada 103 foto latih.",
            vis_q_html=f"""
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124; margin-bottom:8px;">Tantangan Data Proyek Frozen ({n_tot} Foto)</div>
              <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
                <div style="background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:7px;">
                  <img src="assets/P04/thumb_elsa.jpg" alt="Elsa Polos" style="width:100%; height:145px; object-fit:cover; border-radius:7px;"/>
                  <div style="font-size:11px; font-weight:700; color:#137333; margin-top:5px;">Latar Polos ({cond['polos']} foto)</div>
                </div>
                <div style="background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:7px;">
                  <img src="assets/P04/thumb_elsa_ramai.jpg" alt="Elsa Ramai" style="width:100%; height:145px; object-fit:cover; border-radius:7px;"/>
                  <div style="font-size:11px; font-weight:700; color:#C5221F; margin-top:5px;">Latar Ramai ({cond['ramai']} foto)</div>
                </div>
              </div>
              <div style="font-size:11.2px; color:#5F6368; margin-top:8px;">Klik pilihan A / B / C di kiri untuk mengecek intuisimu!</div>
            """,
            vis_a_html=f"""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Strategi Inti Hari Ini</div>
              <div style="display:flex; flex-direction:column; gap:8px; text-align:left; font-size:12px;">
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;"><strong>1. Pengalaman Visual Umum:</strong> Tepi, warna, lengkungan, &amp; tekstur sudah dipelajari dari jutaan foto ImageNet.</div>
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;"><strong>2. Tugas Khusus Frozen:</strong> Kita cukup melatih bagian ujung untuk membedakan 5 karakter ({fe['trainable_params']:,} param).</div>
                <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293;"><strong>Hasil Nyata Val Acc:</strong> Melompat dari <code>{scr['final_val_acc']}%</code> &rarr; <strong>{fe['final_val_acc']}%</strong>!</div>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Minta peserta menebak A/B/C sebelum membuka jawaban. Tekankan bahwa masalah utamanya adalah keterbatasan variasi foto latih.",
            bar_color="blue",
            data_title="Tanya-Jawab #1 — Solusi Data Terbatas",
        )
    )

    # =========================================================================
    # S05 · DIVIDER BAB 1 (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-blue",
            kicker="BAB 1 &middot; FONDASI CONVOLUTIONAL NEURAL NETWORK",
            title="Cara CNN &ldquo;Melihat&rdquo; Foto Frozen",
            description="Mengapa Dense gagal di gambar, bagaimana Kernel menyapu piksel menjadi Feature Map, peran Stride, Padding, ReLU, Pooling, hingga batas CNN yang dilatih dari nol.",
            footer_label=footer,
            data_title="Bab 1 — Cara CNN Melihat Foto Frozen",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 1 (15 menit): kita pahami dulu tuntas cara CNN memproses foto Elsa sebelum meminjam CNN terlatih di Bab 2.",
        )
    )

    # =========================================================================
    # S06 · KENAPA BUKAN DENSE UNTUK FOTO? (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.1 Kenapa Bukan Dense untuk Foto?" data-notes="Alokasi waktu: 1.5 menit. Jelaskan dua kelemahan Dense pada gambar: merusak struktur spasial (tetangga piksel) dan ledakan bobot ({e2['single_dense32_params']:,} vs {e2['single_conv32_params']:,} untuk 32 unit).">
      <div class="kicker">BAB 1 &middot; TAHAP 1.1 &middot; DENSE VS CONVOLUTION</div>
      <h2>Kenapa Kita Tidak Cukup Memakai <span class="hl-red">Dense Layer</span> untuk Foto?</h2>
      <p class="subtitle">Foto <code>224&times;224&times;3</code> punya <code>150.528</code> angka. Memasangkannya langsung ke <code>Dense</code> menimbulkan 2 masalah besar.</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-red">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">MASALAH 1 &amp; 2 PADA DENSE</span>
          <div class="card-title">Flatten Memutus Tetangga + Bobot Meledak</div>
          <div style="display:flex; align-items:center; gap:10px; background:#FFF; border:1px solid #FAD2CF; border-radius:10px; padding:8px 10px;">
            <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:66px; height:66px; object-fit:cover; border-radius:7px;"/>
            <div style="font-size:12px; color:#3C4043; line-height:1.4;">
              Saat di-<em>Flatten</em> jadi 1 baris lurus, piksel mata atas &amp; bawah Elsa terpisah jauh (berjarak <code>672</code> indeks). Jika figurin geser sedikit saja, semua bobot ikut kacau.
            </div>
          </div>
          <div class="mini-box" style="border-color:#F6AEA9;">
            <div style="font-size:11px; color:#5F6368;">1 Layer <code>Dense(32)</code> pada foto <code>224&times;224&times;3</code>:</div>
            <div style="font-family:var(--font-title); font-size:24px; font-weight:700; color:#C5221F; margin-top:2px;">{e2['single_dense32_params']:,} parameter</div>
            <div style="font-size:11.2px; color:#5F6368;"><code>150.528 &times; 32 + 32</code> — baru 1 layer sudah hampir 5 juta bobot!</div>
          </div>
          <div class="callout red">Dengan <code>{sp['train']}</code> foto latih, jutaan bobot ini mustahil belajar pola umum.</div>
        </div>
        <div class="card tint-blue">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">SOLUSI CNN: LIHAT LOKAL &amp; BERBAGI BOBOT</span>
          <div class="card-title">Conv2D Menggeser Jendela Kecil 3&times;3</div>
          <div style="display:flex; align-items:center; gap:10px; background:#FFF; border:1px solid #C6DAFC; border-radius:10px; padding:8px 10px;">
            <svg viewBox="0 0 110 74" style="width:92px; height:64px; flex-shrink:0;">
              <rect x="4" y="4" width="66" height="66" rx="6" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
              <g stroke="#BBD4FA" stroke-width="1">
                <line x1="26" y1="4" x2="26" y2="70"/><line x1="48" y1="4" x2="48" y2="70"/>
                <line x1="4" y1="26" x2="70" y2="26"/><line x1="4" y1="48" x2="70" y2="48"/>
              </g>
              <rect class="anim-scan-box" x="6" y="6" width="20" height="20" rx="3" fill="rgba(234,67,53,0.22)" stroke="#EA4335" stroke-width="2.2"/>
              <path d="M74 37 L102 37" stroke="#1A73E8" stroke-width="2.2" marker-end="none"/>
              <polygon points="104,37 97,33 97,41" fill="#1A73E8"/>
            </svg>
            <div style="font-size:12px; color:#3C4043; line-height:1.4;">
              Alih-alih menghafal tiap piksel sendiri-sendiri, <strong>Kernel 3&times;3</strong> digeser ke seluruh foto untuk mencari pola yang sama (tepi, garis, tekstur) di posisi mana saja.
            </div>
          </div>
          <div class="mini-box" style="border-color:#C6DAFC;">
            <div style="font-size:11px; color:#5F6368;">1 Layer <code>Conv2D(32, kernel=3&times;3)</code> pada foto <code>224&times;224&times;3</code>:</div>
            <div style="font-family:var(--font-title); font-size:24px; font-weight:700; color:#1A73E8; margin-top:2px;">{e2['single_conv32_params']:,} parameter</div>
            <div style="font-size:11.2px; color:#137333; font-weight:600;"><code>(3&times;3&times;3 + 1) &times; 32</code> &rarr; <strong>{e2['param_sharing_ratio']:,.0f}&times; lebih hemat</strong> dari Dense(32)!</div>
          </div>
          <div class="callout green"><strong>Kunci:</strong> Jendela tetap 2D (tetangga piksel utuh) dan bobotnya dipakai ulang di seluruh gambar (<em>Parameter Sharing</em>).</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S07 · SIM #1 KERNEL & KONVOLUSI LIVE (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-conv-slide" data-title="1.2 Simulator #1 — Kernel &amp; Konvolusi Live" data-notes="Alokasi waktu: 2.5 menit. Jalankan Simulator #1: pilih kernel (Sobel V / Sobel H / Pertajam) pada grid piksel nyata 16x16 foto Elsa, klik Play atau +1 Kotak, tunjukkan perkalian 9 angka patch x kernel -> 1 sel Feature Map.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.2 &middot; SIMULATOR #1 INTERAKTIF</div>
      <h2>Kernel &amp; Konvolusi 2D pada <span class="hl-blue">Piksel Nyata Elsa</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-conv-1" style="padding:10px 13px; gap:4px;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">1. Ambil Potongan 3&times;3 Piksel</div>
            <div style="font-size:11.5px; color:#3C4043; line-height:1.38;">Jendela merah memilih 9 piksel bertetangga dari grid nyata <code>16&times;16</code> foto Elsa.</div>
          </div>
          <div class="card surface sync-card" id="sc-conv-2" style="padding:10px 13px; gap:4px;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#B06000;">2. Kalikan dengan Kernel 3&times;3 lalu Jumlahkan</div>
            <div style="font-size:11.5px; color:#3C4043; line-height:1.38;">Tiap piksel dikali bobot kernel di posisi yang sama, lalu dijumlah: <code>&Sigma; (piksel &times; kernel)</code>.</div>
            <div id="conv-math-live" style="font-family:var(--font-code); font-size:10px; background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:5px 7px; color:#202124;">Klik Play / +1 Kotak untuk melihat hitungan live</div>
          </div>
          <div class="card surface sync-card" id="sc-conv-3" style="padding:10px 13px; gap:4px;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">3. Tulis 1 Angka ke Feature Map (+ ReLU)</div>
            <div style="font-size:11.5px; color:#3C4043; line-height:1.38;">Nilai negatif jadi <code>0</code> lewat ReLU; nilai besar menyala terang karena cocok dengan pola kernel!</div>
          </div>
          <div class="sim-bar" id="conv-kernel-tabs">
            <button type="button" class="btn-ui" id="ck-sobel_v" onclick="setConvKernel('sobel_v')" style="padding:5px 10px; font-size:11px;">Sobel Vertikal</button>
            <button type="button" class="btn-ui outline" id="ck-sobel_h" onclick="setConvKernel('sobel_h')" style="padding:5px 10px; font-size:11px;">Sobel Horizontal</button>
            <button type="button" class="btn-ui outline" id="ck-sharp" onclick="setConvKernel('sharp')" style="padding:5px 10px; font-size:11px;">Pertajam</button>
          </div>
        </div>
        <div class="card surface" style="padding:11px 13px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
            <div style="display:flex; gap:6px; align-items:center;">
              <button type="button" class="btn-ui green" id="conv-play-btn" onclick="toggleConvPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepConvOne()" style="padding:5px 10px; font-size:11.5px;">&#9197; +1 Kotak</button>
              <button type="button" class="btn-ui outline" onclick="resetConvSim()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="conv-pos-pill" class="pill blue" style="font-size:10px; padding:3px 9px;">Posisi: (r=6, c=6) &middot; Output 14&times;14</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 124px 1fr; gap:10px; align-items:center; flex:1; min-height:0;">
            <div style="display:flex; flex-direction:column; align-items:center; gap:4px;">
              <div style="font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#202124;">Input Elsa 16&times;16 (klik sel)</div>
              <canvas id="conv-in-cv" width="208" height="208" style="width:196px; height:196px; border-radius:8px; border:1.5px solid #DADCE0; cursor:pointer;"></canvas>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:6px;">
              <div style="font-family:var(--font-title); font-size:10.2px; font-weight:700; color:#B06000;">Kernel 3&times;3</div>
              <div id="conv-kernel-grid" style="display:grid; grid-template-columns:repeat(3,34px); gap:3px;"></div>
              <div style="font-size:18px; font-weight:800; color:#1A73E8;">&rarr;</div>
              <div id="conv-out-val" style="font-family:var(--font-code); font-size:10.5px; font-weight:700; background:#E6F4EA; color:#137333; border:1px solid #A8DAB5; border-radius:7px; padding:4px 7px; text-align:center;">ReLU: 0.00</div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:4px;">
              <div style="font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#137333;">Feature Map 14&times;14 (Valid)</div>
              <canvas id="conv-out-cv" width="196" height="196" style="width:196px; height:196px; border-radius:8px; border:1.5px solid #A8DAB5;"></canvas>
            </div>
          </div>
          <div style="font-size:11px; color:#5F6368; background:#FFF; border:1px solid #E0E3E7; border-radius:8px; padding:5px 9px; text-align:center;">
            Di CNN sesungguhnya, angka <strong>9 bobot kernel ini tidak kita ketik manual</strong> — jaringan mempelajarinya sendiri lewat <em>Backpropagation</em>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S08 · ZOOM-IN: STRIDE & PADDING (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-sp-slide" data-title="1.3 Zoom-In: Stride &amp; Padding" data-notes="Alokasi waktu: 1.5 menit. Zoom-In dari Slide 07: tunjukkan bagaimana Stride (langkah geser) dan Padding (bingkai nol di tepi) menentukan ukuran Feature Map lewat rumus (N - K + 2P)/S + 1.">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
        <div class="kicker" style="margin-bottom:0;">BAB 1 &middot; TAHAP 1.3 &middot; ZOOM-IN GEOMETRI KONVOLUSI</div>
        <span class="pill blue" style="font-size:10px; padding:2px 9px;">&#128205; Posisi di Slide 07: Cara Jendela 3&times;3 Bergeser</span>
      </div>
      <h2>Stride &amp; Padding: Mengatur <span class="hl-blue">Ukuran Output</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:16px;">
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card tint-blue" style="padding:12px 15px; gap:6px;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:14.5px;">Stride (S) = Besar Langkah Geser</div>
            <div class="card-body" style="font-size:12.5px;">
              <strong>Stride 1:</strong> geser 1 piksel, detail utuh.<br/>
              <strong>Stride 2:</strong> lompat 2 piksel &rarr; lebar &amp; tinggi output langsung <strong>setengahnya</strong>!
            </div>
          </div>
          <div class="card tint-green" style="padding:12px 15px; gap:6px;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14.5px;">Padding (P) = Bingkai Nol di Tepi</div>
            <div class="card-body" style="font-size:12.5px;">
              <strong>Valid (P=0):</strong> tanpa bingkai &rarr; ukuran menyusut (mis. <code>16 &rarr; 14</code> di S07).<br/>
              <strong>Same (P=1 untuk K=3):</strong> tambah bingkai 0 agar ukuran tetap utuh (<code>224 &rarr; 224</code>).
            </div>
          </div>
          <div class="formula-box" style="font-size:13.5px; padding:10px 12px;">
            Output = &lfloor; (N &minus; K + 2P) / S &rfloor; + 1
          </div>
        </div>
        <div class="card surface" style="padding:13px 16px; gap:10px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Kalkulator Live Dimensi Output</span>
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui outline" onclick="setSPPreset(16,3,1,0)" style="padding:3px 8px; font-size:10.5px;">Slide 07 (16&rarr;14)</button>
              <button type="button" class="btn-ui outline" onclick="setSPPreset(224,3,1,1)" style="padding:3px 8px; font-size:10.5px;">Same S=1</button>
              <button type="button" class="btn-ui" onclick="setSPPreset(224,3,2,1)" style="padding:3px 8px; font-size:10.5px;">Same S=2</button>
            </div>
          </div>
          <div style="display:flex; flex-direction:column; gap:7px; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:10px 13px;">
            <div class="sim-slider-row"><span>Input (N)</span><input type="range" id="sp-n" min="8" max="224" step="8" value="224" oninput="renderSP()"/><span class="sim-val" id="sp-n-v">224</span></div>
            <div class="sim-slider-row"><span>Kernel (K)</span><input type="range" id="sp-k" min="3" max="7" step="2" value="3" oninput="renderSP()"/><span class="sim-val" id="sp-k-v">3</span></div>
            <div class="sim-slider-row"><span>Stride (S)</span><input type="range" id="sp-s" min="1" max="3" step="1" value="2" oninput="renderSP()"/><span class="sim-val" id="sp-s-v">2</span></div>
            <div class="sim-slider-row"><span>Padding (P)</span><input type="range" id="sp-p" min="0" max="3" step="1" value="1" oninput="renderSP()"/><span class="sim-val" id="sp-p-v">1</span></div>
          </div>
          <div style="display:grid; grid-template-columns:1fr auto 1fr; gap:12px; align-items:center; flex:1;">
            <div class="mini-box" style="text-align:center; background:#E8F0FE; border-color:#C6DAFC; padding:12px;">
              <div style="font-size:10.5px; color:#5F6368;">Ukuran Input (+Padding)</div>
              <div id="sp-in-box" style="font-family:var(--font-title); font-size:22px; font-weight:700; color:#1A73E8;">224 &times; 224</div>
              <div id="sp-pad-sub" style="font-family:var(--font-code); font-size:10px; color:#3C4043;">dengan P=1 &rarr; 226&times;226</div>
            </div>
            <div style="font-size:24px; font-weight:800; color:#5F6368;">&rarr;</div>
            <div class="mini-box" style="text-align:center; background:#E6F4EA; border-color:#A8DAB5; padding:12px;">
              <div style="font-size:10.5px; color:#5F6368;">Ukuran Feature Map</div>
              <div id="sp-out-box" style="font-family:var(--font-title); font-size:24px; font-weight:700; color:#137333;">112 &times; 112</div>
              <div id="sp-calc-sub" style="font-family:var(--font-code); font-size:10px; color:#137333;">(224&minus;3+2)/2 + 1 = 112</div>
            </div>
          </div>
          <div class="callout" id="sp-note" style="font-size:11.6px; padding:7px 11px;"><strong>Di MobileNetV2:</strong> Layer pertama <code>Conv1</code> memakai <code>K=3, S=2, Same</code> sehingga <code>224&times;224</code> langsung ringkas jadi <code>112&times;112</code>!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S09 · FEATURE MAP, BANYAK FILTER & RELU (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.4 Feature Map, Banyak Filter &amp; ReLU" data-notes="Alokasi waktu: 1.5 menit. Tunjukkan gambar nyata 01_conv_filters_relu.png: 1 filter menghasilkan 1 Feature Map, 32 filter menghasilkan tumpukan 32 channel, dan ReLU membuang {e1['sobel_v_neg_pct']}% angka negatif.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.4 &middot; TUMPUKAN FILTER &amp; NON-LINEARITAS</div>
      <h2>Banyak Filter = Banyak <span class="hl-blue">Feature Map</span> (+ ReLU)</h2>
      <p class="subtitle">Satu foto Elsa tidak cukup dilihat dengan 1 pola tepi saja. Satu layer <code>Conv2D(32)</code> memasang 32 filter paralel sekaligus.</p>
      <div class="img-box" style="flex:0 0 auto; height:215px; padding:8px 10px;">
        <img src="assets/P04/01_conv_filters_relu.png" alt="Banyak Filter dan ReLU pada Elsa"/>
      </div>
      <div class="grid-3" style="margin-top:12px; flex:1;">
        <div class="card surface" style="padding:12px 15px; gap:5px;">
          <div class="card-top-bar bar-blue"></div>
          <div class="card-title" style="font-size:14px;">1 Filter = 1 Feature Map</div>
          <div class="card-body" style="font-size:12.2px;">Filter #1 peka tepi vertikal, #2 tepi horizontal, #3 garis diagonal. Jika ada <strong>32 filter</strong>, outputnya tumpukan <strong>32 peta</strong> (<code>H&times;W&times;32</code>).</div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:5px;">
          <div class="card-top-bar bar-red"></div>
          <div class="card-title" style="font-size:14px;">Mengapa Perlu ReLU?</div>
          <div class="card-body" style="font-size:12.2px;">Hasil Sobel mentah mengandung <code>{e1['sobel_v_neg_pct']}%</code> nilai negatif. <strong>ReLU</strong> (<code>max(0, x)</code>) menolkan negatif agar hanya sinyal pola yang cocok yang lanjut, plus menambah non-linearitas.</div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:5px;">
          <div class="card-top-bar bar-green"></div>
          <div class="card-title" style="font-size:14px;">Membaca Dimensi Keras</div>
          <div class="card-body" style="font-size:12.2px;"><code>(224, 224, 3)</code> &rarr; <code>Conv2D(32, 3, padding="same")</code> &rarr; <code>(224, 224, 32)</code>. Jumlah channel output selalu sama dengan jumlah filter!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S10 · POOLING (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.5 Pooling — Meringkas Peta Fitur" data-notes="Alokasi waktu: 1.5 menit. Jelaskan MaxPooling2D(2x2): mengambil nilai terbesar dari setiap blok 2x2 sehingga ukuran peta menyusut setengah (luas 1/4), lebih cepat dan tahan geseran kecil.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.5 &middot; DOWNSAMPLING SPASIAL</div>
      <h2>Pooling: Memperkecil Ukuran, <span class="hl-green">Menjaga Pola Terkuat</span></h2>
      <p class="subtitle">Setelah konvolusi, kita tidak perlu menyimpan semua piksel secara detail. <code>MaxPooling2D(2&times;2)</code> merangkum tiap 4 kotak jadi 1 angka terkuat.</p>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="card surface" style="padding:14px 18px; justify-content:center; align-items:center; gap:10px;">
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Ilustrasi MaxPooling 2&times;2 (Stride 2) — Tanpa Parameter Baru!</div>
          <svg viewBox="0 0 540 225" style="width:100%; max-height:225px;">
            <!-- 4x4 input matrix -->
            <text x="112" y="18" text-anchor="middle" font-family="Poppins" font-size="12" font-weight="700" fill="#202124">Feature Map 4&times;4</text>
            <!-- Top-left quadrant (blue) -->
            <rect x="24" y="28" width="88" height="88" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="2"/>
            <text x="46" y="58" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.1</text>
            <text x="90" y="58" text-anchor="middle" font-family="Roboto Mono" font-size="14" font-weight="700" fill="#1A73E8">0.9</text>
            <text x="46" y="98" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.2</text>
            <text x="90" y="98" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.4</text>
            <!-- Top-right quadrant (red) -->
            <rect x="116" y="28" width="88" height="88" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="2"/>
            <text x="138" y="58" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.0</text>
            <text x="182" y="58" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.3</text>
            <text x="138" y="98" text-anchor="middle" font-family="Roboto Mono" font-size="14" font-weight="700" fill="#C5221F">0.7</text>
            <text x="182" y="98" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.2</text>
            <!-- Bottom-left quadrant (yellow) -->
            <rect x="24" y="120" width="88" height="88" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
            <text x="46" y="150" text-anchor="middle" font-family="Roboto Mono" font-size="14" font-weight="700" fill="#B06000">0.8</text>
            <text x="90" y="150" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.3</text>
            <text x="46" y="190" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.1</text>
            <text x="90" y="190" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.5</text>
            <!-- Bottom-right quadrant (green) -->
            <rect x="116" y="120" width="88" height="88" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
            <text x="138" y="150" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.2</text>
            <text x="182" y="150" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.4</text>
            <text x="138" y="190" text-anchor="middle" font-family="Roboto Mono" font-size="13" fill="#5F6368">0.1</text>
            <text x="182" y="190" text-anchor="middle" font-family="Roboto Mono" font-size="14" font-weight="700" fill="#137333">1.2</text>

            <!-- Arrow -->
            <g class="anim-pulse-arrow">
              <line x1="224" y1="118" x2="316" y2="118" stroke="#1A73E8" stroke-width="3.2"/>
              <polygon points="326,118 312,110 312,126" fill="#1A73E8"/>
            </g>
            <text x="274" y="102" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#1A73E8">Ambil MAX</text>
            <text x="274" y="138" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#5F6368">0 parameter</text>

            <!-- 2x2 output matrix -->
            <text x="424" y="48" text-anchor="middle" font-family="Poppins" font-size="12" font-weight="700" fill="#137333">Output 2&times;2 (Hemat 75%)</text>
            <rect x="352" y="62" width="70" height="58" rx="9" fill="#E8F0FE" stroke="#4285F4" stroke-width="2.2"/>
            <text x="387" y="97" text-anchor="middle" font-family="Roboto Mono" font-size="17" font-weight="700" fill="#1A73E8">0.9</text>
            <rect x="428" y="62" width="70" height="58" rx="9" fill="#FCE8E6" stroke="#EA4335" stroke-width="2.2"/>
            <text x="463" y="97" text-anchor="middle" font-family="Roboto Mono" font-size="17" font-weight="700" fill="#C5221F">0.7</text>
            <rect x="352" y="126" width="70" height="58" rx="9" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2.2"/>
            <text x="387" y="161" text-anchor="middle" font-family="Roboto Mono" font-size="17" font-weight="700" fill="#B06000">0.8</text>
            <rect x="428" y="126" width="70" height="58" rx="9" fill="#E6F4EA" stroke="#34A853" stroke-width="2.2"/>
            <text x="463" y="161" text-anchor="middle" font-family="Roboto Mono" font-size="17" font-weight="700" fill="#137333">1.2</text>
          </svg>
          <div class="callout green" style="width:100%; font-size:12px;">
            <strong>Efek Nyata:</strong> Jika foto figurin bergeser 1 piksel ke kanan, nilai terbesar <code>0.9</code> tetap keluar dari kotak biru yang sama!
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card surface" style="padding:13px 16px; gap:6px; flex:1;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:14.5px;">3 Manfaat Utama Pooling</div>
            <div class="card-body" style="font-size:12.6px;">
              <ul>
                <li><strong>Ringkas &amp; Cepat:</strong> <code>224&times;224 &rarr; 112&times;112 &rarr; 56&times;56</code> (jumlah angka turun 4&times; tiap pooling).</li>
                <li><strong>Tahan Geseran Kecil:</strong> Tepi mahkota Elsa tetap terdeteksi meski kamera miring sedikit.</li>
                <li><strong>Memperluas Sudut Pandang:</strong> Layer berikutnya otomatis melihat area foto yang lebih luas.</li>
              </ul>
            </div>
          </div>
          <div class="card tint-yellow" style="padding:12px 15px; gap:5px;">
            <div class="card-top-bar bar-yellow"></div>
            <div class="card-title" style="font-size:13.8px;">Beda MaxPooling vs GAP</div>
            <div class="card-body" style="font-size:12.2px;">
              <strong>MaxPooling2D:</strong> dipakai di tengah jaringan untuk menyusutkan peta.<br/>
              <strong>GlobalAveragePooling2D (GAP):</strong> dipakai sekali di ujung CNN untuk merata-ratakan seluruh 1 peta jadi 1 angka.
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S11 · TANYA-JAWAB #2 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa2",
            qa_num=2,
            kicker="BAB 1 &middot; TANYA-JAWAB #2",
            title_html='Cek Paham: Efek <span class="hl-blue">Stride 2</span> pada Konvolusi',
            question_html="Foto Frozen berukuran <code>224&times;224&times;3</code> masuk ke layer <code>Conv2D(32, kernel=3, strides=2, padding='same')</code>. Berapa ukuran output Feature Map-nya?",
            choices=[
                "A. 224 &times; 224 &times; 32",
                "B. 112 &times; 112 &times; 32",
                "C. 112 &times; 112 &times; 3",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B (112 &times; 112 &times; 32).</strong> <code>strides=2</code> dengan <code>padding='same'</code> membelah tinggi &amp; lebar jadi setengahnya (<code>224 / 2 = 112</code>), sedangkan jumlah channel mengikuti jumlah filter (<code>32</code>), bukan lagi 3 channel RGB.",
            vis_q_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124; margin-bottom:10px;">Alur Input &rarr; Conv2D</div>
              <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-family:var(--font-code); font-size:13px; padding:12px;">
                Input: <strong>224 &times; 224 &times; 3</strong>
              </div>
              <div style="font-size:20px; color:#5F6368; margin:6px 0;">&darr;</div>
              <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-family:var(--font-code); font-size:11.5px; padding:10px;">
                Conv2D(filters=<strong>32</strong>, kernel=3,<br/>strides=<strong>2</strong>, padding='same')
              </div>
              <div style="font-size:20px; color:#5F6368; margin:6px 0;">&darr;</div>
              <div class="mini-box" style="background:#F8F9FA; border-style:dashed; font-family:var(--font-code); font-size:15px; font-weight:700; color:#1A73E8; padding:12px;">
                ? &times; ? &times; ?
              </div>
            """,
            vis_a_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Bedah 3 Angka Output</div>
              <div style="display:flex; flex-direction:column; gap:8px; text-align:left; font-size:12px;">
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;"><strong>Tinggi &amp; Lebar:</strong> <code>224 / 2 = 112</code> karena <code>strides=2</code> melompati 2 piksel setiap langkah.</div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;"><strong>Channel:</strong> Berubah dari <code>3</code> (RGB) menjadi <code>32</code> karena ada 32 filter paralel.</div>
                <div class="mini-box" style="font-family:var(--font-code); text-align:center; font-weight:700; color:#137333;">Output = (112, 112, 32)</div>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Pertanyaan sesuai bank soal PLAN tentang efek Stride 2. Pastikan peserta ingat jumlah channel selalu mengikuti jumlah filter.",
            bar_color="blue",
            data_title="Tanya-Jawab #2 — Efek Stride 2",
        )
    )

    # =========================================================================
    # S12 · CNN UTUH: CONV -> POOL -> GAP -> DENSE SOFTMAX (2.0m)
    # =========================================================================
    cnn_layers_rows = []
    for lyr in e2["cnn_klasik_layers"]:
        if lyr["type"] == "InputLayer":
            continue
        shp_str = " &times; ".join(str(v) for v in lyr["output_shape"])
        cnn_layers_rows.append(
            f'<tr><td style="padding:4.5px 9px;"><code>{lyr["name"]}</code></td><td style="padding:4.5px 9px;">{lyr["type"]}</td><td style="padding:4.5px 9px;"><code>{shp_str}</code></td><td style="padding:4.5px 9px; text-align:right;"><strong>{lyr["params"]:,}</strong></td></tr>'
        )
    slides.append(f"""
    <section class="slide" data-title="1.6 CNN Utuh — Dari Tepi ke Prediksi 5 Karakter" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan anatomi utuh CNN Klasik P03 (Baseline #1, {e2['cnn_klasik_total_params']:,} param): bagian ekstraktor fitur (Conv+Pool) disambung ke kepala klasifikasi (GAP+Dense Softmax).">
      <div class="kicker">BAB 1 &middot; TAHAP 1.6 &middot; ARSITEKTUR CNN UTUH</div>
      <h2>CNN Utuh: Ekstraktor Fitur + <span class="hl-green">Kepala Klasifikasi</span></h2>
      <p class="subtitle">Setiap CNN modern punya 2 bagian besar: <strong>Badan (Conv + Pool)</strong> untuk mengekstrak pola bertingkat, dan <strong>Kepala (GAP + Dense Softmax)</strong> untuk menebak kelas.</p>
      <div class="split-40-60" style="align-items:stretch; gap:16px;">
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card tint-blue" style="padding:11px 14px; gap:4px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#1A73E8;">1. Badan CNN (Feature Extractor)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.4;">
              <strong>Blok Awal:</strong> mendeteksi tepi &amp; warna dasar.<br/>
              <strong>Blok Tengah:</strong> menggabungkan tepi jadi tekstur &amp; bentuk.<br/>
              <strong>Blok Dalam:</strong> mengenali bagian karakter (rambut, gaun, hidung Olaf).
            </div>
          </div>
          <div class="card tint-green" style="padding:11px 14px; gap:4px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333;">2. Kepala CNN (Classifier Head)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.4;">
              <code>GAP</code> meringkas peta fitur jadi 1 vektor, lalu <code>Dense(5, softmax)</code> menghitung probabilitas 5 karakter Frozen.
            </div>
          </div>
          <div class="callout yellow" style="font-size:11.8px; padding:8px 11px;">
            <strong>Ingat Struktur 2 Bagian Ini!</strong> Di Bab 3 nanti, <em>Transfer Learning</em> bekerja persis dengan <strong>menyimpan Badan CNN</strong> dan <strong>mengganti Kepalanya</strong>.
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:7px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Rincian Nyata CNN Klasik P03 (Baseline #1)</span>
            <span class="pill blue" style="font-size:10px; padding:2px 9px;">Total: {e2['cnn_klasik_total_params']:,} param</span>
          </div>
          <table class="io-table" style="font-size:11.2px;">
            <thead><tr><th style="padding:6px 10px;">Layer</th><th style="padding:6px 10px;">Tipe</th><th style="padding:6px 10px;">Output Shape</th><th style="padding:6px 10px; text-align:right;">Param</th></tr></thead>
            <tbody>{"".join(cnn_layers_rows)}</tbody>
          </table>
          <div style="font-size:11px; color:#5F6368; text-align:right;">
            Bandingkan: MLP 2-hidden P03 = <code>{e2['p03_mlp_params']:,}</code> param vs CNN Klasik = <strong><code>{e2['cnn_klasik_total_params']:,}</code></strong> param (~95&times; lebih hemat).
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S13 · SIM #2 SIMULASI FULL CNN DARI NOL (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-cnn-slide" data-title="1.7 Simulator #2 — Aliran Full CNN dari Nol" data-notes="Alokasi waktu: 2.0 menit. Simulator #2: pilih karakter Frozen, jalankan Play/+1 Layer untuk melacak dimensi tensor (224 -> 112 -> 56 -> 28 -> GAP 128 -> Dense 5) serta probabilitas nyata CNN dari nol yang masih ragu-ragu.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.7 &middot; SIMULATOR #2 INTERAKTIF</div>
      <h2>Simulasi Aliran <span class="hl-blue">Full CNN</span> (Dilatih dari Nol)</h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368;">PILIH FOTO KARAKTER FROZEN:</div>
          {_ds_chips("cnn", "setCnnChar", "elsa")}
          <div class="card surface sync-card" id="sc-cnn-0" style="padding:9px 12px; gap:3px;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#1A73E8;">Blok 1–3: Conv2D + MaxPool</div>
            <div style="font-size:11.2px; color:#3C4043;">Ukuran spasial menyusut (<code>224 &rarr; 112 &rarr; 56 &rarr; 28</code>), sementara jumlah filter naik (<code>3 &rarr; 32 &rarr; 64 &rarr; 128</code>).</div>
          </div>
          <div class="card surface sync-card" id="sc-cnn-1" style="padding:9px 12px; gap:3px;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#B06000;">GAP (128) &rarr; Dense(64) &rarr; Dense(5)</div>
            <div style="font-size:11.2px; color:#3C4043;">128 peta dirata-rata jadi 128 angka, lalu dihitung jadi 5 probabilitas Softmax.</div>
          </div>
          <div class="card tint-red sync-card" id="sc-cnn-2" style="padding:9px 12px; gap:3px;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#C5221F;">Realita Bobot Acak (From Scratch)</div>
            <div style="font-size:11.2px; color:#3C4043;">Karena dilatih dari nol hanya pada <code>{sp['train']}</code> foto, probabilitas 5 kelas masih rata/ragu (~20%)!</div>
          </div>
        </div>
        <div class="card surface" style="padding:12px 14px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui green" id="cnn-play-btn" onclick="toggleCnnPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepCnnOne()" style="padding:5px 10px; font-size:11.5px;">&#9197; +1 Tahap</button>
              <button type="button" class="btn-ui outline" onclick="resetCnnSim()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="cnn-stage-pill" class="pill blue" style="font-size:10px; padding:3px 9px;">Siap &middot; 101.829 param</span>
          </div>
          <div id="cnn-pipe" style="display:grid; grid-template-columns:repeat(6, minmax(0,1fr)); gap:6px;">
            <div class="pipe-node" id="cn-0"><div class="pn-ttl">Input</div><div class="pn-shp">224&times;224&times;3</div><div class="pn-sub">Foto RGB</div></div>
            <div class="pipe-node" id="cn-1"><div class="pn-ttl">Conv1+Pool</div><div class="pn-shp">112&times;112&times;32</div><div class="pn-sub">896 p</div></div>
            <div class="pipe-node" id="cn-2"><div class="pn-ttl">Conv2+Pool</div><div class="pn-shp">56&times;56&times;64</div><div class="pn-sub">18.496 p</div></div>
            <div class="pipe-node" id="cn-3"><div class="pn-ttl">Conv3+Pool</div><div class="pn-shp">28&times;28&times;128</div><div class="pn-sub">73.856 p</div></div>
            <div class="pipe-node" id="cn-4"><div class="pn-ttl">GAP+D64</div><div class="pn-shp">128 &rarr; 64</div><div class="pn-sub">8.256 p</div></div>
            <div class="pipe-node" id="cn-5"><div class="pn-ttl">Softmax 5</div><div class="pn-shp">5 kelas</div><div class="pn-sub">325 p</div></div>
          </div>
          <div style="display:grid; grid-template-columns:122px 1fr; gap:12px; align-items:center; flex:1; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:10px 12px;">
            <div style="text-align:center;">
              <img id="cnn-char-img" src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:96px; height:96px; object-fit:cover; border-radius:10px; border:2px solid #4285F4;"/>
              <div id="cnn-char-lbl" style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#202124; margin-top:4px;">Target: Elsa</div>
            </div>
            <div id="cnn-prob-bars" style="display:flex; flex-direction:column; gap:6px;"></div>
          </div>
          <div id="cnn-verdict" class="callout red" style="font-size:11.5px; padding:7px 11px;">
            <strong>Hasil Nyata CNN Klasik (12 Epoch):</strong> Probabilitas masih berkerumun dekat 20% — filter belajar dari nol gagal menangkap ciri pembeda!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S14 · MASALAH CNN DARI NOL (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.8 Bukti Nyata — Mengapa CNN dari Nol Mentok" data-notes="Alokasi waktu: 1.0 menit. Tunjukkan grafik nyata 02_cnn_scratch_limit.png: CNN Klasik P03 (101.829 param) selama 12 epoch pada 103 foto train hanya meraih Val Acc {scr['final_val_acc']}%. Jembatan alami ke Bab 2: Pretrained CNN.">
      <div class="kicker">BAB 1 &middot; PENUTUP BAB 1 &middot; BUKTI EKSPERIMEN NYATA</div>
      <h2>CNN dari Nol pada <code>{sp['train']}</code> Foto: <span class="hl-red">Mentok di {scr['final_val_acc']}%</span></h2>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="img-box" style="padding:10px;">
          <img src="assets/P04/02_cnn_scratch_limit.png" alt="Kurva CNN Klasik From Scratch"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card tint-red" style="padding:13px 16px; gap:6px;">
            <div class="card-top-bar bar-red"></div>
            <div class="card-title" style="font-size:14.5px;">Mengapa Kurva Datar?</div>
            <div class="card-body" style="font-size:12.4px;">
              <ul>
                <li>Semua <code>{scr['params']:,}</code> bobot filter dimulai dari <strong>angka acak</strong>.</li>
                <li>Model harus belajar <em>dari nol</em> apa itu garis, bayangan, tekstur kain, sekaligus membedakan 5 tokoh — hanya dari <code>{sp['train']}</code> foto!</li>
                <li>Akibatnya <em>Val Acc</em> mentok <strong>{scr['final_val_acc']}%</strong> (setara menebak 1 dari 5 kelas secara acak).</li>
              </ul>
            </div>
          </div>
          <div class="card tint-green" style="padding:13px 16px; gap:6px;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14.5px;">Jembatan ke Bab 2 &rarr;</div>
            <div class="card-body" style="font-size:12.4px;">
              CNN-nya <strong>tidak salah</strong>. Ia hanya butuh <strong>pengalaman melihat</strong>. Bagaimana kalau kita pakai CNN yang bobotnya sudah terlatih di <strong>jutaan foto</strong>?
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S15 · DIVIDER BAB 2 (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-red",
            kicker="BAB 2 &middot; PRETRAINED CNN (IMAGENET)",
            title="CNN yang Sudah Belajar dari ImageNet",
            description="Mengintip isi 'otak' bobot Pretrained CNN (MobileNetV2): Feature Map nyata 4 kedalaman, uji Zero-Shot, hingga peta klaster 143 foto Frozen tanpa training sama sekali!",
            footer_label=footer,
            data_title="Bab 2 — Pretrained CNN (ImageNet)",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 2 (10 menit): membongkar apa sebenarnya isi bobot Pretrained CNN sebelum kita pakai untuk Transfer Learning.",
        )
    )

    # =========================================================================
    # S16 · IMAGENET & PRETRAINED WEIGHTS (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.1 ImageNet &amp; Pretrained Weights" data-notes="Alokasi waktu: 2.0 menit. Jelaskan ImageNet (jutaan foto, 1000 kelas), arti pretrained weights (file angka W &amp; b tersimpan), dan perkenalkan MobileNetV2 sebagai Pretrained CNN ringan ({pre['base_layers']} layer, {pre['base_params']:,} param, {pre['base_size_mb']} MB).">
      <div class="kicker">BAB 2 &middot; TAHAP 2.1 &middot; APA ITU PRETRAINED WEIGHTS?</div>
      <h2>ImageNet &amp; <span class="hl-red">Pretrained Weights</span></h2>
      <p class="subtitle">Daripada melatih CNN dari bobot acak, kita bisa mengunduh bobot CNN yang sudah lulus "sekolah visual" raksasa bernama <strong>ImageNet</strong>.</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card surface">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">1. DATASET IMAGENET</span>
          <div class="card-title" style="font-size:15px;">Jutaan Foto, 1.000 Kelas</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li>Berisi &gt;1 juta foto nyata sehari-hari (hewan, kendaraan, pakaian, benda rumah).</li>
              <li>Untuk lulus membedakan 1.000 kelas, CNN terpaksa mempelajari filter tepi, warna, bulu, kain, dan bentuk 3D yang sangat kaya.</li>
            </ul>
          </div>
        </div>
        <div class="card surface">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">2. PRETRAINED WEIGHTS</span>
          <div class="card-title" style="font-size:15px;">File Angka W &amp; b Siap Pakai</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li><code>weights=None</code> &rarr; semua filter mulai dari angka <strong>acak</strong> (seperti Bab 1).</li>
              <li><code>weights="imagenet"</code> &rarr; Keras mengunduh file <code>.h5</code> berisi jutaan bobot <code>W &amp; b</code> hasil training panjang di GPU raksasa!</li>
            </ul>
          </div>
        </div>
        <div class="card tint-green">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">3. PRETRAINED CNN PROYEK KITA</span>
          <div class="card-title" style="font-size:15px;">MobileNetV2 (CNN Ringan)</div>
          <div class="card-body" style="font-size:12.6px;">
            <ul>
              <li>Tetap <strong>100% keluarga CNN</strong>, dirancang ringan agar lancar di HP &amp; Google Colab gratis.</li>
              <li>Badan: <code>{pre['base_layers']} layer</code>, <code>{pre['base_params']:,}</code> param (<strong>{pre['base_size_mb']} MB</strong>).</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="callout" style="margin-top:12px;">
        <strong>Analogi Singkat:</strong> <em>Pretrained Weights</em> seperti fotografer berpengalaman yang sudah puluhan tahun mengenal cahaya, warna, dan bentuk objek — ia tinggal diberi contoh singkat siapa Anna, Elsa, Kristoff, Olaf, dan Sven.
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S17 · SIM #3 HIERARKI FITUR NYATA (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-fmap-slide" data-title="2.2 Simulator #3 — Intip Feature Map Pretrained CNN" data-notes="Alokasi waktu: 2.5 menit. Simulator #3: pilih karakter Frozen dan geser 4 kedalaman MobileNetV2 ImageNet (Conv1_relu -> block_6 -> block_13 -> out_relu) untuk melihat langsung Feature Map nyata yang dihasilkan bobot ImageNet.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.2 &middot; SIMULATOR #3 INTERAKTIF</div>
      <h2>Mengintip Isi Otak Pretrained CNN di <span class="hl-red">4 Kedalaman</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368;">1. PILIH KARAKTER FROZEN:</div>
          {_ds_chips("fm", "setFmChar", "elsa")}
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368; margin-top:2px;">2. PILIH KEDALAMAN LAYER:</div>
          <div style="display:flex; flex-direction:column; gap:6px;" id="fm-depth-cards">
            <div class="card surface sync-card" id="sc-fm-d1" onclick="setFmDepth('d1')" style="padding:7.5px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-blue"></div>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#1A73E8;">Kedalaman 1 &middot; <code>Conv1_relu</code> (112&times;112&times;32)</div>
              <div style="font-size:10.8px; color:#3C4043;">Menangkap <strong>tepi tajam &amp; kontras warna</strong> — bentuk figurin masih jelas.</div>
            </div>
            <div class="card surface sync-card" id="sc-fm-d2" onclick="setFmDepth('d2')" style="padding:7.5px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-yellow"></div>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#B06000;">Kedalaman 2 &middot; <code>block_6_expand_relu</code> (28&times;28&times;192)</div>
              <div style="font-size:10.8px; color:#3C4043;">Menggabungkan tepi jadi <strong>tekstur kain, rambut, &amp; lengkungan</strong>.</div>
            </div>
            <div class="card surface sync-card" id="sc-fm-d3" onclick="setFmDepth('d3')" style="padding:7.5px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-red"></div>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#C5221F;">Kedalaman 3 &middot; <code>block_13_expand_relu</code> (14&times;14&times;576)</div>
              <div style="font-size:10.8px; color:#3C4043;">Mulai menyala khusus di <strong>bagian tubuh/kepala</strong>, latar mulai padam.</div>
            </div>
            <div class="card surface sync-card" id="sc-fm-d4" onclick="setFmDepth('d4')" style="padding:7.5px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-green"></div>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#137333;">Kedalaman 4 &middot; <code>out_relu</code> (7&times;7&times;1280)</div>
              <div style="font-size:10.8px; color:#3C4043;"><strong>Konsep semantik abstrak</strong> (juga dipakai Grad-CAM di P08!).</div>
            </div>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui green" id="fm-play-btn" onclick="toggleFmPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepFmDepth()" style="padding:5px 10px; font-size:11.5px;">&#9197; +1 Kedalaman</button>
              <button type="button" class="btn-ui outline" onclick="resetFmSim()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="fm-badge" class="pill blue" style="font-size:10px; padding:3px 9px;">Elsa &middot; Conv1_relu (112&times;112&times;32)</span>
          </div>
          <div style="display:grid; grid-template-columns:180px 1fr; gap:14px; align-items:center; flex:1; min-height:0;">
            <div style="display:flex; flex-direction:column; align-items:center; gap:6px; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:10px;">
              <div style="font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#202124;">Foto Input (224&times;224)</div>
              <img id="fm-src-img" src="assets/P04/thumb_elsa.jpg" alt="Input" style="width:146px; height:146px; object-fit:cover; border-radius:9px; border:1.5px solid #4285F4;"/>
              <div id="fm-meta-txt" style="font-family:var(--font-code); font-size:9.8px; color:#5F6368; text-align:center;">Bobot: ImageNet<br/>(Belum dilatih Frozen)</div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:6px; background:#FFF; border:1.5px solid #C6DAFC; border-radius:11px; padding:9px; height:100%; justify-content:center;">
              <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#1A73E8;">4 Channel Teraktif (Eksekusi Nyata MobileNetV2)</div>
              <img id="fm-grid-img" src="assets/P04/fmap_elsa_d1.png" alt="Feature Map Nyata" style="max-height:228px; width:auto; object-fit:contain; border-radius:7px;"/>
            </div>
          </div>
          <div class="kpi-strip" style="grid-template-columns:repeat(3,1fr);">
            <div class="kpi-mini"><div class="k-num" id="fm-k-shape" style="font-size:14px;">112&times;112&times;32</div><div class="k-lbl">Ukuran Feature Map</div></div>
            <div class="kpi-mini"><div class="k-num" id="fm-k-mean" style="font-size:14px; color:#137333;">{fmap['by_char']['elsa']['d1']['mean_act']}</div><div class="k-lbl">Rata-rata Aktivasi</div></div>
            <div class="kpi-mini"><div class="k-num" id="fm-k-zero" style="font-size:14px; color:#B06000;">{fmap['by_char']['elsa']['d1']['zero_pct']}%</div><div class="k-lbl">Sel Bernilai 0 (ReLU)</div></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S18 · SIM #4 ZERO-SHOT IMAGENET (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-zs-slide" data-title="2.3 Simulator #4 — Uji Zero-Shot ImageNet" data-notes="Alokasi waktu: 1.5 menit. Simulator #4: klik tiap karakter Frozen (polos &amp; ramai) untuk melihat prediksi langsung MobileNetV2 ImageNet tanpa training. Semua label meleset (mis. Kristoff -> hammer), tetapi lihat mengapa ia menebak demikian!">
      <div class="kicker">BAB 2 &middot; TAHAP 2.3 &middot; SIMULATOR #4 INTERAKTIF</div>
      <h2>Uji Langsung (Zero-Shot): <span class="hl-red">Label Meleset</span>, Tapi Fitur Kaya</h2>
      <p class="subtitle">Apa yang terjadi jika kita langsung menyuruh Pretrained CNN ImageNet menebak foto Frozen <em>tanpa</em> melatihnya dulu?</p>
      <div class="split-40-60" style="align-items:stretch; gap:16px;">
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368;">PILIH FOTO UNTUK DIUJI ZERO-SHOT:</div>
          {_ds_chips("zs", "setZsChar", "kristoff")}
          <div style="display:flex; gap:7px;">
            <button type="button" class="btn-ui outline" id="zs-btn-elsa_ramai" onclick="setZsChar('elsa_ramai')" style="flex:1; padding:6px 8px; font-size:11px;">Elsa (Latar Ramai)</button>
            <button type="button" class="btn-ui outline" id="zs-btn-olaf_ramai" onclick="setZsChar('olaf_ramai')" style="flex:1; padding:6px 8px; font-size:11px;">Olaf (Latar Ramai)</button>
          </div>
          <div class="callout yellow" style="font-size:12.2px;">
            <strong>Kenapa Meleset?</strong><br/>
            Di dalam 1.000 kelas ImageNet <strong>memang tidak ada</strong> kelas <code>anna</code>, <code>elsa</code>, <code>kristoff</code>, <code>olaf</code>, atau <code>sven</code>! Jadi kepala ImageNet terpaksa memilih benda terdekat yang mirip bentuk/teksturnya.
          </div>
          <div class="callout green" style="font-size:12.2px;">
            <strong>Kabar Baiknya:</strong> Bentuk figurin, tepi, dan warna sudah terbaca jelas oleh badan CNN — kita tinggal mengganti <strong>daftar 1.000 kelas</strong> di kepalanya!
          </div>
        </div>
        <div class="card surface" style="padding:14px 18px; gap:12px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span id="zs-title" style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#202124;">Foto Asli: Kristoff (Polos)</span>
            <span class="pill red" style="font-size:10px; padding:2px 9px;">1.000 Kelas ImageNet (Zero-Shot)</span>
          </div>
          <div style="display:grid; grid-template-columns:168px 1fr; gap:16px; align-items:center; flex:1;">
            <img id="zs-img" src="assets/P04/thumb_kristoff.jpg" alt="Zero-shot" style="width:162px; height:186px; object-fit:cover; border-radius:12px; border:2px solid #EA4335;"/>
            <div style="display:flex; flex-direction:column; gap:10px;">
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#5F6368;">TOP-3 TEBAKAN NYATA MOBILENETV2 IMAGENET:</div>
              <div id="zs-bars" style="display:flex; flex-direction:column; gap:9px;"></div>
              <div id="zs-explain" class="mini-box" style="background:#FFF; border-color:#DADCE0; font-size:11.8px;"></div>
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S19 · SIM #5 RUANG FITUR PCA 2D (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-pca-slide" data-title="2.4 Simulator #5 — Ruang Fitur Piksel vs ImageNet" data-notes="Alokasi waktu: 1.5 menit. Simulator #5: animasikan seluruh {e5['n_points']} foto Frozen dari ruang Piksel Mentah ({e5['raw_1nn_acc']}% 1-NN) ke ruang Fitur ImageNet 1280-d ({e5['feat_1nn_acc']}% 1-NN) — karakter mengelompok sendiri TANPA training!">
      <div class="kicker">BAB 2 &middot; TAHAP 2.4 &middot; SIMULATOR #5 INTERAKTIF</div>
      <h2>Bukti Fitur Kaya: Karakter Mengelompok <span class="hl-green">Tanpa Training!</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-pca-raw" style="padding:11px 14px; gap:4px;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#C5221F;">Mode 1: Piksel Mentah ({e5['raw_dim']:,}-d)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.4;">5 karakter saling bertumpuk karena warna latar belakang polos vs ramai mendominasi nilai piksel.</div>
            <div style="font-family:var(--font-code); font-size:11px; color:#C5221F; font-weight:700;">Skor Tetangga Terdekat (1-NN): {e5['raw_1nn_acc']}%</div>
          </div>
          <div class="card surface sync-card" id="sc-pca-feat" style="padding:11px 14px; gap:4px;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333;">Mode 2: Fitur ImageNet ({e5['feat_dim']:,}-d)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.4;">Begitu lewat badan Pretrained CNN (<strong>0 epoch training!</strong>), foto karakter yang sama langsung merapat membentuk klaster!</div>
            <div style="font-family:var(--font-code); font-size:11px; color:#137333; font-weight:700;">Skor Tetangga Terdekat (1-NN): {e5['feat_1nn_acc']}% (+{round(e5['feat_1nn_acc']-e5['raw_1nn_acc'],1)} poin!)</div>
          </div>
          <div class="callout" style="font-size:11.8px; padding:8px 11px;">
            <strong>Artinya:</strong> Badan CNN sudah memisahkan 5 karakter dengan rapi — kita cukup memasang "garis pemisah" sederhana (<em>Head Baru</em>) di ujungnya!
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui outline" id="pca-btn-raw" onclick="setPcaMode('raw')" style="padding:5px 10px; font-size:11px;">1. Piksel Mentah</button>
              <button type="button" class="btn-ui green" id="pca-btn-feat" onclick="setPcaMode('feat')" style="padding:5px 10px; font-size:11px;">2. Fitur ImageNet 1280-d</button>
              <button type="button" class="btn-ui" id="pca-play-btn" onclick="togglePcaAnim()" style="padding:5px 10px; font-size:11px;">&#9654; Play Transisi</button>
            </div>
            <span id="pca-pill" class="pill green" style="font-size:10px; padding:2px 9px;">{e5['n_points']} Foto Frozen (PCA 2D Nyata)</span>
          </div>
          <div style="flex:1; min-height:0; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:6px; display:flex; align-items:center; justify-content:center;">
            <canvas id="pca-canvas" width="560" height="365" style="width:100%; height:100%; object-fit:contain;"></canvas>
          </div>
          <div style="display:flex; justify-content:center; gap:14px; flex-wrap:wrap; font-size:11px; font-weight:600;">
            <span><span style="display:inline-block; width:9px; height:9px; border-radius:50%; background:#EA4335;"></span> Anna</span>
            <span><span style="display:inline-block; width:9px; height:9px; border-radius:50%; background:#4285F4;"></span> Elsa</span>
            <span><span style="display:inline-block; width:9px; height:9px; border-radius:50%; background:#FBBC04;"></span> Kristoff</span>
            <span><span style="display:inline-block; width:9px; height:9px; border-radius:50%; background:#34A853;"></span> Olaf</span>
            <span><span style="display:inline-block; width:9px; height:9px; border-radius:50%; background:#8E24AA;"></span> Sven</span>
            <span style="color:#5F6368; font-weight:400;">(&bull; Bulat = Polos &nbsp; &#9650; Segitiga = Ramai)</span>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S20 · LAYER AWAL UMUM, LAYER AKHIR SPESIFIK (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.5 Layer Awal Umum, Layer Akhir Spesifik" data-notes="Alokasi waktu: 1.0 menit. Jelaskan prinsip Yosinski [CEK LINK]: fitur layer awal bersifat umum (tepi, warna, tekstur -> sangat bisa dipindah), sedangkan layer ujung spesifik tugas lama (1000 kelas ImageNet -> perlu diganti).">
      <div class="kicker">BAB 2 &middot; TAHAP 2.5 &middot; PRINSIP TRANSFERABILITAS FITUR</div>
      <h2>Layer Awal <span class="hl-blue">Umum</span>, Layer Akhir <span class="hl-red">Spesifik Tugas</span></h2>
      <p class="subtitle">Penelitian Yosinski dkk. <code>[CEK LINK]</code> membuktikan bahwa fitur di dalam CNN tersusun dari yang paling umum hingga paling khusus.</p>
      <div class="card surface" style="padding:16px 20px; gap:14px; flex:1; justify-content:space-between;">
        <div style="display:grid; grid-template-columns:1fr 1fr 1fr 0.9fr; gap:12px; flex:1; align-items:stretch;">
          <div class="card tint-blue" style="padding:13px 14px; gap:6px; justify-content:space-between;">
            <div class="card-top-bar bar-blue"></div>
            <span class="pill blue" style="font-size:10px;">LAYER AWAL (1–40)</span>
            <div class="card-title" style="font-size:14.5px;">Sangat Umum</div>
            <div class="card-body" style="font-size:12px;">Tepi, sudut, warna biru/cokelat, bayangan. Berguna untuk <strong>hampir semua foto</strong> di dunia.</div>
            <div style="font-family:var(--font-code); font-size:10.5px; font-weight:700; color:#137333; background:#FFF; padding:5px 8px; border-radius:7px; text-align:center;">&#128274; SIMPAN &amp; BEKUKAN</div>
          </div>
          <div class="card tint-yellow" style="padding:13px 14px; gap:6px; justify-content:space-between;">
            <div class="card-top-bar bar-yellow"></div>
            <span class="pill yellow" style="font-size:10px;">LAYER TENGAH (41–120)</span>
            <div class="card-title" style="font-size:14.5px;">Tekstur &amp; Pola</div>
            <div class="card-body" style="font-size:12px;">Lipatan baju, pola rambut, bentuk bulat kepala, permukaan kayu/plastik. Masih sangat relevan!</div>
            <div style="font-family:var(--font-code); font-size:10.5px; font-weight:700; color:#137333; background:#FFF; padding:5px 8px; border-radius:7px; text-align:center;">&#128274; SIMPAN &amp; BEKUKAN</div>
          </div>
          <div class="card tint-green" style="padding:13px 14px; gap:6px; justify-content:space-between;">
            <div class="card-top-bar bar-green"></div>
            <span class="pill green" style="font-size:10px;">LAYER ATAS (121–154)</span>
            <div class="card-title" style="font-size:14.5px;">Bagian Objek</div>
            <div class="card-body" style="font-size:12px;">Fitur abstrak pembentuk objek. Beku di Tahap 1, lalu boleh disesuaikan pelan di <strong>Fine-Tuning</strong>.</div>
            <div style="font-family:var(--font-code); font-size:10.5px; font-weight:700; color:#B06000; background:#FFF; padding:5px 8px; border-radius:7px; text-align:center;">&#128275; SESUAIKAN (TAHAP 2)</div>
          </div>
          <div class="card tint-red" style="padding:13px 14px; gap:6px; justify-content:space-between;">
            <div class="card-top-bar bar-red"></div>
            <span class="pill red" style="font-size:10px;">KEPALA LAMA</span>
            <div class="card-title" style="font-size:14.5px;">1.000 Kelas ImageNet</div>
            <div class="card-body" style="font-size:12px;">Hanya tahu <em>hammer</em>, <em>vacuum</em>, dll. Tidak tahu Frozen sama sekali!</div>
            <div style="font-family:var(--font-code); font-size:10.5px; font-weight:700; color:#C5221F; background:#FFF; padding:5px 8px; border-radius:7px; text-align:center;">&#9986; BUANG &amp; GANTI 5 KELAS</div>
          </div>
        </div>
        <div style="height:10px; border-radius:999px; background:linear-gradient(90deg,#4285F4 0%,#FBBC04 45%,#34A853 75%,#EA4335 100%); position:relative;"></div>
        <div style="display:flex; justify-content:space-between; font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#5F6368; margin-top:-6px;">
          <span>&larr; Lebih Umum (Mudah Dipindah ke Proyek Baru)</span>
          <span>Lebih Spesifik Tugas Lama (Diganti) &rarr;</span>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S21 · TANYA-JAWAB #3 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa3",
            qa_num=3,
            kicker="BAB 2 &middot; TANYA-JAWAB #3",
            title_html='Cek Paham: <span class="hl-red">Label Salah</span>, Tapi Bobot Berguna?',
            question_html=f"Saat uji Zero-Shot, Pretrained CNN menebak Kristoff sebagai <code>{zs['kristoff']['top3'][0]['label']} ({zs['kristoff']['top3'][0]['prob']}%)</code>. Mengapa bobotnya tetap sangat berharga untuk proyek Frozen kita?",
            choices=[
                "A. Karena Kristoff nanti akan kita beri label 'hammer' di dataset Frozen",
                "B. Karena yang salah hanya kepala 1.000 kelasnya; badan CNN-nya sudah memisahkan fitur 5 karakter dengan rapi",
                "C. Karena bobot ImageNet otomatis menghapus latar belakang ramai",
            ],
            correct_choice="B",
            answer_html=f"<strong>Jawaban: B.</strong> Kepala 1.000 kelas tidak mengenal Frozen, tetapi fitur 1.280 angka dari badan CNN sudah mengelompokkan 5 karakter dengan akurasi tetangga terdekat <strong>{e5['feat_1nn_acc']}%</strong> bahkan sebelum dilatih!",
            vis_q_html=f"""
              <div style="display:flex; flex-direction:column; align-items:center; gap:9px;">
                <img src="assets/P04/thumb_kristoff.jpg" alt="Kristoff" style="width:140px; height:140px; object-fit:cover; border-radius:12px; border:2px solid #EA4335;"/>
                <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-family:var(--font-code); font-size:11.5px; width:100%;">
                  Zero-Shot ImageNet:<br/><strong>{zs['kristoff']['top3'][0]['label']}</strong> ({zs['kristoff']['top3'][0]['prob']}%)
                </div>
                <div style="font-size:11.2px; color:#5F6368;">Apakah artinya Pretrained CNN ini gagal?</div>
              </div>
            """,
            vis_a_html=f"""
              <div style="display:flex; flex-direction:column; gap:8px; text-align:left; font-size:12px;">
                <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; text-align:center;">&#10003; Pisahkan Badan vs Kepala!</div>
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;"><strong>Badan (Layer 1–154):</strong> Sudah kenal tepi, warna, &amp; bentuk (1-NN klaster naik <code>{e5['raw_1nn_acc']}% &rarr; {e5['feat_1nn_acc']}%</code>).</div>
                <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;"><strong>Kepala Lama (1000 kelas):</strong> Sumber tebakan meleset &rarr; cukup dibuang (<code>include_top=False</code>).</div>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Pastikan peserta benar-benar menangkap perbedaan antara Badan CNN (feature extractor) dan Kepala (classifier).",
            bar_color="red",
            data_title="Tanya-Jawab #3 — Mengapa Bobot ImageNet Berguna",
        )
    )

    # =========================================================================
    # S22 · DIVIDER BAB 3 (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-green",
            kicker="BAB 3 &middot; TRANSFER LEARNING",
            title="Base Beku + Head Baru",
            description="Membedah anatomi Transfer Learning dari potong kepala sampai Zoom-In GAP, Dropout, Dense Softmax 5, lalu membandingkan Feature Extraction vs Fine-Tuning pada data nyata.",
            footer_label=footer,
            data_title="Bab 3 — Transfer Learning: Base Beku + Head Baru",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 3 (16.5 menit): inti utama sesi P04.",
        )
    )

    # =========================================================================
    # S23 · DEFINISI & ANALOGI TRANSFER LEARNING (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.1 Apa Itu Transfer Learning?" data-notes="Alokasi waktu: 1.5 menit. Definisikan Transfer Learning secara lugas: memakai ulang bobot model dari tugas besar (ImageNet) sebagai titik awal untuk tugas baru (5 karakter Frozen) yang datanya terbatas.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.1 &middot; KONSEP INTI</div>
      <h2>Apa Itu <span class="hl-green">Transfer Learning</span>?</h2>
      <p class="subtitle"><strong>Transfer Learning</strong> adalah teknik memindahkan bobot hasil belajar dari tugas besar (sumber) untuk mempercepat dan meningkatkan akurasi tugas baru (target) yang datanya kecil.</p>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="card surface" style="padding:15px 18px; justify-content:space-between;">
          <div style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Alur Perpindahan Pengetahuan</div>
          <div style="display:grid; grid-template-columns:1fr auto 1fr; gap:10px; align-items:center;">
            <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:12px;">
              <span class="pill blue" style="font-size:9.5px; padding:2px 7px;">TUGAS SUMBER</span>
              <div style="font-family:var(--font-title); font-size:14px; font-weight:700; margin-top:6px;">ImageNet</div>
              <div style="font-size:11.6px; color:#3C4043; margin-top:4px;">&gt;1 juta foto umum, 1.000 kelas &rarr; menghasilkan bobot fitur visual yang matang.</div>
            </div>
            <div style="text-align:center;">
              <div style="font-size:26px; font-weight:800; color:#137333;">&rarr;</div>
              <div style="font-family:var(--font-code); font-size:9.5px; color:#137333; font-weight:700;">TRANSFER<br/>BOBOT</div>
            </div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:12px;">
              <span class="pill green" style="font-size:9.5px; padding:2px 7px;">TUGAS TARGET</span>
              <div style="font-family:var(--font-title); font-size:14px; font-weight:700; margin-top:6px;">Disney Frozen</div>
              <div style="font-size:11.6px; color:#3C4043; margin-top:4px;">{n_tot} foto (<code>{sp['train']}</code> train), 5 kelas &rarr; melatih kepala baru saja sudah akurat!</div>
            </div>
          </div>
          <div class="callout green" style="font-size:12.2px;">
            <strong>Analogi Sederhana:</strong> Orang yang sudah mahir membaca huruf &amp; kata dalam Bahasa Indonesia tidak perlu belajar mengeja abjad dari nol saat belajar membaca buku resep baru — cukup belajar istilah masakannya saja.
          </div>
        </div>
        <div class="card tint-blue" style="padding:15px 17px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">3 SYARAT TRANSFER LEARNING EFEKTIF</span>
          <div style="display:flex; flex-direction:column; gap:9px; flex:1; justify-content:center;">
            <div class="mini-box"><strong>1. Domain Sama (Foto RGB):</strong> Sama-sama gambar alami berbasis cahaya, tepi, &amp; warna.</div>
            <div class="mini-box"><strong>2. Dataset Target Kecil:</strong> Ratusan hingga ribuan foto (bukan jutaan) sehingga rawan <em>overfit</em> jika dilatih dari nol.</div>
            <div class="mini-box"><strong>3. Format Input Cocok:</strong> Foto baru diproses dengan ukuran &amp; skala piksel yang sama dengan model asal!</div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S24 · SIM #6 BEDAH KEPALA — BIG SIM (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-surg-slide" data-title="3.2 Simulator #6 — Bedah Kepala Pretrained CNN" data-notes="Alokasi waktu: 2.5 menit. Big Sim Bab 3 (induk dari Zoom-In S25-S27): jalankan 4 tahap bedah kepala (include_top=True -> include_top=False -> base.trainable=False -> pasang Head Baru 6.405 param).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.2 &middot; SIMULATOR #6 (INDUK ZOOM-IN S25–S27)</div>
      <h2>Bedah Anatomi: <span class="hl-green">Potong Kepala, Bekukan Base, Pasang Head</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-sg-0" onclick="setSurgStep(0)" style="padding:8px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#C5221F;">Tahap 1: Model Utuh ImageNet</div>
            <div style="font-size:10.8px; color:#3C4043;"><code>include_top=True</code> &rarr; total <code>{pre['full_imagenet_params']:,}</code> param berujung 1.000 kelas.</div>
          </div>
          <div class="card surface sync-card" id="sc-sg-1" onclick="setSurgStep(1)" style="padding:8px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#B06000;">Tahap 2: Potong Kepala Lama</div>
            <div style="font-size:10.8px; color:#3C4043;"><code>include_top=False</code> &rarr; tersisa badan <code>154</code> layer berujung <code>7&times;7&times;1280</code>.</div>
          </div>
          <div class="card surface sync-card" id="sc-sg-2" onclick="setSurgStep(2)" style="padding:8px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#1A73E8;">Tahap 3: Bekukan Badan (Base Beku &#128274;)</div>
            <div style="font-size:10.8px; color:#3C4043;"><code>base.trainable = False</code> &rarr; <code>{pre['base_params']:,}</code> bobot ImageNet dikunci aman!</div>
          </div>
          <div class="card surface sync-card" id="sc-sg-3" onclick="setSurgStep(3)" style="padding:8px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#137333;">Tahap 4: Pasang Head Baru (5 Karakter)</div>
            <div style="font-size:10.8px; color:#3C4043;"><code>GAP &rarr; Dropout(0.25) &rarr; Dense(5)</code> &rarr; cuma <strong>{fe['trainable_params']:,} param</strong> dilatih!</div>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui green" id="sg-play-btn" onclick="toggleSurgPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepSurg()" style="padding:5px 10px; font-size:11.5px;">&#9197; +1 Tahap</button>
              <button type="button" class="btn-ui outline" onclick="resetSurg()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="sg-pill" class="pill green" style="font-size:10px; padding:3px 9px;">Tahap 4/4 &middot; Siap Latih Tahap 1</span>
          </div>
          <div id="sg-diagram" style="flex:1; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:12px; display:flex; flex-direction:column; justify-content:center; gap:10px;">
            <div style="display:grid; grid-template-columns:76px 1.25fr 1fr; gap:10px; align-items:center;">
              <div style="text-align:center;">
                <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:68px; height:68px; object-fit:cover; border-radius:9px; border:1.5px solid #4285F4;"/>
                <div style="font-family:var(--font-code); font-size:8.8px; color:#5F6368; margin-top:2px;">224&times;224&times;3</div>
              </div>
              <div id="sg-base-box" style="border-radius:11px; padding:12px; border:2px solid #4285F4; background:#E8F0FE; text-align:center; transition:all 0.25s;">
                <div id="sg-base-lock" style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">&#128274; BADAN PRETRAINED CNN (BEKU)</div>
                <div style="font-family:var(--font-code); font-size:10px; color:#3C4043; margin-top:3px;">154 Layer &middot; {pre['base_params']:,} param</div>
                <div style="font-family:var(--font-code); font-size:9.5px; color:#1A73E8; margin-top:3px;">Output: 7 &times; 7 &times; 1280</div>
              </div>
              <div id="sg-head-box" style="border-radius:11px; padding:10px; border:2px solid #34A853; background:#E6F4EA; text-align:center; transition:all 0.25s;">
                <div id="sg-head-ttl" style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#137333;">&#10024; HEAD BARU (DILATIH)</div>
                <div id="sg-head-sub" style="font-family:var(--font-code); font-size:9.8px; color:#202124; margin-top:4px;">GAP (1280)<br/>&darr; Dropout (0.25)<br/>&darr; Dense(5, softmax)</div>
              </div>
            </div>
            <pre class="code" id="sg-code" style="font-size:10.6px; padding:8px 12px; margin:0;"></pre>
          </div>
          <div class="kpi-strip" style="grid-template-columns:repeat(3,1fr);">
            <div class="kpi-mini"><div class="k-num" id="sg-k-tot" style="font-size:15px;">{fe['total_params']:,}</div><div class="k-lbl">Total Parameter</div></div>
            <div class="kpi-mini"><div class="k-num" id="sg-k-frz" style="font-size:15px; color:#5F6368;">{fe['frozen_params']:,}</div><div class="k-lbl">Param Beku &#128274;</div></div>
            <div class="kpi-mini"><div class="k-num" id="sg-k-trn" style="font-size:15px; color:#137333;">{fe['trainable_params']:,}</div><div class="k-lbl">Param Dilatih &#9998;</div></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S25 · ZOOM-IN A: GAP (1.5m)
    # =========================================================================
    g7 = gap_st["sample_7x7"]
    grid_cells = []
    for row in g7:
        for val in row:
            alpha = min(1.0, max(0.08, val / max(0.5, gap_st["overall_max"])))
            bg = f"rgba(26,115,232,{alpha:.2f})"
            fg = "#FFFFFF" if alpha > 0.55 else "#202124"
            grid_cells.append(
                f'<div style="background:{bg}; color:{fg}; font-family:var(--font-code); font-size:9.4px; font-weight:700; display:grid; place-items:center; border-radius:4px; height:27px;">{val:.1f}</div>'
            )
    top5_html = "".join(
        f'<div style="display:flex; justify-content:space-between; font-family:var(--font-code); font-size:11px; padding:4px 8px; background:#F8F9FA; border-radius:6px; border:1px solid #E0E3E7;">'
        f'<span>Channel #{item["ch"]}</span><strong style="color:#137333;">{item["val"]:.3f}</strong></div>'
        for item in gap_st["top5_channels"]
    )
    slides.append(f"""
    <section class="slide" data-title="3.3 Zoom-In A — GlobalAveragePooling2D (GAP)" data-notes="Alokasi waktu: 1.5 menit. Zoom-In A dari Slide 24: bedah bagaimana GAP mengubah tensor 7x7x1280 menjadi vektor 1280 angka dengan merata-ratakan tiap peta 7x7 — contoh angka nyata Channel #{gap_st['sample_channel']} foto Elsa (rata-rata {gap_st['sample_7x7_mean']}).">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
        <div class="kicker" style="margin-bottom:0;">BAB 3 &middot; TAHAP 3.3 &middot; ZOOM-IN HEAD BARU (1/3)</div>
        <span class="pill green" style="font-size:10px; padding:2px 9px;">&#128205; Posisi di Slide 24: Layer Pertama Head Baru</span>
      </div>
      <h2>Zoom-In A: <span class="hl-blue">GlobalAveragePooling2D</span> (GAP)</h2>
      <p class="subtitle">Ujung badan MobileNetV2 mengeluarkan kubus <code>7&times;7&times;1280</code> (= <code>62.720</code> angka). GAP merata-ratakan setiap lembar <code>7&times;7</code> jadi 1 angka ringkas.</p>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="card surface" style="padding:13px 16px; gap:10px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Data Nyata Elsa: Channel #{gap_st['sample_channel']} (<code>7&times;7 = 49</code> sel)</span>
            <span class="pill blue" style="font-size:10px; padding:2px 8px;">0 Parameter!</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr auto 150px; gap:12px; align-items:center; flex:1;">
            <div style="display:grid; grid-template-columns:repeat(7,1fr); gap:3px; background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:8px;">
              {"".join(grid_cells)}
            </div>
            <div style="text-align:center;">
              <div style="font-size:22px; font-weight:800; color:#1A73E8;">&rarr;</div>
              <div style="font-family:var(--font-code); font-size:9.5px; color:#5F6368;">rata-rata<br/>49 angka</div>
            </div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:center; padding:14px 10px;">
              <div style="font-size:10.5px; color:#5F6368;">1 Nilai Ringkas</div>
              <div style="font-family:var(--font-title); font-size:26px; font-weight:700; color:#137333; margin:4px 0;">{gap_st['sample_7x7_mean']}</div>
              <div style="font-family:var(--font-code); font-size:9.6px; color:#3C4043;">Slot #{gap_st['sample_channel']} dari 1.280</div>
            </div>
          </div>
          <div class="callout" style="font-size:11.8px; padding:8px 11px;">
            <strong>Kenapa GAP, bukan Flatten?</strong> Jika pakai <code>Flatten</code>, <code>62.720 &times; 5 = 313.605</code> param di head (rawan hafal!). Dengan <strong>GAP</strong>, head cuma butuh <code>1.280 &times; 5 + 5 = 6.405</code> param (<strong>49&times; lebih hemat</strong>)!
          </div>
        </div>
        <div class="card surface" style="padding:13px 16px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div class="card-title" style="font-size:14px;">Top-5 Fitur Terkuat Elsa (dari 1.280)</div>
          <div style="display:flex; flex-direction:column; gap:6px;">
            {top5_html}
          </div>
          <div class="mini-box" style="background:#F8F9FA; font-size:11.6px;">
            Dari <code>1.280</code> fitur Elsa, sebanyak <code>{gap_st['zero_channels']}</code> bernilai nol dan sisanya membentuk "sidik jari visual" unik Elsa yang siap dibaca <code>Dense(5)</code>.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S26 · ZOOM-IN B: DROPOUT (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.4 Zoom-In B — Dropout (Pencegah Hafalan)" data-notes="Alokasi waktu: 1.0 menit. Zoom-In B dari Slide 24: Dropout(0.25) mematikan 25% sinyal acak hanya saat training agar model tidak bergantung pada 1-2 fitur saja di dataset kecil.">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
        <div class="kicker" style="margin-bottom:0;">BAB 3 &middot; TAHAP 3.4 &middot; ZOOM-IN HEAD BARU (2/3)</div>
        <span class="pill green" style="font-size:10px; padding:2px 9px;">&#128205; Posisi di Slide 24: Layer Kedua Head Baru</span>
      </div>
      <h2>Zoom-In B: <span class="hl-yellow">Dropout(0.25)</span> — Mencegah Menghafal Data Kecil</h2>
      <p class="subtitle">Saat hanya punya <code>{sp['train']}</code> foto latih, head bisa "curang" dengan hanya mengandalkan segelintir fitur (mis. warna latar). Dropout memaksanya belajar merata.</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-yellow" style="padding:15px 18px; justify-content:space-between;">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">SAAT TRAINING (training=True)</span>
          <div class="card-title" style="font-size:15px;">25% Fitur Dimatikan Acak Tiap Batch</div>
          <svg viewBox="0 0 380 128" style="width:100%; max-height:132px;">
            <g font-family="Roboto Mono" font-size="10" text-anchor="middle">
              <circle cx="48" cy="40" r="18" fill="#4285F4"/><text x="48" y="44" fill="#FFF">f1</text>
              <circle cx="116" cy="40" r="18" fill="#EA4335" opacity="0.32" stroke="#EA4335" stroke-dasharray="3,2"/><text x="116" y="44" fill="#C5221F">OFF</text>
              <circle cx="184" cy="40" r="18" fill="#4285F4"/><text x="184" y="44" fill="#FFF">f3</text>
              <circle cx="252" cy="40" r="18" fill="#4285F4"/><text x="252" y="44" fill="#FFF">f4</text>
              <circle cx="320" cy="40" r="18" fill="#EA4335" opacity="0.32" stroke="#EA4335" stroke-dasharray="3,2"/><text x="320" y="44" fill="#C5221F">OFF</text>
              <line x1="48" y1="58" x2="184" y2="102" stroke="#4285F4" stroke-width="1.6"/>
              <line x1="184" y1="58" x2="184" y2="102" stroke="#4285F4" stroke-width="1.6"/>
              <line x1="252" y1="58" x2="184" y2="102" stroke="#4285F4" stroke-width="1.6"/>
              <rect x="122" y="96" width="124" height="24" rx="8" fill="#137333"/><text x="184" y="112" fill="#FFF" font-weight="700">Dense(5)</text>
            </g>
          </svg>
          <div style="font-size:12.2px; color:#3C4043;">Karena selalu ada fitur yang "izin absen" bergantian, model terpaksa mengenali Elsa dari <strong>banyak ciri sekaligus</strong> (rambut + gaun + wajah).</div>
        </div>
        <div class="card tint-green" style="padding:15px 18px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">SAAT EVALUASI / PREDIKSI (training=False)</span>
          <div class="card-title" style="font-size:15px;">100% Fitur Aktif Kembali (Konsisten)</div>
          <svg viewBox="0 0 380 128" style="width:100%; max-height:132px;">
            <g font-family="Roboto Mono" font-size="10" text-anchor="middle">
              <circle cx="48" cy="40" r="18" fill="#34A853"/><text x="48" y="44" fill="#FFF">f1</text>
              <circle cx="116" cy="40" r="18" fill="#34A853"/><text x="116" y="44" fill="#FFF">f2</text>
              <circle cx="184" cy="40" r="18" fill="#34A853"/><text x="184" y="44" fill="#FFF">f3</text>
              <circle cx="252" cy="40" r="18" fill="#34A853"/><text x="252" y="44" fill="#FFF">f4</text>
              <circle cx="320" cy="40" r="18" fill="#34A853"/><text x="320" y="44" fill="#FFF">f5</text>
              <line x1="48" y1="58" x2="184" y2="102" stroke="#34A853" stroke-width="1.6"/>
              <line x1="116" y1="58" x2="184" y2="102" stroke="#34A853" stroke-width="1.6"/>
              <line x1="184" y1="58" x2="184" y2="102" stroke="#34A853" stroke-width="1.6"/>
              <line x1="252" y1="58" x2="184" y2="102" stroke="#34A853" stroke-width="1.6"/>
              <line x1="320" y1="58" x2="184" y2="102" stroke="#34A853" stroke-width="1.6"/>
              <rect x="122" y="96" width="124" height="24" rx="8" fill="#137333"/><text x="184" y="112" fill="#FFF" font-weight="700">Dense(5)</text>
            </g>
          </svg>
          <div style="font-size:12.2px; color:#3C4043;">Keras otomatis menonaktifkan Dropout saat <code>model.evaluate()</code> dan <code>model.predict()</code>, sehingga hasil prediksi stabil dan memiliki <strong>0 parameter tambahan</strong>.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S27 · ZOOM-IN C: DENSE SOFTMAX 5 (1.5m)
    # =========================================================================
    elsa_fe_probs = fe["show_probs"]["elsa"]
    elsa_bars = []
    for cls, pr in zip(d["classes"], elsa_fe_probs):
        col = "#34A853" if cls == "elsa" else "#9AA0A6"
        w = max(2.0, pr)
        elsa_bars.append(
            f'<div class="prob-row"><strong style="text-transform:capitalize;">{cls}</strong>'
            f'<div class="prob-track"><div class="prob-fill" style="width:{w}%; background:{col};"></div></div>'
            f'<span style="font-family:var(--font-code); font-weight:700; text-align:right; color:{"#137333" if cls=="elsa" else "#5F6368"};">{pr:.1f}%</span></div>'
        )
    slides.append(f"""
    <section class="slide" data-title="3.5 Zoom-In C — Dense Softmax 5 (6.405 Param)" data-notes="Alokasi waktu: 1.5 menit. Zoom-In C dari Slide 24: sambungkan kembali ke ilmu P02! Dense(5, activation='softmax') mengambil 1.280 fitur dari GAP, memakai 1.280x5 + 5 = 6.405 parameter, dan mengeluarkan probabilitas 5 karakter Frozen.">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
        <div class="kicker" style="margin-bottom:0;">BAB 3 &middot; TAHAP 3.5 &middot; ZOOM-IN HEAD BARU (3/3)</div>
        <span class="pill green" style="font-size:10px; padding:2px 9px;">&#128205; Posisi di Slide 24: Layer Ujung Output</span>
      </div>
      <h2>Zoom-In C: <span class="hl-green">Dense(5, Softmax)</span> — 6.405 Parameter Saja!</h2>
      <p class="subtitle">Persis seperti P02, hanya saja inputnya bukan lagi piksel mentah <code>150.528</code> angka — melainkan <code>1.280</code> fitur matang dari Pretrained CNN!</p>
      <div class="split-40-60" style="align-items:stretch; gap:16px;">
        <div class="card tint-blue" style="padding:15px 18px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">HITUNGAN PARAMETER HEAD</span>
          <div class="formula-box" style="background:#FFF; font-size:14px; padding:12px;">
            (1.280 &times; 5) + 5 Bias = <strong style="color:#137333;">{fe['trainable_params']:,}</strong>
          </div>
          <div class="card-body" style="font-size:12.5px;">
            <ul>
              <li><strong>1.280 bobot</strong> per karakter menimbang fitur mana yang ciri khas Elsa, Olaf, Anna, Kristoff, atau Sven.</li>
              <li>Hanya <strong>{round(fe['trainable_params']/fe['total_params']*100, 2)}%</strong> dari total parameter model yang dilatih di Tahap 1!</li>
              <li>Karena super ringan, <code>{sp['train']}</code> foto latih sudah cukup tanpa cepat <em>overfit</em>.</li>
            </ul>
          </div>
        </div>
        <div class="card surface" style="padding:15px 18px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Output Nyata Setelah Tahap 1 (10 Epoch · Base Beku)</span>
            <span class="pill green" style="font-size:10px; padding:2px 9px;">Total = 100%</span>
          </div>
          <div style="display:grid; grid-template-columns:120px 1fr; gap:14px; align-items:center; flex:1;">
            <div style="text-align:center;">
              <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:108px; height:108px; object-fit:cover; border-radius:11px; border:2px solid #34A853;"/>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#137333; margin-top:5px;">Foto Elsa</div>
            </div>
            <div style="display:flex; flex-direction:column; gap:8px;">
              {"".join(elsa_bars)}
            </div>
          </div>
          <div class="callout green" style="font-size:11.8px; padding:8px 11px;">
            <strong>Bandingkan dengan Slide 13:</strong> CNN dari nol masih ragu ~20%, sedangkan Head <code>6.405</code> param di atas fitur ImageNet langsung yakin menebak <strong>Elsa ({elsa_fe_probs[1]:.1f}%)</strong>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S28 · TANYA-JAWAB #4 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa4",
            qa_num=4,
            kicker="BAB 3 &middot; TANYA-JAWAB #4",
            title_html='Cek Hitung: <span class="hl-green">Trainable Parameters</span> di Head Baru',
            question_html="Misal nanti proyek ditambah jadi <strong>8 karakter Disney</strong> (bukan 5). Base MobileNetV2 dibekukan (GAP menghasilkan <code>1.280</code> fitur), lalu dipasang <code>Dense(8, softmax)</code>. Berapa jumlah parameter yang dilatih?",
            choices=[
                "A. 1.280 &times; 8 = 10.240 parameter",
                "B. (1.280 &times; 8) + 8 = 10.248 parameter",
                "C. 2.257.984 + 10.248 = 2.268.232 parameter",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B (10.248 parameter).</strong> Setiap neuron output punya 1.280 bobot <code>W</code> plus 1 <code>Bias</code>, jadi <code>(1.280 &times; 8) + 8 = 10.248</code>. Opsi C keliru karena <code>2.257.984</code> bobot base sedang <strong>dibekukan</strong> (tidak ikut diperbarui).",
            vis_q_html="""
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124; margin-bottom:10px;">Arsitektur 8 Kelas (Base Beku)</div>
              <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-family:var(--font-code); font-size:11.5px; padding:10px;">
                &#128274; Base Beku (2.257.984 param)<br/>&darr; GAP &rarr; <strong>1.280 fitur</strong>
              </div>
              <div style="font-size:18px; color:#5F6368; margin:5px 0;">&darr;</div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-family:var(--font-code); font-size:12px; padding:10px;">
                &#9998; Dense(<strong>8</strong>, activation='softmax')<br/>Trainable = ?
              </div>
            """,
            vis_a_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Rumus Cepat Head Baru</div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-family:var(--font-code); font-size:12px; padding:11px; text-align:left;">
                Weight = 1.280 &times; 8 = 10.240<br/>
                Bias&nbsp;&nbsp;&nbsp;= 8<br/>
                <strong>Total&nbsp;&nbsp;= 10.248 trainable</strong>
              </div>
              <div style="font-size:11.4px; color:#5F6368; margin-top:8px;">Ingat: GAP &amp; Dropout punya <strong>0</strong> parameter, dan Base sedang beku!</div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Latihan hitung cepat seperti Q&A #4 di P02 agar peserta refleks membedakan total vs trainable parameters.",
            bar_color="green",
            data_title="Tanya-Jawab #4 — Hitung Trainable Parameters",
        )
    )

    # =========================================================================
    # S29 · SIM #7 FEATURE EXTRACTION VS FINE-TUNING (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-ft-slide" data-title="3.6 Simulator #7 — Feature Extraction vs Fine-Tuning" data-notes="Alokasi waktu: 2.5 menit. Simulator #7: geser slider 'Buka N Layer Teratas' (0..154) untuk melihat jumlah trainable parameter nyata Keras, perbedaan Tahap 1 Feature Extraction vs Tahap 2 Fine-Tuning, dan alasan Learning Rate wajib dikecilkan (~1e-5).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.6 &middot; SIMULATOR #7 INTERAKTIF</div>
      <h2>Feature Extraction vs <span class="hl-green">Fine-Tuning</span> (Strategi 2 Tahap)</h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card tint-blue sync-card" id="sc-ft-fe" style="padding:10px 13px; gap:4px;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">Tahap 1: Feature Extraction (N = 0)</div>
            <div style="font-size:11.4px; color:#3C4043;">Seluruh base <strong>beku &#128274;</strong>; hanya latih Head Baru (<code>{fe['trainable_params']:,}</code> param) dengan <code>LR = 1e-3</code>. Aman, cepat, pondasi wajib!</div>
          </div>
          <div class="card tint-green sync-card" id="sc-ft-ft" style="padding:10px 13px; gap:4px;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">Tahap 2: Fine-Tuning Tipis (N = 20–30)</div>
            <div style="font-size:11.4px; color:#3C4043;">Setelah head matang, buka <strong>sebagian layer atas</strong> dengan <strong>LR sangat kecil</strong> (<code>2e-5</code>) agar bobot ImageNet dipoles pelan tanpa rusak!</div>
          </div>
          <div class="card tint-red sync-card" id="sc-ft-all" style="padding:10px 13px; gap:4px;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F;">Bahaya Membuka Semua (N = 154)</div>
            <div style="font-size:11.4px; color:#3C4043;">&gt;2,2 juta bobot ikut berubah pada <code>{sp['train']}</code> foto &rarr; risiko <strong>overfitting parah</strong> &amp; merusak fitur dasar ImageNet!</div>
          </div>
          <div class="callout yellow" style="font-size:11.3px; padding:7px 10px;">
            <strong>Catatan Kurikulum:</strong> Hari ini kita pahami konsep + 1 demo; resep penuh callbacks &amp; tuning dikupas tuntas di <strong>P07</strong>.
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:10px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Buka N Layer Teratas MobileNetV2 (BN tetap beku)</span>
            <div style="display:flex; gap:5px;">
              <button type="button" class="btn-ui outline" onclick="setFtPreset(0)" style="padding:3px 8px; font-size:10.5px;">FE (0)</button>
              <button type="button" class="btn-ui green" onclick="setFtPreset(3)" style="padding:3px 8px; font-size:10.5px;">FT Ideal (30)</button>
              <button type="button" class="btn-ui outline" onclick="setFtPreset(7)" style="padding:3px 8px; font-size:10.5px;">Buka Semua (154)</button>
            </div>
          </div>
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:10px 13px;">
            <div class="sim-slider-row" style="grid-template-columns:150px 1fr 78px;">
              <span>Layer Teratas Dibuka</span>
              <input type="range" id="ft-slider" min="0" max="7" step="1" value="3" oninput="renderFtSim()"/>
              <span class="sim-val" id="ft-n-lbl">30 layer</span>
            </div>
            <div style="margin-top:10px;">
              <div style="display:flex; height:28px; border-radius:9px; overflow:hidden; border:1.4px solid #DADCE0; font-family:var(--font-code); font-size:10px; font-weight:700;">
                <div id="ft-bar-frz" style="background:#E8F0FE; color:#1A73E8; display:flex; align-items:center; justify-content:center; transition:width 0.2s;">&#128274; Beku</div>
                <div id="ft-bar-open" style="background:#34A853; color:#FFF; display:flex; align-items:center; justify-content:center; transition:width 0.2s;">&#128275; Dibuka</div>
                <div style="width:48px; background:#FBBC04; color:#202124; display:flex; align-items:center; justify-content:center; flex-shrink:0;">Head</div>
              </div>
              <div style="display:flex; justify-content:space-between; font-size:10px; color:#5F6368; margin-top:4px;">
                <span>Layer 1 (Tepi Umum)</span><span>Layer 154 (Konsep) &rarr; Head 5 Kelas</span>
              </div>
            </div>
          </div>
          <div class="kpi-strip" style="grid-template-columns:repeat(3,1fr);">
            <div class="kpi-mini"><div class="k-num" id="ft-k-trn" style="font-size:15px; color:#137333;">0</div><div class="k-lbl">Trainable Param</div></div>
            <div class="kpi-mini"><div class="k-num" id="ft-k-pct" style="font-size:15px; color:#1A73E8;">0%</div><div class="k-lbl">% Bobot Hidup</div></div>
            <div class="kpi-mini"><div class="k-num" id="ft-k-lr" style="font-size:15px; color:#B06000;">2e-5</div><div class="k-lbl">LR Disarankan</div></div>
          </div>
          <pre class="code" id="ft-code-box" style="font-size:10.6px; padding:10px 13px; margin:0; flex:1; display:flex; align-items:center;"># Tahap 2: Buka 30 layer teratas, tetapi tetap kunci BatchNormalization!
base_model.trainable = True
for layer in base_model.layers[:-30]:
    layer.trainable = False
for layer in base_model.layers:
    if isinstance(layer, tf.keras.layers.BatchNormalization):
        layer.trainable = False
model.compile(optimizer=tf.keras.optimizers.Adam(2e-5), ...)</pre>
          <div id="ft-status-box" class="callout green" style="font-size:11.8px; padding:8px 11px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S30 · KAPAN TRANSFER LEARNING EFEKTIF? MATRIKS 2x2 (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.7 Kapan Transfer Learning Efektif? (Matriks 2×2)" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan matriks 2x2 Ukuran Dataset x Kemiripan dengan ImageNet. Tandai posisi proyek Frozen ({n_tot} foto nyata -> Data Kecil + Mirip ImageNet -> Feature Extraction lalu Fine-Tuning tipis).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.7 &middot; PANDUAN STRATEGI</div>
      <h2>Kapan Transfer Learning Efektif? <span class="hl-green">Matriks 2&times;2</span></h2>
      <p class="subtitle">Tidak semua masalah memakai strategi sama. Pilih berdasarkan <strong>ukuran dataset</strong> dan <strong>kemiripan dengan ImageNet</strong>.</p>
      <div style="display:grid; grid-template-columns:110px 1fr 1fr; grid-template-rows:34px 1fr 1fr; gap:10px; flex:1; min-height:0; align-items:stretch;">
        <div></div>
        <div style="background:#E6F4EA; border:1px solid #A8DAB5; border-radius:9px; display:grid; place-items:center; font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">Mirip ImageNet (Foto Kamera Nyata)</div>
        <div style="background:#FCE8E6; border:1px solid #F6AEA9; border-radius:9px; display:grid; place-items:center; font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F;">Berbeda dari ImageNet (Rontgen, Satelit, Mikroskop)</div>

        <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:9px; display:grid; place-items:center; text-align:center; font-family:var(--font-title); font-size:12px; font-weight:700; color:#1A73E8; padding:6px;">Data Kecil<br/><span style="font-weight:500; font-size:10.5px;">(&lt; 1.000 foto)</span></div>
        <div class="card tint-green" style="padding:12px 15px; border:2.5px solid #34A853; gap:6px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill green" style="font-size:10px;">&#9733; POSISI PROYEK FROZEN ({n_tot} FOTO)</span>
          </div>
          <div class="card-title" style="font-size:15px;">Feature Extraction &rarr; Fine-Tuning Tipis</div>
          <div style="font-size:12px; color:#3C4043;">Bekukan seluruh base, latih head baru dulu; lalu buka sedikit layer atas dengan LR kecil (<code>~1e-5</code>).</div>
        </div>
        <div class="card tint-yellow" style="padding:12px 15px; gap:6px; justify-content:space-between;">
          <span class="pill yellow" style="font-size:10px;">HATI-HATI OVERFITTING</span>
          <div class="card-title" style="font-size:15px;">Pakai Layer Awal Saja + Augmentasi Kuat</div>
          <div style="font-size:12px; color:#3C4043;">Fitur ujung ImageNet kurang cocok, tetapi fitur tepi/tekstur di layer awal masih berguna. Jangan buka terlalu banyak layer.</div>
        </div>

        <div style="background:#F1F3F4; border:1px solid #DADCE0; border-radius:9px; display:grid; place-items:center; text-align:center; font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124; padding:6px;">Data Besar<br/><span style="font-weight:500; font-size:10.5px;">(&gt; 10.000 foto)</span></div>
        <div class="card surface" style="padding:12px 15px; gap:6px; justify-content:space-between;">
          <span class="pill blue" style="font-size:10px;">PALING IDEAL</span>
          <div class="card-title" style="font-size:15px;">Fine-Tuning Lebih Dalam</div>
          <div style="font-size:12px; color:#3C4043;">Data cukup banyak untuk menyesuaikan sebagian besar layer tanpa cepat <em>overfit</em>, sambil tetap mulai lebih cepat daripada bobot acak.</div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:6px; justify-content:space-between;">
          <span class="pill red" style="font-size:10px;">DOMAIN KHUSUS</span>
          <div class="card-title" style="font-size:15px;">Fine-Tuning Penuh / Latih dari Nol</div>
          <div style="font-size:12px; color:#3C4043;">Karena data besar dan bentuk citra sangat berbeda, model bisa dilatih menyeluruh (bobot pretrained tetap membantu konvergensi awal).</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S31 · SIM #8 BALAPAN TRAINING NYATA (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-race-slide" data-title="3.8 Simulator #8 — Balapan Training Nyata Frozen v1" data-notes="Alokasi waktu: 2.5 menit. Simulator #8: jalankan balapan kurva validasi nyata (split sementara {sp['train']} train / {sp['val']} val, test set dikunci P08): CNN Klasik P03 ({scr['final_val_acc']}%) vs Feature Extraction ({fe['final_val_acc']}%) vs Fine-Tuning ({ft['final_val_acc']}%).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.8 &middot; SIMULATOR #8 INTERAKTIF (EKSPERIMEN NYATA)</div>
      <h2>Balapan Kurva Nyata: <span class="hl-red">From Scratch</span> vs <span class="hl-green">Transfer Learning</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card tint-red sync-card" id="sc-rc-scr" onclick="setRaceMode('scratch')" style="padding:9.5px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <strong style="font-size:12.2px; color:#C5221F;">1. CNN Klasik P03 (Dari Nol)</strong>
              <span class="pill red" style="font-size:10px; padding:1.5px 7px;">Val {scr['final_val_acc']}%</span>
            </div>
            <div style="font-size:11px; color:#3C4043;"><code>{scr['trainable_params']:,}</code> param acak &middot; 12 epoch ({scr['train_time_sec']} dtk) &rarr; kurva validasi datar!</div>
          </div>
          <div class="card tint-blue sync-card" id="sc-rc-fe" onclick="setRaceMode('fe')" style="padding:9.5px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <strong style="font-size:12.2px; color:#1A73E8;">2. Tahap 1: Feature Extraction</strong>
              <span class="pill blue" style="font-size:10px; padding:1.5px 7px;">Val {fe['final_val_acc']}%</span>
            </div>
            <div style="font-size:11px; color:#3C4043;">Base beku + Head <code>{fe['trainable_params']:,}</code> param &middot; 10 epoch ({fe['train_time_sec']} dtk) &rarr; langsung melejit!</div>
          </div>
          <div class="card tint-green sync-card" id="sc-rc-ft" onclick="setRaceMode('all')" style="padding:9.5px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <strong style="font-size:12.2px; color:#137333;">3. Tahap 2: Fine-Tuning (30 Layer)</strong>
              <span class="pill green" style="font-size:10px; padding:1.5px 7px;">Val {ft['final_val_acc']}%</span>
            </div>
            <div style="font-size:11px; color:#3C4043;">Buka 30 layer atas, <code>LR=2e-5</code> &middot; 6 epoch ({ft['train_time_sec']} dtk) &rarr; akurasi naik lagi!</div>
          </div>
          <div class="callout" style="font-size:11.2px; padding:7px 10px;">
            <strong>Split Sementara P04:</strong> <code>{sp['train']}</code> Train / <code>{sp['val']}</code> Val (group per <code>sesi_foto</code>). <strong>{sp['locked_test_p08']} Test</strong> dikunci untuk P08.
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui green" id="rc-play-btn" onclick="toggleRacePlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play Balapan</button>
              <button type="button" class="btn-ui outline" onclick="stepRace()" style="padding:5px 10px; font-size:11.5px;">&#9197; +1 Epoch</button>
              <button type="button" class="btn-ui outline" onclick="resetRace()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="rc-ep-pill" class="pill green" style="font-size:10px; padding:3px 9px;">Epoch 16 / 16</span>
          </div>
          <div style="flex:1; min-height:0; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:7px;">
            <canvas id="race-canvas" width="560" height="350" style="width:100%; height:100%; object-fit:contain;"></canvas>
          </div>
          <div style="display:flex; justify-content:center; gap:18px; font-size:11px; font-weight:700;">
            <span style="color:#EA4335;">&#9644; CNN Dari Nol (Val {scr['final_val_acc']}%)</span>
            <span style="color:#1A73E8;">&#9644; Tahap 1 Base Beku (Val {fe['final_val_acc']}%)</span>
            <span style="color:#137333;">&#9644; Tahap 2 Fine-Tuning (Val {ft['final_val_acc']}%)</span>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S32 · DIVIDER BAB 4 (0.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-yellow",
            kicker="BAB 4 &middot; JEBAKAN PRAKTIK &amp; KEPUTUSAN PROYEK",
            title="Dua Jebakan Kritis &amp; Simulasi End-to-End",
            description="Mengapa lupa preprocess_input [-1,+1] atau lupa training=False bisa menjatuhkan akurasi seketika, plus ringkasan alasan proyek &amp; simulasi penuh Transfer Learning.",
            footer_label=footer,
            data_title="Bab 4 — Jebakan Praktik &amp; Keputusan Proyek",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 4 (9.5 menit): dua jebakan praktis paling sering dialami pemula, lalu template keputusan proyek dan Ultimate Simulator.",
        )
    )

    # =========================================================================
    # S33 · SIM #9 LAB PREPROCESS_INPUT (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-prep-slide" data-title="4.1 Simulator #9 — Jebakan #1: preprocess_input [-1, +1]" data-notes="Alokasi waktu: 2.5 menit. Simulator #9: uji nyata model terlatih kita pada 3 skala input: [-1,+1] benar ({prep['m11']['val_acc']}%), [0,+1] salah ({prep['01']['val_acc']}%), dan [0,255] mentah ({prep['255']['val_acc']}%).">
      <div class="kicker">BAB 4 &middot; TAHAP 4.1 &middot; SIMULATOR #9 INTERAKTIF</div>
      <h2>Jebakan #1: Wajib <span class="hl-red"><code>preprocess_input</code></span> (<code>[-1, +1]</code>)</h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card tint-green sync-card" id="sc-pr-m11" onclick="setPrepMode('m11')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="display:flex; justify-content:space-between;">
              <strong style="font-size:12.2px; color:#137333;">&#10003; Benar: <code>[-1, +1]</code></strong>
              <span class="pill green" style="font-size:10px; padding:1px 7px;">Val {prep['m11']['val_acc']}%</span>
            </div>
            <div style="font-size:11.2px; color:#3C4043;">Rumus MobileNetV2: <code>(x / 127.5) - 1.0</code>. Sama persis dengan saat dilatih di ImageNet!</div>
          </div>
          <div class="card tint-yellow sync-card" id="sc-pr-01" onclick="setPrepMode('01')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="display:flex; justify-content:space-between;">
              <strong style="font-size:12.2px; color:#B06000;">&#9888; Salah: <code>[0, +1]</code> (x / 255)</strong>
              <span class="pill yellow" style="font-size:10px; padding:1px 7px;">Val {prep['01']['val_acc']}%</span>
            </div>
            <div style="font-size:11.2px; color:#3C4043;">Tidak ada angka negatif! Distribusi piksel bergeser &rarr; akurasi validasi langsung turun.</div>
          </div>
          <div class="card tint-red sync-card" id="sc-pr-255" onclick="setPrepMode('255')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="display:flex; justify-content:space-between;">
              <strong style="font-size:12.2px; color:#C5221F;">&#10005; Fatal: Mentah <code>[0, 255]</code></strong>
              <span class="pill red" style="font-size:10px; padding:1px 7px;">Val {prep['255']['val_acc']}%</span>
            </div>
            <div style="font-size:11.2px; color:#3C4043;">Angka ratusan kali lebih besar menjenuhkan filter &rarr; akurasi hancur jadi setara tebakan acak!</div>
          </div>
          <pre class="code" style="font-size:10.5px; padding:8px 11px; margin:0;">from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
x = preprocess_input(inputs)  # Wajib [-1, +1]!</pre>
        </div>
        <div class="card surface" style="padding:13px 16px; gap:10px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Uji Nyata Foto Elsa pada Model Terlatih</span>
            <span id="pr-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Skala: [-1, +1]</span>
          </div>
          <div class="kpi-strip" style="grid-template-columns:repeat(4,1fr);">
            <div class="kpi-mini"><div class="k-num" id="pr-k-min" style="font-size:15px;">{prep['m11']['elsa']['min']}</div><div class="k-lbl">Piksel Min</div></div>
            <div class="kpi-mini"><div class="k-num" id="pr-k-mean" style="font-size:15px;">{prep['m11']['elsa']['mean']}</div><div class="k-lbl">Rata-rata</div></div>
            <div class="kpi-mini"><div class="k-num" id="pr-k-max" style="font-size:15px;">{prep['m11']['elsa']['max']}</div><div class="k-lbl">Piksel Max</div></div>
            <div class="kpi-mini"><div class="k-num" id="pr-k-acc" style="font-size:15px; color:#137333;">{prep['m11']['val_acc']}%</div><div class="k-lbl">Val Acc Nyata</div></div>
          </div>
          <div style="display:grid; grid-template-columns:120px 1fr; gap:14px; align-items:center; flex:1; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:11px 13px;">
            <div style="text-align:center;">
              <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:96px; height:96px; object-fit:cover; border-radius:10px; border:2px solid #34A853;" id="pr-img"/>
              <div id="pr-pred-lbl" style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#137333; margin-top:4px;">Tebak: elsa</div>
            </div>
            <div id="pr-bars" style="display:flex; flex-direction:column; gap:7px;"></div>
          </div>
          <div id="pr-callout" class="callout green" style="font-size:11.8px; padding:8px 11px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S34 · JEBAKAN #2: BATCHNORM & training=False (2.0m)
    # =========================================================================
    feat_diff = bn.get("feature_rel_diff_bs4_pct", 132.8)
    slides.append(f"""
    <section class="slide" data-title="4.2 Jebakan #2 — BatchNorm &amp; training=False" data-notes="Alokasi waktu: 2.0 menit. Jelaskan Jebakan #2: MobileNetV2 punya {pre['base_bn_layers']} layer BatchNormalization. Saat fine-tuning (base.trainable=True), jika lupa memanggil base_model(x, training=False), statistik ImageNet tertimpa batch kecil (distorsi fitur nyata {feat_diff}%!).">
      <div class="kicker">BAB 4 &middot; TAHAP 4.2 &middot; JEBAKAN KRITIS #2</div>
      <h2>Jebakan #2: Mengapa Wajib <code>base_model(x, <span class="hl-red">training=False</span>)</code>?</h2>
      <p class="subtitle">Di dalam badan MobileNetV2 terdapat <strong>{pre['base_bn_layers']} layer BatchNormalization</strong> yang menyimpan statistik rata-rata &amp; ragam dari jutaan foto ImageNet.</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-red" style="padding:14px 17px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">&#10005; JIKA LUPA (training=True saat Fine-Tuning)</span>
          <div class="card-title" style="font-size:15px;">Statistik ImageNet Tertimpa Batch Kecil!</div>
          <div class="card-body" style="font-size:12.4px;">
            <ul>
              <li>Begitu <code>base.trainable = True</code> di Tahap 2, BatchNorm menghitung ulang rata-rata &amp; variasi hanya dari <code>batch</code> kecil (mis. 4–16 foto Frozen).</li>
              <li><strong>Bukti Eksperimen Nyata pada Frozen v1:</strong> Peta fitur <code>out_relu</code> langsung melenceng <strong>{feat_diff}%</strong>, dan Val Acc pada batch kecil turun <code>{bn['val_acc_training_false']}% &rarr; {bn['val_acc_training_true_bs4']}%</code> (drift probabilitas <code>{bn['mean_prob_drift_bs4_pp']} pp</code>)!</li>
            </ul>
          </div>
          <pre class="code" style="font-size:10.8px; padding:8px 11px; margin:0;"># SALAH saat fine-tuning:
x = base_model(x)  # default ikut mode training=True!</pre>
        </div>
        <div class="card tint-green" style="padding:14px 17px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">&#10003; CARA BENAR (Resep Resmi TensorFlow/Keras)</span>
          <div class="card-title" style="font-size:15px;">Kunci Mode Inferensi pada Base</div>
          <div class="card-body" style="font-size:12.4px;">
            <ul>
              <li>Memanggil <code>base_model(x, training=False)</code> memaksa seluruh {pre['base_bn_layers']} BatchNorm tetap memakai <strong>statistik stabil ImageNet</strong>.</li>
              <li>Layer <code>Conv2D</code> yang dibuka di Tahap 2 tetap bisa diperbarui gradiennya, tetapi angkanya tidak meloncat-loncat!</li>
              <li><strong>Aturan Emas:</strong> Selalu pasang <code>training=False</code> sejak Tahap 1 maupun Tahap 2!</li>
            </ul>
          </div>
          <pre class="code" style="font-size:10.8px; padding:8px 11px; margin:0;"># BENAR (Tahap 1 &amp; Tahap 2 Fine-Tuning):
x = base_model(x, training=False)
x = layers.GlobalAveragePooling2D()(x)</pre>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S35 · KEPUTUSAN PROYEK: CNN DARI NOL VS PRETRAINED CNN (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="4.3 Keputusan Proyek — CNN dari Nol vs Pretrained CNN" data-notes="Alokasi waktu: 2.0 menit. Rangkum perbandingan nyata CNN dari nol vs Transfer Learning untuk proyek Frozen, dan berikan template paragraf (slot kosong) untuk kandidat Bab Metode peserta — peserta tetap menulis sendiri kalimat ilmiahnya di Hands-On L6.">
      <div class="kicker">BAB 4 &middot; TAHAP 4.3 &middot; OUTPUT KANDIDAT BAB METODE</div>
      <h2>Keputusan Proyek: <span class="hl-green">Alasan Memakai Transfer Learning</span></h2>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="card surface" style="padding:13px 16px; gap:10px; justify-content:space-between;">
          <div style="font-family:var(--font-title); font-size:13.2px; font-weight:700; color:#202124;">Tabel Bukti Eksperimen Nyata Frozen v1 (Split Sementara Train/Val)</div>
          <table class="io-table" style="font-size:11.6px;">
            <thead>
              <tr><th style="padding:8px 10px;">Pendekatan</th><th style="padding:8px 10px;">Param Dilatih</th><th style="padding:8px 10px;">Val Acc</th><th style="padding:8px 10px;">Waktu</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>CNN Klasik P03</strong> (Dari Nol)</td><td><code>{scr['trainable_params']:,}</code></td><td style="color:#C5221F; font-weight:700;">{scr['final_val_acc']}%</td><td>{scr['train_time_sec']} dtk</td></tr>
              <tr><td><strong>Pretrained CNN</strong> (Tahap 1 Beku)</td><td><code>{fe['trainable_params']:,}</code></td><td style="color:#1A73E8; font-weight:700;">{fe['final_val_acc']}%</td><td>{fe['train_time_sec']} dtk</td></tr>
              <tr style="background:#E6F4EA;"><td><strong>Pretrained CNN &#9733;</strong> (+ Fine-Tune)</td><td><code>{ft['trainable_params']:,}</code></td><td style="color:#137333; font-weight:700;">{ft['final_val_acc']}%</td><td>+{ft['train_time_sec']} dtk</td></tr>
            </tbody>
          </table>
          <div class="callout yellow" style="font-size:11.4px; padding:7px 11px;">
            <strong>Kejujuran Metodologi:</strong> Angka di atas memakai split sementara (<code>{sp['train']}</code> train / <code>{sp['val']}</code> val polos). Evaluasi resmi polos vs ramai memakai split final P05 dan <strong>1&times; uji test set di P08</strong>.
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">KERANGKA PARAGRAF BAB METODE</span>
          <div class="card-title" style="font-size:14.2px;">Lengkapi Sendiri di Hands-On L6</div>
          <div class="mini-box" style="font-size:11.6px; line-height:1.52; background:#FFF; border-color:#A8DAB5; flex:1;">
            &ldquo;Karena dataset proyek berisi <code>[jumlah foto]</code> foto (tergolong kecil), melatih CNN dari nol hanya mencapai akurasi validasi <code>[X%]</code>. Oleh karena itu, penelitian ini menggunakan <strong>Transfer Learning</strong> berbasis Pretrained CNN (MobileNetV2 berbobot ImageNet, <code>{pre['base_size_mb']} MB</code>) dengan strategi 2 tahap: <code>[Tahap 1 ...]</code> lalu <code>[Tahap 2 ...]</code>, dengan <code>preprocess_input [-1, +1]</code> dan <code>training=False</code>.&rdquo;
          </div>
          <div style="font-size:11px; color:#137333; font-weight:600;">&#10003; Tersimpan otomatis jadi <code>results/p04_scratch_vs_transfer.csv</code></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S36 · ULTIMATE SLIDE: SIMULASI FULL TRANSFER LEARNING END-TO-END (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-ult-slide" data-title="4.4 Ultimate — Simulasi Full Transfer Learning End-to-End" data-notes="Alokasi waktu: 2.5 menit. Ultimate Slide bergaya Slide 33 P02: lacak 1 foto Frozen melewati seluruh pipa Transfer Learning (Foto -> preprocess_input -> Pretrained CNN beku -> GAP -> Dropout -> Dense Softmax) dan klik Full 16 Epoch untuk melihat 5 karakter belajar dari Epoch 0 (acak) sampai Epoch 16 ({ft['final_val_acc']}%).">
      <div class="kicker">BAB 4 &middot; ULTIMATE SIMULATOR &middot; END-TO-END TRANSFER LEARNING</div>
      <h2>Simulasi Full Transfer Learning: <span class="hl-green">Epoch 0 &rarr; Epoch 16</span></h2>
      <div style="display:flex; flex-direction:column; gap:9px; flex:1; min-height:0;">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; background:#F8F9FA; border:1px solid #DADCE0; border-radius:11px; padding:7px 12px;">
          <div style="display:flex; gap:6px; align-items:center;">
            <button type="button" class="btn-ui green" id="ult-play-btn" onclick="toggleUltPlay()" style="padding:5px 12px; font-size:11.5px;">&#9654; Play Full 16 Epoch</button>
            <button type="button" class="btn-ui outline" onclick="stepUltStage()" style="padding:5px 10px; font-size:11.5px;">&#9197; +1 Tahap</button>
            <button type="button" class="btn-ui outline" onclick="resetUltSim()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
          </div>
          <div style="display:flex; align-items:center; gap:8px; min-width:255px;">
            <span style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#202124;">Epoch:</span>
            <input type="range" id="ult-ep-slider" min="0" max="16" step="1" value="16" oninput="setUltEpoch(parseInt(this.value,10))" style="flex:1; accent-color:#137333; cursor:pointer;"/>
            <span id="ult-ep-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Ep 16 &middot; Val {ft['final_val_acc']}%</span>
          </div>
        </div>

        <div id="ult-pipe" style="display:grid; grid-template-columns:repeat(6, minmax(0,1fr)); gap:7px;">
          <div class="pipe-node" id="up-0"><div class="pn-ttl">1. Foto RGB</div><div class="pn-shp">224&times;224&times;3</div><div class="pn-sub">0 .. 255</div></div>
          <div class="pipe-node" id="up-1"><div class="pn-ttl">2. Preprocess</div><div class="pn-shp">[-1, +1]</div><div class="pn-sub">Wajib MNV2</div></div>
          <div class="pipe-node" id="up-2"><div class="pn-ttl">3. Base CNN &#128274;</div><div class="pn-shp">7&times;7&times;1280</div><div class="pn-sub">training=False</div></div>
          <div class="pipe-node" id="up-3"><div class="pn-ttl">4. GAP</div><div class="pn-shp">1.280 fitur</div><div class="pn-sub">0 param</div></div>
          <div class="pipe-node" id="up-4"><div class="pn-ttl">5. Dropout</div><div class="pn-shp">rate 0.25</div><div class="pn-sub">Train only</div></div>
          <div class="pipe-node" id="up-5"><div class="pn-ttl">6. Dense(5)</div><div class="pn-shp">Softmax</div><div class="pn-sub">6.405 param</div></div>
        </div>

        <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:13px; flex:1; min-height:0;">
          <div class="card surface" style="padding:11px 13px; gap:8px; justify-content:space-between;">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124;">Prediksi Live 5 Karakter Frozen</span>
              <span id="ult-stage-badge" class="pill blue" style="font-size:9.8px; padding:2px 8px;">Tahap 2: Fine-Tuning</span>
            </div>
            {_ds_chips("ult", "setUltChar", "elsa")}
            <div id="ult-prob-bars" style="display:flex; flex-direction:column; gap:6px; flex:1; justify-content:center;"></div>
            <div id="ult-score-strip" style="font-family:var(--font-code); font-size:10.5px; background:#FFF; border:1px solid #DADCE0; border-radius:8px; padding:5px 9px; text-align:center;"></div>
          </div>
          <div class="card surface" style="padding:11px 13px; gap:6px; justify-content:space-between;">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124;">Kurva Val Acc &amp; Val Loss (Nyata)</span>
              <span id="ult-loss-txt" style="font-family:var(--font-code); font-size:10.5px; font-weight:700; color:#1A73E8;">Loss: --</span>
            </div>
            <div style="flex:1; min-height:0; background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:5px;">
              <canvas id="ult-canvas" width="460" height="245" style="width:100%; height:100%; object-fit:contain;"></canvas>
            </div>
            <div style="font-size:10.8px; color:#5F6368; text-align:center;">
              Ep 0: acak &rarr; Ep 1–10: <strong>Feature Extraction</strong> (Base &#128274;) &rarr; Ep 11–16: <strong>Fine-Tuning</strong> (<code>LR=2e-5</code>)
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    return slides
