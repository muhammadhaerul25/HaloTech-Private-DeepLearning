"""Slides 31–48 for P05 (100% Pure CNN): Evaluasi (Kuis 5 Soal, Kamus 12 Istilah, 2 Referensi) + Hands-On 6 Langkah + Penutup Putih Google I/O."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import (  # noqa: E402
    make_closing_slide,
    make_cover_roadmap_slide,
    make_glossary_slide,
    make_handson_step_slide,
    make_qa_slide,
    make_references_slide,
    make_summary_3pillars_slide,
)


def _id_int(n: float | int) -> str:
    return f"{int(round(n)):,}".replace(",", ".")


def build_eval_and_ho_slides(d: dict, footer: str) -> list[str]:
    sp = d["splits"]
    leak = d["anti_leakage"]
    c_map = {c["key"]: c for c in d["candidates"]}
    kcl = c_map["cnn_kecil"]
    bad_lr = c_map["cnn_bad_lr"]
    gap_m = c_map["cnn_sedang_gap"]
    win = d["winner"]
    win_c = c_map[win["key"]]
    rks = c_map["cnn_raksasa"]
    ev = d["test_eval"]
    ev_all = ev["all"]
    ev_pol = ev["polos"]
    ev_ram = ev["ramai"]
    per_cls = ev["per_class"]
    chr_m = next(r for r in per_cls if r["kelas"] == "christoph")
    olaf_m = next(r for r in per_cls if r["kelas"] == "olaf")
    weak_cmp = ev["weak_compare"]

    wk_col_sums = [sum(row[j] for row in weak_cmp["cm"]) for j in range(len(d["classes"]))]
    wk_dom_idx = max(range(len(wk_col_sums)), key=lambda i: wk_col_sums[i])
    wk_dom_cls = d["classes"][wk_dom_idx].title()
    wk_dom_cnt = wk_col_sums[wk_dom_idx]
    cm_diag_cnt = sum(ev_all["cm"][i][i] for i in range(len(ev_all["cm"])))
    chr_tot_acc_wrong = round(chr_m["tp"] / max(1, chr_m["tp"] + chr_m["fp"] + chr_m["fn"]) * 100.0, 1)
    vex = d.get("visual_examples", {})
    same_p = vex.get("same_session", {"sesi": "S01_ramai_terang", "img1": "assets/P05/thumb_elsa.jpg", "img2": "assets/P05/thumb_elsa.jpg"})
    aud_p0 = (vex.get("audit_polos") or [{"img": "assets/P05/thumb_elsa.jpg"}])[0]["img"]
    aud_r0 = (vex.get("audit_ramai") or [{"img": "assets/P05/thumb_elsa_ramai.jpg"}])[0]["img"]
    h_rks = d["histories"]["cnn_raksasa"]
    rks_be = h_rks["best_epoch"]
    rks_ep = h_rks["epochs"][-1]
    rks_vl = h_rks["val_loss"][-1]

    slides: list[str] = []

    # =========================================================================
    # S31 · COVER EVALUASI (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="EVALUASI &amp; REFERENSI &middot; PEMANTAPAN TEORI",
            title="Kuis 5 Soal, Kamus &amp; Referensi",
            description="Uji pemahaman Parameters vs Hyperparameters CNN, Split Train/Val/Test, Callbacks, serta Accuracy, Precision, Recall &amp; F1-Score sebelum praktik notebook.",
            chips=[
                ("1", "Kuis Interaktif 5 Soal", "5.0m &middot; Klik A/B/C langsung cek jawaban"),
                ("2", "Kamus 12 Istilah Esensial", "1.5m &middot; Cari istilah &amp; lompat ke slide"),
                ("3", "12 Referensi Materi", "0.0m &middot; Sumber terkurasi untuk belajar mandiri"),
            ],
            footer_label=footer,
            data_title="Cover — Kuis, Kamus &amp; Referensi P05",
            notes="Alokasi waktu: 0.5 menit. Transisi dari teori Bab 1–3 ke blok Evaluasi 7.0 menit sebelum memulai 60 menit Hands-On & Penutup.",
        )
    )

    # =========================================================================
    # S32–S36 · KUIS 1–5 (5 × 1.0m = 5.0m)
    # =========================================================================
    quiz_specs = [
        {
            "id": "quiz1",
            "idx": 1,
            "kicker": "KUIS 1/5 &middot; PARAMETERS VS HYPERPARAMETERS CNN",
            "title": 'Bedakan <span class="hl-blue">Parameters</span> vs <span class="hl-red">Hyperparameters</span> pada CNN!',
            "q": f"Pada CNN biasa, manakah yang termasuk <strong>Hyperparameters</strong> (kita setel sebelum <code>model.fit()</code>), sehingga mengubah <code>LR=1e-2</code> &rarr; <code>LR=1e-3</code> menaikkan Val dari <code>{bad_lr['val_acc']}%</code> ke <code>{gap_m['val_acc']}%</code> tanpa mengubah <code>{_id_int(gap_m['total_params'])}</code> total params?",
            "choices": [
                "A. Learning Rate, Batch Size, dan angka Dropout yang disetel sebelum latihan",
                "B. Angka bobot di dalam Kernel Conv2D yang dihitung oleh Backpropagation",
                "C. Nilai probabilitas Softmax per foto yang dihasilkan pada akhir Test Vault",
            ],
            "ok": "A",
            "bar": "blue",
            "ans": f"<strong>Jawaban: A.</strong> <strong>Hyperparameters</strong> seperti <code>Learning Rate</code>, <code>Batch Size</code>, &amp; <code>Dropout</code> disetel manusia sebelum training &mdash; tidak mengubah jumlah bobot tetapi menentukan seberapa baik bobot (<em>Parameters</em>) bisa belajar!",
            "vq": f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:12px; font-weight:800; color:#1A73E8; text-align:center;">BANDINGKAN DUA BAGIAN INI</div>
                <svg viewBox="0 0 380 242" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="6" y="8" width="174" height="146" rx="12" fill="#E6F4EA" stroke="#34A853" stroke-width="2"/>
                  <text x="93" y="32" text-anchor="middle" font-family="Poppins,Arial" font-size="11.2" font-weight="800" fill="#137333">1. Isi Kotak Kernel</text>
                  <text x="93" y="54" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10.4" font-weight="700" fill="#202124">{_id_int(gap_m['total_params'])} angka</text>
                  <rect x="26" y="66" width="134" height="50" rx="8" fill="#FFF" stroke="#A8DAB5"/>
                  <text x="93" y="86" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.6" fill="#137333">-0.4  0.8  0.2</text>
                  <text x="93" y="104" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.6" fill="#137333">+0.5 -0.1 +0.9</text>
                  <text x="93" y="138" text-anchor="middle" font-family="Poppins,Arial" font-size="9.6" font-weight="700" fill="#137333">Diubah Backprop = ?</text>

                  <rect x="196" y="8" width="178" height="146" rx="12" fill="#FEF7E0" stroke="#FBBC04" stroke-width="2"/>
                  <text x="285" y="32" text-anchor="middle" font-family="Poppins,Arial" font-size="11.2" font-weight="800" fill="#B06000">2. Setelan Manusia</text>
                  <rect x="210" y="48" width="150" height="34" rx="7" fill="#FCE8E6" stroke="#EA4335"/>
                  <text x="285" y="69" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.8" font-weight="700" fill="#C5221F">LR=1e-2 &rarr; Val {bad_lr['val_acc']}%</text>
                  <rect x="210" y="90" width="150" height="34" rx="7" fill="#E6F4EA" stroke="#34A853"/>
                  <text x="285" y="111" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.8" font-weight="700" fill="#137333">LR=1e-3 &rarr; Val {gap_m['val_acc']}%</text>
                  <text x="285" y="142" text-anchor="middle" font-family="Poppins,Arial" font-size="9.6" font-weight="700" fill="#B06000">Diatur sebelum fit() = ?</text>

                  <rect x="6" y="168" width="368" height="64" rx="11" fill="#F8F9FA" stroke="#DADCE0"/>
                  <text x="190" y="194" text-anchor="middle" font-family="Poppins,Arial" font-size="10.8" font-weight="700" fill="#202124">Jumlah Parameters identik ({_id_int(gap_m['total_params'])}),</text>
                  <text x="190" y="216" text-anchor="middle" font-family="Roboto,Arial" font-size="10" fill="#5F6368">tetapi mengganti 1 angka setelan menaikkan Val +{round(gap_m['val_acc']-bad_lr['val_acc'],1)} pp!</text>
                </svg>
              </div>
            """,
            "va": f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:13px; font-weight:800; color:#137333; text-align:center;">&#10003; KUNCI PERBEDAAN</div>
                <svg viewBox="0 0 380 226" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="6" y="8" width="368" height="96" rx="12" fill="#E6F4EA" stroke="#34A853" stroke-width="2.2"/>
                  <text x="22" y="36" font-family="Poppins,Arial" font-size="12" font-weight="800" fill="#137333">&#10003; HYPERPARAMETERS (Opsi A &mdash; Disetel Manusia)</text>
                  <text x="22" y="60" font-family="Roboto Mono,monospace" font-size="10.4" font-weight="700" fill="#202124">LR=1e-3 &middot; Batch=16 &middot; Dropout=0.3 &middot; Filter &middot; Head</text>
                  <text x="22" y="84" font-family="Roboto,Arial" font-size="10" fill="#3C4043">Menentukan seberapa efektif mesin melatih bobotnya!</text>

                  <rect x="6" y="118" width="368" height="96" rx="12" fill="#E8F0FE" stroke="#4285F4" stroke-width="1.8"/>
                  <text x="22" y="146" font-family="Poppins,Arial" font-size="12" font-weight="800" fill="#1A73E8">PARAMETERS (Dipelajari Otomatis Mesin)</text>
                  <text x="22" y="170" font-family="Roboto Mono,monospace" font-size="10.4" font-weight="700" fill="#202124">Kernel Weights Conv2D + Weights &amp; Bias Dense</text>
                  <text x="22" y="194" font-family="Roboto,Arial" font-size="10" fill="#3C4043">Tetap {_id_int(gap_m['total_params'])} angka meski LR diubah.</text>
                </svg>
              </div>
            """,
            "dt": "Kuis 1/5 — Parameters vs Hyperparameters CNN",
        },
        {
            "id": "quiz2",
            "idx": 2,
            "kicker": "KUIS 2/5 &middot; TRAIN, VAL, TEST &amp; ANTI-LEAKAGE",
            "title": 'Mengapa Wajib Memakai <span class="hl-red">Stratified Group Split</span>?',
            "q": f"Jika 20 foto dari <code>{same_p['sesi']}</code> dipecah acak (14 masuk Train, 6 masuk Test), apa akibat utamanya?",
            "choices": [
                "A. Ukuran file bobot .keras di disk langsung membesar ketika training selesai",
                "B. Terjadi Data Leakage karena CNN mengenali latar/cahaya sesi yang sama di Test",
                "C. Jumlah epoch training otomatis bertambah dua kali lipat dari target awal",
            ],
            "ok": "B",
            "bar": "red",
            "ans": "<strong>Jawaban: B!</strong> Foto dalam satu sesi kamera nyaris identik latarnya. <strong>Stratified Group Split</strong> memastikan 1 <code>sesi_foto</code> utuh hanya masuk ke satu split saja (<code>Overlap Sesi = 0</code>) dan proporsi kelas serta <em>Polos/Ramai</em> tetap terjaga.",
            "vq": f"""
              <div style="display:flex; flex-direction:column; gap:11px; width:100%;">
                <div style="font-family:var(--font-title); font-size:12px; font-weight:800; color:#C5221F; text-align:center;">FOTO DARI SESI YANG SAMA TERPECAH!</div>
                <div style="display:grid; grid-template-columns:1fr 34px 1fr; gap:6px; align-items:center; background:#FFF8F7; border:2px dashed #EA4335; border-radius:12px; padding:14px;">
                  <div style="text-align:center;">
                    <img src="{same_p['img1']}" alt="Foto 1" style="width:126px; height:126px; object-fit:cover; border-radius:10px; border:2.4px solid #4285F4;"/>
                    <div style="margin-top:6px;"><span class="pill blue" style="font-size:9.5px;">Masuk TRAIN</span></div>
                  </div>
                  <div style="text-align:center; font-weight:800; color:#C5221F; font-size:18px;">&#8644;</div>
                  <div style="text-align:center;">
                    <img src="{same_p['img2']}" alt="Foto 2" style="width:126px; height:126px; object-fit:cover; border-radius:10px; border:2.4px solid #EA4335;"/>
                    <div style="margin-top:6px;"><span class="pill red" style="font-size:9.5px;">Masuk TEST!</span></div>
                  </div>
                </div>
                <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11.6px; padding:9px 11px;">Keduanya dari <code>{same_p['sesi']}</code> &mdash; latar &amp; cahaya identik! Apa bahayanya?</div>
              </div>
            """,
            "va": f"""
              <div style="display:flex; flex-direction:column; gap:11px; width:100%;">
                <div style="font-family:var(--font-title); font-size:13.5px; font-weight:800; color:#137333; text-align:center;">&#10003; 1 Sesi Foto Utuh = 1 Split Saja!</div>
                <div style="display:flex; justify-content:center; gap:14px; background:#E6F4EA; border:2px solid #34A853; border-radius:12px; padding:13px;">
                  <img src="{same_p['img1']}" alt="Sesi 1" style="width:112px; height:112px; object-fit:cover; border-radius:10px; border:2.4px solid #34A853;"/>
                  <img src="{same_p['img2']}" alt="Sesi 2" style="width:112px; height:112px; object-fit:cover; border-radius:10px; border:2.4px solid #34A853;"/>
                </div>
                <div class="mini-box" style="text-align:left; font-size:11.8px; background:#FFF; border-color:#A8DAB5; padding:10px 12px; line-height:1.48;">
                  Kunci seluruh <code>{same_p['sesi']}</code> di 1 split + audit <code>SHA-256</code> &rarr; <strong>0 Data Leakage</strong> dan skor Test jujur!
                </div>
              </div>
            """,
            "dt": "Kuis 2/5 — Anti-Leakage &amp; Group Split",
        },
        {
            "id": "quiz3",
            "idx": 3,
            "kicker": "KUIS 3/5 &middot; TRAINING CURVES &amp; CALLBACKS",
            "title": 'Fungsi <span class="hl-blue">EarlyStopping</span> &amp; <span class="hl-green">ModelCheckpoint</span>',
            "q": f"Dalam <code>model.fit()</code>, kombinasi callback apa yang mencegah bobot akhir <code>CNN Raksasa</code> rusak akibat <em>Overfitting</em> saat Val Loss naik ke <code>{rks_vl:.2f}</code> di Epoch {rks_ep}?",
            "choices": [
                "A. EarlyStopping(monitor='val_loss') + ModelCheckpoint(save_best_only=True)",
                "B. Memasang Learning Rate = 1.0 + ReduceLROnPlateau(factor=2.0) di tiap epoch",
                "C. Menjadikan x_test sebagai validation_data langsung di setiap akhir epoch",
            ],
            "ok": "A",
            "bar": "yellow",
            "ans": f"<strong>Jawaban: A!</strong> Kedua callback memantau <code>val_loss</code> di Validation Set: <code>ModelCheckpoint</code> menyimpan rekor terbaik (Epoch {rks_be}) dan <code>EarlyStopping</code> mengerem latihan lalu memulihkan bobot terbaiknya.",
            "vq": f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:12px; font-weight:800; color:#B06000; text-align:center;">VAL LOSS CNN RAKSASA (EP 1&ndash;{rks_ep})</div>
                <svg viewBox="0 0 380 236" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="6" y="6" width="368" height="224" rx="13" fill="#FFFFFF" stroke="#FDE293" stroke-width="2"/>
                  <rect x="38" y="24" width="306" height="142" fill="#FAFAFA" stroke="#E0E3E7"/>
                  <path d="M 48 92 Q 104 106 132 100 Q 204 82 334 38" fill="none" stroke="#EA4335" stroke-width="3.2"/>
                  <path d="M 48 96 Q 158 130 334 156" fill="none" stroke="#4285F4" stroke-width="2.5" stroke-dasharray="6,3"/>
                  <circle cx="132" cy="100" r="6" fill="#FBBC04" stroke="#FFF" stroke-width="1.8"/>
                  <text x="132" y="78" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="9.6" font-weight="700" fill="#B06000">Best Ep {rks_be}</text>
                  <text x="330" y="56" text-anchor="end" font-family="Roboto Mono,monospace" font-size="9.8" font-weight="800" fill="#C5221F">Ep {rks_ep}: {rks_vl:.2f} &#8599;</text>
                  <rect x="28" y="178" width="324" height="38" rx="9" fill="#FEF7E0" stroke="#FDE293"/>
                  <text x="190" y="201" text-anchor="middle" font-family="Poppins,Arial" font-size="10.6" font-weight="700" fill="#202124">Callback apa yang menyelamatkan Ep {rks_be}?</text>
                </svg>
              </div>
            """,
            "va": f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:13px; font-weight:800; color:#137333; text-align:center;">&#10003; SIMPAN &amp; PULIHKAN EPOCH {rks_be}!</div>
                <svg viewBox="0 0 380 230" style="width:100%; max-width:420px; display:block; margin:0 auto;">
                  <rect x="6" y="6" width="368" height="218" rx="13" fill="#F5FBF7" stroke="#34A853" stroke-width="2.2"/>
                  <rect x="38" y="24" width="306" height="128" fill="#FFFFFF" stroke="#A8DAB5"/>
                  <rect x="132" y="24" width="212" height="128" fill="#FCE8E6" opacity="0.5"/>
                  <path d="M 48 88 Q 104 98 132 94 Q 204 76 334 36" fill="none" stroke="#EA4335" stroke-width="2.8"/>
                  <line x1="132" y1="24" x2="132" y2="152" stroke="#137333" stroke-width="2.6" stroke-dasharray="4,2"/>
                  <circle cx="132" cy="94" r="7" fill="#137333" stroke="#FFF" stroke-width="2"/>
                  <text x="190" y="178" text-anchor="middle" font-family="Roboto Mono,monospace" font-size="10.2" font-weight="800" fill="#137333">ModelCheckpoint + EarlyStopping(val_loss)</text>
                  <text x="190" y="200" text-anchor="middle" font-family="Roboto,Arial" font-size="9.6" fill="#3C4043">Bobot Ep {rks_be} aman, Test Vault tidak disentuh!</text>
                </svg>
              </div>
            """,
            "dt": "Kuis 3/5 — Callbacks Pengaman Training",
        },
        {
            "id": "quiz4",
            "idx": 4,
            "kicker": "KUIS 4/5 &middot; PRECISION, RECALL &amp; F1-SCORE",
            "title": 'Hitung Cepat <span class="hl-green">Precision &amp; Recall</span> Christoph!',
            "q": f"Dari Confusion Matrix Test Set nyata untuk <strong>Christoph</strong>, tercatat <code>TP = {chr_m['tp']}</code>, <code>FP = {chr_m['fp']}</code>, dan <code>FN = {chr_m['fn']}</code>. Berapakah nilai <strong>Precision</strong> dan <strong>Recall</strong> Christoph?",
            "choices": [
                f"A. Precision = {chr_m['precision']}% dan Recall = {chr_m['recall']}%",
                f"B. Precision = {chr_m['recall']}% dan Recall = {chr_m['precision']}%",
                f"C. Precision = {chr_tot_acc_wrong}% dan Recall = {chr_m['precision']}%",
            ],
            "ok": "A",
            "bar": "green",
            "ans": f"<strong>Jawaban: A!</strong> <code>Precision = TP/(TP+FP) = {chr_m['tp']}/({chr_m['tp']}+{chr_m['fp']}) = {chr_m['precision']}%</code>, sedangkan <code>Recall = TP/(TP+FN) = {chr_m['tp']}/({chr_m['tp']}+{chr_m['fn']}) = {chr_m['recall']}%</code>. F1-Score harmoninya = <code>{chr_m['f1_score']}%</code>.",
            "vq": f"""
              <div style="display:flex; flex-direction:column; gap:12px; align-items:center; width:100%;">
                <div style="font-family:var(--font-title); font-size:12px; font-weight:800; color:#137333;">MATRIKS 2&times;2 KELAS CHRISTOPH</div>
                <div style="display:flex; align-items:center; gap:14px; background:#FFF; border:1.6px solid #A8DAB5; border-radius:12px; padding:14px; width:100%; justify-content:center;">
                  <img src="assets/P05/thumb_christoph.jpg" alt="Christoph" style="width:104px; height:104px; object-fit:cover; border-radius:11px; border:2.6px solid #34A853;"/>
                  <div style="display:grid; grid-template-columns:1fr 1fr; gap:8px; text-align:center; font-family:var(--font-code); font-size:12.5px;">
                    <div style="background:#E6F4EA; border:2px solid #34A853; border-radius:8px; padding:10px 14px; color:#137333;"><strong>TP = {chr_m['tp']}</strong></div>
                    <div style="background:#FEF7E0; border:2px solid #FBBC04; border-radius:8px; padding:10px 14px; color:#B06000;"><strong>FN = {chr_m['fn']}</strong></div>
                    <div style="background:#E8F0FE; border:2px solid #4285F4; border-radius:8px; padding:10px 14px; color:#1A73E8;"><strong>FP = {chr_m['fp']}</strong></div>
                    <div style="background:#F1F3F4; border:1.5px solid #DADCE0; border-radius:8px; padding:10px 14px; color:#5F6368;">TN = {chr_m['tn']}</div>
                  </div>
                </div>
                <div class="mini-box" style="width:100%; font-size:11.6px; background:#F8F9FA; padding:9px 12px;">Petunjuk: <strong>Precision</strong> baca KOLOM (<code>TP+FP</code>) &middot; <strong>Recall</strong> baca BARIS (<code>TP+FN</code>)!</div>
              </div>
            """,
            "va": f"""
              <div style="display:flex; flex-direction:column; gap:10px; width:100%;">
                <div style="font-family:var(--font-title); font-size:13.5px; font-weight:800; color:#137333; text-align:center;">&#10003; HITUNGAN TEPAT!</div>
                <div style="background:#E8F0FE; border:1.8px solid #4285F4; border-radius:10px; padding:11px 13px; font-family:var(--font-code); font-size:12px; color:#1A73E8;">
                  <strong>Precision (Kolom):</strong><br/>{chr_m['tp']} / ({chr_m['tp']} + {chr_m['fp']}) = <strong>{chr_m['precision']}%</strong>
                </div>
                <div style="background:#FEF7E0; border:1.8px solid #FBBC04; border-radius:10px; padding:11px 13px; font-family:var(--font-code); font-size:12px; color:#B06000;">
                  <strong>Recall (Baris):</strong><br/>{chr_m['tp']} / ({chr_m['tp']} + {chr_m['fn']}) = <strong>{chr_m['recall']}%</strong>
                </div>
                <div style="background:#E6F4EA; border:1.8px solid #34A853; border-radius:10px; padding:10px 13px; font-family:var(--font-code); font-size:12px; color:#137333;">
                  <strong>F1-Score Harmoni:</strong> {chr_m['f1_score']}%
                </div>
              </div>
            """,
            "dt": "Kuis 4/5 — Menghitung Precision &amp; Recall",
        },
        {
            "id": "quiz5",
            "idx": 5,
            "kicker": "KUIS 5/5 &middot; ACCURACY PARADOX &amp; POLOS VS RAMAI",
            "title": 'Membaca <span class="hl-blue">Macro F1</span> &amp; Gap <span class="hl-red">Polos vs Ramai</span>',
            "q": f"<code>{weak_cmp['label']}</code> menebak {wk_dom_cnt} dari {sp['test']['total']} foto Test sebagai {wk_dom_cls} (<code>Accuracy = {weak_cmp['test_acc']}%</code>, <code>Macro F1 = {weak_cmp['test_f1_macro']}%</code>). Kombinasi evaluasi apa yang langsung membongkar kegagalan &amp; kelemahan latar ramai tersebut?",
            "choices": [
                "A. Accuracy Total saja karena angkanya sudah melampaui batas tebak acak 20%",
                "B. Macro F1-Score + Confusion Matrix (plus audit terpisah Polos vs Ramai)",
                "C. Jumlah Total Parameters model di summary Keras sebelum proses training",
            ],
            "ok": "B",
            "bar": "blue",
            "ans": f"<strong>Jawaban: B!</strong> <strong>Macro F1-Score</strong> langsung anjlok ke <code>{weak_cmp['test_f1_macro']}%</code> saat 4 kelas lain nol. Pemisahan <em>Polos ({ev_pol['accuracy']}%) vs Ramai ({ev_ram['accuracy']}%)</em> pada pemenang juga membuktikan CNN biasa kewalahan pada latar rak ramai!",
            "vq": f"""
              <div style="display:flex; flex-direction:column; gap:11px; width:100%;">
                <div style="font-family:var(--font-title); font-size:12px; font-weight:800; color:#1A73E8; text-align:center;">BUKTI TEST SET: POLOS VS RAMAI</div>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
                  <div style="background:#E6F4EA; border:2px solid #34A853; border-radius:11px; padding:10px; text-align:center;">
                    <img src="{aud_p0}" alt="Polos" style="width:124px; height:124px; object-fit:cover; border-radius:9px;"/>
                    <div style="font-family:var(--font-code); font-size:10.8px; font-weight:800; color:#137333; margin-top:6px;">Polos: {ev_pol['accuracy']}%</div>
                  </div>
                  <div style="background:#FCE8E6; border:2px solid #EA4335; border-radius:11px; padding:10px; text-align:center;">
                    <img src="{aud_r0}" alt="Ramai" style="width:124px; height:124px; object-fit:cover; border-radius:9px;"/>
                    <div style="font-family:var(--font-code); font-size:10.8px; font-weight:800; color:#C5221F; margin-top:6px;">Ramai: {ev_ram['accuracy']}%</div>
                  </div>
                </div>
                <div class="mini-box" style="background:#FEF7E0; border-color:#FDE293; font-size:11.2px; padding:9px 11px;">CNN Kecil Acc: <code>{weak_cmp['test_acc']}%</code> vs Macro F1: <code>{weak_cmp['test_f1_macro']}%</code></div>
              </div>
            """,
            "va": f"""
              <div style="display:flex; flex-direction:column; gap:11px; width:100%;">
                <div style="font-family:var(--font-title); font-size:13.5px; font-weight:800; color:#137333; text-align:center;">&#10003; STANDAR WAJIB LAPORAN EVALUASI</div>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; text-align:center;">
                  <div class="mini-box" style="background:#E6F4EA; border-color:#34A853; padding:12px;"><strong>Polos</strong><br/><code style="color:#137333; font-size:18px; font-weight:800;">{ev_pol['accuracy']}%</code></div>
                  <div class="mini-box" style="background:#FCE8E6; border-color:#EA4335; padding:12px;"><strong>Ramai</strong><br/><code style="color:#C5221F; font-size:18px; font-weight:800;">{ev_ram['accuracy']}%</code></div>
                </div>
                <div class="mini-box" style="text-align:left; font-size:11.8px; background:#FFF; border-color:#A8DAB5; padding:10px 12px; line-height:1.48;">
                  Selalu laporkan <strong>Confusion Matrix + Macro F1 + Audit Polos vs Ramai</strong> &mdash; bukan Accuracy tunggal!
                </div>
              </div>
            """,
            "dt": "Kuis 5/5 — Macro F1 &amp; Audit Polos vs Ramai",
        },
    ]

    for q in quiz_specs:
        slides.append(
            make_qa_slide(
                qa_id=q["id"],
                qa_num=q["idx"],
                kicker=q["kicker"],
                title_html=q["title"],
                question_html=q["q"],
                choices=q["choices"],
                correct_choice=q["ok"],
                answer_html=q["ans"],
                vis_q_html=q["vq"],
                vis_a_html=q["va"],
                footer_label=footer,
                notes=f"Alokasi waktu: 1.0 menit. Kuis {q['idx']}/5: ajak peserta memilih A/B/C lalu buka kunci jawaban.",
                bar_color=q["bar"],
                data_title=q["dt"],
                quiz_progress_idx=q["idx"],
                quiz_total=5,
                keep_vis_q=False,
            )
        )

    # =========================================================================
    # S37 · KAMUS ISTILAH (12 ISTILAH ESENSIAL · 1.5m)
    # =========================================================================
    slides.append(
        make_glossary_slide(
            kicker="KAMUS ISTILAH KUNCI &middot; P05 SELECTION, TRAINING &amp; EVALUATION",
            title_html='Kamus <span class="hl-blue">12 Istilah Esensial</span> Hari Ini',
            groups=[
                {
                    "ch": "b1",
                    "color": "b1",
                    "label": "Bab 1",
                    "heading": "Bab 1 &middot; Model Selection",
                    "col": "left",
                    "grow": True,
                    "items": [
                        ("Model Selection", "Membandingkan variasi Parameters &amp; Hyperparameters CNN di Validation Set.", 10, "model selection kandidat"),
                        ("Model Parameters", "Bobot Kernel Conv2D (28/filter) &amp; Dense yang diubah mesin saat training.", 6, "parameters weights bias"),
                        ("Hyperparameters", "Setelan manusia sebelum model.fit() (Filter, GAP/Flatten, Learning Rate, Dropout).", 9, "hyperparameters learning rate"),
                    ],
                },
                {
                    "ch": "b2",
                    "color": "b2",
                    "label": "Bab 2",
                    "heading": "Bab 2 &middot; Model Training",
                    "col": "left",
                    "grow": True,
                    "items": [
                        ("Train / Val / Test", "Latih bobot (Train), pilih setelan (Val), ujian 1&times; pakai (Test Vault).", 16, "train validation test split"),
                        ("Data Leakage", "Kebocoran soal ujian ke latihan (mis. 2 foto 1 sesi pecah ke Train &amp; Test).", 15, "data leakage sesi_foto hash"),
                        ("Stratified Group Split", "Pisah utuh per sesi_foto sekaligus menjaga proporsi kelas dan Polos/Ramai.", 17, "stratified group split"),
                    ],
                },
                {
                    "ch": "b2b",
                    "color": "b4",
                    "label": "Kurva",
                    "heading": "Bab 2 &middot; Kurva &amp; Callbacks",
                    "col": "right",
                    "grow": True,
                    "items": [
                        ("Underfitting vs Overfitting", "Underfit datar ~1.60; Overfit Train naik 90% tapi Val Loss membalik naik.", 19, "underfitting overfitting best fit"),
                        ("EarlyStopping", "Menghentikan training bila val_loss tak membaik &amp; memulihkan best weights.", 20, "earlystopping patience"),
                        ("ModelCheckpoint &amp; ReduceLR", "Menyimpan model val_loss terbaik &amp; memperkecil LR saat plateau.", 20, "modelcheckpoint reducelronplateau"),
                    ],
                },
                {
                    "ch": "b3",
                    "color": "b3",
                    "label": "Bab 3",
                    "heading": "Bab 3 &middot; Model Evaluation",
                    "col": "right",
                    "grow": True,
                    "items": [
                        ("Confusion Matrix", "Peta TP/FP/FN/TN (S23) dalam tabel silang Asli (Baris) vs Prediksi (Kolom).", 25, "confusion matrix tp fp fn tn"),
                        ("Precision &amp; Recall", "Precision = ketepatan tebakan positif (kolom); Recall = daya tangkap asli (baris).", 26, "precision recall"),
                        ("F1-Score (Macro/Weighted)", "Rata-rata harmonik Precision &amp; Recall; Macro memberi bobot sama ke 5 kelas.", 28, "f1 score macro weighted"),
                    ],
                },
            ],
            footer_label=footer,
            notes="Alokasi waktu: 1.5 menit. Tunjukkan cara memfilter kamus dan melompat ke slide terkait.",
            data_title="Kamus Istilah P05 (12 Istilah Esensial)",
        )
    )

    # =========================================================================
    # S38–S39 · REFERENSI MATERI 1/2 & 2/2 (0.0m — 100% CNN & EVALUASI)
    # =========================================================================
    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 1/2 (CNN, PARAMETERS &amp; HYPERPARAMETERS)",
            title_html='Referensi Belajar Mandiri: <span class="hl-blue">Selection &amp; Training CNN</span>',
            cards=[
                {
                    "num": "1",
                    "title": "Coursera — Convolutional Neural Networks (EN)",
                    "url": "https://www.coursera.org/learn/convolutional-neural-networks",
                    "tag": "Kursus Utama",
                    "tag_cls": "must",
                    "desc": "Dasar arsitektur CNN, peran jumlah filter/layer, serta strategi mengatasi bias vs variance saat training.",
                    "ctx": "Bab 1–2 (S06–S20)",
                    "accent": "acc-blue",
                    "featured": True,
                },
                {
                    "num": "2",
                    "title": "TensorFlow — Convolutional Neural Network [CEK LINK] (EN)",
                    "url": "https://www.tensorflow.org/tutorials/images/cnn",
                    "tag": "Tutorial Resmi",
                    "tag_cls": "code",
                    "desc": "Contoh resmi membangun model CNN standar (Conv2D, MaxPooling2D, Flatten, Dense) dari nol di Keras.",
                    "ctx": "Bab 1 (S06–S10)",
                    "accent": "acc-green",
                },
                {
                    "num": "3",
                    "title": "Scikit-learn Model Selection [CEK LINK] (EN)",
                    "url": "https://scikit-learn.org/stable/model_selection.html",
                    "tag": "Dokumentasi",
                    "tag_cls": "code",
                    "desc": "Referensi konsep Train/Val/Test split dan StratifiedGroupKFold untuk mencegah kebocoran antar-grup.",
                    "ctx": "Bab 2 (S15–S17)",
                    "accent": "acc-red",
                },
                {
                    "num": "4",
                    "title": "Google ML Crash Course — Data Splits [CEK LINK] (EN)",
                    "url": "https://developers.google.com/machine-learning/crash-course",
                    "tag": "Konsep Dasar",
                    "tag_cls": "doc",
                    "desc": "Penjelasan ringkas fungsi Train, Validation, dan Test serta larangan melakukan tuning di Test Set.",
                    "ctx": "Bab 2 (S16)",
                    "accent": "acc-green",
                },
                {
                    "num": "5",
                    "title": "Keras API — Callbacks &amp; Optimizers [CEK LINK] (EN)",
                    "url": "https://keras.io/api/callbacks/",
                    "tag": "API Keras",
                    "tag_cls": "code",
                    "desc": "Dokumentasi lengkap EarlyStopping, ModelCheckpoint, dan ReduceLROnPlateau untuk menjaga training.",
                    "ctx": "Bab 2 (S20)",
                    "accent": "acc-yellow",
                },
                {
                    "num": "6",
                    "title": "Kapoor &amp; Narayanan — Data Leakage [CEK LINK] (EN)",
                    "url": "https://arxiv.org/abs/2207.07048",
                    "tag": "Paper Etika",
                    "tag_cls": "doc",
                    "desc": "Mengapa data leakage dan duplikat memicu hasil penelitian ML yang menipu dan tidak reproducible.",
                    "ctx": "Bab 2 (S15–S17)",
                    "accent": "acc-red",
                },
            ],
            route_title="&#128218; Rute Belajar Bagian 1 (CNN Selection &amp; Training)",
            route_steps=[
                ("#1A73E8", "1. Bangun CNN (#1–#2):", "Pahami dampak filter Conv2D vs Flatten/Dense terhadap Parameters &amp; ukuran MB."),
                ("#C5221F", "2. Split Anti-Leak (#3, #4, #6):", "Mantapkan pemisahan Train, Validation, dan Test per sesi_foto."),
                ("#137333", "3. Kawal Training (#5):", "Pelajari setting patience &amp; Learning Rate lewat Callbacks di Keras."),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Daftar referensi opsional Bagian 1 (tanda [CEK LINK] sesuai aturan PLAN.md).",
            data_title="Referensi Materi (1/2) — Selection &amp; Training CNN",
        )
    )

    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 2/2 (MODEL EVALUATION METRICS)",
            title_html='Referensi Belajar Mandiri: <span class="hl-green">Evaluation &amp; Metrics</span>',
            cards=[
                {
                    "num": "7",
                    "title": "Scikit-learn Metrics &amp; Report [CEK LINK] (EN)",
                    "url": "https://scikit-learn.org/stable/modules/model_evaluation.html",
                    "tag": "Dokumentasi",
                    "tag_cls": "must",
                    "desc": "Rumus resmi confusion_matrix, precision, recall, f1_score (identik dengan fungsi NumPy manual kita di Notebook!).",
                    "ctx": "Bab 3 (S23–S28)",
                    "accent": "acc-green",
                    "featured": True,
                },
                {
                    "num": "8",
                    "title": "StatQuest — Confusion Matrix Explained [CEK LINK] (EN)",
                    "url": "https://www.youtube.com/watch?v=Kdsp6soqA7o",
                    "tag": "Video Visual",
                    "tag_cls": "doc",
                    "desc": "Penjelasan visual langkah demi langkah arti TP, TN, FP, FN, Sensitivity (Recall), dan Precision.",
                    "ctx": "Bab 3 (S23–S25)",
                    "accent": "acc-blue",
                },
                {
                    "num": "9",
                    "title": "Google ML — Precision &amp; Recall [CEK LINK] (EN)",
                    "url": "https://developers.google.com/machine-learning/crash-course/classification/precision-and-recall",
                    "tag": "Konsep Dasar",
                    "tag_cls": "doc",
                    "desc": "Studi kasus interaktif kapan Precision lebih krusial daripada Recall, dan mengapa F1 menyatukan keduanya.",
                    "ctx": "Bab 3 (S26–S27)",
                    "accent": "acc-yellow",
                },
                {
                    "num": "10",
                    "title": "Keras API — Pooling &amp; Flatten Layers [CEK LINK] (EN)",
                    "url": "https://keras.io/api/layers/pooling_layers/",
                    "tag": "API Keras",
                    "tag_cls": "code",
                    "desc": "Dokumentasi resmi perbedaan GlobalAveragePooling2D vs MaxPooling2D yang memengaruhi jumlah Parameters.",
                    "ctx": "Bab 1 (S07–S08)",
                    "accent": "acc-red",
                },
                {
                    "num": "11",
                    "title": "Keras API — Adam Optimizer &amp; LR [CEK LINK] (EN)",
                    "url": "https://keras.io/api/optimizers/",
                    "tag": "Hyperparam",
                    "tag_cls": "code",
                    "desc": "Memahami peran Hyperparameter learning_rate pada Adam Optimizer saat konvergensi training CNN.",
                    "ctx": "Bab 1 (S09–S11)",
                    "accent": "acc-blue",
                },
                {
                    "num": "12",
                    "title": "TensorFlow Guide — Basic Classification [CEK LINK] (EN)",
                    "url": "https://www.tensorflow.org/tutorials/keras/classification",
                    "tag": "Jembatan P06",
                    "tag_cls": "code",
                    "desc": "Cara membuat prediksi probabilitas Softmax, argmax kelas, dan verifikasi visual foto Test.",
                    "ctx": "S45–S47",
                    "accent": "acc-green",
                },
            ],
            route_title="&#128218; Rute Belajar Bagian 2 (Model Evaluation)",
            route_steps=[
                ("#137333", "1. Visual Matrix (#8):", "Tonton StatQuest untuk memantapkan arah baca Baris (Recall) vs Kolom (Precision)."),
                ("#1A73E8", "2. Tradeoff P vs R (#7, #9):", "Pahami kapan memilih Macro F1 daripada Accuracy saat ada kelas bernilai 0%."),
                ("#B06000", "3. Bekal P06 (#12):", "Siapkan ide mengatasi gap Polos vs Ramai (50% vs 14,3%) memakai Augmentasi di P06!"),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Daftar referensi opsional Bagian 2 khusus Evaluasi Metrics.",
            data_title="Referensi Materi (2/2) — Evaluation Metrics",
        )
    )

    # =========================================================================
    # S40 · COVER HANDS-ON (1.0m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="HANDS-ON VISUAL-FIRST &middot; 56,0m PRAKTIK + 3,0m PENUTUP (= 60 MENIT)",
            title="Praktik Selection, Training &amp; Evaluation CNN",
            description=f"6 langkah mikro di notebook dengan sel pendek (2–14 baris) dan 8 latihan # TODO pada {d['total_images']} foto Dataset Frozen Final menggunakan 100% CNN biasa.",
            chips=[
                ("L1", "Cek 5 Kandidat CNN", "Ukur Total Params &amp; MB (GAP vs Flatten)"),
                ("L2", "Group Split Anti-Leak", "Bagi Train/Val/Test + cek SHA-256"),
                ("L3", "Latih + Callbacks", "Uji Parameters &amp; Hyperparam LR di Val"),
                ("L4", "Buka Test Vault 1&times;", "Plot Confusion Matrix 5&times;5 nyata"),
                ("L5", "Hitung P, R &amp; F1", "Cocokkan hitungan manual vs NumPy"),
                ("L6", "Polos vs Ramai &amp; CSV", "Audit sub-kondisi + simpan ke results/"),
            ],
            grid_3x2=True,
            env_strip="&#128211; P05_model_selection_training_evaluation.ipynb &nbsp;|&nbsp; &#128193; data/frozen_v1 (dinamis) &nbsp;|&nbsp; &#9989; 1 Sel = 1 Output Nyata",
            footer_label=footer,
            data_title="Cover — Hands-On P05",
            notes="Alokasi waktu: 1.0 menit. Arahkan peserta membuka P05_model_selection_training_evaluation.ipynb lalu menjalankan Setup 1/3–3/3 + Tahap 0.2 Alat Visualisasi.",
        )
    )

    # =========================================================================
    # S41–S46 · HANDS-ON LANGKAH 1–6 (9 + 9 + 10 + 10 + 9 + 9 = 56.0m)
    # =========================================================================
    step_labels = ["L1 Select", "L2 Split", "L3 Train", "L4 Matrix", "L5 P/R/F1", "L6 Polos/Ramai"]
    nb_name = "P05_model_selection_training_evaluation.ipynb"

    ho_steps = [
        {
            "num": 1,
            "stage": "Langkah 1",
            "title": "Inspect Parameters 5 Konfigurasi CNN",
            "mins": 9.0,
            "color": "blue",
            "goal": "Membuktikan perbedaan besar jumlah <strong>Parameters</strong> dan ukuran <strong>MB</strong> hanya dengan mengubah filter, <code>GAP</code> vs <code>Flatten</code>, dan unit <code>Dense</code>.",
            "bullets": (
                '<li><span class="ho-sub-tag"># TODO 1</span><span>Hitung perkiraan ukuran memori (<code>MB</code>) dari <code>total_params * 4 / (1024 ** 2)</code>.</span></li>'
                '<li><span class="ho-sub-tag"># TODO 2</span><span>Bangun kandidat <strong>CNN 3 Blok &middot; Flatten</strong> (<code>Dense(128)</code>) &amp; cek <code>count_params() == 2.453.317</code> (bandingkan dengan <code>GAP</code>!).</span></li>'
                '<li><span class="ho-sub-tag">Jalankan</span><span>Tampilkan grafik perbandingan ukuran 5 kandidat (<code>0,02 MB</code> s.d. <code>36,37 MB</code>).</span></li>'
            ),
            "theory": "Sesuai Bab 1 (Slide 06–09): 1 Kernel 28 Params, Layer CNN &amp; GAP vs Flatten",
            "check": f"<code>assert</code> lolos &middot; Terbukti <code>Flatten(128)</code> = <code>{_id_int(win_c['total_params'])}</code> params (<code>{win_c['size_mb']} MB</code>) vs <code>GAP</code> <code>{_id_int(gap_m['total_params'])}</code> params.",
            "callout": "<strong>Momen Aha:</strong> Sekadar menukar <code>GAP</code> jadi <code>Flatten + Dense(512)</code> langsung melambungkan bobot menjadi <code>9,53 juta</code> params!",
            "code": (
                "# TODO 1 & 2: Hitung ukuran MB & verifikasi CNN 3 Blok Flatten\n"
                "size_mb = total_params * 4 / (1024 ** 2)\n"
                "cnn_flat = bangun_cnn(filters=(32,64,128), dense_u=128, use_gap=False)\n"
                "assert cnn_flat.count_params() == 2453317\n"
                "tampilkan_kandidat_model(df_cand)"
            ),
            "img": "assets/P05/ho_step1_model_candidates.png",
            "cap": f"Output nyata Langkah 1: Ukuran 5 konfigurasi CNN dari {kcl['size_mb']} MB hingga {rks['size_mb']} MB.",
        },
        {
            "num": 2,
            "stage": "Langkah 2",
            "title": "Stratified Group Split 3 Bagian",
            "mins": 9.0,
            "color": "red",
            "goal": "Memecah Dataset Frozen Final menjadi Train, Validation, dan Test per <code>sesi_foto</code> tanpa 1 pun foto kembar atau sesi bocor.",
            "bullets": (
                '<li><span class="ho-sub-tag red"># TODO 3</span><span>Periksa irisan <code>sha256</code> DAN irisan <code>sesi_foto</code> antara Train, Val, dan Test (keduanya wajib <code>0</code>!).</span></li>'
                '<li><span class="ho-sub-tag red">Jalankan</span><span>Cetak jumlah foto per kelas dan komposisi <em>Polos vs Ramai</em> di ketiga split.</span></li>'
                '<li><span class="ho-sub-tag red">Verifikasi</span><span>Simpan <code>split_log_p05.csv</code> agar split <code>SEED=42</code> bisa diulang kapan saja.</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 15–17): Peran 3 Split &amp; Anti-Leakage Group Split",
            "check": f"<code>hash_overlap == 0</code> &middot; <code>sesi_overlap == 0</code> &middot; Train={sp['train']['total']}, Val={sp['val']['total']}, Test={sp['test']['total']}.",
            "callout": "<strong>Kunci Validitas:</strong> Baik Val maupun Test dipastikan memiliki foto <em>Polos</em> dan <em>Ramai</em> sekaligus!",
            "code": (
                "# TODO 3: Audit bebas data leakage antar Train, Val & Test\n"
                "hash_overlap = len(h_tr & h_va) + len(h_tr & h_te) + len(h_va & h_te)\n"
                "sesi_overlap = len(s_tr & s_va) + len(s_tr & s_te) + len(s_va & s_te)\n"
                "assert hash_overlap == 0 and sesi_overlap == 0\n"
                "tampilkan_distribusi_split(df_sp)"
            ),
            "img": "assets/P05/ho_step2_split_dist.png",
            "cap": f"Output nyata Langkah 2: Train ({sp['train']['total']}), Val ({sp['val']['total']}), Test ({sp['test']['total']}) dengan 0 leakage.",
        },
        {
            "num": 3,
            "stage": "Langkah 3",
            "title": "Model Training + Callbacks &amp; Seleksi Val",
            "mins": 10.0,
            "color": "yellow",
            "goal": "Melatih 5 konfigurasi CNN memakai <code>EarlyStopping</code> &amp; <code>ReduceLROnPlateau</code>, lalu memilih pemenang murni di Validation Set.",
            "bullets": (
                '<li><span class="ho-sub-tag yellow"># TODO 4</span><span>Pasang callback <code>EarlyStopping(monitor="val_loss", patience=8, restore_best_weights=True)</code>.</span></li>'
                '<li><span class="ho-sub-tag yellow"># TODO 5</span><span>Bandingkan <code>val_acc</code> seluruh kandidat CNN (<em>Parameters</em> &amp; <code>LR</code>) untuk memilih <code>model_pemenang</code>.</span></li>'
                '<li><span class="ho-sub-tag yellow">Jalankan</span><span>Plot kurva Loss &amp; Akurasi kandidat CNN beserta titik <em>Best Checkpoint</em>.</span></li>'
            ),
            "theory": "Sesuai Bab 1–2 (Slide 12, 18–20): Seleksi Parameters/Hyperparams &amp; Callbacks",
            "check": f"<code>EarlyStopping</code> aktif &middot; Pemenang Val = <code>{win['label']}</code> ({win['val_acc']}%).",
            "callout": "<strong>Disiplin Ketat:</strong> Sampai akhir Langkah 3 ini, variabel <code>x_test</code> belum pernah disentuh sama sekali!",
            "code": (
                "# TODO 4 & 5: Callbacks + Seleksi Pemenang CNN di Validation\n"
                "cb_stop = tf.keras.callbacks.EarlyStopping(\n"
                "    monitor='val_loss', patience=8, restore_best_weights=True\n"
                ")\n"
                "model_pemenang = max(kandidat, key=lambda x: x[1])[0]"
            ),
            "img": "assets/P05/ho_step3_training_curves.png",
            "cap": f"Output nyata Langkah 3: Kurva Train vs Val {win['label']} (Best Checkpoint Ep 6 = {win['val_acc']}%, zona overfit pasca Ep 6).",
        },
        {
            "num": 4,
            "stage": "Langkah 4",
            "title": "Buka Test Vault 1&times; &amp; Confusion Matrix",
            "mins": 10.0,
            "color": "green",
            "goal": "Mengevaluasi model CNN pemenang <strong>SATU KALI</strong> pada Test Set yang terkunci dan menggambar Confusion Matrix <code>5&times;5</code>.",
            "bullets": (
                '<li><span class="ho-sub-tag green"># TODO 6</span><span>Prediksi <code>x_test</code> satu kali, ambil indeks kelas tertinggi dengan <code>np.argmax(..., axis=1)</code>, &amp; bangun matriks <code>5&times;5</code>.</span></li>'
                '<li><span class="ho-sub-tag green">Jalankan</span><span>Plot heatmap Confusion Matrix lengkap dengan angka per sel.</span></li>'
                '<li><span class="ho-sub-tag green">Amati</span><span>Catat tokoh mana yang mulai akurat (<em>Christoph/Olaf</em>) dan mana yang masih <code>0</code> (<em>Elsa/Sven</em>).</span></li>'
            ),
            "theory": "Sesuai Bab 2–3 (Slide 20, 23, 25): Buka Test Vault 1&times;, TP/FP/FN &amp; Matrix",
            "check": f"<code>assert cm.shape == (5, 5)</code> &amp; <code>cm.sum() == {sp['test']['total']}</code> lolos &middot; Diagonal benar = {cm_diag_cnt} foto ({ev_all['accuracy']}%).",
            "callout": "<strong>Momen Aha:</strong> Satu gambar heatmap <code>5&times;5</code> langsung membongkar tokoh mana yang tertukar tanpa bisa disembunyikan oleh rata-rata Accuracy!",
            "code": (
                "# TODO 6: Prediksi 1x pada Test Set + Confusion Matrix 5x5\n"
                "probs_test = model_pemenang.predict(x_test, verbose=0)\n"
                "y_pred = np.argmax(probs_test, axis=1)\n"
                "cm = hitung_confusion_matrix(y_test, y_pred, len(CLASS_NAMES))\n"
                "assert cm.shape == (5, 5) and cm.sum() == len(y_test)"
            ),
            "img": "assets/P05/ho_step4_confusion_matrix.png",
            "cap": f"Output nyata Langkah 4: Confusion Matrix {sp['test']['total']} foto Test Set (Accuracy = {ev_all['accuracy']}%).",
        },
        {
            "num": 5,
            "stage": "Langkah 5",
            "title": "Hitung Accuracy, Precision, Recall &amp; F1-Score",
            "mins": 9.0,
            "color": "blue",
            "goal": "Menghitung <code>TP, FP, FN</code> tiap kelas lalu memverifikasi rumus <code>Accuracy, Precision, Recall, F1-Score</code> dan <em>Macro Average</em>.",
            "bullets": (
                '<li><span class="ho-sub-tag"># TODO 7</span><span>Hitung <code>precision = tp/(tp+fp)</code>, <code>recall = tp/(tp+fn)</code>, dan <code>f1 = 2*p*r/(p+r)</code> untuk kelas <strong>Christoph</strong> &amp; semua tokoh.</span></li>'
                '<li><span class="ho-sub-tag">Jalankan</span><span>Cetak tabel <em>Classification Report</em> lengkap beserta <code>Macro Avg</code> dan <code>Weighted Avg</code>.</span></li>'
                '<li><span class="ho-sub-tag">Amati</span><span>Plot grafik batang berdampingan Precision, Recall, dan F1 per karakter!</span></li>'
            ),
            "theory": "Sesuai Bab 3 (Slide 26–28): Rumus Precision, Recall, F1 &amp; Macro/Weighted",
            "check": f"<code>assert</code> metrik Christoph lolos (P={chr_m['precision']}%, R={chr_m['recall']}%, F1={chr_m['f1_score']}%) &middot; Macro F1 = <code>{ev_all['f1_macro']}%</code>.",
            "callout": f"<strong>Cek Intuitif:</strong> Perhatikan <em>Olaf</em> (Recall {olaf_m['recall']}% tinggi, Precision {olaf_m['precision']}% rendah) vs <em>Christoph</em> (P={chr_m['precision']}%, R={chr_m['recall']}%)!",
            "code": (
                "# TODO 7: Hitung Precision, Recall & F1 per kelas dari CM\n"
                "precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0\n"
                "recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0\n"
                "f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0\n"
                "tampilkan_laporan_prf1(df_report)"
            ),
            "img": "assets/P05/ho_step5_prf1_bars.png",
            "cap": f"Output nyata Langkah 5: Grafik Precision, Recall & F1-Score 5 tokoh (Macro F1 = {ev_all['f1_macro']}%).",
        },
        {
            "num": 6,
            "stage": "Langkah 6",
            "title": "Audit Polos vs Ramai &amp; Ekspor Laporan CSV",
            "mins": 9.0,
            "color": "green",
            "goal": "Memecah evaluasi Test Set menjadi <strong>Polos vs Ramai</strong>, mengekspor tabel ke <code>results/</code>, &amp; merumuskan kesimpulan eksperimen.",
            "bullets": (
                '<li><span class="ho-sub-tag green"># TODO 8</span><span>Hitung terpisah metrik pada <code>mask_polos</code> dan <code>mask_ramai</code>, lalu simpan laporan ke <code>results/p05_eval_report.csv</code>.</span></li>'
                '<li><span class="ho-sub-tag green">Jalankan</span><span>Plot grafik pembanding <code>Polos vs Ramai</code> untuk melihat besar gap performa CNN biasa.</span></li>'
                '<li><span class="ho-sub-tag green">Refleksi</span><span>Tulis 1 paragraf kesimpulan: pengaruh <code>Parameters/LR</code>, skor Test, &amp; temuan gap <em>Polos vs Ramai</em>.</span></li>'
            ),
            "theory": "Sesuai Bab 3 (Slide 29–30): Evaluasi Polos vs Ramai &amp; Rangkaian End-to-End",
            "check": f"File <code>results/p05_eval_report.csv</code> tersimpan &middot; Gap Polos ({ev_pol['accuracy']}%) vs Ramai ({ev_ram['accuracy']}%) tercatat.",
            "callout": f"<strong>Bekal P06:</strong> Gap <code>{ev['polos_ramai_gap_pp']} pp</code> pada latar ramai menjadi alasan ilmiah utama penggunaan <strong>Data Augmentation</strong> di P06!",
            "code": (
                "# TODO 8: Audit Polos vs Ramai & simpan hasil ke results/\n"
                "lap_polos = evaluasi_subset(y_test[mask_polos], y_pred[mask_polos])\n"
                "lap_ramai = evaluasi_subset(y_test[mask_ramai], y_pred[mask_ramai])\n"
                "csv_out = RESULTS_DIR / 'p05_eval_report.csv'\n"
                "df_report.to_csv(csv_out, index=False); assert csv_out.exists()"
            ),
            "img": "assets/P05/ho_step6_polos_ramai.png",
            "cap": f"Output nyata Langkah 6: Polos ({ev_pol['accuracy']}%) vs Ramai ({ev_ram['accuracy']}%) pada Test Set.",
        },
    ]

    for st in ho_steps:
        slides.append(
            make_handson_step_slide(
                step_num=st["num"],
                step_labels=step_labels,
                stage_badge=st["stage"],
                title=st["title"],
                kicker=f"HANDS-ON LANGKAH {st['num']}/6 &middot; VISUAL-FIRST NOTEBOOK",
                notebook_name=nb_name,
                goal_html=st["goal"],
                bullets_html=st["bullets"],
                code_snippet=st["code"],
                callout_html=st["callout"],
                color=st["color"],
                footer_label=footer,
                notes=f"Alokasi waktu: {st['mins']} menit. Pandu peserta mengerjakan Hands-On {st['stage']} ({st['title']}) hingga assert lolos dan grafik muncul.",
                theory_ref=st["theory"],
                output_img=st["img"],
                output_caption=st["cap"],
                checklist_html=st["check"],
                session_badge="P05 NOTEBOOK",
                output_badge="● OUTPUT VISUAL NYATA (DATASET FROZEN FINAL)",
            )
        )

    # =========================================================================
    # S47 · 3 POIN UTAMA HARI INI (WHITE GOOGLE I/O · 2.0m)
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P05",
            kicker="RANGKUMAN SESI &middot; P05 SELECTION, TRAINING &amp; EVALUATION CNN",
            title_html='3 Poin Utama <span class="hl-green">Hari Ini</span>',
            pillars=[
                {
                    "bar": "blue",
                    "pill_cls": "blue",
                    "badge": "BAB 1 · PARAMETERS & HYPERPARAMETERS",
                    "title": "Pilih Kapasitas &amp; Setelan CNN yang Pas",
                    "bullets": [
                        "<strong>Parameters</strong> (<code>Weights &amp; Bias</code>) dipelajari mesin; <strong>Hyperparameters</strong> (filter, <code>LR</code>, <code>Head</code>) kita setel.",
                        f"Pada {sp['train']['total']} foto latih, <code>{win['label']}</code> (<strong>{win['val_acc']}%</strong> Val, <code>{win_c['size_mb']} MB</code>) mengalahkan <code>CNN Kecil</code> (<code>{kcl['val_acc']}%</code>), <code>LR=1e-2</code> (<code>{bad_lr['val_acc']}%</code>), &amp; <code>CNN Raksasa</code> (<code>{rks['val_acc']}%</code>).",
                        "Semua seleksi diputuskan murni di <strong>Validation Set</strong>!",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8;">Adu Params &amp; LR &rarr; Pilih di Val &rarr; Tie-break Hemat</span>',
                    "foot_cls": "blue",
                    "foot_html": "<strong>Kunci:</strong> Jangan pilih model dengan melihat Test Set!",
                },
                {
                    "bar": "red",
                    "pill_cls": "red",
                    "badge": "BAB 2 · MODEL TRAINING",
                    "title": "Train / Val / Test Bebas Leakage",
                    "bullets": [
                        f"Wajib <strong>Stratified Group Split</strong> per <code>sesi_foto</code> + cek hash (<code>{leak['hash_overlap']}</code> bocor).",
                        f"Pembagian nyata: Train <code>{sp['train']['total']}</code>, Val <code>{sp['val']['total']}</code>, Test <code>{sp['test']['total']}</code> (semua berisi Polos &amp; Ramai).",
                        "Kawal training dengan <code>EarlyStopping</code>, <code>ModelCheckpoint</code>, &amp; <code>ReduceLROnPlateau</code>.",
                    ],
                    "strip_html": f'<span style="font-family:var(--font-code); font-size:9.8px; color:#C5221F;">Train ({sp["train"]["total"]}) | Val ({sp["val"]["total"]}) | Test Vault ({sp["test"]["total"]})</span>',
                    "foot_cls": "red",
                    "foot_html": "<strong>Kunci:</strong> Test Set hanya boleh dibuka <strong>1&times; saja</strong> di akhir!",
                },
                {
                    "bar": "green",
                    "pill_cls": "green",
                    "badge": "BAB 3 · MODEL EVALUATION",
                    "title": "Ukur Jujur Pakai Matrix, P, R &amp; F1",
                    "bullets": [
                        f"<strong>Accuracy</strong> saja menipu (<em>{weak_cmp['label']}</em> dapat {weak_cmp['test_acc']}% padahal Macro F1 hanya <code>{weak_cmp['test_f1_macro']}%</code>!).",
                        f"Baca <strong>Confusion Matrix 5&times;5</strong>: Test Acc = <code>{ev_all['accuracy']}%</code>, Macro F1 = <code>{ev_all['f1_macro']}%</code>.",
                        f"Audit kondisi mengungkap gap tajam: <strong>Polos {ev_pol['accuracy']}%</strong> vs <strong>Ramai {ev_ram['accuracy']}%</strong>!",
                    ],
                    "strip_html": f'<span style="font-family:var(--font-code); font-size:9.8px; color:#137333;">Acc {ev_all["accuracy"]}% | Macro F1 {ev_all["f1_macro"]}% | Gap {ev["polos_ramai_gap_pp"]}pp</span>',
                    "foot_cls": "green",
                    "foot_html": "<strong>Output:</strong> <code>results/p05_eval_report.csv</code> &amp; <code>p05_model_selection.csv</code>.",
                },
            ],
            banner_left_html="<strong>Kembali kapan saja:</strong> Kamus 12 Istilah (<strong>Slide 38</strong>) &middot; 12 Referensi Materi (<strong>Slide 39–40</strong>) &middot; Hasil di <code>results/</code>.",
            banner_quote="&ldquo;Model CNN terbaik bukan yang paling besar parameternya &mdash; melainkan yang lolos seleksi Validation jujur dan kuat di Precision, Recall, serta F1.&rdquo;",
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Rangkum 3 pilar inti P05 sebelum slide penutup.",
        )
    )

    # =========================================================================
    # S48 · CLOSING & KEY QUOTE (WHITE GOOGLE I/O · 1.0m)
    # =========================================================================
    slides.append(
        make_closing_slide(
            session_id="P05",
            status_badge="&#10003; Selection, Training &amp; Evaluation CNN Tuntas!",
            headline_html='Atur <span class="hl-blue">Parameters &amp; Hyperparameters</span> CNN secara cermat, latih di split <span class="hl-red">bebas leakage</span>, lalu ukur jujur lewat <span class="hl-green">Precision, Recall, dan F1-Score</span>.',
            subtext_html=(
                f'Eksperimen CNN biasa hari ini memberi tolok ukur jujur: performa jauh lebih baik di foto polos (<strong>{ev_pol["accuracy"]}%</strong>) namun masih jatuh di latar ramai (<strong>{ev_ram["accuracy"]}%</strong>). '
                f'Di pertemuan berikutnya (<strong style="color:#1A73E8;">P06 — Data Pipeline &amp; Augmentation</strong>), kita akan memperkaya variasi data latih agar latar ramai bisa ditaklukkan!'
                f'<div style="display:flex; flex-wrap:wrap; justify-content:center; gap:8px; margin-top:16px;">'
                f'<span class="pill blue">Split {sp["train"]["total"]}/{sp["val"]["total"]}/{sp["test"]["total"]} (0 Leakage)</span>'
                f'<span class="pill green">Val Pemenang: {win["label"]} ({win["val_acc"]}%)</span>'
                f'<span class="pill red">Target P06: Naikkan Ramai dari {ev_ram["accuracy"]}%</span>'
                f'</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Apresiasi ketuntasan praktik Selection, Training, dan Evaluation CNN P05 serta sambungkan motivasi ke P06.",
        )
    )

    return slides
