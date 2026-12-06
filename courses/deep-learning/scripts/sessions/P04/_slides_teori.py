"""Slides 01–30 for P04: Pembuka + Bab 1 (CNN) + Bab 2 (Pretrained CNN) + Bab 3 (Transfer Learning) + Bab 4 (Aturan Praktik & Alur Utuh)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import make_agenda_goals_slide, make_cover_roadmap_slide, make_qa_slide  # noqa: E402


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


def _id_int(n: float | int) -> str:
    return f"{int(round(n)):,}".replace(",", ".")


def build_teori_slides(d: dict, footer: str) -> list[str]:
    n_tot = d["total_images"]
    cond = d["condition_counts"]
    e1 = d["e1_conv"]
    e2 = d["e2_arch"]
    pre = d["pretrained"]
    tl = d["transfer"]
    scr = tl["scratch"]
    fe = tl["feature_extraction"]
    ft = tl["fine_tuning"]
    sp = tl["splits"]
    traps = d["traps"]
    prep = traps["preprocess"]
    bn = traps["batchnorm"]

    slides: list[str] = []

    # Live real Elsa 3x3 patch values for beginner-friendly S07–S09 slides
    g28 = e1.get("elsa_28_gray") or e1["elsa_16_gray"]
    rgb28 = e1.get("elsa_28_rgb")
    pr0, pc0 = (10, 13) if len(g28) >= 28 else (6, 8)
    _sob_v = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
    _p_rows = [[g28[pr0 + r][pc0 + c] for c in range(3)] for r in range(3)]
    _p_tot = sum(_p_rows[r][c] * _sob_v[r][c] for r in range(3) for c in range(3))
    _p_relu = max(0.0, _p_tot)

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
    <section class="slide" data-title="Cover P04 — Arsitektur CNN dan Transfer Learning" data-notes="Alokasi waktu: 1.0 menit. Sambut peserta di P04: Arsitektur CNN dan Transfer Learning. Jelaskan hasil nyata pada dataset Frozen v1: melatih CNN dari nol hanya mencapai {scr['final_val_acc']}%, sedangkan memakai Pretrained CNN melonjak ke {fe['final_val_acc']}% lalu {ft['final_val_acc']}%." style="background: radial-gradient(circle at 82% 46%, rgba(234,67,53,0.12) 0%, rgba(66,133,244,0.10) 35%, rgba(251,188,4,0.08) 60%, #FFFFFF 100%); justify-content: space-between;">
      <div class="cover-shape-ring"></div>
      <div class="cover-shape-dot"></div>
      <div class="cover-shape-pill"></div>
      <div style="display:flex; justify-content:space-between; align-items:center; z-index:2;">
        <div class="badge-pill"><span class="dot-group"><span class="d-b"></span><span class="d-r"></span><span class="d-y"></span><span class="d-g"></span></span>DEEP LEARNING TRACK &middot; FASE FONDASI &middot; 120 MENIT</div>
      </div>
      <div class="cover-grid" style="z-index:2; grid-template-columns:1.12fr 0.88fr;">
        <div>
          <h1 style="font-size:44px;">Arsitektur <span class="hl-blue">CNN</span> &amp;<br/><span class="hl-green">Transfer Learning</span></h1>
          <p class="lead" style="max-width:560px; margin-top:12px;">
            Memahami cara kerja <strong>CNN</strong> dari bagian terkecil hingga cara memakai ulang <strong>model CNN yang sudah terlatih di jutaan foto</strong> untuk mengenali 5 karakter Frozen kita.
          </p>
          <div style="display:flex; flex-wrap:wrap; gap:8px; margin-top:20px;">
            <span class="pill blue">Cara Kerja CNN</span>
            <span class="pill red">Pretrained CNN</span>
            <span class="pill green">Transfer Learning</span>
            <span class="pill yellow">Praktik Aman &amp; Alur Utuh</span>
          </div>
          <div style="margin-top:22px; display:flex; align-items:center; gap:14px; font-size:13.5px; color:#5F6368;">
            <span>Presented by <strong style="color:#202124;">Muhammad Haerul</strong></span>
            <span>&middot;</span>
            <span>60 Menit Teori &amp; Kuis + 60 Menit Hands-On</span>
          </div>
        </div>
        <div style="background:rgba(255,255,255,0.92); border:1.5px solid #DADCE0; border-radius:20px; padding:14px; box-shadow:0 12px 32px rgba(32,33,36,0.08); display:flex; flex-direction:column; gap:10px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Dataset Proyek: Frozen v1</span>
            <span class="pill blue" style="font-size:10px; padding:2px 8px;">{n_tot} Foto &middot; 5 Karakter</span>
          </div>
          <div style="display:grid; grid-template-columns:1.3fr 1fr; gap:8px; height:196px;">
            <div style="position:relative; border-radius:10px; overflow:hidden; border:2px solid #4285F4;">
              <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:100%; height:100%; object-fit:cover;"/>
              <span style="position:absolute; bottom:6px; left:6px; background:rgba(26,115,232,0.9); color:#FFF; font-family:var(--font-code); font-size:9px; font-weight:700; padding:2px 7px; border-radius:5px;">elsa &middot; polos</span>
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
            Val Acc: CNN from Scratch <code>{scr['final_val_acc']}%</code> &rarr; Frozen Base <code>{fe['final_val_acc']}%</code> &rarr; Fine-Tune <strong style="color:#137333;">{ft['final_val_acc']}%</strong>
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
            notes="Alokasi waktu: 2.0 menit. Jelaskan peta perjalanan 120 menit P04 dengan proporsi seimbang 60/60: 60 menit teori inti 4 Bab + Kuis/Kamus, lalu 60 menit praktik notebook & penutup.",
            steps=[
                ("0", "blue", "Pembuka &amp; Jembatan P02–P03", "6.5m", f"Kenapa kita beralih ke CNN dan batas {sp['train']} foto latih."),
                ("1", "blue", "Bab 1: Cara Kerja &amp; Komponen CNN", "18.0m", "Patch &amp; Kernel &rarr; Konvolusi &rarr; Stride/Padding/ReLU &rarr; MaxPooling &rarr; CNN Utuh."),
                ("2", "red", "Bab 2: Pretrained CNN &amp; ImageNet", "9.0m", "ImageNet Weights (&gt;1 juta foto), Feature Map 4 kedalaman, &amp; Zero-Shot."),
                ("3", "green", "Bab 3: Transfer Learning", "12.0m", "Frozen Base + New Head, Feature Extraction vs Fine-Tuning, &amp; bukti akurasi."),
                ("4", "yellow", "Bab 4: Skala, BatchNorm &amp; Evaluasi", "14.5m", "Skala [-1,+1], training=False, Alur Utuh, Kuis 5 Soal, &amp; Kamus."),
                ("5", "green", "Hands-On 6 Langkah &amp; Penutup", "60.0m", "Praktik bertahap di notebook Frozen v1 (8 # TODO) &amp; rangkuman."),
            ],
            goals=[
                ("Memahami Cara Kerja CNN", "Mengerti alasan gambar butuh CNN serta fungsi Patch, Kernel, Convolution, dan Pooling."),
                ("Mengenal Pretrained CNN", "Paham kenapa fitur dari model terlatih jutaan foto bisa dipakai ulang ke foto Frozen."),
                ("Praktik Transfer Learning Aman", "Bisa merakit Frozen Base + New Head lengkap dengan preprocess_input &amp; training=False."),
            ],
            rhythm_callout="<strong>Ritme 120 Menit (Proporsi 60/60):</strong> 60,0 menit teori sederhana &amp; kuis &rarr; 60,0 menit praktik notebook &amp; rangkuman.",
        )
    )

    # =========================================================================
    # S03 · RECAP P02–P03 -> MASALAH HARI INI (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Jembatan P02 &amp; P03 — Kenapa Butuh Pretrained CNN?" data-notes="Alokasi waktu: 2.5 menit. Hubungkan hasil P02 (Dense boros weights/parameters) dan P03 (data Frozen sudah siap 135 train / 23 val / 41 test terkunci): CNN jauh lebih hemat parameter, namun Training from Scratch pada {sp['train']} foto masih belum cukup akurat ({scr['final_val_acc']}%).">
      <div class="kicker">PEMBUKA &middot; JEMBATAN DARI P02 &amp; P03</div>
      <h2>Dari P02 &amp; P03 ke P04: Hemat Parameters Saja <span class="hl-red">Belum Cukup</span></h2>
      <p class="subtitle">Di P02 kita melihat layer <code>Dense</code> boros weights untuk foto, dan di P03 kita menyiapkan dataset Frozen v1 (<code>{sp['train']}</code> train / <code>{sp['val']}</code> val / <code>{sp['locked_test_p08']}</code> test).</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card surface">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">1. MODEL DENSE (P02)</span>
          <div class="big-num" style="color:#C5221F; font-size:30px;">19,27 Juta</div>
          <div class="card-title" style="font-size:15px;">Terlalu Boros &amp; Hilang Posisi</div>
          <div class="card-body" style="font-size:12.8px;">
            <ul>
              <li><em>Flatten</em> meluruskan gambar sehingga piksel bertetangga terpisah.</li>
              <li>MLP <code>Dense(128)</code> di P02 langsung memakai jutaan weights.</li>
            </ul>
          </div>
        </div>
        <div class="card surface">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow">2. CNN FROM SCRATCH</span>
          <div class="big-num" style="color:#B06000; font-size:30px;">{_id_int(e2['cnn_klasik_total_params'])}</div>
          <div class="card-title" style="font-size:15px;">Hemat, Tapi Data Latih Sedikit</div>
          <div class="card-body" style="font-size:12.8px;">
            <ul>
              <li>Jauh lebih hemat (~{e2.get('mlp_vs_cnn_ratio', 189)}&times; lebih ringan dari MLP P02).</li>
              <li>Saat dilatih dari <em>random weights</em> (From Scratch) di <code>{sp['train']}</code> foto, akurasi validasi masih <strong>{scr['final_val_acc']}%</strong>.</li>
            </ul>
          </div>
        </div>
        <div class="card tint-green">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">3. SOLUSI HARI INI (P04)</span>
          <div class="big-num" style="color:#137333; font-size:30px;">&gt; 1 Juta Foto</div>
          <div class="card-title" style="font-size:15px;">Pakai Pretrained CNN</div>
          <div class="card-body" style="font-size:12.8px;">
            <ul>
              <li>Pelajari cara kerja CNN secara sederhana di Bab 1.</li>
              <li>Gunakan <strong>Pretrained CNN</strong> yang sudah belajar dari jutaan foto, lalu latih ulang <em>Classifier Head</em>-nya untuk Frozen!</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="callout" style="margin-top:12px;">
        <strong>Catatan Metodologi:</strong> Eksperimen hari ini hanya memakai split sementara <strong>Train ({sp['train']}) &amp; Val ({sp['val']})</strong>. <strong>{sp['locked_test_p08']} foto Test</strong> tetap dikunci sampai evaluasi resmi <strong>P08</strong>.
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
            question_html=f"Kita baru punya <code>{sp['train']} foto latih</code> dengan latar polos &amp; ramai. Bagaimana cara CNN cepat pintar mengenali tepi dan bentuk sebelum membedakan 5 karakter Frozen?",
            choices=[
                "A. Memperbesar ukuran foto jadi 4K agar jumlah piksel lebih banyak",
                "B. Memakai pretrained weights CNN yang sudah dilatih di jutaan foto umum (ImageNet)",
                "C. Mengulang training dari random weights selama 500 epoch tanpa ubah apa pun",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B.</strong> Memakai weights <em>Pretrained CNN</em> (<em>Transfer Learning</em>) agar kemampuan membaca tepi &amp; bentuk sudah siap pakai sebelum mengenali karakter Frozen.",
            vis_q_html=f"""
              <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#202124; margin-bottom:6px;">Data Proyek Frozen ({n_tot} Foto)</div>
              <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
                <div style="background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:6px;">
                  <img src="assets/P04/thumb_elsa.jpg" alt="Elsa Polos" style="width:100%; height:102px; object-fit:cover; border-radius:6px;"/>
                  <div style="font-size:10.5px; font-weight:700; color:#137333; margin-top:4px;">Latar Polos ({cond['polos']} foto)</div>
                </div>
                <div style="background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:6px;">
                  <img src="assets/P04/thumb_elsa_ramai.jpg" alt="Elsa Ramai" style="width:100%; height:102px; object-fit:cover; border-radius:6px;"/>
                  <div style="font-size:10.5px; font-weight:700; color:#C5221F; margin-top:4px;">Latar Ramai ({cond['ramai']} foto)</div>
                </div>
              </div>
            """,
            vis_a_html=f"""
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333; margin-bottom:6px;">&#10003; Mengapa B Terbaik?</div>
              <div style="display:flex; flex-direction:column; gap:6px; text-align:left; font-size:11.5px;">
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:6px 9px;"><strong>1. Pengalaman Visual:</strong> Garis, warna, &amp; tekstur sudah dipelajari dari jutaan foto ImageNet.</div>
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:6px 9px;"><strong>2. Tugas Baru:</strong> Cukup melatih <em>Classifier Head</em>-nya untuk 5 karakter Frozen.</div>
                <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:6px 9px;"><strong>Hasil Nyata:</strong> Val Acc naik dari <code>{scr['final_val_acc']}%</code> &rarr; <strong>{fe['final_val_acc']}%</strong>!</div>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Minta peserta menebak A/B/C sebelum membuka jawaban.",
            bar_color="blue",
            data_title="Tanya-Jawab #1 — Solusi Data Terbatas",
            keep_vis_q=True,
        )
    )

    # =========================================================================
    # S05 · DIVIDER BAB 1 (0.5m) — WITH EMBEDDED VISUAL CNN INTRO VIDEO
    # =========================================================================
    slides.append(f"""
    <section class="slide bg-blue" id="s05-bab1-slide" data-title="Bab 1 — Cara Kerja &amp; Komponen CNN" data-notes="Alokasi waktu: 0.5 menit. Masuk Bab 1 (18.0 menit): membedah komponen inti CNN satu per satu lalu menggabungkannya menjadi CNN utuh. Tersedia video ilustrasi langsung di slide (Animasi Elsa, Manim CNN Visual, dan TikTok Intro CNN).">
      <div style="display:grid; grid-template-columns:1.06fr 0.94fr; gap:20px; align-items:center; flex:1; min-height:0; position:relative; z-index:1;">
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:center;">
          <div class="kicker" style="color:rgba(255,255,255,0.92); margin-bottom:0;">BAB 1 DARI 4 &middot; FONDASI CNN (18,0 MENIT)</div>
          <h1 style="font-size:34px; margin:0; line-height:1.14;">Cara Kerja &amp; Komponen CNN</h1>
          <p style="font-size:13.8px; color:rgba(255,255,255,0.94); line-height:1.45; margin:0;">Memahami bagaimana CNN membaca gambar 2D bertetangga satu komponen per slide hingga digabung menjadi satu arsitektur CNN utuh.</p>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; margin-top:4px;">
            <div class="cover-chip" style="padding:9px 11px;"><span class="cover-chip-num">1</span><div><div class="cover-chip-ttl">Patch &amp; Kernel 3&times;3</div><div class="cover-chip-sub">Local receptive field &amp; kernel weights</div></div></div>
            <div class="cover-chip" style="padding:9px 11px;"><span class="cover-chip-num">2</span><div><div class="cover-chip-ttl">Convolution &amp; ReLU</div><div class="cover-chip-sub">Sliding window (Stride/Pad) &amp; buang minus</div></div></div>
            <div class="cover-chip" style="padding:9px 11px;"><span class="cover-chip-num">3</span><div><div class="cover-chip-ttl">MaxPooling &amp; Anatomi</div><div class="cover-chip-sub">Base Model + Classifier Head</div></div></div>
            <div class="cover-chip" style="padding:9px 11px;"><span class="cover-chip-num">4</span><div><div class="cover-chip-ttl">Simulasi &amp; Limit</div><div class="cover-chip-sub">Aliran 1 foto &amp; limit {sp['train']} foto</div></div></div>
          </div>
        </div>
        <div style="background:#FFFFFF; color:#202124; border-radius:16px; padding:12px 14px; box-shadow:0 14px 34px rgba(0,0,0,0.22); display:flex; flex-direction:column; gap:8px;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; flex-wrap:wrap;">
            <span style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#1A73E8;">&#127916; Video Ilustrasi Intro CNN</span>
            <div style="display:flex; gap:4px;">
              <button type="button" class="btn-ui" id="s05-btn-local" onclick="setSlideVideo('s05','local','assets/P04/vid_intro_cnn.webm','LRzpDGVWaTg','7486640024935468296','https://vt.tiktok.com/ZSs7trNre/')" style="padding:3px 8px; font-size:9.8px;">Animasi Elsa</button>
              <button type="button" class="btn-ui outline" id="s05-btn-yt" onclick="setSlideVideo('s05','yt','assets/P04/vid_intro_cnn.webm','LRzpDGVWaTg','7486640024935468296','https://www.youtube.com/watch?v=LRzpDGVWaTg')" style="padding:3px 8px; font-size:9.8px;">Manim CNN (YT)</button>
              <button type="button" class="btn-ui outline" id="s05-btn-tk" onclick="setSlideVideo('s05','tk','assets/P04/vid_intro_cnn.webm','LRzpDGVWaTg','7486640024935468296','https://vt.tiktok.com/ZSs7trNre/')" style="padding:3px 8px; font-size:9.8px;">TikTok Intro</button>
            </div>
          </div>
          <div id="s05-vid-box" style="width:100%; height:268px; border-radius:10px; overflow:hidden; background:#F8F9FA; border:1px solid #DADCE0; display:flex; align-items:center; justify-content:center;">
            <video src="assets/P04/vid_intro_cnn.webm" poster="assets/P04/ho_step1_conv_edge.png" controls autoplay loop muted playsinline style="width:100%; height:100%; object-fit:contain; display:block;"></video>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center; font-size:10.4px; color:#5F6368;">
            <span>Ilustrasi visual alur CNN (tanpa ceramah).</span>
            <div style="display:flex; gap:8px;">
              <a href="https://vt.tiktok.com/ZSs7trNre/" target="_blank" rel="noopener" style="color:#1A73E8; font-weight:700; text-decoration:none;">TikTok Intro &#8599;</a>
              <a href="https://www.youtube.com/watch?v=LRzpDGVWaTg" target="_blank" rel="noopener" style="color:#C5221F; font-weight:700; text-decoration:none;">Manim CNN (YT) &#8599;</a>
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S06 · 1.1 MENGAPA FOTO BUTUH CNN, BUKAN DENSE? (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.1 Mengapa Foto Butuh CNN, Bukan Dense?" data-notes="Alokasi waktu: 2.0 menit. Definisikan CNN dengan bahasa sederhana: Neural Network khusus gambar yang membaca Patch 2D secara berdekatan, bukan meluruskan gambar menjadi 1 kolom seperti Dense P02.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.1 &middot; MENGAPA CNN, BUKAN DENSE?</div>
      <h2>Apa Itu <span class="hl-blue">CNN</span>? Mengapa Tidak Memakai <span class="hl-red">Dense</span> Saja</h2>
      <p class="subtitle"><strong>CNN (<em>Convolutional Neural Network</em>)</strong> adalah Neural Network khusus gambar yang membaca piksel secara <strong>2D bertetangga</strong>, tidak diluruskan seperti <code>Dense</code>.</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-red" style="gap:9px; padding:14px 16px; display:flex; flex-direction:column;">
          <div class="card-top-bar bar-red"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill red" style="font-size:10px; padding:2px 9px;">CARA LAMA: DENSE (P02)</span>
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#C5221F;">Diluruskan (Flatten 1D)</span>
          </div>
          <div style="background:#FFF; border:1px solid #FAD2CF; border-radius:10px; padding:8px 10px;">
            <img src="assets/P04/00_dense_flatten_elsa.png" alt="Flatten Vertikal pada Elsa" style="width:100%; height:146px; object-fit:contain; display:block;"/>
          </div>
          <div class="card-body" style="font-size:12.4px;">
            <ul>
              <li><strong>Hubungan tetangga putus:</strong> Piksel atas &amp; bawah Elsa terpisah jauh (<code>672</code> indeks, dari <code>224&times;3</code> warna per baris) saat disusun jadi 1 kolom vertikal.</li>
              <li><strong>Weights meledak:</strong> 1 layer <code>Dense(32)</code> saja memakai <strong>{_id_int(e2['single_dense32_params'])}</strong> parameters!</li>
            </ul>
          </div>
          <div class="callout red" style="font-size:11.6px; padding:8px 11px; margin-top:auto;">Jika objek bergeser sedikit ke kiri/kanan, susunan kolom ikut berubah sehingga model harus belajar ulang.</div>
        </div>
        <div class="card tint-blue" style="gap:8px; padding:14px 16px; display:flex; flex-direction:column;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue" style="font-size:10px; padding:2px 9px;">SOLUSI: CNN</span>
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#1A73E8;">Sliding Window 3&times;3 (2D Utuh)</span>
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:10px; padding:7px 10px;">
            <img src="assets/P04/00_conv2d_scan_elsa.png" alt="Conv2D pada Elsa 2D" style="width:100%; height:128px; object-fit:contain; display:block;"/>
            <div style="font-size:9.8px; color:#3C4043; text-align:center; margin-top:3px; line-height:1.3;"><strong>Kenapa ungu–kuning, bukan warna asli?</strong> Hasil konvolusi bukan lagi foto RGB, melainkan <strong>1 papan skor kecocokan pola</strong> yang diwarnai kontras (ungu gelap = 0, kuning = tepi cocok).</div>
          </div>
          <div class="card-body" style="font-size:12.2px;">
            <ul>
              <li><strong>Posisi 2D utuh:</strong> <em>Sliding window</em> menggeser langsung di atas gambar, sehingga bentuk garis &amp; tepi gaun langsung terbaca.</li>
              <li><strong>Hemat ribuan kali:</strong> <code>Conv2D(32)</code> hanya butuh <code>(3&times;3&times;3+1)&times;32</code> = <strong>{_id_int(e2['single_conv32_params'])}</strong> parameters (<strong>{_id_int(e2['param_sharing_ratio'])}&times;</strong> lebih ringan).</li>
            </ul>
          </div>
          <div class="callout green" style="font-size:11.6px; padding:8px 11px; margin-top:auto;"><strong>Inti:</strong> CNN menjaga bentuk gambar tetap 2D dan memakai <em>weights</em> yang sama di seluruh gambar.</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S07 · 1.2 KOMPONEN #1: PATCH 3x3 (RECEPTIVE FIELD) (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.2 Komponen #1 — Patch 3x3 (Receptive Field)" data-notes="Alokasi waktu: 1.5 menit. Fokus pada satu komponen saja: Patch 3x3 (Receptive Field), yaitu area kecil piksel bertetangga yang dilihat CNN pada satu saat.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.2 &middot; KOMPONEN #1 (INPUT LOKAL)</div>
      <h2>Komponen #1: <span class="hl-blue">Patch 3&times;3</span> (<em>Receptive Field</em>)</h2>
      <p class="subtitle">Di CNN, model <strong>tidak melihat seluruh foto sekaligus</strong> dalam satu kali hitungan &mdash; ia cukup melihat potongan kecil berukuran <code>3&times;3</code> piksel bertetangga.</p>
      <div class="split-40-60" style="align-items:stretch; gap:16px;">
        <div class="card tint-blue" style="padding:16px 18px; gap:14px; display:flex; flex-direction:column; justify-content:flex-start; align-items:center;">
          <div class="card-top-bar bar-blue"></div>
          <div style="font-family:var(--font-title); font-size:14.5px; font-weight:700; color:#1A73E8; margin-top:6px;">Contoh 1 Patch di Tepi Gaun Elsa</div>
          <div style="display:flex; align-items:center; gap:14px; background:#FFF; border:1px solid #C6DAFC; border-radius:12px; padding:16px 14px; width:100%; justify-content:center;">
            <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:128px; height:128px; object-fit:cover; border-radius:9px; border:2px solid #4285F4;"/>
            <div style="font-size:20px; font-weight:800; color:#1A73E8;">&rarr;</div>
            <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:4px;">{_patch_tiles(_p_rows, pr0, pc0, 36)}</div>
          </div>
          <div style="font-size:12px; color:#3C4043; text-align:center; line-height:1.5;">
            <code>0.00</code> = gelap &middot; <code>1.00</code> = terang (disederhanakan dari skala <code>0–255</code>).<br/>Area pandang lokal ini disebut <strong><em>Receptive Field</em></strong>.
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#C6DAFC; width:100%; font-size:11.6px; text-align:center; margin-top:auto;">
            1 Patch = <strong>3&times;3 piksel berdekatan</strong> (tepi &amp; sudut tetap utuh!)
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:12px; justify-content:space-between;">
          <div class="card surface" style="padding:15px 18px; gap:8px; flex:1; justify-content:flex-start;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:15.5px;">Kenapa Memakai <em>Patch</em> Ukuran 3&times;3?</div>
            <div class="card-body" style="font-size:13px; line-height:1.55;">
              <ul>
                <li><strong>Ukuran ganjil terkecil:</strong> <code>3&times;3</code> punya 1 titik tengah + 8 tetangga (atas, bawah, kiri, kanan) &mdash; pas untuk membaca arah tepi dengan <em>weights</em> minimal.</li>
                <li>Pada foto berwarna <strong>RGB (3 <em>color channels</em>)</strong>, 1 Patch otomatis mencakup 3 channel tersebut sekaligus (<code>3&times;3&times;3</code>).</li>
              </ul>
            </div>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
            <div class="card tint-red" style="padding:12px; text-align:center; gap:3px;">
              <div class="card-top-bar bar-red"></div>
              <div style="font-size:11px; font-weight:700; color:#C5221F;">Dense (P02)</div>
              <div style="font-family:var(--font-title); font-size:22px; font-weight:700; color:#C5221F;">150.528</div>
              <div style="font-size:11px; color:#5F6368;">piksel dihubungkan sekaligus</div>
            </div>
            <div class="card tint-green" style="padding:12px; text-align:center; gap:3px;">
              <div class="card-top-bar bar-green"></div>
              <div style="font-size:11px; font-weight:700; color:#137333;">CNN (P04)</div>
              <div style="font-family:var(--font-title); font-size:22px; font-weight:700; color:#137333;">3&times;3 Lokal</div>
              <div style="font-size:11px; color:#5F6368;">hanya piksel bertetangga</div>
            </div>
          </div>
          <div class="callout" style="font-size:12px; padding:9px 12px;">
            <strong>Langkah berikutnya:</strong> Sudah tahu area fotonya (<em>Patch</em>), sekarang lihat alat pencari polanya &rarr; <strong>Kernel</strong>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S08 · 1.3 KOMPONEN #2: KERNEL / FILTER 3x3 (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="s08-kernel-slide" data-title="1.3 Komponen #2 — Kernel / Filter 3x3" data-notes="Alokasi waktu: 1.5 menit. Fokus tunggal pada Kernel / Filter 3x3: matriks weights kecil yang bertugas mencari 1 jenis pola spesifik, dan angkanya dipelajari otomatis saat training. Dilengkapi video animasi Kernel langsung di slide (Animasi Elsa + Manim 3D Convolution).">
      <div class="kicker" style="display:flex; justify-content:space-between; align-items:center;"><span>BAB 1 &middot; TAHAP 1.3 &middot; KOMPONEN #2 (KERNEL WEIGHTS)</span><a href="https://www.youtube.com/watch?v=D0VoQDDe5zI" target="_blank" rel="noopener" style="background:#FCE8E6; color:#C5221F; border:1px solid #F6AEA9; border-radius:999px; padding:1.5px 9px; font-family:var(--font-title); font-size:9.5px; font-weight:700; text-decoration:none; text-transform:none;">&#9654; Manim 3D Convolution (YouTube) &#8599;</a></div>
      <h2>Komponen #2: <span class="hl-green">Kernel / Filter 3&times;3</span></h2>
      <p class="subtitle" style="margin-bottom:8px;"><strong>Kernel</strong> (sering disebut <strong>Filter</strong>) adalah matriks kecil berisi <strong><em>Weights</em></strong> yang mencari <strong>1 pola spesifik</strong> secara paralel.</p>
      <div style="display:flex; flex-direction:column; gap:9px; flex:1; min-height:0;">
        <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:12px; align-items:stretch;">
          <div class="card tint-green" style="padding:11px 14px; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div style="display:grid; grid-template-columns:108px 1fr; gap:13px; align-items:center;">
              <div style="text-align:center;">
                <div style="font-size:10px; font-weight:700; color:#137333; margin-bottom:4px;">Contoh Kernel</div>
                <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:3px;">{_kernel_tiles(29)}</div>
              </div>
              <div style="font-size:11.6px; color:#202124; line-height:1.42;">
                Sama seperti <strong>Weight (<code>W</code>)</strong> di P02: awalnya acak lalu diperbaiki lewat <em>Backpropagation</em>.<br/>
                <strong>Kenapa ada minus (<code>-</code>) &amp; plus (<code>+</code>)?</strong> Kiri dikurangi kanan: area polos &approx; <code>0</code>; menyala besar saat ada tepi!
              </div>
            </div>
          </div>
          <div class="card surface" style="padding:8px 10px; gap:5px; justify-content:space-between;">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:5px;">
              <span style="font-family:var(--font-title); font-size:10.6px; font-weight:700; color:#1A73E8;">&#9654; Ilustrasi 3 Kernel Paralel</span>
              <div style="display:flex; gap:3px;">
                <button type="button" class="btn-ui" id="s08-btn-local" onclick="setSlideVideo('s08','local','assets/P04/vid_kernel_conv.webm','D0VoQDDe5zI','','https://www.youtube.com/watch?v=D0VoQDDe5zI')" style="padding:2px 7px; font-size:9px;">Animasi Elsa</button>
                <button type="button" class="btn-ui outline" id="s08-btn-yt" onclick="setSlideVideo('s08','yt','assets/P04/vid_kernel_conv.webm','D0VoQDDe5zI','','https://www.youtube.com/watch?v=D0VoQDDe5zI')" style="padding:2px 7px; font-size:9px;">Manim 3D (YT)</button>
              </div>
            </div>
            <div id="s08-vid-box" style="width:100%; height:142px; border-radius:8px; overflow:hidden; background:#F8F9FA; border:1px solid #DADCE0; display:flex; align-items:center; justify-content:center;">
              <video src="assets/P04/vid_kernel_conv.webm" poster="assets/P04/01_conv_filters_relu.png" controls autoplay loop muted playsinline style="width:100%; height:100%; object-fit:contain; display:block;"></video>
            </div>
          </div>
        </div>
        <div class="card surface" style="padding:10px 14px; gap:7px; flex:1;">
          <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Beda Isi Angka Kernel &rarr; Beda Pola yang Dicari:</div>
          <div class="grid-3" style="gap:10px; flex:1;">
            <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:8px 10px; text-align:center; display:flex; flex-direction:column; justify-content:center; gap:4px;">
              <div style="font-family:var(--font-title); font-size:12.2px; font-weight:700; color:#1A73E8;">1. Garis Tegak</div>
              <div style="font-family:var(--font-code); font-size:10.8px; background:#FFF; border-radius:7px; padding:4px; line-height:1.38;"><code>-1 &nbsp;0 +1</code><br/><code>-2 &nbsp;0 +2</code><br/><code>-1 &nbsp;0 +1</code></div>
              <div style="font-size:10.8px; color:#3C4043;">Tepi kiri/kanan tubuh &amp; gaun Elsa.</div>
            </div>
            <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:8px 10px; text-align:center; display:flex; flex-direction:column; justify-content:center; gap:4px;">
              <div style="font-family:var(--font-title); font-size:12.2px; font-weight:700; color:#B06000;">2. Garis Mendatar</div>
              <div style="font-family:var(--font-code); font-size:10.8px; background:#FFF; border-radius:7px; padding:4px; line-height:1.38;"><code>-1 -2 -1</code><br/><code>&nbsp;0 &nbsp;0 &nbsp;0</code><br/><code>+1 +2 +1</code></div>
              <div style="font-size:10.8px; color:#3C4043;">Garis bahu, ikat pinggang, &amp; alas.</div>
            </div>
            <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; padding:8px 10px; text-align:center; display:flex; flex-direction:column; justify-content:center; gap:4px;">
              <div style="font-family:var(--font-title); font-size:12.2px; font-weight:700; color:#C5221F;">3. Detail Tajam</div>
              <div style="font-family:var(--font-code); font-size:10.8px; background:#FFF; border-radius:7px; padding:4px; line-height:1.38;"><code>&nbsp;0 -1 &nbsp;0</code><br/><code>-1 +5 -1</code><br/><code>&nbsp;0 -1 &nbsp;0</code></div>
              <div style="font-size:10.8px; color:#3C4043;">Detail halus wajah, rambut, &amp; baju.</div>
            </div>
          </div>
        </div>
        <div class="callout green" style="font-size:11.3px; padding:7px 11px; display:flex; justify-content:space-between; align-items:center; gap:10px;">
          <span><strong>Berikutnya:</strong> Sekarang kita gabungkan <strong>Patch</strong> + <strong>Kernel</strong> lewat proses <strong>Konvolusi</strong>!</span>
          <a href="https://www.youtube.com/watch?v=xjqCTp4xAtA" target="_blank" rel="noopener" style="flex-shrink:0; background:#FCE8E6; color:#C5221F; border:1px solid #F6AEA9; border-radius:999px; padding:2px 9px; font-family:var(--font-title); font-size:9.5px; font-weight:700; text-decoration:none;">&#9654; Manim Convolution Animasi (YouTube) &#8599;</a>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S09 · 1.4 KOMPONEN #3: KONVOLUSI, SLIDING WINDOW & FEATURE MAP (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.4 Konvolusi, Sliding Window &amp; Feature Map" data-notes="Alokasi waktu: 1.5 menit. Jelaskan secara sederhana: Konvolusi mengalikan Patch x Kernel di 1 posisi menjadi 1 skor kecocokan; lalu Kernel yang sama digeser ke seluruh foto (Sliding Window + Parameter Sharing) untuk menghasilkan 1 Feature Map.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.4 &middot; KONVOLUSI &rarr; FEATURE MAP</div>
      <h2>Bagaimana <span class="hl-blue">Konvolusi</span> Menghasilkan <span class="hl-green">Feature Map</span>?</h2>
      <p class="subtitle"><strong>Konvolusi</strong> mencocokkan 1 <em>Patch</em> dengan 1 <em>Kernel</em> menjadi 1 skor angka, lalu menggesernya ke seluruh foto untuk membentuk peta pola.</p>
      <div style="display:flex; flex-direction:column; gap:12px; flex:1; min-height:0;">
        <div class="card surface" style="padding:14px 18px; gap:10px;">
          <div style="display:grid; grid-template-columns:116px auto 116px auto 140px auto 1fr; gap:10px; align-items:center;">
            <div style="text-align:center;">
              <div style="font-size:10.5px; font-weight:700; color:#1A73E8; margin-bottom:4px;">Patch 3&times;3</div>
              <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:3px;">{_patch_tiles(_p_rows, pr0, pc0, 28)}</div>
            </div>
            <div style="font-size:20px; font-weight:800; color:#5F6368;">&times;</div>
            <div style="text-align:center;">
              <div style="font-size:10.5px; font-weight:700; color:#137333; margin-bottom:4px;">Kernel 3&times;3</div>
              <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:3px;">{_kernel_tiles(28)}</div>
            </div>
            <div style="font-size:20px; font-weight:800; color:#1A73E8;">=</div>
            <div style="background:#E6F4EA; border:2px solid #34A853; border-radius:11px; padding:10px; text-align:center;">
              <div style="font-size:10px; font-weight:700; color:#137333;">SKOR KECOCOKAN</div>
              <div style="font-family:var(--font-title); font-size:26px; font-weight:700; color:#137333;">{_p_relu:.2f}</div>
              <div style="font-size:10px; color:#3C4043;">Tinggi = pola cocok!</div>
            </div>
            <div style="font-size:20px; font-weight:800; color:#1A73E8;">&rarr;</div>
            <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:10px; padding:11px 13px; font-size:12px; line-height:1.45; color:#202124;">
              <strong>Geser ke Seluruh Foto (<em>Sliding Window</em>):</strong><br/>
              Kernel yang sama persis digeser dari kiri atas ke kanan bawah. Kumpulan semua skor kecocokan ini membentuk 1 matriks baru bernama <strong>Feature Map</strong>!
            </div>
          </div>
        </div>
        <div class="grid-2" style="align-items:stretch; flex:1;">
          <div class="card tint-blue" style="padding:16px 18px; gap:8px; justify-content:flex-start;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:15.5px; color:#1A73E8;">Kenapa Hemat Sekali? (<em>Parameter Sharing</em>)</div>
            <div class="card-body" style="font-size:12.8px; line-height:1.55;">
              <strong>1 Kernel yang sama</strong> dipakai berulang kali di ratusan posisi foto &mdash; bukan membuat <em>weights</em> baru untuk tiap titik. Itu sebabnya CNN jauh lebih hemat parameter daripada <code>Dense</code> dan tetap mengenali Elsa meski posisinya bergeser!
            </div>
          </div>
          <div class="card tint-green" style="padding:16px 18px; gap:8px; justify-content:flex-start;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:15.5px; color:#137333;">Cara Membaca Warna <em>Feature Map</em></div>
            <div class="card-body" style="font-size:12.6px; line-height:1.52;">
              Karena isinya <strong>1 angka skor pola</strong> per titik (bukan foto warna asli), visualisasinya memakai peta warna kontras agar kekuatan garis terlihat jelas:<br/>
              &bull; <strong>Terang (Kuning/Hijau):</strong> Pola milik Kernel cocok kuat (mis. garis gaun Elsa).<br/>
              &bull; <strong>Gelap (Ungu Gelap):</strong> Pola tidak ditemukan / skor <code>0</code> (tembok polos).
            </div>
          </div>
        </div>
        <div class="callout" style="font-size:12px; padding:9px 12px;">
          <strong>Mari Lihat Langsung di Slide 10:</strong> Putar animasinya pada foto Elsa untuk melihat Feature Map terbentuk titik demi titik!
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S10 · 1.5 SIMULATOR #1 INTERAKTIF: KONVOLUSI LIVE (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-conv-slide" data-title="1.5 Simulator #1 — Konvolusi Bergerak pada Elsa" data-notes="Alokasi waktu: 2.5 menit. Putar Simulator #1 secara pelan: tunjukkan Patch merah bergeser di atas foto Elsa 28x28, dikalikan kernel weights 3x3, lalu menghasilkan sel Feature Map 26x26. Ada tautan Video Animasi Konvolusi 3Blue1Brown di kanan bawah.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.5 &middot; SIMULATOR #1 INTERAKTIF</div>
      <h2>Lihat Konvolusi Bergerak di <span class="hl-blue">Foto Elsa</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-conv-1" style="padding:9px 12px; gap:4px;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12.2px; font-weight:700; color:#1A73E8;">1. Ambil Patch 3&times;3 Elsa</div>
            <div style="font-size:11.2px; color:#3C4043; line-height:1.35;"><em>Patch</em> merah mengambil 9 piksel bertetangga:</div>
            <div id="conv-patch-grid" style="display:grid; grid-template-columns:repeat(3,1fr); gap:3px; margin-top:2px;"></div>
          </div>
          <div class="card surface sync-card" id="sc-conv-2" style="padding:9px 12px; gap:4px;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12.2px; font-weight:700; color:#B06000;">2. Kalikan dengan Kernel</div>
            <div style="font-size:11.2px; color:#3C4043; line-height:1.35;">Hitung total perkalian piksel &times; <em>kernel weights</em>:</div>
            <div id="conv-math-live" style="font-family:var(--font-code); font-size:9.8px; background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:5px 7px; color:#202124; line-height:1.35;">Memuat hitungan...</div>
          </div>
          <div class="card surface sync-card" id="sc-conv-3" style="padding:9px 12px; gap:4px;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.2px; font-weight:700; color:#137333;">3. Tulis ke Feature Map</div>
            <div style="font-size:11.2px; color:#3C4043; line-height:1.35;">Nilai besar menyala terang karena tepi cocok; nilai minus diubah jadi <code>0</code> oleh <code>ReLU</code>.</div>
          </div>
          <div class="sim-bar" id="conv-kernel-tabs">
            <button type="button" class="btn-ui" id="ck-sobel_v" onclick="setConvKernel('sobel_v')" style="padding:5px 10px; font-size:11px;">Garis Tegak</button>
            <button type="button" class="btn-ui outline" id="ck-sobel_h" onclick="setConvKernel('sobel_h')" style="padding:5px 10px; font-size:11px;">Garis Datar</button>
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
            <span id="conv-pos-pill" class="pill blue" style="font-size:10.5px; padding:3px 10px;">Posisi: (r=10, c=13)</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 122px 1fr; gap:10px; align-items:center; flex:1; min-height:0;">
            <div style="display:flex; flex-direction:column; align-items:center; gap:5px;">
              <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#202124;">Foto Elsa 28&times;28 (klik area)</div>
              <canvas id="conv-in-cv" width="224" height="224" style="width:214px; height:214px; border-radius:9px; border:1.5px solid #DADCE0; cursor:pointer;"></canvas>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:6px;">
              <div style="font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#B06000;">Kernel 3&times;3</div>
              <div id="conv-kernel-grid" style="display:grid; grid-template-columns:repeat(3,35px); gap:3px;"></div>
              <div style="font-size:18px; font-weight:800; color:#1A73E8;">&rarr;</div>
              <div id="conv-out-val" style="font-family:var(--font-code); font-size:10.8px; font-weight:700; background:#E6F4EA; color:#137333; border:1px solid #A8DAB5; border-radius:7px; padding:4px 8px; text-align:center;">ReLU: 2.26</div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:5px;">
              <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#137333;">Feature Map 26&times;26</div>
              <canvas id="conv-out-cv" width="224" height="224" style="width:214px; height:214px; border-radius:9px; border:1.5px solid #A8DAB5;"></canvas>
            </div>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; font-size:10.4px; color:#5F6368; background:#FFF; border:1px solid #E0E3E7; border-radius:8px; padding:6px 10px;">
            <span><strong>Kenapa 28&rarr;26?</strong> Tanpa <em>Padding</em>, pinggir berkurang 1 sel/sisi!</span>
            <div style="display:flex; gap:5px; flex-shrink:0;">
              <a href="https://www.youtube.com/watch?v=xjqCTp4xAtA" target="_blank" rel="noopener" style="background:#FCE8E6; color:#C5221F; border:1px solid #F6AEA9; border-radius:999px; padding:2px 8px; font-family:var(--font-title); font-size:9.4px; font-weight:700; text-decoration:none;">&#9654; Manim Conv (YT) &#8599;</a>
              <a href="https://www.youtube.com/watch?v=KuXjwB4LzSA" target="_blank" rel="noopener" style="background:#FCE8E6; color:#C5221F; border:1px solid #F6AEA9; border-radius:999px; padding:2px 8px; font-family:var(--font-title); font-size:9.4px; font-weight:700; text-decoration:none;">&#9654; 3Blue1Brown &#8599;</a>
              <a href="https://poloclub.github.io/cnn-explainer/" target="_blank" rel="noopener" style="background:#E8F0FE; color:#1A73E8; border:1px solid #C6DAFC; border-radius:999px; padding:2px 8px; font-family:var(--font-title); font-size:9.4px; font-weight:700; text-decoration:none;">&#127760; CNN Explainer &#8599;</a>
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S11 · 1.6 PENGATUR PETA: STRIDE, PADDING & BANYAK FILTER + RELU (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-attr-slide" data-title="1.6 Demo Atribut CNN — Stride, Padding, Multiple Filters &amp; ReLU" data-notes="Alokasi waktu: 2.0 menit. Demo interaktif atribut CNN (Stride S=1 vs S=2, Padding 'same' vs 'valid', ReLU ON/OFF) sekaligus tombol toggle Video Ilustrasi Padding/Stride/ReLU yang memutar animasi langsung di dalam slide, berdampingan dengan foto nyata Elsa 01_conv_filters_relu.png.">
      <div class="kicker" style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
        <span>BAB 1 &middot; TAHAP 1.6 &middot; DEMO ATRIBUT CNN</span>
        <div style="display:flex; gap:5px; flex-wrap:nowrap;">
          <a href="https://www.youtube.com/watch?v=jL2G8DG-qmI" target="_blank" rel="noopener" style="background:#FCE8E6; color:#C5221F; border:1px solid #F6AEA9; border-radius:999px; padding:1.5px 8px; font-family:var(--font-title); font-size:9.2px; font-weight:700; text-decoration:none; text-transform:none;">&#9654; ByteQuest Visual (YT) &#8599;</a>
          <a href="https://sesen.ai/cnn-layer-visualizer" target="_blank" rel="noopener" style="background:#E8F0FE; color:#1A73E8; border:1px solid #C6DAFC; border-radius:999px; padding:1.5px 8px; font-family:var(--font-title); font-size:9.2px; font-weight:700; text-decoration:none; text-transform:none;">&#127760; Sesen Visualizer &#8599;</a>
        </div>
      </div>
      <h2>Atribut CNN: <span class="hl-blue">Stride</span>, <span class="hl-green">Padding</span>, Multiple Filters &amp; <span class="hl-red">ReLU</span></h2>
      <div style="display:grid; grid-template-columns:1.22fr 1fr; gap:12px; height:238px; margin-bottom:10px;">
        <div class="img-box" style="height:100%; padding:6px 10px 4px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:3px;">
          <img src="assets/P04/01_conv_filters_relu.png" alt="Multiple Filters dan ReLU pada Elsa" style="max-height:190px; width:auto; max-width:100%; object-fit:contain;"/>
          <div style="font-size:9.4px; color:#5F6368; text-align:center;">Gambar #2 berskala dua arah (biru = negatif, merah = positif). Setelah ReLU membuang negatif, #3–#5 berisi skor &ge; 0.</div>
        </div>
        <div class="card surface" style="height:100%; padding:8px 11px; gap:4px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:4px; flex-wrap:wrap;">
            <div style="display:flex; gap:3px; flex-wrap:wrap;">
              <button type="button" class="btn-ui" id="attr-pad-same" onclick="setS11View('demo'); setAttrDemo({{pad:'same'}})" style="padding:2.5px 6px; font-size:9.2px;">Pad: same</button>
              <button type="button" class="btn-ui outline" id="attr-pad-valid" onclick="setS11View('demo'); setAttrDemo({{pad:'valid'}})" style="padding:2.5px 6px; font-size:9.2px;">valid</button>
              <button type="button" class="btn-ui" id="attr-st-1" onclick="setS11View('demo'); setAttrDemo({{stride:1}})" style="padding:2.5px 6px; font-size:9.2px;">S=1</button>
              <button type="button" class="btn-ui outline" id="attr-st-2" onclick="setS11View('demo'); setAttrDemo({{stride:2}})" style="padding:2.5px 6px; font-size:9.2px;">S=2</button>
              <button type="button" class="btn-ui green" id="attr-relu-btn" onclick="setS11View('demo'); toggleAttrRelu()" style="padding:2.5px 6px; font-size:9.2px;">ReLU: ON</button>
            </div>
            <button type="button" class="btn-ui outline" id="s11-view-btn" onclick="toggleS11Video()" style="padding:2.5px 7px; font-size:9.2px; border-color:#C5221F; color:#C5221F;">&#9654; Video</button>
          </div>
          <div id="s11-demo-wrap" style="display:flex; flex-direction:column; gap:4px; flex:1; justify-content:space-between;">
            <svg id="attr-svg" viewBox="0 0 380 132" style="width:100%; height:136px; display:block;"></svg>
            <div id="attr-info" style="font-family:var(--font-code); font-size:9.6px; color:#1A73E8; background:#E8F0FE; border-radius:6px; padding:4px 8px; text-align:center; font-weight:700;">Input 6&times;6 &rarr; Output 6&times;6 (224&rarr;224, Same, S=1)</div>
          </div>
          <div id="s11-vid-wrap" style="display:none; flex-direction:column; gap:4px; flex:1;">
            <div style="display:flex; gap:4px; justify-content:flex-end;">
              <button type="button" class="btn-ui" id="s11-btn-local" onclick="setSlideVideo('s11','local','assets/P04/vid_stride_pad.webm','jL2G8DG-qmI','','https://www.youtube.com/watch?v=jL2G8DG-qmI')" style="padding:2px 7px; font-size:8.8px;">Animasi Pad/Stride</button>
              <button type="button" class="btn-ui outline" id="s11-btn-yt" onclick="setSlideVideo('s11','yt','assets/P04/vid_stride_pad.webm','jL2G8DG-qmI','','https://www.youtube.com/watch?v=jL2G8DG-qmI')" style="padding:2px 7px; font-size:8.8px;">ByteQuest (YT)</button>
            </div>
            <div id="s11-vid-box" style="width:100%; height:164px; border-radius:8px; overflow:hidden; background:#F8F9FA; border:1px solid #DADCE0; display:flex; align-items:center; justify-content:center;">
              <video src="assets/P04/vid_stride_pad.webm" controls autoplay loop muted playsinline style="width:100%; height:100%; object-fit:contain; display:block;"></video>
            </div>
          </div>
        </div>
      </div>
      <div class="grid-3" style="flex:1; align-items:stretch;">
        <div class="card tint-blue" style="padding:12px 15px; gap:5px; justify-content:flex-start;">
          <div class="card-top-bar bar-blue"></div>
          <div class="card-title" style="font-size:14px; color:#1A73E8;">1. Stride &amp; Padding</div>
          <div class="card-body" style="font-size:11.8px; line-height:1.45;">
            &bull; <strong>Stride (<code>S</code>):</strong> jarak lompatan kernel. <code>S=1</code> geser 1 piksel; <code>S=2</code> lompat 2 piksel (ukuran <em>Feature Map</em> menyusut separuh).<br/>
            &bull; <strong>Padding (<code>"same"</code>):</strong> tambahan angka <code>0</code> di tepi foto agar ukuran output tetap sama dan pinggir tetap terbaca.
          </div>
        </div>
        <div class="card tint-green" style="padding:12px 15px; gap:5px; justify-content:flex-start;">
          <div class="card-top-bar bar-green"></div>
          <div class="card-title" style="font-size:14px; color:#137333;">2. Multiple Filters Paralel</div>
          <div class="card-body" style="font-size:11.8px; line-height:1.45;">
            &bull; Satu foto butuh banyak pola sekaligus (tepi tegak, datar, warna, tekstur).<br/>
            &bull; <code>Conv2D(32)</code> memasang <strong>32 Kernel paralel</strong> dan menghasilkan <strong>32 Feature Maps</strong> sekaligus!
          </div>
        </div>
        <div class="card tint-red" style="padding:12px 15px; gap:5px; justify-content:flex-start;">
          <div class="card-top-bar bar-red"></div>
          <div class="card-title" style="font-size:14px; color:#C5221F;">3. ReLU (<code>max(0, x)</code>)</div>
          <div class="card-body" style="font-size:11.8px; line-height:1.45;">
            &bull; Hasil konvolusi mentah masih berisi angka negatif (area biru gambar #2).<br/>
            &bull; <strong>ReLU</strong> mengubah semua angka negatif jadi <code>0</code> agar hanya pola yang cocok yang tetap aktif.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S12 · 1.7 DEMO POOLING: MAX POOLING, MIN POOLING & AVERAGE POOLING (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-pool-slide" data-title="1.7 Demo Pooling — Max, Min &amp; Average Pooling (2x2)" data-notes="Alokasi waktu: 1.5 menit. Demo interaktif membandingkan Max Pooling, Min Pooling, dan Average Pooling 2x2 pada Feature Map 4x4 dan foto nyata Elsa 26x26 -> 13x13, dilengkapi tombol toggle Video Ilustrasi langsung di slide dan tautan video visual Max Pooling.">
      <div class="kicker" style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
        <span>BAB 1 &middot; TAHAP 1.7 &middot; DEMO POOLING INTERAKTIF</span>
        <div style="display:flex; gap:5px; flex-wrap:nowrap;">
          <a href="https://www.youtube.com/watch?v=Qv_qrwZ-WpY" target="_blank" rel="noopener" style="background:#FCE8E6; color:#C5221F; border:1px solid #F6AEA9; border-radius:999px; padding:1.5px 8px; font-family:var(--font-title); font-size:9.2px; font-weight:700; text-decoration:none; text-transform:none;">&#9654; Visual Max Pooling (YT) &#8599;</a>
          <a href="https://www.youtube.com/watch?v=mW3KyFZDNIQ" target="_blank" rel="noopener" style="background:#FCE8E6; color:#C5221F; border:1px solid #F6AEA9; border-radius:999px; padding:1.5px 8px; font-family:var(--font-title); font-size:9.2px; font-weight:700; text-decoration:none; text-transform:none;">&#9654; MaxPool 3D Viz (YT) &#8599;</a>
        </div>
      </div>
      <h2>Demo Pooling 2&times;2: <span class="hl-blue">Max</span> vs <span class="hl-red">Min</span> vs <span class="hl-green">Average</span> Pooling</h2>
      <p class="subtitle">Bandingkan sendiri bagaimana <strong>Max Pooling</strong>, <strong>Min Pooling</strong>, dan <strong>Average Pooling</strong> (<code>2&times;2</code>) meringkas angka <em>Feature Map</em> dan foto Elsa!</p>
      <div class="split-60-40" style="align-items:stretch; gap:14px;">
        <div class="card surface" style="padding:10px 13px; justify-content:space-between; align-items:stretch; gap:7px;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:5px; flex-wrap:wrap;">
            <div style="display:flex; gap:4px;">
              <button type="button" class="btn-ui" id="pool-btn-max" onclick="setS12View('demo'); setPoolMode('max')" style="padding:3.5px 8px; font-size:10.2px;">Max Pooling</button>
              <button type="button" class="btn-ui outline" id="pool-btn-min" onclick="setS12View('demo'); setPoolMode('min')" style="padding:3.5px 8px; font-size:10.2px;">Min Pooling</button>
              <button type="button" class="btn-ui outline" id="pool-btn-avg" onclick="setS12View('demo'); setPoolMode('avg')" style="padding:3.5px 8px; font-size:10.2px;">Avg Pooling</button>
            </div>
            <div style="display:flex; gap:4px;">
              <button type="button" class="btn-ui green" id="pool-play-btn" onclick="setS12View('demo'); togglePoolPlay()" style="padding:3.5px 7.5px; font-size:10.2px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="setS12View('demo'); stepPoolWin()" style="padding:3.5px 7.5px; font-size:10.2px;">&#9197; Next</button>
              <button type="button" class="btn-ui outline" id="s12-view-btn" onclick="toggleS12Video()" style="padding:3.5px 8px; font-size:10.2px; border-color:#C5221F; color:#C5221F;">&#9654; Video</button>
            </div>
          </div>
          <div id="s12-demo-wrap" style="display:flex; flex-direction:column; gap:7px; flex:1; justify-content:space-between;">
            <svg id="pool-svg" viewBox="0 0 540 166" style="width:100%; max-height:158px; display:block;"></svg>
            <div style="display:grid; grid-template-columns:86px 86px 1fr; gap:10px; align-items:center; background:#F8F9FA; border:1px solid #DADCE0; border-radius:10px; padding:7px 10px;">
              <div style="text-align:center;">
                <canvas id="pool-in-cv" width="104" height="104" style="width:74px; height:74px; border-radius:7px; border:1.5px solid #4285F4; display:block; margin:0 auto;"></canvas>
                <div style="font-family:var(--font-code); font-size:8.4px; color:#5F6368; margin-top:2px;">Sobel (26&times;26)</div>
              </div>
              <div style="text-align:center;">
                <canvas id="pool-out-cv" width="104" height="104" style="width:74px; height:74px; border-radius:7px; border:1.5px solid #34A853; display:block; margin:0 auto;"></canvas>
                <div id="pool-out-lbl" style="font-family:var(--font-code); font-size:8.4px; color:#137333; font-weight:700; margin-top:2px;">MaxPool (13&times;13)</div>
              </div>
              <div id="pool-elsa-info" style="font-size:11px; color:#202124; line-height:1.42;">
                <strong>Max Pooling (Default CNN):</strong> Menjaga garis tepi terang gaun Elsa tetap tajam meski resolusi turun 75%!
              </div>
            </div>
          </div>
          <div id="s12-vid-wrap" style="display:none; flex-direction:column; gap:6px; flex:1;">
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <span style="font-family:var(--font-title); font-size:10.8px; font-weight:700; color:#C5221F;">Video Ilustrasi Max vs Min vs Average Pooling:</span>
              <div style="display:flex; gap:4px;">
                <button type="button" class="btn-ui" id="s12-btn-local" onclick="setSlideVideo('s12','local','assets/P04/vid_pooling.webm','Qv_qrwZ-WpY','','https://www.youtube.com/watch?v=Qv_qrwZ-WpY')" style="padding:2.5px 8px; font-size:9.5px;">Animasi Elsa</button>
                <button type="button" class="btn-ui outline" id="s12-btn-yt" onclick="setSlideVideo('s12','yt','assets/P04/vid_pooling.webm','Qv_qrwZ-WpY','','https://www.youtube.com/watch?v=Qv_qrwZ-WpY')" style="padding:2.5px 8px; font-size:9.5px;">Visual YT (MaxPool)</button>
              </div>
            </div>
            <div id="s12-vid-box" style="width:100%; height:312px; border-radius:10px; overflow:hidden; background:#F8F9FA; border:1px solid #DADCE0; display:flex; align-items:center; justify-content:center;">
              <video src="assets/P04/vid_pooling.webm" controls autoplay loop muted playsinline style="width:100%; height:100%; object-fit:contain; display:block;"></video>
            </div>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card surface" style="padding:13px 15px; gap:7px; flex:1; justify-content:flex-start;">
            <div class="card-top-bar bar-blue"></div>
            <div class="card-title" style="font-size:14.5px;">Beda Max vs Min vs Average Pooling</div>
            <div class="card-body" style="font-size:11.9px; line-height:1.48;">
              <ul style="gap:5px;">
                <li><strong style="color:#1A73E8;">Max Pooling (<code>max</code>):</strong> Mengambil nilai <strong>tertinggi</strong> per <em>window</em> <code>2&times;2</code> &rarr; menangkap tepi &amp; pola paling kuat (paling umum dipakai di CNN).</li>
                <li><strong style="color:#C5221F;">Min Pooling (<code>min</code>):</strong> Mengambil nilai <strong>terendah</strong> per <code>2&times;2</code> &rarr; hanya mempertahankan area gelap / fitur nilai minimum (jarang di gambar terang).</li>
                <li><strong style="color:#137333;">Average Pooling (<code>mean</code>):</strong> Menghitung <strong>rata-rata</strong> 4 sel &rarr; menghaluskan <em>Feature Map</em> (meredam tepi tajam).</li>
              </ul>
            </div>
            <div class="mini-box" style="background:#F8F9FA; border-color:#DADCE0; font-size:11.1px; margin-top:auto;">
              <strong>Kenapa butuh Pooling jika sudah ada Stride=2?</strong> Pooling meringkas <em>Feature Map</em> <strong>tanpa tambahan weights</strong> dan membuat model tahan geseran 1 piksel.
            </div>
          </div>
          <div class="callout yellow" style="font-size:11.3px; padding:8px 11px;">
            <strong>Catatan GAP:</strong> Di <em>Classifier Head</em>, kita memakai <code>GAP</code> (<em>Global Average Pooling</em> 1 <em>Feature Map</em> &rarr; 1 angka rata-rata) agar hemat parameter dibanding <code>Flatten</code>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S13 · 1.8 PENGGABUNGAN SEMUA KOMPONEN -> ANATOMI CNN UTUH (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.8 Penggabungan Semua Komponen — Anatomi CNN Utuh" data-notes="Alokasi waktu: 1.5 menit. Slide Penggabungan Bab 1: rangkai semua komponen sederhana (Patch + Kernel + Stride/Padding -> Konvolusi + ReLU -> Feature Map -> MaxPooling) menjadi 2 bagian besar CNN: Base Model (Feature Extractor) dan Classifier Head. Tersedia tautan video animasi StatQuest di kanan bawah.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.8 &middot; PENGGABUNGAN SEMUA KOMPONEN</div>
      <h2>Gabungkan Semua &rarr; <span class="hl-green">Anatomi CNN Utuh</span></h2>
      <p class="subtitle">Semua komponen yang baru kita pelajari bergabung menjadi <strong>1 Conv Block</strong>, lalu diulang beberapa kali membentuk <strong>Base Model</strong> + <strong>Classifier Head</strong>.</p>
      <div style="display:flex; flex-direction:column; gap:12px; flex:1; min-height:0;">
        <div class="card surface" style="padding:12px 16px; gap:8px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#202124;">Resep 1 Conv Block (Gabungan Komponen Bab 1):</span>
            <span class="pill blue" style="font-size:9.8px; padding:2px 9px;">Diulang Bertahap</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr auto 1.1fr auto 1fr auto 1fr auto 1fr; gap:7px; align-items:center; font-size:11px; text-align:center;">
            <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:8px; padding:8px 6px;"><strong style="color:#1A73E8;">Patch 3&times;3</strong><br/>Area piksel</div>
            <span style="font-weight:800; color:#5F6368;">+</span>
            <div style="background:#E6F4EA; border:1px solid #A8DAB5; border-radius:8px; padding:8px 6px;"><strong style="color:#137333;">Kernel + Stride/Pad</strong><br/>Geser pencari pola</div>
            <span style="font-weight:800; color:#1A73E8;">&rarr;</span>
            <div style="background:#FEF7E0; border:1px solid #FDE293; border-radius:8px; padding:8px 6px;"><strong style="color:#B06000;">Conv2D + ReLU</strong><br/>Skor &amp; buang minus</div>
            <span style="font-weight:800; color:#1A73E8;">&rarr;</span>
            <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:8px; padding:8px 6px;"><strong style="color:#1A73E8;">Feature Map</strong><br/>Tumpukan matriks pola</div>
            <span style="font-weight:800; color:#137333;">&rarr;</span>
            <div style="background:#FCE8E6; border:1px solid #F6AEA9; border-radius:8px; padding:8px 6px;"><strong style="color:#C5221F;">MaxPooling 2&times;2</strong><br/>Ringkas ukuran &frac12;&times;</div>
          </div>
        </div>
        <div class="grid-2" style="align-items:stretch; flex:1;">
          <div class="card tint-blue" style="padding:16px 18px; gap:8px; justify-content:flex-start;">
            <div class="card-top-bar bar-blue"></div>
            <span class="pill blue" style="width:fit-content;">BAGIAN 1 &middot; BASE MODEL</span>
            <div class="card-title" style="font-size:16px; color:#1A73E8;">Feature Extractor (Susunan Conv + Pool)</div>
            <div class="card-body" style="font-size:12.6px; line-height:1.52;">
              &bull; <strong>Early Block:</strong> mengenali garis tepi &amp; warna dasar.<br/>
              &bull; <strong>Middle Block:</strong> merangkai garis menjadi tekstur baju &amp; rambut.<br/>
              &bull; <strong>Deep Block:</strong> menangkap bagian objek utuh (wajah, gaun, tubuh).
            </div>
          </div>
          <div class="card tint-green" style="padding:16px 18px; gap:8px; justify-content:flex-start;">
            <div class="card-top-bar bar-green"></div>
            <span class="pill green" style="width:fit-content;">BAGIAN 2 &middot; CLASSIFIER HEAD</span>
            <div class="card-title" style="font-size:16px; color:#137333;">Classifier Head (GAP + Dense Softmax)</div>
            <div class="card-body" style="font-size:12.6px; line-height:1.52;">
              &bull; <code>GAP</code> meringkas seluruh <em>Feature Map</em> menjadi 1 daftar angka fitur.<br/>
              &bull; <code>Dense(5, softmax)</code> (dari P02!) menghitung probabilitas 5 karakter Frozen: <em>Anna, Elsa, Christoph, Olaf, Sven</em>.
            </div>
          </div>
        </div>
        <div class="callout yellow" style="font-size:11.5px; padding:8px 12px; display:flex; justify-content:space-between; align-items:center; gap:8px;">
          <span><strong>Ingat Base vs Head Ini!</strong> Di Bab 3, kunci <em>Transfer Learning</em> adalah <strong>keep Base Model</strong> &amp; <strong>replace Classifier Head</strong>.</span>
          <div style="display:flex; gap:5px; flex-shrink:0;">
            <a href="https://www.youtube.com/watch?v=HGwBXDKFk9I" target="_blank" rel="noopener" style="background:#FCE8E6; color:#C5221F; border:1px solid #F6AEA9; border-radius:999px; padding:2px 8px; font-family:var(--font-title); font-size:9.3px; font-weight:700; text-decoration:none;">&#9654; StatQuest: CNN &#8599;</a>
            <a href="https://www.youtube.com/watch?v=f48O_v2FfhQ" target="_blank" rel="noopener" style="background:#FCE8E6; color:#C5221F; border:1px solid #F6AEA9; border-radius:999px; padding:2px 8px; font-family:var(--font-title); font-size:9.3px; font-weight:700; text-decoration:none;">&#9654; Steps of Deep CNN &#8599;</a>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S14 · 1.9 SIMULATOR #2 FULL CNN END-TO-END (TAHAP 1 -> 2 -> 3 -> 4 -> 5!)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-cnn-slide" data-title="1.9 Simulator #2 — Simulasi Full CNN (End-to-End Tahap 1–5)" data-notes="Alokasi waktu: 2.0 menit. Simulator Full CNN setara P02: klik ▶ Full 8 Tahap untuk menyaksikan CNN Klasik (101.829 param) melatih Anna, Elsa, Christoph, Olaf, dan Sven bergantian dari langkah awal (Mean Loss 1.61) hingga 5/5 foto contoh tepat, lengkap dengan Feature Map nyata, gelombang merah Backpropagation ke Kernel + Head, dan Kurva Mean Loss.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.9 &middot; SIMULASI FULL CNN (END-TO-END &middot; TAHAP 1&ndash;5)</div>
      <h2>Simulasi <span class="hl-blue">Full CNN</span>: Dari Foto ke <span class="hl-red">Backprop</span> (<span class="hl-green">Tahap 1&ndash;5</span>)</h2>

      <div class="sim-bar pdf-keep-ui" id="fcnn-ctrl" style="margin-bottom:6px; justify-content:space-between; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:11px; padding:4px 8px; gap:5px; flex-wrap:nowrap;">
        <div style="display:flex; align-items:center; gap:4px; flex-shrink:0;">
          <button type="button" class="btn-ui" id="fcnn-btn-full" onclick="playFcnnFull()" style="padding:3.5px 8.5px; font-size:9.8px; background:#1A73E8; border-color:#1A73E8;" title="Jalankan training penuh 8 langkah melewati semua 5 karakter bergantian!">&#9654; Full 8 Tahap</button>
          <button type="button" class="btn-ui" id="fcnn-btn-play" onclick="playFcnnSim()" style="padding:3.5px 8px; font-size:9.8px; background:#34A853; border-color:#34A853;" title="Jalankan 5 tahap pelan untuk 1 karakter yang dipilih">&#9654; 1 Foto</button>
          <button type="button" class="btn-ui outline" id="fcnn-btn-step" onclick="stepFcnnStage()" style="padding:3.5px 7px; font-size:9.6px; color:#137333; border-color:#A8DAB5;">&#9197; +1 Tahap</button>
          <button type="button" class="btn-ui outline" id="fcnn-btn-reset" onclick="resetFcnnSim()" style="padding:3.5px 6.5px; font-size:9.6px; color:#5F6368; border-color:#DADCE0;">&#8634; Reset</button>
        </div>
        <div id="fcnn-char-bar" style="display:flex; align-items:center; gap:3.5px; flex-shrink:0;"></div>
        <div style="display:flex; align-items:center; gap:5px; background:#FFFFFF; border:1px solid #DADCE0; border-radius:999px; padding:2.5px 8px; flex-shrink:0;">
          <strong style="font-family:var(--font-title); font-size:9.4px; color:#1A73E8; white-space:nowrap;">Latih:</strong>
          <input id="fcnn-ep-slider" type="range" min="1" max="8" step="1" value="8" oninput="onFcnnEpochSlide()" style="width:62px; accent-color:#1A73E8; cursor:pointer; margin:0;"/>
          <span id="fcnn-ep-pill" style="font-family:var(--font-code); font-size:9.3px; font-weight:700; color:#137333; min-width:98px; text-align:right;">T8/8 &middot; 5/5 &middot; 0.20</span>
        </div>
      </div>

      <div id="fcnn-stage-wrap" style="position:relative; flex:1; min-height:0; display:flex; flex-direction:column; justify-content:space-between; background:#FFFFFF; border:1.5px solid #C6DAFC; border-radius:15px; padding:6px 10px 6px; margin-bottom:6px; box-shadow:0 4px 16px rgba(66,133,244,0.07);">
        <canvas id="fcnn-motion-canvas" style="position:absolute; inset:0; width:100%; height:100%; pointer-events:none; z-index:25;"></canvas>
        <div style="flex:1; min-height:0; display:flex; align-items:center; justify-content:center;">
          <svg id="fcnn-svg" viewBox="0 0 1050 284" style="width:100%; height:100%; max-height:284px; display:block;"></svg>
        </div>
        <div id="fcnn-narration" style="font-size:10.2px; color:#202124; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:8px; padding:4px 10px; line-height:1.32; display:flex; align-items:center; justify-content:space-between; gap:10px;">
          <span id="fcnn-narr-txt"></span>
          <span id="fcnn-narr-meta" style="font-family:var(--font-code); font-size:9.3px; font-weight:700; color:#5F6368; white-space:nowrap;">Total Param CNN: {_id_int(e2['cnn_klasik_total_params'])}</span>
        </div>
      </div>

      <div style="display:grid; grid-template-columns:repeat(5, 1fr); gap:7px; flex:0 0 auto;">
        <div id="fcnn-card-1" class="card surface sync-card fcnn-stage-card" onclick="jumpFcnnStage(1)" style="padding:5.5px 8px; gap:1.5px;">
          <div class="card-top-bar bar-blue"></div>
          <div class="card-title" style="font-size:10.7px; color:#1A73E8;">1. Input Foto</div>
          <div style="font-size:9.6px; color:#3C4043; line-height:1.28;">Foto <code>224&times;224&times;3</code> masuk utuh 2D (nilai <code>0.0&ndash;1.0</code>).</div>
        </div>
        <div id="fcnn-card-2" class="card tint-blue sync-card fcnn-stage-card" onclick="jumpFcnnStage(2)" style="padding:5.5px 8px; gap:1.5px;">
          <div class="card-top-bar bar-blue"></div>
          <div class="card-title" style="font-size:10.7px; color:#1A73E8;">2. Conv2D + Pool</div>
          <div style="font-size:9.6px; color:#3C4043; line-height:1.28;">3 blok <strong>Kernel 3&times;3 + ReLU + MaxPool</strong> ekstrak <em>Feature Map</em>.</div>
        </div>
        <div id="fcnn-card-3" class="card tint-yellow sync-card fcnn-stage-card" onclick="jumpFcnnStage(3)" style="padding:5.5px 8px; gap:1.5px;">
          <div class="card-top-bar bar-yellow"></div>
          <div class="card-title" style="font-size:10.7px; color:#B06000;">3. GAP &rarr; Dense</div>
          <div style="font-size:9.6px; color:#3C4043; line-height:1.28;"><strong>128 Feature Maps</strong> diringkas ke <code>Dense(64)</code> lalu <strong>5 logits</strong> kelas.</div>
        </div>
        <div id="fcnn-card-4" class="card tint-green sync-card fcnn-stage-card" onclick="jumpFcnnStage(4)" style="padding:5.5px 8px; gap:1.5px;">
          <div class="card-top-bar bar-green"></div>
          <div class="card-title" style="font-size:10.7px; color:#137333;">4. Softmax &amp; Argmax</div>
          <div style="font-size:9.6px; color:#3C4043; line-height:1.28;"><strong>Softmax</strong> ubah skor jadi probabilitas (<code>100%</code>) &rarr; <strong>Argmax</strong>.</div>
        </div>
        <div id="fcnn-card-5" class="card tint-red sync-card fcnn-stage-card" onclick="jumpFcnnStage(5)" style="padding:5.5px 8px; gap:1.5px;">
          <div class="card-top-bar bar-red"></div>
          <div class="card-title" style="font-size:10.7px; color:#C5221F;">5. Loss &amp; Backprop</div>
          <div style="font-size:9.6px; color:#3C4043; line-height:1.28;"><strong>Loss</strong> koreksi balik <strong>Kernel &amp; Head</strong> di 5 foto!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S15 · 1.10 BATAS CNN DARI NOL (1.5m)
    # =========================================================================
    scr_tr_end = scr["train_acc"][-1]
    scr_loss_end = scr["val_loss"][-1]
    slides.append(f"""
    <section class="slide" data-title="1.10 Batas CNN from Scratch di Data Kecil" data-notes="Alokasi waktu: 1.5 menit. Tutup Bab 1 dengan bukti nyata 02_cnn_scratch_limit.png: CNN yang dilatih from scratch (random weights) pada {sp['train']} foto latih mengalami Underfitting (Val Acc {scr['final_val_acc']}%). Solusinya ada di Bab 2: Pretrained CNN.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.10 &middot; PENUTUP BAB 1</div>
      <h2>CNN from Scratch pada <code>{sp['train']}</code> Foto: <span class="hl-red">Mentok di {scr['final_val_acc']}%</span></h2>
      <div class="split-60-40" style="align-items:stretch;">
        <div class="img-box" style="padding:10px;">
          <img src="assets/P04/02_cnn_scratch_limit.png" alt="Kurva CNN from Scratch"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card tint-red" style="padding:13px 16px; gap:6px;">
            <div class="card-top-bar bar-red"></div>
            <div class="card-title" style="font-size:14.5px;">Kenapa Masih Rendah?</div>
            <div class="card-body" style="font-size:12.4px; line-height:1.48;">
              Pada 5 foto contoh tadi CNN bisa menghafal, namun saat diuji ke foto baru dari <code>{sp['train']}</code> foto latih, <em>random weights</em>-nya tidak cukup belajar membedakan 5 tokoh (<em>Underfitting</em>).
            </div>
          </div>
          <div class="kpi-strip" style="grid-template-columns:repeat(3,1fr); gap:8px;">
            <div class="kpi-mini" style="padding:8px;"><div class="k-num" style="font-size:17px; color:#1A73E8;">{scr_tr_end}%</div><div class="k-lbl">Train Acc</div></div>
            <div class="kpi-mini" style="padding:8px;"><div class="k-num" style="font-size:17px; color:#C5221F;">{scr['final_val_acc']}%</div><div class="k-lbl">Val Acc</div></div>
            <div class="kpi-mini" style="padding:8px;"><div class="k-num" style="font-size:17px; color:#B06000;">{scr_loss_end:.2f}</div><div class="k-lbl">Val Loss</div></div>
          </div>
          <div class="card tint-green" style="padding:13px 16px; gap:6px;">
            <div class="card-top-bar bar-green"></div>
            <div class="card-title" style="font-size:14.5px;">Jembatan ke Bab 2 &rarr;</div>
            <div class="card-body" style="font-size:12.4px; line-height:1.48;">
              Cara kerja CNN sudah tepat, hanya bobotnya yang masih kosong. Bagaimana jika kita memakai <strong>CNN yang bobotnya sudah terlatih di jutaan foto</strong>?
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S16 · DIVIDER BAB 2 (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-red",
            kicker="BAB 2 DARI 4 &middot; PRETRAINED WEIGHTS (9,0 MENIT)",
            title="Mengenal Pretrained CNN &amp; ImageNet",
            description="Memanfaatkan pretrained weights CNN yang sudah terlatih di lebih dari 1 juta foto umum ImageNet sebelum disesuaikan ke 5 karakter Frozen.",
            chips=[
                ("1", "ImageNet &amp; MobileNetV2", f"&gt;1 juta foto &middot; model ringan {pre['base_size_mb']} MB"),
                ("2", "Feature Map Layers", "Tepi tajam di Early Layer &rarr; bentuk utuh di Final Layer"),
                ("3", "Zero-Shot Inference", "Mengapa prediksi langsung meleset di 1.000 kelas"),
            ],
            footer_label=footer,
            data_title="Bab 2 — Mengenal Pretrained CNN &amp; ImageNet",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 2 (9.0 menit): berkenalan dengan Pretrained CNN (MobileNetV2 pretrained ImageNet) dan uji Zero-Shot.",
        )
    )

    # =========================================================================
    # S17 · 2.1 APA ITU PRETRAINED CNN & IMAGENET? (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.1 Apa Itu Pretrained CNN &amp; ImageNet?" data-notes="Alokasi waktu: 2.0 menit. Jelaskan dengan bahasa sederhana: ImageNet berisi lebih dari 1 juta foto umum; Pretrained Weights artinya kernel weights sudah matang terlatih di sana. MobileNetV2 dipilih karena ringan (~8.6 MB) untuk Colab.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.1 &middot; PRETRAINED WEIGHTS</div>
      <h2>Apa Itu <span class="hl-red">Pretrained CNN</span> &amp; ImageNet?</h2>
      <p class="subtitle">Daripada melatih <em>kernel weights</em> dari angka acak, kita bisa mengunduh <strong><em>Pretrained Weights</em></strong> yang sudah matang belajar dari dataset raksasa bernama <strong>ImageNet</strong>.</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card surface" style="padding:14px 16px; gap:8px;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red">1. GURU BESAR: IMAGENET</span>
          <div class="big-num" style="color:#C5221F; font-size:28px;">&gt; 1 Juta Foto</div>
          <div class="card-body" style="font-size:12.6px; line-height:1.5;">
            Kumpulan jutaan foto nyata berisi <strong>1.000 kategori benda</strong> (hewan, baju, mainan, kendaraan, wajah, dll.). Dari sini CNN belajar mengenali garis, tekstur, dan bentuk benda secara umum.
          </div>
        </div>
        <div class="card surface" style="padding:14px 16px; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue">2. PRETRAINED WEIGHTS</span>
          <div class="card-title" style="font-size:15px; margin-top:4px;"><code>weights="imagenet"</code></div>
          <div class="card-body" style="font-size:12.6px; line-height:1.5;">
            <ul>
              <li><code>weights=None</code> &rarr; <em>random weights</em> (From Scratch, butuh ribuan foto).</li>
              <li><code>weights="imagenet"</code> &rarr; memakai <em>pretrained weights</em> yang sudah terlatih, jadi fitur CNN langsung peka terhadap bentuk foto Frozen!</li>
            </ul>
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green">3. CNN RINGAN PROYEK KITA</span>
          <div class="card-title" style="font-size:15px; margin-top:4px;">MobileNetV2 (Keluarga CNN)</div>
          <div class="card-body" style="font-size:12.6px; line-height:1.5;">
            Kita memakai satu model CNN ringan yang cepat berjalan di Google Colab meski tanpa GPU besar, tetapi tetap akurat:
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; font-size:11.6px; margin-top:auto;">
            &bull; Ukuran sangat ringan: <strong>{pre['base_size_mb']} MB</strong><br/>
            &bull; Total layer Base Model: <strong>{pre['base_layers']} layers</strong><br/>
            &bull; Tersedia langsung di <strong>Keras</strong> (gratis &amp; offline-ready)
          </div>
        </div>
      </div>
      <div class="callout" style="margin-top:12px;">
        <strong>Bukti Langsung:</strong> Apakah <em>weights</em> dari foto umum ImageNet benar-benar bisa membaca gambar figurin Frozen? Mari intip hasilnya di Simulator #3!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S18 · 2.2 SIMULATOR #3: FEATURE MAP PRETRAINED CNN (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-fmap-slide" data-title="2.2 Simulator #3 — Isi Feature Map Pretrained CNN" data-notes="Alokasi waktu: 2.5 menit. Tunjukkan di Simulator #3 bagaimana Pretrained CNN memproses foto Frozen dari Early Layer (garis tepi tajam) hingga Final Layer (konsep utuh figurin) — tanpa perlu pusing menghafal nama internal layer Keras.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.2 &middot; SIMULATOR #3 INTERAKTIF</div>
      <h2>Mengintip Isi <span class="hl-red">Pretrained CNN</span> di 4 Kedalaman</h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:flex-start;">
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368;">1. PILIH KARAKTER FROZEN:</div>
          {_ds_chips("fm", "setFmChar", "elsa")}
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368; margin-top:4px;">2. PILIH KEDALAMAN LAYER:</div>
          <div style="display:flex; flex-direction:column; gap:6px; flex:1;" id="fm-depth-cards">
            <div class="card surface sync-card" id="sc-fm-d1" onclick="setFmDepth('d1')" style="padding:8px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-blue"></div>
              <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#1A73E8;">Early Layer &middot; Garis &amp; Tepi (112&times;112)</div>
              <div style="font-size:11px; color:#3C4043;">Menangkap garis batas tubuh &amp; kontras warna figurin dengan jelas.</div>
            </div>
            <div class="card surface sync-card" id="sc-fm-d2" onclick="setFmDepth('d2')" style="padding:8px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-yellow"></div>
              <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#B06000;">Middle Layer &middot; Tekstur &amp; Lekuk (28&times;28)</div>
              <div style="font-size:11px; color:#3C4043;">Menggabungkan garis menjadi pola kain gaun, rambut, &amp; permukaan.</div>
            </div>
            <div class="card surface sync-card" id="sc-fm-d3" onclick="setFmDepth('d3')" style="padding:8px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-red"></div>
              <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#C5221F;">Deep Layer &middot; Bagian Figurin (14&times;14)</div>
              <div style="font-size:11px; color:#3C4043;">Aktivasi fokus menyala di area figurin utama; latar tembok meredup.</div>
            </div>
            <div class="card surface sync-card" id="sc-fm-d4" onclick="setFmDepth('d4')" style="padding:8px 11px; gap:2px; cursor:pointer;">
              <div class="card-top-bar bar-green"></div>
              <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#137333;">Final Layer &middot; Ringkasan Fitur (7&times;7)</div>
              <div style="font-size:11px; color:#3C4043;"><em>Feature Map</em> abstrak paling kaya yang siap masuk ke <em>Classifier Head</em>.</div>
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
            <span id="fm-badge" class="pill blue" style="font-size:10px; padding:3px 9px;">Elsa &middot; Early Layer</span>
          </div>
          <div style="display:grid; grid-template-columns:168px 1fr; gap:12px; align-items:stretch; flex:1; min-height:0;">
            <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; gap:7px; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:10px;">
              <div style="font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#202124;">Foto Input (224&times;224)</div>
              <img id="fm-src-img" src="assets/P04/thumb_elsa.jpg" alt="Input" style="width:142px; height:142px; object-fit:cover; border-radius:9px; border:1.5px solid #4285F4;"/>
              <div id="fm-meta-txt" style="font-family:var(--font-code); font-size:9.6px; color:#5F6368; text-align:center;">Pretrained ImageNet<br/>(Belum dilatih ke Frozen)</div>
            </div>
            <div style="display:flex; flex-direction:column; align-items:center; gap:5px; background:#FFF; border:1.5px solid #C6DAFC; border-radius:11px; padding:8px 10px; justify-content:space-between;">
              <div style="font-family:var(--font-title); font-size:10.6px; font-weight:700; color:#1A73E8;">Contoh 4 Feature Map Aktif</div>
              <img id="fm-grid-img" src="assets/P04/fmap_elsa_d1.png" alt="Feature Map Nyata" style="max-height:252px; width:auto; object-fit:contain; border-radius:7px;"/>
              <div id="fm-interp-txt" style="font-size:10.8px; color:#3C4043; background:#F8F9FA; border-radius:6px; padding:5px 8px; width:100%; text-align:center;">Tepi &amp; bentuk Elsa langsung tampak jelas bahkan sebelum dilatih ke Frozen!</div>
            </div>
          </div>
          <div class="kpi-strip" style="grid-template-columns:repeat(3,1fr);">
            <div class="kpi-mini"><div class="k-num" id="fm-k-shape" style="font-size:14px;">112&times;112&times;32</div><div class="k-lbl">Ukuran Peta</div></div>
            <div class="kpi-mini"><div class="k-num" id="fm-k-mean" style="font-size:14px; color:#137333;">{pre['feature_maps']['by_char']['elsa']['d1']['mean_act']}</div><div class="k-lbl">Rata-rata Nilai</div></div>
            <div class="kpi-mini"><div class="k-num" id="fm-k-zero" style="font-size:14px; color:#B06000;">{pre['feature_maps']['by_char']['elsa']['d1']['zero_pct']}%</div><div class="k-lbl">Sel Bernilai 0</div></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S19 · 2.3 SIMULATOR #4: UJI LANGSUNG SEBELUM DILATIH (ZERO-SHOT) (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-zs-slide" data-title="2.3 Simulator #4 — Uji Langsung (Zero-Shot)" data-notes="Alokasi waktu: 2.5 menit. Tunjukkan di Simulator #4 apa yang terjadi kalau model ImageNet langsung menebak foto Frozen (polos dan latar ramai): prediksinya meleset bukan karena Base Model rusak, melainkan karena Old Classifier Head masih hafal 1.000 benda umum ImageNet.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.3 &middot; SIMULATOR #4 INTERAKTIF</div>
      <h2>Uji Langsung (Zero-Shot): <span class="hl-red">Kenapa Tebakannya Meleset?</span></h2>
      <p class="subtitle">Apa yang keluar jika <em>Pretrained CNN</em> langsung disuruh menebak foto Frozen tanpa dilatih ulang dulu?</p>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:flex-start;">
          <div style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#5F6368;">1. PILIH FOTO POLOS ATAU LATAR RAMAI:</div>
          {_ds_chips("zs", "setZsChar", "christoph")}
          <div style="display:flex; gap:7px;">
            <button type="button" class="btn-ui outline" id="zs-btn-elsa_ramai" onclick="setZsChar('elsa_ramai')" style="flex:1; padding:6px 8px; font-size:11px;">Elsa (Latar Ramai)</button>
            <button type="button" class="btn-ui outline" id="zs-btn-olaf_ramai" onclick="setZsChar('olaf_ramai')" style="flex:1; padding:6px 8px; font-size:11px;">Olaf (Latar Ramai)</button>
          </div>
          <div class="card tint-yellow" style="padding:11px 14px; gap:5px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#B06000;">Penyebab Sebenarnya</div>
            <div style="font-size:12px; color:#3C4043; line-height:1.45;">
              Di dalam <strong>1.000 nama kelas bawaan ImageNet</strong> tidak pernah ada nama <code>anna</code>, <code>elsa</code>, <code>christoph</code>, <code>olaf</code>, atau <code>sven</code>. Pada latar ramai, benda rak di belakang juga ikut tertebak!
            </div>
          </div>
          <div class="card tint-green" style="padding:11px 14px; gap:5px; flex:1; justify-content:center;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333;">Jadi Apa yang Harus Kita Lakukan?</div>
            <div style="font-size:12px; color:#3C4043; line-height:1.45;">
              <strong>Simpan <em>Base Model</em>-nya</strong> (karena sudah pintar melihat tepi &amp; bentuk di Slide 18), dan <strong>ganti <em>Classifier Head</em>-nya saja</strong> menjadi 5 karakter Frozen!
            </div>
          </div>
        </div>
        <div class="card surface" style="padding:13px 16px; gap:10px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span id="zs-title" style="font-family:var(--font-title); font-size:14.2px; font-weight:700; color:#202124;">Foto Asli: Christoph (Polos)</span>
            <span id="zs-cond-pill" class="pill red" style="font-size:10px; padding:2px 9px;">1.000 Kelas ImageNet</span>
          </div>
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:6px 10px; font-family:var(--font-code); font-size:10px; color:#3C4043; text-align:center;">
            Foto <code>224&times;224</code> &rarr; Base ImageNet (Bagus) &rarr; <strong style="color:#C5221F;">Old Classifier Head (1.000 Kelas)</strong> &rarr; Prediksi
          </div>
          <div style="display:grid; grid-template-columns:162px 1fr; gap:15px; align-items:center; flex:1;">
            <img id="zs-img" src="assets/P04/thumb_christoph.jpg" alt="Zero-shot" style="width:158px; height:186px; object-fit:cover; border-radius:12px; border:2px solid #EA4335;"/>
            <div style="display:flex; flex-direction:column; gap:9px;">
              <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#5F6368;">3 TEBAKAN TERATAS MODEL BAWAAN:</div>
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
    # S20 · 2.4 TANYA-JAWAB #2 (1.5m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa3",
            qa_num=2,
            kicker="BAB 2 &middot; TANYA-JAWAB #2",
            title_html='Cek Paham: Label Meleset, <span class="hl-red">Dibuang Semua?</span>',
            question_html="Saat menguji foto Frozen secara langsung (<em>Zero-Shot</em>), model ImageNet menebak benda lain. Apa tindakan paling tepat?",
            choices=[
                "A. Membuang seluruh model ImageNet dan melatih CNN baru From Scratch",
                "B. Menyimpan Base Model Pretrained CNN dan mengganti Classifier Head-nya menjadi 5 kelas Frozen",
                "C. Mengubah nama karakter Frozen di folder data mengikuti nama label ImageNet",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B.</strong> <em>Base Model</em> (<em>Early</em>–<em>Middle Layers</em>) sangat berharga karena sudah terlatih mengenali garis, tekstur, dan bentuk. Cukup ganti <em>Classifier Head</em> di ujungnya!",
            vis_q_html="""
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124; margin-bottom:6px;">Bagian Mana yang Perlu Diganti?</div>
              <div style="display:flex; flex-direction:column; gap:6px;">
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.5px; padding:6px 9px;"><strong>Base Model (Feature Extractor):</strong> sudah mengenali garis, tekstur, &amp; bentuk dari &gt;1 juta foto</div>
                <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11.5px; padding:6px 9px;"><strong>Old Classifier Head (1.000 Kelas):</strong> cuma tahu benda ImageNet, belum kenal Frozen!</div>
              </div>
            """,
            vis_a_html="""
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333; margin-bottom:6px;">&#10003; Prinsip Inti Transfer Learning</div>
              <div class="mini-box" style="text-align:left; font-size:11.8px; line-height:1.45; background:#E6F4EA; border-color:#A8DAB5; padding:7px 10px;">
                &bull; <strong>Keep Base Model:</strong> tidak perlu belajar tepi &amp; tekstur dari awal lagi.<br/>
                &bull; <strong>Replace Head:</strong> pasang 5 output baru khusus <em>Anna, Elsa, Christoph, Olaf, &amp; Sven</em>.
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.5 menit. Pastikan peserta memahami bahwa fitur bawaan ImageNet justru alasan utama memakai Transfer Learning: Keep Base Model, Replace Classifier Head.",
            bar_color="red",
            data_title="Tanya-Jawab #2 — Keep Base Model, Replace Classifier Head",
            keep_vis_q=True,
        )
    )

    # =========================================================================
    # S21 · DIVIDER BAB 3 (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-green",
            kicker="BAB 3 DARI 4 &middot; TRANSFER LEARNING (12,0 MENIT)",
            title="Transfer Learning: Frozen Base &amp; New Head",
            description="Mempertahankan pengetahuan visual Pretrained Base Model dan mengganti Classifier Head-nya khusus untuk mengenali 5 karakter Frozen.",
            chips=[
                ("1", "3 Langkah Inti", "Remove Old Head &rarr; Freeze Base &rarr; New Head"),
                ("2", "Simulasi Rakit Model", f"Hanya {_id_int(fe['trainable_params'])} Head weights yang dilatih"),
                ("3", "2 Tahap Pelatihan", "Feature Extraction &rarr; Fine-Tuning halus"),
                ("4", "Bukti Akurasi Nyata", f"Scratch {scr['final_val_acc']}% &rarr; Transfer {fe['final_val_acc']}%"),
            ],
            footer_label=footer,
            data_title="Bab 3 — Transfer Learning: Frozen Base &amp; New Head",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 3 (12.0 menit): membahas Transfer Learning secara praktis, merakit Frozen Base + New Classifier Head, dan melihat lompatan akurasi.",
        )
    )

    # =========================================================================
    # S22 · 3.1 KONSEP INTI TRANSFER LEARNING (3 LANGKAH) (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.1 Konsep Inti Transfer Learning (3 Langkah)" data-notes="Alokasi waktu: 1.5 menit. Jelaskan definisi Transfer Learning dan 3 langkah sederhananya: (1) Remove Old Head dengan include_top=False, (2) Freeze Base Model dengan base_model.trainable=False, (3) Attach New Classifier Head GAP -> Dropout -> Dense(5).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.1 &middot; KONSEP INTI</div>
      <h2>Apa Itu <span class="hl-green">Transfer Learning</span>? (3 Langkah Inti)</h2>
      <p class="subtitle"><strong>Transfer Learning</strong> berarti memakai pengetahuan visual dari model yang sudah terlatih di jutaan foto untuk menyelesaikan tugas baru kita yang datanya kecil.</p>
      <div class="grid-3" style="align-items:stretch;">
        <div class="card tint-yellow" style="padding:16px 17px; gap:8px; justify-content:flex-start;">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow" style="width:fit-content;">LANGKAH 1</span>
          <div class="card-title" style="font-size:16px;">Remove Old Classifier Head</div>
          <div class="card-body" style="font-size:12.8px; line-height:1.5;">
            Muat MobileNetV2 dengan <code>include_top=False</code>. Artinya kita melepas layer prediksi 1.000 kelas ImageNet, dan hanya mengambil <strong>Base Model (Feature Extractor)</strong>-nya saja.
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#FDE293; font-family:var(--font-code); font-size:10.8px; margin-top:auto;">include_top=False &rarr; Base Model</div>
        </div>
        <div class="card tint-blue" style="padding:16px 17px; gap:8px; justify-content:flex-start;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="width:fit-content;">LANGKAH 2</span>
          <div class="card-title" style="font-size:16px;">Freeze Base Model (<code>trainable=False</code>)</div>
          <div class="card-body" style="font-size:12.8px; line-height:1.5;">
            Kunci (<em>freeze</em>) semua <em>weights</em> di dalam <em>Base Model</em> agar pengetahuan garis, warna, dan bentuk dari jutaan foto tidak rusak saat training awal.
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#C6DAFC; font-family:var(--font-code); font-size:10.8px; margin-top:auto;">&#128274; {_id_int(fe['frozen_params'])} weights aman (Frozen)</div>
        </div>
        <div class="card tint-green" style="padding:16px 17px; gap:8px; justify-content:flex-start;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="width:fit-content;">LANGKAH 3</span>
          <div class="card-title" style="font-size:16px;">Attach New Classifier Head (5 Kelas)</div>
          <div class="card-body" style="font-size:12.4px; line-height:1.48;">
            Pasang 3 layer ringkas di ujungnya:<br/>
            1. <code>GlobalAveragePooling2D</code> (ringkas fitur jadi 1.280 angka, lebih hemat dari Flatten)<br/>
            2. <code>Dropout(0.25)</code> (matikan acak 25% koneksi agar tidak overfitting)<br/>
            3. <code>Dense(5, "softmax")</code> (probabilitas 5 tokoh, total 100%)
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; font-family:var(--font-code); font-size:10.8px; margin-top:auto;">&#9998; Cuma {_id_int(fe['trainable_params'])} trainable params</div>
        </div>
      </div>
      <div class="callout green" style="margin-top:12px;">
        <strong>Hasilnya:</strong> Dari jutaan parameter di dalam model, kita cukup melatih <strong>{_id_int(fe['trainable_params'])} parameters saja</strong> di bagian <em>Classifier Head</em> &mdash; super cepat dan aman dari overfitting!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S23 · 3.2 SIMULATOR #5 MERAKIT MODEL TRANSFER LEARNING (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-surg-slide" data-title="3.2 Simulator #5 — Rakit Frozen Base + New Head" data-notes="Alokasi waktu: 2.5 menit. Jalankan simulasi 4 tahap merakit model Transfer Learning: (1) Model utuh ImageNet -> (2) Remove Old Head -> (3) Freeze Base Model -> (4) Attach New Classifier Head 5 kelas Frozen (hanya 6.405 trainable parameters).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.2 &middot; SIMULATOR #5 INTERAKTIF</div>
      <h2>Simulasi Merakit Model: <span class="hl-green">Frozen Base + New Head</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-sg-0" onclick="setSurgStep(0)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#C5221F;">Tahap 1: Full ImageNet Model</div>
            <div style="font-size:11px; color:#3C4043;"><code>include_top=True</code> &rarr; ujungnya masih 1.000 kelas umum.</div>
          </div>
          <div class="card surface sync-card" id="sc-sg-1" onclick="setSurgStep(1)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#B06000;">Tahap 2: Remove Old Head</div>
            <div style="font-size:11px; color:#3C4043;"><code>include_top=False</code> &rarr; hanya menyisakan Base Model Feature Extractor.</div>
          </div>
          <div class="card surface sync-card" id="sc-sg-2" onclick="setSurgStep(2)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#1A73E8;">Tahap 3: Freeze Base Model (&#128274;)</div>
            <div style="font-size:11px; color:#3C4043;"><code>base.trainable=False</code> &rarr; ImageNet weights terkunci aman.</div>
          </div>
          <div class="card surface sync-card" id="sc-sg-3" onclick="setSurgStep(3)" style="padding:9px 12px; gap:2px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#137333;">Tahap 4: Attach New Head (5 Kelas)</div>
            <div style="font-size:11px; color:#3C4043;">Cuma <strong>{_id_int(fe['trainable_params'])} params</strong> di Head yang perlu dilatih!</div>
          </div>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div style="display:flex; gap:6px;">
              <button type="button" class="btn-ui green" id="sg-play-btn" onclick="toggleSurgPlay()" style="padding:5px 11px; font-size:11.5px;">&#9654; Play</button>
              <button type="button" class="btn-ui outline" onclick="stepSurg()" style="padding:5px 10px; font-size:11.5px;">&#9197; Next</button>
              <button type="button" class="btn-ui outline" onclick="resetSurg()" style="padding:5px 10px; font-size:11.5px;">&#8634; Reset</button>
            </div>
            <span id="sg-pill" class="pill green" style="font-size:10px; padding:3px 9px;">Tahap 4/4 &middot; Siap Latih</span>
          </div>
          <div id="sg-diagram" style="flex:1; background:#FFF; border:1px solid #DADCE0; border-radius:11px; padding:12px 13px; display:flex; flex-direction:column; justify-content:space-between; gap:10px;">
            <div style="display:flex; justify-content:space-between; align-items:center; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:8px; padding:6px 10px; font-family:var(--font-code); font-size:9.8px; color:#3C4043;">
              <span>Alur: <strong style="color:#1A73E8;">Foto (224&times;224)</strong> &rarr; Base Model &rarr; <strong id="sg-out-dim" style="color:#137333;">5 Kelas Frozen</strong></span>
              <span id="sg-step-badge" style="color:#137333; font-weight:700;">Siap Latih ✓</span>
            </div>
            <div style="display:grid; grid-template-columns:76px 1.25fr 1fr; gap:10px; align-items:center; flex:1;">
              <div style="text-align:center;">
                <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:68px; height:68px; object-fit:cover; border-radius:9px; border:1.5px solid #4285F4;"/>
                <div style="font-family:var(--font-code); font-size:8.8px; color:#5F6368; margin-top:2px;">Input</div>
              </div>
              <div id="sg-base-box" style="border-radius:11px; padding:13px 12px; border:2px solid #4285F4; background:#E8F0FE; text-align:center; transition:all 0.25s;">
                <div id="sg-base-lock" style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#1A73E8;">&#128274; BASE MODEL (FROZEN)</div>
                <div style="font-family:var(--font-code); font-size:10px; color:#3C4043; margin-top:3px;">ImageNet Weights Locked</div>
              </div>
              <div id="sg-head-box" style="border-radius:11px; padding:11px 10px; border:2px solid #34A853; background:#E6F4EA; text-align:center; transition:all 0.25s;">
                <div id="sg-head-ttl" style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#137333;">&#10024; NEW CLASSIFIER HEAD (TRAINABLE)</div>
                <div id="sg-head-sub" style="font-family:var(--font-code); font-size:9.8px; color:#202124; margin-top:4px;">GAP &rarr; Dropout(0.25) &rarr; Dense(5)</div>
              </div>
            </div>
            <pre class="code" id="sg-code" style="font-size:10.5px; padding:8px 11px; margin:0;"></pre>
            <div id="sg-interp" class="callout green" style="font-size:11.2px; padding:7px 10px; margin:0;">
              <strong>Siap Dilatih:</strong> Hanya <code>{_id_int(fe['trainable_params'])}</code> weights di <em>Classifier Head</em> baru yang belajar!
            </div>
          </div>
          <div class="kpi-strip" style="grid-template-columns:repeat(3,1fr);">
            <div class="kpi-mini"><div class="k-num" id="sg-k-tot" style="font-size:15px;">{_id_int(fe['total_params'])}</div><div class="k-lbl">Total Params</div></div>
            <div class="kpi-mini"><div class="k-num" id="sg-k-frz" style="font-size:15px; color:#5F6368;">{_id_int(fe['frozen_params'])}</div><div class="k-lbl">Frozen Weights &#128274;</div></div>
            <div class="kpi-mini"><div class="k-num" id="sg-k-trn" style="font-size:15px; color:#137333;">{_id_int(fe['trainable_params'])}</div><div class="k-lbl">Trainable Weights &#9998;</div></div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S24 · 3.3 DUA CARA MELATIH: FEATURE EXTRACTION VS FINE-TUNING (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.3 Feature Extraction vs Fine-Tuning" data-notes="Alokasi waktu: 2.5 menit. Jelaskan dengan sederhana perbedaan dua tahap Transfer Learning: Tahap 1 Feature Extraction (Frozen Base total, latih Classifier Head saja — ini yang langsung kita praktikkan di Hands-On hari ini) dan Tahap 2 Fine-Tuning (unfreeze Top Layers dengan Learning Rate sangat kecil agar makin presisi — dipraktikkan penuh di P07).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.3 &middot; STRATEGI DUA TAHAP</div>
      <h2>Dua Tahap Transfer Learning: <span class="hl-blue">Feature Extraction</span> &rarr; <span class="hl-green">Fine-Tuning</span></h2>
      <p class="subtitle">Dalam praktik Transfer Learning, kita selalu memulai dari cara yang paling aman (<strong>Tahap 1</strong>), lalu boleh dilanjutkan ke penyesuaian halus (<strong>Tahap 2</strong>).</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-blue" style="padding:15px 18px; gap:10px; display:flex; flex-direction:column;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue">TAHAP 1 &middot; WAJIB PERTAMA</span>
            <span style="font-family:var(--font-code); font-size:11px; font-weight:700; color:#1A73E8;">Praktik Hands-On P04</span>
          </div>
          <div class="card-title" style="font-size:18px;">Feature Extraction (Frozen Base)</div>
          <div class="card-body" style="font-size:12.8px; line-height:1.55;">
            <ul>
              <li><strong>Apa yang dilatih?</strong> Seluruh <em>Base Model</em> dikunci (<code>base.trainable = False</code>). Hanya <strong>New Classifier Head</strong> (<code>{_id_int(fe['trainable_params'])}</code> parameters) yang belajar.</li>
              <li><strong>Kenapa aman?</strong> <em>Classifier Head</em> yang awalnya masih <em>random</em> tidak akan merusak <em>pretrained weights</em> bawaan ImageNet.</li>
              <li><strong>Kecepatan:</strong> Sangat cepat dan langsung melonjakkan akurasi pada dataset kecil.</li>
            </ul>
          </div>
          <div class="callout" style="font-size:11.8px; padding:8px 11px; margin-top:auto;">
            <strong>Learning Rate standar:</strong> <code>1e-3</code> &middot; Ini yang langsung kita jalankan di notebook hari ini!
          </div>
        </div>
        <div class="card tint-green" style="padding:15px 18px; gap:10px; display:flex; flex-direction:column;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill green">TAHAP 2 &middot; LANJUTAN</span>
            <span style="font-family:var(--font-code); font-size:11px; font-weight:700; color:#137333;">Didalami Penuh di P07</span>
          </div>
          <div class="card-title" style="font-size:18px;">Fine-Tuning (Unfreeze Top Layers)</div>
          <div class="card-body" style="font-size:12.8px; line-height:1.55;">
            <ul>
              <li><strong>Apa yang dilatih?</strong> Setelah <em>Classifier Head</em> matang di Tahap 1, sebagian <em>Top Layers</em> Base Model boleh di-<em>unfreeze</em> supaya fitur detailnya makin cocok dengan figurin Frozen.</li>
              <li><strong>Aturan penting:</strong> Wajib memakai <em>Learning Rate</em> <strong>50&times; lebih kecil</strong> (mis. <code>2e-5</code> dibanding <code>1e-3</code>) agar <em>pretrained weights</em> ImageNet bergeser halus dan tidak rusak!</li>
            </ul>
          </div>
          <div class="callout green" style="font-size:11.8px; padding:8px 11px; margin-top:auto;">
            <strong>Kapan dipakai?</strong> Hanya setelah Tahap 1 stabil, bila ingin menyempurnakan akurasi lebih lanjut.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S25 · 3.4 SIMULATOR #6: BUKTI NYATA FROZEN V1 (3.5m)
    # =========================================================================
    ft_note = "akurasi naik lagi!" if ft["final_val_acc"] > fe["final_val_acc"] else f"bertahan {ft['final_val_acc']}% (di 23 foto val polos sudah 21/23 benar; efeknya terasa di data sulit P07)!"
    slides.append(f"""
    <section class="slide" id="sim-race-slide" data-title="3.4 Simulator #6 — Hasil Nyata CNN from Scratch vs Transfer Learning" data-notes="Alokasi waktu: 3.5 menit. Putar balapan kurva training nyata pada split sementara Frozen v1 (135 Train / 23 Val): bandingkan kurva CNN from Scratch ({scr['final_val_acc']}%) melawan Feature Extraction ({fe['final_val_acc']}%) dan Fine-Tuning ({ft['final_val_acc']}%).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.4 &middot; SIMULATOR #6 (HASIL EKSPERIMEN NYATA)</div>
      <h2>Bukti Nyata: <span class="hl-red">CNN from Scratch</span> vs <span class="hl-green">Transfer Learning</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card tint-red sync-card" id="sc-rc-scr" onclick="setRaceMode('scratch')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <strong style="font-size:12.5px; color:#C5221F;">1. CNN from Scratch</strong>
              <span class="pill red" style="font-size:10px; padding:1.5px 7px;">Val {scr['final_val_acc']}%</span>
            </div>
            <div style="font-size:11.4px; color:#3C4043;">Belajar dari <em>random weights</em> di <code>{sp['train']}</code> foto &rarr; akurasi masih tertahan rendah.</div>
          </div>
          <div class="card tint-blue sync-card" id="sc-rc-fe" onclick="setRaceMode('fe')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-blue"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <strong style="font-size:12.5px; color:#1A73E8;">2. Tahap 1: Feature Extraction</strong>
              <span class="pill blue" style="font-size:10px; padding:1.5px 7px;">Val {fe['final_val_acc']}%</span>
            </div>
            <div style="font-size:11.4px; color:#3C4043;"><em>Frozen Base</em> + latih <em>New Classifier Head</em> saja &rarr; langsung melejit!</div>
          </div>
          <div class="card tint-green sync-card" id="sc-rc-ft" onclick="setRaceMode('all')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="display:flex; justify-content:space-between; align-items:center;">
              <strong style="font-size:12.5px; color:#137333;">3. Tahap 2: Fine-Tuning</strong>
              <span class="pill green" style="font-size:10px; padding:1.5px 7px;">Val {ft['final_val_acc']}%</span>
            </div>
            <div style="font-size:11.4px; color:#3C4043;">Unfreeze sebagian <em>Top Layers</em> dengan LR kecil &rarr; {ft_note}</div>
          </div>
          <div class="callout" style="font-size:11.2px; padding:7px 10px;">
            <strong>Split Sementara P04:</strong> <code>{sp['train']}</code> Train / <code>{sp['val']}</code> Val. <strong>{sp['locked_test_p08']} Test</strong> tetap dikunci sampai P08.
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
            <span style="color:#EA4335;">&#9644; CNN from Scratch (Val {scr['final_val_acc']}%)</span>
            <span style="color:#1A73E8;">&#9644; Frozen Base (Val {fe['final_val_acc']}%)</span>
            <span style="color:#137333;">&#9644; Fine-Tuning (Val {ft['final_val_acc']}%)</span>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S26 · 3.5 TANYA-JAWAB #3 (1.5m)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa4",
            qa_num=3,
            kicker="BAB 3 &middot; TANYA-JAWAB #3",
            title_html='Cek Paham: <span class="hl-green">Feature Extraction</span> vs <span class="hl-green">Fine-Tuning</span>',
            question_html="Kenapa saat memulai Transfer Learning di dataset kecil, kita wajib menjalankan <strong>Feature Extraction</strong> (<em>Frozen Base</em>) dulu sebelum <strong>Fine-Tuning</strong>?",
            choices=[
                "A. Supaya Classifier Head baru belajar lebih dulu tanpa merusak pretrained weights di Base Model",
                "B. Karena Keras tidak mengizinkan kita melakukan unfreeze layer selamanya",
                "C. Supaya semua parameters di Base Model ikut berubah drastis sejak Epoch 1",
            ],
            correct_choice="A",
            answer_html="<strong>Jawaban: A.</strong> <em>Classifier Head</em> yang baru dipasang masih memiliki <em>random weights</em>. Jika Base Model ikut di-<em>unfreeze</em> di awal, gradien besar dari Head akan merusak <em>pretrained weights</em> ImageNet!",
            vis_q_html="""
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124; margin-bottom:6px;">Urutan Aman 2 Tahap</div>
              <div style="display:flex; flex-direction:column; gap:6px;">
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; font-size:11.5px; padding:6px 9px;"><strong>Tahap 1:</strong> &#128274; Freeze Base Model, latih Classifier Head dulu</div>
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.5px; padding:6px 9px;"><strong>Tahap 2:</strong> &#128275; Unfreeze sebagian Top Layers + LR sangat kecil</div>
              </div>
            """,
            vis_a_html="""
              <div style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#137333; margin-bottom:6px;">&#10003; Matangkan Classifier Head Dulu</div>
              <div class="mini-box" style="text-align:left; font-size:11.8px; line-height:1.45; background:#E6F4EA; border-color:#A8DAB5; padding:7px 10px;">
                Dengan mengunci (<em>freeze</em>) Base Model di Tahap 1, <em>Classifier Head</em> cepat belajar membedakan 5 karakter Frozen tanpa merusak <em>pretrained weights</em>.
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.5 menit. Tegaskan alasan praktis melakukan Freeze Base di Tahap 1 sebelum Fine-Tuning.",
            bar_color="green",
            data_title="Tanya-Jawab #3 — Urutan Transfer Learning",
            keep_vis_q=True,
        )
    )

    # =========================================================================
    # S27 · DIVIDER BAB 4 (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="BAB 4 DARI 4 &middot; PRAKTIK AMAN &amp; ALUR UTUH (7,5 MENIT)",
            title="Skala Input, BatchNorm &amp; Alur End-to-End",
            description="Dua pengaman krusial agar akurasi Transfer Learning tidak jatuh saat implementasi di kode, ditutup rangkuman alur penuh P04.",
            chips=[
                ("1", "Aturan Skala [-1, +1]", "preprocess_input vs [0, 1] vs [0, 255]"),
                ("2", "Menjaga BatchNorm", "Wajib panggil base_model(x, training=False)"),
                ("3", "Alur Utuh End-to-End", "5 tahap pipeline + status Test Set P08"),
            ],
            footer_label=footer,
            data_title="Bab 4 — Skala Input, BatchNorm &amp; Alur End-to-End",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 4 (7.5 menit): Skala Input, BatchNorm (training=False), dan Rangkuman Alur End-to-End sebelum Kuis dan Hands-On.",
        )
    )

    # =========================================================================
    # S28 · 4.1 SIMULATOR #7: ATURAN #1 PREPROCESS_INPUT [-1, +1] (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-prep-slide" data-title="4.1 Simulator #7 — Aturan #1 preprocess_input [-1, +1]" data-notes="Alokasi waktu: 2.5 menit. Demo langsung dampak skala angka piksel pada model terlatih: [-1, +1] benar ({prep['m11']['val_acc']}%), [0, +1] turun ({prep['01']['val_acc']}%), dan [0, 255] mentah anjlok ({prep['255']['val_acc']}%).">
      <div class="kicker">BAB 4 &middot; TAHAP 4.1 &middot; ATURAN WAJIB #1 (SIMULATOR #7)</div>
      <h2>Aturan #1: Samakan Skala Foto ke <span class="hl-red"><code>[-1, +1]</code></span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:15px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card tint-green sync-card" id="sc-pr-m11" onclick="setPrepMode('m11')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-green"></div>
            <div style="display:flex; justify-content:space-between;">
              <strong style="font-size:12.5px; color:#137333;">&#10003; Benar: <code>[-1, +1]</code></strong>
              <span class="pill green" style="font-size:10px; padding:1px 7px;">Val {prep['m11']['val_acc']}%</span>
            </div>
            <div style="font-size:11.2px; color:#3C4043;">Pembuat MobileNetV2 melatih semua kernel ImageNet memakai skala simetris terpusat di nol <code>[-1, +1]</code> (berbeda dari <code>[0, 1]</code> di P01).</div>
          </div>
          <div class="card tint-yellow sync-card" id="sc-pr-01" onclick="setPrepMode('01')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="display:flex; justify-content:space-between;">
              <strong style="font-size:12.5px; color:#B06000;">&#9888; Salah: <code>[0, +1]</code> (x / 255)</strong>
              <span class="pill yellow" style="font-size:10px; padding:1px 7px;">Val {prep['01']['val_acc']}%</span>
            </div>
            <div style="font-size:11.4px; color:#3C4043;">Skala tidak ada nilai minusnya sehingga akurasi ikut turun.</div>
          </div>
          <div class="card tint-red sync-card" id="sc-pr-255" onclick="setPrepMode('255')" style="padding:10px 13px; gap:3px; cursor:pointer;">
            <div class="card-top-bar bar-red"></div>
            <div style="display:flex; justify-content:space-between;">
              <strong style="font-size:12.5px; color:#C5221F;">&#10005; Fatal: Mentah <code>[0, 255]</code></strong>
              <span class="pill red" style="font-size:10px; padding:1px 7px;">Val {prep['255']['val_acc']}%</span>
            </div>
            <div style="font-size:11.4px; color:#3C4043;">Angka terlalu besar merusak pembacaan filter &rarr; tebakan kacau!</div>
          </div>
          <pre class="code" style="font-size:10.5px; padding:8px 11px; margin:0;">from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
x = preprocess_input(inputs)  # Wajib [-1, +1]!</pre>
        </div>
        <div class="card surface" style="padding:12px 15px; gap:9px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
            <span style="font-family:var(--font-title); font-size:13.5px; font-weight:700; color:#202124;">Uji Efek Skala pada Foto Elsa</span>
            <div style="display:flex; align-items:center; gap:6px;">
              <span id="pr-pill" class="pill green" style="font-size:10px; padding:2px 9px;">Skala: [-1, +1]</span>
              <button type="button" class="btn-ui outline" onclick="resetPrepSim()" style="padding:4px 9px; font-size:11px;">&#8634; Reset</button>
            </div>
          </div>
          <div class="kpi-strip" style="grid-template-columns:repeat(4,1fr);">
            <div class="kpi-mini"><div class="k-num" id="pr-k-min" style="font-size:15px;">{prep['m11']['elsa']['min']}</div><div class="k-lbl">Piksel Min</div></div>
            <div class="kpi-mini"><div class="k-num" id="pr-k-mean" style="font-size:15px;">{prep['m11']['elsa']['mean']}</div><div class="k-lbl">Rata-rata</div></div>
            <div class="kpi-mini"><div class="k-num" id="pr-k-max" style="font-size:15px;">{prep['m11']['elsa']['max']}</div><div class="k-lbl">Piksel Max</div></div>
            <div class="kpi-mini"><div class="k-num" id="pr-k-acc" style="font-size:15px; color:#137333;">{prep['m11']['val_acc']}%</div><div class="k-lbl">Val Acc</div></div>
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
    # S29 · 4.2 ATURAN #2: SELALU PASANG training=False PADA BADAN BEKU (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="4.2 Aturan #2 — Wajib training=False pada Base Model" data-notes="Alokasi waktu: 2.0 menit. Jelaskan dengan bahasa praktis: di dalam Pretrained Base Model ada BatchNormalization layer yang menyimpan running statistics dari ImageNet. Jika lupa memasang training=False saat memanggil base_model, running statistics bawaan ImageNet ikut berubah saat dilatih batch kecil sehingga akurasi jatuh drastis.">
      <div class="kicker">BAB 4 &middot; TAHAP 4.2 &middot; ATURAN WAJIB #2</div>
      <h2>Aturan #2: Wajib Pasang <span class="hl-red"><code>training=False</code></span> di Base Model</h2>
      <p class="subtitle">Di dalam <em>Pretrained Base Model</em> terdapat <strong><em>BatchNormalization Layer</em></strong> yang menyimpan nilai <em>running statistics</em> seimbang dari jutaan foto ImageNet.</p>
      <div class="grid-2" style="align-items:stretch;">
        <div class="card tint-red" style="padding:15px 18px; gap:10px; display:flex; flex-direction:column;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red" style="width:fit-content;">&#10005; JIKA LUPA (base_model(x))</span>
          <div class="card-title" style="font-size:16px;">Running Statistics ImageNet Ikut Berubah</div>
          <div class="card-body" style="font-size:12.8px; line-height:1.5;">
            Saat melakukan <em>unfreeze</em> layer tanpa <code>training=False</code>, model mencoba menghitung ulang <em>BatchNorm</em> dari batch kecil kita &mdash; akibatnya <em>Feature Map</em> menjadi kacau.
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#F6AEA9; text-align:center; padding:12px;">
            <div style="font-size:11px; color:#5F6368;">Akurasi Validasi Jatuh ke:</div>
            <div style="font-family:var(--font-title); font-size:28px; font-weight:700; color:#C5221F;">{bn['val_acc_training_true_bs4']}%</div>
          </div>
          <pre class="code" style="font-size:11px; border-left:4px solid #EA4335; margin-top:auto;">x = base_model(x)  # Berbahaya saat base di-unfreeze!</pre>
        </div>
        <div class="card tint-green" style="padding:15px 18px; gap:10px; display:flex; flex-direction:column;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="width:fit-content;">&#10003; CARA AMAN (training=False)</span>
          <div class="card-title" style="font-size:16px;">BatchNorm Tetap Terkunci Stabil</div>
          <div class="card-body" style="font-size:12.8px; line-height:1.5;">
            Dengan menulis <code>training=False</code>, <em>BatchNormalization Layer</em> di dalam <em>Base Model</em> tetap memakai <em>running statistics</em> ImageNet yang stabil dan hanya melatih <em>weights</em> yang kita inginkan.
          </div>
          <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; text-align:center; padding:12px;">
            <div style="font-size:11px; color:#5F6368;">Akurasi Validasi Tetap Tinggi:</div>
            <div style="font-family:var(--font-title); font-size:28px; font-weight:700; color:#137333;">{bn['val_acc_training_false']}%</div>
          </div>
          <pre class="code" style="font-size:11px; border-left:4px solid #34A853; margin-top:auto;">x = base_model(x, training=False)  # Wajib aman!</pre>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S30 · 4.3 RANGKUMAN ALUR LENGKAP P04 END-TO-END (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="4.3 Rangkuman Alur Lengkap P04 (End-to-End)" data-notes="Alokasi waktu: 2.5 menit. Rangkum seluruh alur P04 dari awal hingga akhir dalam satu gambar pipeline yang mudah diingat sebelum masuk Kuis dan Hands-On.">
      <div class="kicker">BAB 4 &middot; TAHAP 4.3 &middot; GAMBAR BESAR P04</div>
      <h2>Rangkuman Alur Utuh: <span class="hl-green">Dari Foto Masuk ke Prediksi Frozen</span></h2>
      <p class="subtitle">Inilah 5 langkah pipa <strong>Transfer Learning CNN</strong> yang sebentar lagi akan kamu bangun sendiri di notebook Hands-On.</p>
      <div style="display:flex; flex-direction:column; gap:13px; flex:1; min-height:0;">
        <div class="card surface" style="padding:15px 18px; gap:10px;">
          <div style="display:grid; grid-template-columns:1fr auto 1fr auto 1.2fr auto 1.1fr auto 1fr; gap:8px; align-items:center; text-align:center; font-size:11.5px;">
            <div style="background:#F8F9FA; border:1.5px solid #DADCE0; border-radius:10px; padding:11px 8px;">
              <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:52px; height:52px; object-fit:cover; border-radius:8px; margin-bottom:4px;"/><br/>
              <strong>1. Foto Masuk</strong><br/><code>224&times;224&times;3</code>
            </div>
            <span style="font-size:20px; font-weight:800; color:#5F6368;">&rarr;</span>
            <div style="background:#FEF7E0; border:1.5px solid #FBBC04; border-radius:10px; padding:12px 8px;">
              <strong style="color:#B06000;">2. Samakan Skala</strong><br/><code>preprocess_input</code><br/>Rentang <code>[-1, +1]</code>
            </div>
            <span style="font-size:20px; font-weight:800; color:#1A73E8;">&rarr;</span>
            <div style="background:#E8F0FE; border:1.5px solid #4285F4; border-radius:10px; padding:12px 8px;">
              <strong style="color:#1A73E8;">3. Base Model</strong><br/><code>base(x, training=False)</code><br/>&#128274; Frozen Weights
            </div>
            <span style="font-size:20px; font-weight:800; color:#137333;">&rarr;</span>
            <div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:10px; padding:12px 8px;">
              <strong style="color:#137333;">4. New Classifier Head</strong><br/><code>GAP &rarr; Dropout &rarr; Dense(5)</code><br/>Cuma <code>{_id_int(fe['trainable_params'])}</code> trainable params
            </div>
            <span style="font-size:20px; font-weight:800; color:#137333;">&rarr;</span>
            <div style="background:#E6F4EA; border:2px solid #137333; border-radius:10px; padding:12px 8px;">
              <strong style="color:#137333;">5. Prediksi</strong><br/>Anna / Elsa / Christoph / Olaf / Sven
            </div>
          </div>
        </div>
        <div class="grid-3" style="flex:0 0 auto; align-items:stretch;">
          <div class="card tint-red" style="padding:16px 15px; justify-content:center; text-align:center;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-size:12px; font-weight:700; color:#C5221F;">CNN from Scratch</div>
            <div class="big-num" style="color:#C5221F; font-size:28px; margin:2px 0;">{scr['final_val_acc']}%</div>
            <div style="font-size:11.6px; color:#5F6368;">Data <code>{sp['train']}</code> foto terlalu kecil untuk belajar dari <em>random weights</em>.</div>
          </div>
          <div class="card tint-blue" style="padding:16px 15px; justify-content:center; text-align:center;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-size:12px; font-weight:700; color:#1A73E8;">Tahap 1: Frozen Base</div>
            <div class="big-num" style="color:#1A73E8; font-size:28px; margin:2px 0;">{fe['final_val_acc']}%</div>
            <div style="font-size:11.6px; color:#5F6368;">Cukup latih <code>{_id_int(fe['trainable_params'])}</code> <em>Head weights</em> &mdash; cepat &amp; akurat!</div>
          </div>
          <div class="card tint-green" style="padding:16px 15px; justify-content:center; text-align:center;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-size:12px; font-weight:700; color:#137333;">Tahap 2: Fine-Tuning</div>
            <div class="big-num" style="color:#137333; font-size:28px; margin:2px 0;">{ft['final_val_acc']}%</div>
            <div style="font-size:11.4px; color:#5F6368;">Sama dengan Tahap 1 karena <code>{sp['val']}</code> foto val polos sudah mendekati batas atas (<code>21/23</code> benar); efek lanjutan terasa di P07!</div>
          </div>
        </div>
        <div class="callout" style="font-size:12px; padding:9px 13px; margin-top:auto;">
          <strong>Checklist Praktik P04:</strong> Pastikan <code>preprocess_input</code> (<code>[-1, +1]</code>) dan <code>base_model(x, training=False)</code> selalu terpasang sebelum menjalankan <code>model.fit()</code>.
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    return slides
