"""Slides 27–45 (CRISP-DM Fase 5 Evaluation + Output, Kamus Istilah, 3 Pelajaran Utama & Closing)
for P07 Half-Project 2 v3.

Upgraded v3 (Informatif, Jelas & Terstruktur):
- Pembatas `make_cover_roadmap_slide` (`bg-red`) ber-3 kartu roadmap untuk Fase 5 Evaluation (S27).
- Slide konsep pemula baru untuk TP/FP/FN, Precision, Recall & F1-Score dengan contoh nyata Christoph (S32).
- Analisis mendalam Confusion Matrix 5x5 termasuk temuan blind spot Elsa (0x tebakan) & pasangan tertukar (S31).
- Q&A Reveal #3 untuk mengunci bahaya hanya melaporkan Accuracy tunggal (S39).
- Kamus Istilah Interaktif 12 istilah ber-filter & lompat slide `SXX` (S43).
- 3 Pelajaran Utama & Rekomendasi Perbaikan Nyata `make_summary_3pillars_slide` (S44).
- 100% sinkron dengan Sel 23–29 `half-code-project-2.ipynb`, 100% CNN-only, & Timeless.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import (  # noqa: E402
    make_closing_slide,
    make_cover_roadmap_slide,
    make_glossary_slide,
    make_qa_slide,
    make_summary_3pillars_slide,
)
from _slides_part1 import _fmt_int, _head  # noqa: E402


def build_part2_slides(d: dict, footer: str) -> list[str]:
    ftr = f'<div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>'
    cls_colors = ["#4285F4", "#EA4335", "#1A73E8", "#34A853", "#FBBC04"]

    sp = d["splits"]
    ev = d["evaluation"]
    ov = ev["overall"]
    bl_te = ev["baseline_majority"]
    pol = ev["polos"]
    ram = ev["ramai"]
    gap = ev["gap_polos_minus_ramai"]
    ci = ev["bootstrap_ci95"]
    cf = ev["confidence_stats"]
    sm = d["softmax_example"]
    gal = d["gallery_test"]
    win_sel = d["winner_selection"]
    trn = d["training"]
    runA = trn["runA"]
    runB = trn["runB"]
    sel_run = trn[trn["selected_run"]]
    zip_mb = d.get("results_zip_mb", 0.0)
    mc = d["model_card"]
    last_conv = mc.get("last_conv_layer", "conv_4")

    top_pairs = ev.get("top_confused_pairs", [])
    pair_lines = " &middot; ".join(
        f"{p['true']} &rarr; {p['pred']} (<code>{p['count']}&times;</code>)" for p in top_pairs[:2]
    ) or "Tidak ada kesalahan dominan"
    pred_dist = ev.get("pred_distribution", {})
    zero_pred_classes = [lbl for c, lbl in zip(d["classes"], d["class_labels"]) if pred_dist.get(c, 0) == 0]
    zero_pred_txt = (
        f"<strong>{', '.join(zero_pred_classes)}</strong> ditebak <code>0&times;</code> (blind spot!)"
        if zero_pred_classes
        else "Semua 5 karakter terprediksi minimal 1&times;."
    )
    top2_pred = sorted(
        [(lbl, pred_dist.get(c, 0)) for c, lbl in zip(d["classes"], d["class_labels"])],
        key=lambda x: -x[1],
    )[:2]
    dom_pred_txt = " &amp; ".join(f"{lbl} (<code>{cnt}&times;</code>)" for lbl, cnt in top2_pred)

    # Dynamic example class for S32 Precision/Recall concept (pick high-precision/low-recall or best F1)
    ex_cls = next((r for r in ov["per_class"] if r["precision"] >= 90 and r["recall"] < 60), ov["per_class"][0])

    slides: list[str] = []

    # =========================================================================
    # S27 · PEMBATAS BAB 3: CRISP-DM FASE 5 EVALUATION [2.0m]
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-red",
            kicker="BAGIAN 3 &middot; CRISP-DM FASE 5 (STEP 6 &amp; STEP 7)",
            title="Evaluation (Ujian Jujur)",
            description=f"Membuka Test Set ({sp['test']['total']} foto baru: {sp['test']['polos']} Polos + {sp['test']['ramai']} Ramai) tepat satu kali untuk mengukur kinerja per karakter, kondisi latar, &amp; ketidakpastian CI 95%.",
            chips=[
                ("1", "Buka Test Vault 1&times; (Sel 23)", "40 foto dari 2 lokasi asing &rarr; Softmax, argmax &amp; CSV prediksi"),
                ("2", "Confusion Matrix &amp; F1 (Sel 24)", "Lawan Baseline, bedah kesalahan per kelas, Macro vs Weighted"),
                ("3", "Polos vs Ramai, Analisis &amp; Solusi (Sel 25–27)", "Skenario S1, CI 95%, akar masalah &amp; rekomendasi perbaikan"),
            ],
            footer_label=footer,
            data_title="Bagian 3 — Fase 5: Model Evaluation",
            notes="Alokasi waktu: 2.0 menit. Pembatas masuk Bagian 3: CRISP-DM Fase 5 Evaluation dengan aturan evaluasi satu kali pakai pada Test Set.",
        )
    )

    # =========================================================================
    # S28 · STEP 6.1 ATURAN TEST SET SEKALI PAKAI (SEL 23) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.1: Aturan Test Set Sekali Pakai" data-notes="Alokasi waktu: 2.5 menit. Step 6.1 pada Sel 23: membuka kunci Test Vault tepat satu kali memakai flag TEST_SET_USED, menjelaskan analogi amplop soal ujian akhir, dan menyimpan 04_test_predictions.csv." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.1 ONE-SHOT TEST VAULT", 'Aturan <span class="hl-red">Test Set Sekali Pakai</span> (Ujian Akhir yang Jujur)', "SEL 23 · 1× INFERENSI")}</div>
      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-red" style="padding:17px; border:2px solid #EA4335; justify-content:space-between;">
          <div>
            <span class="pill red">&#128275; TEST VAULT DIBUKA 1&times;</span>
            <h3 style="font-family:var(--font-title); font-size:17.5px; color:#C5221F; margin:9px 0 7px;">{sp['test']['total']} Foto Baru dari {sp['test']['sessions']} Lokasi Asing</h3>
            <p style="font-size:12px; line-height:1.56;">
              Seperti <strong>amplop soal ujian akhir</strong> yang baru dibuka saat hari-H, <code>model_final.keras</code> belum pernah melihat satu pun foto atau lokasi di <code>test/</code>. Komposisinya <strong>seimbang sempurna</strong>: tepat <strong>8 foto/karakter</strong> (<code>4 Polos + 4 Ramai</code>).
            </p>
          </div>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
            <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:10px; text-align:center;">
              <div style="font-size:10px; font-weight:700; color:#1A73E8;">LATAR POLOS</div>
              <div style="font-family:var(--font-code); font-size:22px; font-weight:700; color:#1A73E8;">{sp['test']['polos']} foto</div>
            </div>
            <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:9px; padding:10px; text-align:center;">
              <div style="font-size:10px; font-weight:700; color:#C5221F;">LATAR RAMAI</div>
              <div style="font-family:var(--font-code); font-size:22px; font-weight:700; color:#C5221F;">{sp['test']['ramai']} foto</div>
            </div>
          </div>
        </div>
        <div class="card" style="padding:16px 18px; background:#202124; color:#E8EAED; justify-content:center; gap:12px;">
          <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#F6AEA9;">PENGAMAN ONE-SHOT DI SEL 23</div>
          <pre style="font-family:var(--font-code); font-size:10.3px; line-height:1.62; margin:0; color:#E8EAED;">assert not TEST_SET_USED, "Sudah dipakai!"
TEST_SET_USED = True

test_probs = model_final.predict(raw_test_ds)
y_test_pred = np.argmax(test_probs, axis=1)

# Gabung kondisi (polos/ramai) &amp; simpan CSV
df_preds.to_csv("04_test_predictions.csv")</pre>
          <div style="background:#303134; border-radius:8px; padding:10px 12px; font-size:11px; color:#81C995; line-height:1.5;">
            Hasil 1&times; prediksi langsung dibekukan di <code>04_test_predictions.csv</code> (label asli, tebakan, confidence, 5 skor Softmax, &amp; kondisi) untuk seluruh laporan P07 &amp; bedah Grad-CAM P08.
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S29 · STEP 6.2 DARI SOFTMAX KE LABEL PREDIKSI (CONTOH NYATA, SEL 23) [2.5m]
    # =========================================================================
    prob_bars = []
    for p_item, col in zip(sm["probs"], cls_colors):
        is_top = p_item["label"] == sm["pred_label"]
        bg_row = "#E6F4EA" if is_top else "#F8F9FA"
        bd_row = "#34A853" if is_top else "#E0E3E7"
        prob_bars.append(
            f'<div style="background:{bg_row}; border:1.2px solid {bd_row}; border-radius:9px; padding:7px 11px;">'
            f'<div style="display:flex; justify-content:space-between; font-size:11.3px; font-weight:700; margin-bottom:4px;">'
            f'<span>{p_item["label"]}{" &#9733; argmax" if is_top else ""}</span>'
            f'<span style="font-family:var(--font-code); color:{col};">{p_item["prob"]:.2f}%</span>'
            f'</div>'
            f'<div style="height:8px; background:#E8EAED; border-radius:999px; overflow:hidden;">'
            f'<div style="width:{max(2.0, min(100.0, p_item["prob"])):.1f}%; height:100%; background:{col}; border-radius:999px;"></div>'
            f'</div>'
            f'</div>'
        )
    slides.append(f"""
    <section class="slide" data-title="Step 6.2: Softmax ke Label Prediksi" data-notes="Alokasi waktu: 2.5 menit. Step 6.2 pada Sel 23: menelusuri satu foto nyata dari Test Set melewati layer Softmax menjadi 5 probabilitas berjumlah 100 persen lalu dipilih kelas tertinggi lewat argmax." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.2 ANATOMI 1 PREDIKSI", 'Dari <span class="hl-blue">Softmax</span> ke Label Prediksi (Contoh Foto Test Nyata)', "SEL 23 · ARGMAX")}</div>
      <div style="display:grid; grid-template-columns:0.82fr 36px 1.18fr; align-items:center; gap:10px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-blue" style="padding:14px; border:1.5px solid #4285F4; align-items:center; text-align:center; gap:9px;">
          <span class="pill blue">1 FOTO UJI ({sm['kondisi'].upper()})</span>
          <img src="assets/P07/softmax_example_photo.jpg" alt="Contoh Foto Test" style="width:186px; height:186px; object-fit:cover; border-radius:12px; border:2px solid #4285F4;"/>
          <div style="font-size:11.4px; line-height:1.45;">
            File: <code>{sm['filename']}</code><br/>
            Label Asli: <strong style="color:#1A73E8;">{sm['true_label']}</strong>
          </div>
        </div>
        <div style="text-align:center; font-size:22px; font-weight:800; color:#1A73E8;">&rarr;</div>
        <div class="card" style="padding:14px 16px; justify-content:space-between; gap:7px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <span class="pill green">OUTPUT SOFTMAX (TOTAL = 100%)</span>
            <span class="gate-pill gate-ok">Prediksi: {sm['pred_label']} ({sm['confidence']:.1f}%)</span>
          </div>
          <div style="display:flex; flex-direction:column; gap:7px;">
            {''.join(prob_bars)}
          </div>
          <div style="font-size:10.9px; color:#3C4043; line-height:1.48;">
            <strong><code>argmax</code></strong> memilih kelas berprobabilitas tertinggi. <strong>Ingat:</strong> <em>Confidence</em> tinggi berarti model <em>merasa yakin</em>, bukan jaminan 100% pasti benar!
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S30 · STEP 6.3 PERFORMA GLOBAL: MODEL FINAL vs BASELINE (SEL 24) [2.5m]
    # =========================================================================
    lift_acc = round(ov["accuracy"] - bl_te["test_accuracy"], 1)
    lift_f1 = round(ov["macro_f1"] - bl_te["test_macro_f1"], 1)
    slides.append(f"""
    <section class="slide" data-title="Step 6.3: Model Final vs Baseline" data-notes="Alokasi waktu: 2.5 menit. Step 6.3 pada Sel 24: membandingkan Accuracy dan Macro-F1 Model Final melawan Baseline Majority Class pada 40 foto Test Set." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.3 PEMBANDING WAJIB", 'Performa Test Set: <span class="hl-green">Model Final</span> vs <span class="hl-red">Baseline Majority</span>', "SEL 24 · 40 FOTO TEST")}</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-yellow" style="padding:18px; border:1.5px solid #FBBC04; justify-content:space-between;">
          <div>
            <span class="pill yellow">LANTAI MINIMUM (TEBAK {bl_te['class'].upper()})</span>
            <h3 style="font-family:var(--font-title); font-size:17px; color:#202124; margin:9px 0 6px;">Baseline Majority Class</h3>
            <p style="font-size:11.8px; color:#3C4043;">Menebak seluruh 40 foto uji sebagai kelas terbanyak di Train (<strong>{bl_te['class'].title()}</strong>) tanpa belajar fitur gambar sama sekali.</p>
          </div>
          <div style="display:flex; flex-direction:column; gap:11px;">
            <div>
              <div style="display:flex; justify-content:space-between; font-size:12px; font-weight:700; margin-bottom:4px;"><span>Test Accuracy</span><code>{bl_te['test_accuracy']:.1f}%</code></div>
              <div style="height:16px; background:#FFF; border-radius:999px; border:1px solid #FDE293; overflow:hidden;"><div style="width:{bl_te['test_accuracy']:.1f}%; height:100%; background:#FBBC04;"></div></div>
            </div>
            <div>
              <div style="display:flex; justify-content:space-between; font-size:12px; font-weight:700; margin-bottom:4px;"><span>Test Macro-F1</span><code>{bl_te['test_macro_f1']:.1f}%</code></div>
              <div style="height:16px; background:#FFF; border-radius:999px; border:1px solid #FDE293; overflow:hidden;"><div style="width:{bl_te['test_macro_f1']:.1f}%; height:100%; background:#EA4335;"></div></div>
            </div>
          </div>
        </div>
        <div class="card tint-green" style="padding:18px; border:2px solid #34A853; justify-content:space-between;">
          <div>
            <span class="pill green">&#9733; MODEL FINAL ({win_sel['winner_code']} &middot; {trn['selected_run'].upper()})</span>
            <h3 style="font-family:var(--font-title); font-size:17px; color:#137333; margin:9px 0 6px;">100% CNN Standar ({_fmt_int(win_sel['params'])} Params)</h3>
            <p style="font-size:11.8px; color:#202124;">Berhasil mengenali <strong>{cf['correct_count']}/{ov['total']}</strong> foto baru &mdash; melompat <strong>{lift_acc:+.1f} pp</strong> Acc &amp; <strong>{lift_f1:+.1f} pp</strong> Macro-F1 (<strong>4,6&times;</strong> Macro-F1 baseline!).</p>
          </div>
          <div style="display:flex; flex-direction:column; gap:11px;">
            <div>
              <div style="display:flex; justify-content:space-between; font-size:12px; font-weight:700; margin-bottom:4px;"><span>Test Accuracy</span><code style="color:#1A73E8;">{ov['accuracy']:.1f}%</code></div>
              <div style="height:16px; background:#FFF; border-radius:999px; border:1px solid #A8DAB5; overflow:hidden;"><div style="width:{ov['accuracy']:.1f}%; height:100%; background:#4285F4;"></div></div>
            </div>
            <div>
              <div style="display:flex; justify-content:space-between; font-size:12px; font-weight:700; margin-bottom:4px;"><span>Test Macro-F1</span><code style="color:#137333;">{ov['macro_f1']:.1f}%</code></div>
              <div style="height:16px; background:#FFF; border-radius:999px; border:1px solid #A8DAB5; overflow:hidden;"><div style="width:{ov['macro_f1']:.1f}%; height:100%; background:#34A853;"></div></div>
            </div>
          </div>
        </div>
      </div>
      <div class="callout" style="margin-top:10px; font-size:11.6px;">
        <strong>Kenapa Belum Cukup Berhenti di Sini?</strong> Accuracy <code>{ov['accuracy']:.1f}%</code> adalah rata-rata kasar—ia tidak memberi tahu <em>karakter mana yang dikenali dengan baik</em> dan <em>karakter mana yang gagal total</em>. Mari buka <strong>Confusion Matrix 5&times;5</strong>!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S31 · STEP 6.4 CONFUSION MATRIX 5×5 & TEMUAN KRITIS (SEL 24) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.4: Confusion Matrix 5×5 &amp; Temuan Kritis" data-notes="Alokasi waktu: 3.0 menit. Step 6.4 pada Sel 24: membedah Confusion Matrix 5x5 beserta dua temuan kritis nyata — pasangan paling tertukar (Sven ke Olaf, Christoph ke Anna) serta blind spot Elsa yang ditebak 0 kali." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.4 PETA KESALAHAN", '<span class="hl-blue">Confusion Matrix 5&times;5</span> &amp; Temuan Kritis Test Set', "SEL 24 · 40 FOTO")}</div>
      <div style="display:grid; grid-template-columns:1.02fr 0.98fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P07/confusion_matrix_5x5.png" alt="Confusion Matrix 5x5" style="width:100%; max-height:365px; object-fit:contain;"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:9px;">
          <div class="card tint-blue" style="flex:1; padding:12px 15px; border:1.5px solid #4285F4; justify-content:center; gap:4px;">
            <span class="pill blue">CARA MEMBACA CEPAT</span>
            <div style="font-size:11.3px; line-height:1.52;">
              &bull; <strong>Baris (Y):</strong> Label asli (tiap baris = <code>8</code> foto). <strong>Kolom (X):</strong> Tebakan CNN.<br/>
              &bull; <strong>Diagonal Utama:</strong> Tebakan <strong>BENAR</strong> (<code>{cf['correct_count']}/{ov['total']}</code> foto).
            </div>
          </div>
          <div class="card tint-yellow" style="flex:1; padding:12px 15px; border:1.5px solid #FBBC04; justify-content:center; gap:4px;">
            <span class="pill yellow">TEMUAN 1 · PASANGAN PALING TERTUKAR</span>
            <div style="font-size:11.3px; line-height:1.52;">
              &bull; {pair_lines}.<br/>
              &bull; Dominasi tebakan mengumpul ke {dom_pred_txt} (80% dari 40 foto!).
            </div>
          </div>
          <div class="card tint-red" style="flex:1; padding:12px 15px; border:1.8px solid #EA4335; justify-content:center; gap:4px;">
            <span class="pill red">TEMUAN 2 · BLIND SPOT UNTUK GRAD-CAM P08</span>
            <div style="font-size:11.3px; line-height:1.52;">
              &bull; {zero_pred_txt} Semua <strong>{cf['wrong_count']} foto salah</strong> tercatat di <code>04_test_predictions.csv</code> untuk dilihat peta fokusnya pada <strong>P08</strong>.
            </div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S32 · KONSEP KUNCI (BARU): PRECISION, RECALL & F1-SCORE [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konsep: Precision, Recall &amp; F1-Score" data-notes="Alokasi waktu: 2.5 menit. Menjelaskan arti TP, FP, FN, Precision (ketepatan tuduhan), Recall (daya tangkap), dan F1-Score (rata-rata harmonis) dengan analogi sederhana dan contoh angka nyata Christoph." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; KONSEP KUNCI EVALUASI", 'Memahami <span class="hl-blue">Precision</span>, <span class="hl-yellow" style="color:#B06000;">Recall</span> &amp; <span class="hl-green">F1-Score</span> Tanpa Bingung', "ANALOGI DETEKTIF")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:13px; flex:1; min-height:0; margin-top:11px;">
        <div class="card tint-blue" style="padding:16px; border:1.8px solid #4285F4; justify-content:space-between; gap:10px;">
          <div>
            <span class="pill blue">1. PRECISION (KETEPATAN)</span>
            <h3 style="font-family:var(--font-title); font-size:15px; color:#1A73E8; margin:9px 0 6px;">"Kalau Model Menuduh X, Seberapa Sering Benar?"</h3>
            <p style="font-size:11.6px; line-height:1.54; color:#202124;">Mengukur <strong>kualitas tuduhan</strong>. Jika model sering salah menuduh karakter lain (<code>FP</code> besar), Precision langsung jatuh!</p>
          </div>
          <div style="background:#FFF; border:1px dashed #4285F4; border-radius:10px; padding:10px 12px; font-size:11.1px; line-height:1.5;">
            <strong style="color:#1A73E8;">Contoh Nyata (Anna):</strong><br/>
            Model menebak <code>16</code> foto sebagai Anna, tapi yang benar Anna cuma <code>6</code> foto (<code>FP=10</code>) &rarr; <strong>Precision = 37.5%</strong>.
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:9px 11px; font-family:var(--font-code); font-size:11.2px; text-align:center; color:#1A73E8; font-weight:700;">
            Precision = TP / (TP + FP)
          </div>
        </div>
        <div class="card tint-yellow" style="padding:16px; border:1.8px solid #FBBC04; justify-content:space-between; gap:10px;">
          <div>
            <span class="pill yellow">2. RECALL (DAYA TANGKAP)</span>
            <h3 style="font-family:var(--font-title); font-size:15px; color:#B06000; margin:9px 0 6px;">"Dari Semua X Asli, Berapa yang Berhasil Ditemukan?"</h3>
            <p style="font-size:11.6px; line-height:1.54; color:#202124;">Mengukur <strong>kelengkapan temuan</strong>. Jika banyak foto asli terlewat (<code>FN</code> besar), Recall langsung jatuh!</p>
          </div>
          <div style="background:#FFF; border:1px dashed #FBBC04; border-radius:10px; padding:10px 12px; font-size:11.1px; line-height:1.5;">
            <strong style="color:#B06000;">Contoh Nyata (Anna):</strong><br/>
            Dari total <code>8</code> foto Anna asli di Test Set, model berhasil menangkap <code>6</code> foto (<code>FN=2</code>) &rarr; <strong>Recall = 75.0%</strong>.
          </div>
          <div style="background:#FFF; border:1px solid #FDE293; border-radius:9px; padding:9px 11px; font-family:var(--font-code); font-size:11.2px; text-align:center; color:#B06000; font-weight:700;">
            Recall = TP / (TP + FN)
          </div>
        </div>
        <div class="card tint-green" style="padding:16px; border:1.8px solid #34A853; justify-content:space-between; gap:10px;">
          <div>
            <span class="pill green">3. F1-SCORE (KESEIMBANGAN)</span>
            <h3 style="font-family:var(--font-title); font-size:15px; color:#137333; margin:9px 0 6px;">"Rata-Rata Harmonis yang Ketat!"</h3>
            <p style="font-size:11.6px; line-height:1.54; color:#202124;">F1 hanya bisa tinggi jika <strong>Precision DAN Recall sama-sama bagus</strong>. Bila salah satunya 0%, F1 otomatis <strong>0%</strong>!</p>
          </div>
          <div style="background:#FFF; border:1px dashed #34A853; border-radius:10px; padding:10px 12px; font-size:11.1px; line-height:1.5;">
            <strong style="color:#137333;">Kenapa Bukan Rata-Rata Biasa?</strong><br/>
            <code>{ex_cls['label']}</code>: P <code>{ex_cls['precision']:.0f}%</code> &amp; R <code>{ex_cls['recall']:.1f}%</code> &rarr; rata biasa <code>{(ex_cls['precision']+ex_cls['recall'])/2:.1f}%</code>, tapi <strong>F1 = {ex_cls['f1']:.1f}%</strong> (menghukum ketimpangan!).
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:9px 11px; font-family:var(--font-code); font-size:11.2px; text-align:center; color:#137333; font-weight:700;">
            F1 = 2&times;P&times;R / (P + R)
          </div>
        </div>
      </div>
      <div class="callout" style="margin-top:10px; font-size:11.6px;">
        <strong>Contoh Nyata di Test Set Kita ({ex_cls['label']}):</strong> <code>TP={ex_cls['tp']}</code>, <code>FP={ex_cls['fp']}</code>, <code>FN={ex_cls['fn']}</code> &rarr; <strong>Precision {ex_cls['precision']:.1f}%</strong> (tidak pernah salah tuduh!), tapi <strong>Recall {ex_cls['recall']:.1f}%</strong> (masih melewatkan {ex_cls['fn']} foto) &rarr; <strong>F1 = {ex_cls['f1']:.1f}%</strong>!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S33 · STEP 6.5 PRECISION, RECALL & F1 PER KELAS (INTERAKTIF, SEL 24) [3.5m]
    # =========================================================================
    cls_btns = "".join(
        f'<button type="button" id="cls-btn-{i}" class="btn-ui outline" style="padding:5px 11px; font-size:11px;" onclick="setP07Cls({i})">{r["label"]}</button>'
        for i, r in enumerate(ov["per_class"])
    )
    cls_bar_rows = []
    for i, (r, col) in enumerate(zip(ov["per_class"], cls_colors)):
        cls_bar_rows.append(
            f'<div id="cls-bar-row-{i}" onclick="setP07Cls({i})" style="flex:1; display:flex; flex-direction:column; justify-content:center; cursor:pointer; padding:8px 12px; border-radius:9px; border:1.2px solid #E0E3E7; background:#FFF; transition:all 0.15s;">'
            f'<div style="display:flex; justify-content:space-between; font-size:11.2px; font-weight:700; margin-bottom:4px;">'
            f'<span>{r["label"]} <span style="color:#5F6368; font-weight:400;">(P {r["precision"]:.0f}% · R {r["recall"]:.0f}%)</span></span>'
            f'<span style="font-family:var(--font-code); color:{col};">F1 {r["f1"]:.1f}%</span>'
            f'</div>'
            f'<div style="height:7px; background:#ECEFF1; border-radius:999px; overflow:hidden;">'
            f'<div style="width:{max(2.0, r["f1"]):.1f}%; height:100%; background:{col}; border-radius:999px;"></div>'
            f'</div>'
            f'</div>'
        )
    slides.append(f"""
    <section class="slide" id="sim-cls-slide" data-title="Step 6.5: Precision, Recall &amp; F1 per Kelas" data-notes="Alokasi waktu: 3.0 menit. Step 6.5 pada Sel 24: inspeksi interaktif Precision, Recall, F1-Score, TP/FP/FN/TN, serta arti praktis otomatis untuk kelima karakter memakai metode One-vs-Rest." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.5 METRIK PER KARAKTER (INTERAKTIF)", 'Bedah <span class="hl-blue">Precision, Recall &amp; F1</span> Tiap Karakter', "SEL 24 · KLIK KARAKTER")}</div>
      <div style="display:flex; align-items:center; justify-content:space-between; gap:8px; margin-top:7px; flex-wrap:wrap;">
        <div style="display:flex; gap:7px; flex-wrap:wrap;">{cls_btns}</div>
        <span style="font-size:10.4px; color:#5F6368;"><strong>One-vs-Rest:</strong> 1 karakter = <em>Positif</em>, 4 karakter lainnya = <em>Negatif</em>.</span>
      </div>
      <div style="display:grid; grid-template-columns:0.96fr 1.04fr; gap:14px; flex:1; min-height:0; margin-top:8px;">
        <div style="display:flex; flex-direction:column; gap:7px; justify-content:space-between;">
          {''.join(cls_bar_rows)}
        </div>
        <div class="card" style="padding:14px 16px; border:1.8px solid #4285F4; justify-content:space-between;">
          <div style="display:flex; align-items:center; gap:12px;">
            <img id="cls-det-img" src="assets/P07/thumb_{d['classes'][0]}.jpg" alt="Karakter" style="width:54px; height:54px; border-radius:10px; object-fit:cover; border:2px solid #4285F4;"/>
            <div>
              <div style="font-size:9.8px; font-weight:700; color:#1A73E8;">INSPEKSI ONE-VS-REST + ARTI PRAKTIS</div>
              <h3 id="cls-det-title" style="font-family:var(--font-title); font-size:15.5px; margin:2px 0 0; color:#202124;"></h3>
            </div>
          </div>
          <div id="cls-det-mat" style="display:grid; grid-template-columns:1fr 1fr; gap:8px;"></div>
          <div id="cls-det-formula" style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:9px; padding:9px 12px; font-size:11.3px; line-height:1.58;"></div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S34 · STEP 6.6 MACRO vs WEIGHTED AVERAGE (SEL 24) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.6: Macro vs Weighted Average" data-notes="Alokasi waktu: 2.5 menit. Step 6.6 pada Sel 24: menjelaskan perbedaan Macro Average dan Weighted Average serta alasan keduanya bernilai sama ketika jumlah foto Test tiap kelas seimbang 8 foto." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.6 AGREGASI 5 KELAS", '<span class="hl-blue">Macro</span> vs <span class="hl-green">Weighted</span> Average: Kapan Berbeda?', "SEL 24 · 04_per_class.csv")}</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px; flex:1; min-height:0; margin-top:12px;">
        <div class="card tint-blue" style="padding:18px; border:2px solid #4285F4; justify-content:space-between;">
          <div>
            <span class="pill blue">MACRO AVERAGE (BOBOT SETARA 1/5)</span>
            <h3 style="font-family:var(--font-title); font-size:16.5px; color:#1A73E8; margin:9px 0 6px;">Semua Karakter Sama Penting</h3>
            <p style="font-size:11.9px; line-height:1.56;">Rata-rata polos dari 5 skor karakter: <code>(F1_1 + F1_2 + F1_3 + F1_4 + F1_5) / 5</code>. Jika ada 1 karakter bernilai 0%, Macro-F1 langsung terjun!</p>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px;">
            <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:10px; text-align:center;"><div style="font-size:9.8px; color:#5F6368; font-weight:700;">PRECISION</div><div style="font-family:var(--font-code); font-size:18px; font-weight:700; color:#1A73E8;">{ov['macro_precision']:.1f}%</div></div>
            <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:10px; text-align:center;"><div style="font-size:9.8px; color:#5F6368; font-weight:700;">RECALL</div><div style="font-family:var(--font-code); font-size:18px; font-weight:700; color:#1A73E8;">{ov['macro_recall']:.1f}%</div></div>
            <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:9px; padding:10px; text-align:center;"><div style="font-size:9.8px; color:#5F6368; font-weight:700;">MACRO F1</div><div style="font-family:var(--font-code); font-size:18px; font-weight:700; color:#137333;">{ov['macro_f1']:.1f}%</div></div>
          </div>
        </div>
        <div class="card tint-green" style="padding:18px; border:2px solid #34A853; justify-content:space-between;">
          <div>
            <span class="pill green">WEIGHTED AVERAGE (BERBOBOT JUMLAH FOTO)</span>
            <h3 style="font-family:var(--font-title); font-size:16.5px; color:#137333; margin:9px 0 6px;">Dibobot Sesuai Proporsi <code>support</code></h3>
            <p style="font-size:11.9px; line-height:1.56;">Tiap kelas dikalikan porsi fotonya (<code>support / total</code>). Karena Test Set kita <strong>seimbang sempurna</strong> (<code>8/40 = 20%</code> tiap karakter), angkanya tepat sama!</p>
          </div>
          <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:8px;">
            <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:10px; text-align:center;"><div style="font-size:9.8px; color:#5F6368; font-weight:700;">PRECISION</div><div style="font-family:var(--font-code); font-size:18px; font-weight:700; color:#137333;">{ov['weighted_precision']:.1f}%</div></div>
            <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:10px; text-align:center;"><div style="font-size:9.8px; color:#5F6368; font-weight:700;">RECALL</div><div style="font-family:var(--font-code); font-size:18px; font-weight:700; color:#137333;">{ov['weighted_recall']:.1f}%</div></div>
            <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:9px; padding:10px; text-align:center;"><div style="font-size:9.8px; color:#5F6368; font-weight:700;">WEIGHTED F1</div><div style="font-family:var(--font-code); font-size:18px; font-weight:700; color:#137333;">{ov['weighted_f1']:.1f}%</div></div>
          </div>
        </div>
      </div>
      <div class="callout yellow" style="margin-top:10px; font-size:11.6px;">
        <strong>Aturan Praktis:</strong> Gunakan selalu <strong>Macro-F1</strong> sebagai metrik utama penelitian klasifikasi multi-kelas—terutama jika kelak jumlah foto antar-karakter tidak lagi sama persis!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S35 · STEP 6.7 PERFORMA KONDISI POLOS vs RAMAI (SKENARIO S1, SEL 25) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.7: Polos vs Ramai (Skenario S1)" data-notes="Alokasi waktu: 3.0 menit. Step 6.7 pada Sel 25: mengevaluasi terpisah 20 foto latar Polos melawan 20 foto latar Ramai, menjelaskan arti pp, serta makna praktis turunnya akurasi separuh di latar ramai." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.7 SKENARIO S1", 'Evaluasi Terpisah: <span class="hl-green">Polos</span> vs <span class="hl-red">Ramai</span> (Gap Performa)', "SEL 25 · 04_per_condition.csv")}</div>
      <div style="display:grid; grid-template-columns:1.12fr 0.88fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P07/polos_vs_ramai_bar.png" alt="Perbandingan Polos vs Ramai" style="width:100%; max-height:345px; object-fit:contain;"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px;">
          <div class="card tint-green" style="flex:1; padding:12px 15px; border:1.5px solid #34A853; justify-content:center; gap:4px;">
            <span class="pill green">LATAR POLOS ({pol['total']} FOTO)</span>
            <div style="font-family:var(--font-code); font-size:17px; font-weight:700; color:#137333;">Acc {pol['accuracy']:.1f}% &middot; F1 {pol['macro_f1']:.1f}%</div>
            <div style="font-size:11.1px; color:#202124;">Dinding bersih &amp; terang memudahkan filter <code>Conv2D</code> fokus ke siluet figurin (Anna &amp; Olaf 100% Recall!).</div>
          </div>
          <div class="card tint-red" style="flex:1; padding:12px 15px; border:1.5px solid #EA4335; justify-content:center; gap:4px;">
            <span class="pill red">LATAR RAMAI ({ram['total']} FOTO)</span>
            <div style="font-family:var(--font-code); font-size:17px; font-weight:700; color:#C5221F;">Acc {ram['accuracy']:.1f}% &middot; F1 {ram['macro_f1']:.1f}%</div>
            <div style="font-size:11.1px; color:#202124;">Akurasi <strong>jatuh separuh</strong> saat berpindah ke rak/kasir ramai &amp; redup (mengonfirmasi temuan EDA P06!).</div>
          </div>
          <div class="card tint-yellow" style="flex:1; padding:12px 15px; border:1.8px solid #FBBC04; justify-content:center; gap:4px;">
            <div style="font-size:10.4px; font-weight:700; color:#B06000;">GAP (POLOS &minus; RAMAI) &amp; SOLUSI NYATA</div>
            <div style="font-family:var(--font-code); font-size:15.5px; font-weight:700; color:#202124;">Acc {gap['accuracy_pp']:+.1f} pp &middot; F1 {gap['macro_f1_pp']:+.1f} pp</div>
            <div style="font-size:10.4px; color:#3C4043;"><strong>pp</strong> (poin persentase) = selisih langsung. Perbaikannya: <strong>tambah variasi foto latar ramai</strong>, bukan cuma tambah epoch!</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S36 · STEP 6.8 BOOTSTRAP CONFIDENCE INTERVAL 95% (SEL 25) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.8: Bootstrap CI 95%" data-notes="Alokasi waktu: 2.5 menit. Step 6.8 pada Sel 25: menampilkan Bootstrap Confidence Interval 95 persen dari 1000 resample dengan analogi kocok ulang kartu ujian serta cara membaca rentang ketidakpastian secara jujur." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.8 KETIDAKPASTIAN STATISTIK", '<span class="hl-blue">Bootstrap CI 95%</span>: Mengukur Goyahnya Skor Data Kecil', "SEL 25 · 1.000 RESAMPLE")}</div>
      <div style="display:grid; grid-template-columns:1.14fr 0.86fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P07/bootstrap_ci95.png" alt="Bootstrap CI 95%" style="width:100%; max-height:345px; object-fit:contain;"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:center;">
          <div class="card tint-blue" style="padding:12px 15px; border:1.5px solid #4285F4; gap:5px;">
            <span class="pill blue">ANGKA RESMI CI 95%</span>
            <div style="font-family:var(--font-code); font-size:11px; line-height:1.7; color:#202124;">
              Overall Acc : <strong>{ci['overall_accuracy']['point']:.1f}%</strong> [{ci['overall_accuracy']['ci_low']:.1f}%, {ci['overall_accuracy']['ci_high']:.1f}%]<br/>
              Overall F1  : <strong>{ci['overall_macro_f1']['point']:.1f}%</strong> [{ci['overall_macro_f1']['ci_low']:.1f}%, {ci['overall_macro_f1']['ci_high']:.1f}%]<br/>
              Gap P&minus;R     : <strong>{ci['gap_accuracy_pp']['point']:+.1f} pp</strong> [{ci['gap_accuracy_pp']['ci_low']:+.1f}, {ci['gap_accuracy_pp']['ci_high']:+.1f}]
            </div>
          </div>
          <div class="card tint-yellow" style="padding:12px 15px; border:1.5px solid #FBBC04; gap:5px;">
            <span class="pill yellow">ANALOGI &amp; CARA MEMBACA</span>
            <p style="font-size:11.2px; line-height:1.54;">
              Bayangkan <strong>40 kartu foto ujian</strong> dikocok &amp; ditarik ulang acak (dengan pengembalian) <code>1.000&times;</code>. Karena jumlah sampel kecil, 1 foto saja menggeser skor <code>2,5–5%</code>. Rentang Gap menyentuh sedikit di bawah 0 (<code>{ci['gap_accuracy_pp']['ci_low']:+.1f}</code>) &rarr; artinya arah tren jelas Polos &gt; Ramai, namun butuh lebih banyak foto uji agar makin pasti!
            </p>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S37 · STEP 6.9 CONFIDENCE PREDIKSI BENAR vs SALAH (SEL 26) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.9: Kalibrasi Confidence Benar vs Salah" data-notes="Alokasi waktu: 2.5 menit. Step 6.9 pada Sel 26: membandingkan distribusi keyakinan Softmax saat model menebak benar versus saat menebak salah dan menandai bahaya overconfident error untuk P08." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.9 KALIBRASI KEYAKINAN", 'Distribusi <span class="hl-green">Confidence</span> Prediksi Benar vs Salah', "SEL 26 · SOFTMAX MAX")}</div>
      <div style="display:grid; grid-template-columns:1.15fr 0.85fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:10px; justify-content:center; align-items:center;">
          <img src="assets/P07/confidence_hist.png" alt="Histogram Confidence Benar vs Salah" style="width:100%; max-height:345px; object-fit:contain;"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:center;">
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
            <div class="card tint-green" style="padding:13px; border:1.5px solid #34A853; text-align:center;">
              <div style="font-size:10px; font-weight:700; color:#137333;">RATA-RATA BENAR</div>
              <div style="font-family:var(--font-code); font-size:23px; font-weight:700; color:#137333;">{cf['correct_mean']:.1f}%</div>
              <div style="font-size:10.5px; color:#3C4043;">n = {cf['correct_count']} foto</div>
            </div>
            <div class="card tint-red" style="padding:13px; border:1.5px solid #EA4335; text-align:center;">
              <div style="font-size:10px; font-weight:700; color:#C5221F;">RATA-RATA SALAH</div>
              <div style="font-family:var(--font-code); font-size:23px; font-weight:700; color:#C5221F;">{cf['wrong_mean']:.1f}%</div>
              <div style="font-size:10.5px; color:#3C4043;">n = {cf['wrong_count']} foto</div>
            </div>
          </div>
          <div class="card tint-blue" style="display:block; padding:13px 15px; border:1px solid #C6DAFC; font-size:11.6px; line-height:1.55;">
            <strong style="color:#1A73E8;">Sinyal Kalibrasi Sehat:</strong> Prediksi benar rata-rata <strong>{cf['correct_mean'] - cf['wrong_mean']:+.1f} pp</strong> lebih yakin daripada prediksi salah!<br/>
            <span style="display:block; margin-top:6px;"><strong>Target P08:</strong> Kasus <strong>salah namun yakin &gt;50%</strong> (<em>Overconfident Error</em>) menjadi prioritas #1 bedah <strong>Grad-CAM</strong>!</span>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S38 · STEP 6.10 GALERI PREDIKSI BENAR & SALAH (SEL 26) [2.5m]
    # =========================================================================
    gal_cards = []
    for item in gal[:8]:
        ok = item["correct"]
        bd_col = "#34A853" if ok else "#EA4335"
        bg_tag = "#137333" if ok else "#C5221F"
        tag_txt = "&#10003; BENAR" if ok else "&#10005; SALAH"
        gal_cards.append(
            f'<div style="background:#FFF; border:1.8px solid {bd_col}; border-radius:10px; overflow:hidden; display:flex; flex-direction:column; min-height:0;">'
            f'<div style="position:relative; flex:1; min-height:0; overflow:hidden; background:#F1F3F4;">'
            f'<img src="{item["img"]}" alt="{item["filename"]}" style="width:100%; height:100%; object-fit:cover; display:block;"/>'
            f'<span style="position:absolute; top:5px; left:5px; background:{bg_tag}; color:#FFF; font-family:var(--font-code); font-size:8.8px; font-weight:700; padding:2px 6px; border-radius:5px;">{tag_txt}</span>'
            f'<span style="position:absolute; top:5px; right:5px; background:rgba(32,33,36,0.82); color:#FFF; font-family:var(--font-code); font-size:8.5px; padding:2px 5px; border-radius:5px;">{item["kondisi"].upper()}</span>'
            f'</div>'
            f'<div style="padding:6px 9px; font-size:10.3px; line-height:1.38; flex-shrink:0;">'
            f'<div>Asli: <strong>{item["true_label"]}</strong></div>'
            f'<div style="color:{bg_tag}; font-weight:700;">Pred: {item["pred_label"]} ({item["confidence"]:.0f}%)</div>'
            f'</div>'
            f'</div>'
        )
    slides.append(f"""
    <section class="slide" data-title="Step 6.10: Galeri Prediksi Test Set" data-notes="Alokasi waktu: 2.5 menit. Step 6.10 pada Sel 26: menampilkan 8 sampel nyata foto Test Set yang benar dan salah pada latar Polos maupun Ramai sebagai jembatan langsung ke P08." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.10 JEMBATAN KE P08", 'Galeri Nyata <span class="hl-green">Prediksi Benar</span> &amp; <span class="hl-red">Salah</span> (Test Set)', "SEL 26 · 8 SAMPEL TEST")}</div>
      <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:10px; flex:1; min-height:0; margin-top:10px;">
        {''.join(gal_cards)}
      </div>
      <div class="callout" style="margin-top:8px; font-size:11.6px;">
        <strong>Pertanyaan Terpenting Setelah Melihat Hasil Ini:</strong> <em>Kenapa</em> model kita baru mencapai <code>{ov['accuracy']:.1f}%</code>, jatuh di latar Ramai, dan melewatkan Elsa/Sven &mdash; serta <em>apa</em> langkah konkret untuk memperbaikinya? Mari kita bedah di 2 slide berikut!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S39 · STEP 6.11 (BARU) ANALISIS HASIL MODEL: KENAPA SEPERTI INI? (SEL 27) [3.0m]
    # =========================================================================
    tr_pol_pct = round(100.0 * sp["train"]["polos"] / max(1, sp["train"]["total"]), 1)
    tr_ram_pct = round(100.0 * sp["train"]["ramai"] / max(1, sp["train"]["total"]), 1)
    va_pol_pct = round(100.0 * sp["val"]["polos"] / max(1, sp["val"]["total"]), 1)
    val_to_test_drop = round(ov["accuracy"] - sel_run["val_acc"], 1)
    blind_lbls = [r["label"] for r in ov["per_class"] if r["f1"] == 0.0]
    blind_txt = " &amp; ".join(blind_lbls) if blind_lbls else "tidak ada"

    slides.append(f"""
    <section class="slide" data-title="Step 6.11: Analisis Hasil Model (Kenapa Seperti Ini?)" data-notes="Alokasi waktu: 3.0 menit. Step 6.11 pada Sel 27: membedah 4 akar masalah nyata di balik hasil Test Set — data latih kecil dari nol, ketimpangan Train Polos vs Ramai (75.8 vs 24.2 persen), efek GAP dan blind spot, serta selisih komposisi Val vs Test." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.11 ANALISIS AKAR MASALAH", 'Analisis Hasil Model: <span class="hl-red">Kenapa Hasilnya Seperti Ini?</span>', "SEL 27 · 4 AKAR MASALAH")}</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-blue" style="padding:14px 16px; border:1.6px solid #4285F4; justify-content:space-between; gap:6px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill blue">1. DATA LATIH KECIL &amp; 100% DARI NOL</span><code>~48 foto/kelas</code></div>
            <h3 style="font-family:var(--font-title); font-size:14.2px; color:#1A73E8; margin:7px 0 4px;">CNN Baru Menangkap Warna &amp; Siluet Kasar</h3>
            <p style="font-size:11.3px; line-height:1.5; color:#202124;">Melatih filter <code>Conv2D</code> dari bobot acak hanya dengan <code>{sp['train']['total']}</code> foto (<code>{sp['train']['sessions']}</code> lokasi) belum cukup untuk menghafal detail wajah/kostum halus di <code>{sp['test']['sessions']}</code> lokasi Test yang 100% asing (<em>Group Split jujur</em>).</p>
          </div>
          <div style="font-size:10.6px; color:#1A73E8; font-weight:700;">Bukti: Acc {ov['accuracy']:.1f}% sudah 4,6&times; Macro-F1 Baseline, namun belum matang.</div>
        </div>
        <div class="card tint-red" style="padding:14px 16px; border:1.6px solid #EA4335; justify-content:space-between; gap:6px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill red">2. TIMPANG POLOS vs RAMAI DI TRAIN</span><code>{tr_pol_pct}% vs {tr_ram_pct}%</code></div>
            <h3 style="font-family:var(--font-title); font-size:14.2px; color:#C5221F; margin:7px 0 4px;">Kurang Terlatih Menghadapi Latar Ramai</h3>
            <p style="font-size:11.3px; line-height:1.5; color:#202124;">Train memiliki <code>{sp['train']['polos']}</code> foto Polos tetapi hanya <code>{sp['train']['ramai']}</code> foto Ramai. Padahal sesuai EDA P06, latar Ramai lebih gelap &amp; memiliki <code>2,14&times;</code> garis tepi pengganggu (rak/kasir).</p>
          </div>
          <div style="font-size:10.6px; color:#C5221F; font-weight:700;">Dampak: Akurasi jatuh separuh (Polos {pol['accuracy']:.0f}% &rarr; Ramai {ram['accuracy']:.0f}%, Gap {gap['accuracy_pp']:+.1f} pp).</div>
        </div>
        <div class="card tint-yellow" style="padding:14px 16px; border:1.6px solid #FBBC04; justify-content:space-between; gap:6px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill yellow">3. EFEK GAP &amp; BLIND SPOT KELAS</span><code>F1 = 0%: {blind_txt}</code></div>
            <h3 style="font-family:var(--font-title); font-size:14.2px; color:#B06000; margin:7px 0 4px;">Sinyal Figurin Kecil Tertelan Piksel Latar</h3>
            <p style="font-size:11.3px; line-height:1.5; color:#202124;">Lapisan <code>GAP</code> merata-ratakan seluruh peta <code>8&times;8</code> termasuk latar luas. Akibatnya figurin kecil/berwarna pucat terseret ke tebakan dominan {dom_pred_txt} (<code>{pair_lines}</code>).</p>
          </div>
          <div style="font-size:10.6px; color:#B06000; font-weight:700;">Hipotesis ini akan kita buktikan langsung lewat peta panas Grad-CAM di P08!</div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; border:1.6px solid #34A853; justify-content:space-between; gap:6px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill green">4. SELISIH VAL vs TEST &amp; CI LEBAR</span><code>{sel_run['val_acc']:.1f}% &rarr; {ov['accuracy']:.1f}%</code></div>
            <h3 style="font-family:var(--font-title); font-size:14.2px; color:#137333; margin:7px 0 4px;">Komposisi Test Lebih Sulit &amp; Sampel Kecil</h3>
            <p style="font-size:11.3px; line-height:1.5; color:#202124;">Validation berisi <code>{va_pol_pct}%</code> foto Polos (lebih mudah), sedangkan Test dirancang <strong>50% Polos / 50% Ramai</strong> ({val_to_test_drop:+.1f} pp). Pada <code>n={ov['total']}</code> foto, 1 foto saja menggeser skor <code>2,5%</code>.</p>
          </div>
          <div style="font-size:10.6px; color:#137333; font-weight:700;">Makna: Skor turun bukan bug—melainkan cerminan uji lapangan yang lebih ketat!</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S40 · STEP 6.12 (BARU) REKOMENDASI PERBAIKAN MODEL (PRIORITAS 1–4) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 6.12: Rekomendasi Perbaikan Model (100% CNN)" data-notes="Alokasi waktu: 3.0 menit. Step 6.12 pada Sel 27: memetakan 4 prioritas rekomendasi konkret berbasis bukti untuk meningkatkan performa model CNN secara ilmiah (Data-Centric, Framing Input, Tuning 100% CNN, dan Audit Grad-CAM P08)." style="justify-content:space-between;">
      <div>{_head("FASE 5 &middot; STEP 6.12 RENCANA PERBAIKAN (100% CNN)", 'Rekomendasi <span class="hl-green">Improve Model</span> Berdasarkan Bukti Evaluasi', "SEL 27 · PRIORITAS P1 → P4")}</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-green" style="padding:14px 16px; border:2px solid #34A853; justify-content:space-between; gap:6px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill green">PRIORITAS #1 · DATA-CENTRIC</span><span class="gate-pill gate-ok">DAMPAK TERTINGGI</span></div>
            <h3 style="font-family:var(--font-title); font-size:14.5px; color:#137333; margin:7px 0 4px;">Seimbangkan Foto Latar Ramai &amp; Kelas Blind Spot</h3>
            <ul style="font-size:11.2px; line-height:1.5; padding-left:16px; color:#202124;">
              <li>Tambah foto latar <strong>Ramai</strong> di banyak lokasi baru hingga Train mendekati <strong>50:50</strong> (saat ini hanya <code>{tr_ram_pct}%</code> Ramai).</li>
              <li>Perbanyak variasi sudut &amp; cahaya untuk <strong>{blind_txt}</strong> (target minimal <code>100–150</code> foto/karakter) &amp; perluas lokasi Val/Test.</li>
            </ul>
          </div>
          <div style="font-size:10.5px; color:#137333; font-weight:700;">Target langsung: menyempitkan Gap Polos–Ramai ({gap['accuracy_pp']:+.1f} pp) &amp; rentang CI 95%.</div>
        </div>
        <div class="card tint-blue" style="padding:14px 16px; border:1.8px solid #4285F4; justify-content:space-between; gap:6px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill blue">PRIORITAS #2 · INPUT &amp; FRAMING</span><span class="pill blue" style="font-size:9.5px; padding:2px 8px;">DAMPAK TINGGI</span></div>
            <h3 style="font-family:var(--font-title); font-size:14.5px; color:#1A73E8; margin:7px 0 4px;">Perdekat Framing Figurin di Kanvas <code>512&times;512</code></h3>
            <ul style="font-size:11.2px; line-height:1.5; padding-left:16px; color:#202124;">
              <li>Ambil foto lebih <em>close-up</em> atau lakukan <strong>crop longgar</strong> di sekitar figurin sebelum <em>Letterbox</em>.</li>
              <li>Semakin besar porsi figurin dibanding rak/dinding, semakin kuat sinyal warna &amp; bentuk di peta fitur <code>GAP</code>.</li>
            </ul>
          </div>
          <div style="font-size:10.5px; color:#1A73E8; font-weight:700;">Target langsung: mengurangi salah tebak akibat distraksi piksel latar!</div>
        </div>
        <div class="card tint-yellow" style="padding:14px 16px; border:1.8px solid #FBBC04; justify-content:space-between; gap:6px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill yellow">PRIORITAS #3 · TUNING 100% CNN</span><span class="pill yellow" style="font-size:9.5px; padding:2px 8px;">EKSPERIMEN BARU</span></div>
            <h3 style="font-family:var(--font-title); font-size:14.5px; color:#B06000; margin:7px 0 4px;">Augmentasi Dosis Tipis, <code>GroupNorm</code> &amp; <code>GAP+GMP</code></h3>
            <ul style="font-size:11.2px; line-height:1.5; padding-left:16px; color:#202124;">
              <li>Uji augmentasi <strong>bertahap tipis</strong> (hanya Flip + Rotasi <code>3%</code> + Zoom <code>5%</code>) agar CNN 98K tidak underfit seperti Run B.</li>
              <li>Uji <code>GAP+GMP</code> <strong>tanpa <code>BatchNorm</code></strong> (atau pakai <code>GroupNorm</code> yang bebas <em>batch shift</em>) + <code>Label Smoothing (0.05)</code>.</li>
            </ul>
          </div>
          <div style="font-size:10.5px; color:#B06000; font-weight:700;">Aturan tetap sama: setiap eksperimen wajib diadu adil di Validation Set!</div>
        </div>
        <div class="card tint-red" style="padding:14px 16px; border:1.8px solid #EA4335; justify-content:space-between; gap:6px;">
          <div>
            <div style="display:flex; justify-content:space-between; align-items:center;"><span class="pill red">PRIORITAS #4 · AUDIT VISUAL P08</span><span class="pill red" style="font-size:9.5px; padding:2px 8px;">LANGKAH BERIKUTNYA</span></div>
            <h3 style="font-family:var(--font-title); font-size:14.5px; color:#C5221F; margin:7px 0 4px;">Bedah Error Pakai Grad-CAM Sebelum Ubah Data</h3>
            <ul style="font-size:11.2px; line-height:1.5; padding-left:16px; color:#202124;">
              <li>Di <strong>P08</strong>, proyeksikan peta panas <strong>Grad-CAM</strong> dari layer <code>{last_conv}</code> pada foto <em>overconfident error</em> &amp; kelas <code>{blind_txt}</code>.</li>
              <li>Jika peta panas menyala di rak/tembok (bukan figurin), prioritas #1 &amp; #2 terbukti 100% tepat sasaran!</li>
            </ul>
          </div>
          <div style="font-size:10.5px; color:#C5221F; font-weight:700;">Tersimpan otomatis di <code>04_analysis_and_recommendations.json</code> (Sel 27)!</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S39 · CEK PEMAHAMAN #3 — MODEL EVALUATION (Q&A REVEAL) [2.5m]
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa-p07-3",
            qa_num=3,
            kicker="CEK PEMAHAMAN #3 &middot; FASE 5 MODEL EVALUATION",
            title_html='Kenapa <span class="hl-red">Accuracy Tunggal</span> Saja Berbahaya?',
            question_html=(
                f'Pada Test Set kita, Model Final mencetak Accuracy <strong>{ov["accuracy"]:.1f}%</strong> (jauh di atas Baseline 20.0%). '
                f'Jika laporan penelitian <strong>hanya</strong> menampilkan angka <code>{ov["accuracy"]:.1f}%</code> tanpa Confusion Matrix &amp; Polos vs Ramai, '
                f'fakta kritis apa yang tersembunyi?'
            ),
            choices=[
                "<strong>A.</strong> Tidak ada masalah—selama Accuracy di atas Baseline, semua 5 karakter pasti sudah dikenali merata.",
                "<strong>B.</strong> Tersembunyi blind spot Elsa &amp; Sven (F1 = 0%), jatuhnya akurasi di latar Ramai (25%), serta lebarnya ketidakpastian CI 95%.",
                "<strong>C.</strong> Kita seharusnya melatih ulang model memakai Test Set agar F1 Elsa ikut naik.",
            ],
            answer_html=(
                "<strong>Jawaban B benar!</strong> Evaluasi profesional selalu membedah 4 lapisan: <strong>1)</strong> skor global vs baseline, "
                "<strong>2)</strong> Confusion Matrix &amp; F1 tiap kelas (membongkar blind spot Elsa &amp; Sven), <strong>3)</strong> sub-grup Polos vs Ramai, "
                "dan <strong>4)</strong> Bootstrap CI 95%. Dan <em>jangan pernah</em> melatih ulang memakai Test Set (Opsi C = <em>data leakage</em>!)."
            ),
            vis_q_html=(
                '<span class="pill red">ANGKA RINGKASAN vs REALITA</span>'
                '<div style="background:#FFF; border:1.5px solid #DADCE0; border-radius:11px; padding:13px; margin-top:10px; text-align:left; font-size:11.8px; line-height:1.6;">'
                f'Accuracy Global: <strong style="color:#1A73E8;">{ov["accuracy"]:.1f}%</strong><br/>'
                f'Polos vs Ramai: <strong style="color:#137333;">{pol["accuracy"]:.0f}%</strong> vs <strong style="color:#C5221F;">{ram["accuracy"]:.0f}%</strong><br/>'
                'F1 Elsa &amp; Sven: <strong style="color:#C5221F;">0.0%</strong>'
                '</div>'
            ),
            vis_a_html=(
                '<span class="pill green">&#10003; 4 LAPISAN EVALUASI JUJUR</span>'
                '<div style="background:#E6F4EA; border:1.5px solid #34A853; border-radius:11px; padding:13px; margin-top:10px; text-align:left; font-size:11.6px; line-height:1.55;">'
                '<strong>1.</strong> Global + Baseline pembanding<br/>'
                '<strong>2.</strong> Confusion Matrix &amp; Per-Class F1<br/>'
                '<strong>3.</strong> Analisis sub-kondisi (Polos vs Ramai)<br/>'
                '<strong>4.</strong> Bootstrap CI 95% (margin ketidakpastian)'
                '</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Cek Pemahaman #3: menegaskan bahwa laporan evaluasi harus menyeluruh (4 lapisan) dan Test Set tidak boleh dipakai melatih ulang.",
            bar_color="red",
            correct_choice="B",
            data_title="Cek Pemahaman #3: Model Evaluation",
        )
    )

    # =========================================================================
    # S40 · STEP 7.1 ISI PAKET FrozenVision_model_results.zip (SEL 29 & 30) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 7.1: Isi FrozenVision_model_results.zip" data-notes="Alokasi waktu: 2.5 menit. Step 7.1 pada Sel 29 dan 30: memetakan seluruh struktur file di dalam paket arsip FrozenVision_model_results.zip yang menjadi input resmi untuk tahap Deployment FrozenVision." style="justify-content:space-between;">
      <div>{_head("BAGIAN 4 &middot; STEP 7.1 ARTEFAK OUTPUT", f'Isi Paket <span class="hl-blue"><code>FrozenVision_model_results.zip</code></span> ({zip_mb:.2f} MB)', "SEL 29 &amp; 30")}</div>
      <div style="display:grid; grid-template-columns:1.08fr 0.92fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:15px 18px; background:#202124; color:#E8EAED; justify-content:center;">
          <div style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#81C995; margin-bottom:7px;">POHON FOLDER HASIL MODELING FROZENVISION</div>
          <pre style="font-family:var(--font-code); font-size:9.8px; line-height:1.58; margin:0; color:#E8EAED;">FrozenVision-model-results/
├── models/
│   └── model_final.keras                # Model bersih ({trn['final_model_size_mb']} MB)
├── 01_baseline_majority.json            # Lantai &amp; class_weight Train
├── 02_model_selection.csv               # Tabel seleksi 5 kandidat
├── 03_training_history_runA.csv         # Log epoch tanpa aug
├── 03_training_history_runB.csv         # Log epoch aug EDA P06
├── 04_eval_report.json                  # Metrik lengkap + CI 95%
├── 04_per_class.csv                     # P / R / F1 / support
├── 04_per_condition.csv                 # Polos vs Ramai + gap
├── 04_test_predictions.csv              # 40 prediksi -> input P08
├── 04_analysis_and_recommendations.json # Akar masalah &amp; P1-P4
├── figures/*.png                        # 6 grafik resolusi tinggi
└── model_card.json                      # Arsitektur &amp; last_conv='{last_conv}'</pre>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:center;">
          <div class="card tint-blue" style="flex:1; padding:13px 15px; border:1.5px solid #4285F4; justify-content:center; gap:5px;">
            <strong style="color:#1A73E8; font-size:13px;">Siap Bab Metode &amp; Hasil</strong>
            <div style="font-size:11.5px; line-height:1.5;">Seluruh tabel seleksi, riwayat epoch, metrik per kelas, &amp; 6 grafik <code>figures/*.png</code> sudah terpisah rapi dan siap dikutip.</div>
          </div>
          <div class="card tint-green" style="flex:1; padding:13px 15px; border:1.5px solid #34A853; justify-content:center; gap:5px;">
            <strong style="color:#137333; font-size:13px;">Siap Handoff Plug-and-Play ke P08</strong>
            <div style="font-size:11.5px; line-height:1.5;"><code>model_final.keras</code> + <code>model_card.json</code> (berisi <code>last_conv_layer='{last_conv}'</code>) + <code>04_test_predictions.csv</code> langsung siap Grad-CAM &amp; Deployment!</div>
          </div>
          <div class="card tint-yellow" style="flex:1; padding:13px 15px; border:1.5px solid #FBBC04; justify-content:center; gap:5px;">
            <strong style="color:#B06000; font-size:13px;">Model Card Jujur</strong>
            <div style="font-size:11.5px; line-height:1.5;"><code>model_card.json</code> mencatat arsitektur, hyperparameter, seed, dan 3 keterbatasan penelitian secara eksplisit.</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S41 · STEP 7.2 JALANKAN half-code-project-2.ipynb (RUN ALL, SEL 01–29) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 7.2: Jalankan Notebook (Run All)" data-notes="Alokasi waktu: 2.5 menit. Step 7.2: panduan menjalankan seluruh 30 sel half-code-project-2.ipynb di Google Colab T4 GPU (termasuk auto-download zip & opsi Google Drive) beserta cuplikan kode untuk P08." style="justify-content:space-between;">
      <div>{_head("BAGIAN 4 &middot; STEP 7.2 EKSEKUSI COLAB", 'Jalankan <span class="hl-blue"><code>half-code-project-2.ipynb</code></span> (<em>Run All</em>)', "SEL 01–30")}</div>
      <div style="display:grid; grid-template-columns:1.05fr 0.95fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:14px; justify-content:flex-start; gap:7px;">
          <div class="card-top-bar bar-blue"></div>
          <span class="pill blue" style="margin-top:4px;">URUTAN EKSEKUSI (30 SEL · ~2–3 MENIT DI COLAB GPU)</span>
          <div style="display:flex; flex-direction:column; gap:6px; font-size:11.4px; flex:1;">
            <div style="flex:1; display:flex; align-items:center; padding:6px 11px; background:#F8F9FA; border-radius:8px; border-left:4px solid #5F6368;"><div><strong>Sel 03–06 · Step 0–1:</strong> Upload <code>FrozenVision_dataset.zip</code> (atau Drive), cache <code>uint8</code>, kunci Test.</div></div>
            <div style="flex:1; display:flex; align-items:center; padding:6px 11px; background:#FEF7E0; border-radius:8px; border-left:4px solid #FBBC04;"><div><strong>Sel 08–09 · Step 2:</strong> Fungsi metrik NumPy, Baseline Majority &amp; <code>class_weight</code>.</div></div>
            <div style="flex:1; display:flex; align-items:center; padding:6px 11px; background:#FCE8E6; border-radius:8px; border-left:4px solid #EA4335;"><div><strong>Sel 11–14 · Step 3:</strong> Bangun &amp; latih 5 kandidat CNN (Val only) &rarr; pemenang.</div></div>
            <div style="flex:1; display:flex; align-items:center; padding:6px 11px; background:#E6F4EA; border-radius:8px; border-left:4px solid #34A853;"><div><strong>Sel 16–21 · Step 4–5:</strong> Run A vs Run B + Callbacks &rarr; reload bersih <code>.keras</code>.</div></div>
            <div style="flex:1; display:flex; align-items:center; padding:6px 11px; background:#E8F0FE; border-radius:8px; border-left:4px solid #4285F4;"><div><strong>Sel 23–30 · Step 6–7:</strong> Buka Test 1&times;, CI 95%, analisis/rekomendasi &amp; auto-download zip!</div></div>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:space-between;">
          <div class="card" style="padding:18px 20px; background:#202124; color:#E8EAED; flex:1; justify-content:center; gap:10px;">
            <div style="font-family:var(--font-title); font-size:12px; font-weight:700; color:#81C995;">PAKAI LANGSUNG DI P08 (GRAD-CAM &amp; DEPLOYMENT)</div>
            <pre style="font-family:var(--font-code); font-size:10.5px; line-height:1.66; margin:0; color:#E8EAED;">import json, numpy as np, tensorflow as tf
from PIL import Image

card = json.loads(open("model_card.json").read())
CLASS_NAMES = card["classes"]
TARGET_CONV = card["last_conv_layer"]  # "{last_conv}"

model = tf.keras.models.load_model(
    "models/model_final.keras", compile=False
)
img = Image.open("foto_baru_512.jpg").convert("RGB")
x = np.expand_dims(np.array(img, dtype="float32"), 0)

# Rescaling(1/255) sudah tersimpan di dalam model!
probs = model.predict(x, verbose=0)[0]
print("Prediksi:", CLASS_NAMES[int(np.argmax(probs))])</pre>
          </div>
          <div class="card tint-yellow" style="display:block; padding:10px 13px; border:1px solid #FDE293; font-size:11px;">
            <strong>Tips Google Colab:</strong> Aktifkan <em>T4 GPU</em> agar 5 kandidat + Run A/B selesai ~2–3 menit. Selisih tipis desimal antara CPU lokal &amp; GPU adalah normal.
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S42 · STEP 7.3 CHECKLIST AKHIR: 6 SYARAT MODEL SIAP DILAPORKAN (SEL 29) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 7.3: Checklist 6 Syarat Kelulusan" data-notes="Alokasi waktu: 2.5 menit. Step 7.3 pada Sel 30: pemeriksaan otomatis 6 syarat kualitas modeling dan evaluasi sebelum hasil dilaporkan atau dilanjutkan ke P08." style="justify-content:space-between;">
      <div>{_head("BAGIAN 4 &middot; STEP 7.3 PENGECEKAN OTOMATIS (SEL 30)", 'Checklist Akhir: <span class="hl-green">6 Syarat Model Siap Dilaporkan</span>', "SEL 30 · VERIFIKASI AKHIR")}</div>
      <div class="callout" style="margin-top:8px; font-size:11.6px; padding:8px 13px;">
        <strong>Tujuan Slide Ini:</strong> Saat <code>Sel 30</code> dijalankan, notebook memverifikasi 6 gerbang ilmiah di bawah ini lalu mengunduh otomatis <code>FrozenVision_model_results.zip</code> di Google Colab!
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:11px; flex:1; min-height:0; margin-top:8px;">
        <div class="card tint-blue" style="padding:12px 15px; border:1.5px solid #4285F4; justify-content:center; gap:4px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#1A73E8; font-size:13px;">1. Dataset P06 utuh &amp; bebas bocor?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.4px; color:#202124;">Cocok <code>ready_to_train.json</code> ({d['total_images']} foto: 240/63/40), <code>0</code> overlap lokasi &amp; hash.</div>
        </div>
        <div class="card tint-red" style="padding:12px 15px; border:1.5px solid #EA4335; justify-content:center; gap:4px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#C5221F; font-size:13px;">2. Seleksi adil di Validation &amp; &gt; Baseline?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.4px; color:#202124;">5 kandidat CNN dibandingkan adil &rarr; <strong>{win_sel['winner_code']}</strong> (Val F1 <strong>{win_sel['val_macro_f1']:.1f}%</strong>).</div>
        </div>
        <div class="card tint-green" style="padding:12px 15px; border:1.5px solid #34A853; justify-content:center; gap:4px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#137333; font-size:13px;">3. Training ber-Callbacks &amp; riwayat tercatat?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.4px; color:#202124;">Run A vs Run B (+<code>class_weight</code> &amp; Aug EDA) &rarr; <strong>{trn['selected_run']}</strong> (Ep* {sel_run['best_epoch']}).</div>
        </div>
        <div class="card tint-green" style="padding:12px 15px; border:1.5px solid #34A853; justify-content:center; gap:4px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#137333; font-size:13px;">4. File <code>model_final.keras</code> lolos reload?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.4px; color:#202124;">Dimuat ulang bersih ({trn['final_model_size_mb']} MB, <code>last_conv='{last_conv}'</code>), selisih <code>0.00%</code>.</div>
        </div>
        <div class="card tint-yellow" style="padding:12px 15px; border:1.5px solid #FBBC04; justify-content:center; gap:4px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#B06000; font-size:13px;">5. Test Set dibuka tepat 1&times; + CI 95%?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.4px; color:#202124;">Acc <strong>{ov['accuracy']:.1f}%</strong> &middot; Macro-F1 <strong>{ov['macro_f1']:.1f}%</strong> &middot; Polos vs Ramai (Gap <strong>{gap['accuracy_pp']:+.1f} pp</strong>).</div>
        </div>
        <div class="card tint-blue" style="padding:12px 15px; border:1.5px solid #4285F4; justify-content:center; gap:4px;">
          <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#1A73E8; font-size:13px;">6. Paket <code>FrozenVision_model_results.zip</code> lengkap?</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
          <div style="font-size:11.4px; color:#202124;">Berisi <code>.keras</code>, semua CSV/JSON, <code>model_card.json</code>, &amp; 6 grafik siap P08.</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S43 · KAMUS ISTILAH KUNCI P07 (INTERAKTIF · FILTER & LOMPAT SLIDE) [2.5m]
    # =========================================================================
    slides.append(
        make_glossary_slide(
            kicker="BAGIAN 4 &middot; REFERENSI CEPAT PEMULA",
            title_html='Kamus Istilah Kunci <span class="hl-blue">P07 Half-Project 2</span>',
            groups=[
                {
                    "ch": "selection",
                    "label": "Selection",
                    "heading": "Bagian 1 · Model Selection (Fase 4A)",
                    "color": "b1",
                    "col": "left",
                    "items": [
                        ("GAP / GMP", "Meringkas tiap peta fitur 8×8 jadi 1 angka rata-rata (GAP) atau nilai puncak (GMP); jauh lebih hemat bobot dibanding Flatten.", 9, "gap gmp flatten head pooling"),
                        ("BatchNormalization", "Penstabil rata-rata aktivasi tiap batch; cepat saat training tapi berisiko domain shift pada batch kecil &amp; lokasi berbeda.", 9, "batchnorm bn domain shift"),
                        ("Hyperparameter", "Setelan rancangan yang kita pilih sebelum training (jumlah blok, head, learning rate, dropout, L2).", 10, "hyperparameter parameter lr"),
                        ("class_weight", "Bobot penalti di Loss agar kelas berfoto lebih sedikit di Train mendapat perhatian setara saat belajar.", 11, "class_weight imbalance bobot"),
                    ],
                },
                {
                    "ch": "training",
                    "label": "Training",
                    "heading": "Bagian 2 · Model Training (Fase 4B)",
                    "color": "b2",
                    "col": "left",
                    "items": [
                        ("Epoch &amp; Batch", "1 Batch = 16 foto sekali proses; 1 Epoch = 1 putaran penuh melewati seluruh 240 foto Train (15 batch).", 19, "epoch batch forward backprop"),
                        ("Data Augmentation", "Variasi sintetis (cahaya, flip, geser, zoom) khusus pada Train agar model lebih tahan perubahan kondisi.", 21, "augmentation train-only brightness"),
                        ("EarlyStopping", "Callback penghenti otomatis ketika val_loss tidak membaik selama patience epoch, lalu memulihkan bobot terbaik.", 22, "earlystopping callback overfit"),
                        ("ReduceLROnPlateau", "Callback pengecil Learning Rate (&times;0.5) otomatis saat val_loss melandai agar langkah pembaruan makin halus.", 22, "reducelronplateau lr callback"),
                    ],
                },
                {
                    "ch": "evaluation",
                    "label": "Evaluation",
                    "heading": "Bagian 3 · Model Evaluation (Fase 5)",
                    "color": "b3",
                    "col": "right",
                    "items": [
                        ("One-Shot Test Set", "Aturan membuka folder Test Set tepat satu kali di akhir agar skor evaluasi tetap jujur dan bebas data leakage.", 28, "test set vault one-shot leakage"),
                        ("Softmax &amp; argmax", "Softmax mengubah skor akhir menjadi 5 probabilitas berjumlah 100%; argmax mengambil kelas tertinggi.", 29, "softmax argmax confidence"),
                        ("Confusion Matrix", "Tabel 5×5 yang memetakan label asli (baris) melawan tebakan model (kolom) untuk melihat pasangan tertukar.", 31, "confusion matrix salah tertukar"),
                        ("Precision / Recall / F1", "Precision = ketepatan tuduhan; Recall = daya tangkap foto asli; F1 = rata-rata harmonis keduanya.", 32, "precision recall f1 tp fp fn"),
                        ("Macro vs Weighted", "Macro memberi bobot setara 1/5 ke tiap karakter; Weighted membobot sesuai jumlah foto (support).", 34, "macro weighted average f1"),
                        ("Bootstrap CI 95%", "Pengambilan sampel ulang acak 1.000&times; pada Test Set untuk mengukur lebar ketidakpastian skor di data kecil.", 36, "bootstrap ci 95 interval pp"),
                    ],
                },
            ],
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Kamus Istilah Kunci P07 yang dapat dicari, difilter per bagian, dan diklik untuk melompat langsung ke slide penjelasan asalnya.",
            data_title="Kamus Istilah Kunci P07",
            root_id="dict-p07",
        )
    )

    # =========================================================================
    # S44 · 3 PELAJARAN UTAMA & REKOMENDASI TINDAK LANJUT [2.5m]
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P07",
            kicker="BAGIAN 4 &middot; RANGKUMAN BERBASIS BUKTI NYATA",
            title_html='3 Pelajaran Utama &amp; <span class="hl-green">Tindak Lanjut Nyata</span>',
            pillars=[
                {
                    "bar": "blue",
                    "pill_cls": "blue",
                    "badge": "01 · MODEL SELECTION",
                    "title": "Model Ringan Sering Mengalahkan Model Besar di Data Kecil",
                    "bullets": [
                        f"<strong>{win_sel['winner_code']} (98K params · GAP)</strong> menang mutlak di Validation (<code>{win_sel['val_macro_f1']:.1f}%</code> F1) melawan <code>C5</code> (2,2 Juta params).",
                        "<code>BatchNorm</code> pada <code>batch=16</code> + lokasi terpisah berisiko <em>domain shift</em> (Train 79% vs Val 19%).",
                        "Aturan adil: seluruh keputusan arsitektur selesai 100% di Validation Set.",
                    ],
                    "foot_html": "Prinsip: Kapasitas harus sepadan dengan jumlah data!",
                },
                {
                    "bar": "green",
                    "pill_cls": "green",
                    "badge": "02 · MODEL TRAINING",
                    "title": "Uji Hipotesis dengan Eksperimen A/B, Bukan Asumsi",
                    "bullets": [
                        f"<strong>Run A</strong> (<code>{runA['val_macro_f1']:.1f}%</code> Val F1) mengalahkan <strong>Run B</strong> (<code>{runB['val_macro_f1']:.1f}%</code>) karena 6 augmentasi serentak terlalu berat bagi CNN 98K dari nol.",
                        "3 Callbacks + <code>CSVLogger</code> melindungi bobot terbaik (Ep 32) secara otomatis.",
                        f"<code>model_final.keras</code> ({trn['final_model_size_mb']} MB) lolos reload <code>0.00%</code> selisih.",
                    ],
                    "foot_html": "Tindak lanjut: coba dosis augmentasi lebih tipis atau tambah data!",
                },
                {
                    "bar": "red",
                    "pill_cls": "red",
                    "badge": "03 · MODEL EVALUATION",
                    "title": "Laporan Jujur Membuka Jalan Perbaikan Tepat Sasaran",
                    "bullets": [
                        f"Test Set 1&times;: <code>{ov['accuracy']:.1f}%</code> Acc / <code>{ov['macro_f1']:.1f}%</code> F1 (<strong>4,6&times;</strong> Macro-F1 baseline).",
                        f"Polos (<code>{pol['accuracy']:.0f}%</code>) vs Ramai (<code>{ram['accuracy']:.0f}%</code>) = Gap <strong>{gap['accuracy_pp']:+.1f} pp</strong> + blind spot Elsa &amp; Sven.",
                        "Bootstrap CI 95% lebar karena <code>n=40</code> &rarr; jujur dilaporkan tanpa disembunyikan.",
                    ],
                    "foot_html": "Lanjut P08: bedah kesalahan pakai Grad-CAM lalu Deployment!",
                },
            ],
            banner_left_html=(
                "<strong>Peta Besar Proyek Frozen:</strong> "
                "<strong>P06</strong> (Data Siap Latih) &rarr; <strong>P07</strong> (<code>model_final.keras</code> &amp; Evaluasi Jujur) &rarr; <strong>P08</strong> (Error Analysis &amp; Grad-CAM + Fase 6 Deployment)."
            ),
            banner_quote="“Model yang jujur dievaluasi jauh lebih berharga daripada angka tinggi yang bocor.”",
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Merangkum 3 pelajaran utama P07 (Model Selection, Model Training, dan Model Evaluation) beserta tindak lanjut konkret berbasis data nyata.",
        )
    )

    # =========================================================================
    # S45 · CLOSING — CRISP-DM FASE 4–5 TUNTAS → LANJUT P08 [2.0m]
    # =========================================================================
    slides.append(
        make_closing_slide(
            session_id="FrozenVision · Modeling & Evaluation",
            status_badge="&#10003; CRISP-DM Fase 4–5 Tuntas — model_final.keras &amp; Laporan Siap!",
            headline_html='<span class="hl-blue">CRISP-DM Fase 4&ndash;5</span> Selesai: <span class="hl-green"><code>model_final.keras</code></span> Siap Masuk <span class="hl-red">Deployment FrozenVision</span>!',
            subtext_html=(
                f'3 Final Output siap dijalankan di Google Colab dari <code>FrozenVision_dataset.zip</code> ({ov["accuracy"]:.1f}% Acc &middot; {ov["macro_f1"]:.1f}% Macro-F1 &middot; {trn["final_model_size_mb"]} MB) menuju tahap Deployment FrozenVision.'
                f'<div style="display:flex; flex-wrap:wrap; justify-content:center; gap:8px; margin-top:16px;">'
                f'<span class="pill green">&#10003; 1. half-code-project-2.ipynb</span>'
                f'<span class="pill blue">&#10003; 2. half-guideline-project-2.pdf</span>'
                f'<span class="pill red">&#10003; 3. FrozenVision_model_results.zip</span>'
                f'</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Penutup panduan CRISP-DM FrozenVision Modeling & Evaluation menuju Fase 6 Deployment.",
        )
    )

    return slides
