"""Slides 01–36 for P04: Pembuka + Bab 1 (CNN) + Bab 2 (Pretrained CNN) + Bab 3 (Transfer Learning) + Bab 4 (Jebakan & Keputusan)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import make_agenda_goals_slide, make_divider_slide, make_qa_slide  # noqa: E402


def _ds_chips(prefix: str, fn_name: str, default_cls: str = "elsa") -> str:
    items = [
        ("anna", "Anna"),
        ("elsa", "Elsa"),
        ("christoph", "Christoph"),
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

    # Live dynamic real Elsa 3x3 Patch numbers for bottom-up Bab 1 slides (S07–S08)
    g28 = e1.get("elsa_28_gray") or e1["elsa_16_gray"]
    rgb28 = e1.get("elsa_28_rgb")
    pr0, pc0 = (10, 13) if len(g28) >= 28 else (6, 8)
    _sob_v = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
    _p_rows = [[g28[pr0 + r][pc0 + c] for c in range(3)] for r in range(3)]
    _p_sums = [sum(_p_rows[r][c] * _sob_v[r][c] for c in range(3)) for r in range(3)]
    _p_tot = sum(_p_sums)
    _p_relu = max(0.0, _p_tot)
    _w_rows = [[g28[2 + r][2 + c] for c in range(3)] for r in range(3)]
    _w_tot = sum(_w_rows[r][c] * _sob_v[r][c] for r in range(3) for c in range(3))
    _w_relu = max(0.0, _w_tot)

    def _patch_tiles(rows_vals, base_r: int, base_c: int, size_px: int = 34) -> str:
        tiles = []
        for r in range(3):
            for c in range(3):
                v = rows_vals[r][c]
                if rgb28 is not None:
                    px = rgb28[base_r + r][base_c + c]
                    bg = f"rgb({px[0]},{px[1]},{px[2]})"
                else:
                    gv = int(round(v * 235 + 20))
                    bg = f"rgb({gv},{gv},{gv})"
                fg = "#FFFFFF" if v < 0.50 else "#202124"
                sh = "text-shadow:0 1px 2px rgba(0,0,0,0.65);" if fg == "#FFFFFF" else ""
                tiles.append(
                    f'<div style="height:{size_px}px; border-radius:6px; border:1px solid #C6DAFC; '
                    f'background:{bg}; color:{fg}; {sh} font-family:var(--font-code); font-size:10.5px; '
                    f'font-weight:700; display:grid; place-items:center;">{v:.2f}</div>'
                )
        return "".join(tiles)

    def _kernel_tiles(size_px: int = 34) -> str:
        tiles = []
        for r in range(3):
            for c in range(3):
                v = _sob_v[r][c]
                bg = "#E6F4EA" if v > 0 else ("#FCE8E6" if v < 0 else "#F8F9FA")
                fg = "#137333" if v > 0 else ("#C5221F" if v < 0 else "#5F6368")
                lbl = f"+{v}" if v > 0 else str(v)
                tiles.append(
                    f'<div style="height:{size_px}px; border-radius:6px; border:1px solid #DADCE0; '
                    f'background:{bg}; color:{fg}; font-family:var(--font-code); font-size:11.5px; '
                    f'font-weight:700; display:grid; place-items:center;">{lbl}</div>'
                )
        return "".join(tiles)

    # =========================================================================
    # S01 · COVER (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Cover P04 — Arsitektur CNN dan Transfer Learning" data-notes="Alokasi waktu: 1.0 menit. Sambut peserta di P04: Arsitektur CNN dan Transfer Learning. Sorot angka eksperimen nyata Frozen v1: CNN dari nol mentok {scr['final_val_acc']}%, sedangkan Pretrained CNN langsung melompat ke {fe['final_val_acc']}% lalu {ft['final_val_acc']}% pada validasi sementara.">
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
          <h1 style="font-size:clamp(30px,3.2vw,39px); line-height:1.14; letter-spacing:-0.6px; margin:0; color:#202124;">
            <span style="background:linear-gradient(90deg,#1A73E8 0%,#34A853 55%,#B06000 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">Arsitektur CNN dan</span><br/>Transfer Learning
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
                <img src="assets/P04/thumb_christoph.jpg" alt="Christoph" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-code); font-size:7.6px; padding:1px 4px; border-radius:4px;">christoph</span>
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
            notes="Alokasi waktu: 1.5 menit. Jelaskan peta perjalanan 120 menit P04 mengikuti alur P02: Teori 4 Bab (CNN bottom-up dari atom terkecil hingga Transfer Learning) + Evaluasi + Hands-On 6 Langkah + Penutup.",
            steps=[
                ("0", "blue", "Pembuka &amp; Jembatan P02–P03", "5.5m", f"Kenapa CNN dari nol belum cukup pada {sp['train']} foto latih + pemantik diskusi."),
                ("1", "blue", "Bab 1: Arsitektur CNN", "19.0m", "Patch 3&times;3 &amp; Kernel &rarr; Konvolusi &rarr; Sliding Window &amp; Feature Map &rarr; Stride/Padding, ReLU &amp; Pooling."),
                ("2", "red", "Bab 2: Pretrained CNN (ImageNet)", "9.5m", "Bobot terlatih ImageNet, Feature Map 4 kedalaman, Zero-Shot &amp; Ruang Fitur PCA."),
                ("3", "green", "Bab 3: Transfer Learning", "15.0m", "Base beku + Head baru (GAP, Dropout, Dense 5), Feature Extraction vs Fine-Tuning."),
                ("4", "yellow", "Bab 4: Penskalaan Input, BatchNorm &amp; Evaluasi", "17.0m", "preprocess_input [-1,+1], training=False, Simulasi Full + Kuis 5 Soal &amp; Kamus."),
                ("5", "green", "Hands-On 6 Langkah &amp; Penutup", "54.0m", "Praktik langsung di notebook Frozen v1 (8 # TODO) &amp; rangkuman 3 poin utama."),
            ],
            goals=[
                ("Cara Kerja CNN pada Foto", "Memahami dari bagian terkecil: Patch, Kernel, Konvolusi, Feature Map, Stride, Padding &amp; Pooling."),
                ("Memanfaatkan Pretrained CNN", "Memahami isi bobot ImageNet dan mengapa fitur awalnya bisa dipindah ke foto Frozen."),
                ("Transfer Learning yang Benar", "Membangun base beku + head baru dengan preprocess_input &amp; training=False."),
            ],
            rhythm_callout="<strong>Ritme 120 Menit:</strong> 66,0 menit teori visual + kuis/kamus &rarr; 54,0 menit praktik notebook <em>Visual-First</em> + penutup.",
        )
    )

    # =========================================================================
    # S03 · RECAP P03 -> MASALAH HARI INI (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Jembatan P02 &amp; P03 — Kenapa CNN dari Nol Masih Mentok?" data-notes="Alokasi waktu: 2.0 menit. Sambungkan langsung dari P02 (Neural Network/Dense: 752.645 dan 19,27 juta param) dan P03 (Data Preparation Pipeline Frozen v1: split 135 train / 23 val / 41 test): CNN Klasik jauh lebih hemat (101.829 param), tetapi dengan {sp['train']} foto train saja akurasi validasi masih {scr['final_val_acc']}%.">
      <div class="kicker">PEMBUKA &middot; JEMBATAN DARI P02 &amp; P03</div>
      <h2>Dari P02 &amp; P03 ke P04: Hemat Parameter Saja <span class="hl-red">Belum Cukup</span></h2>
      <p class="subtitle">Di P02 kita mempelajari layer Dense/MLP (<code>752.645</code> hingga <code>19,27 juta</code> param), dan di P03 kita menyiapkan split grup dataset Frozen v1 (<code>{sp['train']}</code> train / <code>{sp['val']}</code> val / <code>{sp['locked_test_p08']}</code> test).</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card surface">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">1. MODEL DENSE / MLP (P02)</span>
          <div class="big-num" style="color:#C5221F; font-size:30px;">{e2['p03_mlp_params']/1e6:.2f} Juta</div>
          <div class="card-title" style="font-size:15px;">Terlalu Boros &amp; Buta Posisi</div>
          <div class="card-body" style="font-size:12.8px;">
            <ul>
              <li><em>Flatten</em> memutus hubungan piksel bertetangga.</li>
              <li>Model 1-layer P02 (<code>Dense(5)</code>) = <code>{e2['p02_1layer_params']:,}</code> param; MLP 1-hidden (<code>Dense(128)</code>) di P02 tembus <code>{e2['p03_mlp_params']:,}</code> param.</li>
            </ul>
          </div>
        </div>
        <div class="card surface">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">2. CNN KLASIK (DARI NOL)</span>
          <div class="big-num" style="color:#B06000; font-size:30px;">{e2['cnn_klasik_total_params']:,}</div>
          <div class="card-title" style="font-size:15px;">Hemat Parameter, Tetapi Belum Terlatih</div>
          <div class="card-body" style="font-size:12.8px;">
            <ul>
              <li>Hampir <strong>{e2.get('mlp_vs_cnn_ratio', round(e2['p03_mlp_params'] / e2['cnn_klasik_total_params']))}&times; lebih hemat</strong> dari MLP <code>Dense(128)</code> P02 karena memakai filter bersama.</li>
              <li>Tetapi saat dilatih dari bobot acak pada <code>{sp['train']} foto</code> Frozen (split P03), Val Acc hanya <strong style="color:#C5221F;">{scr['final_val_acc']}%</strong>!</li>
            </ul>
          </div>
        </div>
        <div class="card tint-green">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">3. PERTANYAAN HARI INI (P04)</span>
          <div class="big-num" style="color:#137333; font-size:30px;">&gt; 1 Juta Foto</div>
          <div class="card-title" style="font-size:15px;">Pakai Model yang Sudah Terlatih</div>
          <div class="card-body" style="font-size:12.8px;">
            <ul>
              <li>Bagaimana cara CNN memproses foto Elsa dari piksel menjadi fitur?</li>
              <li>Bisakah kita memakai <strong>Pretrained CNN yang sudah terlatih</strong> di jutaan foto, lalu cukup melatih ulang bagian akhirnya untuk 5 karakter Frozen?</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="callout" style="margin-top:12px;">
        <strong>Catatan Metodologi P04:</strong> Seluruh eksperimen hari ini memakai split grup per sesi foto selaras P03 (<strong>Train {sp['train']} &amp; Val {sp['val']}</strong>). <strong>{sp['locked_test_p08']} foto Test tetap dikunci rapat</strong> dan tidak disentuh sampai evaluasi resmi P08.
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
            question_html=f"Kita baru punya <code>{n_tot} foto</code> (<code>{sp['train']}</code> untuk latih) dengan latar polos &amp; ramai. Dari mana CNN bisa mendapat kemampuan mendeteksi tepi, tekstur, dan bentuk sebelum belajar karakter Frozen?",
            choices=[
                "A. Memperbesar ukuran foto jadi 4K agar jumlah piksel lebih banyak",
                "B. Meminjam bobot CNN yang sudah dilatih di jutaan foto umum (ImageNet)",
                "C. Mengulang training CNN dari nol selama 500 epoch tanpa ubah apa pun",
            ],
            correct_choice="B",
            answer_html=f"<strong>Jawaban: B.</strong> Meminjam bobot CNN yang sudah terlatih di jutaan foto (<em>Pretrained CNN</em> / <em>Transfer Learning</em>). Opsi A malah meledakkan beban komputasi tanpa menambah variasi foto, sedangkan opsi C hanya membuat model menghafal (<em>overfitting</em>) pada {sp['train']} foto latih.",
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
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;"><strong>1. Fitur Visual Umum:</strong> Tepi, warna, lengkungan, &amp; tekstur sudah dipelajari dari jutaan foto ImageNet.</div>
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
            title="Arsitektur &amp; Cara Kerja CNN",
            description="Belajar CNN bertahap dari bagian terkecil (persis alur P02): Apa itu CNN &rarr; Patch 3&times;3 &amp; Kernel &rarr; Konvolusi 1 Titik &rarr; Feature Map &rarr; Stride, Padding, ReLU, Pooling &rarr; CNN Utuh.",
            footer_label=footer,
            data_title="Bab 1 — Arsitektur &amp; Cara Kerja CNN",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 1 (19.0 menit): kita bangun pemahaman CNN persis seperti P02 — dimulai dari unit terkecilnya sebelum merakit CNN utuh.",
        )
    )

    # =========================================================================
    # S06 · 1.1 APA ITU CNN & KENAPA BUKAN DENSE? (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.1 Apa Itu CNN &amp; Kenapa Bukan Dense?" data-notes="Alokasi waktu: 1.5 menit. Definisikan secara eksplisit apa itu CNN (Convolutional Neural Network): arsitektur Neural Network khusus gambar yang menjaga bentuk 2D dan menggeser jendela kecil 3x3, sebagai solusi atas dua masalah Dense/Flatten P02.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.1 &middot; DEFINISI CNN &amp; DENSE VS CONVOLUTION</div>
      <h2>Apa Itu <span class="hl-blue">CNN</span>? Mengapa Foto Butuh <span class="hl-red">Conv2D</span>, Bukan Dense</h2>
      <p class="subtitle"><strong>CNN (<em>Convolutional Neural Network</em>)</strong> adalah jenis Neural Network khusus data gambar yang membaca pola secara <strong>2D bertetangga</strong> memakai jendela kecil (bukan meluruskan foto ke 1D seperti <code>Dense</code>).</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-red" style="gap:8px; padding:13px 16px;">
          <div class="card-top-bar bar-red"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill red" style="font-size:10px; padding:2px 9px;">MASALAH 1 &amp; 2 PADA DENSE</span>
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#C5221F;">Flatten 1D + Bobot Meledak</span>
          </div>
          <div style="background:#FFF; border:1px solid #FAD2CF; border-radius:10px; padding:7px 9px; display:flex; flex-direction:column; gap:5px;">
            <img src="assets/P04/00_dense_flatten_elsa.png" alt="Ilustrasi Flatten 1D pada Foto Elsa" style="width:100%; height:132px; object-fit:contain; display:block;"/>
            <div style="font-size:11px; color:#3C4043; line-height:1.35; text-align:center;">
              Saat di-<em>Flatten</em> menjadi 1 baris lurus, piksel atas &amp; bawah Elsa terpisah jauh (<code>672</code> indeks) — hubungan lokal hilang!
            </div>
          </div>
          <div class="mini-box" style="border-color:#F6AEA9; padding:7px 11px;">
            <div style="font-size:10.8px; color:#5F6368;">1 Layer <code>Dense(32)</code> pada foto <code>224&times;224&times;3</code>:</div>
            <div style="font-family:var(--font-title); font-size:21px; font-weight:700; color:#C5221F; margin-top:1px;">{e2['single_dense32_params']:,} parameter</div>
            <div style="font-size:10.6px; color:#5F6368;"><code>150.528 &times; 32 + 32</code> &mdash; baru 1 layer sudah hampir 5 juta bobot!</div>
          </div>
          <div class="mini-box" style="border-color:#F6AEA9; background:#FFF; padding:7px 11px;">
            <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#C5221F; margin-bottom:4px;">Efek Geser Posisi (Tidak Tahan Geseran):</div>
            <div style="display:grid; grid-template-columns:1fr auto 1fr; gap:8px; align-items:center; font-size:10.8px; color:#3C4043;">
              <div style="background:#FCE8E6; border-radius:7px; padding:4px 7px; text-align:center;"><strong>Elsa di Tengah</strong><br/><code>x&#8324;&#8322;&#8320;..x&#8324;&#8328;&#8320;</code> aktif</div>
              <span style="font-weight:800; color:#C5221F;">&ne;</span>
              <div style="background:#FCE8E6; border-radius:7px; padding:4px 7px; text-align:center;"><strong>Geser 2 Piksel</strong><br/>Indeks berubah total!</div>
            </div>
          </div>
          <div class="callout red" style="font-size:11.5px; padding:7px 11px;">Dengan <code>{sp['train']}</code> foto latih, jutaan bobot spesifik-posisi ini mustahil belajar pola umum.</div>
        </div>
        <div class="card tint-blue" style="gap:8px; padding:13px 16px;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue" style="font-size:10px; padding:2px 9px;">SOLUSI CNN</span>
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#1A73E8;">Conv2D Jendela 3&times;3 (2D Utuh)</span>
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:10px; padding:7px 9px; display:flex; flex-direction:column; gap:5px;">
            <img src="assets/P04/00_conv2d_scan_elsa.png" alt="Ilustrasi Konvolusi 2D pada Foto Elsa" style="width:100%; height:132px; object-fit:contain; display:block;"/>
            <div style="font-size:11px; color:#3C4043; line-height:1.35; text-align:center;">
              <strong>Kernel 3&times;3</strong> yang sama menggeser langsung di gambar 2D utuh — tepi gaun &amp; tetangga piksel terjaga menjadi Feature Map!
            </div>
          </div>
          <div class="mini-box" style="border-color:#C6DAFC; padding:7px 11px;">
            <div style="font-size:10.8px; color:#5F6368;">1 Layer <code>Conv2D(32, kernel=3&times;3)</code> pada foto <code>224&times;224&times;3</code>:</div>
            <div style="font-family:var(--font-title); font-size:21px; font-weight:700; color:#1A73E8; margin-top:1px;">{e2['single_conv32_params']:,} parameter</div>
            <div style="font-size:10.6px; color:#137333; font-weight:600;"><code>(3&times;3&times;3 + 1) &times; 32</code> &rarr; <strong>{e2['param_sharing_ratio']:,.0f}&times; lebih hemat</strong> dari Dense(32)!</div>
          </div>
          <div class="mini-box" style="border-color:#C6DAFC; background:#FFF; padding:7px 11px;">
            <div style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#1A73E8; margin-bottom:4px;">Bedah 1 Channel (Sim #1) vs 3 Channel RGB:</div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; font-size:10.8px; color:#3C4043;">
              <div style="background:#E8F0FE; border-radius:7px; padding:4px 7px;"><strong>Grayscale (1 ch):</strong><br/><code>3&times;3&times;1 = 9 bobot</code></div>
              <div style="background:#E6F4EA; border-radius:7px; padding:4px 7px;"><strong>RGB (3 ch):</strong><br/><code>3&times;3&times;3 + 1 = 28 param</code></div>
            </div>
          </div>
          <div class="callout green" style="font-size:11.5px; padding:7px 11px;"><strong>Kunci:</strong> Tetangga piksel utuh (2D) dan bobotnya dipakai ulang di seluruh gambar (<em>Parameter Sharing</em>).</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S07 · 1.2 BAGIAN TERKECIL CNN: PATCH 3x3 (RECEPTIVE FIELD) & KERNEL (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.2 Bagian Terkecil CNN — Patch 3x3 &amp; Kernel" data-notes="Alokasi waktu: 1.5 menit. Gaya P02 mulai dari unit terkecil: perkenalkan dua komponen atom CNN — Patch 3x3 (Receptive Field = 9 piksel bertetangga) dan Kernel/Filter (9 angka bobot W + 1 bias b). Jelaskan persamaannya dengan Weight di P02.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.2 &middot; BAGIAN TERKECIL CNN (UNIT ATOM)</div>
      <h2>Dimulai dari Terkecil: <span class="hl-blue">Patch Piksel 3&times;3</span> &amp; <span class="hl-green">Kernel</span></h2>
      <p class="subtitle">Persis seperti di P02 saat kita membedah 1 Neuron dulu, di CNN unit terkecilnya terdiri dari <strong>1 kotak kecil piksel foto (<em>Patch</em>)</strong> dan <strong>1 kotak bobot (<em>Kernel</em>)</strong>.</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-blue" style="padding:13px 16px; gap:10px; display:flex; flex-direction:column;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue" style="font-size:10px; padding:2px 9px;">1. INPUT LOKAL (RECEPTIVE FIELD)</span>
            <span style="font-family:var(--font-code); font-size:10.5px; font-weight:700; color:#1A73E8;">9 Piksel Bertetangga</span>
          </div>
          <div class="card-title" style="font-size:15px;">Potongan Kecil 3&times;3 (<em>Patch</em>) Foto Elsa</div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:10px; padding:11px 13px; display:grid; grid-template-columns:124px 1fr; gap:13px; align-items:center;">
            <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:4px;">
              {_patch_tiles(_p_rows, pr0, pc0, 34)}
            </div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.45;">
              Alih-alih memakan semua <code>150.528</code> piksel sekaligus, 1 unit CNN cukup melihat area kecil <strong><code>3&times;3</code> piksel bertetangga</strong> di tepi gaun Elsa (<code>r={pr0}, c={pc0}</code>)! Area pandang lokal ini disebut <strong><em>Receptive Field</em></strong>.
            </div>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; font-size:11.2px;">
            <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; text-align:center; padding:8px;">
              <strong style="color:#C5221F;">1 Neuron Dense (P02)</strong><br/>Memakai <code>150.528</code> kabel input
            </div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:center; padding:8px;">
              <strong style="color:#137333;">1 Unit CNN (P04)</strong><br/>Cukup <code>9</code> kabel lokal (<code>3&times;3</code>)
            </div>
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#C6DAFC; padding:9px 12px; font-size:11.4px; line-height:1.45;">
            <strong style="color:#1A73E8;">Arti Angka &amp; Foto Warna (RGB):</strong> Nilai <code>0.00</code> berarti gelap/hitam dan <code>1.00</code> berarti terang/putih. Untuk foto berwarna 3 channel (R, G, B), 1 Patch langsung membaca <code>3&times;3&times;3 = 27</code> piksel tetangga sekaligus!
          </div>
          <div class="callout" style="font-size:11.4px; padding:8px 11px; margin-top:auto;"><strong>Inti:</strong> Karena hanya melihat kotak 3&times;3, hubungan piksel atas, bawah, kiri, dan kanan tetap utuh!</div>
        </div>
        <div class="card tint-green" style="padding:13px 16px; gap:10px; display:flex; flex-direction:column;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill green" style="font-size:10px; padding:2px 9px;">2. BOBOT LOKAL (KERNEL / FILTER)</span>
            <span style="font-family:var(--font-code); font-size:10.5px; font-weight:700; color:#137333;">9 Weight + 1 Bias</span>
          </div>
          <div class="card-title" style="font-size:15px;">Apa Itu <em>Kernel</em> / <em>Filter</em>?</div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:10px; padding:11px 13px; display:grid; grid-template-columns:124px 1fr; gap:13px; align-items:center;">
            <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:4px;">
              {_kernel_tiles(34)}
            </div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.45;">
              <strong>Kernel</strong> (sering disebut <strong>Filter</strong>) adalah matriks kecil berisi angka bobot (<code>W</code>). Di sebelah kiri ini contoh Kernel <strong>Sobel Vertikal</strong> untuk mendeteksi garis tepi tegak.
            </div>
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:10px; padding:9px 12px;">
            <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#137333; margin-bottom:6px;">Beda Angka Kernel &rarr; Beda Pola yang Dicari:</div>
            <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px; font-family:var(--font-code); font-size:10px; text-align:center;">
              <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:7px; padding:5px;">
                <strong style="color:#1A73E8;">Tepi Vertikal</strong><br/><code>-1 0 +1</code><br/><code>-2 0 +2</code><br/><code>-1 0 +1</code>
              </div>
              <div style="background:#FEF7E0; border:1px solid #FDE293; border-radius:7px; padding:5px;">
                <strong style="color:#B06000;">Tepi Horizontal</strong><br/><code>-1 -2 -1</code><br/><code>&nbsp;0 &nbsp;0 &nbsp;0</code><br/><code>+1 +2 +1</code>
              </div>
              <div style="background:#FCE8E6; border:1px solid #F6AEA9; border-radius:7px; padding:5px;">
                <strong style="color:#C5221F;">Pertajam Detail</strong><br/><code>&nbsp;0 -1 &nbsp;0</code><br/><code>-1 +5 -1</code><br/><code>&nbsp;0 -1 &nbsp;0</code>
              </div>
            </div>
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:8px 11px; font-size:11.3px; line-height:1.42;">
            <strong style="color:#137333;">Kaitan P02:</strong> Angka di dalam Kernel <strong>sama persis</strong> dengan <em>Weight</em> (<code>W</code>) pada Neural Network P02 — awalnya acak, lalu diperbaiki otomatis lewat <em>Backpropagation</em>! Total: <code>3&times;3+1 = 10</code> param (1 ch) / <code>28</code> param (RGB).
          </div>
          <div class="callout green" style="font-size:11.4px; padding:8px 11px; margin-top:auto;"><strong>Peran 1 Kernel:</strong> Menjadi pencari <strong>1 jenis pola spesifik</strong> (mis. tepi gaun, garis rambut, atau tekstur).</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S08 · 1.3 APA ITU KONVOLUSI? 1 PATCH x 1 KERNEL = 1 NEURON OUTPUT (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.3 Apa Itu Konvolusi? — 1 Patch x 1 Kernel = 1 Neuron" data-notes="Alokasi waktu: 1.5 menit. Bedah hitungan 1 operasi konvolusi persis seperti 1 Neuron di P02: 9 piksel Patch Elsa (tepi gaun r=10,c=13) dikalikan per posisi dengan 9 bobot Kernel Sobel V lalu dijumlah -> menghasilkan 1 angka Neuron Output (+2.26), lalu bandingkan dengan area dinding polos (~0.00).">
      <div class="kicker">BAB 1 &middot; TAHAP 1.3 &middot; OPERASI KONVOLUSI (1 TITIK OUTPUT)</div>
      <h2>Apa Itu <span class="hl-blue">Konvolusi</span>? Mengalikan 1 Patch &times; 1 Kernel</h2>
      <p class="subtitle"><strong>Konvolusi (<em>Convolution</em>)</strong> adalah operasi mengalikan tiap piksel di <em>Patch</em> dengan bobot di posisi yang sama pada <em>Kernel</em>, lalu menjumlahkannya menjadi <strong>1 Neuron Output</strong>.</p>
      <div style="display:flex; flex-direction:column; gap:10px; flex:1; min-height:0;">
        <div class="card surface" style="padding:12px 16px; gap:9px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Bedah 1 Operasi Konvolusi (Persis Rumus Neuron P02: <code>z = &Sigma;(x&middot;w) + b</code>, dengan <code>b=0</code>)</span>
            <span class="pill blue" style="font-size:9.8px; padding:2px 9px;">Tepi Gaun Elsa (r={pr0}, c={pc0})</span>
          </div>
          <div style="display:grid; grid-template-columns:126px auto 126px auto 1.15fr auto 146px; gap:10px; align-items:center;">
            <div style="text-align:center;">
              <div style="font-size:10.5px; font-weight:700; color:#1A73E8; margin-bottom:4px;">Patch Elsa (3&times;3)</div>
              <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:3px;">{_patch_tiles(_p_rows, pr0, pc0, 30)}</div>
            </div>
            <div style="font-size:20px; font-weight:800; color:#5F6368;">&times;</div>
            <div style="text-align:center;">
              <div style="font-size:10.5px; font-weight:700; color:#137333; margin-bottom:4px;">Kernel Sobel V</div>
              <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:3px;">{_kernel_tiles(30)}</div>
            </div>
            <div style="font-size:20px; font-weight:800; color:#1A73E8;">=</div>
            <div style="background:#FFF; border:1px solid #FDE293; border-radius:9px; padding:8px 11px; font-family:var(--font-code); font-size:10.5px; line-height:1.55; color:#202124;">
              <div style="font-family:var(--font-title); font-weight:700; color:#B06000; font-size:11px; margin-bottom:2px;">Jumlahkan Per Baris (<em>Dot Product</em>):</div>
              <div>B1: ({_p_rows[0][0]:.2f}&times;-1) + 0 + ({_p_rows[0][2]:.2f}&times;+1) = <strong>{_p_sums[0]:+.2f}</strong></div>
              <div>B2: ({_p_rows[1][0]:.2f}&times;-2) + 0 + ({_p_rows[1][2]:.2f}&times;+2) = <strong>{_p_sums[1]:+.2f}</strong></div>
              <div>B3: ({_p_rows[2][0]:.2f}&times;-1) + 0 + ({_p_rows[2][2]:.2f}&times;+1) = <strong>{_p_sums[2]:+.2f}</strong></div>
            </div>
            <div style="font-size:20px; font-weight:800; color:#137333;">&rarr;</div>
            <div style="background:#E6F4EA; border:2px solid #34A853; border-radius:11px; padding:10px; text-align:center;">
              <div style="font-size:10px; font-weight:700; color:#137333;">1 NEURON OUTPUT</div>
              <div style="font-family:var(--font-title); font-size:25px; font-weight:700; color:#137333; line-height:1.15; margin:2px 0;">{_p_relu:.2f}</div>
              <div style="font-family:var(--font-code); font-size:9.5px; color:#3C4043;">&Sigma; = {_p_tot:.2f} &rarr; ReLU</div>
            </div>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:8px; font-size:10.8px;">
            <div style="background:#E8F0FE; border-radius:7px; padding:5px 9px; color:#202124;"><strong style="color:#1A73E8;">Langkah 1:</strong> Kalikan tiap piksel &times; bobot di posisi yang sama (<code>x&#7522; &middot; w&#7522;</code>).</div>
            <div style="background:#FEF7E0; border-radius:7px; padding:5px 9px; color:#202124;"><strong style="color:#B06000;">Langkah 2:</strong> Jumlahkan semua hasil + bias untuk skor mentah (<code>z = {_p_tot:.2f}</code>).</div>
            <div style="background:#E6F4EA; border-radius:7px; padding:5px 9px; color:#202124;"><strong style="color:#137333;">Langkah 3:</strong> Lewati <strong>ReLU</strong> (<code>max(0, z)</code>) &mdash; nilai negatif dipotong jadi <code>0</code>!</div>
          </div>
        </div>
        <div class="grid-2" style="align-items:stretch; flex:1;">
          <div class="card surface" style="padding:11px 14px; gap:8px; display:flex; flex-direction:column;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#5F6368;">Contoh A: Patch di Dinding Polos (<code>r=2, c=2</code>)</span>
              <span class="pill yellow" style="font-size:9.8px; padding:2px 8px;">Skor = {_w_relu:.2f} (Gelap)</span>
            </div>
            <div style="display:grid; grid-template-columns:96px 1fr; gap:11px; align-items:center;">
              <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:2px;">{_patch_tiles(_w_rows, 2, 2, 24)}</div>
              <div style="font-size:11.5px; color:#3C4043; line-height:1.45;">
                Piksel kiri dan kanan hampir seragam (~<code>{_w_rows[1][0]:.2f}</code>). Saat dikali <code>-1</code> dan <code>+1</code>, nilainya <strong>saling meniadakan</strong> &rarr; sel output nyaris nol!
              </div>
            </div>
            <div class="mini-box" style="background:#FFF; border-color:#FDE293; padding:6px 10px; font-family:var(--font-code); font-size:10.4px; margin-top:auto;">
              &Sigma; = {_w_tot:+.2f} &rarr; ReLU(max 0) = <strong style="color:#B06000;">{_w_relu:.2f}</strong> (Tidak ada tepi vertikal)
            </div>
          </div>
          <div class="card tint-green" style="padding:11px 14px; gap:8px; display:flex; flex-direction:column;">
            <div class="card-top-bar bar-green"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#137333;">Contoh B: Patch di Tepi Gaun Elsa (<code>r={pr0}, c={pc0}</code>)</span>
              <span class="pill green" style="font-size:9.8px; padding:2px 8px;">Skor = {_p_relu:.2f} (Menyala!)</span>
            </div>
            <div style="display:grid; grid-template-columns:96px 1fr; gap:11px; align-items:center;">
              <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:2px;">{_patch_tiles(_p_rows, pr0, pc0, 24)}</div>
              <div style="font-size:11.5px; color:#3C4043; line-height:1.45;">
                Kiri gelap gaun (<code>{_p_rows[1][0]:.2f}</code>) bertemu kanan terang dinding (<code>{_p_rows[1][2]:.2f}</code>) &rarr; perbedaan kiri-kanan menghasilkan skor tinggi!
              </div>
            </div>
            <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:6px 10px; font-family:var(--font-code); font-size:10.4px; margin-top:auto;">
              &Sigma; = {_p_tot:+.2f} &rarr; ReLU(max 0) = <strong style="color:#137333;">{_p_relu:.2f}</strong> (Pola tepi cocok kuat!)
            </div>
          </div>
        </div>
        <div class="callout" style="font-size:11.5px; padding:8px 12px;">
          <strong>Persamaan Persis dengan P02:</strong> Rumus 1 titik konvolusi (<code>ReLU(Patch &middot; Kernel + b)</code>) sama persis dengan rumus 1 Neuron P02 (<code>ReLU(&Sigma; x&middot;w + b)</code>) &mdash; bedanya, inputnya hanya <strong>9 piksel tetangga</strong>!
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S09 · 1.4 DARI 1 NEURON KE 1 LAYER: SLIDING WINDOW & FEATURE MAP (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.4 Sliding Window &amp; Parameter Sharing &rarr; Feature Map" data-notes="Alokasi waktu: 1.5 menit. Sambungkan 1 angka output tadi ke satu lapisan utuh (gaya P02 naik dari 1 Neuron ke 1 Layer): Kernel yang sama persis digeser kiri-kanan dan atas-bawah (Sliding Window + Parameter Sharing) ke seluruh foto 28x28 sehingga menghasilkan 676 Neuron Output yang membentuk 1 Feature Map 26x26 dengan hanya 10 parameter!">
      <div class="kicker">BAB 1 &middot; TAHAP 1.4 &middot; DARI 1 NEURON MENJADI 1 FEATURE MAP</div>
      <h2>Menggeser Kernel (<span class="hl-blue">Sliding Window</span>) &rarr; <span class="hl-green">1 Feature Map</span></h2>
      <p class="subtitle">Satu operasi konvolusi baru menghasilkan <strong>1 angka</strong>. Agar seluruh foto Elsa dipetakan, <strong>Kernel yang sama</strong> digeser langkah demi langkah.</p>
      <div style="display:flex; flex-direction:column; gap:10px; flex:1; min-height:0;">
        <div class="card surface" style="padding:12px 16px; gap:8px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Bagaimana 1 Kernel Membangun 1 Layer (Grid <code>26&times;26 = 676</code> Neuron Output)?</span>
            <span class="pill green" style="font-size:9.8px; padding:2px 9px;">1 Kernel = 10 Param (9 W + 1 b)</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr auto 1fr auto 1.1fr; gap:10px; align-items:stretch;">
            <div class="mini-box" style="background:#FFF; border-color:#C6DAFC; padding:10px 12px; display:flex; flex-direction:column; gap:5px;">
              <span class="pill blue" style="font-size:9.4px; padding:2px 7px;">LANGKAH 1 &middot; (r=0, c=0)</span>
              <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">Letakkan jendela <code>3&times;3</code> di pojok kiri atas foto Elsa &rarr; hitung &rarr; tulis ke <strong>sel pertama</strong> Feature Map.</div>
            </div>
            <div style="display:grid; place-items:center; font-size:20px; font-weight:800; color:#1A73E8;">&rarr;</div>
            <div class="mini-box" style="background:#FFF; border-color:#FDE293; padding:10px 12px; display:flex; flex-direction:column; gap:5px;">
              <span class="pill yellow" style="font-size:9.4px; padding:2px 7px;">LANGKAH 2 &middot; GESER KANAN</span>
              <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">Geser 1 langkah ke kanan, pakai <strong>9 bobot yang sama persis</strong> &rarr; tulis sel sebelah kanannya!</div>
            </div>
            <div style="display:grid; place-items:center; font-size:20px; font-weight:800; color:#137333;">&rarr;</div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:10px 12px; display:flex; flex-direction:column; gap:5px;">
              <span class="pill green" style="font-size:9.4px; padding:2px 7px;">SELESAI 676 POSISI</span>
              <div style="font-size:11.6px; color:#202124; line-height:1.42;">Semua posisi kiri&rarr;kanan, atas&rarr;bawah selesai &rarr; kumpulan <code>26&times;26</code> angka ini disebut <strong>1 Feature Map</strong>!</div>
            </div>
          </div>
        </div>
        <div class="grid-2" style="align-items:stretch; flex:1;">
          <div class="card tint-blue" style="padding:12px 15px; gap:9px; display:flex; flex-direction:column;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:14.5px; color:#1A73E8;">Mengapa Hemat Sekali? <em>Parameter Sharing</em>!</div>
            <div class="card-body" style="font-size:12px; flex:0;">
              <ul>
                <li>Untuk mengisi <strong>676 neuron output</strong> di 1 Feature Map, CNN <strong>tidak</strong> membuat <code>676</code> set bobot terpisah.</li>
                <li>Cukup <strong>1 Kernel yang sama (9 W + 1 b = 10 angka)</strong> digeser dan dipakai ulang di semua posisi foto!</li>
              </ul>
            </div>
            <div style="display:grid; grid-template-columns:1fr auto 1fr; gap:8px; align-items:center; margin-top:auto;">
              <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; text-align:center; padding:8px;">
                <div style="font-size:10px; font-weight:700; color:#C5221F;">Tanpa Sharing</div>
                <div style="font-family:var(--font-title); font-size:18px; font-weight:700; color:#C5221F;">6.084 bobot</div>
                <div style="font-size:9.8px; color:#5F6368;">676 posisi &times; 9 bobot beda</div>
              </div>
              <div style="font-size:16px; font-weight:800; color:#1A73E8;">vs</div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:center; padding:8px;">
                <div style="font-size:10px; font-weight:700; color:#137333;">Parameter Sharing</div>
                <div style="font-family:var(--font-title); font-size:18px; font-weight:700; color:#137333;">10 parameter</div>
                <div style="font-size:9.8px; color:#137333;">608&times; hemat &amp; tahan geser!</div>
              </div>
            </div>
          </div>
          <div class="card tint-green" style="padding:12px 15px; gap:9px; display:flex; flex-direction:column;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14.5px; color:#137333;">Apa Arti Visual dari <em>Feature Map</em>?</div>
            <div class="card-body" style="font-size:12px; flex:0;">
              <ul>
                <li><strong>1 Kernel &rarr; 1 Feature Map:</strong> Peta skor 2D berukuran <code>26&times;26</code> yang menandai <em>di mana saja</em> pola milik Kernel itu muncul.</li>
                <li>Jika gaun Elsa bergeser ke kanan, pola tepinya ikut bergeser ke koordinat baru dan tetap terbaca!</li>
              </ul>
            </div>
            <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:9px 11px; margin-top:auto;">
              <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; font-size:11px; text-align:center;">
                <div style="background:#1A237E; color:#FFF; border-radius:7px; padding:7px 8px;">
                  <strong>Skor 0.0 (Biru Gelap)</strong><br/>Pola tidak cocok (mis. dinding polos)
                </div>
                <div style="background:#FFF3CD; color:#8A5300; border:1px solid #FDE293; border-radius:7px; padding:7px 8px;">
                  <strong>Skor Tinggi (Kuning Terang)</strong><br/>Pola cocok kuat (mis. tepi gaun Elsa)
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="callout" style="font-size:11.8px; padding:8px 12px;">
          <strong>Mari Lihat Langsung di Slide Berikutnya (Slide 10):</strong> Putar animasi <em>Sliding Window</em> secara live pada foto Elsa <code>28&times;28</code> dan amati terbentuknya Feature Map sel demi sel!
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S10 · 1.5 SIMULATOR #1 INTERAKTIF: KERNEL & KONVOLUSI LIVE (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-conv-slide" data-title="1.5 Simulator #1 — Kernel &amp; Konvolusi Live" data-notes="Alokasi waktu: 2.5 menit. Jalankan Simulator #1: pilih kernel (Sobel V / Sobel H / Pertajam) pada grid piksel nyata 28x28 foto Elsa, klik Play atau Next untuk menggeser jendela 3x3 perlahan, tunjukkan 9 angka patch piksel x 9 bobot kernel -> 1 sel Feature Map + ReLU.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.5 &middot; SIMULATOR #1 INTERAKTIF</div>
      <h2>Kernel &amp; Konvolusi 2D pada <span class="hl-blue">Piksel Nyata Elsa</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-conv-1" style="padding:9px 12px; gap:4px;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12.2px; font-weight:700; color:#1A73E8;">1. Ambil Potongan 3&times;3 Piksel Elsa</div>
            <div style="font-size:11.2px; color:#3C4043; line-height:1.35;">Jendela merah memilih 9 piksel bertetangga (0.00 = hitam, 1.00 = putih):</div>
            <div id="conv-patch-grid" style="display:grid; grid-template-columns:repeat(3,1fr); gap:3px; margin-top:2px;"></div>
          </div>
          <div class="card surface sync-card" id="sc-conv-2" style="padding:9px 12px; gap:4px;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12.2px; font-weight:700; color:#B06000;">2. Kalikan Patch &times; Kernel lalu Jumlahkan</div>
            <div style="font-size:11.2px; color:#3C4043; line-height:1.35;">Tiap piksel dikali bobot kernel di posisi sama, lalu dijumlah:</div>
            <div id="conv-math-live" style="font-family:var(--font-code); font-size:9.8px; background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:5px 7px; color:#202124; line-height:1.35;">Memuat hitungan...</div>
          </div>
          <div class="card surface sync-card" id="sc-conv-3" style="padding:9px 12px; gap:4px;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.2px; font-weight:700; color:#137333;">3. Tulis 1 Angka ke Feature Map (+ ReLU)</div>
            <div style="font-size:11.2px; color:#3C4043; line-height:1.35;">Negatif jadi <code>0</code> lewat ReLU; nilai besar menyala terang karena cocok dengan pola kernel!</div>
          </div>
          <div class="sim-bar" id="conv-kernel-tabs">
            <button type="button" class="btn-ui" id="ck-sobel_v" onclick="setConvKernel('sobel_v')" style="padding:5px 10px; font-size:11px;">Sobel Vertikal</button>
            <button type="button" class="btn-ui outline" id="ck-sobel_h" onclick="setConvKernel('sobel_h')" style="padding:5px 10px; font-size:11px;">Sobel Horizontal</button>
            <button type="button" class="btn-ui outline" id="ck-sharp" onclick="setConvKernel('sharp')" style="padding:5px 10px; font-size:11px;">Pertajam</button>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
            <div style="display:flex; gap:6px; align-items:center;">
              <button type="button" class="btn-ui green" id="conv-play-btn" onclick="toggleConvPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepConvOne()" style="padding:5px 10px; font-size:11.5px;">&#9197; Next</button>
              <button type="button" class="btn-ui outline" onclick="resetConvSim()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="conv-pos-pill" class="pill blue" style="font-size:10.5px; padding:3px 10px;">Posisi: (r=10, c=13) &middot; Sobel Vertikal</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 122px 1fr; gap:10px; align-items:center; flex:1; min-height:0;">
            <div style="display:flex; flex-direction:column; align-items:center; gap:5px;">
              <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#202124;">Input Elsa 28&times;28 (klik sel)</div>
              <canvas id="conv-in-cv" width="224" height="224" style="width:214px; height:214px; border-radius:9px; border:1.5px solid #DADCE0; cursor:pointer;"></canvas>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:6px;">
              <div style="font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#B06000;">Kernel 3&times;3</div>
              <div id="conv-kernel-grid" style="display:grid; grid-template-columns:repeat(3,35px); gap:3px;"></div>
              <div style="font-size:18px; font-weight:800; color:#1A73E8;">&rarr;</div>
              <div id="conv-out-val" style="font-family:var(--font-code); font-size:10.8px; font-weight:700; background:#E6F4EA; color:#137333; border:1px solid #A8DAB5; border-radius:7px; padding:4px 8px; text-align:center;">ReLU: 2.26</div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:5px;">
              <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#137333;">Feature Map 26&times;26 (Valid)</div>
              <canvas id="conv-out-cv" width="224" height="224" style="width:214px; height:214px; border-radius:9px; border:1.5px solid #A8DAB5;"></canvas>
            </div>
          </div>
          <div style="font-size:11px; color:#5F6368; background:#FFF; border:1px solid #E0E3E7; border-radius:8px; padding:6px 10px; text-align:center;">
            Di CNN sesungguhnya, angka <strong>9 bobot kernel ini tidak diketik manual</strong> — jaringan mempelajarinya sendiri lewat <em>Backpropagation</em>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S11 · 1.6 ZOOM-IN: STRIDE & PADDING (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-sp-slide" data-title="1.6 Zoom-In: Stride &amp; Padding" data-notes="Alokasi waktu: 1.5 menit. Zoom-In dari Slide 10: tunjukkan langsung di grid kanvas bagaimana Stride (langkah geser) dan Padding (bingkai nol di tepi) menentukan ukuran Feature Map lewat rumus (N - K + 2P)/S + 1.">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
        <div class="kicker" style="margin-bottom:0;">BAB 1 &middot; TAHAP 1.6 &middot; ZOOM-IN GEOMETRI KONVOLUSI</div>
        <span class="pill blue" style="font-size:10px; padding:2px 9px;">&#128205; Posisi di Slide 10: Cara Jendela 3&times;3 Bergeser</span>
      </div>
      <h2>Stride &amp; Padding: Mengatur <span class="hl-blue">Ukuran Output</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card tint-blue" style="padding:10px 14px; gap:4px;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:14px;">Stride (S) = Besar Langkah Geser</div>
            <div class="card-body" style="font-size:12px;">
              <strong>Stride 1:</strong> geser 1 piksel, detail utuh.<br/>
              <strong>Stride 2:</strong> lompat 2 piksel &rarr; lebar &amp; tinggi output langsung <strong>setengahnya</strong>!
            </div>
          </div>
          <div class="card tint-green" style="padding:10px 14px; gap:4px;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14px;">Padding (P) = Bingkai Nol di Tepi</div>
            <div class="card-body" style="font-size:12px;">
              <strong>Valid (P=0):</strong> tanpa bingkai &rarr; ukuran menyusut (<code>28 &rarr; 26</code> di S10).<br/>
              <strong>Same (P=1 untuk K=3):</strong> tambah bingkai 0 agar tepi foto ikut terbaca &amp; ukuran tetap utuh.
            </div>
          </div>
          <div class="card surface" style="padding:10px 14px; gap:4px;">
            <div class="card-top-bar bar-yellow"></div>
            <div class="card-title" style="font-size:13.2px;">Kapan Dipakai di Proyek Frozen?</div>
            <div class="card-body" style="font-size:11.6px;">
              &bull; <code>padding="same", S=1</code>: jaga resolusi saat ekstrak fitur.<br/>
              &bull; <code>padding="same", S=2</code>: ringkas peta jadi separuh tanpa pooling (dipakai <code>Conv1</code> MobileNetV2).
            </div>
          </div>
          <div class="formula-box" style="font-size:13px; padding:8px 12px;">
            Output = &lfloor; (N &minus; K + 2P) / S &rfloor; + 1
          </div>
        </div>
        <div class="card surface" style="padding:11px 15px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Kalkulator &amp; Visualizer Grid Live</span>
            <div style="display:flex; gap:5px; align-items:center;">
              <button type="button" class="btn-ui outline" id="sp-pre-valid" onclick="setSPPreset(28,3,1,0)" style="padding:3px 8px; font-size:10.2px;">Slide 10 (28&rarr;26)</button>
              <button type="button" class="btn-ui outline" id="sp-pre-same1" onclick="setSPPreset(224,3,1,1)" style="padding:3px 8px; font-size:10.2px;">Same S=1</button>
              <button type="button" class="btn-ui" id="sp-pre-same2" onclick="setSPPreset(224,3,2,1)" style="padding:3px 8px; font-size:10.2px;">Same S=2</button>
              <button type="button" class="btn-ui outline" onclick="setSPPreset(224,3,2,1)" style="padding:3px 8px; font-size:10.2px;">&#8634; Reset</button>
            </div>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px 14px; background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:8px 12px;">
            <div class="sim-slider-row" style="grid-template-columns:76px 1fr 40px;"><span>Input (N)</span><input type="range" id="sp-n" min="8" max="224" step="4" value="224" oninput="renderSP()"/><span class="sim-val" id="sp-n-v">224</span></div>
            <div class="sim-slider-row" style="grid-template-columns:76px 1fr 40px;"><span>Kernel (K)</span><input type="range" id="sp-k" min="3" max="7" step="2" value="3" oninput="renderSP()"/><span class="sim-val" id="sp-k-v">3</span></div>
            <div class="sim-slider-row" style="grid-template-columns:76px 1fr 40px;"><span>Stride (S)</span><input type="range" id="sp-s" min="1" max="3" step="1" value="2" oninput="renderSP()"/><span class="sim-val" id="sp-s-v">2</span></div>
            <div class="sim-slider-row" style="grid-template-columns:76px 1fr 40px;"><span>Padding (P)</span><input type="range" id="sp-p" min="0" max="3" step="1" value="1" oninput="renderSP()"/><span class="sim-val" id="sp-p-v">1</span></div>
          </div>
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:7px 10px; display:flex; flex-direction:column; align-items:center; gap:4px; flex:1; min-height:0; justify-content:center;">
            <canvas id="sp-vis-canvas" width="520" height="156" style="width:100%; max-height:152px; display:block;"></canvas>
            <div id="sp-vis-cap" style="font-family:var(--font-code); font-size:10px; color:#5F6368;">Abu = Padding 0 &middot; Kotak Merah = Langkah 1 &middot; Putus-putus Oranye = Langkah 2 (geser S piksel)</div>
          </div>
          <div style="display:grid; grid-template-columns:1fr auto 1fr; gap:10px; align-items:center;">
            <div class="mini-box" style="text-align:center; background:#E8F0FE; border-color:#C6DAFC; padding:7px 10px;">
              <div style="font-size:10px; color:#5F6368;">Input (+Padding)</div>
              <div id="sp-in-box" style="font-family:var(--font-title); font-size:18px; font-weight:700; color:#1A73E8;">224 &times; 224</div>
              <div id="sp-pad-sub" style="font-family:var(--font-code); font-size:9.6px; color:#3C4043;">dengan P=1 &rarr; 226&times;226</div>
            </div>
            <div style="font-size:20px; font-weight:800; color:#5F6368;">&rarr;</div>
            <div class="mini-box" style="text-align:center; background:#E6F4EA; border-color:#A8DAB5; padding:7px 10px;">
              <div style="font-size:10px; color:#5F6368;">Ukuran Feature Map</div>
              <div id="sp-out-box" style="font-family:var(--font-title); font-size:19px; font-weight:700; color:#137333;">112 &times; 112</div>
              <div id="sp-calc-sub" style="font-family:var(--font-code); font-size:9.6px; color:#137333;">(224&minus;3+2)/2 + 1 = 112</div>
            </div>
          </div>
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
      <div class="kicker">BAB 1 &middot; TAHAP 1.7 &middot; TUMPUKAN FILTER &amp; NON-LINEARITAS</div>
      <h2>Banyak Filter = Banyak <span class="hl-blue">Feature Map</span> (+ ReLU)</h2>
      <p class="subtitle">Satu foto Elsa tidak cukup dilihat dengan 1 pola tepi saja. Satu layer <code>Conv2D(32)</code> memasang 32 filter paralel sekaligus.</p>
      <div class="img-box" style="flex:0 0 auto; height:228px; padding:7px 10px;">
        <img src="assets/P04/01_conv_filters_relu.png" alt="Banyak Filter dan ReLU pada Elsa"/>
      </div>
      <div class="grid-3" style="margin-top:10px; flex:1;">
        <div class="card surface" style="padding:11px 14px; gap:6px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <div class="card-title" style="font-size:14px;">1 Filter = 1 Feature Map</div>
          <div style="font-size:11.8px; color:#3C4043; line-height:1.4;">Filter #1 peka tepi vertikal, #2 horizontal, #3 diagonal. <strong>32 filter</strong> menghasilkan tumpukan <strong>32 peta</strong> sekaligus.</div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:7px 10px; display:flex; align-items:center; justify-content:space-between; gap:8px;">
            <svg viewBox="0 0 110 52" style="width:94px; height:44px; flex-shrink:0;">
              <rect x="6" y="14" width="38" height="32" rx="5" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.4"/>
              <rect x="13" y="9" width="38" height="32" rx="5" fill="#D2E3FC" stroke="#4285F4" stroke-width="1.4"/>
              <rect x="20" y="4" width="38" height="32" rx="5" fill="#4285F4" stroke="#1A73E8" stroke-width="1.4"/>
              <text x="39" y="23" text-anchor="middle" font-family="Roboto Mono" font-size="9" font-weight="700" fill="#FFF">32&times;</text>
              <path d="M62 24 L82 24" stroke="#1A73E8" stroke-width="2"/>
              <polygon points="86,24 80,20 80,28" fill="#1A73E8"/>
              <rect x="88" y="8" width="18" height="32" rx="4" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
            </svg>
            <div style="font-family:var(--font-code); font-size:10.5px; color:#1A73E8; line-height:1.35;"><strong>Output:</strong><br/><code>H &times; W &times; 32</code><br/>(32 channel peta)</div>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:6px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <div class="card-title" style="font-size:14px;">Mengapa Perlu ReLU?</div>
          <div style="font-size:11.8px; color:#3C4043; line-height:1.4;">Sobel mentah punya <code>{e1['sobel_v_neg_pct']}%</code> nilai negatif. <strong>ReLU</strong> (<code>max(0, x)</code>) menolkan negatif agar hanya sinyal pola yang cocok yang diteruskan.</div>
          <div style="background:#FFF; border:1px solid #FAD2CF; border-radius:9px; padding:5px 10px; display:flex; align-items:center; justify-content:space-between; gap:8px;">
            <svg viewBox="0 0 130 56" style="width:118px; height:48px; flex-shrink:0;">
              <line x1="10" y1="42" x2="122" y2="42" stroke="#DADCE0" stroke-width="1.2"/>
              <line x1="62" y1="6" x2="62" y2="50" stroke="#DADCE0" stroke-width="1.2"/>
              <line x1="16" y1="42" x2="62" y2="42" stroke="#EA4335" stroke-width="3" stroke-linecap="round"/>
              <line x1="62" y1="42" x2="112" y2="10" stroke="#34A853" stroke-width="3" stroke-linecap="round"/>
              <circle cx="62" cy="42" r="3.2" fill="#202124"/>
              <text x="36" y="34" text-anchor="middle" font-family="Roboto Mono" font-size="8.5" font-weight="700" fill="#C5221F">neg &rarr; 0</text>
              <text x="95" y="18" text-anchor="middle" font-family="Roboto Mono" font-size="8.5" font-weight="700" fill="#137333">pos &rarr; x</text>
            </svg>
            <div style="font-family:var(--font-code); font-size:10.2px; color:#3C4043; line-height:1.35;">Menambah<br/><strong>non-linearitas</strong><br/>tiap layer Conv</div>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:6px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div class="card-title" style="font-size:14px;">Membaca Dimensi Keras</div>
          <div style="font-size:11.8px; color:#3C4043; line-height:1.4;">Jumlah channel output selalu mengikuti jumlah filter, sedangkan tinggi &amp; lebar mengikuti <code>padding</code> &amp; <code>strides</code>:</div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:7px 10px; font-family:var(--font-code); font-size:10.5px; line-height:1.5; color:#202124;">
            Input: <code>(224, 224, 3)</code><br/>
            Layer: <span style="color:#1A73E8; font-weight:700;">Conv2D(32, 3, "same")</span><br/>
            Output: <strong style="color:#137333;">(224, 224, 32)</strong> &middot; <code>{e2['single_conv32_params']:,} param</code>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S10 · POOLING (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.5 Pooling — Meringkas Peta Fitur" data-notes="Alokasi waktu: 1.5 menit. Jelaskan MaxPooling2D(2x2): mengambil nilai terbesar dari setiap blok 2x2 sehingga ukuran peta menyusut setengah (luas 1/4), lebih cepat dan tahan geseran kecil pada foto nyata Elsa.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.8 &middot; DOWNSAMPLING SPASIAL</div>
      <h2>Pooling: Memperkecil Ukuran, <span class="hl-green">Menjaga Pola Terkuat</span></h2>
      <p class="subtitle">Setelah konvolusi, kita tidak perlu menyimpan semua piksel secara detail. <code>MaxPooling2D(2&times;2)</code> merangkum tiap 4 kotak jadi 1 angka terkuat.</p>
      <div class="split-60-40" style="align-items:stretch; gap:15px;">
        <div class="card surface" style="padding:12px 15px; justify-content:space-between; align-items:center; gap:7px;">
          <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Ilustrasi MaxPooling 2&times;2 (Stride 2) — 0 Parameter Baru</div>
          <svg viewBox="0 0 540 198" style="width:100%; max-height:186px;">
            <text x="112" y="16" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#202124">Feature Map 4&times;4</text>
            <rect x="24" y="24" width="88" height="80" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="2"/>
            <text x="46" y="52" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.1</text>
            <text x="90" y="52" text-anchor="middle" font-family="Roboto Mono" font-size="13.5" font-weight="700" fill="#1A73E8">0.9</text>
            <text x="46" y="88" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.2</text>
            <text x="90" y="88" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.4</text>
            <rect x="116" y="24" width="88" height="80" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="2"/>
            <text x="138" y="52" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.0</text>
            <text x="182" y="52" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.3</text>
            <text x="138" y="88" text-anchor="middle" font-family="Roboto Mono" font-size="13.5" font-weight="700" fill="#C5221F">0.7</text>
            <text x="182" y="88" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.2</text>
            <rect x="24" y="108" width="88" height="80" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
            <text x="46" y="136" text-anchor="middle" font-family="Roboto Mono" font-size="13.5" font-weight="700" fill="#B06000">0.8</text>
            <text x="90" y="136" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.3</text>
            <text x="46" y="172" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.1</text>
            <text x="90" y="172" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.5</text>
            <rect x="116" y="108" width="88" height="80" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
            <text x="138" y="136" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.2</text>
            <text x="182" y="136" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.4</text>
            <text x="138" y="172" text-anchor="middle" font-family="Roboto Mono" font-size="12.5" fill="#5F6368">0.1</text>
            <text x="182" y="172" text-anchor="middle" font-family="Roboto Mono" font-size="13.5" font-weight="700" fill="#137333">1.2</text>
            <g class="anim-pulse-arrow">
              <line x1="224" y1="106" x2="316" y2="106" stroke="#1A73E8" stroke-width="3.2"/>
              <polygon points="326,106 312,98 312,114" fill="#1A73E8"/>
            </g>
            <text x="274" y="90" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#1A73E8">Ambil MAX</text>
            <text x="274" y="126" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#5F6368">0 parameter</text>
            <text x="424" y="38" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">Output 2&times;2 (Hemat 75%)</text>
            <rect x="352" y="50" width="70" height="54" rx="9" fill="#E8F0FE" stroke="#4285F4" stroke-width="2.2"/>
            <text x="387" y="83" text-anchor="middle" font-family="Roboto Mono" font-size="16" font-weight="700" fill="#1A73E8">0.9</text>
            <rect x="428" y="50" width="70" height="54" rx="9" fill="#FCE8E6" stroke="#EA4335" stroke-width="2.2"/>
            <text x="463" y="83" text-anchor="middle" font-family="Roboto Mono" font-size="16" font-weight="700" fill="#C5221F">0.7</text>
            <rect x="352" y="110" width="70" height="54" rx="9" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2.2"/>
            <text x="387" y="143" text-anchor="middle" font-family="Roboto Mono" font-size="16" font-weight="700" fill="#B06000">0.8</text>
            <rect x="428" y="110" width="70" height="54" rx="9" fill="#E6F4EA" stroke="#34A853" stroke-width="2.2"/>
            <text x="463" y="143" text-anchor="middle" font-family="Roboto Mono" font-size="16" font-weight="700" fill="#137333">1.2</text>
          </svg>
          <div style="width:100%; background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:6px 8px; text-align:center;">
            <img src="assets/P04/01b_pooling_elsa.png" alt="Pooling pada Foto Elsa Nyata" style="max-height:132px; width:auto; max-width:100%; object-fit:contain; border-radius:6px;"/>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card surface" style="padding:12px 15px; gap:6px; flex:1;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:14.2px;">3 Manfaat Utama Pooling</div>
            <div class="card-body" style="font-size:12.2px;">
              <ul>
                <li><strong>Ringkas &amp; Cepat:</strong> <code>224&rarr;112&rarr;56</code> (sel turun 4&times; tiap pooling, tanpa bobot baru).</li>
                <li><strong>Tahan Geseran Kecil:</strong> Jika figurin Elsa geser 1px, angka puncak <code>0.9</code> tetap keluar dari kotak biru.</li>
                <li><strong>Perluas Sudut Pandang:</strong> Layer setelah pooling otomatis melihat area foto lebih luas (<em>Receptive Field</em>).</li>
              </ul>
            </div>
          </div>
          <div class="card tint-yellow" style="padding:11px 14px; gap:5px;">
            <div class="card-top-bar bar-yellow"></div>
            <div class="card-title" style="font-size:13.5px;">Beda 3 Jenis Pooling di CNN</div>
            <div class="card-body" style="font-size:11.8px; line-height:1.42;">
              &bull; <strong>MaxPooling2D (2&times;2):</strong> ambil nilai puncak per blok &rarr; paling bagus menjaga tepi tajam.<br/>
              &bull; <strong>AveragePooling2D (2&times;2):</strong> rata-rata per blok &rarr; lebih halus.<br/>
              &bull; <strong>GlobalAveragePooling2D (GAP):</strong> dipakai 1&times; di ujung CNN untuk merata-ratakan seluruh peta jadi 1 angka.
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
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124; margin-bottom:8px;">Alur Input &rarr; Conv2D</div>
              <div style="display:flex; align-items:center; justify-content:center; gap:10px; margin-bottom:6px;">
                <img src="assets/P04/thumb_elsa.jpg" alt="Elsa 224x224x3" style="width:68px; height:68px; object-fit:cover; border-radius:8px; border:1.5px solid #4285F4;"/>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-family:var(--font-code); font-size:12px; padding:10px 12px;">
                  Input: <strong>224 &times; 224 &times; 3</strong><br/><span style="font-size:10px; color:#5F6368;">(Tinggi &times; Lebar &times; RGB)</span>
                </div>
              </div>
              <div style="font-size:18px; color:#5F6368; margin:4px 0;">&darr;</div>
              <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-family:var(--font-code); font-size:11.5px; padding:9px 12px;">
                Conv2D(filters=<strong>32</strong>, kernel=3,<br/>strides=<strong>2</strong>, padding='same')
              </div>
              <div style="font-size:18px; color:#5F6368; margin:4px 0;">&darr;</div>
              <div class="mini-box" style="background:#F8F9FA; border-style:dashed; font-family:var(--font-code); font-size:14.5px; font-weight:700; color:#1A73E8; padding:10px 12px;">
                ? &times; ? &times; ?
              </div>
            """,
            vis_a_html="""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Bedah 3 Angka Output</div>
              <div style="display:flex; flex-direction:column; gap:8px; text-align:left; font-size:12px;">
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;"><strong>1. Tinggi &amp; Lebar:</strong> <code>224 / 2 = 112</code> karena <code>strides=2</code> melompati 2 piksel setiap langkah.</div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;"><strong>2. Channel:</strong> Berubah dari <code>3</code> (RGB) menjadi <code>32</code> karena ada 32 filter paralel.</div>
                <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; display:flex; align-items:center; justify-content:space-between; font-family:var(--font-code); padding:9px 12px;">
                  <span><code>224&times;224&times;3</code></span>
                  <span style="color:#137333; font-weight:700;">&rarr;</span>
                  <strong style="color:#137333; font-size:13px;">(112, 112, 32)</strong>
                </div>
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
    extractor_params = 0
    head_params = 0
    for lyr in e2["cnn_klasik_layers"]:
        if lyr["type"] == "InputLayer":
            continue
        if lyr["name"].startswith(("conv", "pool")):
            extractor_params += int(lyr["params"])
        else:
            head_params += int(lyr["params"])
        shp_str = " &times; ".join(str(v) for v in lyr["output_shape"])
        cnn_layers_rows.append(
            f'<tr><td style="padding:4px 9px;"><code>{lyr["name"]}</code></td><td style="padding:4px 9px;">{lyr["type"]}</td><td style="padding:4px 9px;"><code>{shp_str}</code></td><td style="padding:4px 9px; text-align:right;"><strong>{lyr["params"]:,}</strong></td></tr>'
        )
    ext_pct = round(extractor_params / max(1, e2["cnn_klasik_total_params"]) * 100.0, 1)
    head_pct = round(100.0 - ext_pct, 1)
    slides.append(f"""
    <section class="slide" data-title="1.10 CNN Utuh — Dari Tepi ke Prediksi 5 Karakter" data-notes="Alokasi waktu: 1.5 menit. Tunjukkan anatomi utuh CNN Klasik (Dari Nol, {e2['cnn_klasik_total_params']:,} param): bagian ekstraktor fitur (Conv+Pool, {ext_pct}% bobot) disambung ke kepala klasifikasi (GAP+Dense Softmax, {head_pct}% bobot).">
      <div class="kicker">BAB 1 &middot; TAHAP 1.10 &middot; ARSITEKTUR CNN UTUH</div>
      <h2>CNN Utuh: Ekstraktor Fitur + <span class="hl-green">Classifier Head</span></h2>
      <p class="subtitle">Setiap CNN modern punya 2 bagian utama: <strong>Base / Feature Extractor (Conv + Pool)</strong> untuk mengekstrak pola bertingkat, dan <strong>Classifier Head (GAP + Dense Softmax)</strong> untuk menebak kelas.</p>
      <div class="split-40-60" style="align-items:stretch; gap:16px;">
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card tint-blue" style="padding:11px 14px; gap:4px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#1A73E8;">1. Feature Extractor (Base CNN)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.4;">
              <strong>Blok Awal:</strong> mendeteksi tepi &amp; warna dasar.<br/>
              <strong>Blok Tengah:</strong> menggabungkan tepi jadi tekstur &amp; bentuk.<br/>
              <strong>Blok Dalam:</strong> mengenali bagian objek (rambut, gaun, wajah).
            </div>
          </div>
          <div class="card tint-green" style="padding:11px 14px; gap:4px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333;">2. Classifier Head (Output)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.4;">
              <code>GAP</code> meringkas peta fitur jadi 1 vektor, lalu <code>Dense(5, softmax)</code> menghitung probabilitas 5 karakter Frozen.
            </div>
          </div>
          <div class="callout yellow" style="font-size:11.8px; padding:8px 11px;">
            <strong>Ingat Struktur 2 Bagian Ini!</strong> Di Bab 3 nanti, <em>Transfer Learning</em> bekerja dengan <strong>mempertahankan Feature Extractor (Base)</strong> dan <strong>mengganti Classifier Head-nya</strong>.
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:7px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Rincian Nyata CNN Klasik (Dari Nol)</span>
            <span class="pill blue" style="font-size:10px; padding:2px 9px;">Total: {e2['cnn_klasik_total_params']:,} param</span>
          </div>
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:7px 10px; display:flex; flex-direction:column; gap:5px;">
            <div style="display:flex; justify-content:space-between; font-size:10.5px; color:#3C4043;">
              <span><strong style="color:#1A73E8;">Base (Conv+Pool):</strong> <code>{extractor_params:,}</code> ({ext_pct}%)</span>
              <span><strong style="color:#137333;">Head (GAP+Dense):</strong> <code>{head_params:,}</code> ({head_pct}%)</span>
            </div>
            <div style="display:flex; height:10px; border-radius:999px; overflow:hidden; background:#ECEFF1;">
              <div style="width:{ext_pct}%; background:#4285F4;"></div>
              <div style="width:{head_pct}%; background:#34A853;"></div>
            </div>
            <div style="font-family:var(--font-code); font-size:9.8px; color:#5F6368; text-align:center;">
              Spasial menyusut (<code>224&rarr;112&rarr;56&rarr;28</code>) &nbsp;|&nbsp; Kedalaman Filter naik (<code>3&rarr;32&rarr;64&rarr;128</code>)
            </div>
          </div>
          <table class="io-table" style="font-size:11px;">
            <thead><tr><th style="padding:5px 10px;">Layer</th><th style="padding:5px 10px;">Tipe</th><th style="padding:5px 10px;">Output Shape</th><th style="padding:5px 10px; text-align:right;">Param</th></tr></thead>
            <tbody>{"".join(cnn_layers_rows)}</tbody>
          </table>
          <div style="font-size:10.8px; color:#5F6368; text-align:right;">
            Bandingkan: MLP <code>Dense(128)</code> (P02) = <code>{e2['p03_mlp_params']:,}</code> param vs CNN Klasik = <strong><code>{e2['cnn_klasik_total_params']:,}</code></strong> param (~{e2.get('mlp_vs_cnn_ratio', round(e2['p03_mlp_params'] / e2['cnn_klasik_total_params']))}&times; lebih hemat).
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
    <section class="slide" id="sim-cnn-slide" data-title="1.11 Simulator #2 — Aliran Full CNN dari Nol" data-notes="Alokasi waktu: 2.0 menit. Simulator #2: pilih karakter Frozen, jalankan Play/Next untuk melacak dimensi tensor (224 -> 112 -> 56 -> 28 -> GAP 128 -> Dense 5), perubahan isi layer tiap tahap, serta probabilitas nyata CNN dari nol.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.11 &middot; SIMULATOR #2 INTERAKTIF</div>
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
            <div style="font-size:11.2px; color:#3C4043;">Dilatih dari nol hanya pada <code>{sp['train']}</code> foto membuat filter gagal mengenali ciri unik — semua skor berkerumun ~20%!</div>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui green" id="cnn-play-btn" onclick="toggleCnnPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepCnnOne()" style="padding:5px 10px; font-size:11.5px;">&#9197; Next</button>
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
          <div id="cnn-stage-info" style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:9px; padding:7px 11px; font-size:11.4px; color:#202124; display:flex; justify-content:space-between; align-items:center; gap:8px;">
            <span><strong>Aliran Tensor:</strong> Klik <code>Play</code> atau <code>Next</code> untuk melacak penyusutan dimensi foto hingga prediksi Softmax.</span>
            <span id="cnn-pred-badge" class="pill red" style="font-size:9.8px; padding:2px 8px; flex-shrink:0;">Prediksi: Sven 22.9% &#10005;</span>
          </div>
          <div style="display:grid; grid-template-columns:120px 1fr; gap:12px; align-items:center; flex:1; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:9px 12px;">
            <div style="text-align:center;">
              <img id="cnn-char-img" src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:94px; height:94px; object-fit:cover; border-radius:10px; border:2px solid #4285F4;"/>
              <div id="cnn-char-lbl" style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#202124; margin-top:4px;">Target: Elsa &#9733;</div>
            </div>
            <div id="cnn-prob-bars" style="display:flex; flex-direction:column; gap:6px;"></div>
          </div>
          <div id="cnn-verdict" class="callout red" style="font-size:11.4px; padding:7px 11px;">
            <strong>Hasil Nyata CNN Klasik (12 Epoch):</strong> Biru = Target asli, Merah = Tebakan tertinggi model yang keliru (~20% merata di semua kelas!).
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S14 · MASALAH CNN DARI NOL (1.0m)
    # =========================================================================
    scr_tr_end = scr["train_acc"][-1]
    scr_loss_end = scr["val_loss"][-1]
    slides.append(f"""
    <section class="slide" data-title="1.8 Bukti Nyata — Mengapa CNN dari Nol Mentok" data-notes="Alokasi waktu: 1.0 menit. Tunjukkan grafik nyata 02_cnn_scratch_limit.png: CNN Klasik Dari Nol ({scr['params']:,} param) selama 12 epoch pada {sp['train']} foto train mengalami Underfitting (Train Acc {scr_tr_end}%, Val Acc {scr['final_val_acc']}%, Val Loss {scr_loss_end} ≈ ln(5)). Jembatan alami ke Bab 2: Pretrained CNN.">
      <div class="kicker">BAB 1 &middot; PENUTUP BAB 1 &middot; BUKTI EKSPERIMEN NYATA</div>
      <h2>CNN dari Nol pada <code>{sp['train']}</code> Foto: <span class="hl-red">Mentok di {scr['final_val_acc']}%</span></h2>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="img-box" style="padding:10px;">
          <img src="assets/P04/02_cnn_scratch_limit.png" alt="Kurva CNN Klasik From Scratch"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card tint-red" style="padding:11px 15px; gap:5px;">
            <div class="card-top-bar bar-red"></div>
            <div class="card-title" style="font-size:14px;">Mengapa Kurva Datar?</div>
            <div class="card-body" style="font-size:12px;">
              <ul>
                <li>Semua <code>{scr['params']:,}</code> bobot filter dimulai dari <strong>angka acak</strong>.</li>
                <li>Model harus belajar <em>dari nol</em> tepi, bayangan, tekstur, sekaligus membedakan 5 tokoh hanya dari <code>{sp['train']}</code> foto!</li>
              </ul>
            </div>
          </div>
          <div class="card surface" style="padding:10px 14px; gap:6px;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#B06000;">Diagnosa: Underfitting Parah</span>
              <span class="pill yellow" style="font-size:9.5px; padding:2px 7px;">Loss &approx; {scr_loss_end:.2f}</span>
            </div>
            <div class="kpi-strip" style="grid-template-columns:repeat(3,1fr); gap:6px;">
              <div class="kpi-mini" style="padding:5px;"><div class="k-num" style="font-size:15px; color:#1A73E8;">{scr_tr_end}%</div><div class="k-lbl">Train Acc</div></div>
              <div class="kpi-mini" style="padding:5px;"><div class="k-num" style="font-size:15px; color:#C5221F;">{scr['final_val_acc']}%</div><div class="k-lbl">Val Acc</div></div>
              <div class="kpi-mini" style="padding:5px;"><div class="k-num" style="font-size:15px; color:#B06000;">{scr_loss_end:.2f}</div><div class="k-lbl">Loss (&approx; ln 5)</div></div>
            </div>
          </div>
          <div class="card tint-green" style="padding:11px 15px; gap:5px;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14px;">Jembatan ke Bab 2 &rarr;</div>
            <div class="card-body" style="font-size:12px;">
              Arsitektur CNN-nya <strong>sudah tepat</strong>, tetapi <code>{sp['train']}</code> foto terlalu sedikit untuk melatih seluruh bobot dari nol. Solusinya: pakai CNN yang bobotnya sudah terlatih di <strong>jutaan foto</strong>!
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
            kicker="BAB 2 &middot; PRETRAINED CNN &amp; IMAGENET",
            title="Pretrained CNN &amp; Representasi Fitur ImageNet",
            description=f"Melihat langsung fitur di dalam Pretrained CNN (MobileNetV2): Feature Map nyata 4 kedalaman, uji Zero-Shot, hingga peta klaster {e5['n_points']} foto Frozen tanpa training sama sekali!",
            footer_label=footer,
            data_title="Bab 2 — Pretrained CNN &amp; Representasi Fitur ImageNet",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 2 (9.5 menit): membongkar isi fitur bobot Pretrained CNN sebelum kita pakai untuk Transfer Learning.",
        )
    )

    # =========================================================================
    # S19 · IMAGENET & PRETRAINED WEIGHTS (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.1 ImageNet &amp; Pretrained Weights" data-notes="Alokasi waktu: 1.5 menit. Jelaskan ImageNet (>1,2 juta foto, 1000 kelas), arti pretrained weights (file angka W &amp; b terlatih vs acak), dan spesifikasi MobileNetV2 sebagai Pretrained CNN ringan ({pre['base_layers']} layer, {pre['base_params']:,} param, {pre['base_size_mb']} MB, {pre['base_bn_layers']} BatchNorm).">
      <div class="kicker">BAB 2 &middot; TAHAP 2.1 &middot; APA ITU PRETRAINED WEIGHTS?</div>
      <h2>ImageNet &amp; <span class="hl-red">Pretrained Weights</span></h2>
      <p class="subtitle">Daripada melatih CNN dari bobot acak, kita bisa mengunduh bobot CNN yang sudah terlatih pada dataset gambar besar bernama <strong>ImageNet</strong>.</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card surface" style="padding:14px 16px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">1. DATASET IMAGENET</span>
          <div class="card-title" style="font-size:15px;">Jutaan Foto, 1.000 Kelas</div>
          <div class="card-body" style="font-size:12.2px;">
            <ul>
              <li>Berisi &gt;1,2 juta foto nyata sehari-hari (hewan, kendaraan, pakaian, benda rumah).</li>
              <li>Untuk membedakan 1.000 kelas, CNN terlatih mendeteksi tepi, warna, bulu, kain, dan bentuk 3D.</li>
            </ul>
          </div>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:8px 10px;">
            <div style="font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#1A73E8; margin-bottom:4px;">Skala Latih ImageNet:</div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px; font-family:var(--font-code); font-size:10.5px; text-align:center;">
              <div style="background:#FFF; border-radius:6px; padding:4px;"><strong>&gt;1,2 Juta</strong><br/><span style="font-size:9.2px; color:#5F6368;">Foto RGB</span></div>
              <div style="background:#FFF; border-radius:6px; padding:4px;"><strong>1.000</strong><br/><span style="font-size:9.2px; color:#5F6368;">Kelas Objek</span></div>
            </div>
          </div>
        </div>
        <div class="card surface" style="padding:14px 16px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">2. PRETRAINED WEIGHTS</span>
          <div class="card-title" style="font-size:15px;">File Angka W &amp; b Siap Pakai</div>
          <div class="card-body" style="font-size:12.2px;">
            <ul>
              <li><code>weights=None</code> &rarr; semua filter mulai dari angka <strong>acak</strong> (Bab 1: Val Acc {scr['final_val_acc']}%).</li>
              <li><code>weights="imagenet"</code> &rarr; Keras mengunduh file <code>.h5</code> berisi jutaan bobot <code>W &amp; b</code> matang hasil training di GPU!</li>
            </ul>
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#F6AEA9; padding:8px 10px; font-family:var(--font-code); font-size:10px; line-height:1.45;">
            <div><span style="color:#C5221F; font-weight:700;">weights=None:</span> <code>[0.03, -0.02, 0.01...]</code> (acak)</div>
            <div style="margin-top:3px;"><span style="color:#137333; font-weight:700;">"imagenet":</span> <code>[-1.42, 0.87, 2.15...]</code> (terlatih)</div>
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">3. PRETRAINED CNN PROYEK KITA</span>
          <div class="card-title" style="font-size:15px;">MobileNetV2 (CNN Ringan)</div>
          <div class="card-body" style="font-size:12.2px;">
            <ul>
              <li>Tetap <strong>100% keluarga CNN</strong>, dirancang hemat operasi agar cepat di Google Colab gratis maupun laptop biasa.</li>
            </ul>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px;">
            <div class="mini-box" style="padding:6px 8px; text-align:center; border-color:#A8DAB5;"><strong style="font-size:14px; color:#137333;">{pre['base_layers']}</strong><br/><span style="font-size:9.8px; color:#5F6368;">Layer Base</span></div>
            <div class="mini-box" style="padding:6px 8px; text-align:center; border-color:#A8DAB5;"><strong style="font-size:14px; color:#137333;">{pre['base_size_mb']} MB</strong><br/><span style="font-size:9.8px; color:#5F6368;">{pre['base_params']:,} param</span></div>
            <div class="mini-box" style="padding:6px 8px; text-align:center; border-color:#A8DAB5;"><strong style="font-size:14px; color:#1A73E8;">{pre['base_dw_layers']}</strong><br/><span style="font-size:9.8px; color:#5F6368;">DepthwiseConv</span></div>
            <div class="mini-box" style="padding:6px 8px; text-align:center; border-color:#A8DAB5;"><strong style="font-size:14px; color:#B06000;">{pre['base_bn_layers']}</strong><br/><span style="font-size:9.8px; color:#5F6368;">BatchNorm (Bab 4)</span></div>
          </div>
        </div>
      </div>
      <div class="callout" style="margin-top:10px;">
        <strong>Intinya:</strong> <em>Pretrained Weights</em> berisi parameter <code>W &amp; b</code> yang sudah terlatih mendeteksi tepi, warna, dan tekstur dari ImageNet — kita tinggal melatih ulang layer akhirnya untuk membedakan Anna, Elsa, Christoph, Olaf, dan Sven.
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S17 · SIM #3 HIERARKI FITUR NYATA (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-fmap-slide" data-title="2.2 Simulator #3 — Feature Map Pretrained CNN" data-notes="Alokasi waktu: 2.5 menit. Simulator #3: pilih karakter Frozen dan geser 4 kedalaman MobileNetV2 ImageNet (Conv1_relu -> block_6 -> block_13 -> out_relu) untuk melihat langsung Feature Map nyata yang dihasilkan bobot ImageNet.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.2 &middot; SIMULATOR #3 INTERAKTIF</div>
      <h2>Feature Map Pretrained CNN di <span class="hl-red">4 Kedalaman</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:flex-start;">
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368;">1. PILIH KARAKTER FROZEN:</div>
          {_ds_chips("fm", "setFmChar", "elsa")}
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368; margin-top:4px;">2. PILIH KEDALAMAN LAYER:</div>
          <div style="display:flex; flex-direction:column; gap:6px; flex:1;" id="fm-depth-cards">
            <div class="card surface sync-card" id="sc-fm-d1" onclick="setFmDepth('d1')" style="padding:8px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-blue"></div>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#1A73E8;">Kedalaman 1 &middot; <code>Conv1_relu</code> (112&times;112&times;32)</div>
              <div style="font-size:10.8px; color:#3C4043;">Menangkap <strong>tepi tajam &amp; kontras warna</strong> — bentuk figurin masih jelas.</div>
            </div>
            <div class="card surface sync-card" id="sc-fm-d2" onclick="setFmDepth('d2')" style="padding:8px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-yellow"></div>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#B06000;">Kedalaman 2 &middot; <code>block_6_expand_relu</code> (28&times;28&times;192)</div>
              <div style="font-size:10.8px; color:#3C4043;">Menggabungkan tepi jadi <strong>tekstur kain, rambut, &amp; lengkungan</strong>.</div>
            </div>
            <div class="card surface sync-card" id="sc-fm-d3" onclick="setFmDepth('d3')" style="padding:8px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-red"></div>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#C5221F;">Kedalaman 3 &middot; <code>block_13_expand_relu</code> (14&times;14&times;576)</div>
              <div style="font-size:10.8px; color:#3C4043;">Mulai aktif khusus di <strong>bagian utama objek</strong>, latar mulai meredup.</div>
            </div>
            <div class="card surface sync-card" id="sc-fm-d4" onclick="setFmDepth('d4')" style="padding:8px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-green"></div>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#137333;">Kedalaman 4 &middot; <code>out_relu</code> (7&times;7&times;1280)</div>
              <div style="font-size:10.8px; color:#3C4043;"><strong>Representasi semantik abstrak</strong> (dipakai Grad-CAM di P08!).</div>
            </div>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui green" id="fm-play-btn" onclick="toggleFmPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepFmDepth()" style="padding:5px 10px; font-size:11.5px;">&#9197; Next</button>
              <button type="button" class="btn-ui outline" onclick="resetFmSim()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="fm-badge" class="pill blue" style="font-size:10px; padding:3px 9px;">Elsa &middot; Conv1_relu (112&times;112&times;32)</span>
          </div>
          <div style="display:grid; grid-template-columns:168px 1fr; gap:12px; align-items:stretch; flex:1; min-height:0;">
            <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; gap:7px; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:10px;">
              <div style="font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#202124;">Foto Input (224&times;224)</div>
              <img id="fm-src-img" src="assets/P04/thumb_elsa.jpg" alt="Input" style="width:142px; height:142px; object-fit:cover; border-radius:9px; border:1.5px solid #4285F4;"/>
              <div id="fm-meta-txt" style="font-family:var(--font-code); font-size:9.6px; color:#5F6368; text-align:center;">Bobot: ImageNet<br/>(Belum dilatih Frozen)</div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:5px; background:#FFF; border:1.5px solid #C6DAFC; border-radius:11px; padding:8px 10px; justify-content:space-between;">
              <div style="font-family:var(--font-title); font-size:10.6px; font-weight:700; color:#1A73E8;">4 Channel Teraktif (Eksekusi Nyata MobileNetV2)</div>
              <img id="fm-grid-img" src="assets/P04/fmap_elsa_d1.png" alt="Feature Map Nyata" style="max-height:252px; width:auto; object-fit:contain; border-radius:7px;"/>
              <div id="fm-interp-txt" style="font-size:10.5px; color:#3C4043; background:#F8F9FA; border-radius:6px; padding:4px 8px; width:100%; text-align:center;">Spasial <code>112&times;112</code>: kontur tubuh &amp; gaun Elsa terlihat tajam di channel awal.</div>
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
    <section class="slide" id="sim-zs-slide" data-title="2.3 Simulator #4 — Uji Zero-Shot ImageNet" data-notes="Alokasi waktu: 1.5 menit. Simulator #4: klik tiap karakter Frozen (polos &amp; ramai) untuk melihat prediksi langsung MobileNetV2 ImageNet tanpa training. Pada polos Christoph ditebak hammer, sedangkan pada Latar Ramai Elsa ditebak table_lamp karena latar rak ikut memengaruhi classifier 1.000 kelas.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.3 &middot; SIMULATOR #4 INTERAKTIF</div>
      <h2>Uji Langsung (Zero-Shot): <span class="hl-red">Label Meleset</span>, Tapi Fitur Kaya</h2>
      <p class="subtitle">Apa yang terjadi jika Pretrained CNN ImageNet langsung menebak foto Frozen (polos &amp; ramai) <em>tanpa</em> training ulang?</p>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:flex-start;">
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368;">1. PILIH FOTO POLOS ATAU LATAR RAMAI:</div>
          {_ds_chips("zs", "setZsChar", "christoph")}
          <div style="display:flex; gap:7px;">
            <button type="button" class="btn-ui outline" id="zs-btn-elsa_ramai" onclick="setZsChar('elsa_ramai')" style="flex:1; padding:6px 8px; font-size:11px;">Elsa (Latar Ramai)</button>
            <button type="button" class="btn-ui outline" id="zs-btn-olaf_ramai" onclick="setZsChar('olaf_ramai')" style="flex:1; padding:6px 8px; font-size:11px;">Olaf (Latar Ramai)</button>
          </div>
          <div class="card tint-yellow" style="padding:10px 13px; gap:4px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#B06000;">Mengapa Labelnya Meleset?</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">
              Di dalam 1.000 kelas ImageNet <strong>tidak ada</strong> kelas <code>anna</code>, <code>elsa</code>, <code>christoph</code>, <code>olaf</code>, atau <code>sven</code>. Pada latar ramai, benda rak (meja/lampu) ikut mendominasi tebakan!
            </div>
          </div>
          <div class="card tint-green" style="padding:10px 13px; gap:4px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">Kesimpulan Penting</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42;">
              Bentuk figurin, tepi, &amp; warna sudah terekstrak jelas oleh <strong>Feature Extractor (Base)</strong> — kita hanya perlu mengganti <strong>Classifier Head 1.000 kelasnya</strong>!
            </div>
          </div>
        </div>
        <div class="card surface" style="padding:13px 16px; gap:10px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span id="zs-title" style="font-family:var(--font-title); font-size:14.2px; font-weight:700; color:#202124;">Foto Asli: Christoph (Polos)</span>
            <span id="zs-cond-pill" class="pill red" style="font-size:10px; padding:2px 9px;">1.000 Kelas ImageNet (Zero-Shot)</span>
          </div>
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:6px 10px; font-family:var(--font-code); font-size:10px; color:#3C4043; text-align:center;">
            Foto <code>224&times;224</code> &rarr; Base ImageNet (154 layer) &rarr; <strong style="color:#C5221F;">Classifier 1.000 Kelas (Belum Frozen)</strong> &rarr; Top-3
          </div>
          <div style="display:grid; grid-template-columns:162px 1fr; gap:15px; align-items:center; flex:1;">
            <img id="zs-img" src="assets/P04/thumb_christoph.jpg" alt="Zero-shot" style="width:158px; height:186px; object-fit:cover; border-radius:12px; border:2px solid #EA4335;"/>
            <div style="display:flex; flex-direction:column; gap:9px;">
              <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#5F6368;">TOP-3 TEBAKAN NYATA MOBILENETV2 IMAGENET:</div>
              <div id="zs-bars" style="display:flex; flex-direction:column; gap:8px;"></div>
              <div id="zs-explain" class="mini-box" style="background:#FFF; border-color:#DADCE0; font-size:11.6px;"></div>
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
    <section class="slide" id="sim-pca-slide" data-title="2.4 Simulator #5 — Ruang Fitur Piksel vs ImageNet" data-notes="Alokasi waktu: 1.5 menit. Simulator #5: animasikan seluruh {e5['n_points']} foto Frozen dari ruang Piksel Mentah ({e5['raw_1nn_acc']}% 1-NN) ke ruang Fitur ImageNet 1280-d ({e5['feat_1nn_acc']}% 1-NN). Tunjukkan temuan menarik: foto Polos (bulat) langsung terpisah rapi per karakter di kiri, sementara foto Ramai (segitiga) bergeser ke kanan karena fitur latar rak ikut terbaca!">
      <div class="kicker">BAB 2 &middot; TAHAP 2.4 &middot; SIMULATOR #5 INTERAKTIF</div>
      <h2>Bukti Fitur Kaya: Karakter Mengelompok <span class="hl-green">Tanpa Training!</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-pca-raw" style="padding:10px 13px; gap:4px;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12.8px; font-weight:700; color:#C5221F;">Mode 1: Piksel Mentah ({e5['raw_dim']:,}-d)</div>
            <div style="font-size:11.4px; color:#3C4043; line-height:1.38;">5 karakter saling bertumpuk karena warna latar polos vs ramai mendominasi angka piksel (varians PCA <code>{e5['raw_pca_var_pct']}%</code>).</div>
            <div style="font-family:var(--font-code); font-size:10.8px; color:#C5221F; font-weight:700;">Akurasi Tetangga Terdekat (1-NN): {e5['raw_1nn_acc']}%</div>
          </div>
          <div class="card surface sync-card" id="sc-pca-feat" style="padding:10px 13px; gap:4px;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.8px; font-weight:700; color:#137333;">Mode 2: Fitur ImageNet ({e5['feat_dim']:,}-d)</div>
            <div style="font-size:11.4px; color:#3C4043; line-height:1.38;">Lewat Base Pretrained CNN (<strong>0 epoch training!</strong>), foto <strong>Polos (&#9679;)</strong> terpisah rapi per karakter di kiri, sedangkan <strong>Ramai (&#9650;)</strong> bergeser ke kanan akibat latar rak!</div>
            <div style="font-family:var(--font-code); font-size:10.8px; color:#137333; font-weight:700;">Akurasi Tetangga Terdekat (1-NN): {e5['feat_1nn_acc']}% (+{round(e5['feat_1nn_acc']-e5['raw_1nn_acc'],1)} poin!)</div>
          </div>
          <div class="callout" style="font-size:11.4px; padding:8px 11px;">
            <strong>Kesimpulan:</strong> Fitur 1.280-d Base CNN sudah kuat memisahkan karakter — tinggal melatih <em>Head Baru</em> agar tetap fokus ke figurin meski latar ramai!
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px;">
            <div style="display:flex; gap:5px; align-items:center; flex-wrap:wrap;">
              <button type="button" class="btn-ui outline" id="pca-btn-raw" onclick="setPcaMode('raw')" style="padding:5px 9px; font-size:11px;">1. Piksel Mentah</button>
              <button type="button" class="btn-ui green" id="pca-btn-feat" onclick="setPcaMode('feat')" style="padding:5px 9px; font-size:11px;">2. Fitur 1280-d</button>
              <button type="button" class="btn-ui green" id="pca-play-btn" onclick="togglePcaAnim()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepPcaMode()" style="padding:5px 10px; font-size:11.5px;">&#9197; Next</button>
              <button type="button" class="btn-ui outline" onclick="resetPcaSim()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="pca-pill" class="pill green" style="font-size:10px; padding:2px 9px;">{e5['n_points']} Foto Frozen (PCA 2D Nyata)</span>
          </div>
          <div style="flex:1; min-height:0; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:6px; display:flex; align-items:center; justify-content:center;">
            <canvas id="pca-canvas" width="580" height="368" style="width:100%; height:100%; object-fit:contain;"></canvas>
          </div>
          <div style="display:flex; justify-content:center; gap:14px; flex-wrap:wrap; font-size:11px; font-weight:600;">
            <span><span style="display:inline-block; width:9px; height:9px; border-radius:50%; background:#EA4335;"></span> Anna</span>
            <span><span style="display:inline-block; width:9px; height:9px; border-radius:50%; background:#4285F4;"></span> Elsa</span>
            <span><span style="display:inline-block; width:9px; height:9px; border-radius:50%; background:#FBBC04;"></span> Christoph</span>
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
    <section class="slide" data-title="2.5 Layer Awal Umum, Layer Akhir Spesifik" data-notes="Alokasi waktu: 1.0 menit. Jelaskan prinsip Yosinski [CEK LINK]: fitur layer awal bersifat umum (tepi, warna, tekstur -> sangat bisa dipindah), sedangkan layer ujung spesifik tugas lama (1000 kelas ImageNet -> perlu diganti). Gunakan contoh nyata Feature Map Elsa di tiap kartu.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.5 &middot; PRINSIP TRANSFERABILITAS FITUR</div>
      <h2>Layer Awal <span class="hl-blue">Umum</span>, Layer Akhir <span class="hl-red">Spesifik Tugas</span></h2>
      <p class="subtitle">Penelitian Yosinski dkk. <code>[CEK LINK]</code> membuktikan bahwa fitur di dalam CNN tersusun dari pola visual umum hingga khusus tugas asalnya.</p>
      <div class="card surface" style="padding:14px 18px; gap:11px; flex:1; justify-content:space-between;">
        <div style="display:grid; grid-template-columns:1fr 1fr 1fr 0.95fr; gap:11px; flex:1; align-items:stretch;">
          <div class="card tint-blue" style="padding:11px 13px; gap:6px; justify-content:space-between;">
            <div class="card-top-bar bar-blue"></div>
            <span class="pill blue" style="font-size:9.8px;">LAYER AWAL (1–40)</span>
            <div class="card-title" style="font-size:14px;">Sangat Umum</div>
            <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:8px; padding:6px; display:flex; align-items:center; gap:8px;">
              <img src="assets/P04/s20_d1.png" alt="Conv1 Elsa" style="width:58px; height:58px; border-radius:6px; object-fit:cover;"/>
              <div style="font-size:10.5px; color:#3C4043; line-height:1.3;"><code>Conv1_relu</code><br/><code>112&times;112&times;32</code></div>
            </div>
            <div class="card-body" style="font-size:11.6px;">Mendeteksi tepi, sudut, &amp; warna dasar. Berguna untuk <strong>hampir semua foto</strong> nyata.</div>
            <div style="font-family:var(--font-code); font-size:10px; font-weight:700; color:#137333; background:#FFF; padding:5px 7px; border-radius:7px; text-align:center;">&#128274; SIMPAN &amp; BEKUKAN</div>
          </div>
          <div class="card tint-yellow" style="padding:11px 13px; gap:6px; justify-content:space-between;">
            <div class="card-top-bar bar-yellow"></div>
            <span class="pill yellow" style="font-size:9.8px;">LAYER TENGAH (41–120)</span>
            <div class="card-title" style="font-size:14px;">Tekstur &amp; Pola</div>
            <div style="background:#FFF; border:1px solid #FDE293; border-radius:8px; padding:6px; display:flex; align-items:center; gap:8px;">
              <img src="assets/P04/s20_d2.png" alt="Block 6 Elsa" style="width:58px; height:58px; border-radius:6px; object-fit:cover;"/>
              <div style="font-size:10.5px; color:#3C4043; line-height:1.3;"><code>block_6_relu</code><br/><code>28&times;28&times;192</code></div>
            </div>
            <div class="card-body" style="font-size:11.6px;">Lipatan gaun, pola rambut, &amp; permukaan objek. Masih sangat relevan untuk figurin!</div>
            <div style="font-family:var(--font-code); font-size:10px; font-weight:700; color:#137333; background:#FFF; padding:5px 7px; border-radius:7px; text-align:center;">&#128274; SIMPAN &amp; BEKUKAN</div>
          </div>
          <div class="card tint-green" style="padding:11px 13px; gap:6px; justify-content:space-between;">
            <div class="card-top-bar bar-green"></div>
            <span class="pill green" style="font-size:9.8px;">LAYER ATAS (121–154)</span>
            <div class="card-title" style="font-size:14px;">Bagian Objek</div>
            <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:8px; padding:6px; display:flex; align-items:center; gap:8px;">
              <img src="assets/P04/s20_d4.png" alt="Out Relu Elsa" style="width:58px; height:58px; border-radius:6px; object-fit:cover;"/>
              <div style="font-size:10.5px; color:#3C4043; line-height:1.3;"><code>out_relu</code><br/><code>7&times;7&times;1280</code></div>
            </div>
            <div class="card-body" style="font-size:11.6px;">Fitur semantik abstrak. Beku di Tahap 1, lalu boleh disesuaikan perlahan di <strong>Fine-Tuning</strong>.</div>
            <div style="font-family:var(--font-code); font-size:10px; font-weight:700; color:#B06000; background:#FFF; padding:5px 7px; border-radius:7px; text-align:center;">&#128275; SESUAIKAN (TAHAP 2)</div>
          </div>
          <div class="card tint-red" style="padding:11px 13px; gap:6px; justify-content:space-between;">
            <div class="card-top-bar bar-red"></div>
            <span class="pill red" style="font-size:9.8px;">CLASSIFIER LAMA</span>
            <div class="card-title" style="font-size:14px;">1.000 Kelas ImageNet</div>
            <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:8px; padding:7px 8px; font-family:var(--font-code); font-size:10px; color:#3C4043; line-height:1.4;">
              <span style="color:#C5221F; font-weight:700;">Lama:</span> <code>hammer</code>, <code>Band_Aid</code><br/>
              <span style="color:#137333; font-weight:700;">Baru:</span> <code>5 kelas Frozen</code>
            </div>
            <div class="card-body" style="font-size:11.6px;">Spesifik ke daftar 1.000 kelas ImageNet &mdash; tidak punya label karakter Frozen.</div>
            <div style="font-family:var(--font-code); font-size:10px; font-weight:700; color:#C5221F; background:#FFF; padding:5px 7px; border-radius:7px; text-align:center;">&#9986; LEPAS &amp; GANTI 5 KELAS</div>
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
            question_html=f"Saat uji Zero-Shot, Pretrained CNN menebak Christoph sebagai <code>{zs['christoph']['top3'][0]['label']} ({zs['christoph']['top3'][0]['prob']}%)</code>. Mengapa bobotnya tetap sangat berharga untuk proyek Frozen kita?",
            choices=[
                "A. Karena Christoph nanti akan kita beri label 'hammer' di dataset Frozen",
                "B. Karena yang salah hanya classifier 1.000 kelasnya; Feature Extractor (Base) CNN sudah memisahkan fitur 5 karakter dengan rapi",
                "C. Karena bobot ImageNet otomatis menghapus latar belakang ramai",
            ],
            correct_choice="B",
            answer_html=f"<strong>Jawaban: B.</strong> Classifier 1.000 kelas tidak mengenal Frozen, tetapi fitur 1.280 angka dari Base CNN sudah mengelompokkan 5 karakter dengan akurasi tetangga terdekat <strong>{e5['feat_1nn_acc']}%</strong> bahkan sebelum dilatih!",
            vis_q_html=f"""
              <div style="display:flex; flex-direction:column; align-items:center; gap:9px;">
                <img src="assets/P04/thumb_christoph.jpg" alt="Christoph" style="width:140px; height:140px; object-fit:cover; border-radius:12px; border:2px solid #EA4335;"/>
                <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-family:var(--font-code); font-size:11.5px; width:100%;">
                  Zero-Shot ImageNet:<br/><strong>{zs['christoph']['top3'][0]['label']}</strong> ({zs['christoph']['top3'][0]['prob']}%)
                </div>
                <div style="font-size:11.2px; color:#5F6368;">Apakah artinya Pretrained CNN ini gagal?</div>
              </div>
            """,
            vis_a_html=f"""
              <div style="display:flex; flex-direction:column; gap:8px; text-align:left; font-size:12px;">
                <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; text-align:center;">&#10003; Pisahkan Base vs Classifier Head!</div>
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;"><strong>Base / Feature Extractor (Layer 1–154):</strong> Sudah kenal tepi, warna, &amp; bentuk (1-NN klaster naik <code>{e5['raw_1nn_acc']}% &rarr; {e5['feat_1nn_acc']}%</code>).</div>
                <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;"><strong>Classifier Head Lama (1.000 kelas):</strong> Sumber tebakan meleset &rarr; dilepas dengan <code>include_top=False</code>.</div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-family:var(--font-code); text-align:center; font-size:11px;">
                  Base Beku (154 layer) + Head Baru (5 kelas)
                </div>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Pastikan peserta benar-benar menangkap perbedaan antara Base CNN (feature extractor) dan Classifier Head.",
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
            title="Transfer Learning: Feature Extraction &amp; Fine-Tuning",
            description="Membedah arsitektur Transfer Learning dari melepas classifier lama sampai Zoom-In GAP, Dropout, Dense Softmax 5, lalu membandingkan Feature Extraction vs Fine-Tuning pada data nyata.",
            footer_label=footer,
            data_title="Bab 3 — Transfer Learning: Feature Extraction &amp; Fine-Tuning",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 3 (15.0 menit): inti utama sesi P04.",
        )
    )

    # =========================================================================
    # S26 · DEFINISI & KONSEP INTI TRANSFER LEARNING (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.1 Apa Itu Transfer Learning?" data-notes="Alokasi waktu: 1.0 menit. Definisikan Transfer Learning secara lugas: memakai ulang bobot model dari tugas besar (ImageNet) sebagai titik awal untuk tugas baru (5 karakter Frozen) yang datanya terbatas.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.1 &middot; KONSEP INTI</div>
      <h2>Apa Itu <span class="hl-green">Transfer Learning</span>?</h2>
      <p class="subtitle"><strong>Transfer Learning</strong> adalah teknik memindahkan bobot hasil belajar dari tugas besar (sumber) untuk mempercepat dan meningkatkan akurasi tugas baru (target) yang datanya kecil.</p>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="card surface" style="padding:14px 17px; justify-content:space-between; gap:10px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Alur Perpindahan Pengetahuan &amp; Efisiensi Bobot</span>
            <span class="pill green" style="font-size:9.8px; padding:2px 8px;">99,72% Bobot Dipakai Ulang</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr auto 1fr; gap:10px; align-items:stretch;">
            <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:11px 12px; display:flex; flex-direction:column; gap:4px;">
              <span class="pill blue" style="font-size:9.2px; padding:2px 7px; width:fit-content;">TUGAS SUMBER</span>
              <div style="font-family:var(--font-title); font-size:14px; font-weight:700; margin-top:2px;">ImageNet</div>
              <div style="font-size:11.4px; color:#3C4043; line-height:1.4;">&gt;1,2 juta foto umum, 1.000 kelas &rarr; membentuk <code>{pre['base_params']:,}</code> bobot fitur visual yang matang.</div>
            </div>
            <div style="text-align:center; display:flex; flex-direction:column; justify-content:center; align-items:center;">
              <div style="font-size:26px; font-weight:800; color:#137333; line-height:1;">&rarr;</div>
              <div style="font-family:var(--font-code); font-size:9.2px; color:#137333; font-weight:700;">TRANSFER<br/>BOBOT</div>
            </div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:11px 12px; display:flex; flex-direction:column; gap:4px;">
              <span class="pill green" style="font-size:9.2px; padding:2px 7px; width:fit-content;">TUGAS TARGET</span>
              <div style="font-family:var(--font-title); font-size:14px; font-weight:700; margin-top:2px;">Disney Frozen</div>
              <div style="font-size:11.4px; color:#3C4043; line-height:1.4;">{n_tot} foto (<code>{sp['train']}</code> train), 5 kelas &rarr; cukup latih <code>{fe['trainable_params']:,}</code> bobot baru di Head!</div>
            </div>
          </div>
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:10px 12px; display:flex; flex-direction:column; gap:7px;">
            <div style="display:flex; justify-content:space-between; font-size:10.8px; font-weight:700; color:#202124;">
              <span>Apa Saja Fitur yang Dipindahkan ke Foto Frozen?</span>
              <span style="font-family:var(--font-code); color:#1A73E8;">Layer 1 &rarr; Layer 154</span>
            </div>
            <div style="display:grid; grid-template-columns:repeat(3, 1fr); gap:7px; font-size:10.6px; text-align:center;">
              <div style="background:#F8F9FA; border:1px solid #E0E3E7; border-radius:8px; padding:6px;"><strong style="color:#1A73E8;">Tepi &amp; Kontur</strong><br/>Batas gaun Elsa &amp; tangan</div>
              <div style="background:#F8F9FA; border:1px solid #E0E3E7; border-radius:8px; padding:6px;"><strong style="color:#B06000;">Tekstur &amp; Warna</strong><br/>Rambut kepang, bulu Sven</div>
              <div style="background:#F8F9FA; border:1px solid #E0E3E7; border-radius:8px; padding:6px;"><strong style="color:#137333;">Bentuk Bagian</strong><br/>Kepala, lengan, lekuk rok</div>
            </div>
          </div>
          <div class="callout green" style="font-size:11.8px; padding:8px 11px;">
            <strong>Mengapa Ini Bekerja?</strong> Pola visual dasar pada foto figurin sama persis dengan foto umum ImageNet, sehingga bobot ekstraksi fitur tidak perlu dipelajari ulang dari nol pada dataset kecil.
          </div>
        </div>
        <div class="card tint-blue" style="padding:14px 17px; justify-content:flex-start; gap:11px;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="width:fit-content;">3 SYARAT TRANSFER LEARNING EFEKTIF</span>
          <div style="display:flex; flex-direction:column; gap:10px; flex:1; justify-content:space-between;">
            <div class="mini-box" style="padding:10px 12px;">
              <strong style="color:#1A73E8;">1. Domain Sama (Foto RGB Kamera)</strong>
              <div style="font-size:11.3px; color:#3C4043; margin-top:3px;">Sama-sama gambar alami berbasis cahaya, tepi, &amp; 3 kanal warna RGB — tidak jauh seperti citra rontgen X-ray.</div>
            </div>
            <div class="mini-box" style="padding:10px 12px;">
              <strong style="color:#B06000;">2. Dataset Target Terbatas</strong>
              <div style="font-size:11.3px; color:#3C4043; margin-top:3px;">Dengan hanya <code>{sp['train']}</code> foto latih, melatih jutaan bobot dari nol langsung <em>overfit</em>; fitur beku melindungi generalisasi.</div>
            </div>
            <div class="mini-box" style="padding:10px 12px;">
              <strong style="color:#137333;">3. Format Input Harus Seragam</strong>
              <div style="font-size:11.3px; color:#3C4043; margin-top:3px;">Ukuran <code>224&times;224</code> dan skala piksel <code>[-1, +1]</code> wajib sama dengan kondisi saat MobileNetV2 dilatih di ImageNet.</div>
            </div>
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
    <section class="slide" id="sim-surg-slide" data-title="3.2 Simulator #6 — Rakit Base Beku + Head Baru" data-notes="Alokasi waktu: 2.5 menit. Big Sim Bab 3 (induk dari Zoom-In S25-S27): jalankan 4 tahap merakit model Transfer Learning (include_top=True -> include_top=False -> base.trainable=False -> pasang Head Baru 6.405 param).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.2 &middot; SIMULATOR #6 (INDUK ZOOM-IN S28–S30)</div>
      <h2>Rakit Model: <span class="hl-green">Lepas Head Lama, Bekukan Base, Pasang Head Baru</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-sg-0" onclick="setSurgStep(0)" style="padding:8px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#C5221F;">Tahap 1: Model Utuh ImageNet</div>
            <div style="font-size:10.8px; color:#3C4043;"><code>include_top=True</code> &rarr; total <code>{pre['full_imagenet_params']:,}</code> param berujung 1.000 kelas.</div>
          </div>
          <div class="card surface sync-card" id="sc-sg-1" onclick="setSurgStep(1)" style="padding:8px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#B06000;">Tahap 2: Lepas Classifier Head Lama</div>
            <div style="font-size:10.8px; color:#3C4043;"><code>include_top=False</code> &rarr; tersisa Base <code>154</code> layer berujung <code>7&times;7&times;1280</code>.</div>
          </div>
          <div class="card surface sync-card" id="sc-sg-2" onclick="setSurgStep(2)" style="padding:8px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#1A73E8;">Tahap 3: Bekukan Base (<code>base.trainable=False</code> &#128274;)</div>
            <div style="font-size:10.8px; color:#3C4043;"><code>{pre['base_params']:,}</code> bobot ImageNet dikunci agar tidak berubah!</div>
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
              <button type="button" class="btn-ui outline" onclick="stepSurg()" style="padding:5px 10px; font-size:11.5px;">&#9197; Next</button>
              <button type="button" class="btn-ui outline" onclick="resetSurg()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="sg-pill" class="pill green" style="font-size:10px; padding:3px 9px;">Tahap 4/4 &middot; Siap Latih Tahap 1</span>
          </div>
          <div id="sg-diagram" style="flex:1; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:12px 13px; display:flex; flex-direction:column; justify-content:space-between; gap:10px;">
            <div style="display:flex; justify-content:space-between; align-items:center; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:8px; padding:6px 10px; font-family:var(--font-code); font-size:9.8px; color:#3C4043;">
              <span>Alur Dimensi: <strong style="color:#1A73E8;">(224,224,3)</strong> &rarr; Base &rarr; <strong style="color:#1A73E8;">(7,7,1280)</strong> &rarr; <strong id="sg-out-dim" style="color:#137333;">(5,) Frozen</strong></span>
              <span id="sg-step-badge" style="color:#137333; font-weight:700;">Siap Latih ✓</span>
            </div>
            <div style="display:grid; grid-template-columns:76px 1.25fr 1fr; gap:10px; align-items:center; flex:1;">
              <div style="text-align:center;">
                <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:68px; height:68px; object-fit:cover; border-radius:9px; border:1.5px solid #4285F4;"/>
                <div style="font-family:var(--font-code); font-size:8.8px; color:#5F6368; margin-top:2px;">224&times;224&times;3</div>
              </div>
              <div id="sg-base-box" style="border-radius:11px; padding:13px 12px; border:2px solid #4285F4; background:#E8F0FE; text-align:center; transition:all 0.25s;">
                <div id="sg-base-lock" style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">&#128274; BASE PRETRAINED CNN (BEKU)</div>
                <div style="font-family:var(--font-code); font-size:10px; color:#3C4043; margin-top:3px;">154 Layer &middot; {pre['base_params']:,} param</div>
                <div style="font-family:var(--font-code); font-size:9.5px; color:#1A73E8; margin-top:3px;">Output: 7 &times; 7 &times; 1280</div>
              </div>
              <div id="sg-head-box" style="border-radius:11px; padding:11px 10px; border:2px solid #34A853; background:#E6F4EA; text-align:center; transition:all 0.25s;">
                <div id="sg-head-ttl" style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#137333;">&#10024; HEAD BARU (DILATIH)</div>
                <div id="sg-head-sub" style="font-family:var(--font-code); font-size:9.8px; color:#202124; margin-top:4px;">GAP (1280)<br/>&darr; Dropout (0.25)<br/>&darr; Dense(5, softmax)</div>
              </div>
            </div>
            <pre class="code" id="sg-code" style="font-size:10.6px; padding:9px 12px; margin:0;"></pre>
            <div id="sg-interp" class="callout green" style="font-size:11.2px; padding:7px 10px; margin:0;">
              <strong>Siap Tahap 1 (Feature Extraction):</strong> Hanya <code>6.405</code> bobot head yang belajar; <code>2.257.984</code> bobot base tetap aman!
            </div>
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
    max_top5 = max(item["val"] for item in gap_st["top5_channels"]) or 1.0
    top5_html = "".join(
        f'<div style="background:#F8F9FA; border-radius:8px; border:1px solid #E0E3E7; padding:6px 9px; display:flex; flex-direction:column; gap:3px;">'
        f'<div style="display:flex; justify-content:space-between; font-family:var(--font-code); font-size:11px;">'
        f'<strong style="color:#202124;">Channel #{item["ch"]}</strong><strong style="color:#137333;">{item["val"]:.3f}</strong></div>'
        f'<div style="height:6px; background:#E0E3E7; border-radius:999px; overflow:hidden;">'
        f'<div style="width:{round(item["val"]/max_top5*100,1)}%; height:100%; background:#34A853; border-radius:999px;"></div></div></div>'
        for item in gap_st["top5_channels"]
    )
    g7_vals = [v for r in g7 for v in r]
    g7_min, g7_max = min(g7_vals), max(g7_vals)
    slides.append(f"""
    <section class="slide" data-title="3.3 Zoom-In A — GlobalAveragePooling2D (GAP)" data-notes="Alokasi waktu: 1.5 menit. Zoom-In A dari Slide 27: bedah bagaimana GAP mengubah tensor 7x7x1280 menjadi vektor 1280 angka dengan merata-ratakan tiap peta 7x7 — contoh angka nyata Channel #{gap_st['sample_channel']} foto Elsa (rata-rata {gap_st['sample_7x7_mean']}).">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
        <div class="kicker" style="margin-bottom:0;">BAB 3 &middot; TAHAP 3.3 &middot; ZOOM-IN HEAD BARU (1/3)</div>
        <span class="pill green" style="font-size:10px; padding:2px 9px;">&#128205; Posisi di Slide 27: Layer Pertama Head Baru</span>
      </div>
      <h2>Zoom-In A: <span class="hl-blue">GlobalAveragePooling2D</span> (GAP)</h2>
      <p class="subtitle">Ujung Base MobileNetV2 mengeluarkan tensor <code>7&times;7&times;1280</code> (= <code>62.720</code> angka). GAP merata-ratakan setiap peta <code>7&times;7</code> jadi 1 angka ringkas.</p>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="card surface" style="padding:13px 16px; gap:10px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Data Nyata Elsa: Channel #{gap_st['sample_channel']} (<code>7&times;7 = 49</code> sel)</span>
            <span class="pill blue" style="font-size:10px; padding:2px 8px;">0 Parameter!</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr auto 155px; gap:12px; align-items:center; flex:1;">
            <div style="display:grid; grid-template-columns:repeat(7,1fr); gap:3px; background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:8px;">
              {"".join(grid_cells)}
            </div>
            <div style="text-align:center;">
              <div style="font-size:22px; font-weight:800; color:#1A73E8;">&rarr;</div>
              <div style="font-family:var(--font-code); font-size:9.5px; color:#5F6368;">rata-rata<br/>49 angka</div>
            </div>
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; text-align:center; padding:12px 10px; display:flex; flex-direction:column; gap:4px;">
              <div style="font-size:10.5px; color:#5F6368;">1 Nilai Ringkas</div>
              <div style="font-family:var(--font-title); font-size:26px; font-weight:700; color:#137333;">{gap_st['sample_7x7_mean']}</div>
              <div style="font-family:var(--font-code); font-size:9.4px; color:#3C4043;">Slot #{gap_st['sample_channel']} / 1.280</div>
              <div style="font-family:var(--font-code); font-size:8.6px; color:#5F6368; border-top:1px solid #C6E8CE; padding-top:4px;">Min {g7_min:.1f} &middot; Max {g7_max:.1f}</div>
            </div>
          </div>
          <div class="callout" style="font-size:11.8px; padding:8px 11px;">
            <strong>Kenapa GAP, bukan Flatten?</strong> Jika pakai <code>Flatten</code>, <code>62.720 &times; 5 = 313.605</code> param di head (rawan hafal!). Dengan <strong>GAP</strong>, head cuma butuh <code>1.280 &times; 5 + 5 = 6.405</code> param (<strong>49&times; lebih hemat</strong>)!
          </div>
        </div>
        <div class="card surface" style="padding:13px 16px; gap:8px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div class="card-title" style="font-size:13.8px; margin:0;">Top-5 Fitur Terkuat Elsa</div>
            <span class="pill green" style="font-size:9.2px; padding:2px 7px;">Dari 1.280 Slot</span>
          </div>
          <div style="display:flex; flex-direction:column; gap:6px; flex:1; justify-content:center;">
            {top5_html}
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:6px; font-family:var(--font-code); font-size:9.6px; text-align:center;">
            <div style="background:#E8F0FE; color:#1A73E8; border-radius:7px; padding:5px;"><strong>{1280 - gap_st['zero_channels']}</strong> Fitur Aktif (&gt;0)</div>
            <div style="background:#F1F3F4; color:#5F6368; border-radius:7px; padding:5px;"><strong>{gap_st['zero_channels']}</strong> Fitur Nol (=0)</div>
          </div>
          <div class="mini-box" style="background:#F8F9FA; font-size:11.2px; padding:7px 10px;">
            1.280 angka ringkas inilah profil fitur Elsa yang langsung dibaca <code>Dense(5)</code> tanpa peduli posisi geser kiri/kanan.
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
    <section class="slide" data-title="3.4 Zoom-In B — Dropout (Pencegah Hafalan)" data-notes="Alokasi waktu: 1.0 menit. Zoom-In B dari Slide 27: Dropout(0.25) mematikan 25% sinyal acak hanya saat training agar model tidak bergantung pada 1-2 fitur saja di dataset kecil.">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
        <div class="kicker" style="margin-bottom:0;">BAB 3 &middot; TAHAP 3.4 &middot; ZOOM-IN HEAD BARU (2/3)</div>
        <span class="pill green" style="font-size:10px; padding:2px 9px;">&#128205; Posisi di Slide 27: Layer Kedua Head Baru</span>
      </div>
      <h2>Zoom-In B: <span class="hl-yellow">Dropout(0.25)</span> — Mencegah Menghafal Data Kecil</h2>
      <p class="subtitle">Saat hanya punya <code>{sp['train']}</code> foto latih, head mudah mengalami <em>overfitting</em> jika hanya bergantung pada segelintir fitur (mis. warna latar). Dropout memaksanya memakai banyak fitur sekaligus.</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-yellow" style="padding:14px 17px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-yellow"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill yellow">SAAT TRAINING (training=True)</span>
            <span style="font-family:var(--font-code); font-size:10px; font-weight:700; color:#B06000;">Acak tiap batch</span>
          </div>
          <div class="card-title" style="font-size:15px; margin:0;">25% Fitur Dimatikan Acak Tiap Batch</div>
          <svg viewBox="0 0 400 165" style="width:100%; flex:1; min-height:135px; max-height:175px; background:#FFF; border:1px solid #FDE293; border-radius:10px;">
            <g font-family="Roboto Mono" font-size="9.5" text-anchor="middle">
              <circle cx="48" cy="48" r="20" fill="#4285F4"/><text x="48" y="45" fill="#FFF" font-weight="700">f1</text><text x="48" y="57" fill="#E8F0FE" font-size="7.5">Gaun</text>
              <circle cx="124" cy="48" r="20" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.8" stroke-dasharray="3,2"/><text x="124" y="45" fill="#C5221F" font-weight="700">OFF</text><text x="124" y="57" fill="#C5221F" font-size="7.5">0.0</text>
              <circle cx="200" cy="48" r="20" fill="#4285F4"/><text x="200" y="45" fill="#FFF" font-weight="700">f3</text><text x="200" y="57" fill="#E8F0FE" font-size="7.5">Rambut</text>
              <circle cx="276" cy="48" r="20" fill="#4285F4"/><text x="276" y="45" fill="#FFF" font-weight="700">f4</text><text x="276" y="57" fill="#E8F0FE" font-size="7.5">Wajah</text>
              <circle cx="352" cy="48" r="20" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.8" stroke-dasharray="3,2"/><text x="352" y="45" fill="#C5221F" font-weight="700">OFF</text><text x="352" y="57" fill="#C5221F" font-size="7.5">0.0</text>
              <line x1="48" y1="68" x2="200" y2="122" stroke="#4285F4" stroke-width="2"/>
              <line x1="200" y1="68" x2="200" y2="122" stroke="#4285F4" stroke-width="2"/>
              <line x1="276" y1="68" x2="200" y2="122" stroke="#4285F4" stroke-width="2"/>
              <rect x="130" y="122" width="140" height="28" rx="9" fill="#137333"/><text x="200" y="140" fill="#FFF" font-weight="700" font-size="11">Dense(5, softmax)</text>
            </g>
          </svg>
          <div class="mini-box" style="background:#FFF; font-size:11.6px; padding:8px 10px;">
            <strong>Anti-Hafalan:</strong> Model dipaksa mengenali Elsa dari <strong>banyak ciri sekaligus</strong>. Rate ideal = <code>0.2–0.3</code> (jika terlalu ekstrem mis. <code>0.8</code>, sinyal belajar habis).
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 17px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill green">SAAT EVALUASI / PREDIKSI (training=False)</span>
            <span style="font-family:var(--font-code); font-size:10px; font-weight:700; color:#137333;">0 Parameter!</span>
          </div>
          <div class="card-title" style="font-size:15px; margin:0;">100% Fitur Aktif Kembali (Konsisten)</div>
          <svg viewBox="0 0 400 165" style="width:100%; flex:1; min-height:135px; max-height:175px; background:#FFF; border:1px solid #A8DAB5; border-radius:10px;">
            <g font-family="Roboto Mono" font-size="9.5" text-anchor="middle">
              <circle cx="48" cy="48" r="20" fill="#34A853"/><text x="48" y="45" fill="#FFF" font-weight="700">f1</text><text x="48" y="57" fill="#E6F4EA" font-size="7.5">Gaun</text>
              <circle cx="124" cy="48" r="20" fill="#34A853"/><text x="124" y="45" fill="#FFF" font-weight="700">f2</text><text x="124" y="57" fill="#E6F4EA" font-size="7.5">Tepi</text>
              <circle cx="200" cy="48" r="20" fill="#34A853"/><text x="200" y="45" fill="#FFF" font-weight="700">f3</text><text x="200" y="57" fill="#E6F4EA" font-size="7.5">Rambut</text>
              <circle cx="276" cy="48" r="20" fill="#34A853"/><text x="276" y="45" fill="#FFF" font-weight="700">f4</text><text x="276" y="57" fill="#E6F4EA" font-size="7.5">Wajah</text>
              <circle cx="352" cy="48" r="20" fill="#34A853"/><text x="352" y="45" fill="#FFF" font-weight="700">f5</text><text x="352" y="57" fill="#E6F4EA" font-size="7.5">Warna</text>
              <line x1="48" y1="68" x2="200" y2="122" stroke="#34A853" stroke-width="2"/>
              <line x1="124" y1="68" x2="200" y2="122" stroke="#34A853" stroke-width="2"/>
              <line x1="200" y1="68" x2="200" y2="122" stroke="#34A853" stroke-width="2"/>
              <line x1="276" y1="68" x2="200" y2="122" stroke="#34A853" stroke-width="2"/>
              <line x1="352" y1="68" x2="200" y2="122" stroke="#34A853" stroke-width="2"/>
              <rect x="130" y="122" width="140" height="28" rx="9" fill="#137333"/><text x="200" y="140" fill="#FFF" font-weight="700" font-size="11">Dense(5, softmax)</text>
            </g>
          </svg>
          <div class="mini-box" style="background:#FFF; font-size:11.6px; padding:8px 10px;">
            <strong>Deterministik:</strong> Keras otomatis mematikan Dropout saat <code>model.evaluate()</code> &amp; <code>model.predict()</code>, sehingga prediksi foto yang sama selalu konsisten.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S27 · ZOOM-IN C: DENSE SOFTMAX 5 (1.5m)
    # =========================================================================
    elsa_idx = d["classes"].index("elsa")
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
    <section class="slide" data-title="3.5 Zoom-In C — Dense Softmax 5 (6.405 Param)" data-notes="Alokasi waktu: 1.5 menit. Zoom-In C dari Slide 27: sambungkan kembali ke ilmu P02! Dense(5, activation='softmax') mengambil 1.280 fitur dari GAP, memakai 1.280x5 + 5 = 6.405 parameter, dan mengeluarkan probabilitas 5 karakter Frozen (Elsa {elsa_fe_probs[elsa_idx]:.1f}%).">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:2px;">
        <div class="kicker" style="margin-bottom:0;">BAB 3 &middot; TAHAP 3.5 &middot; ZOOM-IN HEAD BARU (3/3)</div>
        <span class="pill green" style="font-size:10px; padding:2px 9px;">&#128205; Posisi di Slide 27: Layer Ujung Output</span>
      </div>
      <h2>Zoom-In C: <span class="hl-green">Dense(5, Softmax)</span> — 6.405 Parameter Saja!</h2>
      <p class="subtitle">Persis seperti P02, hanya saja inputnya bukan lagi piksel mentah <code>150.528</code> angka — melainkan <code>1.280</code> fitur matang dari Pretrained CNN!</p>
      <div class="split-40-60" style="align-items:stretch; gap:16px;">
        <div class="card tint-blue" style="padding:14px 17px; justify-content:space-between; gap:9px;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="width:fit-content;">HITUNGAN PARAMETER HEAD</span>
          <div class="formula-box" style="background:#FFF; font-size:13.8px; padding:10px;">
            (1.280 &times; 5) + 5 Bias = <strong style="color:#137333;">{fe['trainable_params']:,}</strong>
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:8px 10px; font-family:var(--font-code); font-size:9.6px; display:flex; flex-direction:column; gap:3.5px;">
            <div style="font-weight:700; color:#1A73E8; margin-bottom:2px;">Rincian per Neuron Keluaran:</div>
            <div style="display:flex; justify-content:space-between;"><span>Neuron Anna</span><strong>1.280 W + 1 b = 1.281</strong></div>
            <div style="display:flex; justify-content:space-between;"><span>Neuron Christoph</span><strong>1.280 W + 1 b = 1.281</strong></div>
            <div style="display:flex; justify-content:space-between; color:#137333;"><span>Neuron Elsa</span><strong>1.280 W + 1 b = 1.281</strong></div>
            <div style="display:flex; justify-content:space-between;"><span>Neuron Olaf &amp; Sven (&times;2)</span><strong>2 &times; 1.281 = 2.562</strong></div>
          </div>
          <div class="card-body" style="font-size:12px;">
            <ul>
              <li>Hanya <strong>{round(fe['trainable_params']/fe['total_params']*100, 2)}%</strong> dari total model yang dilatih di Tahap 1!</li>
              <li>Karena super ringan, <code>{sp['train']}</code> foto latih sudah cukup tanpa cepat <em>overfit</em>.</li>
            </ul>
          </div>
        </div>
        <div class="card surface" style="padding:14px 17px; justify-content:space-between; gap:10px;">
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
            <strong>Bandingkan dengan Slide 13:</strong> CNN dari nol masih ragu ~20%, sedangkan Head <code>6.405</code> param di atas fitur ImageNet langsung yakin menebak <strong>Elsa ({elsa_fe_probs[elsa_idx]:.1f}%)</strong>!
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
              <div style="display:flex; flex-direction:column; gap:8px; width:100%; height:100%; justify-content:space-between;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                  <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Arsitektur Target: 8 Kelas</span>
                  <span class="pill blue" style="font-size:9.5px; padding:2px 8px;">Base Beku &#128274;</span>
                </div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-family:var(--font-code); font-size:11px; padding:10px;">
                  <div><strong>MobileNetV2 Base</strong> (154 layer)</div>
                  <div style="color:#1A73E8; margin-top:2px;">&#128274; 2.257.984 param &rarr; <strong>trainable = False</strong></div>
                </div>
                <div style="text-align:center; font-family:var(--font-code); font-size:10.5px; color:#5F6368;">&darr; Output 7&times;7&times;1280 &darr;</div>
                <div class="mini-box" style="background:#F8F9FA; border-color:#DADCE0; font-family:var(--font-code); font-size:10.8px; padding:8px 10px; display:flex; justify-content:space-between;">
                  <span>GlobalAveragePooling2D &rarr; <strong>1.280</strong> fitur</span>
                  <span style="color:#5F6368;">0 param</span>
                </div>
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-family:var(--font-code); font-size:11.5px; padding:10px; text-align:center;">
                  &#9998; <strong>Dense(8, activation='softmax')</strong><br/>
                  <span style="color:#137333; font-weight:700;">Trainable Params = ?</span>
                </div>
              </div>
            """,
            vis_a_html="""
              <div style="display:flex; flex-direction:column; gap:9px; width:100%; height:100%; justify-content:space-between;">
                <span class="pill green" style="width:fit-content; font-size:10px;">&#10003; RINCIAN PERHITUNGAN</span>
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-family:var(--font-code); font-size:11.6px; padding:11px; text-align:left; line-height:1.6;">
                  <div>Bobot (W) = 1.280 fitur &times; 8 kelas = <strong>10.240</strong></div>
                  <div>Bias (b)&nbsp;&nbsp;= 1 bias &times; 8 kelas &nbsp;&nbsp;&nbsp;&nbsp;= <strong>8</strong></div>
                  <div style="border-top:1px solid #A8DAB5; margin-top:4px; padding-top:4px; color:#137333;"><strong>Total Trainable = 10.248 parameter</strong></div>
                </div>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:7px; font-family:var(--font-code); font-size:10px; text-align:center;">
                  <div style="background:#F1F3F4; border-radius:8px; padding:7px;"><strong>GAP + Dropout</strong><br/>0 param</div>
                  <div style="background:#E8F0FE; border-radius:8px; padding:7px; color:#1A73E8;"><strong>Base Beku</strong><br/>2.257.984 (tak dilatih)</div>
                </div>
              </div>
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
            <div style="font-size:11.4px; color:#3C4043;">Setelah head matang, buka <strong>sebagian layer atas</strong> dengan <strong>LR sangat kecil</strong> (<code>2e-5</code>) agar bobot ImageNet menyesuaikan perlahan tanpa merusak fitur dasar!</div>
          </div>
          <div class="card tint-red sync-card" id="sc-ft-all" style="padding:10px 13px; gap:4px;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F;">Risiko Membuka Semua (N = 154)</div>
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
            <div class="kpi-mini"><div class="k-num" id="ft-k-pct" style="font-size:15px; color:#1A73E8;">0%</div><div class="k-lbl">% Bobot Dilatih</div></div>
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
    <section class="slide" data-title="3.7 Kapan Transfer Learning Efektif? (Matriks 2×2)" data-notes="Alokasi waktu: 1.0 menit. Tunjukkan matriks 2x2 Ukuran Dataset x Kemiripan dengan ImageNet. Tandai posisi proyek Frozen ({n_tot} foto nyata -> Data Kecil + Mirip ImageNet -> Feature Extraction lalu Fine-Tuning tipis).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.7 &middot; PANDUAN STRATEGI</div>
      <h2>Kapan Transfer Learning Efektif? <span class="hl-green">Matriks 2&times;2</span></h2>
      <p class="subtitle">Tidak semua masalah memakai strategi sama. Pilih berdasarkan <strong>ukuran dataset</strong> dan <strong>kemiripan dengan ImageNet</strong>.</p>
      <div style="display:grid; grid-template-columns:110px 1fr 1fr; grid-template-rows:34px 1fr 1fr; gap:10px; flex:1; min-height:0; align-items:stretch;">
        <div></div>
        <div style="background:#E6F4EA; border:1px solid #A8DAB5; border-radius:9px; display:grid; place-items:center; font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333;">Mirip ImageNet (Foto Kamera Nyata)</div>
        <div style="background:#FCE8E6; border:1px solid #F6AEA9; border-radius:9px; display:grid; place-items:center; font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#C5221F;">Berbeda dari ImageNet (Rontgen, Satelit, Mikroskop)</div>

        <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:9px; display:grid; place-items:center; text-align:center; font-family:var(--font-title); font-size:12px; font-weight:700; color:#1A73E8; padding:6px;">Data Kecil<br/><span style="font-weight:500; font-size:10.5px;">(&lt; 1.000 foto)</span></div>
        <div class="card tint-green" style="padding:13px 15px; border:2.5px solid #34A853; gap:8px; justify-content:flex-start;">
          <span class="pill green" style="font-size:10px; width:fit-content;">&#9733; POSISI PROYEK FROZEN ({n_tot} FOTO &middot; {sp['train']} TRAIN)</span>
          <div class="card-title" style="font-size:15.2px; margin:0;">Feature Extraction &rarr; Fine-Tuning Tipis</div>
          <div style="font-size:12px; color:#3C4043; line-height:1.45;">Bekukan seluruh base, latih head baru dulu; lalu buka sedikit layer atas dengan LR kecil (<code>2e-5</code>).</div>
          <div style="margin-top:auto; font-size:11px; background:#FFF; border:1px solid #A8DAB5; border-radius:8px; padding:6px 9px; color:#137333;">
            <strong>Alasan:</strong> Foto figurin mirip foto ImageNet, tapi datanya kecil &rarr; aman dari <em>overfit</em>.
          </div>
        </div>
        <div class="card tint-yellow" style="padding:13px 15px; gap:8px; justify-content:flex-start;">
          <span class="pill yellow" style="font-size:10px; width:fit-content;">HATI-HATI OVERFITTING</span>
          <div class="card-title" style="font-size:15.2px; margin:0;">Pakai Layer Awal Saja + Augmentasi Kuat</div>
          <div style="font-size:12px; color:#3C4043; line-height:1.45;">Fitur ujung ImageNet kurang cocok, tetapi fitur tepi/tekstur di layer awal masih berguna. Jangan buka terlalu banyak layer.</div>
          <div style="margin-top:auto; font-size:11px; background:#FFF; border:1px solid #FDE293; border-radius:8px; padding:6px 9px; color:#B06000;">
            <strong>Contoh:</strong> Dataset foto X-ray paru atau sel mikroskop berjumlah ratusan gambar.
          </div>
        </div>

        <div style="background:#F1F3F4; border:1px solid #DADCE0; border-radius:9px; display:grid; place-items:center; text-align:center; font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124; padding:6px;">Data Besar<br/><span style="font-weight:500; font-size:10.5px;">(&gt; 10.000 foto)</span></div>
        <div class="card surface" style="padding:13px 15px; gap:8px; justify-content:flex-start;">
          <span class="pill blue" style="font-size:10px; width:fit-content;">PALING IDEAL</span>
          <div class="card-title" style="font-size:15.2px; margin:0;">Fine-Tuning Lebih Dalam</div>
          <div style="font-size:12px; color:#3C4043; line-height:1.45;">Data cukup banyak untuk menyesuaikan sebagian besar layer tanpa cepat <em>overfit</em>, sambil tetap mulai lebih cepat daripada bobot acak.</div>
          <div style="margin-top:auto; font-size:11px; background:#FFF; border:1px solid #DADCE0; border-radius:8px; padding:6px 9px; color:#1A73E8;">
            <strong>Contoh:</strong> Klasifikasi ribuan produk katalog ritel atau ragam satwa liar.
          </div>
        </div>
        <div class="card surface" style="padding:13px 15px; gap:8px; justify-content:flex-start;">
          <span class="pill red" style="font-size:10px; width:fit-content;">DOMAIN KHUSUS</span>
          <div class="card-title" style="font-size:15.2px; margin:0;">Fine-Tuning Penuh / Latih dari Nol</div>
          <div style="font-size:12px; color:#3C4043; line-height:1.45;">Karena data besar dan bentuk citra sangat berbeda, model bisa dilatih menyeluruh (bobot pretrained tetap mempercepat awal).</div>
          <div style="margin-top:auto; font-size:11px; background:#FFF; border:1px solid #DADCE0; border-radius:8px; padding:6px 9px; color:#5F6368;">
            <strong>Contoh:</strong> Foto satelit multispektral ratusan ribu citra atau MRI medis 3D.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S31 · SIM #8 BALAPAN TRAINING NYATA (2.5m)
    # =========================================================================
    ft_note = "akurasi naik lagi!" if ft["final_val_acc"] > fe["final_val_acc"] else f"akurasi bertahan di {ft['final_val_acc']}% &amp; fitur atas makin halus!"
    slides.append(f"""
    <section class="slide" id="sim-race-slide" data-title="3.8 Simulator #8 — Balapan Training Nyata Frozen v1" data-notes="Alokasi waktu: 2.5 menit. Simulator #8: jalankan balapan kurva validasi nyata (split sementara {sp['train']} train / {sp['val']} val, test set dikunci P08): CNN Klasik Dari Nol ({scr['final_val_acc']}%) vs Feature Extraction ({fe['final_val_acc']}%) vs Fine-Tuning ({ft['final_val_acc']}%).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.8 &middot; SIMULATOR #8 INTERAKTIF (EKSPERIMEN NYATA)</div>
      <h2>Balapan Kurva Nyata: <span class="hl-red">From Scratch</span> vs <span class="hl-green">Transfer Learning</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card tint-red sync-card" id="sc-rc-scr" onclick="setRaceMode('scratch')" style="padding:9.5px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <strong style="font-size:12.2px; color:#C5221F;">1. CNN Klasik (Dari Nol)</strong>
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
            <div style="font-size:11px; color:#3C4043;">Buka 30 layer atas, <code>LR=2e-5</code> &middot; 6 epoch ({ft['train_time_sec']} dtk) &rarr; {ft_note}</div>
          </div>
          <div class="callout" style="font-size:11.2px; padding:7px 10px;">
            <strong>Split Sementara P04:</strong> <code>{sp['train']}</code> Train / <code>{sp['val']}</code> Val (group per <code>sesi_foto</code>). <strong>{sp['locked_test_p08']} Test</strong> dikunci untuk P08.
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui green" id="rc-play-btn" onclick="toggleRacePlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepRace()" style="padding:5px 10px; font-size:11.5px;">&#9197; Next</button>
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
            kicker="BAB 4 &middot; KONFIGURASI TRAINING &amp; KEPUTUSAN MODEL",
            title="Penskalaan Input, BatchNorm &amp; Simulasi End-to-End",
            description="Aturan wajib preprocess_input [-1, +1] dan training=False pada BatchNormalization, ringkasan keputusan pemilihan model, serta simulasi pelatihan Transfer Learning.",
            footer_label=footer,
            data_title="Bab 4 — Penskalaan Input, BatchNorm &amp; Simulasi End-to-End",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 4 (9.5 menit): aturan penskalaan preprocess_input [-1,+1], kunci BatchNorm training=False, template keputusan proyek, dan Ultimate Simulator.",
        )
    )

    # =========================================================================
    # S33 · SIM #9 LAB PREPROCESS_INPUT (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-prep-slide" data-title="4.1 Simulator #9 — Penskalaan Input: preprocess_input [-1, +1]" data-notes="Alokasi waktu: 2.5 menit. Simulator #9: uji nyata model terlatih kita pada 3 skala input: [-1,+1] benar ({prep['m11']['val_acc']}%), [0,+1] salah ({prep['01']['val_acc']}%), dan [0,255] mentah ({prep['255']['val_acc']}%).">
      <div class="kicker">BAB 4 &middot; TAHAP 4.1 &middot; SIMULATOR #9 INTERAKTIF</div>
      <h2>Penskalaan Input: Wajib <span class="hl-red"><code>preprocess_input</code></span> (<code>[-1, +1]</code>)</h2>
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
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Uji Nyata Foto Elsa pada Model Terlatih</span>
            <div style="display:flex; align-items:center; gap:6px;">
              <span id="pr-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Skala: [-1, +1]</span>
              <button type="button" class="btn-ui outline" onclick="resetPrepSim()" style="padding:4px 9px; font-size:11px;">&#8634; Reset</button>
            </div>
          </div>
          <div class="kpi-strip" style="grid-template-columns:repeat(4,1fr);">
            <div class="kpi-mini"><div class="k-num" id="pr-k-min" style="font-size:15px;">{prep['m11']['elsa']['min']}</div><div class="k-lbl">Piksel Min</div></div>
            <div class="kpi-mini"><div class="k-num" id="pr-k-mean" style="font-size:15px;">{prep['m11']['elsa']['mean']}</div><div class="k-lbl">Rata-rata</div></div>
            <div class="kpi-mini"><div class="k-num" id="pr-k-max" style="font-size:15px;">{prep['m11']['elsa']['max']}</div><div class="k-lbl">Piksel Max</div></div>
            <div class="kpi-mini"><div class="k-num" id="pr-k-acc" style="font-size:15px; color:#137333;">{prep['m11']['val_acc']}%</div><div class="k-lbl">Val Acc Nyata</div></div>
          </div>
          <div style="display:flex; flex-direction:column; gap:10px; flex:1; justify-content:space-between; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:11px 13px;">
            <div style="display:grid; grid-template-columns:126px 1fr; gap:14px; align-items:center; flex:1;">
              <div style="text-align:center;">
                <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:108px; height:108px; object-fit:cover; border-radius:10px; border:2px solid #34A853;" id="pr-img"/>
                <div id="pr-pred-lbl" style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#137333; margin-top:4px;">Tebak: elsa</div>
              </div>
              <div id="pr-bars" style="display:flex; flex-direction:column; gap:7px;"></div>
            </div>
            <div id="pr-scale-strip" style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:9px; padding:8px 10px; font-size:10.6px; color:#3C4043;"></div>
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
    <section class="slide" data-title="4.2 BatchNormalization — Wajib training=False" data-notes="Alokasi waktu: 2.0 menit. Jelaskan aturan BatchNormalization: MobileNetV2 punya {pre['base_bn_layers']} layer BatchNormalization. Saat fine-tuning (base.trainable=True), jika lupa memanggil base_model(x, training=False), statistik ImageNet tertimpa batch kecil (distorsi fitur nyata {feat_diff}%!).">
      <div class="kicker">BAB 4 &middot; TAHAP 4.2 &middot; ATURAN BATCHNORMALIZATION</div>
      <h2>BatchNormalization: Wajib <code>base_model(x, <span class="hl-red">training=False</span>)</code></h2>
      <p class="subtitle">Di dalam badan MobileNetV2 terdapat <strong>{pre['base_bn_layers']} layer BatchNormalization</strong> yang menyimpan statistik rata-rata &amp; ragam dari jutaan foto ImageNet.</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-red" style="padding:14px 17px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <span class="pill red">&#10005; JIKA LUPA (training=True saat Fine-Tuning)</span>
            <div class="card-title" style="font-size:15px; margin-top:7px;">Statistik ImageNet Tertimpa Batch Kecil!</div>
          </div>
          <div class="card-body" style="font-size:12.3px;">
            <ul>
              <li>Begitu <code>base.trainable = True</code> di Tahap 2, BatchNorm menghitung ulang rata-rata &amp; variasi hanya dari <code>batch</code> kecil (4–16 foto Frozen).</li>
              <li>Akibatnya seluruh angka internal fitur ikut bergeser liar dan prediksi langsung ambruk.</li>
            </ul>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px;">
            <div class="kpi-mini" style="background:#FFF; border-color:#F6AEA9;"><div class="k-num" style="font-size:14.5px; color:#C5221F;">+{feat_diff}%</div><div class="k-lbl">Distorsi <code>out_relu</code></div></div>
            <div class="kpi-mini" style="background:#FFF; border-color:#F6AEA9;"><div class="k-num" style="font-size:14.5px; color:#C5221F;">{bn['val_acc_training_true_bs4']}%</div><div class="k-lbl">Val Acc (bs=4)</div></div>
            <div class="kpi-mini" style="background:#FFF; border-color:#F6AEA9;"><div class="k-num" style="font-size:14.5px; color:#C5221F;">{bn['mean_prob_drift_bs4_pp']} pp</div><div class="k-lbl">Drift Probabilitas</div></div>
          </div>
          <pre class="code" style="font-size:10.8px; padding:8px 11px; margin:0;"># SALAH saat fine-tuning:
x = base_model(x)  # default ikut mode training=True!</pre>
        </div>
        <div class="card tint-green" style="padding:14px 17px; gap:10px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">&#10003; CARA BENAR (Resep Resmi TensorFlow/Keras)</span>
            <div class="card-title" style="font-size:15px; margin-top:7px;">Kunci Mode Inferensi pada Base</div>
          </div>
          <div class="card-body" style="font-size:12.3px;">
            <ul>
              <li>Memanggil <code>base_model(x, training=False)</code> menjaga seluruh <strong>{pre['base_bn_layers']} layer BatchNorm</strong> tetap memakai statistik stabil ImageNet.</li>
              <li>Layer <code>Conv2D</code> atas yang dibuka tetap menerima gradien, tanpa merusak skala fitur!</li>
            </ul>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px;">
            <div class="kpi-mini" style="background:#FFF; border-color:#A8DAB5;"><div class="k-num" style="font-size:14.5px; color:#137333;">{pre['base_bn_layers']} BN</div><div class="k-lbl">Statistik Terkunci</div></div>
            <div class="kpi-mini" style="background:#FFF; border-color:#A8DAB5;"><div class="k-num" style="font-size:14.5px; color:#137333;">{bn['val_acc_training_false']}%</div><div class="k-lbl">Val Acc Nyata</div></div>
            <div class="kpi-mini" style="background:#FFF; border-color:#A8DAB5;"><div class="k-num" style="font-size:14.5px; color:#137333;">Tahap 1 &amp; 2</div><div class="k-lbl">Wajib Dipasang</div></div>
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
          <table class="io-table" style="font-size:11.5px;">
            <thead>
              <tr><th style="padding:7px 10px;">Pendekatan</th><th style="padding:7px 10px;">Param Dilatih</th><th style="padding:7px 10px;">Val Acc</th><th style="padding:7px 10px;">Waktu</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>CNN Klasik</strong> (Dari Nol)</td><td><code>{scr['trainable_params']:,}</code></td><td style="color:#C5221F; font-weight:700;">{scr['final_val_acc']}%</td><td>{scr['train_time_sec']} dtk</td></tr>
              <tr><td><strong>Pretrained CNN</strong> (Tahap 1 Beku)</td><td><code>{fe['trainable_params']:,}</code></td><td style="color:#1A73E8; font-weight:700;">{fe['final_val_acc']}%</td><td>{fe['train_time_sec']} dtk</td></tr>
              <tr style="background:#E6F4EA;"><td><strong>Pretrained CNN &#9733;</strong> (+ Fine-Tune)</td><td><code>{ft['trainable_params']:,}</code></td><td style="color:#137333; font-weight:700;">{ft['final_val_acc']}%</td><td>+{ft['train_time_sec']} dtk</td></tr>
            </tbody>
          </table>
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:10px 12px; display:flex; flex-direction:column; gap:7px;">
            <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#202124;">Perbandingan Visual Val Acc (Lonjakan Transfer Learning)</div>
            <div class="prob-row" style="grid-template-columns:130px 1fr 56px; font-size:11px;"><span>CNN Dari Nol</span><div class="prob-track" style="height:13px;"><div class="prob-fill" style="width:{scr['final_val_acc']}%; background:#EA4335;"></div></div><strong style="color:#C5221F; text-align:right;">{scr['final_val_acc']}%</strong></div>
            <div class="prob-row" style="grid-template-columns:130px 1fr 56px; font-size:11px;"><span>Tahap 1 (Base Beku)</span><div class="prob-track" style="height:13px;"><div class="prob-fill" style="width:{fe['final_val_acc']}%; background:#4285F4;"></div></div><strong style="color:#1A73E8; text-align:right;">{fe['final_val_acc']}%</strong></div>
            <div class="prob-row" style="grid-template-columns:130px 1fr 56px; font-size:11px;"><span>Tahap 2 (+ Fine-Tune)</span><div class="prob-track" style="height:13px;"><div class="prob-fill" style="width:{ft['final_val_acc']}%; background:#34A853;"></div></div><strong style="color:#137333; text-align:right;">{ft['final_val_acc']}%</strong></div>
          </div>
          <div class="callout yellow" style="font-size:11.3px; padding:7px 11px;">
            <strong>Kejujuran Metodologi:</strong> Angka di atas memakai split sementara (<code>{sp['train']}</code> train / <code>{sp['val']}</code> val polos). Evaluasi resmi polos vs ramai memakai split final P05 dan <strong>1&times; uji test set di P08</strong>.
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; gap:9px; justify-content:space-between;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">KERANGKA PARAGRAF BAB METODE</span>
            <div class="card-title" style="font-size:14.2px; margin-top:6px;">Lengkapi Sendiri di Hands-On L6</div>
          </div>
          <div class="mini-box" style="font-size:11.5px; line-height:1.5; background:#FFF; border-color:#A8DAB5; padding:10px 12px;">
            &ldquo;Karena dataset proyek berisi <code>[jumlah foto]</code> foto (tergolong kecil), melatih CNN dari nol hanya mencapai akurasi validasi <code>[X%]</code>. Oleh karena itu, penelitian ini menggunakan <strong>Transfer Learning</strong> berbasis Pretrained CNN (MobileNetV2 berbobot ImageNet, <code>{pre['base_size_mb']} MB</code>) dengan strategi 2 tahap: <code>[Tahap 1 ...]</code> lalu <code>[Tahap 2 ...]</code>, dengan <code>preprocess_input [-1, +1]</code> dan <code>training=False</code>.&rdquo;
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:9px 11px; font-size:11px; color:#202124; display:flex; flex-direction:column; gap:4px;">
            <strong style="color:#137333;">3 Angka Wajib dari Hasil Eksekusi Sendiri:</strong>
            <span>1. Total &amp; split latih dataset nyata (<code>{n_tot}</code> foto &middot; <code>{sp['train']}</code> train).</span>
            <span>2. Selisih Val Acc CNN dari nol vs Transfer Learning dari tabel CSV.</span>
            <span>3. Parameter Head (<code>{fe['trainable_params']:,}</code>) + pengaman <code>[-1,+1]</code> &amp; <code>training=False</code>.</span>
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
            <button type="button" class="btn-ui green" id="ult-play-btn" onclick="toggleUltPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
            <button type="button" class="btn-ui outline" onclick="stepUltStage()" style="padding:5px 10px; font-size:11.5px;">&#9197; Next</button>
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
