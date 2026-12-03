"""Interactive HTML Deck Builder for P04: Arsitektur CNN & Transfer Learning (47 Slides · 120.0 Min).

Follows `docs/PLAN.md` (P7 -> portal P04) & `docs/STANDAR_MATERI.md`:
- 4 Simulators:
  1. Model Comparator & MobileNetV2 Anatomy (MobileNetV2 vs ResNet50 vs EfficientNetB0)
  2. Transfer Learning 2-Stage Lab (From Scratch vs Feature Extraction Base Beku vs Fine-Tuning)
  3. Critical Pitfall Lab (`preprocess_input [-1,+1]` vs `[0..255]` & `BatchNorm training=False`)
  4. Interactive Model Selection Criteria Matrix (Colab & Small Dataset Scorer)
- Exact 120.0 minutes, zero dates, zero legacy P9-P13 codes, full PDF/PPTX expanders.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import (  # noqa: E402
    make_agenda_goals_slide,
    make_closing_slide,
    make_cover_roadmap_slide,
    make_divider_slide,
    make_glossary_slide,
    make_handson_step_slide,
    make_qa_slide,
    make_references_slide,
    make_summary_3pillars_slide,
    write_deck_html,
)
from core.registry import get_session  # noqa: E402

SESSION = get_session("P04")
FOOTER = SESSION.short_title
ASSETS_DIR = SESSION.assets_dir

EXTRA_CSS = """
    .sim-bar .btn-ui { padding: 4.5px 9.5px; font-size: 10.6px; border-radius: 9px; }
    .kpi-row { display: inline-flex; gap: 6px; align-items: center; margin-left: auto; flex-wrap: nowrap; }
    .kpi-chip { background: #F1F3F4; border: 1.2px solid #DADCE0; border-radius: 999px; padding: 3px 9px; font-family: var(--font-code); font-size: 10px; font-weight: 700; color: #202124; white-space: nowrap; }

    .cmp-table { width: 100%; border-collapse: collapse; font-size: 11px; background: #FFFFFF; border-radius: 11px; overflow: hidden; border: 1px solid #DADCE0; }
    .cmp-table th { background: #202124; color: #FFFFFF; font-family: var(--font-title); font-size: 10.2px; text-align: left; padding: 6.5px 9px; }
    .cmp-table td { padding: 6px 9px; border-bottom: 1px solid #EEF0F3; color: #202124; }
    .cmp-table tr:nth-child(even) td { background: #FAFBFD; }
    .cmp-table tr.row-winner td { background: #E6F4EA; font-weight: 600; }

    .det-code { background: #202124; color: #E8EAED; font-family: var(--font-code); font-size: 10.2px; border-radius: 8px; padding: 8px 11px; line-height: 1.42; }
    .det-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 11px; flex: 1; min-height: 0; }
    .det-card { background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 13px; padding: 11px 13px; display: flex; flex-direction: column; justify-content: space-between; gap: 6px; }

    .layer-stack { display: flex; flex-direction: column; gap: 5px; }
    .layer-row { display: flex; justify-content: space-between; align-items: center; padding: 6px 10px; border-radius: 8px; border: 1.4px solid #DADCE0; font-family: var(--font-code); font-size: 10px; font-weight: 700; transition: all 0.2s ease; }
"""


def build_slides(d: dict) -> str:
    n_tot = d["total_images"]
    cond = d["condition_counts"]
    zs = d["zeroshot"]
    tl = d["transfer"]
    scr = tl["scratch"]
    fe = tl["feature_extraction"]
    ft = tl["fine_tuning"]
    bench = {b["name"]: b for b in d["benchmarks"]}
    mob = bench["MobileNetV2"]
    res = bench["ResNet50"]
    eff = bench["EfficientNetB0"]

    slides: list[str] = []

    # =========================================================================
    # S01: COVER (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Cover P04 — Arsitektur CNN & Transfer Learning" data-notes="Alokasi waktu: 1.5 menit. Sambut peserta di P04: Arsitektur CNN & Transfer Learning (MobileNetV2), fondasi utama model klasifikasi Frozen.">
      <svg viewBox="0 0 960 540" style="position:absolute; inset:0; width:100%; height:100%; pointer-events:none; z-index:0;">
        <circle cx="888" cy="76" r="24" fill="#E6F4EA" stroke="#34A853" stroke-width="2" opacity="0.78"/>
        <circle cx="62" cy="458" r="16" fill="#E8F0FE" stroke="#4285F4" stroke-width="2" opacity="0.8"/>
        <polygon points="892,438 906,464 878,464" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2" opacity="0.82"/>
      </svg>
      <div style="position:relative; z-index:1; display:grid; grid-template-columns:1.18fr 0.82fr; gap:26px; align-items:center; flex:1; min-height:0;">
        <div style="display:flex; flex-direction:column; gap:13px;">
          <div style="display:inline-flex; align-items:center; gap:8px; background:#E6F4EA; border:1px solid #A8DAB5; color:#137333; font-family:var(--font-title); font-size:11px; font-weight:700; letter-spacing:0.8px; padding:5px 12px; border-radius:999px; width:fit-content;">
            <span>DEEP LEARNING TRACK &middot; FASE FONDASI (P04) &middot; 120 MENIT</span>
          </div>
          <h1 style="font-size:clamp(28px,3.1vw,38px); line-height:1.15; letter-spacing:-0.6px; margin:0; color:#202124;">
            <span style="background:linear-gradient(90deg,#1A73E8 0%,#34A853 55%,#B06000 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">Arsitektur CNN &amp; Transfer Learning</span>:<br/>Meminjam Mata MobileNetV2
          </h1>
          <div style="height:4px; width:180px; border-radius:999px; background:linear-gradient(90deg,#4285F4 0%,#EA4335 35%,#FBBC04 70%,#34A853 100%);"></div>
          <p style="font-size:14.2px; color:#3C4043; line-height:1.52; margin:0; max-width:540px;">
            Mengapa melatih CNN dari nol pada <code>{tl['splits']['train']} foto</code> mentok di <strong>{scr['final_val_acc']}%</strong>, sedangkan meminjam bobot ImageNet <strong>MobileNetV2</strong> langsung melompat ke <strong style="color:#137333;">{fe['final_val_acc']}% &rarr; {ft['final_val_acc']}%</strong>!
          </p>
          <div style="display:flex; align-items:center; gap:12px; margin-top:4px;">
            <div style="display:inline-flex; align-items:center; gap:9px; background:#F8F9FA; border:1.4px solid #DADCE0; border-radius:999px; padding:5px 14px 5px 6px;">
              <span style="width:26px; height:26px; border-radius:50%; background:#137333; color:#FFF; font-family:var(--font-title); font-size:11px; font-weight:700; display:grid; place-items:center;">MH</span>
              <span style="font-size:12px; font-weight:600; color:#202124;">Presented by <strong>Muhammad Haerul</strong></span>
            </div>
            <span class="pill green" style="font-size:10.5px;">4 Simulator + Eksperimen Keras Nyata</span>
          </div>
        </div>

        <div class="card surface" style="padding:13px; gap:9px; border-top:5px solid #34A853;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124;">Uji Nyata ImageNet &amp; Transfer Learning</span>
            <span class="pill green" style="font-size:9.5px; padding:2px 8px;">{n_tot} Foto Frozen</span>
          </div>
          <div style="display:grid; grid-template-columns:1.15fr 0.85fr; gap:7px; height:238px;">
            <div style="position:relative; border-radius:10px; overflow:hidden; border:1.5px solid #A8DAB5;">
              <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:100%; height:100%; object-fit:cover;"/>
              <span style="position:absolute; bottom:6px; left:6px; background:rgba(32,33,36,0.84); color:#FFF; font-family:var(--font-code); font-size:9px; padding:2px 7px; border-radius:6px;">ImageNet: '{zs['elsa']['top3'][0]['label']}' ({zs['elsa']['top3'][0]['prob']}%)</span>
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
          <div style="font-family:var(--font-code); font-size:9.5px; color:#202124; background:#FFF; border:1px solid #E0E3E7; border-radius:7px; padding:5px 9px; text-align:center;">
            Scratch: <code>{scr['final_val_acc']}%</code> &rarr; Base Beku: <code>{fe['final_val_acc']}%</code> &rarr; Fine-Tune: <strong style="color:#137333;">{ft['final_val_acc']}%</strong>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S02: AGENDA + 3 LEARNING GOALS (2.0m)
    # =========================================================================
    slides.append(
        make_agenda_goals_slide(
            footer_label=FOOTER,
            notes="Alokasi waktu: 2.0 menit. Jelaskan peta 120 menit P04: Evolusi & MobileNetV2, Transfer Learning 2 Tahap, Jebakan preprocess_input & training=False, Pemilihan Model, serta Hands-On 50 menit.",
            steps=[
                ("0", "blue", "Pembuka & Motivasi Nyata", "6.0m", "Kenapa CNN from scratch mentok 20% dan ImageNet menebak Elsa jadi Band_Aid!"),
                ("1", "blue", "Bab 1: Evolusi & MobileNetV2", "11.5m", "Garis waktu LeNet–EffNet + rahasia ringan Depthwise & Inverted Residual."),
                ("2", "red", "Bab 2: Transfer Learning", "12.5m", "Feature Extraction (Base Beku) vs Fine-Tuning 2 tahap pada dataset kecil."),
                ("3", "green", "Bab 3: Jebakan Kritis", "10.5m", "Wajib preprocess_input [-1, +1] & aturan base_model(x, training=False)."),
                ("4", "yellow", "Bab 4: Alasan Pemilihan Model", "5.0m", "Bandingkan MobileNetV2 vs ResNet50 vs EfficientNetB0 untuk Colab."),
                ("5", "green", "Hands-On + Evaluasi", "74.5m", "5m Istirahat + 50m Notebook (6 langkah) + Mini-Challenge & 5 Soal Kuis."),
            ],
            goals=[
                ("Memahami Evolusi CNN & MobileNetV2", "Menjelaskan inti ide ResNet, Depthwise Separable Conv, dan Inverted Residual."),
                ("Menguasai Transfer Learning 2 Tahap", "Membedakan Feature Extraction vs Fine-Tuning beserta skala [-1, +1] & training=False."),
                ("Menyusun Alasan Ilmiah Pemilihan Model", "Mengisi tabel perbandingan MobileNetV2 vs ResNet50 vs EffNetB0 (kandidat bab Metode)."),
            ],
            rhythm_callout="<strong>Ritme 120 Menit:</strong> 45.5m Teori &amp; 4 Simulator &rarr; 5m Istirahat &rarr; 49.5m Hands-On MobileNetV2 &rarr; 20m Mini-Challenge, Kuis &amp; Penutup.",
            title_html='Peta 120 Menit &amp; <span class="hl-green">Target Belajar P04</span>',
        )
    )

    # =========================================================================
    # S03: PEMANASAN & MOTIVASI NYATA (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Pemanasan — ImageNet Meleset tapi Kaya Fitur" data-notes="Alokasi waktu: 1.5 menit. Tunjukkan gambar 02_imagenet_zeroshot_frozen.png yang membuktikan MobileNetV2 langsung bisa melihat garis tepi/warna, hanya saja kamusnya belum mengenal 5 karakter Frozen.">
      <div class="kicker">PEMANASAN &middot; HASIL EKSEKUSI NYATA IMAGENET ZERO-SHOT</div>
      <h2>Mengapa <span class="hl-blue">Bobot ImageNet</span> Tidak Langsung Kenal Elsa, Tapi <span class="hl-green">Sangat Berguna</span>?</h2>
      <div class="card" style="padding:10px; justify-content:center; align-items:center; flex:1; min-height:0;">
        <img src="assets/P04/02_imagenet_zeroshot_frozen.png" alt="Prediksi ImageNet Asli pada Foto Frozen" style="width:100%; height:100%; max-height:330px; object-fit:contain; border-radius:8px;"/>
      </div>
      <div class="grid-2" style="margin-top:6px;">
        <div class="callout red" style="font-size:11.8px; padding:8px 11px;">
          <strong>Mengapa Meleset?</strong> Bobot ImageNet dilatih untuk <strong>1.000 benda umum</strong> (anjing, cangkir, palu, plester). Di kamus ImageNet memang <strong>tidak ada kelas</strong> <em>Anna, Elsa, Kristoff, Olaf, Sven</em>!
        </div>
        <div class="callout green" style="font-size:11.8px; padding:8px 11px;">
          <strong>Di Mana Nilainya?</strong> Lapisan awal–tengahnya sudah sangat mahir mendeteksi <strong>tepi, tekstur gaun, rambut, &amp; bayangan</strong>. Kita cukup meminjam &ldquo;matanya&rdquo; dan mengganti kepalanya!
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S04: QA #1 (1.0m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa1",
            qa_num=1,
            kicker="PEMANASAN &middot; TANYA-JAWAB #1",
            title_html='Mengapa CNN <span class="hl-red">From Scratch (20%)</span> Kalah Telak dari <span class="hl-green">Transfer Learning</span>?',
            question_html=f"Pada {tl['splits']['train']} foto Train Frozen, CNN kecil yang dilatih dari nol (<code>weights=None</code>) hanya mendapat akurasi validasi <strong>{scr['final_val_acc']}%</strong> (setara tebak acak), sedangkan MobileNetV2 Transfer Learning langsung meraih <strong>{fe['final_val_acc']}%</strong>. Mengapa?",
            choices=[
                "A. Karena Transfer Learning sudah membawa jutaan filter terlatih ImageNet (tepi, warna, bentuk), sehingga kita tidak butuh puluhan ribu foto untuk belajar melihat dari nol.",
                "B. Karena bobot ImageNet diam-diam sudah pernah melihat foto figurine kita sebelumnya.",
                "C. Karena model from scratch tidak memiliki fungsi aktivasi Softmax.",
            ],
            answer_html="<strong>Benar: A!</strong> Dataset kecil (~100 foto) terlalu sedikit untuk melatih puluhan ribu hingga jutaan filter dari nol (*random init*). Bobot pretrained dari 1,2 juta foto ImageNet sudah mengenal blok bangun visual dasar yang bisa langsung dipakai ulang!",
            vis_q_html=f"""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="14" y="22" width="118" height="140" rx="10" fill="#FCE8E6" stroke="#EA4335"/>
              <text x="73" y="50" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#C5221F">From Scratch</text>
              <text x="73" y="92" text-anchor="middle" font-family="Roboto Mono" font-size="22" font-weight="700" fill="#C5221F">{scr['final_val_acc']}%</text>
              <text x="73" y="132" text-anchor="middle" font-family="Roboto" font-size="9.5" fill="#202124">Mulai dari bobot acak</text>
              <rect x="148" y="22" width="118" height="140" rx="10" fill="#E6F4EA" stroke="#34A853"/>
              <text x="207" y="50" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#137333">Transfer Learning</text>
              <text x="207" y="92" text-anchor="middle" font-family="Roboto Mono" font-size="22" font-weight="700" fill="#137333">{fe['final_val_acc']}%</text>
              <text x="207" y="132" text-anchor="middle" font-family="Roboto" font-size="9.5" fill="#202124">Bekal 1.2M foto ImageNet</text>
            </svg>""",
            vis_a_html=f"""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="14" y="18" width="252" height="148" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
              <text x="140" y="48" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">Kemenangan Pretrained Weights ✓</text>
              <text x="140" y="82" text-anchor="middle" font-family="Roboto" font-size="10.2" fill="#202124">Layer awal-tengah sudah pintar baca tepi &amp; warna</text>
              <text x="140" y="110" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#1A73E8">Latih head {fe['trainable_params']:,} param saja -&gt; {fe['final_val_acc']}%</text>
              <text x="140" y="142" text-anchor="middle" font-family="Poppins" font-size="10.5" font-weight="700" fill="#137333">Hemat data + Anti-Overfit!</text>
            </svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Pastikan peserta paham mengapa dataset kecil butuh Transfer Learning.",
            bar_color="green",
            correct_choice="A",
            data_title="Tanya-Jawab #1 — Mengapa Transfer Learning Menang",
        )
    )

    # =========================================================================
    # BAB 1: EVOLUSI CNN & ANATOMI MOBILENETV2 (S05–S10 · 11.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-blue",
            kicker="BAB 1 &middot; EVOLUSI ARSITEKTUR CNN",
            title="Evolusi Arsitektur CNN:<br/>Dari Raksasa ke Ringan",
            description="Menelusuri garis waktu LeNet → AlexNet → VGG → Inception → ResNet → MobileNetV2 → EfficientNet serta rahasia efisiensi MobileNetV2.",
            footer_label=FOOTER,
            data_title="Bab 1 — Evolusi CNN & MobileNetV2",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 1.",
        )
    )

    # S06: Timeline LeNet -> EfficientNet
    slides.append(f"""
    <section class="slide" data-title="1.1 Garis Waktu Evolusi CNN (1998–2019)" data-notes="Alokasi waktu: 2.0 menit. Jelaskan ide kunci tiap era: LeNet, AlexNet, VGG16, Inception, ResNet50 (Skip Connection), MobileNetV2 (Depthwise + Inverted Residual), EfficientNet (Compound Scaling).">
      <div class="kicker">BAB 1 &middot; GARIS WAKTU EVOLUSI CNN</div>
      <h2>Setiap Generasi Lahir Memecahkan <span class="hl-blue">Cacat Generasi Sebelumnya</span></h2>
      <div class="card" style="padding:10px; justify-content:center; align-items:center; flex:1; min-height:0;">
        <img src="assets/P04/01_cnn_evolution_timeline.png" alt="Evolusi Parameter CNN 1998-2019" style="width:100%; height:100%; max-height:290px; object-fit:contain; border-radius:8px;"/>
      </div>
      <div style="display:grid; grid-template-columns:repeat(4, minmax(0,1fr)); gap:8px; margin-top:5px;">
        <div class="mini-box" style="background:#F8F9FA; font-size:10.8px; padding:7px 9px;">
          <strong>LeNet / AlexNet / VGG:</strong> Membuktikan Conv2D menaklukkan gambar, tapi bobot membengkak ke <code>138M</code>!
        </div>
        <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:10.8px; padding:7px 9px;">
          <strong style="color:#1A73E8;">Inception &amp; ResNet:</strong> Tambah multi-cabang &amp; <strong>Residual Skip (<code>+x</code>)</strong> agar jaringan dalam tidak macet!
        </div>
        <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:10.8px; padding:7px 9px;">
          <strong style="color:#137333;">MobileNetV2 (2018):</strong> Pecah Conv2D lewat <em>Depthwise Separable</em> + <em>Inverted Residual</em> (<code>3.5M</code>!).
        </div>
        <div class="mini-box" style="background:#F3E8FD; border-color:#D7AEFB; font-size:10.8px; padding:7px 9px;">
          <strong style="color:#681DA8;">EfficientNet (2019):</strong> Seimbangkan Depth+Width+Resolusi + <em>SE Attention</em> (<code>5.3M</code>).
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S07: MobileNetV2 Deep Dive
    slides.append(f"""
    <section class="slide" data-title="1.2 Rahasia MobileNetV2 — Depthwise, Inverted Residual & Bottleneck" data-notes="Alokasi waktu: 2.0 menit. Bedah 3 inovasi utama MobileNetV2 (CVPR 2018): Depthwise Separable Conv, Inverted Residual (sempit -> lebar 6x -> sempit), dan Linear Bottleneck.">
      <div class="kicker">BAB 1 &middot; RAHASIA RINGAN &amp; CEPAT MOBILENETV2</div>
      <h2>3 Senjata Utama <span class="hl-green">MobileNetV2</span> (Hanya {mob['size_mb']} MB untuk Proyek Frozen)</h2>
      <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:11px; flex:1; min-height:0;">
        <div class="card" style="border-top:5px solid #4285F4; background:#F8FAFF; justify-content:space-between;">
          <span class="pill blue" style="width:fit-content;">1. DEPTHWISE SEPARABLE CONV</span>
          <div class="card-title" style="font-size:14.5px;">Memecah Kerja Konvolusi 2 Langkah</div>
          <p class="card-text" style="font-size:11.8px;">Alih-alih 1 filter tebal menghitung pola ruang sekaligus mencampur semua warna, MobileNetV2 memisahkannya: <strong>Depthwise 3&times;3</strong> (per kanal warna) + <strong>Pointwise 1&times;1</strong> (gabung antar-kanal).</p>
          <div class="callout blue" style="font-size:11px; padding:7px 9px;">Menghemat hitungan hingga <strong>~8–9&times;</strong> lebih ringan dari Conv2D biasa!</div>
        </div>
        <div class="card" style="border-top:5px solid #34A853; background:#F5FBF7; justify-content:space-between;">
          <span class="pill green" style="width:fit-content;">2. INVERTED RESIDUAL BLOCK</span>
          <div class="card-title" style="font-size:14.5px;">Sempit &rarr; Lebar 6&times; &rarr; Sempit + Skip</div>
          <p class="card-text" style="font-size:11.8px;">Berbeda dengan ResNet klasik yang gemuk di ujung, MobileNetV2 menyambung jalur tol <em>residual</em> (<code>+x</code>) di ujung yang <strong>ramping</strong>, lalu memekarkan kanal sementara <strong>6&times;</strong> hanya di tengah blok!</p>
          <div class="callout green" style="font-size:11px; padding:7px 9px;">Mengalirkan gradien mulus dengan konsumsi RAM yang sangat kecil!</div>
        </div>
        <div class="card" style="border-top:5px solid #FBBC04; background:#FFFDF5; justify-content:space-between;">
          <span class="pill yellow" style="width:fit-content;">3. LINEAR BOTTLENECK</span>
          <div class="card-title" style="font-size:14.5px;">Tanpa ReLU di Pintu Keluar Sempit</div>
          <p class="card-text" style="font-size:11.8px;">Ketika kanal sudah diperas sempit (<em>bottleneck</em>), memotong angka negatif dengan <code>ReLU</code> akan membuang terlalu banyak informasi. Maka pintu proyeksi keluar dibuat <strong>linear</strong> (tanpa ReLU).</p>
          <div class="callout yellow" style="font-size:11px; padding:7px 9px;">Menjaga informasi warna &amp; kontur figurin Frozen tetap utuh!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S08: SIMULATOR #1 (3-Model Architecture Inspector)
    slides.append(f"""
    <section class="slide" id="sim-arch-slide" data-title="1.3 Simulator #1 — Inspeksi 3 Arsitektur CNN di Keras" data-notes="Alokasi waktu: 3.0 menit. Simulator #1: bandingkan MobileNetV2 vs ResNet50 vs EfficientNetB0 (jumlah layer, parameter backbone & head, ukuran MB, dimensi GAP, dan kecepatan di CPU).">
      <div class="kicker">BAB 1 &middot; SIMULATOR INTERAKTIF INSPEKSI ARSITEKTUR</div>
      <h2>Simulator #1: Bedah <span class="hl-green">MobileNetV2</span> vs <span class="hl-red">ResNet50</span> vs <span class="hl-blue">EfficientNetB0</span></h2>

      <div class="sim-bar pdf-keep-ui" id="sim-arch-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:5px 9px; gap:6px;">
        <div style="display:flex; gap:5px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="arch-play-btn" onclick="playArchSim()">&#9654; Play Banding</button>
          <button type="button" class="btn-ui outline" onclick="stepArchSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Model</button>
          <button type="button" class="btn-ui outline" onclick="resetArchSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:5px; align-items:center;" id="arch-sel-bar">
          <button type="button" class="btn-ui" data-arch="MobileNetV2" onclick="setArchMode('MobileNetV2')">MobileNetV2 ★</button>
          <button type="button" class="btn-ui outline" data-arch="ResNet50" onclick="setArchMode('ResNet50')">ResNet50</button>
          <button type="button" class="btn-ui outline" data-arch="EfficientNetB0" onclick="setArchMode('EfficientNetB0')">EfficientNetB0</button>
        </div>
        <div class="kpi-row">
          <span class="pill green" id="arch-mb-pill">{mob['size_mb']} MB</span>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="justify-content:space-between; padding:12px 14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:13px;" id="arch-card-ttl">Struktur MobileNetV2 + Head (Frozen)</strong>
            <span class="pill blue" id="arch-dim-pill" style="font-size:9.2px;">GAP: 1280 fitur</span>
          </div>
          <div id="arch-layer-viz" class="layer-stack"></div>
          <div class="callout green" id="arch-verdict-note" style="font-size:11.5px; padding:8px 10px;">
            <strong>Cocok Sekali untuk Proyek Frozen!</strong> Ringan ({mob['size_mb']} MB), cepat di Colab GPU gratis, dan tidak mudah <em>overfit</em> di 143 foto.
          </div>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:12px 14px;">
          <strong style="font-family:var(--font-title); font-size:13px;">Statistik Nyata <code>model.summary()</code> (Keras 3)</strong>
          <div id="arch-metrics-bars" style="display:flex; flex-direction:column; gap:10px; flex:1; justify-content:center;"></div>
          <div class="det-code" id="arch-cli-box" style="font-size:9.8px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S09: Quadrant + Comparison Table
    slides.append(f"""
    <section class="slide" data-title="1.4 Tabel Perbandingan 3 Arsitektur Pretrained Keras" data-notes="Alokasi waktu: 2.5 menit. Tunjukkan grafik kuadran ukuran vs kecepatan dan angka nyata dari benchmarks Keras pada p04_data.json.">
      <div class="kicker">BAB 1 &middot; BENCHMARK NYATA DI TENSORFLOW / KERAS</div>
      <h2>Perbandingan Langsung: <span class="hl-green">MobileNetV2</span> vs <span class="hl-red">ResNet50</span> vs <span class="hl-blue">EfficientNetB0</span></h2>
      <div style="display:grid; grid-template-columns:1.15fr 0.85fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P04/05_model_selection_quadrant.png" alt="Kuadran Ukuran vs Kecepatan Model" style="width:100%; height:100%; max-height:360px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; padding:12px 14px; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <strong style="font-family:var(--font-title); font-size:13px;">Ringkasan Angka <code>include_top=False</code> + Head(5)</strong>
          <table class="cmp-table" style="font-size:10.5px;">
            <thead><tr><th>Model</th><th>Param</th><th>Ukuran</th><th>8 Foto</th></tr></thead>
            <tbody>
              <tr class="row-winner"><td><strong>MobileNetV2 ★</strong></td><td>{mob['total_params']:,}</td><td>{mob['size_mb']} MB</td><td>{mob['latency_ms_8imgs']} ms</td></tr>
              <tr><td>ResNet50</td><td>{res['total_params']:,}</td><td>{res['size_mb']} MB</td><td>{res['latency_ms_8imgs']} ms</td></tr>
              <tr><td>EfficientNetB0</td><td>{eff['total_params']:,}</td><td>{eff['size_mb']} MB</td><td>{eff['latency_ms_8imgs']} ms</td></tr>
            </tbody>
          </table>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.3px;">
            <strong style="color:#137333;">Kenapa bukan ResNet50 ({res['size_mb']} MB)?</strong><br/>
            Ukuran bobotnya <strong>~10&times; lebih besar</strong> dari MobileNetV2 — terlalu boros parameter untuk 143 foto!
          </div>
          <div class="callout blue" style="font-size:11.2px; padding:7px 10px;">
            <strong>Peran EfficientNetB0:</strong> Tetap menjadi pembanding kuat di evaluasi lanjutan (P07–P08), sedangkan <strong>MobileNetV2</strong> adalah model utama!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S10: QA #2
    slides.append(
        make_qa_slide(
            qa_id="qa2",
            qa_num=2,
            kicker="BAB 1 &middot; TANYA-JAWAB #2",
            title_html='Rahasia Efisiensi <span class="hl-green">MobileNetV2</span>',
            question_html=f"<code>MobileNetV2</code> memiliki <code>{mob['layers']}</code> layer namun ukuran bobotnya hanya <strong>{mob['size_mb']} MB</strong>, jauh di bawah <code>ResNet50</code> (<strong>{res['size_mb']} MB</strong>). Teknik konvolusi utama apakah yang paling menghemat jumlah parameter tersebut?",
            choices=[
                "A. Menghapus seluruh fungsi aktivasi non-linear dari gambar pertama.",
                "B. Depthwise Separable Convolution (memecah filter 3x3 per-kanal dan Pointwise 1x1).",
                "C. Mengubah resolusi gambar input menjadi 16x16 piksel saja.",
            ],
            answer_html="<strong>Benar: B!</strong> Dengan memecah konvolusi 2D biasa menjadi <strong>Depthwise 3&times;3</strong> dan <strong>Pointwise 1&times;1</strong> (plus <em>Inverted Residual</em>), jumlah perkalian bobot berkurang drastis tanpa mengorbankan ketajaman fitur!",
            vis_q_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="25" width="244" height="135" rx="10" fill="#E6F4EA" stroke="#34A853"/><text x="140" y="68" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">MobileNetV2 = 8.64 MB</text><text x="140" y="96" text-anchor="middle" font-family="Roboto" font-size="10.2" fill="#202124">ResNet50 = 90.02 MB (~10x lebih besar)</text><text x="140" y="130" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#1A73E8">Teknik Penghematnya?</text></svg>""",
            vis_a_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="25" width="244" height="135" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/><text x="140" y="68" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">Depthwise Separable Conv ✓</text><text x="140" y="98" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">Depthwise 3x3 + Pointwise 1x1</text><text x="140" y="128" text-anchor="middle" font-family="Roboto" font-size="10" fill="#3C4043">Plus Inverted Residual &amp; Linear Bottleneck</text></svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.5 menit. Konfirmasi alasan utama efisiensi MobileNetV2.",
            bar_color="blue",
            correct_choice="B",
            data_title="Tanya-Jawab #2 — Kenapa MobileNetV2 Ringan",
        )
    )

    # =========================================================================
    # BAB 2: TRANSFER LEARNING (S11–S16 · 12.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-red",
            kicker="BAB 2 &middot; TRANSFER LEARNING",
            title="Transfer Learning:<br/>Feature Extraction vs Fine-Tuning",
            description="Bagaimana strategi 2 tahap memanfaatkan pengetahuan ImageNet pada dataset Frozen yang berukuran kecil.",
            footer_label=FOOTER,
            data_title="Bab 2 — Transfer Learning 2 Tahap",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 2.",
        )
    )

    # S12: Analogy & Anatomy
    slides.append(f"""
    <section class="slide" data-title="2.1 Anatomi Base Beku & Head Baru" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan gambar 03_mobilenetv2_anatomy.png: memotong kepala 1000 kelas ImageNet (include_top=False), membekukan Base 2,257,984 param, dan menempel Head baru 6,405 param.">
      <div class="kicker">BAB 2 &middot; ANATOMI TRANSFER LEARNING</div>
      <h2>Memotong &ldquo;Kepala ImageNet&rdquo;, Memasang <span class="hl-green">Kepala 5 Karakter Frozen</span></h2>
      <div class="card" style="padding:10px; justify-content:center; align-items:center; flex:1; min-height:0;">
        <img src="assets/P04/03_mobilenetv2_anatomy.png" alt="Anatomi Base Beku dan Head Baru MobileNetV2" style="width:100%; height:100%; max-height:285px; object-fit:contain; border-radius:8px;"/>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:6px;">
        <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.6px;">
          <strong style="color:#1A73E8;">1. <code>include_top=False</code> &amp; <code>base.trainable = False</code></strong><br/>
          Kita buang lapisan penebak 1.000 benda ImageNet, lalu mengunci <code>{tl['base_params']:,}</code> bobot mata ImageNet agar tidak rusak di awal training.
        </div>
        <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11.6px;">
          <strong style="color:#C5221F;">2. Pasang Head Baru (<code>GAP + Dropout + Dense 5</code>)</strong><br/>
          Hanya <strong>{fe['trainable_params']:,} bobot</strong> (0.28% total model!) yang dilatih dari nol di Tahap 1 untuk memetakan 1.280 fitur ke 5 tokoh Frozen.
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S13: Feature Extraction vs Fine-Tuning Quadrant
    slides.append(f"""
    <section class="slide" data-title="2.2 Feature Extraction vs Fine-Tuning" data-notes="Alokasi waktu: 2.5 menit. Bedakan Feature Extraction (Tahap 1: Base Beku) vs Fine-Tuning (Tahap 2: buka top layers + LR sangat kecil) dan kapan efektif di dataset kecil.">
      <div class="kicker">BAB 2 &middot; STRATEGI TRANSFER LEARNING</div>
      <h2>Kapan Pakai <span class="hl-blue">Feature Extraction</span> vs <span class="hl-red">Fine-Tuning</span>?</h2>
      <div class="grid-2" style="flex:1; min-height:0;">
        <div class="card" style="border-top:5px solid #4285F4; background:#F8FAFF; justify-content:space-between;">
          <span class="pill blue" style="width:fit-content;">TAHAP 1 &middot; FEATURE EXTRACTION (BASE BEKU)</span>
          <div class="card-title" style="font-size:15px;">Latih Head Baru Saja (<code>{fe['trainable_params']:,}</code> Param)</div>
          <div class="mini-box" style="background:#FFF;">
            <strong>Cara Kerja:</strong> <code>base_model.trainable = False</code>. Semua 154 layer MobileNetV2 hanya bertugas mengekstrak 1.280 fitur tiap foto.
          </div>
          <div class="mini-box" style="background:#FFF;">
            <strong>Kapan Efektif?</strong> Wajib sebagai <strong>Tahap 1</strong> di dataset kecil (&lt;1.000 foto)! Aman dari <em>overfitting</em> dan melatih sangat cepat (Val: <code>{fe['final_val_acc']}%</code>).
          </div>
          <div class="callout blue" style="font-size:11.2px; padding:7px 10px;">
            Batasnya: filter teratas masih disetel untuk benda umum ImageNet, belum fokus ke detail kostum/wajah figurin Frozen.
          </div>
        </div>

        <div class="card" style="border-top:5px solid #EA4335; background:#FFF8F7; justify-content:space-between;">
          <span class="pill red" style="width:fit-content;">TAHAP 2 &middot; FINE-TUNING (BUKA TOP LAYERS)</span>
          <div class="card-title" style="font-size:15px;">Sesuaikan Lapisan Atas + <code>LR = {ft['lr']}</code></div>
          <div class="mini-box" style="background:#FFF;">
            <strong>Cara Kerja:</strong> Setelah Head stabil, buka <code>{ft['unfrozen_layers']}</code> layer teratas (<code>{ft['trainable_params']:,}</code> param dilatih), tetap bekukan lapisan awal &amp; BatchNorm.
          </div>
          <div class="mini-box" style="background:#FFF;">
            <strong>Wajib Pakai Learning Rate Mini!</strong> Contoh <code>{ft['lr']}</code> (50&times; lebih kecil dari Tahap 1!) agar fitur berharga ImageNet tidak hancur tertimpa.
          </div>
          <div class="callout green" style="font-size:11.2px; padding:7px 10px;">
            <strong>Hasil di Frozen:</strong> Val naik <strong>{fe['final_val_acc']}% &rarr; {ft['final_val_acc']}%</strong> dan Test Ramai naik <strong>{fe['test_ramai_acc']}% &rarr; {ft['test_ramai_acc']}%</strong>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S14: SIMULATOR #2 (2-Stage Transfer Learning Lab)
    slides.append(f"""
    <section class="slide" id="sim-tl-slide" data-title="2.3 Simulator #2 — Lab Transfer Learning 2 Tahap" data-notes="Alokasi waktu: 3.0 menit. Simulator #2: beralih antara From Scratch (20%), Tahap 1 Feature Extraction Base Beku (80%), dan Tahap 2 Fine-Tuning (90%), sambil mengamati layer mana yang beku vs dilatih.">
      <div class="kicker">BAB 2 &middot; SIMULATOR INTERAKTIF TRANSFER LEARNING</div>
      <h2>Simulator #2: <span class="hl-red">From Scratch</span> vs <span class="hl-blue">Tahap 1 Beku</span> vs <span class="hl-green">Tahap 2 Fine-Tune</span></h2>

      <div class="sim-bar pdf-keep-ui" id="sim-tl-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:5px 9px; gap:6px;">
        <div style="display:flex; gap:5px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="tl-play-btn" onclick="playTlSim()">&#9654; Play 3 Mode</button>
          <button type="button" class="btn-ui outline" onclick="stepTlSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Mode</button>
          <button type="button" class="btn-ui outline" onclick="resetTlSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="tl-mode-bar">
          <button type="button" class="btn-ui outline" data-tlm="scratch" onclick="setTlMode('scratch')">0. From Scratch (20%)</button>
          <button type="button" class="btn-ui" data-tlm="fe" onclick="setTlMode('fe')">1. Tahap 1: Base Beku (80%)</button>
          <button type="button" class="btn-ui outline" data-tlm="ft" onclick="setTlMode('ft')">2. Tahap 2: Fine-Tune (90%)</button>
        </div>
        <div class="kpi-row">
          <span class="pill green" id="tl-val-pill">Val: {fe['final_val_acc']}%</span>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="justify-content:space-between; padding:12px 14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.8px;" id="tl-stack-ttl">Status Lapisan MobileNetV2 (Tahap 1: Base Beku)</strong>
            <span class="pill blue" id="tl-param-pill" style="font-size:9.2px;">Dilatih: {fe['trainable_params']:,} param</span>
          </div>
          <div id="tl-layer-map" class="layer-stack" style="flex:1; justify-content:center;"></div>
          <div class="callout blue" id="tl-diag-box" style="font-size:11.4px; padding:8px 10px;"></div>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:12px 14px;">
          <strong style="font-family:var(--font-title); font-size:12.8px;">Hasil Nyata pada Frozen (103 Train / 20 Val / 20 Ramai)</strong>
          <div id="tl-bars-box" style="display:flex; flex-direction:column; gap:11px; flex:1; justify-content:center;"></div>
          <div class="det-code" id="tl-code-box" style="font-size:9.8px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S15: Real Transfer Curves Chart
    slides.append(f"""
    <section class="slide" data-title="2.4 Kurva Nyata Transfer Learning pada Frozen v1" data-notes="Alokasi waktu: 2.5 menit. Tampilkan grafik nyata 04_transfer_curves_real.png: 20% -> 80% -> 90% di Polos, sekaligus sorot gap Test Ramai (40%) sebagai motivasi sesi eksperimen & Grad-CAM berikutnya.">
      <div class="kicker">BAB 2 &middot; BUKTI EKSPERIMEN NYATA DI FROZEN v1</div>
      <h2>Hasil Eksekusi Nyata: <span class="hl-red">{scr['final_val_acc']}%</span> &rarr; <span class="hl-blue">{fe['final_val_acc']}%</span> &rarr; <span class="hl-green">{ft['final_val_acc']}% (Val Polos)</span></h2>
      <div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P04/04_transfer_curves_real.png" alt="Kurva Belajar Nyata Transfer Learning Frozen" style="width:100%; height:100%; max-height:375px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; padding:12px 14px; gap:8px;">
          <div class="card-top-bar bar-red"></div>
          <strong style="font-family:var(--font-title); font-size:13px;">3 Pelajaran dari Kurva Nyata</strong>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11.3px;">
            <strong style="color:#C5221F;">1. From Scratch Stagnan di {scr['final_val_acc']}%</strong><br/>
            103 foto latih tidak cukup untuk mengajari CNN mengenali pola visual dari bobot acak.
          </div>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.3px;">
            <strong style="color:#137333;">2. Lompatan Instan Transfer Learning</strong><br/>
            Base beku langsung menembus <code>{fe['final_val_acc']}%</code>, lalu Fine-Tuning mengasah hingga <code>{ft['final_val_acc']}%</code>!
          </div>
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:11.3px;">
            <strong style="color:#B06000;">3. Mengapa Test Ramai Masih {ft['test_ramai_acc']}%?</strong><br/>
            Karena jumlah train latar <code>ramai</code> hanya ~21 foto &amp; belum memakai pelatihan lengkap + callbacks (dibahas tuntas di P06–P08!).
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S16: QA #3
    slides.append(
        make_qa_slide(
            qa_id="qa3",
            qa_num=3,
            kicker="BAB 2 &middot; TANYA-JAWAB #3",
            title_html='Mengapa Harus <span class="hl-blue">2 Tahap</span> &amp; <span class="hl-red">LR Mini</span>?',
            question_html="Mengapa saat melakukan <strong>Fine-Tuning</strong> kita tidak langsung membuka seluruh layer MobileNetV2 sejak epoch ke-1 dengan learning rate besar (<code>1e-2</code>)?",
            choices=[
                "A. Karena jika Head awal masih acak dengan LR besar, galat besar dari Head akan merusak bobot berharga ImageNet pada Base Model (Catastrophic Forgetting).",
                "B. Karena TensorFlow melarang optimizer Adam dipakai di GPU.",
                "C. Karena model dengan bobot terbuka otomatis berubah menjadi MLP.",
            ],
            answer_html="<strong>Benar: A!</strong> Di awal training, Head (Dense 5) masih acak dan menghasilkan error besar. Membekukan Base terlebih dulu (Tahap 1) menstabilkan Head, baru kita membuka top layers dengan <code>LR ~1e-5</code> di Tahap 2!",
            vis_q_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="16" y="25" width="248" height="135" rx="10" fill="#FCE8E6" stroke="#EA4335"/><text x="140" y="65" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#C5221F">Head Acak + LR 1e-2 + Base Terbuka</text><text x="140" y="102" text-anchor="middle" font-family="Roboto" font-size="10.2" fill="#202124">Error besar mengalir mundur ke Base...</text><text x="140" y="132" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#1A73E8">Apa Akibatnya?</text></svg>""",
            vis_a_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="16" y="22" width="248" height="62" rx="10" fill="#E8F0FE" stroke="#4285F4"/><text x="140" y="45" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#1A73E8">Tahap 1: Bekukan Base + Stabilkan Head</text><text x="140" y="66" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">LR = 1e-3 (hanya 6.405 param)</text><rect x="16" y="98" width="248" height="62" rx="10" fill="#E6F4EA" stroke="#34A853"/><text x="140" y="121" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#137333">Tahap 2: Buka Top Layers + LR Mini ✓</text><text x="140" y="142" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">LR = 2e-5 (bobot ImageNet terjaga)</text></svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 2.0 menit. Tegaskan alasan di balik disiplin 2 tahap Transfer Learning.",
            bar_color="red",
            correct_choice="A",
            data_title="Tanya-Jawab #3 — Mengapa 2 Tahap & LR Kecil",
        )
    )

    # =========================================================================
    # BAB 3: 2 JEBAKAN KRITIS TRANSFER LEARNING (S17–S21 · 10.5m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-green",
            kicker="BAB 3 &middot; DUA JEBAKAN KRITIS PRAKTIK",
            title="Jebakan Kritis:<br/>preprocess_input &amp; training=False",
            description="Dua kesalahan kode paling halus yang bisa menghancurkan akurasi Transfer Learning dari 90% jatuh ke 20%!",
            footer_label=FOOTER,
            data_title="Bab 3 — Jebakan Kritis Transfer Learning",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 3.",
        )
    )

    # S18: Pitfall #1 preprocess_input
    slides.append(f"""
    <section class="slide" data-title="3.1 Jebakan #1 — Wajib preprocess_input [-1, +1]" data-notes="Alokasi waktu: 2.5 menit. Jelaskan mengapa setiap arsitektur Keras punya rentang skala input bawaan: MobileNetV2 wajib [-1, +1] via preprocess_input, bukan [0, 255] atau [0, 1].">
      <div class="kicker">BAB 3 &middot; JEBAKAN KRITIS #1 (SKALA ANGKA INPUT)</div>
      <h2>Salah Skala <code>preprocess_input</code>: Akurasi Langsung Jatuh ke <span class="hl-red">{ft['wrong_scale_val_acc']}%!</span></h2>
      <div class="grid-2" style="flex:1; min-height:0;">
        <div class="card" style="border-top:5px solid #34A853; background:#F5FBF7; justify-content:space-between;">
          <span class="pill green" style="width:fit-content;">SKALA BENAR MOBILENETV2: [-1.0, +1.0] ✓</span>
          <div class="card-title" style="font-size:14.8px;">Selaras dengan Waktu Bobot ImageNet Dilatih</div>
          <p class="card-text" style="font-size:12px;">Saat Google melatih MobileNetV2 pada ImageNet, semua foto piksel <code>[0..255]</code> diskalakan memakai rumus <code>(x / 127.5) - 1.0</code> ke rentang <strong><code>[-1, +1]</code></strong>.</p>
          <div class="det-code" style="font-size:10px;">
            x = tf.keras.applications.mobilenet_v2.preprocess_input(x)<br/>
            # Nilai 0 -> -1.0 | 127.5 -> 0.0 | 255 -> +1.0
          </div>
          <div class="callout green" style="font-size:11.4px; padding:8px 10px;">
            <strong>Akurasi Validasi Frozen:</strong> <strong>{ft['final_val_acc']}%</strong>! Fitur tepi &amp; warna terbaca jernih.
          </div>
        </div>

        <div class="card" style="border-top:5px solid #EA4335; background:#FFF8F7; justify-content:space-between;">
          <span class="pill red" style="width:fit-content;">JEBAKAN: MASUK MENTAH [0, 255] ATAU SALAH FUNGSI ✕</span>
          <div class="card-title" style="font-size:14.8px;">Aktivasi ReLU &amp; BatchNorm Langsung Jenuh!</div>
          <p class="card-text" style="font-size:12px;">Jika kamu memasukkan angka <code>[0..255]</code> mentah tanpa <code>preprocess_input</code>, inputnya <strong>127&times; lebih besar</strong> dari ekspektasi bobot MobileNetV2 — memicu prediksi acak <strong>{ft['wrong_scale_val_acc']}%</strong>!</p>
          <div class="callout yellow" style="font-size:11.4px; padding:8px 10px;">
            <strong>Waspada Model Lain:</strong><br/>
            &bull; <code>MobileNetV2</code>: wajib <code>[-1, +1]</code><br/>
            &bull; <code>EfficientNetB0</code>: sudah built-in menerima <code>[0..255]</code> (jangan dinormalisasi ganda!)<br/>
            &bull; <code>ResNet50</code>: konversi RGB&rarr;BGR &amp; zero-centered!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S19: SIMULATOR #3 (preprocess_input & BatchNorm training=False Lab)
    slides.append(f"""
    <section class="slide" id="sim-prep-slide" data-title="3.2 Simulator #3 — Uji Jebakan Skala & training=False" data-notes="Alokasi waktu: 3.0 menit. Simulator #3: uji efek visual & akurasi jika lupa preprocess_input atau menyetel training=True pada BatchNorm saat Fine-Tuning.">
      <div class="kicker">BAB 3 &middot; SIMULATOR INTERAKTIF JEBAKAN TRANSFER LEARNING</div>
      <h2>Simulator #3: Uji Dampak <span class="hl-green">Skala [-1,+1]</span> &amp; <span class="hl-blue">BatchNorm <code>training=False</code></span></h2>

      <div class="sim-bar pdf-keep-ui" id="sim-prep-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:5px 9px; gap:6px;">
        <div style="display:flex; gap:5px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="prep-play-btn" onclick="playPrepSim()">&#9654; Play Cek</button>
          <button type="button" class="btn-ui outline" onclick="stepPrepSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Kasus</button>
          <button type="button" class="btn-ui outline" onclick="resetPrepSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="prep-mode-bar">
          <button type="button" class="btn-ui" data-prepm="ok" onclick="setPrepMode('ok')">1. Benar: [-1,+1] &amp; training=False ✓</button>
          <button type="button" class="btn-ui outline" data-prepm="raw255" onclick="setPrepMode('raw255')">2. Lupa Scale [0..255] ✕</button>
          <button type="button" class="btn-ui outline" data-prepm="bntrue" onclick="setPrepMode('bntrue')">3. BatchNorm training=True ✕</button>
        </div>
        <div class="kpi-row">
          <span class="pill green" id="prep-acc-pill">Val Akurasi: {ft['final_val_acc']}%</span>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:0.95fr 1.05fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="justify-content:space-between; padding:12px 14px;">
          <strong style="font-family:var(--font-title); font-size:12.8px;" id="prep-vis-ttl">Aliran Tensor ke Base MobileNetV2</strong>
          <div id="prep-flow-cards" style="display:flex; flex-direction:column; gap:8px; flex:1; justify-content:center;"></div>
          <div class="callout green" id="prep-diag-box" style="font-size:11.4px; padding:8px 10px;"></div>
        </div>
        <div class="card surface" style="justify-content:space-between; padding:12px 14px;">
          <strong style="font-family:var(--font-title); font-size:12.8px;">Kode &amp; Dampak Statistik Internal Layer</strong>
          <div class="det-code" id="prep-code-box" style="font-size:10px;"></div>
          <div id="prep-bn-meter" style="background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:10px 12px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S20: Pitfall #2 training=False
    slides.append(f"""
    <section class="slide" data-title="3.3 Jebakan #2 — Mengapa base_model(x, training=False)?" data-notes="Alokasi waktu: 2.5 menit. Jelaskan mekanisme BatchNormalization pada Keras 3: menjaga statistik running mean/variance ImageNet saat Fine-Tuning di batch kecil 16 foto.">
      <div class="kicker">BAB 3 &middot; JEBAKAN KRITIS #2 (BATCH NORMALIZATION)</div>
      <h2>Aturan Wajib Keras: Panggil <code>base_model(x, <span class="hl-green">training=False</span>)</code> Saat Fine-Tuning!</h2>
      <div class="grid-2" style="flex:1; min-height:0;">
        <div class="card" style="border-top:5px solid #4285F4; justify-content:space-between;">
          <span class="pill blue" style="width:fit-content;">KENAPA BATCHNORM BISA BERMASALAH?</span>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">Di Dalam MobileNetV2 Ada 50+ Layer <code>BatchNormalization</code>!</strong>
            <div style="font-size:11.6px; margin-top:3px;">Layer ini punya dua mode berbeda: saat <code>training=True</code> ia menormalkan fitur memakai rata-rata mini-batch saat itu (cuma 8–16 foto Frozen!) lalu menimpa statistik lama ImageNet.</div>
          </div>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;">
            <strong style="color:#C5221F;">Bahaya Jika <code>training=True</code> (Default!)</strong>
            <div style="font-size:11.6px; margin-top:3px;">Statistik rata-rata ImageNet yang sudah stabil hancur diguncang oleh batch kecil, membuat kurva validasi bergetar dan akurasi turun drastis!</div>
          </div>
        </div>

        <div class="card" style="border-top:5px solid #34A853; justify-content:space-between;">
          <span class="pill green" style="width:fit-content;">SOLUSI STANDAR TENSORFLOW / KERAS 3</span>
          <div class="det-code" style="font-size:10.4px;">
            base_model.trainable = True<br/>
            # Bekukan layer bawah + semua BatchNormalization!<br/>
            inp = keras.Input(shape=(224, 224, 3))<br/>
            x = preprocess_input(inp)<br/>
            <strong style="color:#81C995;">x = base_model(x, training=False) &lt;-- WAJIB!</strong><br/>
            x = keras.layers.GlobalAveragePooling2D()(x)<br/>
            out = keras.layers.Dense(5, activation="softmax")(x)
          </div>
          <div class="callout green" style="font-size:11.5px; padding:8px 11px;">
            <strong>Efek Cerdasnya:</strong> Bobot filter Conv2D atas tetap diperbarui halus (<code>LR=2e-5</code>), sementara <code>BatchNormalization</code> terkunci di mode inferensi yang stabil!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S21: QA #4
    slides.append(
        make_qa_slide(
            qa_id="qa4",
            qa_num=4,
            kicker="BAB 3 &middot; TANYA-JAWAB #4",
            title_html='Mengunci <span class="hl-green">BatchNorm</span> di Fine-Tuning',
            question_html="Saat melatih Tahap 2 (<em>Fine-Tuning</em>) di Keras, mengapa kita tetap menulis <code>x = base_model(inp, training=False)</code> walaupun <code>base_model.trainable = True</code> sudah dinyalakan?",
            choices=[
                "A. Supaya layer BatchNormalization di dalam base_model tetap memakai statistik ImageNet yang stabil dan tidak tertimpa batch kecil.",
                "B. Supaya seluruh model tidak pernah melatih bobot apa pun lagi selamanya.",
                "C. Supaya ukuran input berubah otomatis dari 224 menjadi 32 piksel.",
            ],
            answer_html="<strong>Benar: A!</strong> Menyetel <code>training=False</code> saat memanggil <code>base_model</code> tidak menghentikan pembaruan bobot Conv2D yang <code>trainable=True</code>, melainkan menjaga lapisan <code>BatchNormalization</code> tetap berjalan di mode inferensi yang stabil.",
            vis_q_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="16" y="25" width="248" height="135" rx="10" fill="#E8F0FE" stroke="#4285F4"/><text x="140" y="65" text-anchor="middle" font-family="Roboto Mono" font-size="10.2" fill="#202124">base_model.trainable = True</text><text x="140" y="92" text-anchor="middle" font-family="Roboto Mono" font-size="10.2" font-weight="700" fill="#137333">base_model(x, training=False)</text><text x="140" y="130" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#1A73E8">Tujuannya Apa?</text></svg>""",
            vis_a_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="16" y="25" width="248" height="135" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/><text x="140" y="65" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">BatchNorm Terjaga Stabil ✓</text><text x="140" y="96" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">Conv2D atas tetap belajar (LR=2e-5),</text><text x="140" y="116" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">Running Mean/Var ImageNet aman!</text></svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 2.0 menit. Kaidah penting resmi TensorFlow Transfer Learning Guide.",
            bar_color="green",
            correct_choice="A",
            data_title="Tanya-Jawab #4 — BatchNorm training=False",
        )
    )

    # =========================================================================
    # BAB 4: ALASAN ILMIAH PEMILIHAN MOBILENETV2 (S22–S24 · 5.0m)
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-yellow",
            kicker="BAB 4 &middot; PEMILIHAN MODEL PROYEK (BAB METODE)",
            title="Menyusun Alasan Ilmiah:<br/>Mengapa MobileNetV2?",
            description="Menimbang 6 kriteria praktis — akurasi, ukuran, kecepatan, ketersediaan Keras, dataset kecil, & batas Colab.",
            footer_label=FOOTER,
            data_title="Bab 4 — Alasan Ilmiah Pemilihan Model",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 4.",
        )
    )

    # S23: SIMULATOR #4 (Interactive Model Selection Criteria Matrix)
    slides.append(f"""
    <section class="slide" id="sim-crit-slide" data-title="4.1 Simulator #4 — Matriks Kriteria Pemilihan Model" data-notes="Alokasi waktu: 2.5 menit. Simulator #4: bandingkan skor 6 kriteria (Akurasi, Ukuran, Kecepatan, Keras, Data Kecil, Colab) untuk MobileNetV2, ResNet50, dan EfficientNetB0.">
      <div class="kicker">BAB 4 &middot; SIMULATOR INTERAKTIF KRITERIA PEMILIHAN MODEL</div>
      <h2>Simulator #4: <span class="hl-blue">Matriks Keputusan</span> Kandidat Bab Metode</h2>

      <div class="sim-bar pdf-keep-ui" id="sim-crit-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:5px 9px; gap:6px;">
        <div style="display:flex; gap:5px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="crit-play-btn" onclick="playCritSim()">&#9654; Play Profil</button>
          <button type="button" class="btn-ui outline" onclick="stepCritSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Profil</button>
          <button type="button" class="btn-ui outline" onclick="resetCritSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="crit-mode-bar">
          <button type="button" class="btn-ui" data-crit="colab" onclick="setCritMode('colab')">Profil Proyek Frozen (Colab + 143 Foto) ★</button>
          <button type="button" class="btn-ui outline" data-crit="server" onclick="setCritMode('server')">Profil Server GPU Besar (100rb Foto)</button>
        </div>
        <div class="kpi-row">
          <span class="pill green" id="crit-win-pill">Pemenang: MobileNetV2 ★</span>
        </div>
      </div>

      <div class="card" style="flex:1; min-height:0; justify-content:space-between; padding:11px 14px;">
        <table class="cmp-table" id="crit-table" style="font-size:10.8px;">
          <thead>
            <tr>
              <th>Kriteria Evaluasi</th>
              <th>MobileNetV2</th>
              <th>ResNet50</th>
              <th>EfficientNetB0</th>
            </tr>
          </thead>
          <tbody id="crit-tbody"></tbody>
        </table>
        <div class="callout green" id="crit-callout" style="font-size:11.6px; padding:8px 11px;"></div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S24: Scientific Justification Paragraph
    slides.append(f"""
    <section class="slide" data-title="4.2 Draf Alasan Pemilihan MobileNetV2 (Kandidat Bab Metode)" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan contoh paragraf ilmiah ringkas yang mengintegrasikan angka nyata p04_data.json sebagai bahan tugas output pertemuan 4.">
      <div class="kicker">BAB 4 &middot; PARAGRAF REKOMENDASI (SIAP BAB METODE)</div>
      <h2>Mengapa <span class="hl-green">MobileNetV2</span> Terpilih Sebagai Arsitektur Inti?</h2>
      <div class="grid-2" style="flex:1; min-height:0;">
        <div class="card surface" style="border-left:5px solid #34A853; justify-content:space-between; padding:14px 16px;">
          <span class="pill green" style="width:fit-content;">RINGKASAN PARAGRAF METODE</span>
          <p style="font-size:12.4px; line-height:1.58; color:#202124; margin:0;">
            &ldquo;Pada penelitian klasifikasi karakter Disney Frozen (<code>{n_tot} foto</code>), arsitektur <strong>MobileNetV2</strong> dipilih sebagai tulang punggung utama karena efisiensi <em>Depthwise Separable Convolution</em> &amp; <em>Inverted Residual</em> hanya menghasilkan <strong>{mob['total_params']:,} parameter ({mob['size_mb']} MB)</strong> &mdash; sekitar <strong>10&times; lebih ramping</strong> dibanding ResNet50 (<code>{res['size_mb']} MB</code>). Pada uji Transfer Learning 2 tahap bebas <em>leakage</em>, pembekuan dasar ImageNet dan pelatihan kepala <code>GAP + Dense(5)</code> (<code>{fe['trainable_params']:,}</code> parameter) meningkatkan akurasi validasi dari <code>{scr['final_val_acc']}%</code> (<em>from scratch</em>) menjadi <code>{fe['final_val_acc']}%</code>, lalu meningkat ke <strong>{ft['final_val_acc']}%</strong> setelah <em>fine-tuning</em> dengan <code>LR={ft['lr']}</code> dan <code>training=False</code>.&rdquo;
          </p>
          <div class="callout blue" style="font-size:11.3px; padding:7px 10px;">
            Seluruh angka berasal langsung dari eksekusi Keras nyata di <code>p04_data.json</code> (bukan karangan!).
          </div>
        </div>
        <div class="card" style="border-top:5px solid #4285F4; justify-content:space-between;">
          <span class="pill blue" style="width:fit-content;">RENCANA PIPELINE P05–P08</span>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.6px;">
            <strong>P05:</strong> Terapkan Group Split anti-leakage + desain skenario S1 &amp; S2 secara menyeluruh.
          </div>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11.6px;">
            <strong>P06:</strong> Bangun model baseline resmi MobileNetV2 beku (<code>baseline.keras</code>).
          </div>
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:11.6px;">
            <strong>P07–P08:</strong> Fine-Tuning lengkap dengan Callbacks (<code>EarlyStopping</code>, <code>ReduceLROnPlateau</code>) + audit <strong>Grad-CAM</strong> layer terakhir MobileNetV2 (<code>out_relu</code>)!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S25: ISTIRAHAT 5 MENIT
    # =========================================================================
    slides.append(f"""
    <section class="slide bg-yellow" data-title="Istirahat 5 Menit Sebelum Hands-On" data-notes="Alokasi waktu: 5.0 menit. Istirahat 5 menit sebelum masuk praktikum notebook P04_cnn_architectures_transfer_learning.ipynb.">
      <div class="divider-center">
        <div class="kicker">JEDA 5 MENIT &middot; PERSIAPAN PRAKTIKUM COLAB</div>
        <h1>Istirahat Sejenak ☕</h1>
        <p>Semua konsep evolusi CNN, rahasia ringan <strong>MobileNetV2</strong>, strategi Transfer Learning 2 tahap, serta jebakan <code>preprocess_input</code> &amp; <code>training=False</code> sudah kita bedah. Siapkan Google Colab untuk 50 menit praktik!</p>
        <div style="background:rgba(32,33,36,0.12); border:1.5px solid rgba(32,33,36,0.28); border-radius:12px; padding:10px 20px; font-family:var(--font-code); font-size:13px; color:#202124;">
          Notebook Praktik: <strong>{SESSION.notebook_student_path.name}</strong> (6 Langkah &middot; 8 # TODO)
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S26–S32: HANDS-ON VISUAL-FIRST (1.5m + 6×8.0m = 49.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="BAB 5 &middot; HANDS-ON TRANSFER LEARNING MOBILENETV2",
            title="Praktikum Notebook:<br/>MobileNetV2 pada Foto Frozen",
            description="Kita mempraktikkan langsung uji zero-shot ImageNet, benchmark 3 arsitektur, cek preprocess_input, membangun Base Beku + Head(5), hingga Fine-Tuning 2 tahap!",
            chips=[
                ("1", "Zero-Shot ImageNet", "Lihat label meleset pada Elsa"),
                ("2", "Banding 3 Model", "MobileNetV2 vs ResNet50 vs EffNet"),
                ("3", "Cek preprocess", "Verifikasi rentang [-1, +1]"),
                ("4", "Base Beku + Head", "trainable=False + Dense(5)"),
                ("5", "Latih Tahap 1", "Bandingkan vs From Scratch"),
                ("6", "Fine-Tune & Tabel", "training=False & bab Metode"),
            ],
            footer_label=FOOTER,
            data_title="Cover Hands-On P04 — 6 Langkah",
            notes="Alokasi waktu: 1.5 menit. Pandu peserta membuka notebook P04_cnn_architectures_transfer_learning.ipynb dan menjalankan Setup 3 tahap.",
            grid_3x2=True,
            env_strip=f"Notebook: <code>{SESSION.notebook_student_path.name}</code> &nbsp;|&nbsp; Dataset: <code>data/frozen_v1/</code> ({n_tot} foto) &nbsp;|&nbsp; Mode aman <code>SMOKE_TEST</code> siap!",
        )
    )

    ho_labels = [
        "1. Zero-Shot",
        "2. 3 Model",
        "3. preprocess",
        "4. Base Beku",
        "5. Tahap 1",
        "6. Fine-Tune",
    ]
    ho_specs = [
        {
            "step_num": 1,
            "stage_badge": "Langkah 1",
            "title": "Muat MobileNetV2 ImageNet & Uji Foto Frozen",
            "color": "blue",
            "goal": "Memuat <code>MobileNetV2(weights='imagenet', include_top=True)</code> dan mengamati prediksi aslinya yang meleset pada foto Elsa sebagai motivasi Transfer Learning.",
            "bullets": """
              <li><strong># TODO 1:</strong> Panggil <code>mobilenet_v2.preprocess_input()</code> sebelum memasukkan batch foto Elsa ke model ImageNet.</li>
              <li><strong>Observasi Nyata:</strong> Catat Top-3 tebakan ImageNet (mis. <code>Band_Aid</code> / benda mirip) pada foto Frozen!</li>
            """,
            "code": """# TODO 1: Siapkan input & prediksi ImageNet Top-3
inp_elsa = tf.keras.applications.mobilenet_v2.preprocess_input(arr_elsa[None, ...])
preds = mobilenet_full.predict(inp_elsa, verbose=0)""",
            "callout": "<strong>Poin Aha:</strong> Model tidak bodoh — kamus 1.000 kelas ImageNet memang tidak punya label 'Elsa'!",
            "theory_ref": "Slide 03–04",
            "img": "assets/P04/ho_step1_zeroshot.png",
            "cap": f"Hasil ImageNet pada Elsa: '{zs['elsa']['top3'][0]['label']}' ({zs['elsa']['top3'][0]['prob']}%).",
            "check": "Tampil foto Elsa beserta label ImageNet Top-3 tanpa error.",
        },
        {
            "step_num": 2,
            "stage_badge": "Langkah 2",
            "title": "Bandingkan MobileNetV2 vs ResNet50 vs EfficientNetB0",
            "color": "red",
            "goal": "Memeriksa jumlah layer, total parameter, serta perkiraan ukuran (MB) ke-3 arsitektur memakai <code>count_params()</code>.",
            "bullets": """
              <li><strong># TODO 2:</strong> Lengkapi pemanggilan arsitektur <code>ResNet50</code> &amp; hitung ukuran MB-nya untuk tabel perbandingan.</li>
              <li><strong>Output:</strong> Grafik batang ukuran MB ketiga model + cetak tabel komparasi.</li>
            """,
            "code": """# TODO 2: Hitung parameter & ukuran MB tiap arsitektur
tot_param = model.count_params()
ukuran_mb = round(tot_param * 4 / (1024 * 1024), 2)""",
            "callout": f"<strong>Terbukti:</strong> MobileNetV2 hanya <code>{mob['size_mb']} MB</code> vs ResNet50 <code>{res['size_mb']} MB</code>!",
            "theory_ref": "Slide 08–09",
            "img": "assets/P04/ho_step2_compare_models.png",
            "cap": "Grafik perbandingan ukuran bobot 3 model Keras (MB).",
            "check": "Tabel 3 model tampil bersih &amp; assertion ukuran MobileNetV2 paling ringan lolos.",
        },
        {
            "step_num": 3,
            "stage_badge": "Langkah 3",
            "title": "Verifikasi Skala preprocess_input ([-1, +1])",
            "color": "yellow",
            "goal": "Membuktikan rentang nilai piksel setelah <code>preprocess_input</code> berada tepat pada <code>[-1.0, +1.0]</code> dan memplot histogramnya.",
            "bullets": """
              <li><strong># TODO 3:</strong> Jalankan <code>preprocess_input</code> pada salinan array float32 dan verifikasi batas min/max dengan <code>assert</code>.</li>
            """,
            "code": """# TODO 3: Pastikan hasil preprocess_input ada di [-1.0, +1.0]
arr_scaled = tf.keras.applications.mobilenet_v2.preprocess_input(arr_f32.copy())
assert arr_scaled.min() >= -1.01 and arr_scaled.max() <= 1.01""",
            "callout": "<strong>Anti-Jebakan:</strong> Salah menyambungkan skala <code>[0..255]</code> menjatuhkan akurasi hingga ke <code>20%</code>!",
            "theory_ref": "Slide 18–19",
            "img": "assets/P04/ho_step3_preprocess.png",
            "cap": "Histogram sebaran piksel tepat di antara -1.0 hingga +1.0.",
            "check": "Histogram terplot rapi dan kedua garis batas merah <code>-1</code> &amp; <code>+1</code> sesuai.",
        },
        {
            "step_num": 4,
            "stage_badge": "Langkah 4",
            "title": "Bangun Base Beku + Head Baru (GAP + Dropout + Dense 5)",
            "color": "green",
            "goal": "Merakit arsitektur Transfer Learning Tahap 1 dengan <code>base_model.trainable = False</code> dan mengecek jumlah parameter dilatih (<code>6,405</code>).",
            "bullets": """
              <li><strong># TODO 4A:</strong> Kunci seluruh bobot backbone memakai <code>base_model.trainable = False</code>.</li>
              <li><strong># TODO 4B:</strong> Panggil <code>base_model(x, training=False)</code> dan sambungkan <code>GlobalAveragePooling2D() + Dense(5)</code>.</li>
            """,
            "code": """# TODO 4B: Panggil base_model dengan training=False lalu pasang Head
x = base_model(x_scaled, training=False)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
out = tf.keras.layers.Dense(len(CLASS_NAMES), activation="softmax")(x)""",
            "callout": "<strong>Hanya 0.28% Dilatih:</strong> Cukup <code>6,405</code> param baru untuk memetakan 1.280 fitur ke 5 tokoh Frozen!",
            "theory_ref": "Slide 12 & 20",
            "img": "assets/P04/ho_step4_frozen_base.png",
            "cap": "Perbandingan jumlah parameter beku (2.25M) vs Head baru dilatih (6.405).",
            "check": "<code>sum(trainable_weights) == 6405</code> terverifikasi lewat <code>assert</code>!",
        },
        {
            "step_num": 5,
            "stage_badge": "Langkah 5",
            "title": "Latih Tahap 1 (Feature Extraction) vs From Scratch",
            "color": "blue",
            "goal": "Melatih <em>Head</em> baru pada split Train Frozen dan membandingkan lonjakan kurva validasinya terhadap model <em>From Scratch</em>.",
            "bullets": """
              <li><strong># TODO 5:</strong> Compile model dengan <code>Adam(1e-3)</code> &amp; <code>sparse_categorical_crossentropy</code> lalu jalankan <code>.fit()</code>.</li>
            """,
            "code": """# TODO 5: Compile & latih Head Tahap 1 pada data Frozen
model_tl.compile(optimizer=tf.keras.optimizers.Adam(1e-3),
                 loss="sparse_categorical_crossentropy", metrics=["accuracy"])
hist_fe = model_tl.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=EPOCHS_FE)""",
            "callout": "<strong>Terlihat Bedanya:</strong> Tanpa menunggu ratusan epoch, akurasi validasi langsung menanjak tajam!",
            "theory_ref": "Slide 14–15",
            "img": "assets/P04/ho_step5_transfer_eval.png",
            "cap": "Kurva perbandingan validasi: Base Beku mengungguli From Scratch.",
            "check": "Grafik kurva tampil tanpa error dan model tersimpan aman sebagai <code>.keras</code>.",
        },
        {
            "step_num": 6,
            "stage_badge": "Langkah 6",
            "title": "Fine-Tuning 25 Layer Atas + Ekspor Tabel Kriteria",
            "color": "green",
            "goal": "Membuka 25 layer teratas (kecuali <code>BatchNormalization</code>!), melatih ulang dengan <code>LR = 2e-5</code>, dan menyimpan tabel seleksi model ke <code>results/</code>.",
            "bullets": """
              <li><strong># TODO 6:</strong> Pastikan semua <code>BatchNormalization</code> tetap terkunci (<code>trainable = False</code>) sebelum compile <code>Adam(2e-5)</code>!</li>
              <li><strong>Output Akhir:</strong> Simpan <code>results/p04_model_selection.csv</code> untuk draf Bab Metode!</li>
            """,
            "code": """# TODO 6: Kunci BatchNormalization saat Fine-Tuning Tahap 2
for layer in base_model.layers:
    if isinstance(layer, tf.keras.layers.BatchNormalization):
        layer.trainable = False""",
            "callout": "<strong>Siap P05–P08:</strong> Fondasi MobileNetV2 &amp; tabel alasan ilmiah pemilihan model resmi tuntas!",
            "theory_ref": "Slide 20 & 24",
            "img": "assets/P04/ho_step6_selection_table.png",
            "cap": "Ringkasan akurasi uji kondisi ramai lintas strategi & ekspor CSV.",
            "check": "File <code>results/p04_model_selection.csv</code> dan <code>results/p04_mobilenetv2_demo.keras</code> tersimpan bersih!",
        },
    ]

    for sp_ho in ho_specs:
        slides.append(
            make_handson_step_slide(
                step_num=sp_ho["step_num"],
                step_labels=ho_labels,
                stage_badge=sp_ho["stage_badge"],
                title=sp_ho["title"],
                kicker=f"HANDS-ON LANGKAH {sp_ho['step_num']}/6 &middot; TRANSFER LEARNING",
                notebook_name=SESSION.notebook_student_path.name,
                goal_html=sp_ho["goal"],
                bullets_html=sp_ho["bullets"],
                code_snippet=sp_ho["code"],
                callout_html=sp_ho["callout"],
                color=sp_ho["color"],
                footer_label=FOOTER,
                notes=f"Alokasi waktu: 8.0 menit. Pandu peserta mengisi # TODO langkah {sp_ho['step_num']} di notebook.",
                theory_ref=sp_ho["theory_ref"],
                output_img=sp_ho["img"],
                output_caption=sp_ho["cap"],
                checklist_html=sp_ho["check"],
            )
        )

    # =========================================================================
    # S33: MINI-CHALLENGE (6.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Mini-Challenge — Audit Kode Transfer Learning & Tabel Metode" data-notes="Alokasi waktu: 6.5 menit. Minta peserta mendiagnosis 4 bug Transfer Learning pada cuplikan kode dan melengkapi kesimpulan pemilihan MobileNetV2.">
      <div class="kicker">MINI-CHALLENGE (6.5 MENIT) &middot; DOKTER TRANSFER LEARNING</div>
      <h2>Temukan <span class="hl-red">4 Kesalahan Kritis</span> pada Kode Transfer Learning Berikut!</h2>
      <div class="det-grid">
        <div class="det-card" style="border-top:4px solid #EA4335;">
          <div style="display:flex; justify-content:space-between;"><strong style="color:#C5221F;">Bug #1 &middot; Skala Input</strong><span class="pill red" style="font-size:9px;">Cek Input</span></div>
          <div class="det-code">x = imgs_0_to_255<br/>out = mobilenet_base(x)  # lupa preprocess_input!</div>
          <div class="callout yellow" style="font-size:11px; padding:6px 9px;"><strong>Diagnosa:</strong> Skala <code>[0..255]</code> menjatuhkan akurasi ke ~20%; wajib <code>preprocess_input</code> (<code>[-1,+1]</code>)!</div>
        </div>
        <div class="det-card" style="border-top:4px solid #FBBC04;">
          <div style="display:flex; justify-content:space-between;"><strong style="color:#B06000;">Bug #2 &middot; Learning Rate</strong><span class="pill yellow" style="font-size:9px;">Cek Fine-Tuning</span></div>
          <div class="det-code">base_model.trainable = True<br/>model.compile(Adam(1e-2), ...)  # LR terlalu besar!</div>
          <div class="callout yellow" style="font-size:11px; padding:6px 9px;"><strong>Diagnosa:</strong> LR <code>1e-2</code> langsung menghancurkan bobot ImageNet; gunakan <code>~2e-5</code>!</div>
        </div>
        <div class="det-card" style="border-top:4px solid #34A853;">
          <div style="display:flex; justify-content:space-between;"><strong style="color:#137333;">Bug #3 &middot; BatchNorm Mode</strong><span class="pill green" style="font-size:9px;">Cek Fine-Tuning</span></div>
          <div class="det-code"># Saat Fine-Tuning:<br/>x = base_model(inp, training=True)</div>
          <div class="callout yellow" style="font-size:11px; padding:6px 9px;"><strong>Diagnosa:</strong> Statistik running BatchNorm hancur oleh batch mini; panggil <code>training=False</code>!</div>
        </div>
        <div class="det-card" style="border-top:4px solid #4285F4;">
          <div style="display:flex; justify-content:space-between;"><strong style="color:#1A73E8;">Bug #4 &middot; Pilihan Model</strong><span class="pill blue" style="font-size:9px;">Cek Bab Metode</span></div>
          <div class="det-code"># Dataset cuma 143 foto:<br/>base = VGG16(include_top=False) + Flatten()</div>
          <div class="callout yellow" style="font-size:11px; padding:6px 9px;"><strong>Diagnosa:</strong> VGG16+Flatten meledakkan parameter (&gt;25M!); pakai <code>MobileNetV2 + GAP</code> (8.64 MB)!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S34: COVER EVALUASI (0.5m) + S35–S39: KUIS 5 SOAL (5 × 1.5m = 7.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="EVALUASI AKHIR &middot; 5 SOAL KUIS P04",
            title="Uji Pemahaman:<br/>CNN &amp; Transfer Learning",
            description="Jawab 5 pertanyaan inti seputar efisiensi MobileNetV2, Feature Extraction vs Fine-Tuning, serta jebakan preprocess_input & BatchNorm.",
            chips=[
                ("1–2", "MobileNetV2", "Depthwise & Inverted Res"),
                ("3–4", "2 Tahap TL", "Base Beku vs LR Kecil"),
                ("5", "Kode Aman", "preprocess & training=False"),
            ],
            footer_label=FOOTER,
            data_title="Cover Evaluasi Kuis P04",
            notes="Alokasi waktu: 0.5 menit. Masuk kuis 5 soal.",
        )
    )

    quiz_specs = [
        {
            "num": 1,
            "kicker": "KUIS 1/5 &middot; KONSEP RESNET & DEPTHWISE",
            "data_title": "Kuis 1/5 — Residual & Depthwise",
            "title_html": 'Fungsi <span class="hl-blue">Residual Skip Connection</span>',
            "question_html": "Masalah utama apa yang dipecahkan oleh <strong>Residual / Skip Connection (<code>+x</code>)</strong> pada arsitektur ResNet dan blok MobileNetV2?",
            "choices": [
                "A. Menghapus seluruh kebutuhan GPU saat inferensi.",
                "B. Mencegah hilangnya sinyal belajar/gradien (vanishing gradient) saat layer dibuat sangat dalam.",
                "C. Mengubah gambar berwarna RGB menjadi gambar hitam-putih 1 kanal.",
            ],
            "correct": "B",
            "answer": "<strong>Jawaban: B.</strong> Jalur pintas <code>+x</code> memberi jembatan langsung bagi gradien agar layer awal tetap bisa belajar lancar pada jaringan yang sangat dalam.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E8F0FE" stroke="#4285F4"/><text x="140" y="75" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#1A73E8">F(x) + x (Skip Connection)</text><text x="140" y="112" text-anchor="middle" font-family="Roboto" font-size="10.2" fill="#202124">Masalah apa yang diselesaikan?</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853"/><text x="140" y="75" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">Anti Vanishing Gradient ✓</text><text x="140" y="108" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">Gradien mengalir mulus melewati tol +x</text></svg>""",
            "color": "blue",
        },
        {
            "num": 2,
            "kicker": "KUIS 2/5 &middot; STRATEGI TRANSFER LEARNING",
            "data_title": "Kuis 2/5 — Feature Extraction vs Fine-Tuning",
            "title_html": 'Beda <span class="hl-red">Base Beku</span> vs <span class="hl-green">Fine-Tuning</span>',
            "question_html": "Perbedaan utama antara tahap <strong>Feature Extraction</strong> (Tahap 1) dengan <strong>Fine-Tuning</strong> (Tahap 2) pada MobileNetV2 adalah...",
            "choices": [
                "A. Feature Extraction membekukan seluruh Base Model dan hanya melatih Head baru; Fine-Tuning membuka sebagian layer atas Base untuk disesuaikan dengan LR mini.",
                "B. Feature Extraction memakai LR=1.0, sedangkan Fine-Tuning membuang semua bobot ImageNet.",
                "C. Feature Extraction hanya bekerja untuk file PNG, sedangkan Fine-Tuning untuk JPG.",
            ],
            "correct": "A",
            "answer": "<strong>Jawaban: A.</strong> Di Tahap 1 hanya <code>6,405</code> param Head yang dilatih sementara Base ImageNet beku. Di Tahap 2 barulah top layers Base dibuka agar menyesuaikan ciri spesifik figurin Frozen.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#FCE8E6" stroke="#EA4335"/><text x="140" y="75" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#C5221F">Tahap 1 vs Tahap 2</text><text x="140" y="110" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#202124">Base Beku vs Buka Top Layers</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853"/><text x="140" y="72" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#137333">1. Base Beku (6.405 param)</text><text x="140" y="106" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#1A73E8">2. Fine-Tune Atas (LR=2e-5) ✓</text></svg>""",
            "color": "red",
        },
        {
            "num": 3,
            "kicker": "KUIS 3/5 &middot; EFISIENSI MOBILENETV2",
            "data_title": "Kuis 3/5 — Mengapa MobileNetV2 Ringan",
            "title_html": 'Alasan <span class="hl-green">MobileNetV2</span> Terpilih',
            "question_html": f"Mengapa proyek dengan {n_tot} foto di Google Colab lebih memilih <strong>MobileNetV2 ({mob['size_mb']} MB)</strong> daripada ResNet50 ({res['size_mb']} MB)?",
            "choices": [
                "A. Karena MobileNetV2 jauh lebih ringan & cepat berkat Depthwise Separable Conv sehingga kecil risiko kehabisan memori & overfitting di dataset kecil.",
                "B. Karena ResNet50 tidak bisa memprediksi gambar berukuran 224x224.",
                "C. Karena MobileNetV2 tidak membutuhkan data validation.",
            ],
            "correct": "A",
            "answer": "<strong>Jawaban: A.</strong> Bobot yang ramping (~10&times; lebih kecil dari ResNet50) membuat eksperimen cepat, ramah GPU gratis Colab, dan pas untuk ~143 foto.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853"/><text x="140" y="75" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">8.64 MB vs 90.02 MB</text><text x="140" y="110" text-anchor="middle" font-family="Roboto" font-size="10.2" fill="#202124">Mengapa MobileNetV2 menang di Frozen?</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/><text x="140" y="75" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">Ringan, Cepat, Anti-Overfit ✓</text><text x="140" y="108" text-anchor="middle" font-family="Roboto Mono" font-size="9.8" fill="#202124">Depthwise Conv + Inverted Residual</text></svg>""",
            "color": "green",
        },
        {
            "num": 4,
            "kicker": "KUIS 4/5 &middot; JEBAKAN PREPROCESS_INPUT",
            "data_title": "Kuis 4/5 — Skala Input MobileNetV2",
            "title_html": 'Rentang Wajib <span class="hl-yellow">preprocess_input</span>',
            "question_html": "Agar bobot ImageNet <code>MobileNetV2</code> bekerja optimal, angka piksel gambar <code>[0..255]</code> harus diubah oleh <code>preprocess_input</code> menjadi rentang...",
            "choices": [
                "A. [0, 1000]",
                "B. [-1.0, +1.0]",
                "C. [-255, 0]",
            ],
            "correct": "B",
            "answer": "<strong>Jawaban: B.</strong> Rumus <code>(x / 127.5) - 1.0</code> pada MobileNetV2 menempatkan piksel tepat di <code>[-1.0, +1.0]</code> sesuai pelatihan awalnya di ImageNet.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#FEF7E0" stroke="#FBBC04"/><text x="140" y="75" text-anchor="middle" font-family="Roboto Mono" font-size="10.5" fill="#202124">[0..255] -&gt; preprocess_input -&gt; ?</text><text x="140" y="110" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#B06000">Rentang Skala MobileNetV2?</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/><text x="140" y="75" text-anchor="middle" font-family="Poppins" font-size="12.5" font-weight="700" fill="#137333">[-1.0, +1.0] ✓</text><text x="140" y="108" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#202124">(pixel / 127.5) - 1.0</text></svg>""",
            "color": "yellow",
        },
        {
            "num": 5,
            "kicker": "KUIS 5/5 &middot; ATURAN FINE-TUNING",
            "data_title": "Kuis 5/5 — Parameter training=False",
            "title_html": 'Kewajiban <span class="hl-blue">training=False</span>',
            "question_html": "Saat menjalankan Fine-Tuning MobileNetV2 di Keras, argumen apa yang wajib disertakan ketika memanggil <code>base_model</code> agar statistik lapisan <code>BatchNormalization</code> tidak goyang?",
            "choices": [
                "A. training=False",
                "B. include_top=True",
                "C. weights=None",
            ],
            "correct": "A",
            "answer": "<strong>Jawaban: A.</strong> Menulis <code>base_model(x, training=False)</code> mengunci statistik running BatchNorm agar tetap stabil selama fine-tuning.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E8F0FE" stroke="#4285F4"/><text x="140" y="75" text-anchor="middle" font-family="Roboto Mono" font-size="10.2" fill="#202124">base_model(x, ____ = ____)</text><text x="140" y="110" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#1A73E8">Isian yang Benar?</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/><text x="140" y="75" text-anchor="middle" font-family="Roboto Mono" font-size="11.5" font-weight="700" fill="#137333">training=False ✓</text><text x="140" y="108" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">Statistik BatchNorm aman terjaga!</text></svg>""",
            "color": "blue",
        },
    ]
    for q in quiz_specs:
        slides.append(
            make_qa_slide(
                qa_id=f"quiz-p04-{q['num']}",
                qa_num=q["num"],
                kicker=q["kicker"],
                title_html=q["title_html"],
                question_html=q["question_html"],
                choices=q["choices"],
                answer_html=q["answer"],
                vis_q_html=q["vis_q"],
                vis_a_html=q["vis_a"],
                footer_label=FOOTER,
                notes=f"Alokasi waktu: 1.5 menit. Kuis {q['num']}/5: beri waktu peserta menebak opsi A/B/C sebelum membuka jawaban.",
                bar_color=q["color"],
                correct_choice=q["correct"],
                data_title=q["data_title"],
                quiz_progress_idx=q["num"],
                quiz_total=5,
            )
        )

    # =========================================================================
    # S40: KAMUS ISTILAH (2.5m)
    # =========================================================================
    slides.append(
        make_glossary_slide(
            kicker="KAMUS ISTILAH SANTAI &middot; P04 ARSITEKTUR CNN &amp; TRANSFER LEARNING",
            title_html='Kamus <span class="hl-green">14 Istilah Inti</span> Transfer Learning',
            footer_label=FOOTER,
            notes="Alokasi waktu: 2.5 menit. Ajak peserta meninjau daftar istilah beserta tautan nomor slide SXX.",
            root_id="dict-p04",
            groups=[
                {
                    "ch": "b1",
                    "color": "b1",
                    "col": "left",
                    "label": "Bab 1: Evolusi & MobileNetV2",
                    "heading": "Bab 1: Evolusi CNN &amp; MobileNetV2",
                    "grow": True,
                    "items": [
                        ("Residual / Skip (+x)", "Jalur pintas penyalur sinyal agar gradien jaringan dalam tidak hilang.", 6, "residual skip resnet"),
                        ("Depthwise Separable", "Memecah konvolusi 2D jadi Depthwise 3x3 per-kanal + Pointwise 1x1 (~9x hemat).", 7, "depthwise separable pointwise"),
                        ("Inverted Residual", "Blok sempit -> mekar 6x -> sempit lagi dengan skip connection di ujung ramping.", 7, "inverted residual"),
                        ("Linear Bottleneck", "Pintu keluar blok yang ramping tanpa ReLU agar informasi fitur tidak terpotong.", 7, "linear bottleneck"),
                        ("ImageNet (1000 Kelas)", "Dataset raksasa (>1,2 juta foto) tempat bobot awal model CNN dilatih.", 3, "imagenet pretrained"),
                        ("Zero-Shot Prediction", "Memakai model pretrained langsung tanpa melatih ulang sama sekali.", 3, "zero shot"),
                        ("GAP (Global Avg Pool)", "Meringkas peta ciri 7x7x1280 menjadi vektor 1.280 angka tanpa ledakan bobot.", 12, "gap pooling"),
                    ],
                },
                {
                    "ch": "b2",
                    "color": "b2",
                    "col": "right",
                    "label": "Bab 2–4: Transfer Learning & Kode",
                    "heading": "Bab 2–4: Transfer Learning &amp; Praktik Keras",
                    "grow": True,
                    "items": [
                        ("Transfer Learning", "Meminjam pengetahuan model terlatih (ImageNet) untuk tugas baru berdata kecil.", 12, "transfer learning"),
                        ("include_top=False", "Melepas kepala klasifikasi 1.000 kelas ImageNet agar bisa diganti 5 kelas Frozen.", 12, "include top head"),
                        ("Feature Extraction", "Tahap 1: Base dibekukan (trainable=False), hanya melatih Head baru.", 13, "feature extraction base beku"),
                        ("Fine-Tuning", "Tahap 2: Membuka sebagian layer atas Base &amp; melatih ulang dengan LR sangat kecil.", 13, "fine tuning lr kecil"),
                        ("Catastrophic Forgetting", "Kerusakan bobot terlatih ImageNet akibat error besar &amp; LR terlalu tinggi.", 16, "forgetting rusak"),
                        ("preprocess_input", "Penyekala piksel wajib model pretrained ([-1, +1] untuk MobileNetV2).", 18, "preprocess input skala"),
                        ("training=False", "Argumen wajib memanggil Base agar statistik BatchNormalization tetap stabil.", 20, "training false batchnorm"),
                    ],
                },
            ],
        )
    )

    # =========================================================================
    # S41: 3 POIN UTAMA (2.0m) + S42: CLOSING (1.0m) + S43–S44: REFERENSI (0m)? Wait: let's check slide count!
    # Wait: S01..S04(4) + S05..S10(6) + S11..S16(6) + S17..S21(5) + S22..S24(3) + S25(1) + S26..S32(7) + S33(1) + S34..S39(6) + S40(1) = 40!
    # Wait: 40 + S41(3 Poin) + S42(Closing) + S43..S44(2 Ref) = 44 slides! Let's check exact sum in notes!
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P04",
            title_html='3 Poin Utama <span class="hl-green">Arsitektur CNN &amp; Transfer Learning</span>',
            kicker="RANGKUMAN SESI &middot; P04",
            pillars=[
                {
                    "bar": "blue",
                    "badge": "PILIHAN MODEL UTAMA ★",
                    "title": "MobileNetV2 (8.64 MB)",
                    "bullets": [
                        "Memadukan <strong>Depthwise Separable Conv</strong>, <strong>Inverted Residual</strong>, dan <strong>Linear Bottleneck</strong>.",
                        f"~10&times; lebih ringan dibanding ResNet50 ({res['size_mb']} MB), cepat di Colab, dan ramah dataset kecil.",
                    ],
                    "strip_html": f"<span>ResNet ({res['size_mb']}MB)</span><span>&rarr;</span><strong style='color:#137333;'>MobV2 ({mob['size_mb']}MB)</strong>",
                    "foot_cls": "blue",
                    "foot_html": "Siap masuk Bab Metode proyek!",
                },
                {
                    "bar": "red",
                    "badge": "STRATEGI 2 TAHAP",
                    "title": "Bekukan Base Lalu Fine-Tune",
                    "bullets": [
                        f"<strong>Tahap 1:</strong> Base beku + latih Head <code>{fe['trainable_params']:,}</code> param (<code>{scr['final_val_acc']}% &rarr; {fe['final_val_acc']}%</code>).",
                        f"<strong>Tahap 2:</strong> Buka 25 layer atas dengan <code>LR={ft['lr']}</code> menaikkan Val ke <strong>{ft['final_val_acc']}%</strong>!",
                    ],
                    "strip_html": f"<span>{scr['final_val_acc']}%</span><span>&rarr;</span><span>{fe['final_val_acc']}%</span><span>&rarr;</span><strong style='color:#137333;'>{ft['final_val_acc']}%</strong>",
                    "foot_cls": "red",
                    "foot_html": "Terbukti di Frozen v1!",
                },
                {
                    "bar": "green",
                    "badge": "2 DISIPLIN KODE WAJIB",
                    "title": "[-1,+1] &amp; training=False",
                    "bullets": [
                        "Gunakan <code>mobilenet_v2.preprocess_input</code> (<code>[-1, +1]</code>) agar aktivasi tidak jenuh.",
                        "Panggil <code>base_model(x, training=False)</code> &amp; kunci <code>BatchNorm</code> saat Fine-Tuning.",
                    ],
                    "strip_html": "<span>[-1, +1] ✓</span><span>&nbsp;|&nbsp;</span><strong style='color:#137333;'>training=False ✓</strong>",
                    "foot_cls": "green",
                    "foot_html": "Siap masuk Fase Eksperimen (P05)!",
                },
            ],
            banner_left_html='<strong style="color:#137333;">&#10003; P04 Tuntas!</strong> &nbsp;&middot;&nbsp; Kamus 14 Istilah: <strong style="color:#1A73E8;">Slide 40</strong> &nbsp;&middot;&nbsp; Referensi: <strong style="color:#B06000;">Slide 43–44</strong>',
            banner_quote="&ldquo;Transfer Learning memungkinkan dataset kecil melompat jauh dengan meminjam ketajaman mata model terlatih.&rdquo;",
            footer_label=FOOTER,
            notes="Alokasi waktu: 2.0 menit. Rekap 3 poin utama P04.",
        )
    )

    slides.append(
        make_closing_slide(
            session_id="P04",
            status_badge="&#10003; Fondasi P01–P04 Selesai!",
            headline_html='<span style="color:#1A73E8;">Fase Fondasi Tuntas</span>: Kini kita siap menjalankan eksperimen <span style="color:#137333;">MobileNetV2 Transfer Learning</span> bebas leakage di <span style="color:#B06000;">P05–P08</span>!',
            subtext_html='Terima kasih sudah menuntaskan <strong style="color:#202124;">P04 — Arsitektur CNN &amp; Transfer Learning</strong>. Sampai jumpa di <strong style="color:#1A73E8;">P05 — Metodologi Data: Splitting &amp; Desain Eksperimen</strong>!',
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Tutup sesi P04 dan beri pratinjau masuknya ke Fase Eksperimen (P05).",
        )
    )

    # S43–S44: 2 REFERENSI RESMI (0.0m, strictly PLAN.md P7 links!)
    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 1 (TRANSFER LEARNING &amp; MOBILENETV2)",
            title_html='Referensi Resmi: <span class="hl-green">MobileNetV2</span> &amp; <span class="hl-blue">Transfer Learning Keras</span>',
            cards=[
                {
                    "num": 1,
                    "title": "TensorFlow — Transfer Learning & Fine-tuning (Bahasa Indonesia)",
                    "url": "https://www.tensorflow.org/tutorials/images/transfer_learning?hl=id",
                    "tag": "Tutorial Utama",
                    "desc": "Panduan resmi langkah demi langkah membekukan MobileNetV2, training=False, dan fine-tuning dengan learning rate kecil.",
                    "ctx": "Bab 2–3 (S12–S20)",
                    "accent": "acc-green",
                    "featured": True,
                },
                {
                    "num": 2,
                    "title": "Sandler dkk. — MobileNetV2: Inverted Residuals and Linear Bottlenecks (CVPR 2018)",
                    "url": "https://arxiv.org/abs/1801.04381",
                    "tag": "Paper Resmi",
                    "tag_cls": "doc",
                    "desc": "Paper asli penemu arsitektur MobileNetV2 yang membahas blok Inverted Residual dan Linear Bottleneck secara mendalam.",
                    "ctx": "Bab 1 (S06–S07)",
                    "accent": "acc-blue",
                },
                {
                    "num": 3,
                    "title": "Roboflow — How to Train MobileNetV2 on a Custom Dataset",
                    "url": "https://roboflow.com/blog/how-to-train-mobilenetv2-on-a-custom-dataset",
                    "tag": "Praktik CV",
                    "desc": "Studi kasus melatih MobileNetV2 pada foto objek kustom lengkap dari persiapan gambar hingga prediksi.",
                    "ctx": "Bab 4 & Hands-On",
                    "accent": "acc-yellow",
                    "num_cls": "dark",
                },
                {
                    "num": 4,
                    "title": "Yosinski dkk. — How Transferable are Features in Deep Neural Networks?",
                    "url": "https://arxiv.org/abs/1411.1792",
                    "tag": "Paper Klasik",
                    "tag_cls": "doc",
                    "desc": "Pembuktian ilmiah mengapa layer awal CNN menangkap tepi/warna universal sedangkan layer akhir spesifik ke label tugas.",
                    "ctx": "Bab 2 (S13)",
                    "accent": "acc-red",
                },
                {
                    "num": 5,
                    "title": "He dkk. — Deep Residual Learning for Image Recognition (ResNet)",
                    "url": "https://arxiv.org/abs/1512.03385",
                    "tag": "Paper Klasik",
                    "tag_cls": "doc",
                    "desc": "Paper klasik yang memperkenalkan Residual Skip Connection (+x) untuk memecahkan degradasi jaringan dalam.",
                    "ctx": "Bab 1 (S06)",
                    "accent": "acc-blue",
                },
                {
                    "num": 6,
                    "title": "Coursera (DeepLearning.AI) — CNN Week 1 Foundations",
                    "url": "https://www.coursera.org/learn/convolutional-neural-networks",
                    "tag": "Kursus",
                    "desc": "Penjelasan visual terstruktur mengenai arsitektur klasik hingga transfer learning modern.",
                    "ctx": "Bab 1–2",
                    "accent": "acc-green",
                },
            ],
            route_title="Rute Belajar Mandiri P04 (Tahap 1–3):",
            route_steps=[
                ("#137333", "1. Tutorial Resmi:", "Ikuti tutorial Transfer Learning TensorFlow berbahasa Indonesia untuk menyegarkan alur 2 tahap."),
                ("#1A73E8", "2. Paper MobileNetV2:", "Tinjau diagram Inverted Residual & Linear Bottleneck di bagian awal paper Sandler dkk."),
                ("#C5221F", "3. Eksperimen Mandiri:", "Ubah jumlah layer terbuka di notebook P04 untuk mengamati perubahan akurasi validasi."),
            ],
            footer_label=FOOTER,
            notes="Alokasi waktu: 0.0 menit. Referensi resmi dari PLAN.md bagian 1.",
            data_title="Referensi Materi — Bagian 1",
        )
    )

    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 2 (KERAS PREPROCESSING &amp; BENCHMARK)",
            title_html='Referensi Lanjutan: <span class="hl-blue">Keras Applications</span> &amp; <span class="hl-red">Interpretasi</span>',
            cards=[
                {
                    "num": 1,
                    "title": "Keras Applications — MobileNetV2, ResNet50 & EfficientNetB0 [CEK LINK]",
                    "url": "https://keras.io/api/applications/",
                    "tag": "Dokumentasi",
                    "tag_cls": "code",
                    "desc": "Dokumentasi resmi daftar model pretrained Keras beserta spesifikasi fungsi preprocess_input tiap arsitektur.",
                    "ctx": "Bab 1 & 3 (S08, S18)",
                    "accent": "acc-blue",
                    "featured": True,
                },
                {
                    "num": 2,
                    "title": "CNN Explainer — Interactive Convolutional Neural Network Tool [CEK LINK]",
                    "url": "https://poloclub.github.io/cnn-explainer/",
                    "tag": "Interaktif",
                    "tag_cls": "code",
                    "desc": "Melihat kembali cara filter Conv2D bekerja dari input hingga aktivasi Softmax di browser.",
                    "ctx": "Dasar CNN (S06)",
                    "accent": "acc-yellow",
                    "num_cls": "dark",
                },
                {
                    "num": 3,
                    "title": "Stanford CS231n — Convolutional Networks & Transfer Learning [CEK LINK]",
                    "url": "https://cs231n.github.io/transfer-learning/",
                    "tag": "Catatan Kuliah",
                    "tag_cls": "doc",
                    "desc": "Matriks kapan memilih Feature Extraction vs Fine-Tuning berdasarkan ukuran & kemiripan dataset.",
                    "ctx": "Bab 2 (S13)",
                    "accent": "acc-green",
                },
                {
                    "num": 4,
                    "title": "3Blue1Brown — Neural Networks Playlist",
                    "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi",
                    "tag": "Video",
                    "desc": "Meninjau kembali cara gradient descent dan learning rate bekerja saat melatih Head dan Fine-Tuning.",
                    "ctx": "Dasar NN (S16)",
                    "accent": "acc-red",
                },
                {
                    "num": 5,
                    "title": "TensorFlow Guide — Save & Load Keras Models (.keras) [CEK LINK]",
                    "url": "https://www.tensorflow.org/tutorials/keras/save_and_load",
                    "tag": "Dokumentasi",
                    "tag_cls": "code",
                    "desc": "Standar menyimpan dan memuat ulang model Transfer Learning memakai format modern .keras.",
                    "ctx": "Hands-On Langkah 5–6",
                    "accent": "acc-blue",
                },
                {
                    "num": 6,
                    "title": "Dumoulin & Visin — A Guide to Convolution Arithmetic (arXiv)",
                    "url": "https://arxiv.org/abs/1603.07285",
                    "tag": "Panduan Teknis",
                    "tag_cls": "doc",
                    "desc": "Referensi dimensi feature map (224x224 -> 7x7) pada berbagai stride & padding arsitektur CNN.",
                    "ctx": "Bab 1 (S07)",
                    "accent": "acc-green",
                },
            ],
            route_title="Persiapan Sebelum Pertemuan Berikutnya (P05):",
            route_steps=[
                ("#1A73E8", "1. Simpan Hasil:", "Pastikan tabel p04_model_selection.csv & kesimpulan MobileNetV2 tersimpan rapi."),
                ("#B06000", "2. Cek Skala:", "Ingat perbedaan skala MobileNetV2 [-1,+1] vs EfficientNet [0..255] di Keras."),
                ("#137333", "3. Masuk Eksperimen:", "Di P05 kita akan merancang eksperimen S1 vs S2 dengan pembagian split ketat!"),
            ],
            footer_label=FOOTER,
            notes="Alokasi waktu: 0.0 menit. Referensi lanjutan P04.",
            data_title="Referensi Materi — Bagian 2",
        )
    )

    return "\n".join(slides)


def build_extra_js(d: dict) -> str:
    data_js = json.dumps(d)
    return f"""
    const P04_DATA = {data_js};

    function _stopAllP04Timers() {{
      _stopArchTimer();
      _stopTlTimer();
      _stopPrepTimer();
      _stopCritTimer();
    }}

    // =========================================================================
    // SIMULATOR #1 (Slide 08): 3-Model Inspector
    // =========================================================================
    const archState = {{ model: 'MobileNetV2', timer: null }};
    function _stopArchTimer() {{
      if (archState.timer) {{ clearInterval(archState.timer); archState.timer = null; }}
      const pb = document.getElementById('arch-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play Banding'; pb.classList.remove('playing'); }}
    }}
    function _renderArchSim() {{
      const name = archState.model;
      document.querySelectorAll('#arch-sel-bar [data-arch]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.arch !== name);
      }});
      const b = P04_DATA.benchmarks.find((r) => r.name === name) || P04_DATA.benchmarks[0];
      const pill = document.getElementById('arch-mb-pill');
      if (pill) {{
        pill.textContent = `${{b.size_mb}} MB`;
        pill.className = 'pill ' + (name === 'MobileNetV2' ? 'green' : (name === 'ResNet50' ? 'red' : 'blue'));
      }}
      const ttl = document.getElementById('arch-card-ttl');
      if (ttl) ttl.textContent = `Struktur ${{name}} + Head (Frozen 5 Kelas)`;
      const dp = document.getElementById('arch-dim-pill');
      if (dp) dp.textContent = `GAP: ${{b.feat_dim}} fitur`;

      const viz = document.getElementById('arch-layer-viz');
      if (viz) {{
        const blockLbl = name === 'MobileNetV2'
          ? '17 Blok Inverted Residual + Depthwise 3x3'
          : (name === 'ResNet50' ? '16 Blok Bottleneck Residual (3x3 Berat)' : '16 Blok MBConv + SE Channel Attention');
        const col = name === 'MobileNetV2' ? ['#E6F4EA', '#34A853', '#137333'] : (name === 'ResNet50' ? ['#FCE8E6', '#EA4335', '#C5221F'] : ['#F3E8FD', '#8E24AA', '#681DA8']);
        viz.innerHTML = `
          <div class="layer-row" style="background:#FEF7E0; border-color:#FBBC04; color:#B06000;"><span>Input Foto</span><span>(224, 224, 3)</span></div>
          <div class="layer-row" style="background:${{col[0]}}; border-color:${{col[1]}}; color:${{col[2]}};"><span>${{blockLbl}}</span><span>${{b.layers}} layer</span></div>
          <div class="layer-row" style="background:#E8F0FE; border-color:#4285F4; color:#1A73E8;"><span>GlobalAveragePooling2D</span><span>Vektor ${{b.feat_dim}}</span></div>
          <div class="layer-row" style="background:#E6F4EA; border-color:#34A853; color:#137333;"><span>Dropout(0.25) + Dense(5)</span><span>${{b.head_params.toLocaleString('id-ID')}} param head</span></div>
        `;
      }}

      const note = document.getElementById('arch-verdict-note');
      if (note) {{
        note.className = name === 'MobileNetV2' ? 'callout green' : (name === 'ResNet50' ? 'callout red' : 'callout blue');
        note.innerHTML = name === 'MobileNetV2'
          ? `<strong>Pilihan Utama ★:</strong> Ringan (<code>${{b.size_mb}} MB</code>), paling cepat di CPU/Colab (<code>${{b.latency_ms_8imgs}} ms</code>), &amp; ideal untuk 143 foto.`
          : (name === 'ResNet50'
            ? `<strong>Terlalu Berat untuk 143 Foto:</strong> <code>${{b.size_mb}} MB</code> (${{b.total_params.toLocaleString('id-ID')}} param) — ~10x lebih besar &amp; boros RAM!`
            : `<strong>Pembanding Kuat (Runner-Up):</strong> <code>${{b.size_mb}} MB</code> dengan SE Attention untuk latar ramai, namun <code>${{b.layers}}</code> layer lebih lambat.`);
      }}

      const bars = document.getElementById('arch-metrics-bars');
      if (bars) {{
        const maxMb = Math.max(...P04_DATA.benchmarks.map((x) => x.size_mb));
        const maxMs = Math.max(...P04_DATA.benchmarks.map((x) => x.latency_ms_8imgs));
        bars.innerHTML = `
          <div>
            <div style="display:flex; justify-content:space-between; font-size:11px; margin-bottom:3px;"><strong>Ukuran Bobot (MB)</strong><span style="font-family:var(--font-code); font-weight:700;">${{b.size_mb}} MB</span></div>
            <div style="height:14px; background:#E8EAED; border-radius:999px; overflow:hidden;"><div style="height:100%; width:${{Math.max(8, (b.size_mb/maxMb)*100)}}%; background:${{name==='MobileNetV2'?'#34A853':(name==='ResNet50'?'#EA4335':'#8E24AA')}}; border-radius:999px; transition:width 0.3s;"></div></div>
          </div>
          <div>
            <div style="display:flex; justify-content:space-between; font-size:11px; margin-bottom:3px;"><strong>Waktu 8 Foto di CPU (ms)</strong><span style="font-family:var(--font-code); font-weight:700;">${{b.latency_ms_8imgs}} ms</span></div>
            <div style="height:14px; background:#E8EAED; border-radius:999px; overflow:hidden;"><div style="height:100%; width:${{Math.max(10, (b.latency_ms_8imgs/maxMs)*100)}}%; background:#4285F4; border-radius:999px; transition:width 0.3s;"></div></div>
          </div>
          <div>
            <div style="display:flex; justify-content:space-between; font-size:11px; margin-bottom:3px;"><strong>Total Parameter Model</strong><span style="font-family:var(--font-code); font-weight:700;">${{b.total_params.toLocaleString('id-ID')}}</span></div>
          </div>
        `;
      }}

      const cli = document.getElementById('arch-cli-box');
      if (cli) cli.innerHTML = `base = keras.applications.${{name}}(<br/>&nbsp;&nbsp;input_shape=(224,224,3), include_top=False, weights="imagenet")<br/># layers=${{b.layers}} | feat_dim=${{b.feat_dim}} | size=${{b.size_mb}} MB`;
    }}
    function setArchMode(m) {{ _stopArchTimer(); archState.model = m; _renderArchSim(); }}
    function stepArchSim() {{
      _stopArchTimer();
      const o = ['MobileNetV2', 'ResNet50', 'EfficientNetB0'];
      archState.model = o[(o.indexOf(archState.model) + 1) % o.length];
      _renderArchSim();
    }}
    function playArchSim() {{
      if (archState.timer) {{ _stopArchTimer(); return; }}
      const pb = document.getElementById('arch-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const o = ['MobileNetV2', 'ResNet50', 'EfficientNetB0'];
      archState.timer = setInterval(() => {{
        archState.model = o[(o.indexOf(archState.model) + 1) % o.length];
        _renderArchSim();
      }}, 1800);
    }}
    function resetArchSim() {{ _stopArchTimer(); archState.model = 'MobileNetV2'; _renderArchSim(); }}

    // =========================================================================
    // SIMULATOR #2 (Slide 14): 2-Stage Transfer Learning Lab
    // =========================================================================
    const tlState = {{ mode: 'fe', timer: null }};
    function _stopTlTimer() {{
      if (tlState.timer) {{ clearInterval(tlState.timer); tlState.timer = null; }}
      const pb = document.getElementById('tl-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play 3 Mode'; pb.classList.remove('playing'); }}
    }}
    function _renderTlSim() {{
      const m = tlState.mode;
      document.querySelectorAll('#tl-mode-bar [data-tlm]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.tlm !== m);
      }});
      const tl = P04_DATA.transfer;
      const scr = tl.scratch, fe = tl.feature_extraction, ft = tl.fine_tuning;

      const cfg = m === 'scratch' ? {{
        ttl: '0. Model CNN Kecil From Scratch (Tanpa ImageNet)',
        pPill: `Dilatih: ${{scr.params.toLocaleString('id-ID')}} (Acak)`,
        vPill: `Val: ${{scr.final_val_acc}}%`, vCls: 'pill red',
        val: scr.final_val_acc, te: scr.test_ramai_acc,
        layers: [
          ['Blok Konv 1–3 (Init Acak)', 'TRAINABLE (Gagal Belajar)', '#FCE8E6', '#EA4335', '#C5221F'],
          ['GAP + Dense(5)', 'TRAINABLE (Tebak Acak)', '#FCE8E6', '#EA4335', '#C5221F'],
        ],
        diag: '<strong>Mandek di 20%!</strong> Dengan 103 foto latih, jaringan yang mulai dari nol tak mampu menemukan pola visual figurin Frozen.',
        calloutCls: 'callout red',
        code: 'base = None # Bobot awal acak sepenuhnya<br/># 12 epoch pada 103 foto -> Val Polos = ' + scr.final_val_acc + '%',
      }} : (m === 'fe' ? {{
        ttl: '1. Tahap 1: Feature Extraction (MobileNetV2 Base Beku)',
        pPill: `Dilatih: ${{fe.trainable_params.toLocaleString('id-ID')}} (0.28%)`,
        vPill: `Val: ${{fe.final_val_acc}}% ✓`, vCls: 'pill blue',
        val: fe.final_val_acc, te: fe.test_ramai_acc,
        layers: [
          ['Layer Bawah MobileNetV2 (Tepi/Warna)', 'BEKU (ImageNet) ❄', '#E8F0FE', '#4285F4', '#1A73E8'],
          ['Layer Atas MobileNetV2 (Bentuk)', 'BEKU (ImageNet) ❄', '#E8F0FE', '#4285F4', '#1A73E8'],
          ['Head: GAP + Dropout + Dense(5)', 'DILATIH (6.405 param) 🔥', '#E6F4EA', '#34A853', '#137333'],
        ],
        diag: `<strong>Lompatan Hebat!</strong> Membekukan <code>${{fe.frozen_params.toLocaleString('id-ID')}}</code> bobot ImageNet &amp; hanya melatih Head menaikkan Val ke <strong>${{fe.final_val_acc}}%</strong>!`,
        calloutCls: 'callout blue',
        code: 'base_model.trainable = False<br/>model.compile(Adam(1e-3), ...) # Aman &amp; cepat!',
      }} : {{
        ttl: '2. Tahap 2: Fine-Tuning (Buka 25 Layer Atas, LR=2e-5)',
        pPill: `Dilatih: ${{ft.trainable_params.toLocaleString('id-ID')}}`,
        vPill: `Val: ${{ft.final_val_acc}}% ★`, vCls: 'pill green',
        val: ft.final_val_acc, te: ft.test_ramai_acc,
        layers: [
          ['Layer Bawah MobileNetV2 (129 layer)', 'TETAP BEKU ❄', '#E8F0FE', '#4285F4', '#1A73E8'],
          ['25 Layer Teratas (Kecuali BatchNorm)', 'DILATIH HALUS (LR=2e-5) 🔥', '#FEF7E0', '#FBBC04', '#B06000'],
          ['Head: GAP + Dropout + Dense(5)', 'DILATIH HALUS (LR=2e-5) 🔥', '#E6F4EA', '#34A853', '#137333'],
        ],
        diag: `<strong>Hasil Terbaik Tahap Ini!</strong> Membuka 25 layer atas dengan <code>training=False</code> &amp; <code>LR=2e-5</code> menaikkan Val ke <strong>${{ft.final_val_acc}}%</strong> &amp; Ramai ke <strong>${{ft.test_ramai_acc}}%</strong>!`,
        calloutCls: 'callout green',
        code: 'base_model.trainable = True # bekukan BatchNorm!<br/>x = base_model(inp, training=False)<br/>model.compile(Adam(2e-5), ...)',
      }});

      const vp = document.getElementById('tl-val-pill');
      if (vp) {{ vp.textContent = cfg.vPill; vp.className = cfg.vCls; }}
      const pp = document.getElementById('tl-param-pill');
      if (pp) pp.textContent = cfg.pPill;
      const stTtl = document.getElementById('tl-stack-ttl');
      if (stTtl) stTtl.textContent = cfg.ttl;
      const diag = document.getElementById('tl-diag-box');
      if (diag) {{ diag.className = cfg.calloutCls; diag.innerHTML = cfg.diag; }}
      const code = document.getElementById('tl-code-box');
      if (code) code.innerHTML = cfg.code;

      const lmap = document.getElementById('tl-layer-map');
      if (lmap) {{
        lmap.innerHTML = cfg.layers.map(([n, st, bg, bd, fg]) =>
          `<div class="layer-row" style="background:${{bg}}; border-color:${{bd}}; color:${{fg}};"><span>${{n}}</span><span>${{st}}</span></div>`
        ).join('');
      }}

      const bars = document.getElementById('tl-bars-box');
      if (bars) {{
        bars.innerHTML = `
          <div>
            <div style="display:flex; justify-content:space-between; font-size:11.2px; margin-bottom:3px;"><strong>Akurasi Validasi (Polos · 20 Foto)</strong><span style="font-family:var(--font-code); font-weight:700; color:#1A73E8;">${{cfg.val}}%</span></div>
            <div style="height:16px; background:#E8EAED; border-radius:999px; overflow:hidden;"><div style="height:100%; width:${{cfg.val}}%; background:${{m==='scratch'?'#EA4335':'#1A73E8'}}; border-radius:999px; transition:width 0.3s;"></div></div>
          </div>
          <div>
            <div style="display:flex; justify-content:space-between; font-size:11.2px; margin-bottom:3px;"><strong>Akurasi Test (Latar Ramai · 20 Foto)</strong><span style="font-family:var(--font-code); font-weight:700; color:#137333;">${{cfg.te}}%</span></div>
            <div style="height:16px; background:#E8EAED; border-radius:999px; overflow:hidden;"><div style="height:100%; width:${{cfg.te}}%; background:${{m==='scratch'?'#EA4335':'#34A853'}}; border-radius:999px; transition:width 0.3s;"></div></div>
          </div>
        `;
      }}
    }}
    function setTlMode(m) {{ _stopTlTimer(); tlState.mode = m; _renderTlSim(); }}
    function stepTlSim() {{
      _stopTlTimer();
      const o = ['scratch', 'fe', 'ft'];
      tlState.mode = o[(o.indexOf(tlState.mode) + 1) % o.length];
      _renderTlSim();
    }}
    function playTlSim() {{
      if (tlState.timer) {{ _stopTlTimer(); return; }}
      const pb = document.getElementById('tl-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const o = ['scratch', 'fe', 'ft'];
      tlState.timer = setInterval(() => {{
        tlState.mode = o[(o.indexOf(tlState.mode) + 1) % o.length];
        _renderTlSim();
      }}, 1800);
    }}
    function resetTlSim() {{ _stopTlTimer(); tlState.mode = 'fe'; _renderTlSim(); }}

    // =========================================================================
    // SIMULATOR #3 (Slide 19): preprocess_input & BatchNorm training=False Lab
    // =========================================================================
    const prepState = {{ mode: 'ok', timer: null }};
    function _stopPrepTimer() {{
      if (prepState.timer) {{ clearInterval(prepState.timer); prepState.timer = null; }}
      const pb = document.getElementById('prep-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play Cek'; pb.classList.remove('playing'); }}
    }}
    function _renderPrepSim() {{
      const m = prepState.mode;
      document.querySelectorAll('#prep-mode-bar [data-prepm]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.prepm !== m);
      }});
      const ft = P04_DATA.transfer.fine_tuning;
      const c = m === 'ok' ? {{
        acc: `Val Akurasi: ${{ft.final_val_acc}}% ✓`, accCls: 'pill green',
        flow: [
          ['Foto Elsa [0..255]', 'Input Asli JPG', '#F8F9FA', '#DADCE0', '#202124'],
          ['preprocess_input(x)', 'Skala [-1.0, +1.0] ✓', '#E6F4EA', '#34A853', '#137333'],
          ['base_model(x, training=False)', 'BatchNorm Terkunci Stabil ✓', '#E8F0FE', '#4285F4', '#1A73E8'],
        ],
        diagCls: 'callout green',
        diag: '<strong>Kombinasi Emas Keras!</strong> Nilai piksel tepat di <code>[-1,+1]</code> dan statistik BatchNorm ImageNet tidak terganggu.',
        code: 'x = mobilenet_v2.preprocess_input(inp)<br/>x = base_model(x, training=False)  # AMAN!',
        bn: '<strong style="color:#137333;">BatchNorm Running Mean/Var: STABIL 100% ✓</strong><div style="font-size:11px; margin-top:3px;">Semua 53 layer BatchNorm menggunakan statistik jutaan foto ImageNet — evaluasi &amp; fine-tuning mulus!</div>',
      }} : (m === 'raw255' ? {{
        acc: `Val Akurasi: ${{ft.wrong_scale_val_acc}}% ✕`, accCls: 'pill red',
        flow: [
          ['Foto Elsa [0..255]', 'Input Asli JPG', '#F8F9FA', '#DADCE0', '#202124'],
          ['Lupa preprocess_input!', 'Angka Masuk [0..255] (127x Terlalu Besar!) ✕', '#FCE8E6', '#EA4335', '#C5221F'],
          ['base_model(x, training=False)', 'Aktivasi Filter Jenuh & Kacau ✕', '#FCE8E6', '#EA4335', '#C5221F'],
        ],
        diagCls: 'callout red',
        diag: `<strong>TERBUKTI HANCUR (${{ft.wrong_scale_val_acc}}%)!</strong> Saat diuji langsung pada model terlatih Frozen tanpa <code>preprocess_input</code>, akurasi anjlok dari <strong>${{ft.final_val_acc}}% ke ${{ft.wrong_scale_val_acc}}%</strong>!`,
        code: 'x = inp  # SALAH: [0..255] masuk langsung ke MobileNetV2!<br/># Hasil uji nyata Frozen: akurasi jatuh ke ' + ft.wrong_scale_val_acc + '%',
        bn: '<strong style="color:#C5221F;">Rentang Input Kacau: [0..255] vs [-1..+1] ✕</strong><div style="font-size:11px; margin-top:3px;">Bobot pretrained mengira seluruh gambar putih menyilaukan; prediksi jatuh setara menebak acak!</div>',
      }} : {{
        acc: 'Kurva Goyang / Drop! ✕', accCls: 'pill yellow',
        flow: [
          ['Foto Elsa [0..255]', 'Input Asli JPG', '#F8F9FA', '#DADCE0', '#202124'],
          ['preprocess_input(x)', 'Skala [-1.0, +1.0] ✓', '#E6F4EA', '#34A853', '#137333'],
          ['base_model(x, training=True) !', 'BatchNorm Menimpa Stats Lama ✕', '#FEF7E0', '#FBBC04', '#B06000'],
        ],
        diagCls: 'callout yellow',
        diag: '<strong>BatchNorm Rusak Saat Fine-Tune!</strong> Batch kecil (16 foto) menimpa rata-rata ImageNet jika <code>training=True</code> dipakai saat Fine-Tuning.',
        code: 'base_model.trainable = True<br/>x = base_model(x, training=True)  # BAHAYA di Fine-Tuning!',
        bn: '<strong style="color:#B06000;">BatchNorm Running Mean/Var: TERGUNCANG !</strong><div style="font-size:11px; margin-top:3px;">Saat diuji ke Validation Set, statistik baru batch kecil bertabrakan dengan bobot pretrained &rarr; akurasi anjlok!</div>',
      }});

      const ap = document.getElementById('prep-acc-pill');
      if (ap) {{ ap.textContent = c.acc; ap.className = c.accCls; }}
      const fc = document.getElementById('prep-flow-cards');
      if (fc) fc.innerHTML = c.flow.map(([a, b, bg, bd, fg]) => `<div class="layer-row" style="background:${{bg}}; border-color:${{bd}}; color:${{fg}};"><span>${{a}}</span><span>${{b}}</span></div>`).join('');
      const dg = document.getElementById('prep-diag-box');
      if (dg) {{ dg.className = c.diagCls; dg.innerHTML = c.diag; }}
      const cd = document.getElementById('prep-code-box');
      if (cd) cd.innerHTML = c.code;
      const bm = document.getElementById('prep-bn-meter');
      if (bm) bm.innerHTML = c.bn;
    }}
    function setPrepMode(m) {{ _stopPrepTimer(); prepState.mode = m; _renderPrepSim(); }}
    function stepPrepSim() {{
      _stopPrepTimer();
      const o = ['ok', 'raw255', 'bntrue'];
      prepState.mode = o[(o.indexOf(prepState.mode) + 1) % o.length];
      _renderPrepSim();
    }}
    function playPrepSim() {{
      if (prepState.timer) {{ _stopPrepTimer(); return; }}
      const pb = document.getElementById('prep-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const o = ['ok', 'raw255', 'bntrue'];
      prepState.timer = setInterval(() => {{
        prepState.mode = o[(o.indexOf(prepState.mode) + 1) % o.length];
        _renderPrepSim();
      }}, 1900);
    }}
    function resetPrepSim() {{ _stopPrepTimer(); prepState.mode = 'ok'; _renderPrepSim(); }}

    // =========================================================================
    // SIMULATOR #4 (Slide 23): Selection Matrix
    // =========================================================================
    const critState = {{ mode: 'colab', timer: null }};
    function _stopCritTimer() {{
      if (critState.timer) {{ clearInterval(critState.timer); critState.timer = null; }}
      const pb = document.getElementById('crit-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play Profil'; pb.classList.remove('playing'); }}
    }}
    function _renderCritSim() {{
      const isColab = critState.mode === 'colab';
      document.querySelectorAll('#crit-mode-bar [data-crit]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.crit !== critState.mode);
      }});
      const bench = {{}};
      P04_DATA.benchmarks.forEach((b) => bench[b.name] = b);
      const mob = bench['MobileNetV2'], res = bench['ResNet50'], eff = bench['EfficientNetB0'];

      const rows = [
        ['1. Akurasi Dataset Kecil', 'Tinggi (90% Val Frozen) ✓', 'Sedang (Rawan Overfit)', 'Tinggi (Runner-Up)'],
        ['2. Ukuran Bobot File', `${{mob.size_mb}} MB ★`, `${{res.size_mb}} MB (Berat)`, `${{eff.size_mb}} MB`],
        ['3. Kecepatan Inferensi (8 foto)', `${{mob.latency_ms_8imgs}} ms (Tercepat) ✓`, `${{res.latency_ms_8imgs}} ms`, `${{eff.latency_ms_8imgs}} ms`],
        ['4. Ketersediaan di Keras', 'Built-in + ImageNet ✓', 'Built-in + ImageNet ✓', 'Built-in + ImageNet ✓'],
        ['5. Kecocokan Data Kecil (143 Foto)', 'Sangat Cocok ★', 'Terlalu Banyak Param', 'Cocok (Eksperimen Lanjut)'],
        ['6. Batas RAM & GPU Colab Gratis', isColab ? 'Ringan & Aman ★' : 'Cepat & Ekonomis', isColab ? 'Lambat di CPU/Free GPU' : 'Optimal di GPU Server ✓', isColab ? 'Sedang' : 'Sangat Baik ✓'],
      ];
      const tbody = document.getElementById('crit-tbody');
      if (tbody) {{
        tbody.innerHTML = rows.map((r) => `<tr><td><strong>${{r[0]}}</strong></td><td style="background:${{isColab ? '#E6F4EA' : '#FFFFFF'}}; font-weight:${{isColab ? 700 : 500}}; color:${{isColab ? '#137333' : '#202124'}};">${{r[1]}}</td><td>${{r[2]}}</td><td style="background:${{!isColab ? '#E8F0FE' : '#FFFFFF'}}; font-weight:${{!isColab ? 700 : 500}};">${{r[3]}}</td></tr>`).join('');
      }}
      const wp = document.getElementById('crit-win-pill');
      if (wp) {{
        wp.textContent = isColab ? 'Pemenang: MobileNetV2 ★' : 'Pemenang Server: EfficientNet / ResNet';
        wp.className = isColab ? 'pill green' : 'pill blue';
      }}
      const co = document.getElementById('crit-callout');
      if (co) {{
        co.className = isColab ? 'callout green' : 'callout blue';
        co.innerHTML = isColab
          ? '<strong>Kesimpulan Proyek Frozen:</strong> Pada batasan <strong>143 foto &amp; Google Colab gratis</strong>, <strong>MobileNetV2</strong> menang mutlak karena ringan, cepat, &amp; akurat!'
          : '<strong>Konteks Skala Besar:</strong> Jika tersedia server GPU besar + ratusan ribu foto, model lebih berkapasitas seperti <strong>EfficientNet / ResNet</strong> dapat dieksplorasi.';
      }}
    }}
    function setCritMode(m) {{ _stopCritTimer(); critState.mode = m; _renderCritSim(); }}
    function stepCritSim() {{ _stopCritTimer(); critState.mode = critState.mode === 'colab' ? 'server' : 'colab'; _renderCritSim(); }}
    function playCritSim() {{
      if (critState.timer) {{ _stopCritTimer(); return; }}
      const pb = document.getElementById('crit-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      critState.timer = setInterval(() => {{
        critState.mode = critState.mode === 'colab' ? 'server' : 'colab';
        _renderCritSim();
      }}, 2000);
    }}
    function resetCritSim() {{ _stopCritTimer(); critState.mode = 'colab'; _renderCritSim(); }}

    const _origShowP04 = showSlide;
    window.showSlide = function(i) {{
      _stopAllP04Timers();
      _origShowP04(i);
    }};

    _renderArchSim();
    _renderTlSim();
    _renderPrepSim();
    _renderCritSim();

    // =========================================================================
    // PDF / PPTX EXPANDER CONTRACT (2 States per Simulator)
    // =========================================================================
    window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];
    window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
      _stopAllP04Timers();
      const expandBar = (barId, states, applyFn, prefix) => {{
        const host = document.getElementById(barId);
        if (!host) return;
        const slide = host.closest('section.slide');
        if (!slide) return;
        const clones = states.map((st, idx) => {{
          applyFn(st);
          return cloneSlideWithCanvases(slide, prefix + '-' + idx);
        }});
        clones.forEach((c) => slide.parentNode.insertBefore(c, slide));
        slide.remove();
      }};

      expandBar('sim-arch-bar', ['MobileNetV2', 'ResNet50'], setArchMode, 'arch');
      expandBar('sim-tl-bar', ['fe', 'ft'], setTlMode, 'tl');
      expandBar('sim-prep-bar', ['ok', 'raw255'], setPrepMode, 'prep');
      expandBar('sim-crit-bar', ['colab', 'server'], setCritMode, 'crit');
    }});
"""


def main() -> None:
    data_path = ASSETS_DIR / "p04_data.json"
    if not data_path.exists():
        raise FileNotFoundError(f"Jalankan build_assets.py dulu: {data_path} tidak ditemukan.")
    d = json.loads(data_path.read_text(encoding="utf-8"))
    slides_html = build_slides(d)
    extra_js = build_extra_js(d)
    out, n_slides = write_deck_html(
        session=SESSION,
        slides_html=slides_html,
        extra_css=EXTRA_CSS,
        extra_js=extra_js,
    )
    print(f"✅ HTML interaktif {SESSION.id} ({n_slides} slide) berhasil dibuat: {out}")


if __name__ == "__main__":
    main()
