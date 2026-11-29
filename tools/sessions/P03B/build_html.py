"""Interactive HTML Deck Builder for P03B: Data Preparation Pipeline (49 Slides · 120.0 Min).

Follows the exact 5-stage sequence requested:
1. Data Collection -> 2. Data Splitting -> 3. Data Annotation -> 4. Data Processing -> 5. Data Augmentation
Uses `tools/core/html_shell.py` (Google I/O White Bento style, 5 interactive simulators,
`window.SLIDE_PDF_EXPANDERS`, Q&A/Quiz reveals, Glossary search, and Visual-First Hands-On).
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

SESSION = get_session("P03B")
FOOTER = SESSION.short_title
ASSETS_DIR = SESSION.assets_dir

EXTRA_CSS = """
    .pipe-flow {
      display: grid; grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 8px; align-items: stretch;
    }
    .pipe-card {
      background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 13px;
      padding: 10px 10px; display: flex; flex-direction: column; gap: 5px;
      justify-content: space-between;
    }
    .pipe-num {
      font-family: var(--font-code); font-size: 9.5px; font-weight: 700;
      padding: 2px 8px; border-radius: 999px; width: fit-content;
    }
    .pipe-ttl { font-family: var(--font-title); font-size: 13px; font-weight: 700; color: #202124; }
    .pipe-sub { font-size: 11px; line-height: 1.38; color: #3C4043; }
    .pipe-out { font-family: var(--font-code); font-size: 9.4px; font-weight: 700; padding: 4px 6px; border-radius: 7px; text-align: center; }

    .sim-bar .btn-ui { padding: 4.5px 9.5px; font-size: 10.6px; border-radius: 9px; }
    .kpi-row { display: inline-flex; gap: 6px; align-items: center; margin-left: auto; flex-wrap: nowrap; }
    .kpi-chip { background: #F1F3F4; border: 1.2px solid #DADCE0; border-radius: 999px; padding: 3px 9px; font-family: var(--font-code); font-size: 10px; font-weight: 700; color: #202124; white-space: nowrap; }

    .cmp-table { width: 100%; border-collapse: collapse; font-size: 11px; background: #FFFFFF; border-radius: 11px; overflow: hidden; border: 1px solid #DADCE0; }
    .cmp-table th { background: #202124; color: #FFFFFF; font-family: var(--font-title); font-size: 10.2px; text-align: left; padding: 6.5px 9px; }
    .cmp-table td { padding: 6px 9px; border-bottom: 1px solid #EEF0F3; color: #202124; }
    .cmp-table tr:nth-child(even) td { background: #FAFBFD; }
    .cmp-table tr.row-winner td { background: #E6F4EA; font-weight: 600; }

    .sess-grid { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 5px; }
    .sess-tile {
      border-radius: 9px; border: 1.4px solid #DADCE0; background: #F8F9FA;
      padding: 6px 5px; display: flex; flex-direction: column; gap: 3px; text-align: center;
      transition: all 0.2s ease;
    }
    .sess-tile.active-scan { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(26,115,232,0.18); }

    .px8-grid { display: grid; grid-template-columns: repeat(8, 1fr); gap: 2px; background: #FFFFFF; padding: 4px; border-radius: 8px; border: 1px solid #DADCE0; }
    .px8-cell { aspect-ratio: 1; border-radius: 2px; display: flex; align-items: center; justify-content: center; font-family: var(--font-code); font-size: 6.6px; font-weight: 700; }

    .det-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 11px; flex: 1; min-height: 0; }
    .det-card { background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 13px; padding: 11px 13px; display: flex; flex-direction: column; justify-content: space-between; gap: 6px; }
    .det-code { background: #202124; color: #E8EAED; font-family: var(--font-code); font-size: 10.2px; border-radius: 8px; padding: 7px 10px; line-height: 1.4; }
"""


def build_slides(d: dict) -> str:
    n_tot = d["total_images"]
    cc = d["class_counts"]
    cond = d["condition_counts"]
    sp = d["split_summary"]
    gc = sp["group_counts"]
    sd = d["split_details"]
    ps = d["processing_stats"]

    slides: list[str] = []

    # =========================================================================
    # S01: COVER (WHITE GOOGLE I/O + 1+4 FROZEN BENTO SHOWCASE)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Cover P03B — Data Preparation Pipeline" data-notes="Alokasi waktu: 1.5 menit. Sambut peserta di kandidat materi P03B: Data Preparation Pipeline. Perkenalkan 5 tahap berurutan dari Data Collection hingga Data Augmentation pada dataset Disney Frozen.">
      <svg viewBox="0 0 960 540" style="position:absolute; inset:0; width:100%; height:100%; pointer-events:none; z-index:0;">
        <circle cx="888" cy="76" r="24" fill="#E8F0FE" stroke="#4285F4" stroke-width="2" opacity="0.75"/>
        <circle cx="62" cy="458" r="16" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2" opacity="0.8"/>
        <polygon points="892,438 906,464 878,464" fill="#E6F4EA" stroke="#34A853" stroke-width="2" opacity="0.78"/>
      </svg>
      <div style="position:relative; z-index:1; display:grid; grid-template-columns:1.18fr 0.82fr; gap:26px; align-items:center; flex:1; min-height:0;">
        <div style="display:flex; flex-direction:column; gap:13px;">
          <div style="display:inline-flex; align-items:center; gap:8px; background:#E8F0FE; border:1px solid #C6DAFC; color:#1A73E8; font-family:var(--font-title); font-size:11px; font-weight:700; letter-spacing:0.8px; padding:5px 12px; border-radius:999px; width:fit-content;">
            <span>DEEP LEARNING TRACK &middot; KANDIDAT P03B &middot; 120 MENIT</span>
          </div>
          <h1 style="font-size:clamp(28px,3.1vw,38px); line-height:1.15; letter-spacing:-0.6px; margin:0; color:#202124;">
            <span style="background:linear-gradient(90deg,#1A73E8 0%,#EA4335 48%,#137333 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent;">Data Preparation Pipeline</span>:<br/>Dari Kamera ke Model Siap Latih
          </h1>
          <div style="height:4px; width:180px; border-radius:999px; background:linear-gradient(90deg,#4285F4 0%,#EA4335 35%,#FBBC04 70%,#34A853 100%);"></div>
          <p style="font-size:14.2px; color:#3C4043; line-height:1.52; margin:0; max-width:540px;">
            Menguasai 5 tahap vital sebelum melatih CNN/MobileNetV2 pada <strong>{n_tot} foto Disney Frozen</strong>:
            <strong style="color:#1A73E8;">Collection</strong> &rarr; <strong style="color:#C5221F;">Splitting</strong> &rarr; <strong style="color:#137333;">Annotation</strong> &rarr; <strong style="color:#B06000;">Processing</strong> &rarr; <strong style="color:#1A73E8;">Augmentation</strong>.
          </p>
          <div style="display:flex; align-items:center; gap:12px; margin-top:4px;">
            <div style="display:inline-flex; align-items:center; gap:9px; background:#F8F9FA; border:1.4px solid #DADCE0; border-radius:999px; padding:5px 14px 5px 6px;">
              <span style="width:26px; height:26px; border-radius:50%; background:#1A73E8; color:#FFF; font-family:var(--font-title); font-size:11px; font-weight:700; display:grid; place-items:center;">MH</span>
              <span style="font-size:12px; font-weight:600; color:#202124;">Presented by <strong>Muhammad Haerul</strong></span>
            </div>
            <span class="pill green" style="font-size:10.5px;">5 Simulator Interaktif + Hands-On</span>
          </div>
        </div>

        <div class="card surface" style="padding:13px; gap:9px; border-top:5px solid #4285F4;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124;">Dataset Proyek Nyata ({n_tot} Foto)</span>
            <span class="pill blue" style="font-size:9.5px; padding:2px 8px;">{cond['polos']} Polos &middot; {cond['ramai']} Ramai</span>
          </div>
          <div style="display:grid; grid-template-columns:1.15fr 0.85fr; gap:7px; height:238px;">
            <div style="position:relative; border-radius:10px; overflow:hidden; border:1.5px solid #C6DAFC;">
              <img src="assets/P03B/thumb_elsa.jpg" alt="Elsa" style="width:100%; height:100%; object-fit:cover;"/>
              <span style="position:absolute; bottom:6px; left:6px; background:rgba(32,33,36,0.82); color:#FFF; font-family:var(--font-code); font-size:9.5px; padding:2px 7px; border-radius:6px;">elsa ({cc['elsa']})</span>
            </div>
            <div style="display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:6px;">
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P03B/thumb_anna.jpg" alt="Anna" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-code); font-size:8px; padding:1px 5px; border-radius:4px;">anna</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P03B/thumb_olaf.jpg" alt="Olaf" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-code); font-size:8px; padding:1px 5px; border-radius:4px;">olaf</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P03B/thumb_kristoff.jpg" alt="Kristoff" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-code); font-size:8px; padding:1px 5px; border-radius:4px;">kristoff</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P03B/thumb_sven.jpg" alt="Sven" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; bottom:3px; left:3px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-code); font-size:8px; padding:1px 5px; border-radius:4px;">sven</span>
              </div>
            </div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.6px; color:#5F6368; background:#FFF; border:1px solid #E0E3E7; border-radius:7px; padding:5px 9px; text-align:center;">
            <code>Train: {gc['train']}</code> &middot; <code>Val: {gc['val']}</code> &middot; <code>Test: {gc['test']}</code> (0 Sesi Bocor!)
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S02: AGENDA + 3 LEARNING GOALS
    # =========================================================================
    slides.append(
        make_agenda_goals_slide(
            footer_label=FOOTER,
            notes="Alokasi waktu: 2.0 menit. Jelaskan peta 120 menit mengikuti 5 tahap Data Preparation Pipeline dan 3 target belajar yang akan dikuasai peserta.",
            steps=[
                ("0", "blue", "Pembuka & Masalah Utama", "6.0m", "Garbage In Garbage Out: mengapa model hebat gagal di data berantakan."),
                ("1", "blue", "Tahap 1: Data Collection", "8.5m", "Protokol foto, sesi berbeda, deteksi rusak & duplikat SHA-256."),
                ("2", "red", "Tahap 2: Data Splitting", "9.5m", "Stratified + Group Split bebas leakage sebelum olah/augmentasi."),
                ("3", "green", "Tahap 3: Data Annotation", "8.0m", "Label folder-per-class, metadata.csv, plus konsep BBox & Mask."),
                ("4", "yellow", "Tahap 4: Data Processing", "9.0m", "EXIF, Letterbox 224x224, & normalisasi hanya dari statistik Train."),
                ("5", "blue", "Tahap 5: Data Augmentation", "9.0m", "Variasi aman on-the-fly pada Train (0% di Val/Test) + 55m Hands-On."),
            ],
            goals=[
                ("Menjaga Data Bersih & Anti-Leakage", "Membagi Train/Val/Test per sesi foto sebelum normalisasi & augmentasi."),
                ("Memastikan Label & Bentuk Seragam", "Mengaudiot metadata.csv, menjaga rasio figur via Letterbox, & menyiapkan tf.data."),
                ("Memilih Augmentasi yang Aman", "Menambah variasi Train tanpa merusak identitas karakter Disney Frozen."),
            ],
            rhythm_callout="<strong>Ritme 120 Menit:</strong> 50 menit teori + 5 simulator interaktif &rarr; 5 menit istirahat &rarr; 54.5 menit Hands-On &amp; Mini-Challenge &rarr; 10.5 menit Kuis &amp; Rangkuman.",
            title_html='Peta 120 Menit &amp; <span class="hl-blue">5 Tahap Data Pipeline</span>',
        )
    )

    # =========================================================================
    # S03: PEMANASAN & GAMBARAN BESAR 5 TAHAP PIPELINE
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Pemanasan — Mengapa Data Preparation Menentukan Model" data-notes="Alokasi waktu: 1.5 menit. Tekankan prinsip Garbage In Garbage Out serta urutan 5 tahap baku: Collection -> Splitting -> Annotation -> Processing -> Augmentation.">
      <div class="kicker">PEMANASAN &middot; GAMBARAN BESAR PIPELINE DATA</div>
      <h2>Model Hebat Tetap Gagal Jika <span class="hl-red">Data Mentah Langsung Dilatih</span></h2>

      <div class="pipe-flow" style="margin-top:4px;">
        <div class="pipe-card" style="border-top:4px solid #4285F4; background:#F8FAFF;">
          <span class="pipe-num pill blue">1. COLLECTION</span>
          <div class="pipe-ttl">Kumpul &amp; Saring Foto</div>
          <div class="pipe-sub">Ambil foto multi-sesi, cek rusak &amp; duplikat hash, catat kondisi latar.</div>
          <div class="pipe-out" style="background:#E8F0FE; color:#1A73E8;">{n_tot} Foto Valid</div>
        </div>
        <div class="pipe-card" style="border-top:4px solid #EA4335; background:#FFF8F7;">
          <span class="pipe-num pill red">2. SPLITTING</span>
          <div class="pipe-ttl">Bagi Wilayah Ujian</div>
          <div class="pipe-sub">Pisahkan Train/Val/Test <strong>per sesi foto</strong> SEBELUM olah statistik &amp; augmentasi!</div>
          <div class="pipe-out" style="background:#FCE8E6; color:#C5221F;">{gc['train']} / {gc['val']} / {gc['test']}</div>
        </div>
        <div class="pipe-card" style="border-top:4px solid #34A853; background:#F5FBF7;">
          <span class="pipe-num pill green">3. ANNOTATION</span>
          <div class="pipe-ttl">Standarisasi Label</div>
          <div class="pipe-sub">Pastikan nama kelas konsisten di <code>metadata.csv</code> &amp; struktur folder.</div>
          <div class="pipe-out" style="background:#E6F4EA; color:#137333;">5 Kelas Baku</div>
        </div>
        <div class="pipe-card" style="border-top:4px solid #FBBC04; background:#FFFDF5;">
          <span class="pipe-num pill yellow">4. PROCESSING</span>
          <div class="pipe-ttl">Seragamkan Piksel</div>
          <div class="pipe-sub">Koreksi EXIF, Letterbox <code>224×224</code>, &amp; normalisasi pakai stats Train saja.</div>
          <div class="pipe-out" style="background:#FEF7E0; color:#B06000;">Tensor [-1, +1]</div>
        </div>
        <div class="pipe-card" style="border-top:4px solid #4285F4; background:#F8FAFF;">
          <span class="pipe-num pill blue">5. AUGMENTATION</span>
          <div class="pipe-ttl">Perkaya Train Saja</div>
          <div class="pipe-sub">Flip H, rotasi ringan, cahaya aman <strong>hanya di Train</strong> (0% di Val/Test).</div>
          <div class="pipe-out" style="background:#E8F0FE; color:#1A73E8;">tf.data Siap .fit()</div>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:4px; flex:1; min-height:0; align-items:stretch;">
        <div class="card surface" style="border-left:5px solid #FBBC04; background:#FFFDF5; justify-content:space-between; padding:12px 14px;">
          <div>
            <span class="pill yellow" style="width:fit-content;">ATURAN ANTI-LEAKAGE</span>
            <div class="card-title" style="font-size:14.2px; margin-top:5px;">Mengapa Split Berada di Tahap #2?</div>
            <p class="card-text" style="font-size:12px; margin-top:4px;">Jika <strong>Normalisasi (#4)</strong> atau <strong>Augmentasi (#5)</strong> dilakukan lebih dulu sebelum membagi data, statistik &amp; tiruan gambar Test Set ikut bocor ke Train Set.</p>
          </div>
          <div class="callout yellow" style="font-size:11.3px; padding:7px 10px;">
            <strong>Kaidah Emas:</strong> Pisahkan <code>train / val / test</code> dulu, baru ukur rata-rata warna &amp; buat variasi!
          </div>
        </div>
        <div class="card surface" style="border-left:5px solid #34A853; background:#F5FBF7; justify-content:space-between; padding:12px 14px;">
          <div>
            <span class="pill green" style="width:fit-content;">KONDISI DATASET PROYEK (FROZEN)</span>
            <div class="card-title" style="font-size:14.2px; margin-top:5px;">Titik Awal: {n_tot} Foto ({sp['total_sessions']} Sesi)</div>
            <p class="card-text" style="font-size:12px; margin-top:4px;">Dataset terdiri dari <code>{cond['polos']} polos</code> &amp; <code>{cond['ramai']} ramai</code>, <code>{d['duplicate_count']} duplikat</code>, dan <code>{d['corrupt_count']} rusak</code> — siap diproses lewat 5 tahap ini!</p>
          </div>
          <div class="callout green" style="font-size:11.3px; padding:7px 10px;">
            <strong>Target Akhir Hari Ini:</strong> Batch <code>(B, 224, 224, 3)</code> bebas bocor siap masuk <code>model.fit()</code>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S04: QA #1
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa1",
            qa_num=1,
            kicker="PEMANASAN &middot; TANYA-JAWAB #1",
            title_html='Kenapa Urutan <span class="hl-red">Pipeline Data</span> Tidak Boleh Terbalik?',
            question_html="Seorang pemula melakukan <strong>Data Augmentation (memperbanyak 3&times; foto)</strong> dan <strong>Normalisasi</strong> ke seluruh 143 foto terlebih dulu, baru membagi Train/Test di akhir. Apa masalah fatal yang terjadi?",
            choices=[
                "A. Foto asli & hasil augmentasinya bisa masuk ke Train sekaligus Test — model menebak soal ujian yang sudah ia hafal (Data Leakage).",
                "B. Ukuran file JPG otomatis membengkak 10x lipat di Google Drive.",
                "C. GPU Colab tidak bisa membaca foto yang ukurannya sama-sama 224x224.",
            ],
            answer_html="<strong>Benar: A!</strong> Membagi data <strong>setelah</strong> augmentasi atau memakai rata-rata/std seluruh dataset sebelum split membuat informasi Test Set bocor ke Train Set. Akurasi ujian tampak tinggi palsu, tapi jeblok saat bertemu foto baru!",
            vis_q_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="14" y="16" width="252" height="52" rx="10" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.6"/>
              <text x="140" y="39" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#C5221F">SALAH: Augmentasi Dulu -> Split</text>
              <text x="140" y="56" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">Elsa_asli (Train) + Elsa_rotasi (Test)</text>
              <rect x="14" y="88" width="252" height="72" rx="10" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
              <text x="140" y="114" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#1A73E8">Pertanyaan Pemantik:</text>
              <text x="140" y="135" text-anchor="middle" font-family="Roboto" font-size="10.5" fill="#202124">Apakah skor Test benar-benar murni?</text>
            </svg>""",
            vis_a_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="14" y="16" width="252" height="68" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="1.8"/>
              <text x="140" y="40" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#137333">BENAR: Split (#2) Baru Augment (#5) ✓</text>
              <text x="140" y="60" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">Val & Test 100% steril dari variasi Train</text>
              <rect x="14" y="98" width="252" height="64" rx="10" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.5"/>
              <text x="140" y="122" text-anchor="middle" font-family="Poppins" font-size="10.5" font-weight="700" fill="#B06000">Aturan Emas Anti-Leakage:</text>
              <text x="140" y="142" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">Train = tempat olah &amp; augmentasi. Val/Test = ujian murni.</text>
            </svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Minta peserta menebak opsi A/B/C sebelum klik Jawaban.",
            bar_color="red",
            correct_choice="A",
            data_title="Tanya-Jawab #1 — Anti-Leakage Pipeline",
        )
    )

    # =========================================================================
    # BAB 1: DATA COLLECTION (S05–S09) · 8.5 menit
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-blue",
            kicker="TAHAP 1 DARI 5 &middot; DATA COLLECTION",
            title="Data Collection:<br/>Kualitas Bahan Baku Foto",
            description="Mengumpulkan foto yang beragam antar-sesi, bebas file rusak, dan bebas duplikat kembar sejak kamera.",
            footer_label=FOOTER,
            data_title="Bab 1 — Tahap #1 Data Collection",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 1 (Tahap #1 Data Collection).",
        )
    )

    # S06: Collection Theory
    slides.append(f"""
    <section class="slide" data-title="1.1 Data Collection — Kualitas, Protokol & Audit" data-notes="Alokasi waktu: 2.0 menit. Bahas prinsip Garbage In Garbage Out: kualitas vs kuantitas, pentingnya variasi sesi_foto, serta 4 pemeriksaan wajib saat foto masuk (rusak, duplikat hash, EXIF, dan ketidakseimbangan polos/ramai).">
      <div class="kicker">TAHAP #1 &middot; DATA COLLECTION</div>
      <h2>Kualitas Lebih Penting dari Kuantitas: <span class="hl-blue">Protokol &amp; Audit Awal</span></h2>
      <div class="grid-2" style="flex:1; min-height:0;">
        <div class="card" style="border-top:5px solid #4285F4; justify-content:space-between; gap:8px;">
          <span class="pill blue" style="width:fit-content;">PROTOKOL PENGUMPULAN FOTO YANG SEHAT</span>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">1. Multi-Sesi Pemotretan (<code>sesi_foto</code>)</strong>
            <div style="font-size:11.6px; margin-top:3px;">Jangan foto 100 kali di tempat yang sama dalam 1 menit! Variasikan meja, sudut cahaya (<em>terang vs redup</em>), dan kondisi latar (<code>polos</code> vs <code>ramai</code>).</div>
          </div>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;">
            <strong style="color:#137333;">2. Penamaan File Bersih &amp; Bebas Spasi</strong>
            <div style="font-size:11.6px; margin-top:3px;">Contoh baku: <code>elsa_polos_01.jpg</code> (huruf kecil, garis bawah, angka urut) sehingga mudah dilacak dan di-<em>audit</em>.</div>
          </div>
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293;">
            <strong style="color:#B06000;">3. Konversi Format Aman (<code>.HEIC &rarr; .jpg</code>)</strong>
            <div style="font-size:11.6px; margin-top:3px;">Kamera iPhone menyimpan <code>3024×4032 .HEIC</code>; kita konversi &amp; koreksi EXIF menjadi <code>{d['clean_w']}×{d['clean_h']} .jpg</code> agar ringan di GitHub &amp; Colab.</div>
          </div>
        </div>

        <div class="card" style="border-top:5px solid #EA4335; justify-content:space-between; gap:8px;">
          <span class="pill red" style="width:fit-content;">4 PEMERIKSAAN WAJIB SAAT DATA MASUK</span>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;">
            <strong style="color:#C5221F;">A. Deteksi File Rusak (<code>Image.verify()</code>)</strong>
            <div style="font-size:11.6px; margin-top:3px;">Menyaring foto terpotong / corrupt sebelum menghentikan loop training di tengah jalan.</div>
          </div>
          <div class="mini-box">
            <strong style="color:#202124;">B. Cek Duplikat Identik (<code>SHA-256 Hash</code>)</strong>
            <div style="font-size:11.6px; margin-top:3px;">Mendeteksi dua file kembar identik meskipun namanya berbeda (<code>IMG_01.jpg</code> vs <code>copy.jpg</code>).</div>
          </div>
          <div class="mini-box">
            <strong style="color:#202124;">C. Deteksi Foto <em>Burst</em> &amp; EXIF HP Miring</strong>
            <div style="font-size:11.6px; margin-top:3px;">Foto beruntun berselang 1–2 detik dikelompokkan dalam 1 <code>sesi_foto</code>, dan rotasi EXIF distandarkan.</div>
          </div>
          <div class="callout blue" style="font-size:11.5px; padding:8px 11px;">
            <strong>Catatan Dataset Frozen:</strong> <code>{n_tot} foto</code>, <code>{sp['total_sessions']} sesi</code>, <code>0 rusak</code>, <code>0 duplikat</code> — tetapi <code>polos</code> ({cond['polos']}) &gt; <code>ramai</code> ({cond['ramai']})!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S07: SIMULATOR #1 (Collection Quality & Anomaly Inspector)
    slides.append(f"""
    <section class="slide" id="sim-col-slide" data-title="1.2 Simulator #1 — Audit Koleksi & Anomali Foto" data-notes="Alokasi waktu: 2.5 menit. Simulator #1: pilih karakter dan uji 4 kondisi kualitas koleksi (Ideal Multi-Sesi, Burst Kembar SHA-256, EXIF Miring, Bias Polos 100%) serta jalankan Play Audit.">
      <div class="kicker">TAHAP #1 &middot; SIMULATOR INTERAKTIF COLLECTION AUDIT</div>
      <h2>Simulator #1: <span class="hl-blue">Inspeksi Koleksi</span> &amp; <span class="hl-red">Deteksi Jebakan Data</span></h2>

      <div class="sim-bar pdf-keep-ui" id="sim-col-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:5px 9px; gap:6px;">
        <div style="display:flex; gap:5px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="col-play-btn" onclick="playColSim()">&#9654; Play Audit</button>
          <button type="button" class="btn-ui outline" onclick="stepColSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Cek</button>
          <button type="button" class="btn-ui outline" onclick="resetColSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="col-mode-bar">
          <button type="button" class="btn-ui" data-colmode="ideal" onclick="setColMode('ideal')">1. Multi-Sesi Sehat ✓</button>
          <button type="button" class="btn-ui outline" data-colmode="burst" onclick="setColMode('burst')">2. Foto Burst / Duplikat</button>
          <button type="button" class="btn-ui outline" data-colmode="exif" onclick="setColMode('exif')">3. EXIF HP Terputar</button>
          <button type="button" class="btn-ui outline" data-colmode="bias" onclick="setColMode('bias')">4. Bias 100% Polos</button>
        </div>
        <div class="kpi-row">
          <span class="pill green" id="col-score-pill">Skor Koleksi: 94/100</span>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="justify-content:space-between; padding:12px 14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:13px;" id="col-vis-ttl">Sampel Koleksi Masuk (Frozen v1)</strong>
            <span class="pill blue" id="col-hash-pill" style="font-size:9.5px;">SHA-256 Unik ✓</span>
          </div>
          <div id="col-grid-photos" style="display:grid; grid-template-columns:repeat(3, 1fr); gap:8px; flex:1; align-items:stretch;"></div>
          <div class="callout green" id="col-diag-box" style="font-size:11.6px; padding:8px 11px;">
            <strong>Sehat:</strong> Foto diambil di beberapa sesi berbeda, sudut beragam, EXIF tegak, dan SHA-256 100% unik.
          </div>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:12px 14px; gap:8px;">
          <strong style="font-family:var(--font-title); font-size:13px;">Laporan Checklist Audit Koleksi Otomatis</strong>
          <div style="display:flex; flex-direction:column; gap:8px; flex:1; justify-content:space-evenly;" id="col-checks-list"></div>
          <div style="background:#FFFFFF; border:1px solid #DADCE0; border-radius:9px; padding:8px 10px; font-family:var(--font-code); font-size:10px; color:#202124;" id="col-cli-log">
            <code>audit_koleksi(FROZEN_DIR) &rarr; {n_tot} valid | 0 corrupt | 0 duplikat</code>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S08: Real Frozen Collection Inventory
    slides.append(f"""
    <section class="slide" data-title="1.3 Hasil Audit Nyata Dataset Frozen" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan statistik riil hasil eksekusi pada data/frozen_v1/: {n_tot} foto dari {sp['total_sessions']} sesi pemotretan, seimbang antar 5 kelas, namun rasio latar polos vs ramai belum seimbang.">
      <div class="kicker">TAHAP #1 &middot; HASIL AUDIT DATA NYATA (data/frozen_v1/)</div>
      <h2>Potret Nyata Dataset Frozen: <span class="hl-blue">{n_tot} Foto</span> dari <span class="hl-green">{sp['total_sessions']} Sesi Pemotretan</span></h2>
      <div style="display:grid; grid-template-columns:1.28fr 0.72fr; gap:12px; flex:1; min-height:0; align-items:stretch;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P03B/01_collection_inventory.png" alt="Audit Koleksi Frozen v1" style="width:100%; height:100%; max-height:380px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; gap:8px; padding:12px 14px;">
          <div class="card-top-bar bar-blue"></div>
          <strong style="font-family:var(--font-title); font-size:13.5px;">Temuan Audit Koleksi Nyata</strong>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;">
            <strong style="color:#137333;">1. Jumlah Per Karakter Seimbang</strong>
            <div style="font-size:11.4px; margin-top:2px;"><code>anna:{cc['anna']}</code> &middot; <code>elsa:{cc['elsa']}</code> &middot; <code>kristoff:{cc['kristoff']}</code> &middot; <code>olaf:{cc['olaf']}</code> &middot; <code>sven:{cc['sven']}</code> (28–30 foto/kelas).</div>
          </div>
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293;">
            <strong style="color:#B06000;">2. Ketidakseimbangan Latar</strong>
            <div style="font-size:11.4px; margin-top:2px;">Latar <code>polos</code> = <strong>{cond['polos']}</strong> (~71%), sedangkan <code>ramai</code> = <strong>{cond['ramai']}</strong> (~29%) &rarr; rawan bias latar jika asal split!</div>
          </div>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">3. Integritas File 100% Bersih</strong>
            <div style="font-size:11.4px; margin-top:2px;">Resolusi seragam <code>{d['clean_w']}×{d['clean_h']}</code>, file rusak <code>{d['corrupt_count']}</code>, duplikat SHA-256 <code>{d['duplicate_count']}</code>.</div>
          </div>
          <div class="callout red" style="font-size:11.3px; padding:8px 10px;">
            <strong>Kunci ke Tahap #2:</strong> Karena foto diambil dalam <code>{sp['total_sessions']} sesi</code>, membagi data acak akan membuat foto satu sesi saling bocor!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S09: QA #2
    slides.append(
        make_qa_slide(
            qa_id="qa2",
            qa_num=2,
            kicker="TAHAP #1 &middot; TANYA-JAWAB #2",
            title_html='Jebakan Kuantitas: <span class="hl-blue">500 Foto Sekaligus</span> vs <span class="hl-green">100 Foto Beragam</span>',
            question_html="Manakah koleksi data yang membuat model CNN jauh lebih tangguh mengenali Elsa saat diuji di meja kamar berantakan: <strong>(A) 500 foto Elsa</strong> difoto beruntun di dinding putih yang sama, atau <strong>(B) 120 foto Elsa</strong> dari 6 pencahayaan dan sudut meja berbeda?",
            choices=[
                "A. 500 foto dari 1 sesi (jumlah besar selalu menang mutlak).",
                "B. 120 foto dari 6 sesi berbeda (keragaman latar & cahaya melatih generalisasi).",
                "C. Keduanya persis sama saja hasilnya.",
            ],
            answer_html="<strong>Benar: B!</strong> 500 foto beruntun (*burst*) hanya memberi informasi yang hampir kembar — model cepat menghafal dinding putih itu saja (*shortcut learning*). Variasi latar & cahaya antar-sesi jauh lebih berharga!",
            vis_q_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="12" y="16" width="120" height="146" rx="10" fill="#FCE8E6" stroke="#EA4335"/>
              <text x="72" y="42" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#C5221F">Opsi A: 500 Foto</text>
              <text x="72" y="64" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">1 Sesi Burst Sama</text>
              <text x="72" y="106" text-anchor="middle" font-family="Poppins" font-size="22" font-weight="700" fill="#EA4335">?</text>
              <rect x="148" y="16" width="120" height="146" rx="10" fill="#E6F4EA" stroke="#34A853"/>
              <text x="208" y="42" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#137333">Opsi B: 120 Foto</text>
              <text x="208" y="64" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">6 Sesi Berbeda</text>
              <text x="208" y="106" text-anchor="middle" font-family="Poppins" font-size="22" font-weight="700" fill="#34A853">?</text>
            </svg>""",
            vis_a_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="12" y="16" width="120" height="146" rx="10" fill="#FCE8E6" stroke="#EA4335"/>
              <text x="72" y="42" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#C5221F">A: Hafal Dinding</text>
              <text x="72" y="88" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">499 foto nyaris kembar</text>
              <text x="72" y="138" text-anchor="middle" font-family="Poppins" font-size="10.5" font-weight="700" fill="#C5221F">Gagal di Ramai ✕</text>
              <rect x="148" y="16" width="120" height="146" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
              <text x="208" y="42" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#137333">B: Kaya Variasi ✓</text>
              <text x="208" y="88" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">Belajar bentuk figur</text>
              <text x="208" y="138" text-anchor="middle" font-family="Poppins" font-size="10.5" font-weight="700" fill="#137333">Tangguh Generalisasi!</text>
            </svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.5 menit. Tegaskan makna keragaman antar-sesi.",
            bar_color="blue",
            correct_choice="B",
            data_title="Tanya-Jawab #2 — Kualitas vs Kuantitas Foto",
        )
    )

    # =========================================================================
    # BAB 2: DATA SPLITTING (S10–S14) · 9.5 menit
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-red",
            kicker="TAHAP 2 DARI 5 &middot; DATA SPLITTING",
            title="Data Splitting:<br/>Ujian Jujur Bebas Bocor",
            description="Membagi Train, Validation, dan Test Set secara Stratified + Group Split tepat setelah koleksi — sebelum pengolahan atau augmentasi!",
            footer_label=FOOTER,
            data_title="Bab 2 — Tahap #2 Data Splitting",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 2 (Tahap #2 Data Splitting).",
        )
    )

    # S11: Why 3 Sets + Why Split is Step 2
    slides.append(f"""
    <section class="slide" data-title="2.1 Peran Train, Val, Test & Posisi Split #2" data-notes="Alokasi waktu: 2.0 menit. Jelaskan analogi Buku Latihan (Train), Try Out (Validation), dan Ujian Nasional (Test), serta mengapa Split dilakukan di Tahap #2 sebelum Data Processing dan Data Augmentation.">
      <div class="kicker">TAHAP #2 &middot; DATA SPLITTING &amp; ANTI-LEAKAGE</div>
      <h2>Analogi <span class="hl-blue">Latihan</span>, <span class="hl-yellow">Try Out</span> &amp; <span class="hl-green">Ujian Akhir</span> (+ Mengapa di Tahap #2)</h2>
      <div style="display:grid; grid-template-columns:repeat(3, minmax(0,1fr)); gap:11px; margin-top:4px;">
        <div class="card" style="border-top:5px solid #4285F4; background:#F8FAFF; justify-content:space-between;">
          <span class="pill blue" style="width:fit-content;">TRAIN SET (~70% &middot; {gc['train']} FOTO)</span>
          <div class="card-title" style="font-size:15px;">1. Latihan Soal &amp; PR</div>
          <p class="card-text" style="font-size:12px;">Satu-satunya wilayah tempat model mengubah bobot (<em>backpropagation</em>), tempat menghitung statistik normalisasi (<code>mean/std</code>), dan tempat menerapkan <em>Data Augmentation</em>.</p>
          <div class="callout blue" style="font-size:11px; padding:7px 9px;">Model boleh melihat wilayah ini berkali-kali (berpuluh epoch).</div>
        </div>
        <div class="card" style="border-top:5px solid #FBBC04; background:#FFFDF5; justify-content:space-between;">
          <span class="pill yellow" style="width:fit-content;">VALIDATION SET (~15% &middot; {gc['val']} FOTO)</span>
          <div class="card-title" style="font-size:15px;">2. Try Out Berkala</div>
          <p class="card-text" style="font-size:12px;">Dipakai setiap akhir epoch untuk mengecek gejala <em>overfitting</em>, menyetel <em>hyperparameter</em> (learning rate, jumlah layer), dan memicu <code>ModelCheckpoint</code>.</p>
          <div class="callout yellow" style="font-size:11px; padding:7px 9px;">Tidak pernah dipakai untuk update bobot langsung!</div>
        </div>
        <div class="card" style="border-top:5px solid #34A853; background:#F5FBF7; justify-content:space-between;">
          <span class="pipe-num pill green" style="width:fit-content;">TEST SET (~15% &middot; {gc['test']} FOTO)</span>
          <div class="card-title" style="font-size:15px;">3. Ujian Nasional (1&times; Saja)</div>
          <p class="card-text" style="font-size:12px;">Brankas terkunci hingga semua eksperimen selesai. Hanya dibuka <strong>1 kali di paling akhir</strong> untuk menghitung rapor jujur akurasi di laporan &amp; Grad-CAM.</p>
          <div class="callout green" style="font-size:11px; padding:7px 9px;">Steril dari normalisasi global &amp; bebas augmentasi!</div>
        </div>
      </div>

      <div class="callout red" style="margin-top:8px; font-size:12.2px;">
        <strong>Mengapa Splitting Ditempatkan di Tahap #2 (Sebelum Processing &amp; Augmentation)?</strong><br/>
        Karena begitu data terpisah ke folder <code>train/</code>, <code>val/</code>, dan <code>test/</code>: (1) statistik warna/skala di Tahap #4 hanya dihitung dari <code>train/</code>, dan (2) augmentasi di Tahap #5 otomatis hanya menyentuh <code>train/</code> — menutup pintu kebocoran!
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S12: SIMULATOR #2 (Stratified Group Split vs Naive Random Split)
    slides.append(f"""
    <section class="slide" id="sim-split-slide" data-title="2.2 Simulator #2 — Stratified Group Split vs Random Split" data-notes="Alokasi waktu: 3.0 menit. Simulator #2: bandingkan Naive Random Split (bocor burst sesi foto) vs Stratified Group Split per sesi_foto pada 7 sesi nyata Frozen v1, dengan tombol Play Split dan slider rasio.">
      <div class="kicker">TAHAP #2 &middot; SIMULATOR INTERAKTIF DATA SPLITTING</div>
      <h2>Simulator #2: <span class="hl-red">Naive Random</span> vs <span class="hl-green">Stratified Group Split</span></h2>

      <div class="sim-bar pdf-keep-ui" id="sim-split-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:5px 9px; gap:6px;">
        <div style="display:flex; gap:5px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="sp-play-btn" onclick="playSplitSim()">&#9654; Play Split</button>
          <button type="button" class="btn-ui outline" onclick="stepSplitSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Sesi</button>
          <button type="button" class="btn-ui outline" onclick="resetSplitSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:5px; align-items:center;" id="sp-mode-bar">
          <button type="button" class="btn-ui outline" data-spmode="naive" onclick="setSplitMode('naive')">1. Naive Random (Bocor!)</button>
          <button type="button" class="btn-ui" data-spmode="group" onclick="setSplitMode('group')">2. Group Split per Sesi ✓</button>
        </div>
        <div class="kpi-row">
          <span class="pill green" id="sp-leak-pill">0 / 7 Sesi Bocor ✓</span>
        </div>
      </div>

      <div class="card" style="flex:1; min-height:0; justify-content:space-between; padding:11px 14px; gap:8px;">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <strong style="font-family:var(--font-title); font-size:12.8px;" id="sp-grid-ttl">Alokasi 7 Sesi Pemotretan Frozen (<code>sesi_foto</code>)</strong>
          <span style="font-family:var(--font-code); font-size:10px; color:#5F6368;" id="sp-ratio-lbl">Train: {gc['train']} &middot; Val: {gc['val']} &middot; Test: {gc['test']}</span>
        </div>

        <div class="sess-grid" id="sp-sess-grid"></div>

        <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
          <div class="mini-box" id="sp-dist-box" style="background:#F8F9FA;">
            <strong style="font-size:11.6px;">Keseimbangan 5 Kelas di Tiap Split:</strong>
            <div style="font-family:var(--font-code); font-size:10.4px; margin-top:4px; color:#202124;" id="sp-cls-txt">
              Train: A={sd['train']['by_class']['anna']}, E={sd['train']['by_class']['elsa']}, K={sd['train']['by_class']['kristoff']}, O={sd['train']['by_class']['olaf']}, S={sd['train']['by_class']['sven']} | Val &amp; Test masing-masing 4/kelas ✓
            </div>
          </div>
          <div class="callout green" id="sp-verdict-box" style="font-size:11.4px; padding:8px 11px;">
            <strong>Bebas Data Leakage!</strong> Seluruh foto dari sesi yang sama masuk ke 1 split penuh — ujian Test benar-benar menguji latar &amp; sesi baru!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S13: Real Experiment + split_log.csv
    slides.append(f"""
    <section class="slide" data-title="2.3 Bukti Nyata Group Split & split_log.csv" data-notes="Alokasi waktu: 2.5 menit. Tunjukkan perbandingan grafis Naive Split (7/7 sesi bocor) vs Group Split (0 sesi bocor) serta struktur folder split/ dan file split_log.csv untuk reproducibility.">
      <div class="kicker">TAHAP #2 &middot; BUKTI EKSPERIMEN &amp; REPRODUCIBILITY</div>
      <h2>Hasil Split Nyata Frozen &amp; Catatan Reproduksi (<code>split_log.csv</code>)</h2>
      <div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P03B/02_splitting_group_vs_naive.png" alt="Naive vs Group Split Frozen" style="width:100%; height:100%; max-height:375px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; gap:8px; padding:12px 14px;">
          <div class="card-top-bar bar-red"></div>
          <strong style="font-family:var(--font-title); font-size:13px;">Struktur Output &amp; Audit <code>split_log.csv</code></strong>
          <div class="det-code" style="font-size:9.8px;">
            split/<br/>
            ├── train/&lt;kelas&gt;/ ({gc['train']} foto)<br/>
            ├── val/&lt;kelas&gt;/   ({gc['val']} foto)<br/>
            └── test/&lt;kelas&gt;/  ({gc['test']} foto)<br/>
            + split_log.csv (SEED=42)
          </div>
          <table class="cmp-table" style="font-size:9.6px;">
            <thead><tr><th>Kolom</th><th>Fungsi Audit</th></tr></thead>
            <tbody>
              <tr><td><code>file, kelas</code></td><td>Lokasi foto &amp; label target</td></tr>
              <tr><td><code>sesi_foto</code></td><td>Kunci grup anti-<em>burst leakage</em></td></tr>
              <tr><td><code>split, seed</code></td><td>Posisi + pengunci reproduksi (<code>42</code>)</td></tr>
              <tr><td><code>sha256</code></td><td>Cek 0 hash kembar antar split</td></tr>
            </tbody>
          </table>
          <div class="callout green" style="font-size:11.2px; padding:7px 10px;">
            <strong>Hasil Verifikasi Nyata:</strong> <code>shared_sessions = {sp['group_shared_sessions']}</code> &middot; <code>shared_hashes = {sp['shared_hashes']}</code>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S14: QA #3
    slides.append(
        make_qa_slide(
            qa_id="qa3",
            qa_num=3,
            kicker="TAHAP #2 &middot; TANYA-JAWAB #3",
            title_html='Disiplin Menjaga <span class="hl-green">Test Set</span> Tetap Jujur',
            question_html="Peserta sudah memiliki hasil akurasi <code>Test Set</code> 76%, lalu merasa belum puas dan mengutak-atik learning rate serta augmentasi <strong>berulang kali melihat skor Test Set</strong> sampai naik ke 91%. Apa akibatnya?",
            choices=[
                "A. Tidak ada masalah, akurasi 91% artinya model pasti 91% di kamera baru.",
                "B. Terjadi Test-Set Overfitting: secara tidak langsung kita menyetel model demi menghafal soal Test Set.",
                "C. TensorFlow akan melempar SyntaxError pada epoch berikutnya.",
            ],
            answer_html="<strong>Benar: B!</strong> Penyetelan model berulang harus dilakukan memakai <strong>Validation Set</strong>. Begitu kita menyetel model berdasarkan skor Test Set, Test Set berubah menjadi Validation Set ke-2 dan kehilangan netralitasnya sebagai alat ukur akhir.",
            vis_q_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="16" y="22" width="248" height="140" rx="12" fill="#FFF8E1" stroke="#FBBC04" stroke-width="1.6"/>
              <text x="140" y="54" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#B06000">Loop Penyetelan Model:</text>
              <text x="140" y="84" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#202124">Ubah LR -&gt; Cek Test Set (76%)</text>
              <text x="140" y="106" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#202124">Ubah Aug -&gt; Cek Test Set (84%)</text>
              <text x="140" y="128" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#C5221F">Ubah Epoch -&gt; Cek Test Set (91%)</text>
            </svg>""",
            vis_a_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="16" y="20" width="248" height="64" rx="10" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
              <text x="140" y="44" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#1A73E8">Loop Eksperimen = VALIDATION SET ✓</text>
              <text x="140" y="64" text-anchor="middle" font-family="Roboto" font-size="9.8" fill="#202124">Bebas coba LR, Dropout, &amp; Augmentasi</text>
              <rect x="16" y="98" width="248" height="64" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="1.8"/>
              <text x="140" y="122" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#137333">Evaluasi Final 1x = TEST SET ✓</text>
              <text x="140" y="142" text-anchor="middle" font-family="Roboto" font-size="9.8" fill="#202124">Dipakai 1x untuk rapor &amp; Grad-CAM</text>
            </svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.5 menit. Tegaskan aturan metodologi evaluasi sekali pada Test Set.",
            bar_color="green",
            correct_choice="B",
            data_title="Tanya-Jawab #3 — Test Set Dipakai Sekali",
        )
    )

    # =========================================================================
    # BAB 3: DATA ANNOTATION (S15–S19) · 8.0 menit
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-green",
            kicker="TAHAP 3 DARI 5 &middot; DATA ANNOTATION",
            title="Data Annotation:<br/>Kunci Jawaban Konsisten",
            description="Memberikan label yang akurat & seragam di proyek klasifikasi Frozen (folder-per-class & metadata.csv), plus mengenal Bounding Box & Mask.",
            footer_label=FOOTER,
            data_title="Bab 3 — Tahap #3 Data Annotation",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 3 (Tahap #3 Data Annotation).",
        )
    )

    # S16: Annotation Types Visual Map on Frozen
    slides.append(f"""
    <section class="slide" data-title="3.1 Peta Jenis Anotasi — Frozen & Konsep BBox/Mask" data-notes="Alokasi waktu: 2.0 menit. Fokus pada format anotasi proyek kita (Image Classification: folder-per-class + metadata.csv), lalu kenalkan secara konseptual format Bounding Box (YOLO/COCO) dan Segmentation Mask pada foto Elsa.">
      <div class="kicker">TAHAP #3 &middot; DATA ANNOTATION (PROYEK KLASIFIKASI + KONSEP LANJUT)</div>
      <h2>Jenis Anotasi Visual: <span class="hl-blue">Klasifikasi (Proyek Ini)</span> vs <span class="hl-green">BBox &amp; Mask</span></h2>
      <div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P03B/03_annotation_types_frozen.png" alt="3 Jenis Anotasi Frozen" style="width:100%; height:100%; max-height:375px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; gap:8px; padding:12px 14px;">
          <div class="card-top-bar bar-green"></div>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">1. Folder-per-Class + CSV (Proyek Frozen)</strong>
            <div style="font-size:11.3px; margin-top:2px;">Setiap foto dalam <code>train/elsa/</code> otomatis berlabel <code>elsa</code> saat dimuat Keras, dilengkapi <code>metadata.csv</code> (kelas + kondisi).</div>
          </div>
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293;">
            <strong style="color:#B06000;">2. Bounding Box (Konsep Detection)</strong>
            <div style="font-size:11.3px; margin-top:2px;">Jika satu foto memuat beberapa figur sekaligus, anotator menggambar kotak <code>[x, y, w, h]</code> + nama kelas (mis. format YOLO/COCO).</div>
          </div>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;">
            <strong style="color:#137333;">3. Mask Poligon (Konsep Segmentation)</strong>
            <div style="font-size:11.3px; margin-top:2px;">Mewarnai piksel per piksel tepat di kontur gaun &amp; rambut Elsa (dipakai saat butuh batas bentuk presisi).</div>
          </div>
          <div class="callout blue" style="font-size:11.2px; padding:7px 10px;">
            <strong>Prinsip Praktis:</strong> Pilih format anotasi paling sederhana yang menjawab tugas — proyek kita cukup <strong>1 label per foto</strong>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S17: SIMULATOR #3 (Annotation Studio & Label Audit)
    slides.append(f"""
    <section class="slide" id="sim-ann-slide" data-title="3.2 Simulator #3 — Studio Anotasi & Audit Label" data-notes="Alokasi waktu: 2.5 menit. Simulator #3: jelajahi 3 mode anotasi pada Elsa (Folder-per-Class, metadata.csv, BBox/Mask Konsep) dan uji Audit Typo & Salah Label.">
      <div class="kicker">TAHAP #3 &middot; SIMULATOR INTERAKTIF DATA ANNOTATION</div>
      <h2>Simulator #3: <span class="hl-green">Studio Anotasi</span> &amp; <span class="hl-red">Audit Konsistensi Label</span></h2>

      <div class="sim-bar pdf-keep-ui" id="sim-ann-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:5px 9px; gap:6px;">
        <div style="display:flex; gap:5px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="ann-play-btn" onclick="playAnnSim()">&#9654; Play Mode</button>
          <button type="button" class="btn-ui outline" onclick="stepAnnSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Mode</button>
          <button type="button" class="btn-ui outline" onclick="resetAnnSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="ann-mode-bar">
          <button type="button" class="btn-ui" data-annm="folder" onclick="setAnnMode('folder')">1. Folder-per-Class</button>
          <button type="button" class="btn-ui outline" data-annm="csv" onclick="setAnnMode('csv')">2. metadata.csv</button>
          <button type="button" class="btn-ui outline" data-annm="bbox" onclick="setAnnMode('bbox')">3. BBox &amp; Mask (Konsep)</button>
          <button type="button" class="btn-ui outline" data-annm="noise" onclick="setAnnMode('noise')">4. Simulasi Typo / Salah Label</button>
        </div>
        <div class="kpi-row">
          <span class="pill green" id="ann-status-pill">5 Kelas Kanonik ✓</span>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:0.88fr 1.12fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="justify-content:space-between; padding:11px 13px; align-items:center;">
          <div style="display:flex; justify-content:space-between; width:100%; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.6px;" id="ann-vis-ttl">Pratinjau Label pada Foto Elsa</strong>
            <span class="pill blue" id="ann-task-pill" style="font-size:9px;">Classification</span>
          </div>
          <div style="position:relative; width:195px; height:246px; border-radius:10px; overflow:hidden; border:2px solid #34A853; background:#F8F9FA;" id="ann-photo-box">
            <img src="assets/P03B/thumb_elsa.jpg" alt="Anotasi Elsa" style="width:100%; height:100%; object-fit:cover;"/>
            <div id="ann-overlay-el" style="position:absolute; inset:0; pointer-events:none;"></div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.6px; width:100%; text-align:center; background:#F1F3F4; padding:5px 8px; border-radius:7px;" id="ann-tag-foot">
            kelas = 'elsa' | kondisi = 'polos'
          </div>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:12px 14px; gap:8px;">
          <strong style="font-family:var(--font-title); font-size:13px;" id="ann-panel-ttl">Representasi Data &amp; Pemeriksaan Otomatis</strong>
          <div id="ann-code-preview" class="det-code" style="font-size:10.2px; flex:1; display:flex; flex-direction:column; justify-content:center;"></div>
          <div id="ann-audit-callout" class="callout green" style="font-size:11.6px; padding:9px 11px;">
            <strong>Audit Bersih:</strong> Seluruh folder &amp; baris <code>metadata.csv</code> tepat berada di daftar kanonik <code>["anna", "elsa", "kristoff", "olaf", "sven"]</code>.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S18: Annotation Rules & Quality
    slides.append(f"""
    <section class="slide" data-title="3.3 Aturan Emas Kualitas Anotasi" data-notes="Alokasi waktu: 1.5 menit. Berikan 4 aturan emas anotasi agar kunci jawaban bersih, terutama dalam tim atau penambahan foto baru (v2).">
      <div class="kicker">TAHAP #3 &middot; STANDAR KUALITAS ANOTASI</div>
      <h2>4 Aturan Agar <span class="hl-green">Kunci Jawaban</span> Tidak Pernah Membingungkan Model</h2>
      <div class="grid-2" style="flex:1; min-height:0;">
        <div class="card" style="border-top:5px solid #34A853; justify-content:space-between;">
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;">
            <strong style="color:#137333;">1. Gunakan Daftar Kelas Kanonik Tunggal</strong>
            <div style="font-size:11.8px; margin-top:3px;">Kunci <code>CLASS_NAMES = ["anna", "elsa", "kristoff", "olaf", "sven"]</code> huruf kecil semua. Tolak otomatis <code>"Elsa"</code>, <code>"elsa "</code>, atau <code>"elza"</code>!</div>
          </div>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">2. Panduan Tertulis Saat Ragu (Guideline)</strong>
            <div style="font-size:11.8px; margin-top:3px;">Tetapkan batas kapan latar disebut <code>polos</code> vs <code>ramai</code> (mis. ada barang lain di belakang figur &rarr; wajib <code>ramai</code>).</div>
          </div>
        </div>
        <div class="card" style="border-top:5px solid #4285F4; justify-content:space-between;">
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293;">
            <strong style="color:#B06000;">3. Cek Silang Label vs Folder (Cross-Check)</strong>
            <div style="font-size:11.8px; margin-top:3px;">Pastikan setiap file di <code>split/train/elsa/</code> juga tercatat berkelas <code>elsa</code> di <code>metadata.csv</code> (tidak salah pindah folder).</div>
          </div>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;">
            <strong style="color:#C5221F;">4. Label Noise Sangat Mematikan Data Kecil</strong>
            <div style="font-size:11.8px; margin-top:3px;">Pada {n_tot} foto (~28/kelas), salah label 3 foto saja merusak &gt;10% sinyal guru pada kelas tersebut!</div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S19: QA #4
    slides.append(
        make_qa_slide(
            qa_id="qa4",
            qa_num=4,
            kicker="TAHAP #3 &middot; TANYA-JAWAB #4",
            title_html='Kesalahan Klasik pada <span class="hl-green">Folder-per-Class</span>',
            question_html="Saat menyusun folder <code>split/train/</code>, tim pembuat dataset tidak sengaja membuat sub-folder bernama <code>Elsa/</code> (huruf E kapital) di samping <code>elsa/</code> (huruf kecil) sehingga ada 6 folder. Apa dampak langsung saat Keras memuatnya dengan <code>image_dataset_from_directory()</code>?",
            choices=[
                "A. Keras otomatis menggabungkan 'Elsa/' dan 'elsa/' jadi satu kelas.",
                "B. Keras mengira ada 6 kelas terpisah (indeks label & softmax berubah menjadi 6 output) dan memicu error/ketidakcocokan!",
                "C. Semua foto di dalam folder 'Elsa/' otomatis diubah ke grayscale.",
            ],
            answer_html="<strong>Benar: B!</strong> Fungsi pemuat folder menganggap setiap nama sub-folder unik (case-sensitive di Linux/Colab) sebagai <strong>kelas terpisah</strong>! Validasi huruf kecil kanonik di Tahap #3 mencegah bug senyap ini.",
            vis_q_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="20" y="20" width="240" height="142" rx="10" fill="#F8F9FA" stroke="#DADCE0"/>
              <text x="140" y="45" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#202124">Isi folder train/:</text>
              <text x="50" y="72" font-family="Roboto Mono" font-size="10.5" fill="#137333">1. anna/</text>
              <text x="50" y="92" font-family="Roboto Mono" font-size="10.5" fill="#C5221F">2. Elsa/   &lt;-- E besar!</text>
              <text x="50" y="112" font-family="Roboto Mono" font-size="10.5" fill="#1A73E8">3. elsa/</text>
              <text x="50" y="132" font-family="Roboto Mono" font-size="10.5" fill="#202124">4. kristoff/  5. olaf/  6. sven/</text>
            </svg>""",
            vis_a_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="20" y="20" width="240" height="64" rx="10" fill="#FCE8E6" stroke="#EA4335"/>
              <text x="140" y="44" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#C5221F">Terdeteksi 6 Kelas (Salah!)</text>
              <text x="140" y="64" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">Output Dense(5) vs 6 label -> CRASH</text>
              <rect x="20" y="98" width="240" height="64" rx="10" fill="#E6F4EA" stroke="#34A853"/>
              <text x="140" y="122" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#137333">Solusi: Validasi Kanonik ✓</text>
              <text x="140" y="142" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">assert set(folders) == set(CLASS_NAMES)</text>
            </svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.5 menit. Kasus nyata yang sangat sering menimpa pemula di Linux/Google Colab.",
            bar_color="green",
            correct_choice="B",
            data_title="Tanya-Jawab #4 — Typo Nama Folder & Label",
        )
    )

    # =========================================================================
    # BAB 4: DATA PROCESSING (S20–S24) · 9.0 menit
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-yellow",
            kicker="TAHAP 4 DARI 5 &middot; DATA PROCESSING",
            title="Data Processing:<br/>Menyeragamkan Tensor Tanpa Bocor",
            description="Koreksi EXIF, Resize proporsional (Letterbox), Normalisasi memakai statistik Train saja, serta penyaluran cepat lewat tf.data.",
            footer_label=FOOTER,
            data_title="Bab 4 — Tahap #4 Data Processing",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 4 (Tahap #4 Data Processing).",
        )
    )

    # S21: 4 Processing Steps
    slides.append(f"""
    <section class="slide" data-title="4.1 Data Processing — 4 Langkah Penyeragaman Foto" data-notes="Alokasi waktu: 2.0 menit. Jelaskan 4 langkah Data Processing: EXIF transpose, RGB 3-channel, Stretch vs Letterbox 224x224, serta Normalisasi bebas leakage (mean/std hanya dari Train atau preprocess_input MobileNetV2).">
      <div class="kicker">TAHAP #4 &middot; DATA PROCESSING (PASCA-SPLIT)</div>
      <h2>4 Langkah Mengubah JPG Menjadi <span class="hl-blue">Tensor Siap Hitung</span></h2>
      <div class="grid-2" style="flex:1; min-height:0;">
        <div class="card" style="border-top:5px solid #FBBC04; justify-content:space-between;">
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293;">
            <strong style="color:#B06000;">1. Koreksi EXIF Orientation</strong>
            <div style="font-size:11.6px; margin-top:2px;">Foto HP menyimpan orientasi di metadata EXIF; wajib <code>ImageOps.exif_transpose()</code> agar Elsa tidak miring 90°.</div>
          </div>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">2. Seragamkan Channel ke RGB (3 Kanal)</strong>
            <div style="font-size:11.6px; margin-top:2px;">Konversi <code>.convert("RGB")</code> sehingga RGBA (4 kanal PNG) atau Grayscale (1 kanal) selalu berbentuk <code>(H, W, 3)</code>.</div>
          </div>
        </div>
        <div class="card" style="border-top:5px solid #4285F4; justify-content:space-between;">
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;">
            <strong style="color:#137333;">3. Resize Seragam <code>224×224</code>: Letterbox vs Stretch</strong>
            <div style="font-size:11.6px; margin-top:2px;">Foto Frozen rasio <code>3:4</code> (<code>{d['clean_w']}×{d['clean_h']}</code>). <em>Stretch</em> bikin figur gepeng; <strong>Letterbox (<code>ImageOps.pad</code>)</strong> menjaga proporsi asli!</div>
          </div>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;">
            <strong style="color:#C5221F;">4. Normalisasi &amp; Aturan Train-Only Stats</strong>
            <div style="font-size:11.6px; margin-top:2px;">MobileNetV2 memakai skala <code>[-1, +1]</code> (<code>preprocess_input</code>). Jika memakai Z-score <code>(x-mean)/std</code>, <code>mean/std</code> wajib dari <strong>Train saja</strong>!</div>
          </div>
        </div>
      </div>
      <div class="callout blue" style="margin-top:6px; font-size:12px;">
        <strong>Selisih Statistik Nyata pada Frozen v1:</strong> Rata-rata RGB <strong>Train saja</strong> (<code>{ps['train_mean_rgb']}</code>) berbeda dari rata-rata <strong>All-Data bocor</strong> (<code>{ps['all_mean_rgb']}</code>) — menghitung stats sebelum split membocorkan warna Test!
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S22: SIMULATOR #4 (Pixel Transform & Anti-Leakage Normalizer)
    slides.append(f"""
    <section class="slide" id="sim-proc-slide" data-title="4.2 Simulator #4 — Lab Resize & Anti-Leakage Normalizer" data-notes="Alokasi waktu: 3.0 menit. Simulator #4: uji langsung Resize Stretch vs Letterbox 224x224 pada foto Frozen nyata, pilih skala [0..255], [0..1], atau MobileNetV2 [-1..+1], serta bandingkan Train-Only Stats vs All-Data Leak.">
      <div class="kicker">TAHAP #4 &middot; SIMULATOR INTERAKTIF DATA PROCESSING</div>
      <h2>Simulator #4: <span class="hl-blue">Letterbox vs Stretch</span> &amp; <span class="hl-red">Skala Normalisasi</span></h2>

      <div class="sim-bar pdf-keep-ui" id="sim-proc-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:5px 9px; gap:5px;">
        <div style="display:flex; gap:4px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="proc-play-btn" onclick="playProcSim()">&#9654; Play</button>
          <button type="button" class="btn-ui outline" onclick="stepProcSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Mode</button>
          <button type="button" class="btn-ui outline" onclick="resetProcSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="proc-resize-bar">
          <button type="button" class="btn-ui outline" data-procr="stretch" onclick="setProcState({{resize:'stretch'}})">Stretch 224&times;224</button>
          <button type="button" class="btn-ui" data-procr="letterbox" onclick="setProcState({{resize:'letterbox'}})">Letterbox Pad ✓</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="proc-norm-bar">
          <button type="button" class="btn-ui outline" data-procn="uint8" onclick="setProcState({{norm:'uint8'}})">[0..255]</button>
          <button type="button" class="btn-ui outline" data-procn="unit" onclick="setProcState({{norm:'unit'}})">[0..1]</button>
          <button type="button" class="btn-ui" data-procn="mobilenet" onclick="setProcState({{norm:'mobilenet'}})">[-1..+1] (MobV2)</button>
          <button type="button" class="btn-ui outline" data-procn="leak_z" onclick="setProcState({{norm:'leak_z'}})">Z-Score Bocor ❌</button>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:0.95fr 1.05fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="justify-content:space-between; padding:11px 14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.6px;" id="proc-vis-ttl">Transformasi Bentuk Foto Elsa (576&times;768 &rarr; 224&times;224)</strong>
            <span class="pill green" id="proc-ratio-pill" style="font-size:9.2px;">Rasio Asli Utuh ✓</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; align-items:center; flex:1;">
            <div style="text-align:center;">
              <div style="font-family:var(--font-title); font-size:10.5px; color:#5F6368; margin-bottom:4px;">1. Foto Asli 3:4</div>
              <div style="width:126px; height:168px; margin:0 auto; border-radius:8px; overflow:hidden; border:1.5px solid #DADCE0;">
                <img src="assets/P03B/thumb_elsa.jpg" alt="Asli 3:4" style="width:100%; height:100%; object-fit:cover;"/>
              </div>
            </div>
            <div style="text-align:center;">
              <div style="font-family:var(--font-title); font-size:10.5px; color:#137333; margin-bottom:4px;" id="proc-out-lbl">2. Output 224&times;224 (Letterbox)</div>
              <div id="proc-out-frame" style="width:160px; height:160px; margin:0 auto; border-radius:8px; overflow:hidden; border:2px solid #34A853; background:#D7D7D7; display:flex; align-items:center; justify-content:center;">
                <img id="proc-out-img" src="assets/P03B/thumb_elsa.jpg" alt="Output 224x224" style="width:120px; height:160px; object-fit:cover;"/>
              </div>
            </div>
          </div>
          <div class="callout green" id="proc-resize-note" style="font-size:11.3px; padding:7px 10px;">
            <strong>Letterbox Pad:</strong> Sisi kiri/kanan diberi pita abu netral agar rasio tubuh figur Elsa tetap presisi.
          </div>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:11px 14px; gap:7px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.6px;">Matriks Piksel Sampel Elsa (8&times;8 Tengah)</strong>
            <span class="pill blue" id="proc-scale-pill" style="font-size:9.2px;">float32 [-1.0, +1.0]</span>
          </div>
          <div id="proc-px-grid" class="px8-grid" style="max-width:265px; margin:0 auto; width:100%;"></div>
          <div style="background:#FFFFFF; border:1px solid #DADCE0; border-radius:8px; padding:6px 10px; font-family:var(--font-code); font-size:9.8px; color:#202124;" id="proc-stats-line">
            Train Mean RGB = {ps['train_mean_rgb']} | Std = {ps['train_std_rgb']}
          </div>
          <div class="callout blue" id="proc-norm-callout" style="font-size:11.4px; padding:8px 10px;">
            <strong>Skala Baku MobileNetV2:</strong> <code>(pixel / 127.5) - 1.0</code> memetakan angka <code>[0..255]</code> tepat ke <code>[-1..+1]</code> — aman &amp; bebas leakage!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S23: Real Processing Figure + tf.data
    slides.append(f"""
    <section class="slide" data-title="4.3 Hasil Visual Resize & Pipa tf.data Efisien" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan perbandingan nyata Stretch vs Letterbox pada foto 576x768 Elsa dan jelaskan alur pipa tf.data: image_dataset_from_directory -> cache -> prefetch(AUTOTUNE).">
      <div class="kicker">TAHAP #4 &middot; BUKTI NYATA &amp; PIPA <code>tf.data</code></div>
      <h2>Visual Asli Stretch vs Letterbox &amp; <span class="hl-blue">Pipa <code>tf.data</code> Cepat</span></h2>
      <div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P03B/04_processing_resize_norm.png" alt="Stretch vs Letterbox Elsa" style="width:100%; height:100%; max-height:375px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; gap:8px; padding:12px 14px;">
          <div class="card-top-bar bar-yellow"></div>
          <strong style="font-family:var(--font-title); font-size:13px;">Alur <code>tf.data</code> di TensorFlow / Colab</strong>
          <div class="det-code" style="font-size:9.8px;">
            ds = image_dataset_from_directory(<br/>
            &nbsp;&nbsp;"split/train", image_size=(224,224),<br/>
            &nbsp;&nbsp;batch_size=16, shuffle=True, seed=42)<br/>
            ds = ds.cache().prefetch(AUTOTUNE)
          </div>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">Apa Fungsi <code>.cache()</code> &amp; <code>.prefetch()</code>?</strong>
            <div style="font-size:11.3px; margin-top:2px;"><strong>Cache</strong> menyimpan batch di RAM setelah epoch 1; <strong>Prefetch</strong> menyiapkan batch ke-(N+1) di CPU selagi GPU melatih batch ke-N!</div>
          </div>
          <div class="callout green" style="font-size:11.3px; padding:7px 10px;">
            <strong>Catatan Keras:</strong> Masukkan lapisan <code>mobilenet_v2.preprocess_input</code> langsung di dalam grafik model agar inferensi foto baru otomatis terskala <code>[-1, +1]</code>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S24: QA #5
    slides.append(
        make_qa_slide(
            qa_id="qa5",
            qa_num=5,
            kicker="TAHAP #4 &middot; TANYA-JAWAB #5",
            title_html='Kesalahan Normalisasi: <span class="hl-red">Statistik Global</span> vs <span class="hl-green">Train Only</span>',
            question_html="Mengapa menghitung rata-rata (<code>mean</code>) dan simpangan baku (<code>std</code>) piksel dari <strong>seluruh 143 foto sebelum Split</strong> lalu memakainya untuk menormalisasi Data Train termasuk pelanggaran Data Leakage?",
            choices=[
                "A. Karena rata-rata warna/kecerahan Test Set ikut membentuk skala input Train Set — model 'mengintip' distribusi soal ujian.",
                "B. Karena Python tidak bisa menghitung mean dan std pada array float32.",
                "C. Karena nilai piksel otomatis menjadi lebih besar dari 255.",
            ],
            answer_html=f"<strong>Benar: A!</strong> Di Frozen v1 sendiri kita membuktikan <code>train_mean = {ps['train_mean_rgb']}</code> berbeda dari <code>all_mean = {ps['all_mean_rgb']}</code>. Statistik normalisasi selalu dianggap parameter yang <em>dipelajari dari Train</em>, lalu diterapkan apa adanya ke Val &amp; Test.",
            vis_q_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="16" y="20" width="248" height="142" rx="10" fill="#FCE8E6" stroke="#EA4335"/>
              <text x="140" y="48" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#C5221F">SALAH: scaler.fit(ALL_143)</text>
              <text x="140" y="74" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">all_mean = [0.570, 0.523, 0.484]</text>
              <text x="140" y="102" text-anchor="middle" font-family="Roboto" font-size="10.2" fill="#202124">Test Set ikut menentukan skala!</text>
              <text x="140" y="135" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#1A73E8">Seharusnya?</text>
            </svg>""",
            vis_a_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="16" y="20" width="248" height="68" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="1.8"/>
              <text x="140" y="44" text-anchor="middle" font-family="Poppins" font-size="11" font-weight="700" fill="#137333">BENAR: fit_stats(TRAIN_103) ✓</text>
              <text x="140" y="66" text-anchor="middle" font-family="Roboto Mono" font-size="9.2" fill="#202124">train_mean = [0.582, 0.537, 0.486]</text>
              <rect x="16" y="100" width="248" height="62" rx="10" fill="#E8F0FE" stroke="#4285F4"/>
              <text x="140" y="124" text-anchor="middle" font-family="Poppins" font-size="10.5" font-weight="700" fill="#1A73E8">Val &amp; Test hanya di-transform:</text>
              <text x="140" y="144" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">(X_test - train_mean) / train_std</text>
            </svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.5 menit. Soroti angka nyata perbedaan mean Train vs All-Data.",
            bar_color="yellow",
            correct_choice="A",
            data_title="Tanya-Jawab #5 — Anti-Leakage Normalisasi",
        )
    )

    # =========================================================================
    # BAB 5: DATA AUGMENTATION (S25–S29) · 9.0 menit
    # =========================================================================
    slides.append(
        make_divider_slide(
            bg_class="bg-blue",
            kicker="TAHAP 5 DARI 5 &middot; DATA AUGMENTATION",
            title="Data Augmentation:<br/>Variasi Aman di Train Set",
            description="Memperkaya sudut pandang & pencahayaan Train secara on-the-fly tanpa merusak identitas karakter, serta 0% mati di Val/Test.",
            footer_label=FOOTER,
            data_title="Bab 5 — Tahap #5 Data Augmentation",
            notes="Alokasi waktu: 0.5 menit. Masuk ke Bab 5 (Tahap #5 Data Augmentation).",
        )
    )

    # S26: Rules of Augmentation
    slides.append(f"""
    <section class="slide" data-title="5.1 Aturan Wajib Data Augmentation" data-notes="Alokasi waktu: 2.0 menit. Jelaskan cara kerja augmentasi on-the-fly Keras (preprocessing layers aktif saat training=True, mati di Val/Test) dan perbedaan Skenario S1 vs S2.">
      <div class="kicker">TAHAP #5 &middot; DATA AUGMENTATION (HANYA PADA TRAIN!)</div>
      <h2>Membuat {gc['train']} Foto Train Terasa Seperti <span class="hl-blue">Ratusan Sudut Baru</span></h2>
      <div class="grid-2" style="flex:1; min-height:0;">
        <div class="card" style="border-top:5px solid #34A853; justify-content:space-between;">
          <span class="pill green" style="width:fit-content;">ATURAN WAJIB AUGMENTATION</span>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;">
            <strong style="color:#137333;">1. Hanya Aktif Saat Training (<code>Train Only</code>)</strong>
            <div style="font-size:11.6px; margin-top:2px;">Di Keras, lapisan <code>RandomFlip</code>/<code>RandomRotation</code> otomatis <strong>aktif saat <code>training=True</code></strong> dan <strong>mati (0%)</strong> di Validation &amp; Test!</div>
          </div>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;">
            <strong style="color:#1A73E8;">2. Diterapkan On-the-Fly (Tidak Boros Harddisk)</strong>
            <div style="font-size:11.6px; margin-top:2px;">Diubah acak setiap epoch saat foto lewat menuju GPU — setiap epoch model melihat variasi baru!</div>
          </div>
          <div class="mini-box">
            <strong style="color:#202124;">3. Wajib Mempertahankan Identitas Label (<em>Label-Preserving</em>)</strong>
            <div style="font-size:11.6px; margin-top:2px;">Kalau manusia sudah tidak mengenali itu Elsa setelah diaugmentasi, berarti parameter augmentasinya berlebihan!</div>
          </div>
        </div>

        <div class="card" style="border-top:5px solid #4285F4; justify-content:space-between;">
          <span class="pill blue" style="width:fit-content;">AUGMENTASI AMAN VS BERBAHAYA DI FROZEN</span>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;">
            <strong style="color:#137333;">✓ Aman Dipakai pada Figurin Frozen:</strong>
            <div style="font-size:11.5px; margin-top:2px;"><code>Flip Horizontal</code>, <code>Rotasi ±10°</code> (kemiringan kamera wajar), <code>Zoom ±12%</code>, <code>Brightness/Contrast ±15%</code>.</div>
          </div>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;">
            <strong style="color:#C5221F;">✕ Merusak Identitas Karakter Frozen:</strong>
            <div style="font-size:11.5px; margin-top:2px;"><code>Flip Vertikal</code> (figur berdiri terbalik), <code>Hue/Invert Ekstrem</code> (gaun biru Elsa jadi oranye!), atau <code>Crop &gt;50%</code> (kepala terpotong!).</div>
          </div>
          <div class="callout yellow" style="font-size:11.4px; padding:8px 10px;">
            <strong>Skenario S1 vs S2:</strong> Saat menguji ketahanan latar ramai (<code>S2: latih polos &rarr; uji ramai</code>), augmentasi cahaya &amp; zoom membantu model tidak bergantung pada satu kondisi ruang.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S27: SIMULATOR #5 (Safe vs Identity-Breaking Augmentation Workshop)
    slides.append(f"""
    <section class="slide" id="sim-aug-slide" data-title="5.2 Simulator #5 — Bengkel Augmentation Aman vs Berbahaya" data-notes="Alokasi waktu: 3.0 menit. Simulator #5: peserta menguji preset Aman vs Berbahaya serta mengatur slider Rotasi/Brightness dan melihat kunci otomatis Val/Test 0%.">
      <div class="kicker">TAHAP #5 &middot; SIMULATOR INTERAKTIF DATA AUGMENTATION</div>
      <h2>Simulator #5: <span class="hl-green">Augmentasi Aman</span> vs <span class="hl-red">Merusak Identitas</span></h2>

      <div class="sim-bar pdf-keep-ui" id="sim-aug-bar" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:5px 9px; gap:5px;">
        <div style="display:flex; gap:4px; align-items:center;">
          <button type="button" class="btn-ui play-btn" id="aug-play-btn" onclick="playAugSim()">&#9654; Play</button>
          <button type="button" class="btn-ui outline" onclick="stepAugSim()" style="color:#137333; border-color:#A8DAB5;">&#9197; +1 Preset</button>
          <button type="button" class="btn-ui outline" onclick="resetAugSim()" style="color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div style="display:flex; gap:4px; align-items:center;" id="aug-preset-bar">
          <button type="button" class="btn-ui" data-augp="safe" onclick="setAugState({{preset:'safe', split:'train', rot:10, bright:115, flipH:true, flipV:false, invert:false}})">1. Train Aman ✓</button>
          <button type="button" class="btn-ui outline" data-augp="danger" onclick="setAugState({{preset:'danger', split:'train', rot:45, bright:125, flipH:false, flipV:true, invert:true}})">2. Ekstrem Berbahaya ❌</button>
          <button type="button" class="btn-ui outline" data-augp="val" onclick="setAugState({{preset:'val', split:'val'}})">3. Mode Val/Test (Mati 0%)</button>
        </div>
        <div style="display:flex; gap:7px; align-items:center;">
          <div style="display:flex; align-items:center; gap:4px; background:#FFF; border:1px solid #DADCE0; border-radius:999px; padding:2px 7px;">
            <strong style="font-size:9.2px; color:#1A73E8;">Rotasi:</strong>
            <input id="aug-rot-sl" type="range" min="-45" max="45" step="5" value="10" oninput="onAugSlider()" style="width:46px; accent-color:#1A73E8;"/>
            <span id="aug-rot-val" style="font-family:var(--font-code); font-size:9.2px; font-weight:700; min-width:30px;">+10°</span>
          </div>
          <div style="display:flex; align-items:center; gap:4px; background:#FFF; border:1px solid #DADCE0; border-radius:999px; padding:2px 7px;">
            <strong style="font-size:9.2px; color:#B06000;">Cahaya:</strong>
            <input id="aug-br-sl" type="range" min="65" max="140" step="5" value="115" oninput="onAugSlider()" style="width:46px; accent-color:#FBBC04;"/>
            <span id="aug-br-val" style="font-family:var(--font-code); font-size:9.2px; font-weight:700; min-width:32px;">115%</span>
          </div>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:1.08fr 0.92fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="justify-content:space-between; padding:11px 14px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-family:var(--font-title); font-size:12.6px;">Perbandingan Foto Asli vs Hasil Augmentasi</strong>
            <span class="pill green" id="aug-safety-pill">AMAN: Identitas Utuh ✓</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; align-items:center; flex:1;">
            <div style="text-align:center;">
              <div style="font-family:var(--font-title); font-size:10.5px; color:#5F6368; margin-bottom:5px;">Asli dari Split</div>
              <div style="width:144px; height:186px; margin:0 auto; border-radius:10px; overflow:hidden; border:1.5px solid #DADCE0;">
                <img src="assets/P03B/thumb_elsa.jpg" alt="Elsa Asli" style="width:100%; height:100%; object-fit:cover;"/>
              </div>
            </div>
            <div style="text-align:center;">
              <div style="font-family:var(--font-title); font-size:10.5px; color:#137333; margin-bottom:5px;" id="aug-out-ttl">Masuk ke GPU (Train)</div>
              <div id="aug-out-box" style="width:144px; height:186px; margin:0 auto; border-radius:10px; overflow:hidden; border:2.2px solid #34A853; background:#F8F9FA;">
                <img id="aug-out-img" src="assets/P03B/thumb_elsa.jpg" alt="Elsa Augment" style="width:100%; height:100%; object-fit:cover; transition:all 0.25s ease;"/>
              </div>
            </div>
          </div>
          <div class="callout green" id="aug-verdict-box" style="font-size:11.4px; padding:8px 10px;">
            <strong>Aman &amp; Realistis:</strong> Mirip variasi tangan fotografer memegang kamera — identitas gaun biru &amp; pose tegak Elsa terjaga 100%!
          </div>
        </div>

        <div class="card surface" style="justify-content:space-between; padding:12px 14px; gap:8px;">
          <strong style="font-family:var(--font-title); font-size:12.8px;">Kontrol Kebijakan &amp; Kode Lapisan Keras</strong>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:7px;">
            <div class="mini-box" id="aug-gate-train" style="background:#E6F4EA; border-color:#A8DAB5; text-align:center; padding:8px;">
              <strong style="color:#137333; font-size:11px;">TRAIN SET</strong>
              <div style="font-family:var(--font-code); font-size:10px; margin-top:2px;" id="aug-train-st">AKTIF ✓</div>
            </div>
            <div class="mini-box" id="aug-gate-val" style="background:#F1F3F4; border-color:#DADCE0; text-align:center; padding:8px;">
              <strong style="color:#202124; font-size:11px;">VAL &amp; TEST</strong>
              <div style="font-family:var(--font-code); font-size:10px; margin-top:2px; color:#137333;">TERKUNCI 0% ✓</div>
            </div>
          </div>
          <div class="det-code" id="aug-keras-code" style="font-size:10.4px; padding:11px 13px;"></div>
          <div class="mini-box" style="background:#FFFFFF; font-size:11.2px; padding:9px 11px;">
            <strong style="color:#202124;">Batas Aman Figurin Frozen:</strong>
            <div style="margin-top:3px; color:#3C4043;">Flip Horizontal ✓ &middot; Rotasi <code>±10°</code> ✓ &middot; Brightness <code>±15%</code> ✓<br/>Hindari <code>Flip Vertikal</code> &amp; <code>Color Invert</code>!</div>
          </div>
          <div style="font-size:11px; color:#5F6368;" id="aug-tip-line">Tip: Coba tekan <strong>2. Ekstrem Berbahaya</strong> untuk melihat mengapa Flip Vertikal &amp; Invert warna merusak kelas Elsa!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S28: Real Augmentation Figure + 5-Stage End-to-End Summary
    slides.append(f"""
    <section class="slide" data-title="5.3 Bukti Visual Augmentasi & Rangkuman Pipeline" data-notes="Alokasi waktu: 2.0 menit. Tampilkan hasil foto nyata 05_augmentation_safe_vs_unsafe.png dan tegaskan kembali keutuhan 5 tahap pipeline data.">
      <div class="kicker">TAHAP #5 &middot; BUKTI NYATA &amp; INTEGRASI PIPELINE UTUH</div>
      <h2>Visual Nyata: <span class="hl-green">3 Variasi Aman</span> vs <span class="hl-red">2 Variasi Berbahaya</span></h2>
      <div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:12px; flex:1; min-height:0;">
        <div class="card" style="padding:9px; justify-content:center; align-items:center;">
          <img src="assets/P03B/05_augmentation_safe_vs_unsafe.png" alt="Augmentasi Aman vs Berbahaya Elsa" style="width:100%; height:100%; max-height:385px; object-fit:contain; border-radius:8px;"/>
        </div>
        <div class="card surface" style="justify-content:space-between; padding:12px 14px; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <strong style="font-family:var(--font-title); font-size:13px;">Checklist Pipeline Siap Training</strong>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.4px;">
            <strong>1. Collection:</strong> {n_tot} foto valid, 0 rusak, 0 duplikat.
          </div>
          <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11.4px;">
            <strong>2. Splitting:</strong> {gc['train']}/{gc['val']}/{gc['test']} ({sp['group_shared_sessions']} sesi bocor).
          </div>
          <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.4px;">
            <strong>3. Annotation:</strong> 5 kelas kanonik + <code>metadata.csv</code> terverifikasi.
          </div>
          <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:11.4px;">
            <strong>4. Processing:</strong> Letterbox <code>224×224</code> + skala Train-only.
          </div>
          <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.4px;">
            <strong>5. Augmentation:</strong> Aktif hanya di <code>train</code>; Val/Test steril!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # S29: QA #6
    slides.append(
        make_qa_slide(
            qa_id="qa6",
            qa_num=6,
            kicker="TAHAP #5 &middot; TANYA-JAWAB #6",
            title_html='Batas Aman <span class="hl-red">Augmentasi Gambar</span>',
            question_html="Di proyek klasifikasi daun mikroskopis, <code>RandomFlip('vertical')</code> aman dipakai. Mengapa pada dataset figurin <strong>Disney Frozen</strong>, membalik atas-bawah (Vertical Flip) justru berbahaya?",
            choices=[
                "A. Karena kamera HP tidak pernah memotret figur berdiri terbalik di langit-langit, sehingga pola kepala di bawah bersifat tidak realistis dan membingungkan bobot awal.",
                "B. Karena Python tidak bisa membalik baris matriks gambar.",
                "C. Karena Vertical Flip menghapus seluruh channel warna biru.",
            ],
            answer_html="<strong>Benar: A!</strong> Augmentasi harus meniru variasi dunia nyata yang mungkin muncul saat inferensi (miring sedikit, geser, pantulan kiri-kanan). Figurin selalu berdiri menghadap atas — membaliknya justru mengotori representasi fitur spasial.",
            vis_q_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="20" y="20" width="110" height="142" rx="10" fill="#E6F4EA" stroke="#34A853"/>
              <text x="75" y="45" text-anchor="middle" font-family="Poppins" font-size="10.5" font-weight="700" fill="#137333">Flip Horizontal</text>
              <text x="75" y="95" text-anchor="middle" font-family="Roboto Mono" font-size="11" fill="#202124">Kiri &lt;-&gt; Kanan</text>
              <rect x="150" y="20" width="110" height="142" rx="10" fill="#FCE8E6" stroke="#EA4335"/>
              <text x="205" y="45" text-anchor="middle" font-family="Poppins" font-size="10.5" font-weight="700" fill="#C5221F">Flip Vertikal</text>
              <text x="205" y="95" text-anchor="middle" font-family="Roboto Mono" font-size="11" fill="#202124">Kepala di Bawah</text>
            </svg>""",
            vis_a_html="""<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;">
              <rect x="20" y="20" width="110" height="142" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
              <text x="75" y="48" text-anchor="middle" font-family="Poppins" font-size="10.5" font-weight="700" fill="#137333">Horizontal ✓</text>
              <text x="75" y="96" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">Wajar di dunia nyata</text>
              <rect x="150" y="20" width="110" height="142" rx="10" fill="#FCE8E6" stroke="#EA4335" stroke-width="2"/>
              <text x="205" y="48" text-anchor="middle" font-family="Poppins" font-size="10.5" font-weight="700" fill="#C5221F">Vertikal ✕</text>
              <text x="205" y="96" text-anchor="middle" font-family="Roboto" font-size="10" fill="#202124">Bikin fitur terbalik</text>
            </svg>""",
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.5 menit. Beri jeda istirahat tepat setelah Q&A ini.",
            bar_color="blue",
            correct_choice="A",
            data_title="Tanya-Jawab #6 — Domain Realism dalam Augmentasi",
        )
    )

    # =========================================================================
    # S30: ISTIRAHAT 5 MENIT
    # =========================================================================
    slides.append(f"""
    <section class="slide bg-green" data-title="Istirahat 5 Menit Sebelum Hands-On" data-notes="Alokasi waktu: 5.0 menit. Istirahat 5 menit sebelum masuk praktikum notebook P03B_data_preparation_pipeline.ipynb.">
      <div class="divider-center">
        <div class="kicker">JEDA 5 MENIT &middot; PERSIAPAN PRAKTIKUM NOTEBOOK</div>
        <h1>Istirahat Sejenak ☕</h1>
        <p>Seluruh teori 5 tahap (<strong>Collection &rarr; Splitting &rarr; Annotation &rarr; Processing &rarr; Augmentation</strong>) sudah kita bedah. Regangkan badan 5 menit sebelum membangun pipeline nyata di Notebook!</p>
        <div style="background:rgba(255,255,255,0.16); border:1.5px solid rgba(255,255,255,0.35); border-radius:12px; padding:10px 20px; font-family:var(--font-code); font-size:13px; color:#FFF;">
          Target Praktikum (50 Menit): <strong>{SESSION.notebook_student_path.name}</strong> (6 Langkah &middot; 8 # TODO)
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S31–S37: HANDS-ON VISUAL-FIRST (1.5 + 6×8.0 = 49.5 menit)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="BAB 6 &middot; HANDS-ON NOTEBOOK PIPELINE DATA",
            title="Membangun Pipeline Data<br/>End-to-End pada Foto Frozen",
            description="Kita mempraktikkan langsung ke-5 tahap Data Preparation Pipeline pada dataset proyek nyata di Google Colab / VS Code secara bertahap dan visual.",
            chips=[
                ("1", "Collection Audit", "Cek corrupt & hash SHA-256"),
                ("2", "Group Split", "Pisah sesi bebas leakage"),
                ("3", "Annotation Check", "Audit kelas & metadata.csv"),
                ("4", "Letterbox & Stats", "Pad 224x224 & stats Train"),
                ("5", "Safe Augment", "Variasi aman Train saja"),
                ("6", "tf.data Ready", "Uji 1 batch siap model!"),
            ],
            footer_label=FOOTER,
            data_title="Cover Hands-On — 6 Langkah Notebook",
            notes="Alokasi waktu: 1.5 menit. Jelaskan peta 6 langkah notebook dan cara menjalankan Setup 3 tahap serta sel Alat Visualisasi Siap Pakai.",
            grid_3x2=True,
            env_strip=f"Notebook: <code>{SESSION.notebook_student_path.name}</code> &nbsp;|&nbsp; Dataset: <code>data/frozen_v1/</code> ({n_tot} foto) &nbsp;|&nbsp; Aturan: <strong>1 Sel = 1 Aksi Sederhana</strong>",
        )
    )

    ho_labels = [
        "1. Audit Koleksi",
        "2. Group Split",
        "3. Cek Anotasi",
        "4. Processing",
        "5. Augmentation",
        "6. tf.data Uji",
    ]

    ho_specs = [
        {
            "step_num": 1,
            "stage_badge": "TAHAP #1 · DATA COLLECTION",
            "title": "Audit Koleksi, File Rusak & Duplikat Hash",
            "color": "blue",
            "goal": "Memeriksa seluruh foto di <code>data/frozen_v1/</code> memakai <code>Image.verify()</code> dan hash <code>SHA-256</code> agar bebas file rusak dan duplikat.",
            "bullets": """
              <li><strong># TODO 1:</strong> Lengkapi penghitungan <code>sha256</code> untuk setiap file valid dalam <code>metadata.csv</code>.</li>
              <li><strong>Assert:</strong> Pastikan jumlah file rusak = <code>0</code> dan duplikat hash = <code>0</code> sebelum lanjut ke Split!</li>
            """,
            "code": """# TODO 1: Hitung SHA-256 setiap foto & cek duplikat
def hitung_sha256(path_file):
    h = hashlib.sha256()
    with open(path_file, "rb") as f:
        h.update(f.read())
    return h.hexdigest()""",
            "callout": "<strong>Mengapa pakai Hash?</strong> Dua file bisa bernama berbeda (<code>foto_a.jpg</code> vs <code>salinan.jpg</code>) tapi isi byte-nya 100% identik!",
            "theory_ref": "Slide 06–08",
            "img": "assets/P03B/ho_step1_collection.png",
            "cap": f"Grafik jumlah foto bersih per kelas ({n_tot} foto valid).",
            "check": "Terlihat grafik 5 kelas dan pesan <code>0 rusak, 0 duplikat</code>.",
        },
        {
            "step_num": 2,
            "stage_badge": "TAHAP #2 · DATA SPLITTING",
            "title": "Stratified Group Split per Sesi & split_log.csv",
            "color": "red",
            "goal": "Membagi data menjadi <code>train / val / test</code> berdasarkan grup <code>sesi_foto</code> (bukan acak per file!) lalu menyimpan <code>split_log.csv</code>.",
            "bullets": """
              <li><strong># TODO 2A:</strong> Gunakan pemetaan sesi terkelompok agar satu <code>sesi_foto</code> masuk utuh ke 1 split.</li>
              <li><strong># TODO 2B:</strong> Verifikasi irisan himpunan sesi &amp; hash antara Train, Val, Test bernilai <code>0</code>!</li>
            """,
            "code": """# TODO 2B: Pastikan 0 irisan sesi antara train, val, dan test
irisan_tr_te = set(df_split[df_split.split=='train']['sesi_foto']) & \\
               set(df_split[df_split.split=='test']['sesi_foto'])
assert len(irisan_tr_te) == 0, "Bocoran sesi terdeteksi!" """,
            "callout": "<strong>Bukti Anti-Leakage:</strong> Bandingkan output grafik <code>Group Split (0 bocor)</code> vs <code>Naive Random (7/7 sesi bocor)</code>!",
            "theory_ref": "Slide 11–13",
            "img": "assets/P03B/ho_step2_group_split.png",
            "cap": f"Distribusi Train ({gc['train']}) / Val ({gc['val']}) / Test ({gc['test']}) dengan 0 irisan sesi.",
            "check": "Semua `assert len(irisan) == 0` lolos dan <code>split_log.csv</code> tersimpan di <code>results/</code>.",
        },
        {
            "step_num": 3,
            "stage_badge": "TAHAP #3 · DATA ANNOTATION",
            "title": "Validasi Konsistensi Label & metadata.csv",
            "color": "green",
            "goal": "Menguji apakah seluruh label kelas cocok dengan daftar kanonik <code>CLASS_NAMES</code> dan memetakan matriks <code>kelas &times; kondisi</code>.",
            "bullets": """
              <li><strong># TODO 3:</strong> Normalisasi teks kelas (<code>.str.strip().str.lower()</code>) &amp; cek tidak ada kelas asing.</li>
              <li><strong>Visualisasi:</strong> Cetak heatmap tabel 5 karakter &times; kondisi <code>polos/ramai</code> + demo Bounding Box konsep.</li>
            """,
            "code": """# TODO 3: Pastikan seluruh label masuk ke CLASS_NAMES kanonik
label_bersih = df_split["kelas"].astype(str).str.strip().str.lower()
assert set(label_bersih.unique()) == set(CLASS_NAMES)""",
            "callout": "<strong>Pencegahan Bug Senyap:</strong> Cukup 1 typo seperti <code>'Elza'</code> bisa membuat Keras salah menghitung jumlah output kelas!",
            "theory_ref": "Slide 16–18",
            "img": "assets/P03B/ho_step3_annotation.png",
            "cap": "Heatmap audit 5 kelas x 2 kondisi dari metadata.csv.",
            "check": "Heatmap 5&times;2 tampil rapi dan validasi label kanonik lolos 100%.",
        },
        {
            "step_num": 4,
            "stage_badge": "TAHAP #4 · DATA PROCESSING",
            "title": "EXIF, Letterbox 224x224 & Statistik Train-Only",
            "color": "yellow",
            "goal": "Mengubah foto menjadi array seragam <code>(224, 224, 3)</code> lewat Letterbox Padding dan menghitung <code>mean/std</code> khusus dari data <code>train</code>.",
            "bullets": """
              <li><strong># TODO 4A:</strong> Terapkan <code>ImageOps.pad(img, (IMG_SIZE, IMG_SIZE))</code> agar rasio tubuh figur tetap utuh.</li>
              <li><strong># TODO 4B:</strong> Hitung <code>mean</code> dan <code>std</code> HANYA dari subset <code>split == 'train'</code> (bukan all-data!).</li>
            """,
            "code": """# TODO 4B: Hitung rata-rata warna HANYA dari baris train!
df_train_only = df_split[df_split["split"] == "train"]
train_mean = hitung_mean_rgb(df_train_only["file"])""",
            "callout": "<strong>Terlihat Bedanya:</strong> Bandingkan bar hijau (<code>Train Only</code>) vs bar merah (<code>All Bocor</code>) yang mengintip data Test!",
            "theory_ref": "Slide 21–23",
            "img": "assets/P03B/ho_step4_processing.png",
            "cap": "Foto Letterbox 224x224 + perbandingan Mean RGB Train-Only vs Bocor.",
            "check": "Shape array tepat <code>(224, 224, 3)</code> dan skala MobileNetV2 berada pada rentang <code>[-1.0, +1.0]</code>.",
        },
        {
            "step_num": 5,
            "stage_badge": "TAHAP #5 · DATA AUGMENTATION",
            "title": "Membangun Blok Augmentasi Aman (Train Only)",
            "color": "blue",
            "goal": "Menyusun <code>keras.Sequential</code> berisi <code>RandomFlip('horizontal')</code>, <code>RandomRotation(0.05)</code>, &amp; <code>RandomZoom(0.1)</code> yang aktif hanya saat training.",
            "bullets": """
              <li><strong># TODO 5:</strong> Pasang 3 layer augmentasi aman dan uji saat <code>training=True</code> (berubah) vs <code>training=False</code> (tetap identik!).</li>
              <li><strong>Assert Anti-Bocor:</strong> Uji selisih piksel Val saat <code>training=False</code> harus tepat <code>0.0</code>!</li>
            """,
            "code": """# TODO 5: Verifikasi Val/Test tetap identik saat training=False
out_val = augment_aman(batch_x, training=False)
assert np.allclose(batch_x.numpy(), out_val.numpy())""",
            "callout": "<strong>Kunci Keamanan Keras:</strong> Memanggil layer augmentasi dengan <code>training=False</code> menjamin Val &amp; Test selalu steril 0%!",
            "theory_ref": "Slide 26–28",
            "img": "assets/P03B/ho_step5_augmentation.png",
            "cap": "Foto Train asli vs Flip Horizontal & variasi kecerahan wajar.",
            "check": "Tampil strip perbandingan aman dan <code>assert np.allclose(...)</code> untuk mode <code>Val/Test</code> lolos.",
        },
        {
            "step_num": 6,
            "stage_badge": "INTEGRASI END-TO-END · tf.data",
            "title": "Merakit Pipeline tf.data Siap Masuk Model (.fit)",
            "color": "green",
            "goal": "Menggabungkan seluruh tahap menjadi <code>tf.data.Dataset</code> lengkap dengan <code>.cache().prefetch()</code> dan memverifikasi satu batch siap pakai untuk P04.",
            "bullets": """
              <li><strong># TODO 6:</strong> Bangun <code>train_ds</code> (shuffle + augment) &amp; <code>val_ds / test_ds</code> (tanpa shuffle/augment), lalu inspeksi bentuk batch.</li>
              <li><strong>Ekspor Laporan:</strong> Simpan <code>results/p03b_pipeline_summary.csv</code> &amp; grafik akhir.</li>
            """,
            "code": """# TODO 6: Ambil 1 batch train_ds dan pastikan shape & skalanya siap fit()
x_batch, y_batch = next(iter(train_ds))
assert x_batch.shape[1:] == (224, 224, 3)""",
            "callout": "<strong>Jembatan ke P04:</strong> Seluruh data Frozen kini bersih, bebas kebocoran, dan siap disambungkan langsung ke MobileNetV2 di P04!",
            "theory_ref": "Slide 23 & 28",
            "img": "assets/P03B/ho_step6_pipeline_e2e.png",
            "cap": "1 batch siap training (shape=(B, 224, 224, 3), rentang [-1, +1]).",
            "check": "Notebook solusi dieksekusi dari atas ke bawah dengan 0 error &amp; seluruh <code>assert</code> lolos!",
        },
    ]

    for sp_ho in ho_specs:
        slides.append(
            make_handson_step_slide(
                step_num=sp_ho["step_num"],
                step_labels=ho_labels,
                stage_badge=sp_ho["stage_badge"],
                title=sp_ho["title"],
                kicker=f"HANDS-ON LANGKAH {sp_ho['step_num']}/6 &middot; NOTEBOOK PRAKTIK",
                notebook_name=SESSION.notebook_student_path.name,
                goal_html=sp_ho["goal"],
                bullets_html=sp_ho["bullets"],
                code_snippet=sp_ho["code"],
                callout_html=sp_ho["callout"],
                color=sp_ho["color"],
                footer_label=FOOTER,
                notes=f"Alokasi waktu: 8.0 menit. Pandu peserta mengisi # TODO langkah {sp_ho['step_num']} dan cocokkan hasil plot visual di bawah kode.",
                theory_ref=sp_ho["theory_ref"],
                output_img=sp_ho["img"],
                output_caption=sp_ho["cap"],
                checklist_html=sp_ho["check"],
            )
        )

    # =========================================================================
    # S38: MINI-CHALLENGE (5.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Mini-Challenge — Detektif Celah Pipeline Data" data-notes="Alokasi waktu: 5.0 menit. Minta peserta menjadi detektif dan menemukan kesalahan di 4 cuplikan skrip pipeline sebelum masuk Evaluasi Kuis.">
      <div class="kicker">MINI-CHALLENGE (5 MENIT) &middot; DETEKTIF PIPELINE DATA</div>
      <h2>Temukan <span class="hl-red">4 Cacat Berbahaya</span> dalam Skrip Pipeline di Bawah Ini!</h2>
      <div class="det-grid">
        <div class="det-card" style="border-top:4px solid #EA4335;">
          <div style="display:flex; justify-content:space-between;"><strong style="color:#C5221F;">Kasus #1 &middot; Tahap Splitting</strong><span class="pill red" style="font-size:9px;">Cek Kebocoran</span></div>
          <div class="det-code">X_tr, X_te = train_test_split(semua_foto,<br/>&nbsp;&nbsp;test_size=0.2, shuffle=True)</div>
          <div class="callout yellow" style="font-size:11px; padding:6px 9px;"><strong>Cacat:</strong> Membagi acak tanpa grup <code>sesi_foto</code> &rarr; foto <em>burst</em> satu sesi pecah ke Train &amp; Test!</div>
        </div>
        <div class="det-card" style="border-top:4px solid #FBBC04;">
          <div style="display:flex; justify-content:space-between;"><strong style="color:#B06000;">Kasus #2 &middot; Tahap Processing</strong><span class="pill yellow" style="font-size:9px;">Cek Statistik</span></div>
          <div class="det-code">mean = np.mean(seluruh_143_foto)<br/>X_tr = (X_tr - mean) / std</div>
          <div class="callout yellow" style="font-size:11px; padding:6px 9px;"><strong>Cacat:</strong> <code>mean</code> dihitung sebelum Split &rarr; distribusi warna Test Set bocor ke normalisasi Train!</div>
        </div>
        <div class="det-card" style="border-top:4px solid #34A853;">
          <div style="display:flex; justify-content:space-between;"><strong style="color:#137333;">Kasus #3 &middot; Tahap Annotation</strong><span class="pill green" style="font-size:9px;">Cek Label</span></div>
          <div class="det-code">folders = ["anna", "Elsa", "elsa", "olaf", "sven"]<br/>ds = image_dataset_from_directory("train/")</div>
          <div class="callout yellow" style="font-size:11px; padding:6px 9px;"><strong>Cacat:</strong> Inkonsistensi huruf besar <code>"Elsa"</code> vs <code>"elsa"</code> membuat Keras mengira jumlah kelas berubah!</div>
        </div>
        <div class="det-card" style="border-top:4px solid #4285F4;">
          <div style="display:flex; justify-content:space-between;"><strong style="color:#1A73E8;">Kasus #4 &middot; Tahap Augmentation</strong><span class="pill blue" style="font-size:9px;">Cek Evaluasi</span></div>
          <div class="det-code">val_ds = val_ds.map(lambda x, y:<br/>&nbsp;&nbsp;(augment_layer(x, training=True), y))</div>
          <div class="callout yellow" style="font-size:11px; padding:6px 9px;"><strong>Cacat:</strong> <code>training=True</code> dipasang di Validation Set &rarr; soal Try Out ikut berubah-ubah acak!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{FOOTER}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S39: COVER EVALUASI (0.5m) + S40–S44: KUIS 5 SOAL (5.0m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="EVALUASI AKHIR &middot; 5 SOAL KILAT PIPELINE DATA",
            title="Uji Pemahaman:<br/>5 Tahap Data Pipeline",
            description="Jawab 5 pertanyaan singkat (1 soal untuk setiap tahap: Collection, Splitting, Annotation, Processing, Augmentation).",
            chips=[
                ("1", "Collection", "Hash & Keragaman Sesi"),
                ("2", "Splitting", "Group Split Anti-Leakage"),
                ("3", "Annotation & 4–5", "Kanonik, Letterbox & Augment"),
            ],
            footer_label=FOOTER,
            data_title="Cover Evaluasi Kuis P03B",
            notes="Alokasi waktu: 0.5 menit. Pengantar Kuis 5 Soal.",
        )
    )

    quiz_specs = [
        {
            "num": 1,
            "kicker": "KUIS 1/5 &middot; TAHAP DATA COLLECTION",
            "data_title": "Kuis 1/5 — Data Collection",
            "title_html": 'Cek Duplikat <span class="hl-blue">SHA-256 Hash</span>',
            "question_html": "Di folder dataset mentah terdapat dua foto identik <code>IMG_101.jpg</code> dan <code>elsa_cadangan.jpg</code> dengan nama berbeda. Alat tercepat di Data Collection untuk mendeteksinya adalah...",
            "choices": [
                "A. Membandingkan panjang nama filenya.",
                "B. Menghitung sidik jari hash file (SHA-256) — byte identik menghasilkan hash persis sama.",
                "C. Langsung meng-augmentation keduanya dengan Flip Horizontal.",
            ],
            "correct": "B",
            "answer": "<strong>Jawaban: B.</strong> Hash <code>SHA-256</code> mengecek isi byte file sehingga duplikat tetap tertangkap walaupun nama filenya diubah.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E8F0FE" stroke="#4285F4"/><text x="140" y="75" text-anchor="middle" font-family="Roboto Mono" font-size="10.5" fill="#202124">IMG_101.jpg == elsa_cadangan.jpg?</text><text x="140" y="112" text-anchor="middle" font-family="Poppins" font-size="12" font-weight="700" fill="#1A73E8">Alat Deteksi = ?</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853"/><text x="140" y="72" text-anchor="middle" font-family="Poppins" font-size="12" font-weight="700" fill="#137333">SHA-256 Identik ✓</text><text x="140" y="106" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#202124">e80116a6... == e80116a6...</text></svg>""",
            "color": "blue",
        },
        {
            "num": 2,
            "kicker": "KUIS 2/5 &middot; TAHAP DATA SPLITTING",
            "data_title": "Kuis 2/5 — Data Splitting",
            "title_html": 'Mengunci Sesi dengan <span class="hl-red">Group Split</span>',
            "question_html": "Mengapa pada foto beruntun dari 7 sesi pemotretan Frozen kita wajib mengelompokkan berdasarkan <code>sesi_foto</code> saat membagi Train, Val, dan Test?",
            "choices": [
                "A. Agar Train, Val, dan Test tidak berbagi foto yang sangat mirip dari sesi & latar yang sama.",
                "B. Supaya ukuran file JPG otomatis menyusut menjadi 224x224.",
                "C. Supaya semua foto ramai masuk ke Train dan 0 foto ramai di Test.",
            ],
            "correct": "A",
            "answer": "<strong>Jawaban: A.</strong> Memisahkan per <code>sesi_foto</code> (Group Split) mencegah model curang menghafal latar atau pencahayaan dari sesi yang sama antara soal latihan dan ujian.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#FCE8E6" stroke="#EA4335"/><text x="140" y="78" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#C5221F">Sesi_01_polos (21 foto)</text><text x="140" y="112" text-anchor="middle" font-family="Roboto" font-size="10.5" fill="#202124">Boleh dipecah Train &amp; Test?</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853"/><text x="140" y="75" text-anchor="middle" font-family="Poppins" font-size="12" font-weight="700" fill="#137333">1 Sesi = 1 Split Penuh ✓</text><text x="140" y="108" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#202124">shared_sessions == 0</text></svg>""",
            "color": "red",
        },
        {
            "num": 3,
            "kicker": "KUIS 3/5 &middot; TAHAP DATA ANNOTATION",
            "data_title": "Kuis 3/5 — Data Annotation",
            "title_html": 'Memilih Format <span class="hl-green">Anotasi Tepat</span>',
            "question_html": "Proyek utama kita hanya ingin menebak <strong>siapa satu karakter yang ada di foto</strong> (Anna/Elsa/Kristoff/Olaf/Sven), bukan mencari koordinat kotak. Jenis anotasi yang paling efisien adalah...",
            "choices": [
                "A. Segmentation Mask poligon piksel per piksel.",
                "B. Image Classification: 1 label kelas per foto (folder-per-class + metadata.csv).",
                "C. 3D Point-Cloud LiDAR.",
            ],
            "correct": "B",
            "answer": "<strong>Jawaban: B.</strong> Proyek kita adalah klasifikasi multi-kelas tunggal per gambar; folder per kelas + tabel <code>metadata.csv</code> sudah tepat tanpa biaya anotasi kotak/mask.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853"/><text x="140" y="76" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">Tugas: Tebak 1 Karakter</text><text x="140" y="108" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#202124">Perlu BBox / Mask / Kelas?</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/><text x="140" y="75" text-anchor="middle" font-family="Poppins" font-size="12" font-weight="700" fill="#137333">1 Label Kelas / Foto ✓</text><text x="140" y="108" text-anchor="middle" font-family="Roboto Mono" font-size="9.5" fill="#202124">split/train/elsa/ + metadata.csv</text></svg>""",
            "color": "green",
        },
        {
            "num": 4,
            "kicker": "KUIS 4/5 &middot; TAHAP DATA PROCESSING",
            "data_title": "Kuis 4/5 — Data Processing",
            "title_html": 'Menjaga Proporsi lewat <span class="hl-yellow">Letterbox</span>',
            "question_html": "Foto kamera HP berukuran <code>576&times;768</code> (portrait 3:4). Jika kita paksa resize langsung ke <code>224&times;224</code> tanpa menjaga rasio aspek (<em>Stretch</em>), apa yang terjadi vs memakai <strong>Letterbox Padding</strong>?",
            "choices": [
                "A. Stretch membuat figur tampak melebar/gepeng; Letterbox Padding mempertahankan proporsi asli figur.",
                "B. Letterbox Padding membuang 50% warna biru dari gambar.",
                "C. Keduanya selalu menghasilkan matriks piksel yang identik.",
            ],
            "correct": "A",
            "answer": "<strong>Jawaban: A.</strong> <code>ImageOps.pad</code> (Letterbox) menjaga rasio panjang-lebar asli figurin agar bentuk tubuh &amp; kepala karakter tidak terdistorsi.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#FEF7E0" stroke="#FBBC04"/><text x="140" y="76" text-anchor="middle" font-family="Roboto Mono" font-size="10.5" fill="#202124">576x768 (3:4) -&gt; 224x224 (1:1)</text><text x="140" y="110" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#B06000">Stretch vs Letterbox?</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/><text x="140" y="75" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">Letterbox: Proporsi Utuh ✓</text><text x="140" y="108" text-anchor="middle" font-family="Roboto Mono" font-size="9.8" fill="#202124">ImageOps.pad(im, (224, 224))</text></svg>""",
            "color": "yellow",
        },
        {
            "num": 5,
            "kicker": "KUIS 5/5 &middot; TAHAP DATA AUGMENTATION",
            "data_title": "Kuis 5/5 — Data Augmentation",
            "title_html": 'Kapan <span class="hl-blue">Augmentation</span> Boleh Menyala?',
            "question_html": "Saat melatih model klasifikasi Frozen, Data Augmentation (Flip Horizontal, Rotasi ringan, Brightness) hanya boleh menyala pada ...",
            "choices": [
                "A. Train Set, Validation Set, dan Test Set sekaligus.",
                "B. Test Set saja supaya skor ujian akhir naik.",
                "C. Train Set saja; Validation dan Test Set harus 0% (bersih asli).",
            ],
            "correct": "C",
            "answer": "<strong>Jawaban: C.</strong> Validation dan Test Set wajib mencerminkan foto asli kamera tanpa manipulasi sintetis agar evaluasi performa jujur &amp; dapat dipercaya.",
            "vis_q": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E8F0FE" stroke="#4285F4"/><text x="140" y="76" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#1A73E8">Di mana Augmentation Menyala?</text><text x="140" y="108" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#202124">Train | Val | Test</text></svg>""",
            "vis_a": """<svg viewBox="0 0 280 185" style="width:100%; max-width:300px;"><rect x="18" y="30" width="244" height="125" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/><text x="140" y="74" text-anchor="middle" font-family="Poppins" font-size="11.5" font-weight="700" fill="#137333">TRAIN ONLY (training=True) ✓</text><text x="140" y="108" text-anchor="middle" font-family="Roboto Mono" font-size="10" fill="#202124">Val = 0% | Test = 0%</text></svg>""",
            "color": "blue",
        },
    ]
    for q in quiz_specs:
        slides.append(
            make_qa_slide(
                qa_id=f"quiz-p03b-{q['num']}",
                qa_num=q["num"],
                kicker=q["kicker"],
                title_html=q["title_html"],
                question_html=q["question_html"],
                choices=q["choices"],
                answer_html=q["answer"],
                vis_q_html=q["vis_q"],
                vis_a_html=q["vis_a"],
                footer_label=FOOTER,
                notes=f"Alokasi waktu: 1.0 menit. Kuis {q['num']}/5: ajak peserta memilih opsi A/B/C sebelum buka jawaban.",
                bar_color=q["color"],
                correct_choice=q["correct"],
                data_title=q["data_title"],
                quiz_progress_idx=q["num"],
                quiz_total=5,
            )
        )

    # =========================================================================
    # S45: KAMUS ISTILAH (2.0m)
    # =========================================================================
    slides.append(
        make_glossary_slide(
            kicker="KAMUS ISTILAH SANTAI &middot; P03B DATA PIPELINE",
            title_html='Kamus <span class="hl-blue">15 Istilah Inti</span> Data Preparation',
            footer_label=FOOTER,
            notes="Alokasi waktu: 2.0 menit. Tunjukkan peserta dapat mencari istilah dan melompat ke nomor slide aslinya.",
            root_id="dict-p03b",
            groups=[
                {
                    "ch": "b1",
                    "color": "b1",
                    "col": "left",
                    "label": "1. Collection & 2. Splitting",
                    "heading": "Tahap 1–2: Collection &amp; Splitting",
                    "grow": True,
                    "items": [
                        ("Data Collection", "Mengumpulkan &amp; mengaudit foto agar beragam sesi, bebas rusak, dan bebas duplikat.", 6, "collection data audit"),
                        ("SHA-256 Hash", "Sidik jari digital unik tiap file; mendeteksi foto kembar meski beda nama.", 6, "sha256 hash duplikat"),
                        ("EXIF Orientation", "Metadata arah kamera HP yang menandai foto harus diputar tegak.", 6, "exif rotasi hp"),
                        ("Burst Photo", "Foto beruntun dalam selang detik; wajib dikelompokkan dalam 1 sesi agar tak bocor.", 7, "burst sesi foto"),
                        ("Train / Val / Test", "3 wilayah terpisah: Latihan bobot, Try Out hyperparameter, dan Ujian akhir 1&times;.", 11, "train val test split"),
                        ("Stratified Split", "Membagi data dengan menjaga proporsi kelas tetap seimbang di tiap split.", 12, "stratified seimbang"),
                        ("Group Split", "Mengunci foto satu sesi pemotretan utuh ke satu split saja.", 12, "group split sesi"),
                        ("Data Leakage", "Kebocoran informasi soal ujian (Test/Val) ke proses belajar Train.", 11, "data leakage bocor"),
                    ],
                },
                {
                    "ch": "b2",
                    "color": "b2",
                    "col": "right",
                    "label": "3. Annotation & 4–5. Processing/Aug",
                    "heading": "Tahap 3–5: Annotation, Processing &amp; Augmentation",
                    "grow": True,
                    "items": [
                        ("Data Annotation", "Proses memberi kunci jawaban/label konsisten pada setiap data.", 16, "annotation label"),
                        ("Bounding Box", "Kotak <code>[x, y, w, h]</code> penanda letak objek pada tugas Object Detection.", 16, "bounding box bbox detection"),
                        ("Segmentation Mask", "Label piksel-per-piksel yang menandai kontur bentuk objek secara presisi.", 16, "segmentation mask"),
                        ("Letterbox Padding", "Resize menjaga rasio asli gambar dengan menambah bingkai tepi netral.", 21, "letterbox padding resize"),
                        ("Normalization", "Menyelaraskan rentang angka piksel (mis. <code>[-1, +1]</code> pada MobileNetV2).", 21, "normalisasi skala tensor"),
                        ("tf.data &amp; Prefetch", "Pipa streaming batch GPU agar CPU menyiapkan batch berikutnya sambil melatih.", 23, "tf.data cache prefetch"),
                        ("Data Augmentation", "Variasi sintetis (Flip H, Rotasi ringan, Cahaya) khusus pada Train Set.", 26, "augmentation flip rotasi"),
                    ],
                },
            ],
        )
    )

    # =========================================================================
    # S46: 3 POIN UTAMA (2.0m) + S47: CLOSING (1.0m) + S48–S49: REFERENSI (0m)
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P03B",
            title_html='3 Poin Utama <span class="hl-blue">Data Preparation Pipeline</span>',
            kicker="RANGKUMAN SESI &middot; KANDIDAT P03B",
            pillars=[
                {
                    "bar": "blue",
                    "badge": "URUTAN BAKU 5 TAHAP",
                    "title": "Alur Anti-Leakage",
                    "bullets": [
                        "<strong>Collection &rarr; Splitting &rarr; Annotation &rarr; Processing &rarr; Augmentation</strong>.",
                        "Membagi Train/Val/Test di <strong>Tahap #2</strong> sebelum olah skala &amp; augmentasi menjaga ujian Test 100% jujur.",
                    ],
                    "strip_html": "<span>Collect</span><span>&rarr;</span><span>Split</span><span>&rarr;</span><span>Label</span><span>&rarr;</span><span>Proc</span><span>&rarr;</span><strong>Aug</strong>",
                    "foot_cls": "blue",
                    "foot_html": f"Terbukti di Frozen: {sp['group_shared_sessions']} sesi bocor!",
                },
                {
                    "bar": "yellow",
                    "badge": "KONSISTENSI DATA",
                    "title": "Label &amp; Bentuk Rapi",
                    "bullets": [
                        "Anotasi kanonik (<code>CLASS_NAMES</code> huruf kecil + <code>metadata.csv</code>) mencegah kelas ganda/typo.",
                        "<strong>Letterbox Padding 224&times;224</strong> menjaga proporsi figurin &amp; statistik normalisasi dihitung dari <strong>Train saja</strong>.",
                    ],
                    "strip_html": "<span>EXIF</span><span>&rarr;</span><span>Pad 224</span><span>&rarr;</span><strong>Train Stats Only</strong>",
                    "foot_cls": "yellow",
                    "foot_html": "Output: split_log.csv &amp; tensor [-1, +1]",
                },
                {
                    "bar": "green",
                    "badge": "SIAP TRAINING",
                    "title": "Augmentasi Aman",
                    "bullets": [
                        "Gunakan variasi wajar (<em>Flip H, Rotasi ±10°, Brightness ±15%</em>) hanya saat <code>training=True</code>.",
                        "Validation &amp; Test wajib <strong>steril 0%</strong> agar akurasi polos vs ramai terukur objektif.",
                    ],
                    "strip_html": "<span>Train: Aktif ✓</span><span>&nbsp;|&nbsp;</span><strong style='color:#137333;'>Val/Test: 0% ✓</strong>",
                    "foot_cls": "green",
                    "foot_html": "Siap masuk training CNN / MobileNetV2!",
                },
            ],
            banner_left_html='<strong style="color:#137333;">&#10003; P03B Selesai!</strong> &nbsp;&middot;&nbsp; Kamus Istilah: <strong style="color:#1A73E8;">Slide 45</strong> &nbsp;&middot;&nbsp; Referensi: <strong style="color:#B06000;">Slide 48–49</strong>',
            banner_quote="&ldquo;Model deep learning yang hebat selalu dibangun di atas pipeline data yang bersih, adil, dan bebas bocor.&rdquo;",
            footer_label=FOOTER,
            notes="Alokasi waktu: 2.0 menit. Rangkum 3 poin utama sebelum Closing.",
        )
    )

    slides.append(
        make_closing_slide(
            session_id="P03B",
            status_badge="&#10003; Pipeline Data 5 Tahap Tuntas",
            headline_html='<span style="color:#1A73E8;">Data Bersih &amp; Bebas Leakage</span> adalah kunci utama sebelum <span style="color:#137333;">melatih arsitektur CNN terbaik</span>!',
            subtext_html='Terima kasih sudah mengikuti sesi <strong style="color:#202124;">P03B — Data Preparation Pipeline</strong>. Data proyek Frozen kini siap masuk tahap pemodelan berikutnya!',
            footer_label=FOOTER,
            notes="Alokasi waktu: 1.0 menit. Tutup sesi P03B dan arahkan peserta meninjau materi referensi bila ingin mendalami.",
        )
    )

    # S48–S49: 2 SLIDE REFERENSI MATERI (0.0m, strictly PLAN.md links + [CEK LINK] if unverified)
    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 1 (COLLECTION, SPLITTING &amp; LEAKAGE)",
            title_html='Referensi Resmi: <span class="hl-blue">Data Splits, Anti-Leakage &amp; Pengolahan Citra</span>',
            cards=[
                {
                    "num": 1,
                    "title": "Google Machine Learning Crash Course — Datasets & Splits [CEK LINK]",
                    "url": "https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets",
                    "tag": "Panduan Inti",
                    "desc": "Penjelasan ramah pemula mengenai peran Training, Validation, dan Test Set serta pencegahan kebocoran.",
                    "ctx": "Bab 2 · Splitting (S11–S14)",
                    "accent": "acc-blue",
                    "featured": True,
                },
                {
                    "num": 2,
                    "title": "Scikit-learn — StratifiedGroupKFold Documentation [CEK LINK]",
                    "url": "https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html",
                    "tag": "Dokumentasi",
                    "tag_cls": "code",
                    "desc": "Referensi resmi metode pembagian data yang menjaga proporsi kelas sekaligus mengunci grup sesi foto.",
                    "ctx": "Bab 2 · Group Split (S12–S13)",
                    "accent": "acc-red",
                },
                {
                    "num": 3,
                    "title": "Kapoor & Narayanan (Patterns, 2023) — Leakage in ML Science [CEK LINK]",
                    "url": "https://www.sciencedirect.com/science/article/pii/S2666389923001599",
                    "tag": "Artikel",
                    "tag_cls": "doc",
                    "desc": "Pembahasan ilmiah tentang berbagai jebakan Data Leakage (pre-split normalization & duplikat) yang merusak riset.",
                    "ctx": "Bab 2 & 4 (S11, S24)",
                    "accent": "acc-yellow",
                    "num_cls": "dark",
                },
                {
                    "num": 4,
                    "title": "Pillow Documentation — ImageOps.pad & exif_transpose [CEK LINK]",
                    "url": "https://pillow.readthedocs.io/en/stable/reference/ImageOps.html",
                    "tag": "Dokumentasi",
                    "tag_cls": "code",
                    "desc": "Rujukan teknis koreksi orientasi kamera HP dan resize proporsional (Letterbox Padding) tanpa merusak aspek rasio.",
                    "ctx": "Bab 4 · Processing (S21–S22)",
                    "accent": "acc-green",
                },
                {
                    "num": 5,
                    "title": "OpenCV Python Tutorials — Image Processing Basics [CEK LINK]",
                    "url": "https://docs.opencv.org/4.x/d2/d96/tutorial_py_table_of_contents_imgproc.html",
                    "tag": "Tutorial",
                    "desc": "Panduan konsep ruang warna RGB/BGR, histogram kecerahan, dan transformasi geometris pada gambar.",
                    "ctx": "Bab 1 & 4 (S06, S21)",
                    "accent": "acc-blue",
                },
                {
                    "num": 6,
                    "title": "Roboflow Blog — How to Train MobileNetV2 on Custom Dataset",
                    "url": "https://roboflow.com/blog/how-to-train-mobilenetv2-on-a-custom-dataset",
                    "tag": "Praktik CV",
                    "desc": "Contoh alur anotasi, pembagian dataset kustom, hingga persiapan training klasifikasi gambar nyata.",
                    "ctx": "Bab 3 & Hands-On (S16–S37)",
                    "accent": "acc-green",
                },
            ],
            route_title="Rute Belajar Mandiri (Tahap 1–4):",
            route_steps=[
                ("#1A73E8", "1. Konsep Split:", "Baca panduan Google ML Crash Course agar paham fungsi Validation vs Test Set."),
                ("#C5221F", "2. Anti-Leakage:", "Pelajari daftar cek kebocoran data pada artikel Kapoor & Narayanan."),
                ("#137333", "3. Implementasi:", "Coba fungsi ImageOps.pad & exif_transpose di notebook Colab Frozen."),
            ],
            footer_label=FOOTER,
            notes="Alokasi waktu: 0.0 menit. Referensi tambahan untuk belajar mandiri (Collection, Splitting, Annotation, Processing).",
            data_title="Referensi Materi — Bagian 1",
        )
    )

    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 2 (TF.DATA, PREPROCESSING &amp; AUGMENTATION)",
            title_html='Referensi Resmi: <span class="hl-green">Pipeline tf.data</span> &amp; <span class="hl-blue">Data Augmentation</span>',
            cards=[
                {
                    "num": 1,
                    "title": "TensorFlow Tutorials — Data Augmentation [CEK LINK]",
                    "url": "https://www.tensorflow.org/tutorials/images/data_augmentation",
                    "tag": "Tutorial Resmi",
                    "desc": "Panduan resmi Keras preprocessing layers (RandomFlip, RandomRotation, RandomZoom) dan aturan Train-Only.",
                    "ctx": "Bab 5 · Augmentasi (S26–S28)",
                    "accent": "acc-blue",
                    "featured": True,
                },
                {
                    "num": 2,
                    "title": "TensorFlow Tutorials — Load and Preprocess Images [CEK LINK]",
                    "url": "https://www.tensorflow.org/tutorials/load_data/images",
                    "tag": "Tutorial Resmi",
                    "desc": "Penggunaan image_dataset_from_directory, batching, cache(), dan prefetch(AUTOTUNE) agar loading cepat.",
                    "ctx": "Bab 4 · tf.data (S23, S37)",
                    "accent": "acc-green",
                },
                {
                    "num": 3,
                    "title": "Keras Guides — Working with Preprocessing Layers [CEK LINK]",
                    "url": "https://keras.io/guides/preprocessing_layers/",
                    "tag": "Panduan Keras",
                    "tag_cls": "code",
                    "desc": "Cara menyematkan Rescaling & Augmentation langsung ke model Keras dengan aman pada mode inferensi.",
                    "ctx": "Bab 4–5 (S21, S27)",
                    "accent": "acc-yellow",
                    "num_cls": "dark",
                },
                {
                    "num": 4,
                    "title": "TensorFlow — Transfer Learning & Fine-tuning (Bahasa Indonesia)",
                    "url": "https://www.tensorflow.org/tutorials/images/transfer_learning?hl=id",
                    "tag": "Jembatan Lanjut",
                    "desc": "Bagaimana dataset hasil pipeline kita dipakai melatih MobileNetV2 pada sesi berikutnya.",
                    "ctx": "Lanjutan Pipeline (S37)",
                    "accent": "acc-blue",
                },
                {
                    "num": 5,
                    "title": "3Blue1Brown — But What is a Neural Network? (Grid Piksel)",
                    "url": "https://www.youtube.com/watch?v=aircAruvnKk",
                    "tag": "Video Dasar",
                    "desc": "Menyegarkan kembali pemahaman mengapa citra harus berbentuk matriks angka seragam sebelum masuk layer.",
                    "ctx": "Dasar Piksel (S21–S22)",
                    "accent": "acc-red",
                },
                {
                    "num": 6,
                    "title": "Coursera (DeepLearning.AI) — Convolutional Neural Networks Week 1",
                    "url": "https://www.coursera.org/learn/convolutional-neural-networks",
                    "tag": "Kursus",
                    "desc": "Penjelasan lengkap bagaimana layer awal CNN membaca tepi & warna hasil normalisasi pipeline.",
                    "ctx": "Lanjutan CV (S28)",
                    "accent": "acc-green",
                },
            ],
            route_title="Rute Belajar Mandiri (Tahap 4–5):",
            route_steps=[
                ("#1A73E8", "1. Data Pipeline:", "Praktekkan image_dataset_from_directory + .cache().prefetch() di tutorial TensorFlow."),
                ("#B06000", "2. Preprocessing Layer:", "Pahami perbedaan perilaku layer augmentasi pada training=True vs training=False."),
                ("#137333", "3. Proyek Frozen:", "Terapkan aturan Train-only pada folder split/train/ di notebook P03B."),
            ],
            footer_label=FOOTER,
            notes="Alokasi waktu: 0.0 menit. Referensi tambahan untuk tf.data dan Data Augmentation.",
            data_title="Referensi Materi — Bagian 2",
        )
    )

    return "\n".join(slides)


def build_extra_js(d: dict) -> str:
    data_js = json.dumps(d)
    return f"""
    const P03B_DATA = {data_js};

    function _stopAllP03BTmers() {{
      _stopColTimer();
      _stopSplitTimer();
      _stopAnnTimer();
      _stopProcTimer();
      _stopAugTimer();
    }}

    // =========================================================================
    // SIMULATOR #1 (Slide 07): Collection Audit & Anomaly Inspector
    // =========================================================================
    const colState = {{ mode: 'ideal', timer: null }};
    function _stopColTimer() {{
      if (colState.timer) {{ clearInterval(colState.timer); colState.timer = null; }}
      const pb = document.getElementById('col-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play Audit'; pb.classList.remove('playing'); }}
    }}
    function _renderColSim() {{
      const m = colState.mode;
      document.querySelectorAll('#col-mode-bar [data-colmode]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.colmode !== m);
      }});
      const configs = {{
        ideal: {{
          score: 'Skor Koleksi: 95/100 ✓', scoreCls: 'pill green',
          hashPill: 'SHA-256 Unik ✓', hashCls: 'pill blue',
          ttl: 'Sampel Koleksi Multi-Sesi Sehat (Frozen v1)',
          calloutCls: 'callout green',
          diag: '<strong>Sehat &amp; Beragam:</strong> Foto berasal dari sesi berbeda, EXIF tegak, latar polos &amp; ramai tersedia, serta 100% SHA-256 unik.',
          cli: 'audit_koleksi(FROZEN_DIR) → {d["total_images"]} valid | 0 corrupt | 0 duplikat | 7 sesi',
          photos: [
            ['assets/P03B/thumb_elsa.jpg', 'elsa_S01 (Polos)', 'scale(1)', '#34A853'],
            ['assets/P03B/thumb_elsa_ramai.jpg', 'elsa_S02 (Ramai)', 'scale(1)', '#34A853'],
            ['assets/P03B/thumb_anna_ramai.jpg', 'anna_S05 (Redup)', 'scale(1)', '#34A853'],
          ],
          checks: [
            ['File Rusak (Image.verify)', '0 Corrupt ✓', 'green'],
            ['Duplikat Identik (SHA-256)', '0 Duplikat ✓', 'green'],
            ['Orientasi EXIF Kamera', 'Tegak 100% ✓', 'green'],
            ['Variasi Latar & Sesi', '7 Sesi + Polos/Ramai ✓', 'green'],
          ],
        }},
        burst: {{
          score: 'Skor Koleksi: 42/100 ✕', scoreCls: 'pill red',
          hashPill: '2 File Duplikat SHA-256!', hashCls: 'pill red',
          ttl: 'Anomali: Foto Burst Kembar & Salinan File',
          calloutCls: 'callout red',
          diag: '<strong>Bahaya Data Kembar!</strong> Dua file punya hash <code>SHA-256</code> identik + 1 foto burst 1 detik. Jika terpecah saat split, model mencontek!',
          cli: 'ALERT: duplicate SHA-256 [elsa_01 == copy_elsa_01] -> WAJIB HAPUS!',
          photos: [
            ['assets/P03B/thumb_elsa.jpg', 'elsa_01 (a8f2..)', 'scale(1)', '#EA4335'],
            ['assets/P03B/thumb_elsa.jpg', 'copy_01 (a8f2.. DUPLIKAT!)', 'scale(1)', '#EA4335'],
            ['assets/P03B/thumb_elsa.jpg', 'burst_02 (+1 dtk)', 'translateX(3px)', '#FBBC04'],
          ],
          checks: [
            ['File Rusak (Image.verify)', '0 Corrupt ✓', 'green'],
            ['Duplikat Identik (SHA-256)', '2 Kembar Terdeteksi ✕', 'red'],
            ['Orientasi EXIF Kamera', 'Tegak ✓', 'green'],
            ['Variasi Latar & Sesi', 'Burst Beruntun !', 'yellow'],
          ],
        }},
        exif: {{
          score: 'Skor Koleksi: 64/100 !', scoreCls: 'pill yellow',
          hashPill: 'EXIF Rotasi = 6 (90°)', hashCls: 'pill yellow',
          ttl: 'Anomali: Foto HP Miring Belum Di-Transpose EXIF',
          calloutCls: 'callout yellow',
          diag: '<strong>Jebakan Kamera HP!</strong> Saat dimuat tanpa <code>ImageOps.exif_transpose()</code>, foto terbaca miring 90° sehingga posisi figur kacau.',
          cli: 'WARN: 18 foto punya tag EXIF Orientation=6 -> jalankan exif_transpose()!',
          photos: [
            ['assets/P03B/thumb_anna.jpg', 'EXIF=6 (Miring 90°)', 'rotate(-90deg) scale(0.8)', '#FBBC04'],
            ['assets/P03B/thumb_elsa.jpg', 'EXIF=8 (Miring 270°)', 'rotate(90deg) scale(0.8)', '#FBBC04'],
            ['assets/P03B/thumb_olaf.jpg', 'EXIF=1 (Normal)', 'scale(1)', '#34A853'],
          ],
          checks: [
            ['File Rusak (Image.verify)', '0 Corrupt ✓', 'green'],
            ['Duplikat Identik (SHA-256)', '0 Duplikat ✓', 'green'],
            ['Orientasi EXIF Kamera', 'Miring Tanpa Transpose ✕', 'red'],
            ['Variasi Latar & Sesi', 'Normal ✓', 'green'],
          ],
        }},
        bias: {{
          score: 'Skor Koleksi: 55/100 ✕', scoreCls: 'pill red',
          hashPill: '0% Latar Ramai!', hashCls: 'pill red',
          ttl: 'Anomali: 100% Foto Latar Dinding Polos (Bias Shortcut)',
          calloutCls: 'callout red',
          diag: '<strong>Bias Shortcut Latar!</strong> Tanpa foto <code>ramai</code>, model belajar menghafal warna cat dinding putih dan gagal total di meja berantakan!',
          cli: 'WARN: kondisi_ramai = 0% -> kumpulkan foto meja ramai sebelum training!',
          photos: [
            ['assets/P03B/thumb_elsa.jpg', 'Polos Dinding Putih', 'scale(1)', '#FBBC04'],
            ['assets/P03B/thumb_anna.jpg', 'Polos Dinding Putih', 'scale(1)', '#FBBC04'],
            ['assets/P03B/thumb_olaf.jpg', 'Polos Dinding Putih', 'scale(1)', '#FBBC04'],
          ],
          checks: [
            ['File Rusak (Image.verify)', '0 Corrupt ✓', 'green'],
            ['Duplikat Identik (SHA-256)', '0 Duplikat ✓', 'green'],
            ['Orientasi EXIF Kamera', 'Tegak ✓', 'green'],
            ['Variasi Latar (Polos/Ramai)', '100% Polos (Bias!) ✕', 'red'],
          ],
        }},
      }};
      const c = configs[m] || configs.ideal;
      const spPill = document.getElementById('col-score-pill');
      if (spPill) {{ spPill.textContent = c.score; spPill.className = c.scoreCls; }}
      const hPill = document.getElementById('col-hash-pill');
      if (hPill) {{ hPill.textContent = c.hashPill; hPill.className = c.hashCls; }}
      const ttl = document.getElementById('col-vis-ttl');
      if (ttl) ttl.textContent = c.ttl;
      const diag = document.getElementById('col-diag-box');
      if (diag) {{ diag.className = c.calloutCls; diag.innerHTML = c.diag; }}
      const cli = document.getElementById('col-cli-log');
      if (cli) cli.innerHTML = `<code>${{c.cli}}</code>`;

      const grid = document.getElementById('col-grid-photos');
      if (grid) {{
        grid.innerHTML = c.photos.map(([src, lbl, trf, bd]) => `
          <div style="border:2px solid ${{bd}}; border-radius:10px; overflow:hidden; display:flex; flex-direction:column; background:#F8F9FA;">
            <div style="flex:1; overflow:hidden; display:flex; align-items:center; justify-content:center; min-height:130px; background:#E8EAED;">
              <img src="${{src}}" alt="${{lbl}}" style="width:100%; height:100%; object-fit:cover; transform:${{trf}}; transition:transform 0.25s ease;"/>
            </div>
            <div style="padding:4px 5px; text-align:center; font-family:var(--font-code); font-size:8.6px; font-weight:700; background:#FFF; color:#202124;">${{lbl}}</div>
          </div>
        `).join('');
      }}
      const cl = document.getElementById('col-checks-list');
      if (cl) {{
        cl.innerHTML = c.checks.map(([name, val, col]) => {{
          const bg = col === 'green' ? '#E6F4EA' : (col === 'red' ? '#FCE8E6' : '#FEF7E0');
          const fg = col === 'green' ? '#137333' : (col === 'red' ? '#C5221F' : '#B06000');
          return `<div style="display:flex; justify-content:space-between; align-items:center; background:#FFF; border:1px solid #DADCE0; border-radius:8px; padding:7px 11px;">
            <span style="font-size:11.6px; font-weight:600; color:#202124;">${{name}}</span>
            <span style="background:${{bg}}; color:${{fg}}; font-family:var(--font-code); font-size:10px; font-weight:700; padding:2px 8px; border-radius:999px;">${{val}}</span>
          </div>`;
        }}).join('');
      }}
    }}
    function setColMode(m) {{ _stopColTimer(); colState.mode = m; _renderColSim(); }}
    function stepColSim() {{
      _stopColTimer();
      const order = ['ideal', 'burst', 'exif', 'bias'];
      colState.mode = order[(order.indexOf(colState.mode) + 1) % order.length];
      _renderColSim();
    }}
    function playColSim() {{
      if (colState.timer) {{ _stopColTimer(); return; }}
      const pb = document.getElementById('col-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const order = ['ideal', 'burst', 'exif', 'bias'];
      colState.timer = setInterval(() => {{
        colState.mode = order[(order.indexOf(colState.mode) + 1) % order.length];
        _renderColSim();
      }}, 1800);
    }}
    function resetColSim() {{ _stopColTimer(); colState.mode = 'ideal'; _renderColSim(); }}

    // =========================================================================
    // SIMULATOR #2 (Slide 12): Stratified Group Split vs Naive Random Split
    // =========================================================================
    const spState = {{ mode: 'group', activeSess: -1, timer: null }};
    function _stopSplitTimer() {{
      if (spState.timer) {{ clearInterval(spState.timer); spState.timer = null; }}
      const pb = document.getElementById('sp-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play Split'; pb.classList.remove('playing'); }}
    }}
    function _renderSplitSim() {{
      const isGrp = spState.mode === 'group';
      document.querySelectorAll('#sp-mode-bar [data-spmode]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.spmode !== spState.mode);
      }});
      const lPill = document.getElementById('sp-leak-pill');
      if (lPill) {{
        lPill.textContent = isGrp ? '0 / 7 Sesi Bocor ✓' : '7 / 7 Sesi Bocor! ✕';
        lPill.className = isGrp ? 'pill green' : 'pill red';
      }}
      const verdict = document.getElementById('sp-verdict-box');
      if (verdict) {{
        verdict.className = isGrp ? 'callout green' : 'callout red';
        verdict.innerHTML = isGrp
          ? '<strong>Bebas Data Leakage!</strong> Tiap <code>sesi_foto</code> terkunci utuh ke 1 split (Train/Val/Test) — ujian Test menguji latar &amp; cahaya yang belum pernah dilihat.'
          : '<strong>BOCOR PARAH (Data Leakage)!</strong> Foto beruntun dari ke-7 sesi terpecah masuk ke Train dan Test sekaligus — skor Test tinggi palsu!';
      }}
      const grid = document.getElementById('sp-sess-grid');
      if (grid) {{
        const sess = P03B_DATA.split_summary.sessions_detail;
        grid.innerHTML = sess.map((s, idx) => {{
          const active = spState.activeSess === idx;
          let badgeHtml = '';
          let bg = '#FFFFFF', bd = '#DADCE0';
          if (isGrp) {{
            const spCol = s.split_group === 'train' ? ['#E8F0FE', '#1A73E8'] : (s.split_group === 'val' ? ['#FEF7E0', '#B06000'] : ['#E6F4EA', '#137333']);
            bg = spCol[0]; bd = spCol[1];
            badgeHtml = `<span style="background:${{spCol[1]}}; color:#FFF; font-family:var(--font-code); font-size:9px; font-weight:700; padding:2px 6px; border-radius:6px;">${{s.split_group.toUpperCase()}}</span>`;
          }} else {{
            bg = '#FCE8E6'; bd = '#EA4335';
            badgeHtml = `<div style="display:flex; height:12px; border-radius:5px; overflow:hidden; border:1px solid #C5221F;"><span style="width:70%; background:#4285F4;"></span><span style="width:15%; background:#FBBC04;"></span><span style="width:15%; background:#34A853;"></span></div><span style="font-family:var(--font-code); font-size:8px; font-weight:700; color:#C5221F;">TERPECAH!</span>`;
          }}
          return `<div class="sess-tile ${{active ? 'active-scan' : ''}}" style="background:${{bg}}; border-color:${{active ? '#202124' : bd}}; border-width:${{active ? '2.4px' : '1.5px'}};">
            <strong style="font-family:var(--font-code); font-size:9px; color:#202124;">${{s.sesi.split('_')[0]}}</strong>
            <span style="font-size:9px; color:#5F6368;">${{s.kondisi}} &middot; ${{s.n}}</span>
            ${{badgeHtml}}
          </div>`;
        }}).join('');
      }}
    }}
    function setSplitMode(m) {{ _stopSplitTimer(); spState.mode = m; _renderSplitSim(); }}
    function stepSplitSim() {{
      _stopSplitTimer();
      const n = P03B_DATA.split_summary.sessions_detail.length;
      spState.activeSess = (spState.activeSess + 1) % n;
      _renderSplitSim();
    }}
    function playSplitSim() {{
      if (spState.timer) {{ _stopSplitTimer(); return; }}
      const pb = document.getElementById('sp-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      spState.activeSess = 0;
      _renderSplitSim();
      spState.timer = setInterval(() => {{
        const n = P03B_DATA.split_summary.sessions_detail.length;
        if (spState.activeSess < n - 1) {{
          spState.activeSess += 1;
        }} else {{
          spState.activeSess = 0;
          spState.mode = spState.mode === 'group' ? 'naive' : 'group';
        }}
        _renderSplitSim();
      }}, 900);
    }}
    function resetSplitSim() {{ _stopSplitTimer(); spState.mode = 'group'; spState.activeSess = -1; _renderSplitSim(); }}

    // =========================================================================
    // SIMULATOR #3 (Slide 17): Annotation Studio & Label Audit
    // =========================================================================
    const annState = {{ mode: 'folder', timer: null }};
    function _stopAnnTimer() {{
      if (annState.timer) {{ clearInterval(annState.timer); annState.timer = null; }}
      const pb = document.getElementById('ann-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play Mode'; pb.classList.remove('playing'); }}
    }}
    function _renderAnnSim() {{
      const m = annState.mode;
      document.querySelectorAll('#ann-mode-bar [data-annm]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.annm !== m);
      }});
      const ov = document.getElementById('ann-overlay-el');
      const foot = document.getElementById('ann-tag-foot');
      const codeEl = document.getElementById('ann-code-preview');
      const callEl = document.getElementById('ann-audit-callout');
      const sPill = document.getElementById('ann-status-pill');
      const tPill = document.getElementById('ann-task-pill');

      if (m === 'folder') {{
        if (sPill) {{ sPill.textContent = '5 Kelas Kanonik ✓'; sPill.className = 'pill green'; }}
        if (tPill) tPill.textContent = 'Classification (Aktif)';
        if (ov) ov.innerHTML = `<div style="position:absolute; top:8px; left:8px; background:#1A73E8; color:#FFF; font-family:var(--font-code); font-size:9.5px; font-weight:700; padding:3px 8px; border-radius:6px;">folder: elsa/</div>`;
        if (foot) foot.textContent = "split/train/elsa/elsa_polos_01.jpg → label = 1";
        if (codeEl) codeEl.innerHTML = `split/train/<br/>├── anna/ &nbsp;&nbsp;(indeks 0)<br/>├── <strong style="color:#8AB4F8;">elsa/ &nbsp;&nbsp;(indeks 1) &larr; foto ini</strong><br/>├── kristoff/ (indeks 2)<br/>├── olaf/ &nbsp;&nbsp;(indeks 3)<br/>└── sven/ &nbsp;&nbsp;(indeks 4)`;
        if (callEl) {{ callEl.className = 'callout green'; callEl.innerHTML = '<strong>Folder-per-Class (Standar Keras):</strong> Struktur folder langsung menjadi label kelas otomatis saat dimuat <code>image_dataset_from_directory</code>.'; }}
      }} else if (m === 'csv') {{
        if (sPill) {{ sPill.textContent = 'metadata.csv Sinkron ✓'; sPill.className = 'pill green'; }}
        if (tPill) tPill.textContent = 'Tabular + Atribut';
        if (ov) ov.innerHTML = `<div style="position:absolute; bottom:8px; left:8px; right:8px; background:rgba(19,115,51,0.9); color:#FFF; font-family:var(--font-code); font-size:8.8px; padding:4px 6px; border-radius:6px;">kelas="elsa" | kondisi="polos" | sesi="S01"</div>`;
        if (foot) foot.textContent = "baris #6 di metadata.csv terverifikasi";
        if (codeEl) codeEl.innerHTML = `file,kelas,kondisi,sesi_foto<br/>"elsa/polos/elsa_polos_01.jpg","elsa","polos","S01"<br/>"elsa/ramai/elsa_ramai_01.jpg","elsa","ramai","S02"<br/>"anna/polos/anna_polos_01.jpg","anna","polos","S01"`;
        if (callEl) {{ callEl.className = 'callout blue'; callEl.innerHTML = '<strong>Kaya Informasi Tambahan:</strong> <code>metadata.csv</code> mencatat kondisi latar (<code>polos/ramai</code>) dan <code>sesi_foto</code> yang tak tertampung di nama folder.'; }}
      }} else if (m === 'bbox') {{
        if (sPill) {{ sPill.textContent = 'Konsep Lanjutan'; sPill.className = 'pill blue'; }}
        if (tPill) tPill.textContent = 'Detection + Mask (Konsep)';
        if (ov) ov.innerHTML = `
          <div style="position:absolute; left:36%; top:36%; width:27%; height:24%; border:2.5px solid #FBBC04; background:rgba(52,168,83,0.34); border-radius:4px;"></div>
          <div style="position:absolute; left:32%; top:26%; background:#FBBC04; color:#202124; font-family:var(--font-code); font-size:8.4px; font-weight:700; padding:1.5px 5px; border-radius:4px;">elsa [0.50, 0.48, 0.27, 0.24]</div>`;
        if (foot) foot.textContent = "YOLO normalized box [cx, cy, w, h] + Mask";
        if (codeEl) codeEl.innerHTML = `# Format JSON COCO / YOLO (Jika multi-objek)<br/>{{"class_id": 1, "name": "elsa",<br/>&nbsp;&nbsp;"bbox_norm": [0.50, 0.48, 0.27, 0.24],<br/>&nbsp;&nbsp;"mask_points": [[x1,y1], [x2,y2], ...]}}`;
        if (callEl) {{ callEl.className = 'callout yellow'; callEl.innerHTML = '<strong>Kapan Dipakai?</strong> BBox &amp; Mask hanya diperlukan jika kita ingin mencari <em>lokasi &amp; banyak figur</em> sekaligus dalam 1 frame.'; }}
      }} else {{
        if (sPill) {{ sPill.textContent = 'ERROR: 2 Label Cacat ✕'; sPill.className = 'pill red'; }}
        if (tPill) tPill.textContent = 'Audit Gagal!';
        if (ov) ov.innerHTML = `<div style="position:absolute; top:8px; left:8px; right:8px; background:#C5221F; color:#FFF; font-family:var(--font-code); font-size:9px; font-weight:700; padding:4px 6px; border-radius:6px; text-align:center;">TYPO: "Elza" != "elsa" !</div>`;
        if (foot) foot.textContent = "ALERT: ditemukan kelas asing ['Elza', 'elza ']!";
        if (codeEl) codeEl.innerHTML = `set(df['kelas']) = {{'anna', <span style="color:#F28B82;">'Elza'</span>, <span style="color:#F28B82;">'elsa '</span>, 'olaf', ...}}<br/>ASSERT ERROR: Ditemukan 7 kelas (seharusnya 5)!<br/>&rarr; Perbaikan: .strip().str.lower() + cek ejaan!`;
        if (callEl) {{ callEl.className = 'callout red'; callEl.innerHTML = '<strong>Dampak Label Noise:</strong> Huruf kapital/spasi membuat satu karakter pecah jadi kelas palsu — wajib di-<em>audit</em> sebelum Tahap Processing!'; }}
      }}
    }}
    function setAnnMode(m) {{ _stopAnnTimer(); annState.mode = m; _renderAnnSim(); }}
    function stepAnnSim() {{
      _stopAnnTimer();
      const o = ['folder', 'csv', 'bbox', 'noise'];
      annState.mode = o[(o.indexOf(annState.mode) + 1) % o.length];
      _renderAnnSim();
    }}
    function playAnnSim() {{
      if (annState.timer) {{ _stopAnnTimer(); return; }}
      const pb = document.getElementById('ann-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const o = ['folder', 'csv', 'bbox', 'noise'];
      annState.timer = setInterval(() => {{
        annState.mode = o[(o.indexOf(annState.mode) + 1) % o.length];
        _renderAnnSim();
      }}, 1800);
    }}
    function resetAnnSim() {{ _stopAnnTimer(); annState.mode = 'folder'; _renderAnnSim(); }}

    // =========================================================================
    // SIMULATOR #4 (Slide 22): Processing Lab (Resize + Normalization + Leak)
    // =========================================================================
    const procState = {{ resize: 'letterbox', norm: 'mobilenet', timer: null }};
    function _stopProcTimer() {{
      if (procState.timer) {{ clearInterval(procState.timer); procState.timer = null; }}
      const pb = document.getElementById('proc-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play'; pb.classList.remove('playing'); }}
    }}
    function _renderProcSim() {{
      document.querySelectorAll('#proc-resize-bar [data-procr]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.procr !== procState.resize);
      }});
      document.querySelectorAll('#proc-norm-bar [data-procn]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.procn !== procState.norm);
      }});

      const isPad = procState.resize === 'letterbox';
      const outImg = document.getElementById('proc-out-img');
      const outFrame = document.getElementById('proc-out-frame');
      const rPill = document.getElementById('proc-ratio-pill');
      const rLbl = document.getElementById('proc-out-lbl');
      const rNote = document.getElementById('proc-resize-note');
      if (outImg && outFrame) {{
        if (isPad) {{
          outImg.style.width = '120px'; outImg.style.height = '160px'; outImg.style.objectFit = 'cover';
          outFrame.style.borderColor = '#34A853';
        }} else {{
          outImg.style.width = '160px'; outImg.style.height = '160px'; outImg.style.objectFit = 'fill';
          outFrame.style.borderColor = '#EA4335';
        }}
      }}
      if (rPill) {{ rPill.textContent = isPad ? 'Rasio Asli Utuh ✓' : 'Figur Gepeng ✕'; rPill.className = isPad ? 'pill green' : 'pill red'; }}
      if (rLbl) {{ rLbl.textContent = isPad ? '2. Output 224×224 (Letterbox)' : '2. Output 224×224 (Stretch!)'; rLbl.style.color = isPad ? '#137333' : '#C5221F'; }}
      if (rNote) {{
        rNote.className = isPad ? 'callout green' : 'callout red';
        rNote.innerHTML = isPad
          ? '<strong>Letterbox Pad:</strong> Sisi kiri/kanan diberi pita abu netral agar proporsi tubuh figur Elsa terjaga 100%!'
          : '<strong>Stretch Distorsi:</strong> Memaksa gambar 3:4 menjadi 1:1 membuat bahu &amp; wajah karakter gepeng melebar!';
      }}

      const grid = document.getElementById('proc-px-grid');
      const sPill = document.getElementById('proc-scale-pill');
      const nCall = document.getElementById('proc-norm-callout');
      const sLine = document.getElementById('proc-stats-line');
      const m = procState.norm;

      if (sPill) {{
        sPill.textContent = m === 'uint8' ? 'uint8 [0, 255]' : (m === 'unit' ? 'float32 [0.0, 1.0]' : (m === 'mobilenet' ? 'float32 [-1.0, +1.0]' : 'LEAKED Z-Score!'));
        sPill.className = m === 'leak_z' ? 'pill red' : 'pill blue';
      }}
      if (sLine) {{
        sLine.innerHTML = m === 'leak_z'
          ? `<span style="color:#C5221F; font-weight:700;">ALL-DATA BOCOR Mean = ${{JSON.stringify(P03B_DATA.processing_stats.all_mean_rgb)}} (Mencampuri Test!)</span>`
          : `Train-Only Mean RGB = ${{JSON.stringify(P03B_DATA.processing_stats.train_mean_rgb)}} | Std = ${{JSON.stringify(P03B_DATA.processing_stats.train_std_rgb)}} ✓`;
      }}
      if (nCall) {{
        nCall.className = m === 'leak_z' ? 'callout red' : 'callout blue';
        nCall.innerHTML = m === 'uint8'
          ? '<strong>Mentah [0..255]:</strong> Angka besar membuat bobot awal tidak stabil &rarr; perlu dinormalisasi sebelum masuk layer!'
          : (m === 'unit'
            ? '<strong>Skala [0..1] (x / 255.0):</strong> Cocok untuk CNN klasik dari nol.'
            : (m === 'mobilenet'
              ? '<strong>Skala MobileNetV2 [-1..+1]:</strong> <code>(x / 127.5) - 1.0</code> simetris di nol, 100% aman dari leakage!'
              : '<strong>PERINGATAN LEAKAGE!</strong> Menghitung Z-score memakai rata-rata seluruh dataset membuat statistik Test Set bocor ke Training!'));
      }}

      if (grid) {{
        const mat = P03B_DATA.elsa_8x8;
        let html = '';
        for (let r = 0; r < 8; r++) {{
          for (let c = 0; c < 8; c++) {{
            const v01 = mat[r][c];
            const g = Math.round(v01 * 255);
            const txtCol = v01 < 0.52 ? '#FFFFFF' : '#202124';
            let lbl = String(g);
            if (m === 'unit') lbl = v01.toFixed(1);
            else if (m === 'mobilenet') lbl = (v01 * 2 - 1).toFixed(1);
            else if (m === 'leak_z') lbl = ((v01 - 0.5697) / 0.1785).toFixed(1);
            const bg = m === 'leak_z' ? `rgba(234,67,53,${{0.25 + (1 - v01) * 0.55}})` : `rgb(${{g}},${{g}},${{g}})`;
            html += `<div class="px8-cell" style="background:${{bg}}; color:${{txtCol}};">${{lbl}}</div>`;
          }}
        }}
        grid.innerHTML = html;
      }}
    }}
    function setProcState(patch) {{ _stopProcTimer(); Object.assign(procState, patch); _renderProcSim(); }}
    function stepProcSim() {{
      _stopProcTimer();
      const states = [
        {{ resize: 'letterbox', norm: 'mobilenet' }},
        {{ resize: 'stretch', norm: 'uint8' }},
        {{ resize: 'letterbox', norm: 'unit' }},
        {{ resize: 'letterbox', norm: 'leak_z' }},
      ];
      const cur = states.findIndex((s) => s.resize === procState.resize && s.norm === procState.norm);
      Object.assign(procState, states[(cur + 1) % states.length]);
      _renderProcSim();
    }}
    function playProcSim() {{
      if (procState.timer) {{ _stopProcTimer(); return; }}
      const pb = document.getElementById('proc-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      procState.timer = setInterval(() => {{
        const states = [
          {{ resize: 'stretch', norm: 'uint8' }},
          {{ resize: 'letterbox', norm: 'unit' }},
          {{ resize: 'letterbox', norm: 'mobilenet' }},
          {{ resize: 'letterbox', norm: 'leak_z' }},
        ];
        const cur = states.findIndex((s) => s.resize === procState.resize && s.norm === procState.norm);
        Object.assign(procState, states[(cur + 1) % states.length]);
        _renderProcSim();
      }}, 1800);
    }}
    function resetProcSim() {{ _stopProcTimer(); procState.resize = 'letterbox'; procState.norm = 'mobilenet'; _renderProcSim(); }}

    // =========================================================================
    // SIMULATOR #5 (Slide 27): Safe vs Dangerous Augmentation Workshop
    // =========================================================================
    const augState = {{ preset: 'safe', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false, timer: null }};
    function _stopAugTimer() {{
      if (augState.timer) {{ clearInterval(augState.timer); augState.timer = null; }}
      const pb = document.getElementById('aug-play-btn');
      if (pb) {{ pb.innerHTML = '&#9654; Play'; pb.classList.remove('playing'); }}
    }}
    function _renderAugSim() {{
      document.querySelectorAll('#aug-preset-bar [data-augp]').forEach((b) => {{
        b.classList.toggle('outline', b.dataset.augp !== augState.preset);
      }});
      const rSl = document.getElementById('aug-rot-sl');
      const bSl = document.getElementById('aug-br-sl');
      const rVl = document.getElementById('aug-rot-val');
      const bVl = document.getElementById('aug-br-val');
      if (rSl) rSl.value = String(augState.rot);
      if (bSl) bSl.value = String(augState.bright);
      if (rVl) rVl.textContent = (augState.rot >= 0 ? '+' : '') + augState.rot + '°';
      if (bVl) bVl.textContent = augState.bright + '%';

      const isVal = augState.split === 'val';
      const isDanger = !isVal && (augState.flipV || augState.invert || Math.abs(augState.rot) > 25);

      const img = document.getElementById('aug-out-img');
      const box = document.getElementById('aug-out-box');
      const oTtl = document.getElementById('aug-out-ttl');
      const sPill = document.getElementById('aug-safety-pill');
      const verd = document.getElementById('aug-verdict-box');
      const trSt = document.getElementById('aug-train-st');
      const gateTr = document.getElementById('aug-gate-train');
      const gateVa = document.getElementById('aug-gate-val');
      const codeEl = document.getElementById('aug-keras-code');

      if (img && box) {{
        if (isVal) {{
          img.style.transform = 'none';
          img.style.filter = 'none';
          box.style.borderColor = '#4285F4';
        }} else {{
          const sx = augState.flipH ? -1 : 1;
          const sy = augState.flipV ? -1 : 1;
          img.style.transform = `scale(${{sx}}, ${{sy}}) rotate(${{augState.rot}}deg)`;
          img.style.filter = `brightness(${{augState.bright}}%)${{augState.invert ? ' invert(1)' : ''}}`;
          box.style.borderColor = isDanger ? '#EA4335' : '#34A853';
        }}
      }}
      if (oTtl) {{
        oTtl.textContent = isVal ? 'Masuk ke GPU (Val/Test = 0% Asli)' : (isDanger ? 'RUSAK! Label Tak Realistis' : 'Masuk ke GPU (Train Aman)');
        oTtl.style.color = isVal ? '#1A73E8' : (isDanger ? '#C5221F' : '#137333');
      }}
      if (sPill) {{
        sPill.textContent = isVal ? 'VAL/TEST: STERIL 0% ✓' : (isDanger ? 'BAHAYA: Merusak Identitas ✕' : 'AMAN: Identitas Utuh ✓');
        sPill.className = isVal ? 'pill blue' : (isDanger ? 'pill red' : 'pill green');
      }}
      if (verd) {{
        verd.className = isVal ? 'callout blue' : (isDanger ? 'callout red' : 'callout green');
        verd.innerHTML = isVal
          ? '<strong>Validation / Test Mode:</strong> Saat evaluasi, seluruh lapisan augmentasi otomatis nonaktif (<code>training=False</code>) sehingga foto uji tetap 100% murni!'
          : (isDanger
            ? '<strong>Merusak Identitas!</strong> Membalik vertikal (kepala di bawah) atau invert warna (gaun biru jadi oranye) menyesatkan model!'
            : '<strong>Aman &amp; Realistis:</strong> Rotasi wajar + Flip Horizontal + sedikit perubahan cahaya membantu generalisasi tanpa merusak ciri Elsa.');
      }}
      if (trSt && gateTr && gateVa) {{
        trSt.textContent = isVal ? 'MATI (Evaluasi)' : 'AKTIF ✓';
        gateTr.style.opacity = isVal ? '0.45' : '1';
        gateVa.style.borderColor = isVal ? '#4285F4' : '#DADCE0';
        gateVa.style.background = isVal ? '#E8F0FE' : '#F1F3F4';
      }}
      if (codeEl) {{
        if (isVal) {{
          codeEl.innerHTML = `# Saat evaluasi Val &amp; Test:<br/>augment(x, <strong style="color:#8AB4F8;">training=False</strong>)<br/># Output == Input asli (0 perubahan)!`;
        }} else if (isDanger) {{
          codeEl.innerHTML = `RandomFlip(<span style="color:#F28B82;">"horizontal_and_vertical"</span>),<br/>RandomRotation(${{(Math.abs(augState.rot)/360).toFixed(2)}}),<br/><span style="color:#F28B82;">ColorInvert() # BAHAYA: ubah warna gaun!</span>`;
        }} else {{
          codeEl.innerHTML = `data_aug = keras.Sequential([<br/>&nbsp;&nbsp;RandomFlip("horizontal"),<br/>&nbsp;&nbsp;RandomRotation(${{(Math.abs(augState.rot)/360).toFixed(2)}}),<br/>&nbsp;&nbsp;RandomContrast(0.15)<br/>])`;
        }}
      }}
    }}
    function setAugState(patch) {{ _stopAugTimer(); Object.assign(augState, patch); _renderAugSim(); }}
    function onAugSlider() {{
      _stopAugTimer();
      const rSl = document.getElementById('aug-rot-sl');
      const bSl = document.getElementById('aug-br-sl');
      augState.split = 'train';
      augState.rot = rSl ? parseInt(rSl.value, 10) : 10;
      augState.bright = bSl ? parseInt(bSl.value, 10) : 115;
      augState.preset = Math.abs(augState.rot) > 25 ? 'danger' : 'safe';
      _renderAugSim();
    }}
    function stepAugSim() {{
      _stopAugTimer();
      const o = [
        {{ preset: 'safe', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false }},
        {{ preset: 'danger', split: 'train', rot: 45, bright: 125, flipH: false, flipV: true, invert: true }},
        {{ preset: 'val', split: 'val', rot: 0, bright: 100, flipH: false, flipV: false, invert: false }},
      ];
      const idx = o.findIndex((p) => p.preset === augState.preset);
      Object.assign(augState, o[(idx + 1) % o.length]);
      _renderAugSim();
    }}
    function playAugSim() {{
      if (augState.timer) {{ _stopAugTimer(); return; }}
      const pb = document.getElementById('aug-play-btn');
      if (pb) {{ pb.innerHTML = '&#9632; Stop'; pb.classList.add('playing'); }}
      const o = [
        {{ preset: 'safe', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false }},
        {{ preset: 'danger', split: 'train', rot: 45, bright: 125, flipH: false, flipV: true, invert: true }},
        {{ preset: 'val', split: 'val', rot: 0, bright: 100, flipH: false, flipV: false, invert: false }},
      ];
      augState.timer = setInterval(() => {{
        const idx = o.findIndex((p) => p.preset === augState.preset);
        Object.assign(augState, o[(idx + 1) % o.length]);
        _renderAugSim();
      }}, 1800);
    }}
    function resetAugSim() {{ _stopAugTimer(); setAugState({{ preset: 'safe', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false }}); }}

    // Hook slide changes cleanly
    const _origShowP03B = showSlide;
    window.showSlide = function(i) {{
      _stopAllP03BTmers();
      _origShowP03B(i);
    }};

    // Initialize all 5 simulators
    _renderColSim();
    _renderSplitSim();
    _renderAnnSim();
    _renderProcSim();
    _renderAugSim();

    // =========================================================================
    // PDF / PPTX EXPANDER CONTRACT (2 States per Simulator)
    // =========================================================================
    window.SLIDE_PDF_EXPANDERS = window.SLIDE_PDF_EXPANDERS || [];
    window.SLIDE_PDF_EXPANDERS.push(({{ cloneSlideWithCanvases }}) => {{
      _stopAllP03BTmers();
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

      expandBar('sim-col-bar', ['ideal', 'burst'], setColMode, 'col');
      expandBar('sim-split-bar', ['group', 'naive'], setSplitMode, 'split');
      expandBar('sim-ann-bar', ['folder', 'noise'], setAnnMode, 'ann');
      expandBar('sim-proc-bar', [
        {{ resize: 'letterbox', norm: 'mobilenet' }},
        {{ resize: 'stretch', norm: 'leak_z' }},
      ], setProcState, 'proc');
      expandBar('sim-aug-bar', [
        {{ preset: 'safe', split: 'train', rot: 10, bright: 115, flipH: true, flipV: false, invert: false }},
        {{ preset: 'danger', split: 'train', rot: 45, bright: 125, flipH: false, flipV: true, invert: true }},
      ], setAugState, 'aug');
    }});
"""


def main() -> None:
    data_path = ASSETS_DIR / "p03b_data.json"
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
