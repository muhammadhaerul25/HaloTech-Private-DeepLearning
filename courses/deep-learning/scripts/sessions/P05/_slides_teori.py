"""Slides 01–31 (Teori 100% CNN Biasa — Bottom-Up, Visual-First & High-Density Polish) for P05:
Model Selection (Layers, Parameters & Hyperparameters), Model Training (Train/Val/Test + Callbacks),
and Model Evaluation (TP/FP/FN/TN, Confusion Matrix, Accuracy, Precision, Recall, F1-Score, Polos vs Ramai).

Exact 31 slides = 53.0m (paired with 7.0m Evaluasi + 60.0m Hands-On & Penutup = 120.0m across 49 slides).
Zero redundant comparison bar charts on theory slides; real Frozen photo examples, micro-interactive S06 Kernel Lab,
and balanced high-fill SVG anatomy across every concept & Q&A slide.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import (  # noqa: E402
    make_agenda_goals_slide,
    make_cover_roadmap_slide,
    make_qa_slide,
)


def _id_int(n: float | int) -> str:
    return f"{int(round(n)):,}".replace(",", ".")


def _patch_3x3_html(grid: list[list[float]], cell_px: int = 31) -> str:
    cells = []
    for row in grid:
        for val in row:
            g = int(round(val * 255))
            bg = f"rgb({g},{g},{g})"
            fg = "#FFFFFF" if val < 0.52 else "#202124"
            cells.append(
                f'<div style="width:{cell_px}px; height:{cell_px}px; border-radius:4px; background:{bg}; color:{fg}; '
                f'display:flex; align-items:center; justify-content:center; font-family:var(--font-code); font-size:8.8px; font-weight:700; border:1px solid rgba(32,33,36,0.18);">{val:.2f}</div>'
            )
    return "".join(cells)


def build_teori_slides(d: dict, footer: str) -> list[str]:
    n_tot = d["total_images"]
    cond = d["condition_counts"]
    sp = d["splits"]
    leak = d["anti_leakage"]
    cands = d["candidates"]
    cmap = {c["key"]: c for c in cands}
    kcl = cmap["cnn_kecil"]
    bad_lr = cmap["cnn_bad_lr"]
    gap_m = cmap["cnn_sedang_gap"]
    win_c = cmap[d["winner"]["key"]]
    rks = cmap["cnn_raksasa"]
    win = d["winner"]
    h_win = d["histories"][d["winner"]["key"]]
    h_rks = d["histories"]["cnn_raksasa"]
    ev = d["test_eval"]
    ev_all = ev["all"]
    ev_pol = ev["polos"]
    ev_ram = ev["ramai"]
    per_cls = ev["per_class"]
    weak_cmp = ev["weak_compare"]
    vex = d.get("visual_examples", {})

    chr_m = next(r for r in per_cls if r["kelas"] == "christoph")
    olaf_m = next(r for r in per_cls if r["kelas"] == "olaf")

    wk_col_sums = [sum(row[j] for row in weak_cmp["cm"]) for j in range(len(d["classes"]))]
    wk_dom_idx = max(range(len(wk_col_sums)), key=lambda i: wk_col_sums[i])
    wk_dom_cls = d["classes"][wk_dom_idx].title()
    wk_dom_cnt = wk_col_sums[wk_dom_idx]

    cm_diag_vals = [ev_all["cm"][i][i] for i in range(len(ev_all["cm"]))]
    cm_diag_expr = "+".join(str(v) for v in cm_diag_vals)
    chr_idx = d["classes"].index("christoph")
    chr_fp_srcs = [
        f"{d['class_labels'][r]} ({ev_all['cm'][r][chr_idx]})"
        for r in range(len(d["classes"]))
        if r != chr_idx and ev_all["cm"][r][chr_idx] > 0
    ]
    chr_fp_desc = " &amp; ".join(chr_fp_srcs) if chr_fp_srcs else "karakter lain"
    sup_max = max(per_cls, key=lambda r: r["support"])
    sup_min = min(per_cls, key=lambda r: r["support"])

    patch_gray = vex.get("elsa_patch_3x3", {}).get("gray", [[0.47, 0.50, 0.66], [0.36, 0.46, 0.64], [0.34, 0.36, 0.54]])
    same_p = vex.get("same_session", {"sesi": "S01_ramai_terang", "kelas": "Elsa", "kondisi": "ramai", "img1": "assets/P05/thumb_elsa.jpg", "img2": "assets/P05/thumb_elsa.jpg"})
    sp_thumbs = vex.get("split_thumbs", {})
    chr_out = vex.get("chr_outcomes", {})
    audit_pol = vex.get("audit_polos", [])
    audit_ram = vex.get("audit_ramai", [])
    olaf_qa = vex.get("olaf_qa", {"tp": [], "fp": []})

    win_be = h_win["best_epoch"]
    win_ep_last = h_win["epochs"][-1]
    win_vl_be = h_win["val_loss"][win_be - 1]
    win_va_be = h_win["val_acc"][win_be - 1]
    win_vl_last = h_win["val_loss"][-1]
    win_va_last = h_win["val_acc"][-1]
    win_ta_last = h_win["train_acc"][-1]
    rks_be = h_rks["best_epoch"]
    rks_ep_last = h_rks["epochs"][-1]
    rks_vl_last = h_rks["val_loss"][-1]

    slides: list[str] = []

    # =========================================================================
    # S01 · COVER (1.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide active" data-title="Cover P05 — Model Selection, Model Training &amp; Model Evaluation" data-notes="Alokasi waktu: 1.0 menit. Sambut peserta di P05 yang 100% fokus memakai CNN biasa: Model Selection (dari 1 Kernel 28 param hingga adu 5 konfigurasi), Model Training (Train/Val/Test anti-leakage + Callbacks), serta Model Evaluation (TP/FP/FN/TN, Confusion Matrix, Accuracy, Precision, Recall, F1-Score) pada Dataset Frozen Final." style="background: radial-gradient(circle at 82% 46%, rgba(66,133,244,0.12) 0%, rgba(234,67,53,0.08) 38%, rgba(52,168,83,0.08) 66%, #FFFFFF 100%); justify-content: space-between;">
      <div class="cover-shape-ring"></div>
      <div class="cover-shape-dot"></div>
      <div class="cover-shape-pill"></div>
      <div style="display:flex; justify-content:space-between; align-items:center; z-index:2;">
        <div class="badge-pill"><span class="dot-group"><span class="d-b"></span><span class="d-r"></span><span class="d-y"></span><span class="d-g"></span></span>DEEP LEARNING TRACK &middot; FASE EKSPERIMEN &middot; 120 MENIT</div>
      </div>
      <div class="cover-grid" style="z-index:2; grid-template-columns:1.12fr 0.88fr;">
        <div>
          <h1 style="font-size:40px; line-height:1.12;">Model <span class="hl-blue">Selection</span>, <span class="hl-red">Training</span><br/>&amp; <span class="hl-green">Evaluation</span></h1>
          <p class="lead" style="max-width:560px; margin-top:12px;">
            Menggunakan <strong>CNN biasa (<em>from scratch</em>)</strong>: pahami dari unit terkecil <strong>Parameters &amp; Hyperparameters</strong>, latih aman memakai <strong>Train / Validation / Test</strong>, lalu audit jujur lewat <strong>Accuracy, Precision, Recall, dan F1-Score</strong>.
          </p>
          <div style="display:flex; flex-wrap:wrap; gap:8px; margin-top:18px;">
            <span class="pill blue">1. Parameters &amp; Hyperparameters</span>
            <span class="pill red">2. Train / Val / Test &amp; Callbacks</span>
            <span class="pill green">3. TP/FP/FN/TN, P, R &amp; F1</span>
          </div>
          <div style="margin-top:20px; display:flex; align-items:center; gap:14px; font-size:13.5px; color:#5F6368;">
            <span>Presented by <strong style="color:#202124;">Muhammad Haerul</strong></span>
            <span>&middot;</span>
            <span>60 Menit Teori &amp; Kuis + 60 Menit Hands-On</span>
          </div>
        </div>
        <div style="background:rgba(255,255,255,0.92); border:1.5px solid #DADCE0; border-radius:20px; padding:14px; box-shadow:0 12px 32px rgba(32,33,36,0.08); display:flex; flex-direction:column; gap:10px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span style="font-family:var(--font-title); font-size:12.5px; font-weight:700; color:#202124;">Dataset Frozen Final</span>
            <span class="pill blue" style="font-size:10px; padding:2px 9px;">5 Karakter &middot; Polos &amp; Ramai</span>
          </div>
          <div style="display:grid; grid-template-columns:1.35fr 1fr; gap:8px; height:224px;">
            <div style="position:relative; border-radius:12px; overflow:hidden; border:1.5px solid #C6DAFC;">
              <img src="assets/P05/thumb_elsa.jpg" alt="Elsa" style="width:100%; height:100%; object-fit:cover;"/>
              <span style="position:absolute; left:8px; bottom:8px; background:rgba(26,115,232,0.88); color:#FFF; font-family:var(--font-title); font-size:10px; font-weight:700; padding:2px 9px; border-radius:999px;">Elsa</span>
            </div>
            <div style="display:grid; grid-template-columns:1fr 1fr; grid-template-rows:1fr 1fr; gap:6px;">
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P05/thumb_anna.jpg" alt="Anna" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; left:5px; bottom:5px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-title); font-size:8.5px; font-weight:700; padding:1px 6px; border-radius:999px;">Anna</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P05/thumb_christoph.jpg" alt="Christoph" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; left:5px; bottom:5px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-title); font-size:8.5px; font-weight:700; padding:1px 6px; border-radius:999px;">Christoph</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P05/thumb_olaf.jpg" alt="Olaf" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; left:5px; bottom:5px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-title); font-size:8.5px; font-weight:700; padding:1px 6px; border-radius:999px;">Olaf</span>
              </div>
              <div style="position:relative; border-radius:8px; overflow:hidden; border:1px solid #DADCE0;">
                <img src="assets/P05/thumb_sven.jpg" alt="Sven" style="width:100%; height:100%; object-fit:cover;"/>
                <span style="position:absolute; left:5px; bottom:5px; background:rgba(32,33,36,0.78); color:#FFF; font-family:var(--font-title); font-size:8.5px; font-weight:700; padding:1px 6px; border-radius:999px;">Sven</span>
              </div>
            </div>
          </div>
          <div style="display:flex; justify-content:center; align-items:center; gap:6px; font-family:var(--font-title); font-size:10.5px; font-weight:700; color:#3C4043; background:#F8F9FA; border:1px solid #E0E3E7; border-radius:10px; padding:7px 10px;">
            <span style="color:#1A73E8;">Selection</span>
            <span style="color:#9AA0A6;">&rarr;</span>
            <span style="color:#C5221F;">Training</span>
            <span style="color:#9AA0A6;">&rarr;</span>
            <span style="color:#137333;">Evaluation</span>
            <span style="color:#DADCE0;">|</span>
            <span style="font-weight:500; color:#5F6368;">CNN Biasa (<em>from scratch</em>)</span>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S02 · AGENDA & 3 LEARNING GOALS (2.0m)
    # =========================================================================
    slides.append(
        make_agenda_goals_slide(
            steps=[
                ("0", "blue", "Pembuka: Perjalanan 1 Foto Elsa", "6.0m", "Dari 1 foto uji ke 3 tahap eksperimen CNN yang terukur."),
                ("1", "blue", "Bab 1: Model Selection (Unit Terkecil → CNN)", "16.0m", "1 Kernel 28 param → Layer CNN → GAP vs Flatten → Adu 5 variasi."),
                ("2", "red", "Bab 2: Model Training (Train / Val / Test)", "14.5m", "2 foto 1 sesi → 3 wadah split → kurva & 3 Callbacks."),
                ("3", "green", "Bab 3: Model Evaluation (TP/FP/FN → Metrik)", "16.5m", "4 foto TP/FP/FN/TN → Confusion Matrix → P/R/F1 & Polos/Ramai."),
                ("4", "yellow", "Evaluasi & Kamus Istilah", "7.0m", "Kuis Interaktif 5 soal bergambar & Kamus 12 Istilah."),
                ("5", "green", "Hands-On Visual-First & Penutup", "60.0m", "6 Langkah praktik notebook CNN Dataset Frozen Final + Rangkuman."),
            ],
            goals=[
                ("Membedakan Parameters & Hyperparameters", "Menghitung dari <strong>1 Kernel 3&times;3&times;3 + Bias (28 params)</strong> hingga membedakan bobot otomatis vs setelan manusia (<code>filter, LR, GAP/Flatten, Dropout</code>)."),
                ("Melatih CNN Aman Bebas Data Leakage", "Mencegah 1 <code>sesi_foto</code> terpecah antar split (<code>Train / Val / Test</code>), membaca kurva overfitting, &amp; memasang <em>Callbacks</em>."),
                ("Mengukur CNN Secara Adil &amp; Lengkap", "Membaca <code>TP/FP/FN/TN</code> dari foto nyata, Confusion Matrix <code>5&times;5</code>, <code>Accuracy, Precision, Recall, F1</code>, &amp; audit <em>Polos vs Ramai</em>."),
            ],
            rhythm_callout="<strong>Ritme 60 / 60 Menit:</strong> S01&ndash;S40 (60m) bedah teori dari bagian terkecil + 5 lab interaktif + kuis; S41&ndash;S49 (60m) praktik langsung 6 langkah di notebook!",
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Sampaikan alur 60/60 menit: tiap bab P05 selalu dimulai dari unit terkecil lalu dirangkai menjadi eksperimen utuh.",
        )
    )

    # =========================================================================
    # S03 · PEMANASAN: PERJALANAN 1 FOTO ELSA DI EKSPERIMEN CNN (2.0m — RICH VISUAL FILL)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Pemanasan — Perjalanan 1 Foto di Eksperimen CNN" data-notes="Alokasi waktu: 2.0 menit. Ikuti perjalanan 1 foto nyata Frozen melewati 3 keputusan besar P05: (1) Memilih setelan CNN (Parameters &amp; Hyperparameters), (2) Menjaga 1 sesi foto tidak bocor saat Train/Val/Test + Callbacks, dan (3) Membedah tebakan menjadi TP/FP/FN/TN, Precision, Recall, F1, serta Polos vs Ramai.">
      <div class="kicker">PEMANASAN &middot; RUNNING EXAMPLE DATASET FROZEN FINAL ({n_tot} FOTO)</div>
      <h2>Ikuti <span class="hl-blue">1 Foto Frozen</span> Lewati 3 Tahap Eksperimen CNN</h2>
      <p class="subtitle">Di P02&ndash;P04 kita sudah tahu cara kerja <em>Kernel</em> &amp; <em>Layer CNN</em>. Hari ini kita kawal <strong>1 foto nyata</strong> melewati 3 keputusan ilmiah:</p>
      <div style="display:grid; grid-template-columns:182px 24px 1fr; gap:10px; flex:1; min-height:0; align-items:stretch;">
        <div class="card tint-blue" style="padding:14px 12px; align-items:center; justify-content:space-between; text-align:center;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="font-size:9.4px;">1 FOTO NYATA</span>
          <img src="assets/P05/thumb_elsa.jpg" alt="Foto Elsa" style="width:146px; height:146px; object-fit:cover; border-radius:13px; border:2.6px solid #4285F4; box-shadow:0 6px 16px rgba(66,133,244,0.18);"/>
          <div style="width:100%; background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:7px 6px;">
            <div style="font-family:var(--font-code); font-size:11px; color:#1A73E8; font-weight:700;">224&times;224&times;3 RGB</div>
            <div style="font-size:10px; color:#5F6368; margin-top:2px;">Masuk <code>Resizing(96,96)</code></div>
          </div>
          <div style="font-size:10.8px; color:#3C4043; line-height:1.38;">Bagian dari <strong>{n_tot} foto</strong><br/>({cond['polos']} Polos &middot; {cond['ramai']} Ramai)</div>
        </div>
        <div style="display:flex; align-items:center; justify-content:center;">
          <svg viewBox="0 0 24 44" style="width:22px; height:40px;">
            <line x1="2" y1="22" x2="15" y2="22" stroke="#4285F4" stroke-width="3.2" stroke-linecap="round"/>
            <polygon points="13,14 23,22 13,30" fill="#4285F4"/>
          </svg>
        </div>
        <div class="grid-3" style="gap:11px; align-items:stretch;">
          <div class="card tint-blue" style="padding:13px 14px; justify-content:space-between; gap:8px;">
            <div class="card-top-bar bar-blue"></div>
            <div>
              <span class="pill blue" style="font-size:9.4px;">TAHAP 1 &middot; MODEL SELECTION</span>
              <div class="card-title" style="margin-top:6px; font-size:15px; color:#1A73E8;">Pilih Setelan CNN Mana?</div>
            </div>
            <svg viewBox="0 0 220 124" style="width:100%; height:124px; background:#FFF; border:1px solid #C6DAFC; border-radius:10px;">
              <rect x="10" y="14" width="66" height="96" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.6"/>
              <text x="43" y="38" text-anchor="middle" font-family="Poppins,Arial" font-size="9.6" font-weight="800" fill="#1A73E8">1 Kernel</text>
              <text x="43" y="57" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9" fill="#202124">3&times;3&times;3+1</text>
              <rect x="18" y="68" width="50" height="26" rx="5" fill="#E6F4EA" stroke="#34A853"/>
              <text x="43" y="85" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9" font-weight="700" fill="#137333">28 prm</text>
              <text x="86" y="66" text-anchor="middle" font-family="Poppins,Arial" font-size="15" font-weight="700" fill="#5F6368">&rarr;</text>
              <rect x="96" y="14" width="114" height="44" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.4"/>
              <text x="153" y="33" text-anchor="middle" font-family="Poppins,Arial" font-size="9" font-weight="800" fill="#137333">Parameters (Mesin)</text>
              <text x="153" y="48" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.6" fill="#202124">5,7K &ndash; 9,53M bobot</text>
              <rect x="96" y="66" width="114" height="44" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.4"/>
              <text x="153" y="85" text-anchor="middle" font-family="Poppins,Arial" font-size="9" font-weight="800" fill="#B06000">Hyperparams (Kita)</text>
              <text x="153" y="100" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.6" fill="#202124">Filter, Head, LR</text>
            </svg>
            <div style="font-size:12px; color:#3C4043; line-height:1.45;">Apakah makin banyak parameter makin akurat? Kita bedah dari <strong>1 Kernel</strong> hingga adu 5 konfigurasi!</div>
            <div class="mini-box" style="font-size:11px; color:#1A73E8; text-align:center;"><strong>Bab 1:</strong> Unit terkecil &rarr; Seleksi Val</div>
          </div>
          <div class="card tint-red" style="padding:13px 14px; justify-content:space-between; gap:8px;">
            <div class="card-top-bar bar-red"></div>
            <div>
              <span class="pill red" style="font-size:9.4px;">TAHAP 2 &middot; MODEL TRAINING</span>
              <div class="card-title" style="margin-top:6px; font-size:15px; color:#C5221F;">Masuk Split Mana &amp; Kapan Stop?</div>
            </div>
            <svg viewBox="0 0 220 124" style="width:100%; height:124px; background:#FFF; border:1px solid #F6AEA9; border-radius:10px;">
              <rect x="8" y="14" width="64" height="52" rx="7" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.5"/>
              <text x="40" y="34" text-anchor="middle" font-family="Poppins,Arial" font-size="9.4" font-weight="800" fill="#1A73E8">Train</text>
              <text x="40" y="52" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#202124">{sp['train']['total']}</text>
              <rect x="78" y="14" width="64" height="52" rx="7" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.5"/>
              <text x="110" y="34" text-anchor="middle" font-family="Poppins,Arial" font-size="9.4" font-weight="800" fill="#B06000">Val</text>
              <text x="110" y="52" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#202124">{sp['val']['total']}</text>
              <rect x="148" y="14" width="64" height="52" rx="7" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
              <text x="180" y="34" text-anchor="middle" font-family="Poppins,Arial" font-size="9.4" font-weight="800" fill="#137333">Test &#128274;</text>
              <text x="180" y="52" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#202124">{sp['test']['total']}</text>
              <rect x="8" y="76" width="204" height="34" rx="7" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.3"/>
              <text x="110" y="91" text-anchor="middle" font-family="Poppins,Arial" font-size="8.6" font-weight="700" fill="#C5221F">1 sesi utuh (0 bocor) + Callbacks</text>
              <text x="110" y="104" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.2" fill="#3C4043">Rem otomatis di Best Epoch {win_be}</text>
            </svg>
            <div style="font-size:12px; color:#3C4043; line-height:1.45;">Foto satu sesi dilarang terpecah antar split, dan <em>Callbacks</em> menyelamatkan bobot sebelum Overfit!</div>
            <div class="mini-box" style="font-size:11px; color:#C5221F; text-align:center;"><strong>Bab 2:</strong> Anti-Leakage &rarr; Callbacks</div>
          </div>
          <div class="card tint-green" style="padding:13px 14px; justify-content:space-between; gap:8px;">
            <div class="card-top-bar bar-green"></div>
            <div>
              <span class="pill green" style="font-size:9.4px;">TAHAP 3 &middot; MODEL EVALUATION</span>
              <div class="card-title" style="margin-top:6px; font-size:15px; color:#137333;">Apakah Accuracy Saja Jujur?</div>
            </div>
            <svg viewBox="0 0 220 124" style="width:100%; height:124px; background:#FFF; border:1px solid #A8DAB5; border-radius:10px;">
              <rect x="10" y="12" width="96" height="44" rx="7" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
              <text x="58" y="31" text-anchor="middle" font-family="Poppins,Arial" font-size="9.4" font-weight="800" fill="#137333">TP (Tepat)</text>
              <text x="58" y="46" text-anchor="middle" font-family="Roboto,Arial" font-size="8.2" fill="#3C4043">Asli X, tebak X</text>
              <rect x="114" y="12" width="96" height="44" rx="7" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.5"/>
              <text x="162" y="31" text-anchor="middle" font-family="Poppins,Arial" font-size="9.4" font-weight="800" fill="#C5221F">FP (Palsu)</text>
              <text x="162" y="46" text-anchor="middle" font-family="Roboto,Arial" font-size="8.2" fill="#3C4043">Bukan X, dituduh X</text>
              <rect x="10" y="64" width="96" height="48" rx="7" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.5"/>
              <text x="58" y="84" text-anchor="middle" font-family="Poppins,Arial" font-size="9.4" font-weight="800" fill="#B06000">FN (Luput)</text>
              <text x="58" y="99" text-anchor="middle" font-family="Roboto,Arial" font-size="8.2" fill="#3C4043">Asli X, terlewat</text>
              <rect x="114" y="64" width="96" height="48" rx="7" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.5"/>
              <text x="162" y="83" text-anchor="middle" font-family="Poppins,Arial" font-size="9" font-weight="800" fill="#1A73E8">Polos vs Ramai</text>
              <text x="162" y="100" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9" font-weight="700" fill="#1A73E8">{ev_pol['accuracy']}% vs {ev_ram['accuracy']}%</text>
            </svg>
            <div style="font-size:12px; color:#3C4043; line-height:1.45;"><code>CNN Kecil</code> raih Acc <code>{weak_cmp['test_acc']}%</code> tapi tebak <strong>{wk_dom_cnt}/{sp['test']['total']}</strong> jadi {wk_dom_cls} (<em>Macro F1 {weak_cmp['test_f1_macro']}%</em>)!</div>
            <div class="mini-box" style="font-size:11px; color:#137333; text-align:center;"><strong>Bab 3:</strong> TP/FP/FN &rarr; P, R, F1 &amp; Audit</div>
          </div>
        </div>
      </div>
      <div class="callout" style="font-size:11.6px; padding:7px 12px; margin-top:8px;">
        <strong>Langkah berikutnya:</strong> Sebelum memilih konfigurasi CNN, uji dulu aturan paling krusial di eksperimen ML lewat <strong>Tanya-Jawab #1</strong>!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S04 · TANYA-JAWAB #1 (1.0m — FULL-HEIGHT VISUAL SVG RIGHT PANEL)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa1",
            qa_num=1,
            kicker="TANYA-JAWAB #1 &middot; ATURAN MAIN EKSPERIMEN",
            title_html='Bolehkah Memilih Konfigurasi CNN Terbaik Berdasarkan <span class="hl-red">Test Accuracy</span>?',
            question_html="Kamu melatih 3 konfigurasi <strong>CNN Biasa</strong> dengan beda <em>Learning Rate</em> dan jumlah filter. Lalu kamu menguji semuanya berkali-kali di <strong>Test Set</strong> dan memilih yang Test Accuracy-nya tertinggi. Apa risikonya?",
            choices=[
                "A. Tidak ada risiko karena metrik Test Set makin terkalibrasi setiap kali dievaluasi",
                "B. Terjadi Test Set Leakage karena pilihan konfigurasi ikut disesuaikan ke soal ujian akhir",
                "C. Nilai Accuracy di Test Set otomatis selalu menyamai hasil pada Train Set",
            ],
            correct_choice="B",
            answer_html="<strong>Jawaban: B!</strong> Begitu kamu memakai Test Set untuk memilih konfigurasi CNN, Test Set berubah menjadi <em>Validation Set terselubung</em> (<strong>Test Leakage</strong>). Skor akhirnya jadi terlalu optimistis dan tidak jujur lagi!",
            vis_q_html="""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:12px; font-weight:800; color:#C5221F; text-align:center;">SKENARIO YANG HARUS DIUJI</div>
                <svg viewBox="0 0 380 250" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="8" y="14" width="126" height="52" rx="10" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.8"/>
                  <text x="71" y="36" text-anchor="middle" font-family="Poppins,Arial" font-size="11.5" font-weight="700" fill="#1A73E8">CNN A (LR 1e-2)</text>
                  <text x="71" y="54" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" fill="#5F6368">dilatih di Train</text>
                  <rect x="8" y="82" width="126" height="52" rx="10" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.8"/>
                  <text x="71" y="104" text-anchor="middle" font-family="Poppins,Arial" font-size="11.5" font-weight="700" fill="#1A73E8">CNN B (LR 1e-3)</text>
                  <text x="71" y="122" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" fill="#5F6368">dilatih di Train</text>
                  <rect x="8" y="150" width="126" height="52" rx="10" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.8"/>
                  <text x="71" y="172" text-anchor="middle" font-family="Poppins,Arial" font-size="11.5" font-weight="700" fill="#1A73E8">CNN C (Flatten)</text>
                  <text x="71" y="190" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" fill="#5F6368">dilatih di Train</text>
                  <line x1="136" y1="40" x2="220" y2="96" stroke="#EA4335" stroke-width="2.5" stroke-dasharray="6,3"/>
                  <line x1="136" y1="108" x2="220" y2="108" stroke="#EA4335" stroke-width="2.5" stroke-dasharray="6,3"/>
                  <line x1="136" y1="176" x2="220" y2="120" stroke="#EA4335" stroke-width="2.5" stroke-dasharray="6,3"/>
                  <rect x="224" y="42" width="148" height="132" rx="14" fill="#FCE8E6" stroke="#EA4335" stroke-width="2.4"/>
                  <text x="298" y="76" text-anchor="middle" font-family="Poppins,Arial" font-size="13.5" font-weight="800" fill="#C5221F">TEST SET (?)</text>
                  <text x="298" y="102" text-anchor="middle" font-family="Roboto,Arial" font-size="10.5" fill="#202124">Diintip berkali-kali</text>
                  <text x="298" y="119" text-anchor="middle" font-family="Roboto,Arial" font-size="10.5" fill="#202124">untuk memilih juara!</text>
                  <rect x="242" y="134" width="112" height="26" rx="8" fill="#FFF" stroke="#F6AEA9"/>
                  <text x="298" y="151" text-anchor="middle" font-family="Poppins,Arial" font-size="10.5" font-weight="800" fill="#C5221F">Aman atau Bocor?</text>
                  <rect x="8" y="214" width="364" height="30" rx="8" fill="#F8F9FA" stroke="#DADCE0"/>
                  <text x="190" y="233" text-anchor="middle" font-family="Roboto,Arial" font-size="10" font-weight="700" fill="#5F6368">Pilih A / B / C di kiri dulu, lalu lihat alur eksperimen yang benar!</text>
                </svg>
              </div>
            """,
            vis_a_html=f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:13px; font-weight:800; color:#137333; text-align:center;">&#10003; ALUR EKSPERIMEN BEBAS LEAKAGE</div>
                <svg viewBox="0 0 380 236" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="6" y="14" width="102" height="134" rx="11" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.8"/>
                  <text x="57" y="42" text-anchor="middle" font-family="Poppins,Arial" font-size="11.5" font-weight="800" fill="#1A73E8">1. TRAIN</text>
                  <text x="57" y="66" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="11.5" font-weight="700" fill="#202124">{sp['train']['total']} foto</text>
                  <text x="57" y="92" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" fill="#3C4043">Latih bobot</text>
                  <text x="57" y="108" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" fill="#3C4043">CNN A, B, C</text>
                  <text x="57" y="132" text-anchor="middle" font-family="Roboto,Arial" font-size="9" font-weight="700" fill="#1A73E8">Ubah Weights</text>
                  <line x1="110" y1="81" x2="134" y2="81" stroke="#1A73E8" stroke-width="2.8"/>
                  <polygon points="130,74 140,81 130,88" fill="#1A73E8"/>
                  <rect x="140" y="14" width="106" height="134" rx="11" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2.2"/>
                  <text x="193" y="42" text-anchor="middle" font-family="Poppins,Arial" font-size="11.5" font-weight="800" fill="#B06000">2. VAL ★</text>
                  <text x="193" y="66" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="11.5" font-weight="700" fill="#202124">{sp['val']['total']} foto</text>
                  <text x="193" y="92" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" fill="#3C4043">Juri adu A/B/C</text>
                  <text x="193" y="108" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" font-weight="700" fill="#B06000">Pilih 1 Juara!</text>
                  <text x="193" y="132" text-anchor="middle" font-family="Roboto,Arial" font-size="9" font-weight="700" fill="#B06000">Atur Hyperparam</text>
                  <line x1="248" y1="81" x2="268" y2="81" stroke="#34A853" stroke-width="2.8"/>
                  <polygon points="264,74 274,81 264,88" fill="#34A853"/>
                  <rect x="274" y="14" width="100" height="134" rx="11" fill="#E6F4EA" stroke="#34A853" stroke-width="2.4"/>
                  <text x="324" y="42" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#137333">3. TEST &#128274;</text>
                  <text x="324" y="66" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="11.5" font-weight="700" fill="#202124">{sp['test']['total']} foto</text>
                  <text x="324" y="92" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" font-weight="700" fill="#137333">Buka 1&times; saja</text>
                  <text x="324" y="108" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" fill="#3C4043">Skor jujur ✓</text>
                  <text x="324" y="132" text-anchor="middle" font-family="Roboto,Arial" font-size="9" font-weight="700" fill="#137333">Laporan Akhir</text>
                  <rect x="6" y="164" width="368" height="60" rx="10" fill="#E6F4EA" stroke="#A8DAB5"/>
                  <text x="190" y="188" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#137333">Aturan Emas: Pilih di Validation, Ujian 1&times; di Test!</text>
                  <text x="190" y="209" text-anchor="middle" font-family="Roboto,Arial" font-size="9.8" fill="#3C4043">Test Set yang dipakai memilih model kehilangan sifat objektifnya.</text>
                </svg>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Pastikan peserta memahami konsep Test Set Leakage sebelum masuk Bab 1.",
            bar_color="red",
            data_title="Tanya-Jawab #1 — Pemilihan CNN &amp; Test Leakage",
            keep_vis_q=False,
        )
    )

    # =========================================================================
    # S05 · DIVIDER BAB 1 (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="BAB 1 DARI 3 &middot; MODEL SELECTION: PARAMETERS &amp; HYPERPARAMETERS (16,0 MENIT)",
            title="Model Selection: Parameters &amp; Hyperparameters",
            description="Mulai dari unit terkecil (1 Kernel 3&times;3&times;3 + Bias = 28 param), merangkai layer CNN, membedakan Parameters vs Hyperparameters, lalu mengadu 5 variasi di Validation.",
            chips=[
                ("1", "Unit Terkecil: 1 Kernel", "28 Parameters (mesin) vs setelan manusia"),
                ("2", "Layer CNN &amp; Tensor", "Alur 224&rarr;96&rarr;48&rarr;24&rarr;12 &amp; fungsi tiap layer"),
                ("3", "Conv2D vs GAP vs Flatten", "Kenapa param bisa 101K atau meledak 9,53M"),
                ("4", "Seleksi 5 Kandidat CNN", "Simulator #1 + hasil nyata di 69 foto Val"),
            ],
            footer_label=footer,
            data_title="Bab 1 — Model Selection: Layers, Parameters &amp; Hyperparameters",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 1 (16.0 menit): alur bottom-up dari 1 Kernel 3x3x3 + Bias hingga seleksi 5 konfigurasi CNN biasa.",
        )
    )

    # =========================================================================
    # S06 · 1.1 UNIT TERKECIL: 1 KERNEL 3x3x3 + 1 BIAS = 28 PARAMETERS + LIVE LAB! (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.1 Unit Terkecil — 1 Kernel 3x3x3 + Bias = 28 Parameters" data-notes="Alokasi waktu: 2.0 menit. Mulai dari bagian terkecil CNN: 1 foto Elsa punya 3 kanal warna (R,G,B). 1 Kernel 3x3 otomatis memiliki 3x3x3 = 27 Weights + 1 Bias = tepat 28 Parameters! Ajak peserta mengklik tombol Ukuran Kernel (3x3 vs 5x5) dan Jumlah Filter (1/16/32/64/128) di kanan untuk merasakan sendiri beda Hyperparameter vs Parameters.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.1 &middot; UNIT TERKECIL PARAMETERS &amp; HYPERPARAMETERS</div>
      <h2>Mulai dari Unit Terkecil: <span class="hl-blue">1 Kernel 3&times;3&times;3</span> + <span class="hl-green">1 Bias</span> = <span class="hl-red">28 Parameters</span></h2>
      <p class="subtitle">Semua jutaan angka <em>Parameters</em> di <code>model.summary()</code> berawal dari <strong>1 kotak Kernel kecil</strong> ini:</p>
      <div class="split-60-40" style="align-items:stretch; gap:14px;">
        <div class="card tint-blue" style="padding:13px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-blue"></div>
          <div style="font-family:var(--font-title); font-size:13.4px; font-weight:700; color:#1A73E8;">Anatomi 1 Filter Conv2D pada Patch 3&times;3 Foto Elsa (RGB)</div>
          <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; background:#FFF; border:1.5px solid #C6DAFC; border-radius:12px; padding:12px 13px;">
            <div style="text-align:center;">
              <img src="assets/P05/thumb_elsa.jpg" alt="Elsa" style="width:98px; height:98px; object-fit:cover; border-radius:10px; border:2.4px solid #4285F4;"/>
              <div style="font-size:9.8px; color:#5F6368; margin-top:4px;">Patch <code>3&times;3</code> Elsa</div>
            </div>
            <div style="font-weight:800; color:#1A73E8; font-size:18px;">&rarr;</div>
            <div style="text-align:center;">
              <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:3px;">{_patch_3x3_html(patch_gray, 31)}</div>
              <div style="font-size:9.5px; color:#5F6368; margin-top:4px;">Piksel (<code>&times;3 RGB</code>)</div>
            </div>
            <div style="font-weight:800; color:#137333; font-size:18px;">&times;</div>
            <div style="text-align:center;">
              <div style="display:flex; gap:5px; align-items:center;">
                <div style="background:#FCE8E6; border:1.6px solid #EA4335; border-radius:8px; padding:7px 8px; font-family:var(--font-code); font-size:9.8px; color:#C5221F; line-height:1.35;"><strong>R</strong><br/>3&times;3<br/>(9 w)</div>
                <div style="background:#E6F4EA; border:1.6px solid #34A853; border-radius:8px; padding:7px 8px; font-family:var(--font-code); font-size:9.8px; color:#137333; line-height:1.35;"><strong>G</strong><br/>3&times;3<br/>(9 w)</div>
                <div style="background:#E8F0FE; border:1.6px solid #4285F4; border-radius:8px; padding:7px 8px; font-family:var(--font-code); font-size:9.8px; color:#1A73E8; line-height:1.35;"><strong>B</strong><br/>3&times;3<br/>(9 w)</div>
              </div>
              <div style="font-size:10px; color:#137333; font-weight:700; margin-top:6px;">27 Weights + 1 Bias = <strong>28 Params</strong></div>
            </div>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:9px;">
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; font-size:11.6px; padding:9px 11px; line-height:1.45;">
              <strong style="color:#137333;">&#9989; Isi Kotak = Parameters</strong><br/>
              28 angka <em>Weights &amp; Bias</em> berubah otomatis tiap <em>batch</em> oleh <em>Backpropagation</em> agar Loss turun.
            </div>
            <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:11.6px; padding:9px 11px; line-height:1.45;">
              <strong style="color:#B06000;">&#9881; Ukuran &amp; Jumlah = Hyperparam</strong><br/>
              Angka <code>kernel_size=(3,3)</code> &amp; <code>filters=32</code> kita setel sendiri sebelum <code>model.fit()</code>!
            </div>
          </div>
          <div class="callout green" style="font-size:11.4px; padding:8px 11px;">
            <strong>Coba di kanan &rarr;</strong> Ubah Hyperparameter <code>kernel_size</code> &amp; <code>filters</code> untuk melihat langsung jumlah <strong>Parameters</strong> 1 layer <code>Conv2D</code>!
          </div>
        </div>

        <div class="card surface" style="padding:13px 15px; justify-content:space-between; gap:9px;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div class="card-title" style="font-size:14px; color:#137333;">Kalkulator Live 1 Layer Conv2D</div>
            <span class="pill green" style="font-size:8.8px;">INTERAKTIF</span>
          </div>
          <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:9px; padding:8px 10px; display:flex; flex-direction:column; gap:6px;">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; font-size:10.5px;">
              <strong style="color:#B06000;">Kernel (Hyper):</strong>
              <div style="display:flex; gap:4px;">
                <button type="button" class="btn-ui" id="k06-k-3" onclick="setK06Kernel(3)" style="padding:3px 9px; font-size:9.8px;">3&times;3 ★</button>
                <button type="button" class="btn-ui outline" id="k06-k-5" onclick="setK06Kernel(5)" style="padding:3px 9px; font-size:9.8px;">5&times;5</button>
              </div>
            </div>
            <div style="display:flex; justify-content:space-between; align-items:center; gap:6px; font-size:10.5px;">
              <strong style="color:#B06000;">Filters (Hyper):</strong>
              <div style="display:flex; gap:4px;">
                <button type="button" class="btn-ui outline" id="k06-f-1" onclick="setK06Filters(1)" style="padding:3px 7px; font-size:9.6px;">1</button>
                <button type="button" class="btn-ui outline" id="k06-f-16" onclick="setK06Filters(16)" style="padding:3px 7px; font-size:9.6px;">16</button>
                <button type="button" class="btn-ui" id="k06-f-32" onclick="setK06Filters(32)" style="padding:3px 7px; font-size:9.6px;">32</button>
                <button type="button" class="btn-ui outline" id="k06-f-64" onclick="setK06Filters(64)" style="padding:3px 7px; font-size:9.6px;">64</button>
              </div>
            </div>
          </div>
          <div style="background:#E6F4EA; border:1.6px solid #34A853; border-radius:10px; padding:9px 11px; text-align:center;">
            <div id="k06-formula" style="font-family:var(--font-code); font-size:10.5px; color:#3C4043;">(3&times;3&times;3 + 1 Bias) &times; 32 filters</div>
            <div id="k06-total" style="font-family:var(--font-title); font-size:24px; font-weight:800; color:#137333; margin-top:2px;">896 Parameters</div>
            <div id="k06-code" style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8; margin-top:2px;">Conv2D(32, kernel_size=(3, 3))</div>
          </div>
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:8px 10px; font-size:11px; color:#3C4043; line-height:1.48;">
            <strong>Skala 3 Blok Conv2D kita (RGB &rarr; 32 &rarr; 64 &rarr; 128):</strong><br/>
            &bull; Blok 1 <code>Conv2D(32)</code>: <code>(3&times;3&times;3+1)&times;32 = <strong>896</strong></code><br/>
            &bull; Blok 2 <code>Conv2D(64)</code>: <code>(3&times;3&times;32+1)&times;64 = <strong>18.496</strong></code><br/>
            &bull; Blok 3 <code>Conv2D(128)</code>: <code>(3&times;3&times;64+1)&times;128 = <strong>73.856</strong></code>
          </div>
          <div class="callout" style="font-size:10.8px; padding:6px 10px;">
            <strong>Langkah berikutnya:</strong> Total 3 blok Conv2D cuma <code>93.248</code> params! Lihat susunan 6 Layer CNN utuh di slide berikut.
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S07 · 1.2 LAYER-LAYER ARSITEKTUR CNN & BENTUK TENSOR 224->96->...->5 (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.2 Layer-Layer Arsitektur CNN &amp; Bentuk Tensor" data-notes="Alokasi waktu: 2.0 menit. Jelaskan seluruh layer penyusun CNN biasa sekaligus meluruskan ukuran gambar: foto disiapkan 224x224x3 lalu layer Resizing(96,96) mengecilkannya di dalam model agar cepat dilatih. Tunjukkan setiap layer yang menyimpan Parameters (Conv2D &amp; Dense) vs 0 Parameters (Rescaling, MaxPool, GAP/Flatten, Dropout).">
      <div class="kicker">BAB 1 &middot; TAHAP 1.2 &middot; ANATOMI LAYER CNN &amp; TENSOR</div>
      <h2>Rangkai Jadi Utuh: <span class="hl-blue">Layer-Layer CNN</span> &amp; Bentuk <span class="hl-green">Tensor</span></h2>
      <p class="subtitle">Foto <code>224&times;224&times;3</code> masuk ke model, diperkecil ke <code>96&times;96&times;3</code> oleh <code>Resizing</code>, lalu melewati 6 jenis layer:</p>

      <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:12px; padding:8px 11px; margin-bottom:9px; display:flex; align-items:center; justify-content:space-between; gap:7px;">
        <div style="display:flex; align-items:center; gap:7px;">
          <img src="assets/P05/thumb_elsa.jpg" alt="Elsa 224" style="width:48px; height:48px; border-radius:8px; object-fit:cover; border:2.2px solid #4285F4;"/>
          <div style="font-family:var(--font-code); font-size:9.3px; color:#1A73E8; font-weight:700; line-height:1.25;">Input<br/>224&times;224&times;3</div>
        </div>
        <svg viewBox="0 0 880 64" style="flex:1; height:62px; display:block;">
          <defs><marker id="arrL2" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#5F6368"/></marker></defs>
          <line x1="2" y1="32" x2="18" y2="32" stroke="#5F6368" stroke-width="1.8" marker-end="url(#arrL2)"/>
          <rect x="22" y="6" width="124" height="52" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.5"/>
          <text x="84" y="27" text-anchor="middle" font-family="Poppins,Arial" font-size="9.8" font-weight="700" fill="#1A73E8">1. Resize + Rescale</text>
          <text x="84" y="45" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.8" fill="#3C4043">96&times;96&times;3 | 0..1</text>
          <line x1="148" y1="32" x2="164" y2="32" stroke="#5F6368" stroke-width="1.8" marker-end="url(#arrL2)"/>
          <rect x="168" y="6" width="144" height="52" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.8"/>
          <text x="240" y="27" text-anchor="middle" font-family="Poppins,Arial" font-size="9.8" font-weight="700" fill="#137333">2. Conv2D + ReLU (&times;3)</text>
          <text x="240" y="45" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.8" fill="#3C4043">32&rarr;64&rarr;128 (93K)</text>
          <line x1="314" y1="32" x2="330" y2="32" stroke="#5F6368" stroke-width="1.8" marker-end="url(#arrL2)"/>
          <rect x="334" y="6" width="126" height="52" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.5"/>
          <text x="397" y="27" text-anchor="middle" font-family="Poppins,Arial" font-size="9.8" font-weight="700" fill="#B06000">3. MaxPool 2&times;2</text>
          <text x="397" y="45" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.8" fill="#3C4043">48&rarr;24&rarr;12&times;12&times;128</text>
          <line x1="462" y1="32" x2="478" y2="32" stroke="#5F6368" stroke-width="1.8" marker-end="url(#arrL2)"/>
          <rect x="482" y="6" width="124" height="52" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.5"/>
          <text x="544" y="27" text-anchor="middle" font-family="Poppins,Arial" font-size="9.8" font-weight="700" fill="#C5221F">4. GAP / Flatten</text>
          <text x="544" y="45" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.8" fill="#3C4043">128 vs 18.432</text>
          <line x1="608" y1="32" x2="624" y2="32" stroke="#5F6368" stroke-width="1.8" marker-end="url(#arrL2)"/>
          <rect x="628" y="6" width="102" height="52" rx="8" fill="#F3E8FD" stroke="#A142F4" stroke-width="1.5"/>
          <text x="679" y="27" text-anchor="middle" font-family="Poppins,Arial" font-size="9.8" font-weight="700" fill="#7627BB">5. Dropout</text>
          <text x="679" y="45" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.8" fill="#3C4043">rate=0.3 (0 prm)</text>
          <line x1="732" y1="32" x2="748" y2="32" stroke="#5F6368" stroke-width="1.8" marker-end="url(#arrL2)"/>
          <rect x="752" y="6" width="124" height="52" rx="8" fill="#E6F4EA" stroke="#137333" stroke-width="1.8"/>
          <text x="814" y="27" text-anchor="middle" font-family="Poppins,Arial" font-size="9.8" font-weight="700" fill="#137333">6. Dense + Softmax</text>
          <text x="814" y="45" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.8" fill="#3C4043">5 Tokoh (100%)</text>
        </svg>
      </div>

      <div class="grid-3" style="gap:10px; flex:1; align-items:stretch;">
        <div class="card surface" style="padding:11px 13px; justify-content:space-between; border-top:3.5px solid #4285F4;">
          <div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#1A73E8;">1. Resizing &amp; Rescaling</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42; margin-top:4px;">Mengecilkan <code>224&times;224</code> &rarr; <code>96&times;96</code> &amp; mengubah piksel <code>0..255</code> ke <code>0..1</code> agar gradien stabil.</div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.8px; color:#5F6368;">Bentuk: <code>(224,224,3) &rarr; (96,96,3)</code></div>
          <div class="mini-box" style="font-size:10px; padding:5px 8px; background:#F8F9FA;"><strong>0 Parameters</strong> &middot; Pra-olah cepat di model</div>
        </div>
        <div class="card surface" style="padding:11px 13px; justify-content:space-between; border-top:3.5px solid #34A853;">
          <div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333;">2. Conv2D + ReLU</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42; margin-top:4px;">Menggeser kernel <code>3&times;3</code> mencari tepi, warna gaun, &amp; wajah; <code>ReLU</code> membuang skor negatif.</div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.8px; color:#5F6368;">Blok 1&ndash;3: <code>32 &rarr; 64 &rarr; 128</code> filter</div>
          <div class="mini-box" style="font-size:10px; padding:5px 8px; background:#E6F4EA; border-color:#A8DAB5; color:#137333;"><strong>Punya Parameters</strong> (93.248 bobot Kernel)</div>
        </div>
        <div class="card surface" style="padding:11px 13px; justify-content:space-between; border-top:3.5px solid #FBBC04;">
          <div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#B06000;">3. MaxPooling2D (2&times;2)</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42; margin-top:4px;">Mengambil nilai tertinggi tiap jendela <code>2&times;2</code> untuk menciutkan peta <code>50%</code> per blok.</div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.8px; color:#5F6368;">Spasial: <code>96 &rarr; 48 &rarr; 24 &rarr; 12</code></div>
          <div class="mini-box" style="font-size:10px; padding:5px 8px; background:#F8F9FA;"><strong>0 Parameters</strong> &middot; Hemat RAM &amp; tahan geser</div>
        </div>
        <div class="card surface" style="padding:11px 13px; justify-content:space-between; border-top:3.5px solid #EA4335;">
          <div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#C5221F;">4. GAP vs Flatten</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42; margin-top:4px;">Mengubah kubus <code>12&times;12&times;128</code> menjadi vektor 1D sebelum masuk ke lapisan <code>Dense</code>.</div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.8px; color:#5F6368;"><code>GAP=128</code> vs <code>Flatten=18.432</code></div>
          <div class="mini-box" style="font-size:10px; padding:5px 8px; background:#FCE8E6; border-color:#F6AEA9; color:#C5221F;"><strong>0 Parameters</strong>, penentu besar Dense!</div>
        </div>
        <div class="card surface" style="padding:11px 13px; justify-content:space-between; border-top:3.5px solid #A142F4;">
          <div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#7627BB;">5. Dropout (Regularisasi)</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42; margin-top:4px;">Mematikan acak <code>30%</code> neuron saat Train agar CNN tidak bergantung pada satu ciri meja saja.</div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.8px; color:#5F6368;">Aktif di Train &middot; Mati di Val/Test</div>
          <div class="mini-box" style="font-size:10px; padding:5px 8px; background:#F8F9FA;"><strong>0 Parameters</strong> &middot; Rate = Hyperparameter</div>
        </div>
        <div class="card surface" style="padding:11px 13px; justify-content:space-between; border-top:3.5px solid #137333;">
          <div>
            <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333;">6. Dense + Softmax (5 Kelas)</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42; margin-top:4px;">Menggabungkan seluruh ciri visual lalu mengubahnya menjadi peluang 5 tokoh (total <code>100%</code>).</div>
          </div>
          <div style="font-family:var(--font-code); font-size:9.8px; color:#5F6368;">Output: <code>[P_Ann, P_Els, P_Chr, P_Ola, P_Sve]</code></div>
          <div class="mini-box" style="font-size:10px; padding:5px 8px; background:#E6F4EA; border-color:#A8DAB5; color:#137333;"><strong>Punya Parameters</strong> (8K s.d. 9,44M!)</div>
        </div>
      </div>
      <div class="callout" style="font-size:11.4px; padding:6px 11px; margin-top:8px;">
        <strong>Langkah berikutnya:</strong> Kenapa Layer #4 (<code>GAP</code> vs <code>Flatten</code>) yang punya 0 parameter justru membuat total bobot meledak dari <code>101K</code> ke <code>9,53M</code>? Lihat bedahnya!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S08 · 1.3 CONV2D HEMAT VS GAP VS FLATTEN+DENSE MELEDAK (2.0m — FULL-FILL SVG!)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.3 Conv2D (Hemat) vs GAP vs Flatten + Dense" data-notes="Alokasi waktu: 2.0 menit. Tunjukkan secara visual dari mana perbedaan raksasa jumlah Parameters pada CNN biasa berasal: 3 blok Conv2D (32->64->128) hanya memakan 93.248 params karena Parameter Sharing, tetapi begitu keluar kubus 12x12x128, pilihan GAP (128 angka) vs Flatten (18.432 angka) membuat bobot Head melonjak drastis dari 8 ribu menjadi 2,36 juta hingga 9,44 juta!">
      <div class="kicker">BAB 1 &middot; TAHAP 1.3 &middot; DI MANA PARAMETERS MELEDAK?</div>
      <h2>Kenapa <span class="hl-blue">Conv2D</span> Hemat, tapi <span class="hl-red">Flatten + Dense</span> Bisa Meledak?</h2>
      <p class="subtitle">Semua 3 blok <code>Conv2D(32&rarr;64&rarr;128)</code> cuma memakai <strong>93.248 params</strong> (<code>0,36 MB</code>). Ledakan terjadi tepat setelah kubus <code>12&times;12&times;128</code>!</p>

      <div class="card surface" style="padding:12px 14px; flex:1; justify-content:space-between; gap:10px;">
        <div style="flex:1; min-height:0; display:flex; align-items:center; justify-content:center;">
          <svg viewBox="0 0 980 330" style="width:100%; height:100%; max-height:350px; display:block;">
            <defs><marker id="arrG" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#5F6368"/></marker></defs>
            <!-- LEFT: Shared Conv2D Base -->
            <rect x="8" y="44" width="234" height="242" rx="15" fill="#E8F0FE" stroke="#4285F4" stroke-width="2.2"/>
            <text x="125" y="76" text-anchor="middle" font-family="Poppins,Arial" font-size="13.5" font-weight="800" fill="#1A73E8">3 Blok Conv2D + MaxPool</text>
            <text x="125" y="98" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="11" fill="#202124">32 &rarr; 64 &rarr; 128 filter (3&times;3)</text>
            <!-- Mini 3D feature map stack illustration -->
            <rect x="64" y="114" width="76" height="58" rx="6" fill="#D2E3FC" stroke="#4285F4" stroke-width="1.3"/>
            <rect x="76" y="122" width="76" height="58" rx="6" fill="#A8C7FA" stroke="#1A73E8" stroke-width="1.3"/>
            <rect x="88" y="130" width="76" height="58" rx="6" fill="#FFFFFF" stroke="#1A73E8" stroke-width="1.8"/>
            <text x="126" y="156" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="12" font-weight="800" fill="#1A73E8">12&times;12</text>
            <text x="126" y="175" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10.5" font-weight="700" fill="#3C4043">&times; 128 peta</text>
            <rect x="24" y="204" width="202" height="64" rx="10" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
            <text x="125" y="228" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#137333">Parameter Sharing!</text>
            <text x="125" y="248" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="11.5" font-weight="700" fill="#202124">Cuma 93.248 params</text>
            <text x="125" y="262" text-anchor="middle" font-family="Roboto,Arial" font-size="9.5" fill="#137333">(0,36 MB &mdash; sangat hemat)</text>

            <!-- 3 BRANCH ARROWS -->
            <path d="M 244 122 C 276 122, 276 56, 312 56" fill="none" stroke="#1A73E8" stroke-width="2.6" marker-end="url(#arrG)"/>
            <path d="M 244 165 L 312 165" fill="none" stroke="#137333" stroke-width="3" marker-end="url(#arrG)"/>
            <path d="M 244 208 C 276 208, 276 274, 312 274" fill="none" stroke="#EA4335" stroke-width="2.6" marker-end="url(#arrG)"/>

            <!-- OPTION 1: GAP -->
            <rect x="316" y="10" width="656" height="92" rx="13" fill="#F8FAFF" stroke="#4285F4" stroke-width="1.8"/>
            <rect x="328" y="24" width="150" height="64" rx="9" fill="#E8F0FE" stroke="#4285F4"/>
            <text x="403" y="49" text-anchor="middle" font-family="Poppins,Arial" font-size="12" font-weight="800" fill="#1A73E8">Opsi A: GAP</text>
            <text x="403" y="70" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10.2" fill="#202124">12&times;12 &rarr; 1 rata-rata</text>
            <text x="494" y="61" text-anchor="middle" font-family="Poppins,Arial" font-size="16" font-weight="700" fill="#5F6368">&rarr;</text>
            <rect x="510" y="24" width="194" height="64" rx="9" fill="#FFFFFF" stroke="#DADCE0"/>
            <text x="607" y="49" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="12" font-weight="700" fill="#1A73E8">128 &times; Dense(64)</text>
            <text x="607" y="70" text-anchor="middle" font-family="Roboto,Arial" font-size="10.2" fill="#5F6368">Head cuma 8.581 params</text>
            <rect x="718" y="24" width="242" height="64" rx="9" fill="#E8F0FE" stroke="#C6DAFC"/>
            <text x="839" y="48" text-anchor="middle" font-family="Poppins,Arial" font-size="12.2" font-weight="800" fill="#1A73E8">Total: {_id_int(gap_m['total_params'])} ({gap_m['size_mb']} MB)</text>
            <text x="839" y="70" text-anchor="middle" font-family="Roboto,Arial" font-size="10.6" fill="#3C4043">Super ringan &middot; Val Acc: <tspan font-weight="700">{gap_m['val_acc']}%</tspan></text>

            <!-- OPTION 2: FLATTEN + DENSE 128 (WINNER) -->
            <rect x="316" y="119" width="656" height="92" rx="13" fill="#F5FBF7" stroke="#34A853" stroke-width="2.6"/>
            <rect x="328" y="133" width="150" height="64" rx="9" fill="#E6F4EA" stroke="#34A853"/>
            <text x="403" y="158" text-anchor="middle" font-family="Poppins,Arial" font-size="12" font-weight="800" fill="#137333">Opsi B: Flatten ★</text>
            <text x="403" y="179" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10.2" fill="#202124">Jaga posisi spasial</text>
            <text x="494" y="170" text-anchor="middle" font-family="Poppins,Arial" font-size="16" font-weight="700" fill="#137333">&rarr;</text>
            <rect x="510" y="133" width="194" height="64" rx="9" fill="#FFFFFF" stroke="#A8DAB5"/>
            <text x="607" y="158" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="12" font-weight="700" fill="#137333">18.432 &times; Dense(128)</text>
            <text x="607" y="179" text-anchor="middle" font-family="Roboto,Arial" font-size="10.2" fill="#137333">Head = 2.360.069 params</text>
            <rect x="718" y="133" width="242" height="64" rx="9" fill="#E6F4EA" stroke="#34A853"/>
            <text x="839" y="157" text-anchor="middle" font-family="Poppins,Arial" font-size="12.2" font-weight="800" fill="#137333">Total: {_id_int(win_c['total_params'])} ({win_c['size_mb']} MB)</text>
            <text x="839" y="179" text-anchor="middle" font-family="Roboto,Arial" font-size="10.6" font-weight="700" fill="#137333">★ Pemenang Val: {win_c['val_acc']}% (Sweet Spot!)</text>

            <!-- OPTION 3: FLATTEN + DENSE 512 (OVERFIT) -->
            <rect x="316" y="228" width="656" height="92" rx="13" fill="#FFF8F7" stroke="#EA4335" stroke-width="1.8"/>
            <rect x="328" y="242" width="150" height="64" rx="9" fill="#FCE8E6" stroke="#EA4335"/>
            <text x="403" y="267" text-anchor="middle" font-family="Poppins,Arial" font-size="12" font-weight="800" fill="#C5221F">Opsi C: Raksasa</text>
            <text x="403" y="288" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10.2" fill="#202124">Flatten + 512 unit</text>
            <text x="494" y="279" text-anchor="middle" font-family="Poppins,Arial" font-size="16" font-weight="700" fill="#C5221F">&rarr;</text>
            <rect x="510" y="242" width="194" height="64" rx="9" fill="#FFFFFF" stroke="#F6AEA9"/>
            <text x="607" y="267" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="12" font-weight="700" fill="#C5221F">18.432 &times; Dense(512)</text>
            <text x="607" y="288" text-anchor="middle" font-family="Roboto,Arial" font-size="10.2" fill="#C5221F">Head = 9.440.261 params!</text>
            <rect x="718" y="242" width="242" height="64" rx="9" fill="#FCE8E6" stroke="#F6AEA9"/>
            <text x="839" y="266" text-anchor="middle" font-family="Poppins,Arial" font-size="12.2" font-weight="800" fill="#C5221F">Total: {_id_int(rks['total_params'])} ({rks['size_mb']} MB)</text>
            <text x="839" y="288" text-anchor="middle" font-family="Roboto,Arial" font-size="10.6" fill="#C5221F">Terlalu rakus &rarr; Overfit (Val {rks['val_acc']}%)</text>
          </svg>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center; gap:10px;">
          <div class="mini-box" style="flex:1; font-size:11.2px; background:#F8F9FA; padding:7px 11px;">
            <strong>Rumus Ukuran File (.keras):</strong> <code>Total Params &times; 4 byte (float32) / 1024&sup2;</code> &rarr; <code>2,45M</code> = <code>9,36 MB</code>; <code>9,53M</code> = <code>36,37 MB</code>!
          </div>
          <div class="callout" style="flex:1; font-size:11.2px; padding:7px 11px;">
            <strong>Langkah berikutnya:</strong> Mana yang diubah mesin (<em>Parameters</em>) vs mana yang kita atur (<em>Hyperparameters</em>)?
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S09 · 1.4 PARAMETERS VS HYPERPARAMETERS LANGSUNG DI TUBUH CNN (1.5m — FULL FILL!)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.4 Parameters vs Hyperparameters pada CNN" data-notes="Alokasi waktu: 1.5 menit. Tegaskan perbedaan Parameters (angka Weights &amp; Bias yang diubah otomatis mesin saat model.fit()) vs Hyperparameters (setelan manusia sebelum training). Tunjukkan peta langsung pada tubuh CNN beserta bukti nyata Dataset Frozen Final: dengan 101.829 Parameters yang sama persis, mengganti 1 Hyperparameter (LR=1e-2 menjadi LR=1e-3) menaikkan Val dari 23.2% ke 31.9%!">
      <div class="kicker">BAB 1 &middot; TAHAP 1.4 &middot; INTI MODEL SELECTION CNN</div>
      <h2>Jangan Tertukar: <span class="hl-green">Parameters</span> vs <span class="hl-red">Hyperparameters</span></h2>

      <div style="background:#FFFFFF; border:1.5px solid #DADCE0; border-radius:12px; padding:8px 12px; margin-bottom:10px;">
        <svg viewBox="0 0 960 116" style="width:100%; height:112px; display:block;">
          <text x="12" y="20" font-family="Poppins,Arial" font-size="10.6" font-weight="700" fill="#B06000">&#9881; HYPERPARAMETERS (Kita setel SEBELUM model.fit()):</text>
          <rect x="342" y="5" width="146" height="24" rx="12" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.4"/>
          <text x="415" y="21" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#B06000">filters=32,64,128</text>
          <rect x="498" y="5" width="118" height="24" rx="12" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.4"/>
          <text x="557" y="21" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#B06000">GAP vs Flatten</text>
          <rect x="626" y="5" width="108" height="24" rx="12" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.4"/>
          <text x="680" y="21" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#B06000">Dropout=0.3</text>
          <rect x="744" y="5" width="204" height="24" rx="12" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.5"/>
          <text x="846" y="21" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#C5221F">LR=1e-3 &middot; Batch=16 &middot; Epochs</text>

          <line x1="415" y1="30" x2="415" y2="45" stroke="#FBBC04" stroke-width="1.7" stroke-dasharray="3,2"/>
          <line x1="557" y1="30" x2="557" y2="45" stroke="#FBBC04" stroke-width="1.7" stroke-dasharray="3,2"/>
          <line x1="680" y1="30" x2="680" y2="45" stroke="#FBBC04" stroke-width="1.7" stroke-dasharray="3,2"/>
          <line x1="846" y1="30" x2="846" y2="45" stroke="#EA4335" stroke-width="1.7" stroke-dasharray="3,2"/>

          <rect x="12" y="46" width="150" height="34" rx="8" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.4"/>
          <text x="87" y="67" text-anchor="middle" font-family="Poppins,Arial" font-size="10.4" font-weight="700" fill="#1A73E8">Foto Elsa 96&times;96&times;3</text>
          <text x="176" y="67" text-anchor="middle" font-family="Poppins,Arial" font-size="13" font-weight="700" fill="#5F6368">&rarr;</text>
          <rect x="190" y="46" width="266" height="34" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
          <text x="323" y="67" text-anchor="middle" font-family="Poppins,Arial" font-size="10.4" font-weight="700" fill="#137333">Conv2D(32&rarr;64&rarr;128) + MaxPool</text>
          <text x="470" y="67" text-anchor="middle" font-family="Poppins,Arial" font-size="13" font-weight="700" fill="#5F6368">&rarr;</text>
          <rect x="484" y="46" width="136" height="34" rx="8" fill="#F8F9FA" stroke="#DADCE0" stroke-width="1.4"/>
          <text x="552" y="67" text-anchor="middle" font-family="Poppins,Arial" font-size="10.4" font-weight="700" fill="#3C4043">Flatten / GAP</text>
          <text x="634" y="67" text-anchor="middle" font-family="Poppins,Arial" font-size="13" font-weight="700" fill="#5F6368">&rarr;</text>
          <rect x="646" y="46" width="70" height="34" rx="8" fill="#F3E8FD" stroke="#A142F4" stroke-width="1.4"/>
          <text x="681" y="67" text-anchor="middle" font-family="Poppins,Arial" font-size="9.6" font-weight="700" fill="#7627BB">Drop</text>
          <text x="728" y="67" text-anchor="middle" font-family="Poppins,Arial" font-size="13" font-weight="700" fill="#5F6368">&rarr;</text>
          <rect x="740" y="46" width="208" height="34" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
          <text x="844" y="67" text-anchor="middle" font-family="Poppins,Arial" font-size="10.4" font-weight="700" fill="#137333">Dense(128) &rarr; Softmax(5)</text>

          <line x1="323" y1="81" x2="323" y2="91" stroke="#34A853" stroke-width="2"/>
          <line x1="844" y1="81" x2="844" y2="91" stroke="#34A853" stroke-width="2"/>
          <text x="12" y="106" font-family="Poppins,Arial" font-size="10.6" font-weight="700" fill="#137333">&#9989; PARAMETERS (Dipelajari otomatis mesin):</text>
          <rect x="260" y="90" width="246" height="22" rx="11" fill="#E6F4EA" stroke="#34A853"/>
          <text x="383" y="105" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.2" font-weight="700" fill="#137333">Kernel Weights &amp; Bias Conv2D (93K)</text>
          <rect x="716" y="90" width="232" height="22" rx="11" fill="#E6F4EA" stroke="#34A853"/>
          <text x="832" y="105" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.2" font-weight="700" fill="#137333">Weights &amp; Bias Dense (8K / 2,36M)</text>
        </svg>
      </div>

      <div class="grid-2" style="flex:1; align-items:stretch; gap:14px;">
        <div class="card tint-green" style="padding:13px 16px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">DIPELAJARI MESIN OTOMATIS</span>
            <div class="card-title" style="margin-top:6px; font-size:15.5px; color:#137333;">Model Parameters</div>
            <p class="card-body" style="font-size:12px; margin-top:4px;"><strong>Analogi:</strong> Takaran bumbu di dalam adonan yang dikoreksi otomatis setiap <em>batch</em> oleh <em>Backpropagation + Adam</em>.</p>
          </div>
          <div style="display:flex; flex-direction:column; gap:5px; font-size:11.2px;">
            <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:6px 9px;"><strong>1. Kernel Conv2D:</strong> penyaring tepi, warna, &amp; tekstur (<code>93.248</code> angka)</div>
            <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:6px 9px;"><strong>2. Bobot &amp; Bias Dense:</strong> pengambil keputusan 5 tokoh (<code>2,36M</code> angka)</div>
            <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:6px 9px;"><strong>3. Disimpan di Disk:</strong> langsung menentukan ukuran file <code>.keras</code> (MB)</div>
          </div>
          <div class="mini-box" style="font-size:10.8px; background:#E6F4EA; border-color:#34A853; color:#137333;">Dihitung otomatis oleh Keras lewat <code>model.count_params()</code>.</div>
        </div>
        <div class="card tint-red" style="padding:13px 16px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <span class="pill red">DISETEL MANUSIA SEBELUM LATIH</span>
            <div class="card-title" style="margin-top:6px; font-size:15.5px; color:#C5221F;">Hyperparameters</div>
            <p class="card-body" style="font-size:12px; margin-top:4px;"><strong>Analogi:</strong> Setelan resep &amp; suhu oven oleh koki sebelum tombol mulai ditekan &mdash; tidak diubah oleh gradien.</p>
          </div>
          <div style="display:flex; flex-direction:column; gap:5px; font-size:11.2px;">
            <div class="mini-box" style="background:#FFF; border-color:#F6AEA9; padding:6px 9px;"><strong>1. Arsitektur:</strong> jumlah blok, filter (<code>32&rarr;128</code>), &amp; <code>GAP vs Flatten</code></div>
            <div class="mini-box" style="background:#FFF; border-color:#F6AEA9; padding:6px 9px;"><strong>2. Training:</strong> <code>Learning Rate</code>, <code>Batch Size=16</code>, &amp; batas <code>Epochs</code></div>
            <div class="mini-box" style="background:#FCE8E6; border-color:#EA4335; padding:6px 9px; color:#C5221F;"><strong>Bukti Nyata:</strong> Params tetap <code>101.829</code>, ubah <code>LR 1e-2&rarr;1e-3</code> angkat Val <strong>{bad_lr['val_acc']}% &rarr; {gap_m['val_acc']}%</strong>!</div>
          </div>
          <div class="mini-box" style="font-size:10.8px; background:#FFF; border-color:#F6AEA9; color:#C5221F;"><strong>Langkah berikutnya:</strong> Bagaimana memilih kapasitas CNN agar pas dengan {sp['train']['total']} foto?</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S10 · 1.5 KAPASITAS MODEL: UNDERFITTING, SWEET SPOT & OVERFITTING (1.5m — BIGGER SVGs!)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="1.5 Konsep Model Selection &amp; Kapasitas CNN" data-notes="Alokasi waktu: 1.5 menit. Jelaskan konsep Sweet Spot kapasitas Parameters CNN lewat 3 sketsa kurva fit visual (Underfitting, Sweet Spot, Overfitting) dan angka nyata Dataset Frozen Final (5.701 vs 2,45M vs 9,53M).">
      <div class="kicker">BAB 1 &middot; TAHAP 1.5 &middot; KAPASITAS MODEL &amp; SWEET SPOT</div>
      <h2>Pilih <span class="hl-blue">Kapasitas CNN</span> yang Pas untuk {sp['train']['total']} Foto Latih</h2>
      <p class="subtitle"><strong>Model Selection</strong> adalah mencari keseimbangan antara <em>Parameters</em> &amp; <em>Hyperparameters</em> di <strong>Validation Set</strong>:</p>
      <div class="grid-3" style="flex:1; align-items:stretch; gap:14px;">
        <div class="card tint-red" style="padding:14px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <span class="pill red">UNDERFITTING &middot; TERLALU MINI</span>
            <div class="card-title" style="margin-top:6px; font-size:15.5px; color:#C5221F;">Terlalu Sedikit Parameters</div>
          </div>
          <svg viewBox="0 0 240 132" style="width:100%; height:132px; background:#FFF; border:1.4px solid #F6AEA9; border-radius:10px;">
            <line x1="20" y1="106" x2="224" y2="106" stroke="#DADCE0" stroke-width="1.2"/>
            <line x1="20" y1="14" x2="20" y2="106" stroke="#DADCE0" stroke-width="1.2"/>
            <circle cx="40" cy="92" r="5" fill="#4285F4"/><circle cx="76" cy="66" r="5" fill="#4285F4"/><circle cx="118" cy="36" r="5" fill="#4285F4"/>
            <circle cx="164" cy="46" r="5" fill="#4285F4"/><circle cx="204" cy="84" r="5" fill="#4285F4"/>
            <line x1="24" y1="70" x2="220" y2="56" stroke="#EA4335" stroke-width="3"/>
            <text x="122" y="124" text-anchor="middle" font-family="Poppins,Arial" font-size="9.5" font-weight="700" fill="#C5221F">Garis terlalu kaku &mdash; gagal menangkap pola</text>
          </svg>
          <p class="card-body" style="font-size:12px; line-height:1.48;">Filter terlalu sedikit membuat CNN tidak mampu membedakan bentuk wajah &amp; gaun. <strong>Train &amp; Val sama-sama rendah.</strong></p>
          <div class="mini-box" style="font-size:11px; color:#C5221F; background:#FFF; border-color:#F6AEA9;"><strong>Nyata:</strong> <code>{kcl['label']}</code> (<code>{_id_int(kcl['total_params'])}</code> params) &rarr; Val <strong>{kcl['val_acc']}%</strong></div>
        </div>
        <div class="card tint-green" style="padding:14px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <span class="pill green">SWEET SPOT &middot; SEIMBANG ★</span>
            <div class="card-title" style="margin-top:6px; font-size:15.5px; color:#137333;">Kapasitas &amp; LR Pas</div>
          </div>
          <svg viewBox="0 0 240 132" style="width:100%; height:132px; background:#FFF; border:1.4px solid #A8DAB5; border-radius:10px;">
            <line x1="20" y1="106" x2="224" y2="106" stroke="#DADCE0" stroke-width="1.2"/>
            <line x1="20" y1="14" x2="20" y2="106" stroke="#DADCE0" stroke-width="1.2"/>
            <circle cx="40" cy="92" r="5" fill="#4285F4"/><circle cx="76" cy="66" r="5" fill="#4285F4"/><circle cx="118" cy="36" r="5" fill="#4285F4"/>
            <circle cx="164" cy="46" r="5" fill="#4285F4"/><circle cx="204" cy="84" r="5" fill="#4285F4"/>
            <path d="M 28 96 Q 120 12 214 88" fill="none" stroke="#34A853" stroke-width="3.2"/>
            <text x="122" y="124" text-anchor="middle" font-family="Poppins,Arial" font-size="9.5" font-weight="700" fill="#137333">Kurva mulus &mdash; generalisasi paling baik!</text>
          </svg>
          <p class="card-body" style="font-size:12px; line-height:1.48;">Filter <code>32&rarr;64&rarr;128</code>, <code>Flatten+Dense(128)</code>, &amp; <code>LR=1e-3</code> cukup kaya fitur spasial tanpa berlebihan di RAM.</p>
          <div class="mini-box" style="font-size:11px; color:#137333; background:#FFF; border-color:#A8DAB5;"><strong>Nyata:</strong> <code>{win['label']}</code> (<code>{win_c['size_mb']} MB</code>) &rarr; Val <strong>{win['val_acc']}%</strong>!</div>
        </div>
        <div class="card tint-yellow" style="padding:14px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-yellow"></div>
          <div>
            <span class="pill yellow">OVERFITTING &middot; TERLALU RAKUS</span>
            <div class="card-title" style="margin-top:6px; font-size:15.5px; color:#B06000;">Terlalu Banyak Parameters</div>
          </div>
          <svg viewBox="0 0 240 132" style="width:100%; height:132px; background:#FFF; border:1.4px solid #FDE293; border-radius:10px;">
            <line x1="20" y1="106" x2="224" y2="106" stroke="#DADCE0" stroke-width="1.2"/>
            <line x1="20" y1="14" x2="20" y2="106" stroke="#DADCE0" stroke-width="1.2"/>
            <circle cx="40" cy="92" r="5" fill="#4285F4"/><circle cx="76" cy="66" r="5" fill="#4285F4"/><circle cx="118" cy="36" r="5" fill="#4285F4"/>
            <circle cx="164" cy="46" r="5" fill="#4285F4"/><circle cx="204" cy="84" r="5" fill="#4285F4"/>
            <path d="M 26 66 L 40 92 L 58 28 L 76 66 L 98 92 L 118 36 L 142 18 L 164 46 L 184 96 L 204 84 L 220 26" fill="none" stroke="#E37400" stroke-width="2.6"/>
            <text x="122" y="124" text-anchor="middle" font-family="Poppins,Arial" font-size="9.5" font-weight="700" fill="#B06000">Zig-zag menghafal noise latar Train!</text>
          </svg>
          <p class="card-body" style="font-size:12px; line-height:1.48;"><code>Dense(512)</code> dengan 9,53 juta bobot pada {sp['train']['total']} foto mudah menghafal latihan tapi jatuh di Validation.</p>
          <div class="mini-box" style="font-size:11px; color:#B06000; background:#FFF; border-color:#FDE293;"><strong>Nyata:</strong> <code>{rks['label']}</code> (<code>{rks['size_mb']} MB</code>) &rarr; Val <strong>{rks['val_acc']}%</strong></div>
        </div>
      </div>
      <div class="callout" style="font-size:11.4px; padding:6px 11px; margin-top:8px;">
        <strong>Langkah berikutnya:</strong> Mari coba sendiri mengklik ke-5 konfigurasi CNN nyata pada <strong>Simulator #1</strong>!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S11 · 1.6 SIMULATOR #1 INTERAKTIF: LAB PARAMETERS & HYPERPARAMETERS CNN (2.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-select-slide" data-title="1.6 Simulator #1 — Lab Parameters &amp; Hyperparameters CNN" data-notes="Alokasi waktu: 2.5 menit. Klik satu per satu 5 variasi CNN Biasa (CNN Kecil, LR=1e-2, GAP LR=1e-3, Flatten LR=1e-3, CNN Raksasa) untuk melihat perubahan Parameters, Hyperparameters, ukuran MB, Val Acc nyata, dan posisinya pada kurva Sweet Spot.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.6 &middot; SIMULATOR #1 INTERAKTIF</div>
      <h2>Simulator #1: <span class="hl-blue">Lab Parameters</span> &amp; <span class="hl-green">Hyperparameters CNN</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-sel-1" style="padding:10px 13px; gap:6px;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#1A73E8;">1. Pilih Konfigurasi CNN Biasa</div>
            <div style="display:flex; flex-wrap:wrap; gap:5px;">
              <button type="button" class="btn-ui outline" id="sel-btn-cnn_kecil" onclick="setSelectCand('cnn_kecil')" style="padding:4px 7px; font-size:9.8px;">CNN Kecil</button>
              <button type="button" class="btn-ui outline" id="sel-btn-cnn_bad_lr" onclick="setSelectCand('cnn_bad_lr')" style="padding:4px 7px; font-size:9.8px;">CNN LR=1e-2</button>
              <button type="button" class="btn-ui outline" id="sel-btn-cnn_sedang_gap" onclick="setSelectCand('cnn_sedang_gap')" style="padding:4px 7px; font-size:9.8px;">CNN GAP LR=1e-3</button>
              <button type="button" class="btn-ui" id="sel-btn-cnn_sweet_flat" onclick="setSelectCand('cnn_sweet_flat')" style="padding:4px 7px; font-size:9.8px;">CNN Flatten &#9733;</button>
              <button type="button" class="btn-ui outline" id="sel-btn-cnn_raksasa" onclick="setSelectCand('cnn_raksasa')" style="padding:4px 7px; font-size:9.8px;">CNN Raksasa</button>
            </div>
          </div>
          <div class="card surface sync-card" id="sc-sel-2" style="padding:10px 13px; gap:5px;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#B06000;">2. Setelan Hyperparameters &amp; Parameters</div>
            <div id="sel-param-breakdown" style="font-size:11.2px; color:#3C4043; line-height:1.45;">Memuat rincian parameter CNN...</div>
          </div>
          <div class="card surface sync-card" id="sc-sel-3" style="padding:10px 13px; gap:5px;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#137333;">3. Diagnosis di Dataset Frozen Final</div>
            <div id="sel-diagnosis" style="font-size:11.3px; color:#202124; line-height:1.42;">Memuat diagnosis...</div>
          </div>
          <div class="sim-bar pdf-keep-ui" style="gap:6px;">
            <button type="button" class="btn-ui" id="sel-play-btn" onclick="toggleSelectPlay()" style="padding:5px 10px; font-size:10.6px; background:#34A853; border-color:#34A853;">&#9654; Play 5 Kandidat</button>
            <button type="button" class="btn-ui outline" onclick="stepSelectCand()" style="padding:5px 10px; font-size:10.6px;">&#9197; Next</button>
            <button type="button" class="btn-ui outline" onclick="setSelectCand('cnn_sweet_flat')" style="padding:5px 10px; font-size:10.6px;">&#8634; Reset</button>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
            <span class="pill blue" id="sel-title-pill" style="font-size:10.5px;">Kandidat: {win['label']}</span>
            <span class="pill green" id="sel-verdict-pill" style="font-size:10px;">Pemenang Validation</span>
          </div>
          <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:6px; text-align:center;">
            <div class="mini-box" style="padding:6px 4px; background:#E8F0FE; border-color:#C6DAFC;">
              <div id="sel-k-tot" style="font-family:var(--font-title); font-size:15px; font-weight:700; color:#1A73E8;">2,45M</div>
              <div style="font-size:9px; color:#5F6368;">Total Params</div>
            </div>
            <div class="mini-box" style="padding:6px 4px; background:#FEF7E0; border-color:#FDE293;">
              <div id="sel-k-hyp" style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#B06000;">Flatten &middot; 1e-3</div>
              <div style="font-size:9px; color:#5F6368;">Hyperparam Kunci</div>
            </div>
            <div class="mini-box" style="padding:6px 4px; background:#F8F9FA;">
              <div id="sel-k-mb" style="font-family:var(--font-title); font-size:15px; font-weight:700; color:#202124;">{win_c['size_mb']} MB</div>
              <div style="font-size:9px; color:#5F6368;">Ukuran Model</div>
            </div>
            <div class="mini-box" style="padding:6px 4px; background:#E6F4EA; border-color:#A8DAB5;">
              <div id="sel-k-val" style="font-family:var(--font-title); font-size:15px; font-weight:700; color:#137333;">{win['val_acc']}%</div>
              <div style="font-size:9px; color:#5F6368;">Val Acc Nyata</div>
            </div>
          </div>
          <div style="flex:1; min-height:0; display:flex; align-items:center; justify-content:center; background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:6px;">
            <svg id="sel-svg" viewBox="0 0 540 230" style="width:100%; height:100%; max-height:230px; display:block;"></svg>
          </div>
          <div id="sel-bottom-note" style="font-size:10.6px; color:#3C4043; background:#F8F9FA; border:1px solid #DADCE0; border-radius:8px; padding:5px 9px; text-align:center;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S12 · 1.7 HASIL SELEKSI 5 KANDIDAT CNN (MINI ARCHITECTURE STACK SVG — ZERO BAR CHART!) (2.5m)
    # =========================================================================
    cand_cards = []
    card_themes = {
        "cnn_kecil": ("#FFF8F7", "#EA4335", "#C5221F", "Underfit", "2 Blok (16&rarr;32)", 2, "GAP", 14),
        "cnn_bad_lr": ("#FFFDF5", "#FBBC04", "#B06000", "LR Gagal", "3 Blok (32&rarr;128)", 3, "GAP", 18),
        "cnn_sedang_gap": ("#F8FAFF", "#4285F4", "#1A73E8", "Ringan GAP", "3 Blok (32&rarr;128)", 3, "GAP", 18),
        "cnn_sweet_flat": ("#E6F4EA", "#34A853", "#137333", "★ PEMENANG", "3 Blok (32&rarr;128)", 3, "Flat 128", 34),
        "cnn_raksasa": ("#FFF8F7", "#EA4335", "#C5221F", "Overfit", "3 Blok (32&rarr;128)", 3, "Dense 512", 54),
    }
    for c in cands:
        bg_c, brd_c, txt_c, tag_c, blk_txt, n_blk, head_lbl, head_h = card_themes[c["key"]]
        is_w = c["key"] == win["key"]
        bw = "2.6px" if is_w else "1.4px"
        p_short = f"{c['total_params']/1e6:.2f}M".replace(".", ",") if c["total_params"] >= 1e6 else _id_int(c["total_params"])
        blk_svg = "".join(
            f'<rect x="{22 + bi*34}" y="12" width="28" height="26" rx="5" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.3"/>'
            f'<text x="{36 + bi*34}" y="29" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8" font-weight="700" fill="#1A73E8">C{bi+1}</text>'
            for bi in range(n_blk)
        )
        head_y = 48
        arch_svg = f"""
          <svg viewBox="0 0 144 108" style="width:100%; height:102px; background:#FFF; border:1px solid #DADCE0; border-radius:8px;">
            {blk_svg}
            <line x1="72" y1="39" x2="72" y2="47" stroke="#5F6368" stroke-width="1.6"/>
            <rect x="20" y="{head_y}" width="104" height="{head_h}" rx="7" fill="{bg_c}" stroke="{brd_c}" stroke-width="1.6"/>
            <text x="72" y="{head_y + head_h//2 + 3}" text-anchor="middle" font-family="Poppins,Arial" font-size="9.2" font-weight="800" fill="{txt_c}">{head_lbl}</text>
          </svg>"""
        cand_cards.append(f"""
        <div style="background:{bg_c}; border:{bw} solid {brd_c}; border-radius:12px; padding:10px 9px; display:flex; flex-direction:column; justify-content:space-between; gap:6px; text-align:center;">
          <div style="background:{brd_c}; color:#FFF; font-family:var(--font-title); font-size:9px; font-weight:800; padding:2.5px 6px; border-radius:999px;">{tag_c}</div>
          <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#202124; line-height:1.25;">{c['short']}</div>
          {arch_svg}
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:8px; padding:5px 4px; font-family:var(--font-code); font-size:9.3px; color:#3C4043; line-height:1.42;">
            <div>{blk_txt} &middot; LR <code>{c['lr']}</code></div>
            <div style="color:{txt_c}; font-weight:700;">{p_short} ({c['size_mb']} MB)</div>
          </div>
          <div>
            <div style="font-size:9px; color:#5F6368;">Validation Acc</div>
            <div style="font-family:var(--font-title); font-size:21px; font-weight:800; color:{txt_c}; line-height:1.1;">{c['val_acc']}%</div>
          </div>
        </div>""")

    slides.append(f"""
    <section class="slide" data-title="1.7 Hasil Seleksi 5 Kandidat CNN &amp; 4 Prinsip Emas" data-notes="Alokasi waktu: 2.5 menit. Tampilkan hasil seleksi nyata 5 konfigurasi CNN dalam format 5 kartu anatomi lengkap dengan diagram blok mini (tanpa grafik batang perbandingan), sekaligus rangkum 4 Prinsip Emas Model Selection.">
      <div class="kicker">BAB 1 &middot; TAHAP 1.7 &middot; HASIL SELEKSI NYATA &amp; 4 PRINSIP EMAS</div>
      <h2>Hasil Adu <span class="hl-blue">5 Kandidat CNN</span> di Validation ({sp['val']['total']} Foto)</h2>
      <p class="subtitle">Semua kandidat dilatih adil pada <strong>{sp['train']['total']} foto Train</strong> (<code>SEED=42</code>) &mdash; lihat langsung ukuran <em>Head</em> &amp; skor Validation-nya:</p>

      <div style="display:grid; grid-template-columns:repeat(5, 1fr); gap:10px; flex:1; min-height:0; align-items:stretch;">
        {''.join(cand_cards)}
      </div>

      <div style="margin-top:9px; display:grid; grid-template-columns:repeat(4, 1fr); gap:8px;">
        <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC; padding:8px 10px; font-size:10.6px; line-height:1.38;">
          <strong style="color:#1A73E8;">1. Validation First</strong><br/>Ubah 1 Hyperparam (<code>LR</code>/<code>Head</code>) sambil menjaga split &amp; <code>SEED</code> identik.
        </div>
        <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:8px 10px; font-size:10.6px; line-height:1.38;">
          <strong style="color:#137333;">2. Sweet Spot &amp; Tie-Break</strong><br/>Pilih Val tertinggi (<code>{win['val_acc']}%</code>); jika seri, baru pilih Params lebih hemat!
        </div>
        <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:8px 10px; font-size:10.6px; line-height:1.38;">
          <strong style="color:#B06000;">3. Cek Ukuran MB</strong><br/>Pemenang <code>{win_c['size_mb']} MB</code> hampir 4&times; lebih ringan dari Raksasa (<code>{rks['size_mb']} MB</code>).
        </div>
        <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; padding:8px 10px; font-size:10.6px; line-height:1.38;">
          <strong style="color:#C5221F;">4. Kunci Test Vault</strong><br/>Hanya <strong>1 pemenang Val</strong> yang boleh masuk ke ruang ujian Test Set!
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S13 · TANYA-JAWAB #2 (1.5m — EXPANDED VISUAL SVG ARCHITECTURE COMPARISON!)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa2",
            qa_num=2,
            kicker="TANYA-JAWAB #2 &middot; CHECKPOINT BAB 1 MODEL SELECTION",
            title_html='<span class="hl-red">CNN Raksasa (9,53M)</span> vs <span class="hl-green">CNN 3 Blok Flatten (2,45M)</span>: Pilih Mana?',
            question_html=f"Pada dataset Frozen kecil ({sp['train']['total']} Train), <strong>CNN A (Raksasa &middot; Dense 512)</strong> punya <code>9,53 juta</code> parameters (Train <code>80%</code>, Val <code>{rks['val_acc']}%</code>). <strong>CNN B (3 Blok Flatten &middot; Dense 128)</strong> punya <code>2,45 juta</code> parameters (Train <code>55%</code>, Val <code>{win['val_acc']}%</code>). Mana yang wajib dipilih?",
            choices=[
                "A. CNN A (Raksasa), karena punya 9,53 juta parameters dan Train Accuracy jauh lebih tinggi",
                "B. CNN B (3 Blok Flatten), karena Validation Accuracy lebih tinggi &amp; ukuran hampir 4&times; lebih hemat",
                "C. Gabungkan bobot CNN A dan B lalu pilih skor tertinggi langsung di Test Set",
            ],
            correct_choice="B",
            answer_html=f"<strong>Jawaban: B!</strong> Train <code>80%</code> vs Val <code>{rks['val_acc']}%</code> pada CNN A membuktikan <strong>Overfitting</strong> karena <code>Dense(512)</code> terlalu besar untuk {sp['train']['total']} foto. CNN B (<code>Dense(128)</code>) menang telak di Validation (<code>{win['val_acc']}%</code>) dan lebih hemat memori!",
            vis_q_html=f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:12px; font-weight:800; color:#1A73E8; text-align:center;">BANDINGKAN 2 ARSITEKTUR CNN</div>
                <svg viewBox="0 0 380 250" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="6" y="8" width="368" height="108" rx="12" fill="#FFF8F7" stroke="#EA4335" stroke-width="2"/>
                  <text x="20" y="32" font-family="Poppins,Arial" font-size="11.8" font-weight="800" fill="#C5221F">CNN A: Raksasa (Flatten + Dense 512)</text>
                  <rect x="20" y="44" width="76" height="30" rx="6" fill="#E8F0FE" stroke="#4285F4"/>
                  <text x="58" y="63" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.2" fill="#1A73E8">3 Blok</text>
                  <text x="108" y="63" text-anchor="middle" font-family="Poppins,Arial" font-size="13" fill="#5F6368">&rarr;</text>
                  <rect x="120" y="40" width="142" height="38" rx="7" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.8"/>
                  <text x="191" y="63" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10.4" font-weight="700" fill="#C5221F">Dense(512) &middot; 9,53M</text>
                  <text x="318" y="54" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10" fill="#202124">Train 80%</text>
                  <text x="318" y="73" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="11.5" font-weight="800" fill="#C5221F">Val {rks['val_acc']}%</text>
                  <text x="20" y="102" font-family="Roboto,Arial" font-size="9.6" fill="#5F6368">Ukuran: {rks['size_mb']} MB &middot; Gap Train&ndash;Val &gt; 50 poin!</text>

                  <rect x="6" y="132" width="368" height="108" rx="12" fill="#F5FBF7" stroke="#34A853" stroke-width="2"/>
                  <text x="20" y="156" font-family="Poppins,Arial" font-size="11.8" font-weight="800" fill="#137333">CNN B: 3 Blok Flatten (Dense 128)</text>
                  <rect x="20" y="168" width="76" height="30" rx="6" fill="#E8F0FE" stroke="#4285F4"/>
                  <text x="58" y="187" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.2" fill="#1A73E8">3 Blok</text>
                  <text x="108" y="187" text-anchor="middle" font-family="Poppins,Arial" font-size="13" fill="#5F6368">&rarr;</text>
                  <rect x="120" y="168" width="124" height="30" rx="7" fill="#E6F4EA" stroke="#34A853" stroke-width="1.6"/>
                  <text x="182" y="187" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10" font-weight="700" fill="#137333">Dense(128) &middot; 2,45M</text>
                  <text x="318" y="178" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10" fill="#202124">Train 55%</text>
                  <text x="318" y="197" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="11.8" font-weight="800" fill="#137333">Val {win['val_acc']}%</text>
                  <text x="20" y="226" font-family="Roboto,Arial" font-size="9.6" fill="#5F6368">Ukuran: {win_c['size_mb']} MB &middot; Lebih ringan &amp; generalisasi tinggi!</text>
                </svg>
              </div>
            """,
            vis_a_html=f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:13px; font-weight:800; color:#137333; text-align:center;">&#10003; KEPUTUSAN MODEL SELECTION</div>
                <svg viewBox="0 0 380 232" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="6" y="8" width="368" height="90" rx="11" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.8"/>
                  <text x="22" y="34" font-family="Poppins,Arial" font-size="11.8" font-weight="800" fill="#C5221F">&#10007; CNN A (Raksasa) Ditolak: Overfitting!</text>
                  <text x="22" y="58" font-family="Roboto,Arial" font-size="10.2" fill="#202124">Train 80% vs Val {rks['val_acc']}% (selisih &gt;50 poin!) &middot; File {rks['size_mb']} MB.</text>
                  <text x="22" y="80" font-family="Roboto,Arial" font-size="9.8" fill="#C5221F">9,53 juta bobot cuma menghafal latar foto latihan.</text>

                  <rect x="6" y="114" width="368" height="108" rx="11" fill="#E6F4EA" stroke="#34A853" stroke-width="2.6"/>
                  <text x="22" y="140" font-family="Poppins,Arial" font-size="12.4" font-weight="800" fill="#137333">&#10003; CNN B (3 Blok Flatten) Terpilih!</text>
                  <text x="22" y="164" font-family="Roboto,Arial" font-size="10.4" fill="#202124">&bull; Menang telak di Validation Set: <tspan font-weight="700">{win['val_acc']}%</tspan> vs {rks['val_acc']}%.</text>
                  <text x="22" y="185" font-family="Roboto,Arial" font-size="10.4" fill="#202124">&bull; Bobot <tspan font-weight="700">{win_c['size_mb']} MB</tspan> (hampir 4&times; lebih hemat memori).</text>
                  <text x="22" y="207" font-family="Roboto,Arial" font-size="10" font-weight="700" fill="#137333">Lanjut Bab 2: cara membagi data &amp; melatih CNN aman!</text>
                </svg>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.5 menit. Cek pemahaman Model Selection dengan judul akurat (CNN Raksasa vs CNN 3 Blok Flatten) dan perbandingan visual arsitektur.",
            bar_color="blue",
            data_title="Tanya-Jawab #2 — CNN Raksasa vs CNN 3 Blok Flatten",
            keep_vis_q=False,
        )
    )

    # =========================================================================
    # S14 · DIVIDER BAB 2 (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-red",
            kicker="BAB 2 DARI 3 &middot; MODEL TRAINING: TRAIN, VAL &amp; TEST (14,5 MENIT)",
            title="Model Training: Train, Val &amp; Test",
            description="Mulai dari 2 foto kembar dalam 1 sesi kamera, membangun 3 wadah data bebas leakage, membaca kurva Overfitting nyata, hingga mengendalikan latihan dengan 3 Callbacks.",
            chips=[
                ("1", "Unit Terkecil: 1 Sesi Foto", "Bukti nyata kebocoran bila 1 sesi terpecah"),
                ("2", "3 Wadah Split Nyata", f"Train ({sp['train']['total']}), Val ({sp['val']['total']}), Test Vault ({sp['test']['total']})"),
                ("3", "Kurva Training &amp; Sim #2", f"Membaca Best Epoch {win_be} vs Overfit pasca Ep {win_be}"),
                ("4", "3 Callbacks &amp; Protokol", "ModelCheckpoint, EarlyStopping, ReduceLR + Test 1&times;"),
            ],
            footer_label=footer,
            data_title="Bab 2 — Model Training (Train, Val &amp; Test)",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 2 (14.5 menit) dengan alur bottom-up dari 2 foto 1 sesi yang sama hingga protokol training aman.",
        )
    )

    # =========================================================================
    # S15 · 2.1 UNIT TERKECIL KEBOCORAN: 2 FOTO ASLI DARI 1 SESI YANG SAMA (2.0m — BIGGER VISUALS!)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.1 Unit Terkecil Leakage — 2 Foto dari 1 Sesi" data-notes="Alokasi waktu: 2.0 menit. Mulai Bab 2 dari bukti paling konkret: perlihatkan 2 foto asli Frozen dari sesi_foto yang persis sama ({same_p['sesi']}). Perhatikan meja dan pencahayaannya identik! Jika split acak memisahkan keduanya ke Train dan Test, terjadi Data Leakage. Solusinya: Stratified Group Split per sesi_foto + cek hash SHA-256.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.1 &middot; UNIT TERKECIL DATA LEAKAGE</div>
      <h2>Lihat 2 Foto Asli Ini: Kenapa <span class="hl-red">Random Split</span> Itu Berbahaya?</h2>
      <p class="subtitle">Di dataset kamera HP kita (<code>{leak['unique_sessions']} sesi_foto</code>), dua foto beruntun dari sesi yang sama punya latar &amp; cahaya nyaris identik:</p>

      <div class="grid-2" style="flex:1; align-items:stretch; gap:14px;">
        <div class="card tint-red" style="padding:13px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-red"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill red">&#10007; RANDOM SPLIT &rarr; DATA LEAKAGE</span>
            <span style="font-family:var(--font-code); font-size:10px; color:#C5221F; font-weight:700;">Sesi sama: {same_p['sesi']}</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 38px 1fr; gap:6px; align-items:center; background:#FFF; border:1.6px solid #F6AEA9; border-radius:12px; padding:12px;">
            <div style="text-align:center;">
              <img src="{same_p['img1']}" alt="Foto 1 Sesi Sama" style="width:138px; height:138px; object-fit:cover; border-radius:10px; border:2.4px solid #4285F4;"/>
              <div style="margin-top:6px;"><span class="pill blue" style="font-size:9.4px;">Masuk TRAIN</span></div>
            </div>
            <div style="text-align:center; font-family:var(--font-title); font-size:16px; font-weight:800; color:#C5221F;">&#8644;<div style="font-size:8.8px;">BOCOR!</div></div>
            <div style="text-align:center;">
              <img src="{same_p['img2']}" alt="Foto 2 Sesi Sama" style="width:138px; height:138px; object-fit:cover; border-radius:10px; border:2.4px solid #EA4335;"/>
              <div style="margin-top:6px;"><span class="pill red" style="font-size:9.4px;">Masuk TEST!</span></div>
            </div>
          </div>
          <div style="font-size:12px; color:#3C4043; line-height:1.48;">
            <strong>Apa yang terjadi?</strong> CNN tidak perlu mengenali bentuk figur <em>{same_p['kelas']}</em> &mdash; cukup menghafal <strong>latar &amp; bayangan sesi <code>{same_p['sesi']}</code></strong>, skor Test langsung terlihat tinggi palsu!
          </div>
          <div class="mini-box" style="font-size:11px; background:#FFF; border-color:#F6AEA9; color:#C5221F;">
            <strong>Akibat:</strong> Skor Test bagus di laptop, tapi langsung anjlok saat dicoba di meja baru!
          </div>
        </div>

        <div class="card tint-green" style="padding:13px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="width:fit-content;">&#10003; SOLUSI: STRATIFIED GROUP SPLIT + SHA-256</span>
          <svg viewBox="0 0 380 166" style="width:100%; height:166px; background:#FFF; border:1.6px solid #A8DAB5; border-radius:12px; display:block;">
            <rect x="10" y="14" width="118" height="138" rx="11" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.8"/>
            <text x="69" y="36" text-anchor="middle" font-family="Poppins,Arial" font-size="10.5" font-weight="800" fill="#1A73E8">1 Sesi Utuh</text>
            <rect x="20" y="48" width="44" height="40" rx="6" fill="#FFF" stroke="#4285F4" stroke-width="1.3"/><text x="42" y="72" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.5" font-weight="700">F1</text>
            <rect x="74" y="48" width="44" height="40" rx="6" fill="#FFF" stroke="#4285F4" stroke-width="1.3"/><text x="96" y="72" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.5" font-weight="700">F2</text>
            <rect x="18" y="100" width="102" height="36" rx="7" fill="#D2E3FC"/><text x="69" y="122" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8" font-weight="700" fill="#1A73E8">{same_p['sesi']}</text>
            <line x1="132" y1="83" x2="164" y2="83" stroke="#34A853" stroke-width="3"/>
            <polygon points="160,76 170,83 160,90" fill="#34A853"/>
            <rect x="174" y="14" width="196" height="40" rx="9" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
            <text x="272" y="38" text-anchor="middle" font-family="Poppins,Arial" font-size="10.2" font-weight="800" fill="#137333">Masuk 1 Split Saja (Train)</text>
            <rect x="174" y="63" width="196" height="40" rx="9" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.4"/>
            <text x="272" y="87" text-anchor="middle" font-family="Roboto,Arial" font-size="9.8" font-weight="700" fill="#B06000">Val &amp; Test: Sesi Berbeda 100%!</text>
            <rect x="174" y="112" width="196" height="40" rx="9" fill="#F8F9FA" stroke="#DADCE0"/>
            <text x="272" y="136" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.6" font-weight="700" fill="#137333">Overlap Sesi = {leak['sesi_overlap']} | Hash = {leak['hash_overlap']}</text>
          </svg>
          <div style="font-size:12px; color:#3C4043; line-height:1.5;">
            &bull; <strong>Group per <code>sesi_foto</code>:</strong> 1 sesi utuh hanya masuk ke 1 split.<br/>
            &bull; <strong>Stratified 2 Arah:</strong> 5 tokoh &amp; <em>Polos/Ramai</em> hadir merata di tiap split.<br/>
            &bull; <strong>Audit <code>SHA-256</code>:</strong> memastikan 0 foto duplikat lintas split.
          </div>
          <div class="callout green" style="font-size:11px; padding:7px 10px;">
            <strong>Langkah berikutnya:</strong> Ke 3 wadah apa saja sesi-sesi foto itu dibagi? Mari kenal peran Train, Val, &amp; Test!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S16 · 2.2 PERAN WAJIB TRAIN, VALIDATION & TEST VAULT (2.0m — RICH BALANCED FILL!)
    # =========================================================================
    t_tr_img = sp_thumbs.get("train", {}).get("polos", {}).get("img", "assets/P05/thumb_anna.jpg")
    t_va_img = sp_thumbs.get("val", {}).get("polos", {}).get("img", "assets/P05/thumb_elsa.jpg")
    t_te_img = sp_thumbs.get("test", {}).get("polos", {}).get("img", "assets/P05/thumb_christoph.jpg")

    slides.append(f"""
    <section class="slide" data-title="2.2 Peran Wajib Train, Validation &amp; Test" data-notes="Alokasi waktu: 2.0 menit. Gunakan analogi sekolah + contoh foto per wadah: Train = buku latihan (satu-satunya pengubah Parameters), Validation = tryout berkala (juri Hyperparameters &amp; Callbacks), Test Vault = ujian akhir tersegel 1x buka.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.2 &middot; ARSITEKTUR 3 WADAH DATA</div>
      <h2>Mengapa Dataset Dibagi 3: <span class="hl-blue">Train</span>, <span class="hl-yellow">Validation</span> &amp; <span class="hl-green">Test</span>?</h2>
      <p class="subtitle">Membagi data hanya jadi 2 (<em>Train &amp; Test</em>) berisiko membocorkan ujian saat menyetel Hyperparameters &mdash; kita butuh 3 ruang terpisah:</p>

      <div class="grid-3" style="flex:1; align-items:stretch; gap:14px;">
        <div class="card tint-blue" style="padding:14px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
            <div>
              <span class="pill blue">1. TRAIN (~60%)</span>
              <div class="card-title" style="margin-top:6px; font-size:16px; color:#1A73E8;">Buku Latihan</div>
              <div style="font-family:var(--font-code); font-size:11.5px; color:#3C4043; font-weight:700; margin-top:2px;">{sp['train']['total']} foto ({len(sp['train']['sesi'])} sesi)</div>
            </div>
            <img src="{t_tr_img}" alt="Sampel Train" style="width:78px; height:78px; border-radius:11px; object-fit:cover; border:2.4px solid #4285F4;"/>
          </div>
          <div style="display:flex; flex-direction:column; gap:6px; font-size:11.8px; color:#202124;">
            <div class="mini-box" style="background:#FFF; border-color:#C6DAFC; padding:7px 10px;"><strong>Ubah Weights?</strong> <span style="color:#137333; font-weight:700;">YA</span> (via <em>Backpropagation</em>)</div>
            <div class="mini-box" style="background:#FFF; border-color:#C6DAFC; padding:7px 10px;"><strong>Augmentasi?</strong> <span style="color:#137333; font-weight:700;">YA</span> (flip/rotasi/zoom di sini)</div>
            <div class="mini-box" style="background:#FFF; border-color:#C6DAFC; padding:7px 10px;"><strong>Hitung Skala?</strong> <span style="color:#137333; font-weight:700;">YA</span> (statistik dari Train saja)</div>
          </div>
          <div class="mini-box" style="font-size:11px; color:#1A73E8; background:#E8F0FE; border-color:#4285F4;"><strong>Analogi:</strong> Latihan soal di rumah beserta kunci jawabannya.</div>
        </div>

        <div class="card tint-yellow" style="padding:14px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-yellow"></div>
          <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
            <div>
              <span class="pill yellow">2. VAL (~20%)</span>
              <div class="card-title" style="margin-top:6px; font-size:16px; color:#B06000;">Tryout (Juri)</div>
              <div style="font-family:var(--font-code); font-size:11.5px; color:#3C4043; font-weight:700; margin-top:2px;">{sp['val']['total']} foto ({len(sp['val']['sesi'])} sesi)</div>
            </div>
            <img src="{t_va_img}" alt="Sampel Val" style="width:78px; height:78px; border-radius:11px; object-fit:cover; border:2.4px solid #FBBC04;"/>
          </div>
          <div style="display:flex; flex-direction:column; gap:6px; font-size:11.8px; color:#202124;">
            <div class="mini-box" style="background:#FFF; border-color:#FDE293; padding:7px 10px;"><strong>Ubah Weights?</strong> <span style="color:#C5221F; font-weight:700;">TIDAK</span> (hanya memantau)</div>
            <div class="mini-box" style="background:#FFF; border-color:#FDE293; padding:7px 10px;"><strong>Augmentasi?</strong> <span style="color:#C5221F; font-weight:700;">TIDAK</span> (wajib foto asli)</div>
            <div class="mini-box" style="background:#FFF; border-color:#FDE293; padding:7px 10px;"><strong>Tugas Utama:</strong> Adu 5 CNN, atur <code>LR</code>, &amp; Callbacks!</div>
          </div>
          <div class="mini-box" style="font-size:11px; color:#B06000; background:#FEF7E0; border-color:#FBBC04;"><strong>Analogi:</strong> Tryout berkala untuk memilih setelan belajar terbaik.</div>
        </div>

        <div class="card tint-green" style="padding:14px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
            <div>
              <span class="pill green">3. TEST (~20%)</span>
              <div class="card-title" style="margin-top:6px; font-size:16px; color:#137333;">Test Vault &#128274;</div>
              <div style="font-family:var(--font-code); font-size:11.5px; color:#3C4043; font-weight:700; margin-top:2px;">{sp['test']['total']} foto ({len(sp['test']['sesi'])} sesi)</div>
            </div>
            <img src="{t_te_img}" alt="Sampel Test" style="width:78px; height:78px; border-radius:11px; object-fit:cover; border:2.4px solid #34A853;"/>
          </div>
          <div style="display:flex; flex-direction:column; gap:6px; font-size:11.8px; color:#202124;">
            <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:7px 10px;"><strong>Ubah Weights?</strong> <span style="color:#C5221F; font-weight:700;">DILARANG</span></div>
            <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:7px 10px;"><strong>Dipakai Tuning?</strong> <span style="color:#C5221F; font-weight:700;">DILARANG KERAS</span></div>
            <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; padding:7px 10px;"><strong>Tugas Utama:</strong> Dibuka <strong>1&times; SAJA</strong> oleh 1 pemenang Val!</div>
          </div>
          <div class="mini-box" style="font-size:11px; color:#137333; background:#E6F4EA; border-color:#34A853;"><strong>Analogi:</strong> Ujian Nasional resmi &mdash; sekali dikerjakan, skor dicatat jujur.</div>
        </div>
      </div>
      <div class="callout" style="font-size:11.4px; padding:6px 11px; margin-top:8px;">
        <strong>Langkah berikutnya:</strong> Lihat isi nyata ketiga wadah split pada <strong>{n_tot} foto Dataset Frozen Final</strong> kita!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S17 · 2.3 POTRET NYATA SPLIT DATASET FROZEN FINAL (3 WADAH FOTO SESI — BIGGER PHOTOS!) (1.5m)
    # =========================================================================
    def _split_wadah_card(sp_k: str, title: str, badge_cls: str, border_col: str, bg_col: str, txt_col: str) -> str:
        s_info = sp[sp_k]
        th = sp_thumbs.get(sp_k, {})
        th_p = th.get("polos", {"img": "assets/P05/thumb_elsa.jpg", "sesi": "-", "kelas": "Elsa"})
        th_r = th.get("ramai", {"img": "assets/P05/thumb_elsa_ramai.jpg", "sesi": "-", "kelas": "Elsa"})
        cls_chips = " &middot; ".join(f"<code>{lbl[:3]}:{s_info['per_class'][k]}</code>" for k, lbl in zip(d["classes"], d["class_labels"]))
        sesi_preview = ", ".join(s_info["sesi"][:3]) + ("…" if len(s_info["sesi"]) > 3 else "")
        return f"""
        <div style="background:{bg_col}; border:2px solid {border_col}; border-radius:13px; padding:12px 13px; display:flex; flex-direction:column; justify-content:space-between; gap:8px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill {badge_cls}" style="font-size:9.6px;">{title}</span>
            <span style="font-family:var(--font-title); font-size:20px; font-weight:800; color:{txt_col};">{s_info['total']} foto</span>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px;">
            <div style="background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:6px; text-align:center;">
              <img src="{th_p['img']}" alt="{title} Polos" style="width:100%; height:136px; object-fit:cover; border-radius:7px;"/>
              <div style="font-family:var(--font-code); font-size:8.6px; color:#137333; font-weight:700; margin-top:4px;">Polos ({th_p['sesi']})</div>
            </div>
            <div style="background:#FFF; border:1px solid #DADCE0; border-radius:9px; padding:6px; text-align:center;">
              <img src="{th_r['img']}" alt="{title} Ramai" style="width:100%; height:136px; object-fit:cover; border-radius:7px;"/>
              <div style="font-family:var(--font-code); font-size:8.6px; color:#C5221F; font-weight:700; margin-top:4px;">Ramai ({th_r['sesi']})</div>
            </div>
          </div>
          <div style="background:#FFF; border:1px solid #DADCE0; border-radius:8px; padding:7px 9px; font-size:10.6px; line-height:1.48; color:#202124;">
            <div><strong>Komposisi:</strong> <code>{s_info['polos']} Polos</code> / <code>{s_info['ramai']} Ramai</code> ({len(s_info['sesi'])} sesi: <code>{sesi_preview}</code>)</div>
            <div style="margin-top:3px;"><strong>5 Kelas:</strong> {cls_chips}</div>
          </div>
        </div>"""

    slides.append(f"""
    <section class="slide" data-title="2.3 Potret Nyata 3 Wadah Split Dataset Frozen Final" data-notes="Alokasi waktu: 1.5 menit. Perlihatkan isi nyata 3 wadah Train ({sp['train']['total']}), Val ({sp['val']['total']}), dan Test ({sp['test']['total']}) memakai foto asli dari masing-masing sesi — tanpa grafik batang yang tidak perlu. Pastikan peserta melihat bahwa Polos, Ramai, dan 5 tokoh hadir lengkap di setiap split dengan 0 overlap sesi.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.3 &middot; BUKTI SPLIT NYATA DATASET FROZEN FINAL ({n_tot} FOTO)</div>
      <h2>Isi Nyata <span class="hl-blue">3 Wadah Split</span>: Sesi Terpisah, 5 Tokoh Lengkap</h2>
      <p class="subtitle">Setiap wadah menampung <strong><code>sesi_foto</code> yang 100% berbeda</strong>, sekaligus memuat latar <em>Polos</em> &amp; <em>Ramai</em>:</p>

      <div class="grid-3" style="flex:1; align-items:stretch; gap:12px;">
        {_split_wadah_card("train", "1. TRAIN SET", "blue", "#4285F4", "#F8FAFF", "#1A73E8")}
        {_split_wadah_card("val", "2. VALIDATION SET", "yellow", "#FBBC04", "#FFFDF5", "#B06000")}
        {_split_wadah_card("test", "3. TEST VAULT 🔒", "green", "#34A853", "#F5FBF7", "#137333")}
      </div>

      <div class="callout green" style="font-size:11.4px; padding:7px 12px; margin-top:8px; display:flex; justify-content:space-between; align-items:center;">
        <span><strong>Audit Anti-Leakage Nyata:</strong> Irisan file duplikat <code>SHA-256 = {leak['hash_overlap']}</code> &middot; Irisan <code>sesi_foto = {leak['sesi_overlap']}</code> (dari {leak['unique_sessions']} sesi unik).</span>
        <span style="font-weight:700; color:#137333;">Siap Latih di Simulator #2 &rarr;</span>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S18 · 2.4 SIMULATOR #2 INTERAKTIF: KURVA TRAINING EPOCH & CALLBACKS (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-train-slide" data-title="2.4 Simulator #2 — Dinamika Training Epoch &amp; Callbacks" data-notes="Alokasi waktu: 2.0 menit. Putar rekaman epoch nyata CNN Kecil (Underfit), CNN 3 Blok Flatten (Pemenang Val di Ep {win_be} = {win_va_be}%, mulai overfit pasca Ep {win_be}), dan CNN Raksasa (Overfit parah Val Loss {rks_vl_last:.2f}). Tegaskan bahwa Epoch terakhir ({win_va_last}%) bukan bobot yang disimpan — EarlyStopping memulihkan Epoch {win_be} ({win_va_be}%)!">
      <div class="kicker">BAB 2 &middot; TAHAP 2.4 &middot; SIMULATOR #2 INTERAKTIF</div>
      <h2>Simulator #2: <span class="hl-blue">Kurva Training CNN</span> (Train vs Val) &amp; <span class="hl-green">Callbacks</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-trn-1" style="padding:10px 13px; gap:6px;">
            <div class="card-top-bar bar-red"></div>
            <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#C5221F;">1. Pilih Skenario Training CNN Nyata</div>
            <div style="display:flex; flex-wrap:wrap; gap:5px;">
              <button type="button" class="btn-ui outline" id="trn-btn-cnn_kecil" onclick="setTrainSimMode('cnn_kecil')" style="padding:4px 8px; font-size:10px;">Underfit (Kecil)</button>
              <button type="button" class="btn-ui" id="trn-btn-cnn_sweet_flat" onclick="setTrainSimMode('cnn_sweet_flat')" style="padding:4px 8px; font-size:10px;">Pemenang (Flatten)</button>
              <button type="button" class="btn-ui outline" id="trn-btn-cnn_raksasa" onclick="setTrainSimMode('cnn_raksasa')" style="padding:4px 8px; font-size:10px;">Overfit (Raksasa)</button>
            </div>
          </div>
          <div class="card surface sync-card" id="sc-trn-2" style="padding:10px 13px; gap:5px;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#1A73E8;">2. Pembacaan Epoch Aktif</div>
            <div id="trn-epoch-readout" style="font-size:11.3px; color:#202124; line-height:1.45;">Memuat angka epoch...</div>
          </div>
          <div class="card surface sync-card" id="sc-trn-3" style="padding:10px 13px; gap:5px;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#137333;">3. Reaksi Callbacks Otomatis</div>
            <div id="trn-cb-status" style="font-size:11.2px; color:#3C4043; line-height:1.42;">Memuat status callback...</div>
          </div>
          <div class="sim-bar pdf-keep-ui" style="gap:6px;">
            <button type="button" class="btn-ui" id="trn-play-btn" onclick="toggleTrainPlay()" style="padding:5px 10px; font-size:10.6px; background:#34A853; border-color:#34A853;">&#9654; Play Epoch</button>
            <button type="button" class="btn-ui outline" onclick="stepTrainEpoch()" style="padding:5px 10px; font-size:10.6px;">&#9197; +1 Epoch</button>
            <button type="button" class="btn-ui outline" onclick="resetTrainSim()" style="padding:5px 10px; font-size:10.6px;">&#8634; Reset</button>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
            <span class="pill green" id="trn-pill-mode" style="font-size:10.4px;">CNN 3 Blok Flatten (Pemenang Val)</span>
            <div style="display:flex; align-items:center; gap:7px; font-size:11px;">
              <span>Epoch:</span>
              <input type="range" id="trn-ep-slider" min="1" max="{win_ep_last}" value="{win_ep_last}" oninput="setTrainEpoch(Number(this.value))" style="width:105px; accent-color:#1A73E8;"/>
              <strong id="trn-ep-lbl" style="font-family:var(--font-code);">{win_ep_last}/{win_ep_last}</strong>
            </div>
          </div>
          <div style="flex:1; min-height:0; display:flex; align-items:center; justify-content:center; background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:6px;">
            <svg id="trn-svg" viewBox="0 0 560 236" style="width:100%; height:100%; max-height:236px; display:block;"></svg>
          </div>
          <div id="trn-bottom-bar" style="display:flex; justify-content:space-between; font-family:var(--font-code); font-size:10.2px; color:#137333; background:#E6F4EA; border:1px solid #A8DAB5; border-radius:8px; padding:5px 9px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S19 · 2.5 MEMBACA KURVA TRAINING — JUJUR ATAS OVERFITTING EPOCH 6! (2.0m — LARGER CURVE & CARDS!)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.5 Membaca Kurva Training — Underfit, Best Fit &amp; Overfit" data-notes="Alokasi waktu: 2.0 menit. Perbaiki miskonsepsi umum: tunjukkan 3 pola sketsa kurva di kiri, lalu jujur bedah grafik nyata pemenang kita di kanan (03_training_curves_p05.png). Bahkan model pemenang kita mulai overfit setelah Epoch {win_be} (Val Loss naik dari {win_vl_be:.2f} ke {win_vl_last:.2f}) — itulah bukti nyata kenapa EarlyStopping + restore_best_weights wajib dipakai!">
      <div class="kicker">BAB 2 &middot; TAHAP 2.5 &middot; DIAGNOSIS KURVA TRAINING</div>
      <h2>Cara Membaca Kurva <span class="hl-blue">Train</span> vs <span class="hl-red">Validation</span></h2>
      <p class="subtitle">Kurva Loss &amp; Accuracy berfungsi seperti rontgen dokter &mdash; bahkan <strong>pemenang kita mulai overfit pasca Epoch {win_be}</strong>!</p>

      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card tint-red" style="padding:10px 13px; gap:6px; flex:1; justify-content:space-between;">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
              <div>
                <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#C5221F;">1. Underfitting (Datar)</div>
                <div style="font-size:11.2px; color:#3C4043; line-height:1.38; margin-top:3px;">Train &amp; Val Loss macet di <code>~1,60</code> &mdash; CNN gagal menangkap pola dasar.</div>
              </div>
              <svg viewBox="0 0 96 54" style="width:94px; height:52px; flex-shrink:0; background:#FFF; border:1px solid #F6AEA9; border-radius:7px;">
                <line x1="8" y1="16" x2="88" y2="18" stroke="#4285F4" stroke-width="2.2" stroke-dasharray="3,2"/>
                <line x1="8" y1="21" x2="88" y2="22" stroke="#EA4335" stroke-width="2.4"/>
                <text x="48" y="45" text-anchor="middle" font-family="Roboto,Arial" font-size="8" fill="#C5221F">Sama-sama tinggi</text>
              </svg>
            </div>
            <div class="mini-box" style="background:#FFF; border-color:#F6AEA9; font-size:10px; padding:4px 8px; color:#C5221F;"><strong>Obat:</strong> Perbaiki <code>LR</code>, tambah blok/filter, atau pakai <code>Flatten</code>.</div>
          </div>
          <div class="card tint-green" style="padding:10px 13px; gap:6px; flex:1; justify-content:space-between;">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
              <div>
                <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333;">2. Best Checkpoint (Ideal)</div>
                <div style="font-size:11.2px; color:#3C4043; line-height:1.38; margin-top:3px;">Train &amp; Val Loss kompak turun ke lembah terdalam (<strong>Ep {win_be}</strong>: <code>{win_vl_be:.2f}</code>).</div>
              </div>
              <svg viewBox="0 0 96 54" style="width:94px; height:52px; flex-shrink:0; background:#FFF; border:1px solid #A8DAB5; border-radius:7px;">
                <path d="M 8 10 Q 38 30 88 38" fill="none" stroke="#4285F4" stroke-width="2.2" stroke-dasharray="3,2"/>
                <path d="M 8 13 Q 38 33 88 41" fill="none" stroke="#34A853" stroke-width="2.4"/>
                <text x="48" y="50" text-anchor="middle" font-family="Roboto,Arial" font-size="8" fill="#137333">Kompak turun</text>
              </svg>
            </div>
            <div class="mini-box" style="background:#FFF; border-color:#A8DAB5; font-size:10px; padding:4px 8px; color:#137333;"><strong>Aksi:</strong> Kunci bobot titik ini via <code>ModelCheckpoint</code>!</div>
          </div>
          <div class="card tint-yellow" style="padding:10px 13px; gap:6px; flex:1; justify-content:space-between;">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:10px;">
              <div>
                <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#B06000;">3. Overfitting (Bercabang!)</div>
                <div style="font-size:11.2px; color:#3C4043; line-height:1.38; margin-top:3px;">Train Acc naik ke <code>{win_ta_last}%</code>, tapi Val Loss membalik naik ke <code>{win_vl_last:.2f}</code>!</div>
              </div>
              <svg viewBox="0 0 96 54" style="width:94px; height:52px; flex-shrink:0; background:#FFF; border:1px solid #FDE293; border-radius:7px;">
                <path d="M 8 14 Q 40 32 88 44" fill="none" stroke="#4285F4" stroke-width="2.2" stroke-dasharray="3,2"/>
                <path d="M 8 16 Q 38 34 48 32 T 88 9" fill="none" stroke="#EA4335" stroke-width="2.4"/>
                <line x1="46" y1="4" x2="46" y2="50" stroke="#34A853" stroke-width="1.4" stroke-dasharray="2,2"/>
              </svg>
            </div>
            <div class="mini-box" style="background:#FFF; border-color:#FDE293; font-size:10px; padding:4px 8px; color:#B06000;"><strong>Obat:</strong> <code>EarlyStopping</code>, <code>Dropout</code>, &amp; Augmentasi (P06).</div>
          </div>
        </div>

        <div class="card surface" style="padding:11px 13px; align-items:center; justify-content:space-between; gap:8px;">
          <div style="width:100%; display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue" style="font-size:9.6px;">REKAMAN NYATA PEMENANG ({win['label']})</span>
            <span style="font-family:var(--font-code); font-size:9.8px; color:#137333; font-weight:700;">Best Ep {win_be} (Val {win_va_be}%)</span>
          </div>
          <img src="assets/P05/03_training_curves_p05.png" alt="Kurva Training Pemenang CNN Dataset Frozen Final" style="max-height:335px; width:100%; object-fit:contain; border-radius:8px;"/>
          <div class="callout green" style="width:100%; font-size:11px; padding:7px 10px;">
            <strong>Pelajaran Kunci:</strong> Pemenang pun overfit setelah <strong>Epoch {win_be}</strong>! <em>Callbacks</em> menyelamatkan kita dengan memulihkan bobot <strong>Epoch {win_be}</strong> (Val Acc <code>{win_va_be}%</code>).
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S20 · 2.6 3 CALLBACKS PENGAMAN (TIMELINE + VAL LOSS CURVE!) + PROTOKOL 5 LANGKAH (3.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="2.6 3 Callbacks Pengaman &amp; Protokol 5 Langkah" data-notes="Alokasi waktu: 3.0 menit. Gabungkan 3 Callbacks Keras dengan lini masa nyata Epoch 1-14 pemenang CNN (ModelCheckpoint mengunci Epoch {win_be}, ReduceLROnPlateau memperkecil LR saat stagnan, EarlyStopping berhenti di Epoch {win_ep_last} &amp; mengembalikan bobot Epoch {win_be}) plus protokol 5 langkah sebelum membuka Test Vault 1x.">
      <div class="kicker">BAB 2 &middot; TAHAP 2.6 &middot; PENGAWAL TRAINING &amp; PROTOKOL TEST VAULT</div>
      <h2><span class="hl-blue">3 Callbacks</span> Pengaman &amp; <span class="hl-green">Protokol 5 Langkah</span> Aman</h2>

      <div style="background:#FFFFFF; border:1.5px solid #DADCE0; border-radius:12px; padding:8px 12px; margin-bottom:9px;">
        <svg viewBox="0 0 960 128" style="width:100%; height:124px; display:block;">
          <text x="10" y="18" font-family="Poppins,Arial" font-size="10.8" font-weight="700" fill="#202124">Rekaman Nyata Callbacks pada Pemenang CNN (Epoch 1 &rarr; {win_ep_last}):</text>
          <rect x="390" y="26" width="512" height="58" rx="6" fill="#FCE8E6" opacity="0.45"/>
          <line x1="28" y1="80" x2="930" y2="80" stroke="#DADCE0" stroke-width="4" stroke-linecap="round"/>
          <line x1="28" y1="80" x2="390" y2="80" stroke="#34A853" stroke-width="5" stroke-linecap="round"/>
          <line x1="390" y1="80" x2="900" y2="80" stroke="#EA4335" stroke-width="4" stroke-dasharray="7,4"/>
          <!-- Mini Val Loss trend polyline above timeline -->
          <path d="M 28 70 L 210 68 L 390 73 L 585 52 L 740 42 L 900 32" fill="none" stroke="#EA4335" stroke-width="2" opacity="0.7"/>

          <circle cx="28" cy="80" r="6.5" fill="#4285F4"/>
          <text x="28" y="100" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#1A73E8">Ep 1</text>
          <text x="28" y="115" text-anchor="middle" font-family="Roboto,Arial" font-size="8.8" fill="#5F6368">Loss 1.61</text>

          <circle cx="390" cy="80" r="9.5" fill="#34A853" stroke="#FFF" stroke-width="2.2"/>
          <rect x="274" y="26" width="232" height="30" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.8"/>
          <text x="390" y="45" text-anchor="middle" font-family="Poppins,Arial" font-size="10" font-weight="800" fill="#137333">&#9733; ModelCheckpoint: Simpan Ep {win_be}</text>
          <text x="390" y="101" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.6" font-weight="800" fill="#137333">Ep {win_be} (Terbaik!)</text>
          <text x="390" y="116" text-anchor="middle" font-family="Roboto,Arial" font-size="8.8" fill="#137333">Val Loss {win_vl_be:.2f} &middot; Val {win_va_be}%</text>

          <circle cx="585" cy="80" r="7.5" fill="#FBBC04" stroke="#FFF" stroke-width="2"/>
          <rect x="516" y="26" width="166" height="30" rx="8" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.5"/>
          <text x="599" y="45" text-anchor="middle" font-family="Poppins,Arial" font-size="9.6" font-weight="700" fill="#B06000">ReduceLR (patience=3)</text>
          <text x="585" y="101" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#B06000">Ep 9 &rarr; LR &times;0,5</text>

          <circle cx="900" cy="80" r="8.5" fill="#EA4335" stroke="#FFF" stroke-width="2"/>
          <rect x="696" y="26" width="256" height="30" rx="8" fill="#FCE8E6" stroke="#EA4335" stroke-width="1.8"/>
          <text x="824" y="45" text-anchor="middle" font-family="Poppins,Arial" font-size="9.6" font-weight="800" fill="#C5221F">&#128721; EarlyStopping (Ep {win_ep_last}) &rarr; Pulihkan Ep {win_be}!</text>
          <text x="900" y="101" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.4" font-weight="700" fill="#C5221F">Ep {win_ep_last}</text>
          <text x="900" y="116" text-anchor="middle" font-family="Roboto,Arial" font-size="8.8" fill="#C5221F">Val Loss {win_vl_last:.2f}</text>
        </svg>
      </div>

      <div class="grid-3" style="gap:11px; flex:1; align-items:stretch;">
        <div class="card tint-blue" style="padding:11px 13px; justify-content:space-between; gap:7px;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <div style="font-family:var(--font-title); font-size:13.8px; font-weight:700; color:#1A73E8;">1. ModelCheckpoint</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42; margin-top:4px;">Menyimpan file <code>.keras</code> otomatis hanya saat <code>val_loss</code> mencetak rekor terendah baru.</div>
          </div>
          <div style="font-size:11px; color:#1A73E8; background:#FFF; border:1px solid #C6DAFC; border-radius:7px; padding:6px 8px;"><strong>Di data kita:</strong> mengunci bobot <strong>Epoch {win_be}</strong> (<code>Val Loss {win_vl_be:.2f}</code>).</div>
          <div class="mini-box" style="font-family:var(--font-code); font-size:9.4px; padding:5px 7px; background:#FFF;">ModelCheckpoint('best.keras', save_best_only=True)</div>
        </div>
        <div class="card tint-red" style="padding:11px 13px; justify-content:space-between; gap:7px;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <div style="font-family:var(--font-title); font-size:13.8px; font-weight:700; color:#C5221F;">2. EarlyStopping</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42; margin-top:4px;">Menghentikan latihan bila <code>val_loss</code> tak membaik selama <code>patience=8</code> &amp; memulihkan bobot terbaik!</div>
          </div>
          <div style="font-size:11px; color:#C5221F; background:#FFF; border:1px solid #F6AEA9; border-radius:7px; padding:6px 8px;"><strong>Di data kita:</strong> rem otomatis di <strong>Epoch {win_ep_last}</strong> &rarr; batal pakai bobot overfit!</div>
          <div class="mini-box" style="font-family:var(--font-code); font-size:9.4px; padding:5px 7px; background:#FFF;">EarlyStopping(patience=8, restore_best_weights=True)</div>
        </div>
        <div class="card tint-green" style="padding:11px 13px; justify-content:space-between; gap:7px;">
          <div class="card-top-bar bar-green"></div>
          <div>
            <div style="font-family:var(--font-title); font-size:13.8px; font-weight:700; color:#137333;">3. ReduceLROnPlateau</div>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.42; margin-top:4px;">Mengalikan <code>LR &times; 0.5</code> saat skor Validation mendatar agar langkah menuruni Loss lebih presisi.</div>
          </div>
          <div style="font-size:11px; color:#137333; background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:6px 8px;"><strong>Analogi:</strong> sudah dekat slot parkir &rarr; injak rem pelan agar pas!</div>
          <div class="mini-box" style="font-family:var(--font-code); font-size:9.4px; padding:5px 7px; background:#FFF;">ReduceLROnPlateau(factor=0.5, patience=3)</div>
        </div>
      </div>

      <div style="margin-top:8px; background:#F8F9FA; border:1px solid #DADCE0; border-radius:10px; padding:7px 11px;">
        <div style="display:grid; grid-template-columns:1fr auto 1fr auto 1fr auto 1fr auto 1.15fr; gap:5px; align-items:center; text-align:center; font-size:10.2px;">
          <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:7px; padding:5px;"><strong style="color:#1A73E8;">1. Group Split</strong><br/>{sp['train']['total']}/{sp['val']['total']}/{sp['test']['total']}</div>
          <strong>&rarr;</strong>
          <div style="background:#FEF7E0; border:1px solid #FDE293; border-radius:7px; padding:5px;"><strong style="color:#B06000;">2. Latih 5 CNN</strong><br/>Beda Param &amp; LR</div>
          <strong>&rarr;</strong>
          <div style="background:#FCE8E6; border:1px solid #F6AEA9; border-radius:7px; padding:5px;"><strong style="color:#C5221F;">3. Callbacks Val</strong><br/>Pulihkan Best Ep</div>
          <strong>&rarr;</strong>
          <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-radius:7px; padding:5px;"><strong style="color:#1A73E8;">4. Pilih 1 Juara</strong><br/>Berdasar Val Acc</div>
          <strong>&rarr;</strong>
          <div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:7px; padding:5px;"><strong style="color:#137333;">5. &#128274; Test Vault 1&times;</strong><br/>Dilarang balik tuning!</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S21 · TANYA-JAWAB #3 (1.5m — EXPANDED VISUAL SVG OVERFITTING CURVE!)
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa3",
            qa_num=3,
            kicker="TANYA-JAWAB #3 &middot; CHECKPOINT BAB 2 TRAINING",
            title_html='Train Naik Terus tapi Val Loss Membalik Naik: <span class="hl-red">Apa Obatnya</span>?',
            question_html=f"Saat melatih <code>CNN Raksasa</code>, <strong>Train Accuracy</strong> terus naik hingga <code>80%+</code>, tetapi mulai Epoch {rks_be + 1} <strong>Validation Loss</strong> justru meledak naik ke <code>{rks_vl_last:.2f}</code>. Bagaimana mencegah bobot akhir model rusak?",
            choices=[
                "A. Memasang EarlyStopping(monitor='val_loss', patience=8, restore_best_weights=True)",
                "B. Menaikkan jumlah epoch sampai 100 agar Train Loss semakin mendekati nol",
                "C. Memindahkan separuh Test Set ke Train Set agar jumlah data latih bertambah",
            ],
            correct_choice="A",
            answer_html=f"<strong>Jawaban: A!</strong> Kondisi tersebut adalah <strong>Overfitting</strong> (sama seperti rekaman nyata <code>CNN Raksasa</code> &amp; akhir epoch pemenang kita!). <code>EarlyStopping(restore_best_weights=True)</code> otomatis menghentikan latihan dan memulihkan bobot Epoch {rks_be} terbaik!",
            vis_q_html=f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:12px; font-weight:800; color:#C5221F; text-align:center;">GRAFIK NYATA CNN RAKSASA (EP 1&ndash;{rks_ep_last})</div>
                <svg viewBox="0 0 380 246" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="8" y="6" width="364" height="234" rx="13" fill="#FFFFFF" stroke="#F6AEA9" stroke-width="1.8"/>
                  <rect x="44" y="28" width="302" height="148" fill="#FAFAFA" stroke="#E0E3E7"/>
                  <path d="M 54 96 Q 124 126 190 144 T 336 168" fill="none" stroke="#4285F4" stroke-width="2.8" stroke-dasharray="6,3"/>
                  <path d="M 54 94 Q 106 108 134 104 Q 204 86 266 60 T 336 38" fill="none" stroke="#EA4335" stroke-width="3.2"/>
                  <circle cx="134" cy="104" r="6" fill="#FBBC04" stroke="#FFF" stroke-width="2"/>
                  <text x="134" y="82" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.6" font-weight="700" fill="#B06000">Ep {rks_be} terendah</text>
                  <text x="330" y="58" text-anchor="end" font-family="Roboto Mono,monospace" font-size="10" font-weight="800" fill="#C5221F">Val Loss {rks_vl_last:.2f} &#8599;</text>
                  <text x="330" y="158" text-anchor="end" font-family="Roboto Mono,monospace" font-size="10" font-weight="700" fill="#1A73E8">Train Loss &#8600;</text>
                  <rect x="28" y="190" width="324" height="36" rx="9" fill="#FCE8E6" stroke="#F6AEA9"/>
                  <text x="190" y="213" text-anchor="middle" font-family="Poppins,Arial" font-size="10.8" font-weight="700" fill="#C5221F">Bagaimana menyelamatkan bobot di Epoch {rks_be}?</text>
                </svg>
              </div>
            """,
            vis_a_html=f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:13px; font-weight:800; color:#137333; text-align:center;">&#10003; REM DARURAT + PULIHKAN BEST EPOCH</div>
                <svg viewBox="0 0 380 236" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="8" y="6" width="364" height="224" rx="13" fill="#F5FBF7" stroke="#34A853" stroke-width="2.2"/>
                  <rect x="44" y="24" width="302" height="134" fill="#FFFFFF" stroke="#A8DAB5"/>
                  <rect x="134" y="24" width="212" height="134" fill="#FCE8E6" opacity="0.5"/>
                  <path d="M 54 90 Q 124 116 190 132 T 336 150" fill="none" stroke="#4285F4" stroke-width="2.4" stroke-dasharray="5,3"/>
                  <path d="M 54 88 Q 106 98 134 95 Q 204 78 266 52 T 336 34" fill="none" stroke="#EA4335" stroke-width="2.8"/>
                  <line x1="134" y1="24" x2="134" y2="158" stroke="#137333" stroke-width="2.6" stroke-dasharray="4,2"/>
                  <circle cx="134" cy="95" r="7" fill="#137333" stroke="#FFF" stroke-width="2"/>
                  <rect x="150" y="106" width="184" height="28" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
                  <text x="242" y="124" text-anchor="middle" font-family="Poppins,Arial" font-size="9.6" font-weight="800" fill="#137333">restore_best_weights=True &#8592;</text>
                  <text x="190" y="186" text-anchor="middle" font-family="Poppins,Arial" font-size="10.6" font-weight="700" fill="#137333">EarlyStopping &amp; ModelCheckpoint mengunci Ep {rks_be}!</text>
                  <text x="190" y="208" text-anchor="middle" font-family="Roboto,Arial" font-size="9.6" fill="#3C4043">Test Vault tetap terkunci rapat hingga evaluasi akhir.</text>
                </svg>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.5 menit. Uji pemahaman peserta mengenai diagnosis Overfitting &amp; penyelamatan EarlyStopping dengan kurva visual.",
            bar_color="red",
            data_title="Tanya-Jawab #3 — Overfitting &amp; Callbacks",
            keep_vis_q=False,
        )
    )

    # =========================================================================
    # S22 · DIVIDER BAB 3 (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-green",
            kicker="BAB 3 DARI 3 &middot; MODEL EVALUATION (16,5 MENIT)",
            title="Model Evaluation: Accuracy, Precision, Recall &amp; F1",
            description="Mulai dari 4 foto Test nyata (TP, FP, FN, TN), membongkar Accuracy Paradox, menyusun Confusion Matrix 5&times;5, menghitung P/R/F1, hingga mengaudit foto Polos vs Ramai.",
            chips=[
                ("1", "Unit Terkecil: 4 Foto Uji", "TP, FP, FN, TN langsung dari foto Christoph nyata"),
                ("2", "Accuracy Paradox &amp; Matrix", "Kenapa 1 angka menipu &amp; baca Baris vs Kolom"),
                ("3", "Precision, Recall, F1", "Rumus intuitif + Simulator #3 + Macro/Weighted"),
                ("4", "Audit Foto Polos vs Ramai", "Bukti foto nyata Test Set + Simulator #4 E2E"),
            ],
            footer_label=footer,
            data_title="Bab 3 — Model Evaluation Metrics",
            notes="Alokasi waktu: 0.5 menit. Masuk Bab 3 (16.5 menit) dengan pendekatan bottom-up dari 4 foto nyata TP/FP/FN/TN.",
        )
    )

    # =========================================================================
    # S23 · 3.1 UNIT TERKECIL EVALUASI: 4 FOTO TEST NYATA -> TP, FP, FN, TN (2.0m — LARGER PHOTOS!)
    # =========================================================================
    o_tp = chr_out.get("tp", {"img": "assets/P05/thumb_christoph.jpg", "true_label": "Christoph", "pred_label": "Christoph", "conf_pct": 89.6, "kondisi": "polos"})
    o_fp = chr_out.get("fp", {"img": "assets/P05/thumb_elsa.jpg", "true_label": "Elsa", "pred_label": "Christoph", "conf_pct": 59.4, "kondisi": "ramai"})
    o_fn = chr_out.get("fn", {"img": "assets/P05/thumb_christoph.jpg", "true_label": "Christoph", "pred_label": "Anna", "conf_pct": 63.9, "kondisi": "polos"})
    o_tn = chr_out.get("tn", {"img": "assets/P05/thumb_olaf.jpg", "true_label": "Olaf", "pred_label": "Olaf", "conf_pct": 46.6, "kondisi": "polos"})

    slides.append(f"""
    <section class="slide" data-title="3.1 Unit Terkecil Evaluasi — 4 Foto Nyata TP, FP, FN, TN" data-notes="Alokasi waktu: 2.0 menit. Mulai Bab 3 dari unit paling konkret: 1 foto uji menghasilkan tepat 1 dari 4 status (TP, FP, FN, TN). Tampilkan 4 foto NYATA dari Test Set kita fokus ke kelas Christoph beserta label asli &amp; tebakan CNN pemenang!">
      <div class="kicker">BAB 3 &middot; TAHAP 3.1 &middot; UNIT TERKECIL EVALUASI (FOKUS KELAS: CHRISTOPH)</div>
      <h2>Mulai dari <span class="hl-green">1 Foto Uji</span>: 4 Kemungkinan (<span class="hl-green">TP</span>, <span class="hl-red">FP</span>, <span class="hl-yellow">FN</span>, <span class="hl-blue">TN</span>)</h2>
      <p class="subtitle">Sebelum membuka tabel 5&times;5, lihat <strong>4 foto nyata Test Set</strong> dan tebakan asli CNN pemenang kita untuk <strong>Christoph</strong>:</p>

      <div class="grid-2" style="flex:1; align-items:stretch; gap:12px;">
        <div class="card tint-green" style="padding:12px 14px; flex-direction:row; align-items:center; gap:14px;">
          <img src="{o_tp['img']}" alt="TP Christoph" style="width:126px; height:126px; border-radius:11px; object-fit:cover; border:2.8px solid #34A853; flex-shrink:0;"/>
          <div style="display:flex; flex-direction:column; gap:6px;">
            <span class="pill green" style="width:fit-content; font-size:9.8px;">&#10003; TP &middot; TRUE POSITIVE ({chr_m['tp']} foto)</span>
            <div style="font-family:var(--font-title); font-size:14px; font-weight:700; color:#137333;">Asli {o_tp['true_label']} &rarr; Tebak {o_tp['pred_label']} ({o_tp['conf_pct']}%)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.42;"><strong>Tebakan Tepat!</strong> Model melihat Christoph dan benar menebaknya Christoph.</div>
            <div style="font-family:var(--font-code); font-size:9.8px; color:#137333; font-weight:700;">&rarr; Menaikkan Precision &amp; Recall</div>
          </div>
        </div>

        <div class="card tint-red" style="padding:12px 14px; flex-direction:row; align-items:center; gap:14px;">
          <img src="{o_fp['img']}" alt="FP Christoph" style="width:126px; height:126px; border-radius:11px; object-fit:cover; border:2.8px solid #EA4335; flex-shrink:0;"/>
          <div style="display:flex; flex-direction:column; gap:6px;">
            <span class="pill red" style="width:fit-content; font-size:9.8px;">&#10007; FP &middot; FALSE POSITIVE ({chr_m['fp']} foto)</span>
            <div style="font-family:var(--font-title); font-size:14px; font-weight:700; color:#C5221F;">Asli {o_fp['true_label']} &rarr; Dituduh {o_fp['pred_label']} ({o_fp['conf_pct']}%)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.42;"><strong>Alarm Palsu!</strong> Foto tokoh lain malah ikut ditebak Christoph.</div>
            <div style="font-family:var(--font-code); font-size:9.8px; color:#C5221F; font-weight:700;">&rarr; Merusak Precision (Kolom)</div>
          </div>
        </div>

        <div class="card tint-yellow" style="padding:12px 14px; flex-direction:row; align-items:center; gap:14px;">
          <img src="{o_fn['img']}" alt="FN Christoph" style="width:126px; height:126px; border-radius:11px; object-fit:cover; border:2.8px solid #FBBC04; flex-shrink:0;"/>
          <div style="display:flex; flex-direction:column; gap:6px;">
            <span class="pill yellow" style="width:fit-content; font-size:9.8px;">&#10007; FN &middot; FALSE NEGATIVE ({chr_m['fn']} foto)</span>
            <div style="font-family:var(--font-title); font-size:14px; font-weight:700; color:#B06000;">Asli {o_fn['true_label']} &rarr; Tebak {o_fn['pred_label']} ({o_fn['conf_pct']}%)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.42;"><strong>Terlewat!</strong> Christoph asli gagal dikenali dan masuk ke kelas lain.</div>
            <div style="font-family:var(--font-code); font-size:9.8px; color:#B06000; font-weight:700;">&rarr; Merusak Recall (Baris)</div>
          </div>
        </div>

        <div class="card tint-blue" style="padding:12px 14px; flex-direction:row; align-items:center; gap:14px;">
          <img src="{o_tn['img']}" alt="TN Christoph" style="width:126px; height:126px; border-radius:11px; object-fit:cover; border:2.8px solid #4285F4; flex-shrink:0;"/>
          <div style="display:flex; flex-direction:column; gap:6px;">
            <span class="pill blue" style="width:fit-content; font-size:9.8px;">&#10003; TN &middot; TRUE NEGATIVE ({chr_m['tn']} foto)</span>
            <div style="font-family:var(--font-title); font-size:14px; font-weight:700; color:#1A73E8;">Asli {o_tn['true_label']} &rarr; Tebak {o_tn['pred_label']} ({o_tn['conf_pct']}%)</div>
            <div style="font-size:11.8px; color:#3C4043; line-height:1.42;"><strong>Benar Bukan Christoph!</strong> Foto tokoh lain dan model tidak menuduhnya Christoph.</div>
            <div style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8; font-weight:700;">&rarr; Aman di luar baris &amp; kolom Christoph</div>
          </div>
        </div>
      </div>

      <div class="callout" style="font-size:11.4px; padding:6px 11px; margin-top:8px;">
        <strong>Langkah berikutnya:</strong> Sebelum menggabungkan <code>TP/FP/FN/TN</code> ke tabel 5&times;5, lihat dulu kenapa <strong>1 angka Accuracy saja bisa menipu</strong>!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S24 · 3.2 JEBAKAN ACCURACY PARADOX (BIGGER VISUALS & PHOTO BADGES!) (1.5m)
    # =========================================================================
    dots_svg = []
    for r in range(5):
        for c in range(20):
            idx_d = r * 20 + c
            col_d = "#4285F4" if idx_d < 90 else "#EA4335"
            dots_svg.append(f'<circle cx="{16 + c*15.2}" cy="{18 + r*18}" r="5.5" fill="{col_d}"/>')
    dots_str = "".join(dots_svg)

    wk_badges = []
    for i, lbl in enumerate(d["class_labels"]):
        ok_c = weak_cmp["cm"][i][i]
        tot_c = sum(weak_cmp["cm"][i])
        bg_b = "#E6F4EA" if ok_c > 0 else "#FCE8E6"
        fg_b = "#137333" if ok_c > 0 else "#C5221F"
        sym = "&#10003;" if ok_c > 0 else "&#10007;"
        wk_badges.append(
            f'<div style="background:{bg_b}; border:1.5px solid {fg_b}; border-radius:9px; padding:7px 4px; text-align:center;">'
            f'<img src="assets/P05/thumb_{d["classes"][i]}.jpg" alt="{lbl}" style="width:52px; height:52px; border-radius:7px; object-fit:cover;"/>'
            f'<div style="font-family:var(--font-title); font-size:9.8px; font-weight:700; color:{fg_b}; margin-top:4px;">{lbl[:4]} {sym}</div>'
            f'<div style="font-family:var(--font-code); font-size:10px; font-weight:800; color:{fg_b};">{ok_c}/{tot_c}</div></div>'
        )

    slides.append(f"""
    <section class="slide" data-title="3.2 Jebakan Accuracy Paradox" data-notes="Alokasi waktu: 1.5 menit. Tunjukkan dengan 2 ilustrasi konkret (grid 90 Anna vs 10 Olaf + bukti nyata 5 tokoh CNN Kecil pada Dataset Frozen Final) mengapa Accuracy saja menyesatkan.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.2 &middot; BATASAN ACCURACY</div>
      <h2>Mengapa <span class="hl-red">Accuracy</span> Saja Bisa Menipu? (<em>Accuracy Paradox</em>)</h2>
      <p class="subtitle"><strong>Accuracy</strong> hanya menghitung persentase tebakan benar total &mdash; ia buta terhadap kelas yang gagal total!</p>

      <div class="grid-2" style="flex:1; align-items:stretch; gap:14px;">
        <div class="card tint-yellow" style="padding:14px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-yellow"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
              <span class="pill yellow">KASUS 1 &middot; DATA TIDAK SEIMBANG</span>
              <div class="card-title" style="margin-top:5px; font-size:15.5px; color:#B06000;">90 Foto Anna + 10 Foto Olaf</div>
            </div>
            <div style="display:flex; gap:5px;">
              <img src="assets/P05/thumb_anna.jpg" alt="Anna" style="width:42px; height:42px; border-radius:8px; object-fit:cover; border:2px solid #4285F4;"/>
              <img src="assets/P05/thumb_olaf.jpg" alt="Olaf" style="width:42px; height:42px; border-radius:8px; object-fit:cover; border:2px solid #EA4335;"/>
            </div>
          </div>
          <svg viewBox="0 0 322 108" style="width:100%; height:112px; background:#FFF; border:1.4px solid #FDE293; border-radius:10px;">
            {dots_str}
          </svg>
          <div style="background:#FFF; border:1px solid #FDE293; border-radius:9px; padding:10px 11px; font-family:var(--font-code); font-size:11.4px; line-height:1.52;">
            Model malas yang <strong>SELALU menebak "Anna"</strong>:<br/>
            &bull; <span style="color:#1A73E8; font-weight:700;">Biru (Anna): 90/90</span> &middot; <span style="color:#C5221F; font-weight:700;">Merah (Olaf): 0/10!</span><br/>
            &bull; <strong>Accuracy = 90%</strong> (terlihat hebat!) &middot; <strong>Recall Olaf = 0%</strong>!
          </div>
          <div class="mini-box" style="font-size:11px; background:#FFF;"><strong>Pelajaran:</strong> Accuracy tinggi dapat menyembunyikan kebutaan total pada kelas minoritas.</div>
        </div>

        <div class="card tint-red" style="padding:14px 15px; justify-content:space-between; gap:10px;">
          <div class="card-top-bar bar-red"></div>
          <div>
            <span class="pill red">KASUS 2 &middot; BUKTI NYATA DATASET FROZEN FINAL</span>
            <div class="card-title" style="margin-top:5px; font-size:15.5px; color:#C5221F;">{weak_cmp['label']} ({sp['test']['total']} Foto Test)</div>
          </div>
          <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:7px;">
            {''.join(wk_badges)}
          </div>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:9px; padding:10px 11px; font-family:var(--font-code); font-size:11.4px; line-height:1.52;">
            Model ini menebak <strong>{wk_dom_cnt}/{sp['test']['total']} foto Test</strong> sebagai <em>{wk_dom_cls}</em>!<br/>
            &bull; <strong>Accuracy = {weak_cmp['test_acc']}%</strong> (terlihat &gt; 20% tebak acak)<br/>
            &bull; <strong style="color:#C5221F;">Macro F1 = {weak_cmp['test_f1_macro']}%</strong> (langsung membongkar kolaps!)
          </div>
          <div class="callout green" style="font-size:11px; padding:7px 10px;">
            <strong>Langkah berikutnya:</strong> Gabungkan semua <code>TP/FP/FN/TN</code> ke dalam <strong>Confusion Matrix 5&times;5</strong>!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S25 · 3.3 CONFUSION MATRIX 5x5 + KOMPAS VISUAL BARIS (RECALL) VS KOLOM (PRECISION) (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.3 Confusion Matrix 5x5 &amp; Arah Baca Baris vs Kolom" data-notes="Alokasi waktu: 2.0 menit. Gabungkan 4 kotak TP/FP/FN/TN Slide 23 menjadi Confusion Matrix 5x5 nyata ({ev_all['count']} foto Test Set). Gunakan diagram panah Baris (Recall) vs Kolom (Precision) agar peserta langsung hafal cara membacanya.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.3 &middot; PETA KESALAHAN MODEL</div>
      <h2>Gabungkan Jadi <span class="hl-blue">Confusion Matrix 5&times;5</span></h2>
      <p class="subtitle">Semua <code>{ev_all['count']}</code> foto Test Set terpetakan di 1 tabel silang: <strong>Label Asli (Baris)</strong> vs <strong>Prediksi Model (Kolom)</strong>.</p>

      <div class="split-40-60" style="grid-template-columns:1.05fr 0.95fr; align-items:stretch; gap:14px;">
        <div class="card surface" style="padding:9px 11px; align-items:center; justify-content:center;">
          <img src="assets/P05/04_confusion_matrix_test.png" alt="Confusion Matrix 5x5 Test Set Dataset Frozen Final" style="max-height:345px; width:100%; object-fit:contain; border-radius:8px;"/>
          <div style="font-size:10.6px; color:#5F6368; margin-top:4px; text-align:center;">Diagonal biru gelap = tebakan benar ({cm_diag_expr} = {sum(cm_diag_vals)} foto). Di luar diagonal = karakter tertukar!</div>
        </div>

        <div class="card tint-blue" style="padding:13px 15px; justify-content:space-between; gap:9px;">
          <div class="card-top-bar bar-blue"></div>
          <div style="font-family:var(--font-title); font-size:13.8px; font-weight:700; color:#1A73E8;">Kompas Arah Baca (Contoh Kelas Christoph):</div>
          <svg viewBox="0 0 360 130" style="width:100%; height:128px; background:#FFF; border:1.4px solid #C6DAFC; border-radius:10px; display:block;">
            <rect x="14" y="14" width="154" height="58" rx="9" fill="#FEF7E0" stroke="#FBBC04" stroke-width="1.8"/>
            <text x="91" y="36" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#B06000">BARIS (&rarr;) = RECALL</text>
            <text x="91" y="56" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.5" fill="#3C4043">Foto Asli: {chr_m['tp']}+{chr_m['fn']}={chr_m['tp']+chr_m['fn']}</text>
            <rect x="192" y="14" width="154" height="58" rx="9" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.8"/>
            <text x="269" y="36" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#1A73E8">KOLOM (&darr;) = PRECISION</text>
            <text x="269" y="56" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.5" fill="#3C4043">Tebakan: {chr_m['tp']}+{chr_m['fp']}={chr_m['tp']+chr_m['fp']}</text>
            <rect x="14" y="84" width="332" height="34" rx="8" fill="#E6F4EA" stroke="#34A853" stroke-width="1.5"/>
            <text x="180" y="105" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10.2" font-weight="800" fill="#137333">Titik Temu Baris &amp; Kolom = TP ({chr_m['tp']} foto tepat!)</text>
          </svg>
          <div class="grid-2" style="gap:8px;">
            <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:8px 10px; font-size:11.2px;">
              <strong style="color:#137333;">TP = {chr_m['tp']}</strong> &middot; Asli &amp; tebak Christoph.
            </div>
            <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; padding:8px 10px; font-size:11.2px;">
              <strong style="color:#C5221F;">FP = {chr_m['fp']}</strong> &middot; {chr_fp_desc} dituduh Christoph.
            </div>
            <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:8px 10px; font-size:11.2px;">
              <strong style="color:#B06000;">FN = {chr_m['fn']}</strong> &middot; Christoph asli terlewat.
            </div>
            <div class="mini-box" style="background:#FFF; border-color:#DADCE0; padding:8px 10px; font-size:11.2px;">
              <strong>TN = {chr_m['tn']}</strong> &middot; Bukan Christoph &amp; benar.
            </div>
          </div>
          <div class="callout green" style="font-size:11px; padding:7px 10px;">
            <strong>Langkah berikutnya:</strong> Ubah angka <code>TP={chr_m['tp']}, FP={chr_m['fp']}, FN={chr_m['fn']}</code> menjadi 4 metrik skor resmi!
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S26 · 3.4 RUMUS & INTUISI 4 METRIK (BIGGER 2x2 SVGs & REAL-WORLD CUES!) (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="3.4 Memahami Accuracy, Precision, Recall &amp; F1-Score" data-notes="Alokasi waktu: 2.0 menit. Sajikan intuisi sehari-hari + mini-matriks visual 2x2 yang menyorot tepat sel mana yang dipakai oleh Accuracy (diagonal), Precision (kolom), Recall (baris), dan F1-Score (harmoni P &amp; R) pada angka nyata Christoph.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.4 &middot; 4 METRIK EVALUASI UTAMA</div>
      <h2>Rumus &amp; Intuisi <span class="hl-blue">Accuracy</span>, <span class="hl-red">Precision</span>, <span class="hl-green">Recall</span> &amp; <span class="hl-yellow">F1-Score</span></h2>
      <p class="subtitle">Lihat kotak mana yang disorot pada matriks &mdash; tiap metrik menjawab 1 pertanyaan praktis berbeda:</p>

      <div class="grid-2" style="flex:1; align-items:stretch; gap:12px;">
        <div class="card tint-blue" style="padding:13px 15px; justify-content:space-between; gap:7px;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
            <div style="flex:1;">
              <span class="pill blue">1. ACCURACY (KESELURUHAN)</span>
              <div style="font-size:13px; font-weight:700; color:#202124; margin-top:6px;">&ldquo;Berapa % seluruh tebakan yang benar?&rdquo;</div>
              <div class="mini-box" style="font-family:var(--font-code); font-size:11.4px; margin-top:6px; padding:6px 9px; background:#FFF;">(Total Benar Diagonal) / (Total Foto)</div>
            </div>
            <svg viewBox="0 0 76 76" style="width:82px; height:82px; flex-shrink:0;">
              <rect x="4" y="4" width="32" height="32" rx="6" fill="#4285F4"/><text x="20" y="24" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#FFF">TP</text>
              <rect x="40" y="4" width="32" height="32" rx="6" fill="#F1F3F4" stroke="#DADCE0"/><text x="56" y="24" text-anchor="middle" font-family="Poppins,Arial" font-size="10" fill="#9AA0A6">FN</text>
              <rect x="4" y="40" width="32" height="32" rx="6" fill="#F1F3F4" stroke="#DADCE0"/><text x="20" y="60" text-anchor="middle" font-family="Poppins,Arial" font-size="10" fill="#9AA0A6">FP</text>
              <rect x="40" y="40" width="32" height="32" rx="6" fill="#4285F4"/><text x="56" y="60" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#FFF">TN</text>
            </svg>
          </div>
          <div style="font-size:11.6px; color:#1A73E8;"><strong>Test Set:</strong> <code>({cm_diag_expr}) / {ev_all['count']} = <strong>{ev_all['accuracy']}%</strong></code></div>
          <div style="font-size:10.6px; color:#5F6368; background:#FFF; border:1px solid #C6DAFC; border-radius:7px; padding:5px 8px;"><strong>Cocok saat:</strong> jumlah foto tiap kelas seimbang &amp; tidak ada kelas 0%.</div>
        </div>

        <div class="card tint-red" style="padding:13px 15px; justify-content:space-between; gap:7px;">
          <div class="card-top-bar bar-red"></div>
          <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
            <div style="flex:1;">
              <span class="pill red">2. PRECISION (KETEPATAN)</span>
              <div style="font-size:13px; font-weight:700; color:#202124; margin-top:6px;">&ldquo;Saat dituduh Christoph, seberapa sering benar?&rdquo;</div>
              <div class="mini-box" style="font-family:var(--font-code); font-size:11.4px; margin-top:6px; padding:6px 9px; background:#FFF;">TP / (TP + FP) &nbsp;[Baca KOLOM]</div>
            </div>
            <svg viewBox="0 0 76 76" style="width:82px; height:82px; flex-shrink:0;">
              <rect x="4" y="4" width="32" height="32" rx="6" fill="#34A853"/><text x="20" y="24" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#FFF">TP</text>
              <rect x="40" y="4" width="32" height="32" rx="6" fill="#F1F3F4" stroke="#DADCE0"/><text x="56" y="24" text-anchor="middle" font-family="Poppins,Arial" font-size="10" fill="#9AA0A6">FN</text>
              <rect x="4" y="40" width="32" height="32" rx="6" fill="#EA4335"/><text x="20" y="60" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#FFF">FP</text>
              <rect x="40" y="40" width="32" height="32" rx="6" fill="#F1F3F4" stroke="#DADCE0"/><text x="56" y="60" text-anchor="middle" font-family="Poppins,Arial" font-size="10" fill="#9AA0A6">TN</text>
            </svg>
          </div>
          <div style="font-size:11.6px; color:#C5221F;"><strong>Christoph:</strong> <code>{chr_m['tp']} / ({chr_m['tp']}+{chr_m['fp']}) = <strong>{chr_m['precision']}%</strong></code> ({chr_m['fp']} alarm palsu)</div>
          <div style="font-size:10.6px; color:#5F6368; background:#FFF; border:1px solid #F6AEA9; border-radius:7px; padding:5px 8px;"><strong>Kritis saat:</strong> salah tuduh itu mahal (mis. filter spam agar email penting tak terbuang).</div>
        </div>

        <div class="card tint-green" style="padding:13px 15px; justify-content:space-between; gap:7px;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
            <div style="flex:1;">
              <span class="pill green">3. RECALL (DAYA TANGKAP)</span>
              <div style="font-size:13px; font-weight:700; color:#202124; margin-top:6px;">&ldquo;Dari semua Christoph asli, berapa yang ketemu?&rdquo;</div>
              <div class="mini-box" style="font-family:var(--font-code); font-size:11.4px; margin-top:6px; padding:6px 9px; background:#FFF;">TP / (TP + FN) &nbsp;[Baca BARIS]</div>
            </div>
            <svg viewBox="0 0 76 76" style="width:82px; height:82px; flex-shrink:0;">
              <rect x="4" y="4" width="32" height="32" rx="6" fill="#34A853"/><text x="20" y="24" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#FFF">TP</text>
              <rect x="40" y="4" width="32" height="32" rx="6" fill="#FBBC04"/><text x="56" y="24" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#202124">FN</text>
              <rect x="4" y="40" width="32" height="32" rx="6" fill="#F1F3F4" stroke="#DADCE0"/><text x="20" y="60" text-anchor="middle" font-family="Poppins,Arial" font-size="10" fill="#9AA0A6">FP</text>
              <rect x="40" y="40" width="32" height="32" rx="6" fill="#F1F3F4" stroke="#DADCE0"/><text x="56" y="60" text-anchor="middle" font-family="Poppins,Arial" font-size="10" fill="#9AA0A6">TN</text>
            </svg>
          </div>
          <div style="font-size:11.6px; color:#137333;"><strong>Christoph:</strong> <code>{chr_m['tp']} / ({chr_m['tp']}+{chr_m['fn']}) = <strong>{chr_m['recall']}%</strong></code> ({chr_m['fn']} foto luput)</div>
          <div style="font-size:10.6px; color:#5F6368; background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:5px 8px;"><strong>Kritis saat:</strong> terlewat itu bahaya (mis. skrining penyakit / deteksi cacat pabrik).</div>
        </div>

        <div class="card tint-yellow" style="padding:13px 15px; justify-content:space-between; gap:7px;">
          <div class="card-top-bar bar-yellow"></div>
          <div style="display:flex; justify-content:space-between; align-items:center; gap:12px;">
            <div style="flex:1;">
              <span class="pill yellow">4. F1-SCORE (HARMONI P &amp; R)</span>
              <div style="font-size:13px; font-weight:700; color:#202124; margin-top:6px;">&ldquo;Apakah Precision &amp; Recall sama-sama bagus?&rdquo;</div>
              <div class="mini-box" style="font-family:var(--font-code); font-size:11.4px; margin-top:6px; padding:6px 9px; background:#FFF;">2 &times; (P &times; R) / (P + R)</div>
            </div>
            <svg viewBox="0 0 76 76" style="width:82px; height:82px; flex-shrink:0;">
              <line x1="10" y1="34" x2="66" y2="34" stroke="#B06000" stroke-width="3" stroke-linecap="round"/>
              <polygon points="38,34 28,64 48,64" fill="#FBBC04" stroke="#B06000" stroke-width="1.5"/>
              <circle cx="18" cy="21" r="11" fill="#EA4335"/><text x="18" y="25" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#FFF">P</text>
              <circle cx="58" cy="21" r="11" fill="#34A853"/><text x="58" y="25" text-anchor="middle" font-family="Poppins,Arial" font-size="11" font-weight="800" fill="#FFF">R</text>
            </svg>
          </div>
          <div style="font-size:11.6px; color:#B06000;"><strong>Christoph:</strong> <code>2&times;{chr_m['precision']}&times;{chr_m['recall']}/({chr_m['precision']}+{chr_m['recall']}) = <strong>{chr_m['f1_score']}%</strong></code></div>
          <div style="font-size:10.6px; color:#5F6368; background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:5px 8px;"><strong>Kelebihan:</strong> menghukum keras jika salah satu P atau R anjlok (0% &rarr; F1 = 0%).</div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S27 · 3.5 SIMULATOR #3 INTERAKTIF: KALKULATOR CONFUSION MATRIX & P/R/F1 LIVE (2.0m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-metrics-slide" data-title="3.5 Simulator #3 — Kalkulator Confusion Matrix &amp; Precision/Recall/F1 Live" data-notes="Alokasi waktu: 2.0 menit. Klik tiap karakter (Anna, Elsa, Christoph, Olaf, Sven) untuk menyorot otomatis sel TP hijau, Kolom Precision biru, dan Baris Recall kuning pada Confusion Matrix 5x5 nyata, atau ubah slider TP/FP/FN secara langsung.">
      <div class="kicker">BAB 3 &middot; TAHAP 3.5 &middot; SIMULATOR #3 INTERAKTIF</div>
      <h2>Simulator #3: <span class="hl-blue">Kalkulator Confusion Matrix</span> &amp; <span class="hl-green">P / R / F1 Live</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-met-1" style="padding:10px 13px; gap:5px;">
            <div class="card-top-bar bar-blue"></div>
            <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#1A73E8;">1. Sorot 1 Karakter pada Test Set Nyata:</div>
            <div style="display:flex; flex-wrap:wrap; gap:4px;">
              <button type="button" class="btn-ui outline" id="met-cls-0" onclick="setMetricClass(0)" style="padding:4px 8px; font-size:10px;">Anna</button>
              <button type="button" class="btn-ui outline" id="met-cls-1" onclick="setMetricClass(1)" style="padding:4px 8px; font-size:10px;">Elsa</button>
              <button type="button" class="btn-ui" id="met-cls-2" onclick="setMetricClass(2)" style="padding:4px 8px; font-size:10px;">Christoph</button>
              <button type="button" class="btn-ui outline" id="met-cls-3" onclick="setMetricClass(3)" style="padding:4px 8px; font-size:10px;">Olaf</button>
              <button type="button" class="btn-ui outline" id="met-cls-4" onclick="setMetricClass(4)" style="padding:4px 8px; font-size:10px;">Sven</button>
            </div>
          </div>
          <div class="card surface sync-card" id="sc-met-2" style="padding:10px 13px; gap:5px;">
            <div class="card-top-bar bar-yellow"></div>
            <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#B06000;">2. Ubah Slider TP / FP / FN (Coba Sendiri!):</div>
            <div style="display:flex; flex-direction:column; gap:4px; font-size:11px;">
              <div style="display:grid; grid-template-columns:86px 1fr 28px; align-items:center; gap:6px;">
                <span style="color:#137333; font-weight:700;">TP (Benar):</span>
                <input type="range" id="met-sl-tp" min="0" max="15" value="{chr_m['tp']}" oninput="updateCustomMetric()" style="accent-color:#137333;"/>
                <strong id="met-v-tp" style="font-family:var(--font-code);">{chr_m['tp']}</strong>
              </div>
              <div style="display:grid; grid-template-columns:86px 1fr 28px; align-items:center; gap:6px;">
                <span style="color:#C5221F; font-weight:700;">FP (Palsu):</span>
                <input type="range" id="met-sl-fp" min="0" max="15" value="{chr_m['fp']}" oninput="updateCustomMetric()" style="accent-color:#C5221F;"/>
                <strong id="met-v-fp" style="font-family:var(--font-code);">{chr_m['fp']}</strong>
              </div>
              <div style="display:grid; grid-template-columns:86px 1fr 28px; align-items:center; gap:6px;">
                <span style="color:#B06000; font-weight:700;">FN (Luput):</span>
                <input type="range" id="met-sl-fn" min="0" max="15" value="{chr_m['fn']}" oninput="updateCustomMetric()" style="accent-color:#B06000;"/>
                <strong id="met-v-fn" style="font-family:var(--font-code);">{chr_m['fn']}</strong>
              </div>
            </div>
          </div>
          <div class="card surface sync-card" id="sc-met-3" style="padding:10px 13px; gap:5px;">
            <div class="card-top-bar bar-green"></div>
            <div style="font-family:var(--font-title); font-size:12.4px; font-weight:700; color:#137333;">3. Arti Angka Saat Ini:</div>
            <div id="met-interp" style="font-size:11.4px; color:#202124; line-height:1.42;">Memuat interpretasi...</div>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:grid; grid-template-columns:1.1fr 0.9fr; gap:12px; align-items:center; flex:1;">
            <div>
              <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#202124; margin-bottom:5px; text-align:center;">Confusion Matrix 5&times;5 Test Set (<code>n={ev_all['count']}</code>)</div>
              <div id="met-cm-grid"></div>
              <div style="font-size:9.8px; color:#5F6368; text-align:center; margin-top:5px;">
                <span style="color:#137333; font-weight:700;">Hijau = TP</span> &middot;
                <span style="color:#1A73E8; font-weight:700;">Biru = Kolom FP (Precision)</span> &middot;
                <span style="color:#B06000; font-weight:700;">Kuning = Baris FN (Recall)</span>
              </div>
            </div>
            <div style="display:flex; flex-direction:column; gap:8px;">
              <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; padding:9px;">
                <div style="display:flex; justify-content:space-between; font-family:var(--font-title); font-size:12px; font-weight:700; color:#C5221F;"><span>Precision</span><span id="met-out-p">{chr_m['precision']}%</span></div>
                <div class="prob-track" style="height:10px; margin:4px 0;"><div id="met-bar-p" class="prob-fill" style="width:{chr_m['precision']}%; background:#EA4335;"></div></div>
                <div id="met-eq-p" style="font-family:var(--font-code); font-size:10px; color:#3C4043;">{chr_m['tp']} / ({chr_m['tp']} + {chr_m['fp']}) = {chr_m['precision']}%</div>
              </div>
              <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5; padding:9px;">
                <div style="display:flex; justify-content:space-between; font-family:var(--font-title); font-size:12px; font-weight:700; color:#137333;"><span>Recall</span><span id="met-out-r">{chr_m['recall']}%</span></div>
                <div class="prob-track" style="height:10px; margin:4px 0;"><div id="met-bar-r" class="prob-fill" style="width:{chr_m['recall']}%; background:#34A853;"></div></div>
                <div id="met-eq-r" style="font-family:var(--font-code); font-size:10px; color:#3C4043;">{chr_m['tp']} / ({chr_m['tp']} + {chr_m['fn']}) = {chr_m['recall']}%</div>
              </div>
              <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; padding:9px;">
                <div style="display:flex; justify-content:space-between; font-family:var(--font-title); font-size:12px; font-weight:700; color:#B06000;"><span>F1-Score (Harmoni)</span><span id="met-out-f1">{chr_m['f1_score']}%</span></div>
                <div class="prob-track" style="height:10px; margin:4px 0;"><div id="met-bar-f1" class="prob-fill" style="width:{chr_m['f1_score']}%; background:#FBBC04;"></div></div>
                <div id="met-eq-f1" style="font-family:var(--font-code); font-size:10px; color:#3C4043;">2&times;P&times;R/(P+R) = {chr_m['f1_score']}%</div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S28 · 3.6 CLASSIFICATION REPORT + INLINE F1 BARS & WEIGHTED SVG (1.5m)
    # =========================================================================
    cls_rows_html = []
    for r in per_cls:
        f1_w = max(0, min(100, int(round(r["f1_score"]))))
        bar_col = "#34A853" if f1_w >= 45 else ("#FBBC04" if f1_w > 0 else "#EA4335")
        cls_rows_html.append(
            f"<tr>"
            f"<td><strong>{r['label']}</strong></td>"
            f"<td><code>{r['support']}</code></td>"
            f"<td><code>{r['tp']}/{r['fp']}/{r['fn']}</code></td>"
            f"<td style='color:#1A73E8; font-weight:700;'><code>{r['precision']}%</code></td>"
            f"<td style='color:#B06000; font-weight:700;'><code>{r['recall']}%</code></td>"
            f"<td><div style='display:flex; align-items:center; gap:6px;'>"
            f"<div style='flex:1; height:8px; background:#ECEFF1; border-radius:4px; overflow:hidden;'><div style='width:{f1_w}%; height:100%; background:{bar_col};'></div></div>"
            f"<code style='color:{bar_col}; font-weight:800; min-width:38px; text-align:right;'>{r['f1_score']}%</code></div></td>"
            f"</tr>"
        )
    cls_rows_str = "\n".join(cls_rows_html)

    # Proportional SVG segments for Weighted Average
    w_segs = []
    cur_x = 2.0
    w_cols = ["#4285F4", "#34A853", "#FBBC04", "#EA4335", "#A142F4"]
    for idx_w, r in enumerate(per_cls):
        seg_w = round(r["support"] / ev_all["count"] * 252.0, 1)
        pct_i = round(r["support"] / ev_all["count"] * 100.0)
        w_segs.append(
            f'<rect x="{cur_x}" y="4" width="{max(10, seg_w - 3):.1f}" height="22" rx="4" fill="{w_cols[idx_w]}"/>'
            f'<text x="{cur_x + (seg_w - 3)/2:.1f}" y="18" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.4" font-weight="700" fill="#FFF">{pct_i}%</text>'
        )
        cur_x += seg_w

    slides.append(f"""
    <section class="slide" data-title="3.6 Classification Report &amp; Macro vs Weighted Average" data-notes="Alokasi waktu: 1.5 menit. Tampilkan tabel Classification Report resmi Test Set (61 foto) lengkap dengan batang visual F1 per tokoh, serta perbandingan bobot Macro Average (1/5 sama rata) vs Weighted Average (proporsional jumlah foto).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.6 &middot; CLASSIFICATION REPORT RESMI</div>
      <h2>Laporan 5 Kelas &amp; Beda <span class="hl-blue">Macro</span> vs <span class="hl-yellow">Weighted Avg</span></h2>
      <p class="subtitle">Evaluasi <strong>satu kali (one-shot)</strong> pada {ev_all['count']} foto Test Set memakai pemenang <code>{win['label']}</code>:</p>

      <div class="split-60-40" style="align-items:stretch; gap:14px;">
        <div class="card surface" style="padding:13px 15px; justify-content:space-between; gap:10px;">
          <table class="tbl" style="font-size:12.2px;">
            <thead>
              <tr>
                <th>Karakter</th>
                <th>Foto</th>
                <th>TP/FP/FN</th>
                <th>Precision</th>
                <th>Recall</th>
                <th style="min-width:118px;">F1-Score</th>
              </tr>
            </thead>
            <tbody>
              {cls_rows_str}
              <tr style="background:#E8F0FE; font-weight:700;">
                <td>Accuracy / Macro</td>
                <td><code>{ev_all['count']}</code></td>
                <td>&mdash;</td>
                <td><code>{ev_all['precision_macro']}%</code></td>
                <td><code>{ev_all['recall_macro']}%</code></td>
                <td style="color:#1A73E8;"><code>{ev_all['f1_macro']}%</code></td>
              </tr>
              <tr style="background:#FEF7E0; font-weight:700;">
                <td>Weighted Avg</td>
                <td><code>{ev_all['count']}</code></td>
                <td>&mdash;</td>
                <td><code>{ev_all['precision_weighted']}%</code></td>
                <td><code>{ev_all['recall_weighted']}%</code></td>
                <td style="color:#B06000;"><code>{ev_all['f1_weighted']}%</code></td>
              </tr>
            </tbody>
          </table>
          <div class="callout green" style="font-size:11.6px; padding:8px 11px;">
            <strong>Temuan Evaluasi:</strong> <em>Christoph</em> (<code>F1 {chr_m['f1_score']}%</code>) &amp; <em>Olaf</em> (<code>Recall {olaf_m['recall']}%</code>) mulai tertangkap, sementara <em>Elsa &amp; Sven</em> masih <code>0%</code>!
          </div>
        </div>

        <div style="display:flex; flex-direction:column; gap:11px; justify-content:space-between;">
          <div class="card tint-blue" style="padding:13px 15px; gap:8px; flex:1; justify-content:space-between;">
            <div class="card-top-bar bar-blue"></div>
            <div>
              <span class="pill blue">MACRO AVERAGE ({ev_all['f1_macro']}%)</span>
              <div class="card-title" style="font-size:14.8px; color:#1A73E8; margin-top:5px;">Bobot Sama Rata (1/5 per Tokoh)</div>
            </div>
            <svg viewBox="0 0 260 30" style="width:100%; height:30px;">
              <rect x="2" y="4" width="48" height="22" rx="4" fill="#4285F4"/><text x="26" y="18" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.6" font-weight="700" fill="#FFF">20%</text>
              <rect x="54" y="4" width="48" height="22" rx="4" fill="#4285F4"/><text x="78" y="18" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.6" font-weight="700" fill="#FFF">20%</text>
              <rect x="106" y="4" width="48" height="22" rx="4" fill="#4285F4"/><text x="130" y="18" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.6" font-weight="700" fill="#FFF">20%</text>
              <rect x="158" y="4" width="48" height="22" rx="4" fill="#4285F4"/><text x="182" y="18" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.6" font-weight="700" fill="#FFF">20%</text>
              <rect x="210" y="4" width="48" height="22" rx="4" fill="#4285F4"/><text x="234" y="18" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="8.6" font-weight="700" fill="#FFF">20%</text>
            </svg>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.45;">Wajib dipakai agar kelas yang gagal total (seperti <em>Elsa/Sven 0%</em>) langsung terlihat menurunkan skor rata-rata!</div>
          </div>
          <div class="card tint-yellow" style="padding:13px 15px; gap:8px; flex:1; justify-content:space-between;">
            <div class="card-top-bar bar-yellow"></div>
            <div>
              <span class="pill yellow">WEIGHTED AVERAGE ({ev_all['f1_weighted']}%)</span>
              <div class="card-title" style="font-size:14.8px; color:#B06000; margin-top:5px;">Ditimbang Sesuai Jumlah Foto</div>
            </div>
            <svg viewBox="0 0 260 30" style="width:100%; height:30px;">
              {''.join(w_segs)}
            </svg>
            <div style="font-size:11.6px; color:#3C4043; line-height:1.45;">Memberi bobot sesuai <code>support</code> (mis. {sup_max['label']} <code>{sup_max['support']}/{ev_all['count']}</code> lebih berat dari {sup_min['label']} <code>{sup_min['support']}/{ev_all['count']}</code>). Karena jumlah foto kita hampir rata, Macro &amp; Weighted hampir sama.</div>
          </div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S29 · 3.7 AUDIT FOTO NYATA TEST SET: POLOS VS RAMAI (BIGGER PHOTOS + STATUS RIBBON!) (2.0m)
    # =========================================================================
    def _audit_photo_tiles(items: list[dict], is_polos: bool) -> str:
        tiles = []
        for it in items[:3]:
            ok = it.get("correct", is_polos)
            brd = "#34A853" if ok else "#EA4335"
            tag_bg = "#E6F4EA" if ok else "#FCE8E6"
            tag_fg = "#137333" if ok else "#C5221F"
            ribbon_bg = "rgba(19,115,51,0.90)" if ok else "rgba(197,34,31,0.90)"
            ribbon_txt = "&#10003; BENAR" if ok else "&#10007; MELESET"
            sym = "&#10003;" if ok else "&#10007;"
            tiles.append(f"""
            <div style="background:#FFF; border:2px solid {brd}; border-radius:11px; padding:6px; text-align:center; display:flex; flex-direction:column; justify-content:space-between; gap:5px;">
              <div style="position:relative; border-radius:8px; overflow:hidden;">
                <img src="{it['img']}" alt="{it['true_label']}" style="width:100%; height:152px; object-fit:cover; display:block;"/>
                <span style="position:absolute; top:5px; right:5px; background:{ribbon_bg}; color:#FFF; font-family:var(--font-title); font-size:8.4px; font-weight:800; padding:2px 6px; border-radius:999px;">{ribbon_txt}</span>
              </div>
              <div style="font-size:10.4px; color:#5F6368;">Asli: <strong style="color:#202124;">{it['true_label']}</strong></div>
              <div style="background:{tag_bg}; color:{tag_fg}; border-radius:6px; padding:4px 4px; font-family:var(--font-code); font-size:9.3px; font-weight:700;">{sym} {it['pred_label']} ({it['conf_pct']}%)</div>
            </div>""")
        return "".join(tiles)

    slides.append(f"""
    <section class="slide" data-title="3.7 Audit Foto Nyata: Polos vs Ramai" data-notes="Alokasi waktu: 2.0 menit. Tanpa grafik batang perbandingan — langsung tampilkan 6 foto uji nyata Test Set (3 Polos benar vs 3 Ramai meleset) untuk memperlihatkan secara visual mengapa CNN biasa dari nol masih kuat di latar polos ({ev_pol['accuracy']}%) namun jatuh di latar rak ramai ({ev_ram['accuracy']}%, gap {ev['polos_ramai_gap_pp']} pp).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.7 &middot; AUDIT FOTO NYATA SUB-KONDISI TEST SET</div>
      <h2>Audit Foto Nyata: <span class="hl-green">Polos ({ev_pol['accuracy']}%)</span> vs <span class="hl-red">Ramai ({ev_ram['accuracy']}%)</span></h2>
      <p class="subtitle">Jangan cuma laporkan rata-rata <code>{ev_all['accuracy']}%</code> &mdash; lihat langsung bedanya tebakan CNN pada <strong>foto uji asli</strong>:</p>

      <div class="grid-2" style="flex:1; align-items:stretch; gap:14px;">
        <div class="card tint-green" style="padding:12px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill green">LATAR POLOS (n={ev_pol['count']})</span>
            <span style="font-family:var(--font-code); font-size:12px; font-weight:800; color:#137333;">Acc {ev_pol['accuracy']}% &middot; Macro F1 {ev_pol['f1_macro']}%</span>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px;">
            {_audit_photo_tiles(audit_pol, True)}
          </div>
          <div class="mini-box" style="font-size:11.2px; background:#FFF; border-color:#A8DAB5; color:#137333;">
            <strong>Kenapa lebih kuat?</strong> Dinding polos minim gangguan &mdash; filter warna &amp; bentuk CNN langsung fokus ke figurin.
          </div>
        </div>

        <div class="card tint-red" style="padding:12px 14px; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-red"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill red">LATAR RAMAI (n={ev_ram['count']})</span>
            <span style="font-family:var(--font-code); font-size:12px; font-weight:800; color:#C5221F;">Acc {ev_ram['accuracy']}% &middot; Macro F1 {ev_ram['f1_macro']}%</span>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px;">
            {_audit_photo_tiles(audit_ram, False)}
          </div>
          <div class="mini-box" style="font-size:11.2px; background:#FFF; border-color:#F6AEA9; color:#C5221F;">
            <strong>Kenapa jatuh?</strong> Di Train hanya ada <code>{sp['train']['ramai']}</code> foto Ramai tanpa Augmentasi &mdash; latar penuh benda mengecoh CNN!
          </div>
        </div>
      </div>

      <div class="callout yellow" style="font-size:11.4px; padding:7px 12px; margin-top:8px;">
        <strong>Temuan Kunci (Gap &minus;{ev['polos_ramai_gap_pp']} pp):</strong> Pemecahan kondisi ini jadi bukti ilmiah kenapa di <strong>P06</strong> kita wajib memakai <strong>Data Augmentation</strong>!
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S30 · 3.8 SIMULATOR #4 END-TO-END: SELECTION -> TRAINING -> EVALUATION (1.5m)
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-e2e-p05-slide" data-title="3.8 Simulator #4 — Alur Utuh Selection, Training &amp; Evaluation" data-notes="Alokasi waktu: 1.5 menit. Rangkai seluruh perjalanan Bab 1, Bab 2, dan Bab 3 ke dalam 1 Simulator End-to-End interaktif untuk membandingkan CNN Kecil (5.701 params) vs pemenang CNN 3 Blok Flatten ({win['val_acc']}% Val).">
      <div class="kicker">BAB 3 &middot; TAHAP 3.8 &middot; SIMULATOR #4 END-TO-END P05</div>
      <h2>Simulator #4: Alur Utuh <span class="hl-blue">Selection</span> &rarr; <span class="hl-red">Training</span> &rarr; <span class="hl-green">Evaluation</span></h2>
      <div class="split-40-60" style="align-items:stretch; gap:14px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
          <div class="card surface sync-card" id="sc-e2e-0" style="padding:8px 11px;">
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#1A73E8;">Tahap 1 &middot; Selection (Params &amp; Hyperparams)</div>
            <div style="font-size:10.5px; color:#3C4043;">Bandingkan filter/Dense/Head (<code>Total Params &amp; MB</code>) serta <code>LR</code> sebelum training.</div>
          </div>
          <div class="card surface sync-card" id="sc-e2e-1" style="padding:8px 11px;">
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#C5221F;">Tahap 2 &middot; Train/Val + Callbacks</div>
            <div style="font-size:10.5px; color:#3C4043;">Latih di {sp['train']['total']} foto, pantau Val {sp['val']['total']} foto &rarr; pilih pemenang di Validation!</div>
          </div>
          <div class="card surface sync-card" id="sc-e2e-2" style="padding:8px 11px;">
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#B06000;">Tahap 3 &middot; Buka Test Vault (1&times; Saja)</div>
            <div style="font-size:10.5px; color:#3C4043;">Jalankan prediksi sekali pada {sp['test']['total']} foto Test yang sebelumnya terkunci rapat.</div>
          </div>
          <div class="card surface sync-card" id="sc-e2e-3" style="padding:8px 11px;">
            <div style="font-family:var(--font-title); font-size:11.6px; font-weight:700; color:#137333;">Tahap 4 &middot; Matrix + Acc, P, R, F1</div>
            <div style="font-size:10.5px; color:#3C4043;">Susun Confusion Matrix &amp; hitung Accuracy, Precision, Recall, F1 (Polos vs Ramai).</div>
          </div>
          <div class="sim-bar pdf-keep-ui" style="gap:5px;">
            <button type="button" class="btn-ui outline" id="e2e-mdl-cnn_kecil" onclick="setE2eModel('cnn_kecil')" style="padding:4px 7px; font-size:9.8px;">CNN Kecil</button>
            <button type="button" class="btn-ui" id="e2e-mdl-win" onclick="setE2eModel('{win['key']}')" style="padding:4px 7px; font-size:9.8px;">{win['label']}</button>
            <button type="button" class="btn-ui" id="e2e-play-btn" onclick="toggleE2ePlay()" style="padding:4px 8px; font-size:9.8px; background:#34A853; border-color:#34A853;">&#9654; Play 4 Tahap</button>
            <button type="button" class="btn-ui outline" onclick="stepE2eStage()" style="padding:4px 7px; font-size:9.8px;">&#9197; Next</button>
            <button type="button" class="btn-ui outline" onclick="resetE2eSim()" style="padding:4px 7px; font-size:9.8px;">&#8634; Reset</button>
          </div>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:8px; justify-content:space-between;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill blue" id="e2e-head-pill" style="font-size:10.4px;">Model: {win['label']}</span>
            <span class="pill green" id="e2e-stage-pill" style="font-size:10px;">Tahap 4/4 &middot; Evaluasi Akhir</span>
          </div>
          <div style="flex:1; min-height:0; display:flex; align-items:center; justify-content:center; background:#FFF; border:1px solid #DADCE0; border-radius:10px; padding:6px;">
            <svg id="e2e-svg" viewBox="0 0 560 256" style="width:100%; height:100%; max-height:256px; display:block;"></svg>
          </div>
          <div id="e2e-status-line" style="font-family:var(--font-code); font-size:10.2px; text-align:center; background:#E6F4EA; color:#137333; border-radius:8px; padding:5px 9px;"></div>
        </div>
      </div>
      <div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>
    </section>
""")

    # =========================================================================
    # S31 · TANYA-JAWAB #4 (1.5m — BIGGER REAL OLAF TP VS FP PHOTO TILES!)
    # =========================================================================
    olaf_tp_tiles = "".join(
        f'<div style="text-align:center;"><img src="{it["img"]}" alt="Olaf TP" style="width:86px; height:86px; object-fit:cover; border-radius:9px; border:2.4px solid #34A853;"/>'
        f'<div style="font-size:9.2px; color:#137333; font-weight:700; margin-top:3px;">&#10003; Asli Olaf</div></div>'
        for it in (olaf_qa.get("tp") or [{"img": "assets/P05/thumb_olaf.jpg"}])[:2]
    )
    olaf_fp_tiles = "".join(
        f'<div style="text-align:center;"><img src="{it["img"]}" alt="Olaf FP" style="width:86px; height:86px; object-fit:cover; border-radius:9px; border:2.4px solid #EA4335;"/>'
        f'<div style="font-size:9.2px; color:#C5221F; font-weight:700; margin-top:3px;">&#10007; Asli {it.get("true_label","Lain")}</div></div>'
        for it in (olaf_qa.get("fp") or [{"img": "assets/P05/thumb_elsa.jpg", "true_label": "Elsa"}])[:3]
    )

    slides.append(
        make_qa_slide(
            qa_id="qa4",
            qa_num=4,
            kicker="TANYA-JAWAB #4 &middot; CHECKPOINT BAB 3 EVALUATION",
            title_html=f'Recall <span class="hl-green">{olaf_m["recall"]}%</span> tapi Precision <span class="hl-red">{olaf_m["precision"]}%</span>: Apa Artinya pada Olaf?',
            question_html=f"Pada Test Set nyata kita, karakter <strong>Olaf</strong> meraih <strong>Recall = {olaf_m['recall']}%</strong> (<code>{olaf_m['tp']}/{olaf_m['support']}</code> foto Olaf tertangkap), tetapi <strong>Precision = {olaf_m['precision']}%</strong> (<code>FP = {olaf_m['fp']}</code>). Apa maknanya yang paling tepat?",
            choices=[
                f"A. Model terlalu agresif menebak Olaf sehingga {olaf_m['fp']} foto tokoh lain ikut dituduh sebagai Olaf",
                "B. Setiap kali model menebak Olaf hampir selalu benar tanpa pernah terjadi alarm palsu",
                "C. Jumlah foto Olaf di Test Set jauh lebih sedikit dibanding jumlah False Positive-nya",
            ],
            correct_choice="A",
            answer_html=f"<strong>Jawaban: A!</strong> Recall tinggi (<code>{olaf_m['recall']}%</code>) artinya sebagian besar foto Olaf asli berhasil ditangkap, tetapi Precision rendah (<code>{olaf_m['precision']}%</code>) membuktikan model terlalu obral menebak Olaf hingga <code>{olaf_m['fp']}</code> foto karakter lain ikut dituduh Olaf!",
            vis_q_html=f"""
              <div style="display:flex; flex-direction:column; gap:11px; width:100%;">
                <div style="background:#E6F4EA; border:1.8px solid #34A853; border-radius:11px; padding:10px;">
                  <div style="font-family:var(--font-title); font-size:10.8px; font-weight:800; color:#137333; margin-bottom:7px;">Tebakan Olaf yang BENAR (TP={olaf_m['tp']}/{olaf_m['support']} &rarr; Recall {olaf_m['recall']}%):</div>
                  <div style="display:flex; justify-content:center; gap:14px;">{olaf_tp_tiles}</div>
                </div>
                <div style="background:#FCE8E6; border:1.8px solid #EA4335; border-radius:11px; padding:10px;">
                  <div style="font-family:var(--font-title); font-size:10.8px; font-weight:800; color:#C5221F; margin-bottom:7px;">Tokoh Lain Dituduh Olaf (FP={olaf_m['fp']} &rarr; Precision {olaf_m['precision']}%):</div>
                  <div style="display:flex; justify-content:center; gap:10px;">{olaf_fp_tiles}</div>
                </div>
              </div>
            """,
            vis_a_html=f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:13.5px; font-weight:800; color:#C5221F; text-align:center;">&#10003; Model Terlalu Agresif Menebak Olaf!</div>
                <div style="display:flex; justify-content:center; gap:10px; background:#FFF8F7; border:1.6px solid #F6AEA9; border-radius:10px; padding:9px;">{olaf_fp_tiles}</div>
                <div class="mini-box" style="text-align:left; font-size:11.8px; background:#E6F4EA; border-color:#A8DAB5; line-height:1.5;">
                  &bull; <strong>Recall {olaf_m['recall']}%:</strong> <code>{olaf_m['tp']}/{olaf_m['support']}</code> Olaf asli berhasil ketemu.<br/>
                  &bull; <strong>Precision {olaf_m['precision']}%:</strong> <code>{olaf_m['tp']}/({olaf_m['tp']}+{olaf_m['fp']})</code> &mdash; kebanyakan alarm palsu!
                </div>
              </div>
            """,
            footer_label=footer,
            notes="Alokasi waktu: 1.5 menit. Uji pemahaman peserta mengenai tradeoff Recall tinggi vs Precision rendah memakai foto asli Test Set Olaf.",
            bar_color="green",
            data_title=f"Tanya-Jawab #4 — Interpretasi Recall {olaf_m['recall']}% vs Precision {olaf_m['precision']}%",
            keep_vis_q=False,
        )
    )

    return slides
