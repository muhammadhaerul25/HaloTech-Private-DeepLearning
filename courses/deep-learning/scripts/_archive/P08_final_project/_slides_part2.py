"""Slides 24–43 (Bagian 3 CRISP-DM Fase 6 Deployment + Bagian 4 Penutup, Kamus, 3 Pilar, Closing & Referensi)
for P08 Final Project.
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
    make_references_slide,
    make_summary_3pillars_slide,
)
from _slides_part1 import _fmt_int, _head  # noqa: E402


def build_part2_slides(d: dict, footer: str) -> list[str]:
    ftr = f'<div class="slide-footer"><span>{footer}</span><span>__NUM__</span></div>'

    ts = d["test_summary"]
    es = d["error_summary"]
    bench = d["benchmark"]
    guard = d["guardrail"]
    ic = d["input_contract"]
    rmap = d["report_map"]
    zip_mb = d["deploy_zip_mb"]
    gc_layer = es["gradcam_target_layer"]

    slides: list[str] = []

    # =========================================================================
    # S24 · PEMBATAS BAB 3: CRISP-DM FASE 6 — MODEL DEPLOYMENT [2.0m]
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-green",
            kicker="BAGIAN 3 &middot; CRISP-DM FASE 6 DARI 6 (STEP 4 S.D. STEP 6)",
            title="Model Deployment",
            description=f"Membawa {d['model_name']} ({d['model_size_mb']} MB · {bench['predict_only_mean_ms']} ms/foto) keluar dari notebook menjadi pipeline inferensi bebas skew, guardrail keyakinan, &amp; aplikasi web Gradio!",
            chips=[
                ("1", "Inference &amp; Guardrail (Sel 17–19)", "Cegah Training-Serving Skew, kurva Threshold &amp; benchmark ms"),
                ("2", "Demo &amp; Web Gradio (Sel 21–23)", "Uji foto baru (+HP Colab) &amp; ekspor app_gradio.py siap deploy"),
                ("3", "Laporan &amp; Mock Defense (Sel 25–29)", "Peta artefak P06–P08, monitoring drift &amp; 6 soal penguji"),
            ],
            footer_label=footer,
            data_title="Bagian 3 — CRISP-DM Fase 6: Model Deployment",
            notes="Alokasi waktu: 2.0 menit. Pembatas masuk Bagian 3: CRISP-DM Fase 6 Model Deployment (Step 4 hingga Step 6).",
        )
    )

    # =========================================================================
    # S25 · KONSEP: APA ITU MODEL DEPLOYMENT? (4 POLA NYATA) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konsep: 4 Pola Model Deployment" data-notes="Alokasi waktu: 2.5 menit. Mengenalkan 4 pola deployment model Deep Learning di industri (Batch Script, Demo Web Gradio, REST API, dan Edge/Mobile) beserta alasan memilih Pipeline + Gradio." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; KONSEP MODEL DEPLOYMENT", 'Dari Notebook ke Pengguna: <span class="hl-green">4 Pola Model Deployment</span>', "PILIH YANG TEPAT")}</div>
      <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:11px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-blue" style="padding:12px; border:1.5px solid #4285F4; justify-content:space-between; gap:7px;">
          <span class="pill blue" style="font-size:9.5px; align-self:flex-start;">1. BATCH SCRIPT</span>
          <div class="illus-box" style="height:112px;"><img src="assets/P08/s25_c1.jpg" alt="Batch Script" style="max-height:100px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:13.8px; color:#1A73E8; margin:0 0 4px;">Proses Folder Sekaligus</h3>
            <p style="font-size:10.8px; line-height:1.46;">Baca ratusan foto dari folder &rarr; simpan hasil prediksi ke CSV otomatis.</p>
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:7px; padding:5px 8px; font-size:9.8px; color:#1A73E8; font-weight:700;">Cocok: sortir katalog offline.</div>
        </div>
        <div class="card tint-green" style="padding:12px; border:2.4px solid #34A853; justify-content:space-between; gap:7px;">
          <span class="pill green" style="font-size:9.5px; align-self:flex-start;">&#9733; 2. WEB GRADIO</span>
          <div class="illus-box" style="height:112px;"><img src="assets/P08/s25_c2.jpg" alt="Web Demo Gradio" style="max-height:100px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:13.8px; color:#137333; margin:0 0 4px;">Aplikasi Web Interaktif</h3>
            <p style="font-size:10.8px; line-height:1.46;">Unggah foto HP di browser &rarr; lihat Top-5, Guardrail, &amp; Grad-CAM &lt;1 dtk!</p>
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:5px 8px; font-size:9.8px; color:#137333; font-weight:700;">PILIHAN KITA: Colab &amp; HF Spaces!</div>
        </div>
        <div class="card tint-yellow" style="padding:12px; border:1.5px solid #FBBC04; justify-content:space-between; gap:7px;">
          <span class="pill yellow" style="font-size:9.5px; align-self:flex-start;">3. REST API</span>
          <div class="illus-box" style="height:112px;"><img src="assets/P08/s25_c3.jpg" alt="Cloud REST API" style="max-height:100px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:13.8px; color:#B06000; margin:0 0 4px;">Backend Server (FastAPI)</h3>
            <p style="font-size:10.8px; line-height:1.46;">Endpoint <code>POST /predict</code> agar aplikasi web/mobile perusahaan bisa memanggil model.</p>
          </div>
          <div style="background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:5px 8px; font-size:9.8px; color:#B06000; font-weight:700;">Cocok: integrasi skala besar.</div>
        </div>
        <div class="card tint-red" style="padding:12px; border:1.5px solid #EA4335; justify-content:space-between; gap:7px;">
          <span class="pill red" style="font-size:9.5px; align-self:flex-start;">4. EDGE / MOBILE</span>
          <div class="illus-box" style="height:112px;"><img src="assets/P08/s25_c4.jpg" alt="Edge Mobile AI" style="max-height:100px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:13.8px; color:#C5221F; margin:0 0 4px;">Jalan Offline di HP</h3>
            <p style="font-size:10.8px; line-height:1.46;">Konversi TFLite agar model berjalan langsung di kamera/ponsel tanpa internet.</p>
          </div>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:7px; padding:5px 8px; font-size:9.8px; color:#C5221F; font-weight:700;">Model 1.19 MB ramah edge!</div>
        </div>
      </div>
      <div class="callout green" style="margin-top:9px; font-size:11.3px; padding:8px 13px;">
        <strong>Prinsip Rapi:</strong> Pisahkan mesin di <code>inference_utils.py</code> dan tampilan di <code>app_gradio.py</code> agar kelak mudah dipindah ke REST API atau Batch Script!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S26 · KONSEP: MUSUH #1 DEPLOYMENT — TRAINING-SERVING SKEW [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Konsep: Musuh #1 — Training-Serving Skew" data-notes="Alokasi waktu: 3.5 menit. Menjelaskan Training-Serving Skew dengan bukti eksperimen nyata pada model_final.keras dan video perbaikan otomatis inference_utils.py." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; BUKTI NYATA &amp; VIDEO PERBAIKAN", 'Musuh #1 Deployment: <span class="hl-red">Training-Serving Skew</span>', "UJI LIVE MODEL")}</div>
      <div class="card" style="padding:8px 10px; margin-top:8px; justify-content:center; align-items:center;">
        <img src="assets/P08/s26_skew_gallery.png" alt="Galeri Bencana Training-Serving Skew Nyata" style="width:100%; max-height:186px; object-fit:contain;"/>
      </div>
      <div style="display:grid; grid-template-columns:1.28fr 0.72fr; gap:12px; flex:1; min-height:0; margin-top:8px;">
        <div class="card" style="padding:7px 9px; border:1.6px solid #34A853; justify-content:center; align-items:center;">
          <div class="vid-wrap" style="max-height:178px; cursor:pointer;" title="Klik video untuk Pause / Play">
            <video class="vid-live" src="assets/P08/vid_s26_skew_fix.webm" poster="assets/P08/vid_s26_poster.png" autoplay loop muted playsinline onclick="this.paused?this.play():this.pause()" style="max-height:176px;"></video>
            <img class="vid-print-poster" src="assets/P08/vid_s26_poster.png" alt="Simulasi Perbaikan Skew" style="max-height:176px;"/>
          </div>
        </div>
        <div class="card tint-green" style="padding:11px 13px; border:1.8px solid #34A853; justify-content:center; gap:6px;">
          <span class="pill green" style="align-self:flex-start; font-size:9.5px;">&#10003; KUNCI 0 SKEW (SEL 17)</span>
          <div style="font-size:10.9px; line-height:1.48; color:#202124;">
            <strong>1.</strong> <code>exif_transpose()</code> &rarr; tegak otomatis.<br/>
            <strong>2.</strong> <code>Letterbox 512&times;512</code> pad <code>215</code> &rarr; proporsi utuh.<br/>
            <strong>3.</strong> Input <code>0..255</code> (jangan dobel <code>/255</code>!).<br/>
            <span style="color:#137333; font-weight:700;">Teruji 10/10 kelas identik P07 (selisih {ic['training_serving_skew_verified_diff_pct']}%)!</span>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S27 · STEP 4.1 ARSITEKTUR inference_utils.py (SEL 17) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 4.1: Arsitektur inference_utils.py" data-notes="Alokasi waktu: 3.0 menit. Step 4.1 pada Sel 17: menelusuri 5 tahapan di dalam modul produksi inference_utils.py dari foto mentah kamera HP hingga respons JSON + Grad-CAM." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; STEP 4.1 PIPELINE INFERENSI PRODUKSI", 'Arsitektur Modul <span class="hl-green"><code>inference_utils.py</code></span> (5 Tahap Visual)', "SEL 17 · 10/10 IDENTIK")}</div>
      <div style="display:grid; grid-template-columns:1fr 22px 1fr 22px 1fr 22px 1fr 22px 1fr; align-items:stretch; gap:4px; flex:1; min-height:0; margin-top:11px;">
        <div class="card tint-blue" style="padding:10px; border:1.8px solid #4285F4; justify-content:space-between; text-align:center;">
          <span class="pill blue" style="font-size:9.2px;">1. FOTO MENTAH</span>
          <img src="assets/P08/cover_orig.jpg" alt="Foto Mentah" style="width:94px; height:94px; object-fit:cover; border-radius:9px; margin:0 auto; border:2px solid #4285F4;"/>
          <div style="font-size:10.3px; line-height:1.4;">JPG / PNG / Kamera HP bebas rasio</div>
        </div>
        <div style="display:flex; align-items:center; justify-content:center; font-size:18px; font-weight:800; color:#5F6368;">&rarr;</div>
        <div class="card tint-green" style="padding:10px; border:1.8px solid #34A853; justify-content:space-between; text-align:center;">
          <span class="pill green" style="font-size:9.2px;">2. PREPROCESS</span>
          <img src="assets/P08/s34_qa_skew_ok.jpg" alt="Letterbox 512" style="width:94px; height:94px; object-fit:cover; border-radius:9px; margin:0 auto; border:2px solid #34A853;"/>
          <div style="font-size:10.3px; line-height:1.4;"><code>exif_transpose</code> + Letterbox <code>512&times;512</code></div>
        </div>
        <div style="display:flex; align-items:center; justify-content:center; font-size:18px; font-weight:800; color:#5F6368;">&rarr;</div>
        <div class="card" style="padding:10px; background:#202124; color:#FFF; border:1.8px solid #202124; justify-content:space-between; text-align:center;">
          <span class="pill dark" style="background:#3C4043; font-size:9.2px;">3. MODEL CNN</span>
          <img src="assets/P08/s40_p07.jpg" alt="Model C2" style="width:100%; height:94px; object-fit:cover; border-radius:9px; border:2px solid #8AB4F8;"/>
          <div style="font-size:10.3px; color:#E8EAED; line-height:1.4;"><code>model_final.keras</code><br/><span style="color:#FBBC04; font-family:var(--font-code);">{bench['predict_only_mean_ms']} ms CPU</span></div>
        </div>
        <div style="display:flex; align-items:center; justify-content:center; font-size:18px; font-weight:800; color:#5F6368;">&rarr;</div>
        <div class="card tint-yellow" style="padding:10px; border:1.8px solid #FBBC04; justify-content:space-between; text-align:center;">
          <span class="pill yellow" style="font-size:9.2px;">4. GUARDRAIL</span>
          <div style="width:94px; height:94px; margin:0 auto; border-radius:12px; background:#FFF; border:2px solid #FBBC04; display:flex; flex-direction:column; align-items:center; justify-content:center;">
            <strong style="font-family:var(--font-code); font-size:20px; color:#B06000;">&ge;50%</strong>
            <span style="font-size:9px; font-weight:700; color:#137333;">YAKIN</span>
            <span style="font-size:9px; font-weight:700; color:#C5221F;">&lt;50% RAGU</span>
          </div>
          <div style="font-size:10.3px; line-height:1.4;">Cegat otomatis tebakan ragu!</div>
        </div>
        <div style="display:flex; align-items:center; justify-content:center; font-size:18px; font-weight:800; color:#5F6368;">&rarr;</div>
        <div class="card tint-red" style="padding:10px; border:1.8px solid #EA4335; justify-content:space-between; text-align:center;">
          <span class="pill red" style="font-size:9.2px;">5. OUTPUT UI</span>
          <img src="assets/P08/cover_gc.jpg" alt="Overlay Grad-CAM" style="width:94px; height:94px; object-fit:cover; border-radius:9px; margin:0 auto; border:2px solid #EA4335;"/>
          <div style="font-size:10.3px; line-height:1.4;">Top-3, Status, Grad-CAM &amp; ms</div>
        </div>
      </div>
      <div class="callout" style="margin-top:10px; font-size:11.3px; padding:8px 13px;">
        <strong>Hasil Uji Anti-Skew (Sel 17):</strong> Pada 10 foto Test, <code>inference_utils.py</code> menghasilkan <strong>10/10 kelas prediksi identik</strong> dengan <code>04_test_predictions.csv</code> (selisih maks <code>{ic['training_serving_skew_verified_diff_pct']}%</code> karena decoder JPEG Pillow vs TensorFlow).
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S28 · STEP 4.2 SIMULATOR CONFIDENCE THRESHOLD (INTERAKTIF, SEL 18) [4.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" id="sim-th-slide" data-title="Step 4.2: Simulator Confidence Threshold (Interaktif)" data-notes="Alokasi waktu: 4.0 menit. Step 4.2 pada Sel 18: simulator interaktif trade-off Confidence Threshold (30% sampai 80%) pada 40 foto uji nyata — menunjukkan kenaikan Accuracy dari 37.5% ke 54.5% (threshold 50%) hingga 100% (threshold 60%)." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; STEP 4.2 GUARDRAIL PRODUKSI (INTERAKTIF)", 'Simulator <span class="hl-green">Confidence Threshold</span>: Accuracy vs Coverage', "SEL 18 · GESER SLIDER")}</div>
      <div class="card" style="padding:12px 16px; flex:1; min-height:0; margin-top:9px; justify-content:space-between; gap:8px;">
        <div style="display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; background:#F8F9FA; border:1px solid #DADCE0; border-radius:10px; padding:7px 12px;">
          <div style="display:flex; align-items:center; gap:10px; flex:1; min-width:250px;">
            <strong id="th-val-lbl" style="font-family:var(--font-code); font-size:12px; color:#C5221F; white-space:nowrap;">Ambang Yakin: 50%</strong>
            <input id="th-slider" type="range" min="0" max="{len(bench['threshold_curve'])-1}" value="4" oninput="setP08ThIdx(this.value)" style="flex:1; accent-color:#137333; cursor:pointer;"/>
          </div>
          <div style="display:flex; gap:6px;">
            <button type="button" class="btn-ui outline" style="padding:4px 9px; font-size:10.5px;" onclick="setP08ThIdx(0)">Longgar (30%)</button>
            <button type="button" class="btn-ui green" style="padding:4px 9px; font-size:10.5px;" onclick="setP08ThIdx(4)">Standar (50%) &#9733;</button>
            <button type="button" class="btn-ui outline" style="padding:4px 9px; font-size:10.5px;" onclick="setP08ThIdx(6)">Ketat (60%)</button>
          </div>
        </div>
        <div style="display:flex; justify-content:center; align-items:center;">
          <svg id="th-svg" viewBox="0 0 820 200" style="width:100%; max-height:212px;"></svg>
        </div>
        <div id="th-kpi-row" style="display:grid; grid-template-columns:repeat(3,1fr); gap:10px;"></div>
        <div id="th-tip-box" style="background:#E6F4EA; border-left:4px solid #34A853; border-radius:0 9px 9px 0; padding:8px 12px; font-size:11.2px; color:#202124;"></div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S29 · STEP 4.3 BENCHMARK PRODUKSI: UKURAN & LATENCY (SEL 19) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 4.3: Benchmark Ukuran &amp; Kecepatan Inferensi" data-notes="Alokasi waktu: 2.5 menit. Step 4.3 pada Sel 19: menyajikan hasil benchmark produksi nyata model_final.keras pada CPU (ukuran 1.19 MB, latency 37.4 ms per foto, 96.1 ms dengan Grad-CAM)." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; STEP 4.3 PROFIL KECEPATAN", 'Benchmark Produksi: <span class="hl-blue">Ukuran Model</span> &amp; <span class="hl-green">Kecepatan Inferensi</span>', "SEL 19 · 06_deployment_benchmark.json")}</div>
      <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:10px; margin-top:9px;">
        <div class="card tint-blue" style="padding:10px 12px; border:1.6px solid #4285F4; text-align:center; justify-content:center; gap:2px;">
          <div style="font-size:9.5px; font-weight:700; color:#1A73E8;">UKURAN .KERAS</div>
          <div style="font-family:var(--font-code); font-size:21px; font-weight:700; color:#1A73E8;">{bench['model_size_mb']} MB</div>
          <div style="font-size:9.8px; color:#3C4043;">{_fmt_int(bench['params'])} params</div>
        </div>
        <div class="card tint-green" style="padding:10px 12px; border:1.6px solid #34A853; text-align:center; justify-content:center; gap:2px;">
          <div style="font-size:9.5px; font-weight:700; color:#137333;">INFERENSI CPU</div>
          <div style="font-family:var(--font-code); font-size:21px; font-weight:700; color:#137333;">{bench['predict_only_mean_ms']} ms</div>
          <div style="font-size:9.8px; color:#3C4043;">P95: {bench['predict_only_p95_ms']} ms</div>
        </div>
        <div class="card tint-yellow" style="padding:10px 12px; border:1.6px solid #FBBC04; text-align:center; justify-content:center; gap:2px;">
          <div style="font-size:9.5px; font-weight:700; color:#B06000;">+ GRAD-CAM</div>
          <div style="font-family:var(--font-code); font-size:21px; font-weight:700; color:#B06000;">{bench['predict_plus_gradcam_mean_ms']} ms</div>
          <div style="font-size:9.8px; color:#3C4043;">P95: {bench['predict_plus_gradcam_p95_ms']} ms</div>
        </div>
        <div class="card" style="padding:10px 12px; border:1.6px solid #202124; background:#202124; color:#FFF; text-align:center; justify-content:center; gap:2px;">
          <div style="font-size:9.5px; font-weight:700; color:#8AB4F8;">THROUGHPUT</div>
          <div style="font-family:var(--font-code); font-size:21px; font-weight:700; color:#81C995;">~{bench['throughput_img_per_sec']}</div>
          <div style="font-size:9.8px; color:#E8EAED;">foto/detik (CPU!)</div>
        </div>
      </div>
      <div class="card" style="padding:8px 10px; flex:1; min-height:0; margin-top:9px; justify-content:center; align-items:center;">
        <img src="assets/P08/s29_benchmark_chart.png" alt="Grafik Perbandingan Ukuran C2 vs C5 dan Latency vs Kedipan Mata" style="width:100%; max-height:230px; object-fit:contain;"/>
      </div>
      <div class="callout green" style="margin-top:8px; font-size:11.2px; padding:7px 13px;">
        <strong>Kenapa Terasa Instan?</strong> Karena memilih <code>C2 (98K params)</code> di P07, respon CPU + Grad-CAM (<code>{bench['predict_plus_gradcam_mean_ms']} ms</code>) <strong>3&times; lebih cepat dari kedipan mata manusia (300 ms)</strong> tanpa perlu GPU!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S30 · STEP 5.1 DEMO INFERENSI 3 SKENARIO + UPLOAD FOTO HP (SEL 21) [3.0m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5.1: Demo Inferensi 3 Skenario Nyata" data-notes="Alokasi waktu: 3.0 menit. Step 5.1 pada Sel 21: memperlihatkan kartu demo inferensi pada 3 skenario nyata (Yakin & Benar, Ragu tertangkap Guardrail 50%, dan Overconfident Error) plus fitur upload foto HP baru di Colab." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; STEP 5.1 UJI INFERENSI NYATA", 'Demo Kartu Inferensi: <span class="hl-green">Yakin</span>, <span class="hl-yellow" style="color:#B06000;">Ragu (Guardrail)</span> &amp; <span class="hl-red">Overconfident</span>', "SEL 21 · +UPLOAD HP")}</div>
      <div style="display:grid; grid-template-columns:1.15fr 0.85fr; gap:14px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:9px; justify-content:center; align-items:center;">
          <img src="assets/P08/06_demo_inference_card.png" alt="Kartu Demo Inferensi 3 Skenario" style="width:100%; max-height:368px; object-fit:contain;"/>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px; justify-content:center;">
          <div class="card tint-green" style="padding:12px 15px; border:1.5px solid #34A853; gap:4px;">
            <strong style="color:#137333; font-size:12.5px;">Baris 1 · Yakin &amp; Benar</strong>
            <div style="font-size:11.3px; line-height:1.5;">Confidence tinggi di atas garis merah 50% &rarr; sistem langsung menampilkan jawaban dengan percaya diri.</div>
          </div>
          <div class="card tint-yellow" style="padding:12px 15px; border:1.5px solid #FBBC04; gap:4px;">
            <strong style="color:#B06000; font-size:12.5px;">Baris 2 · Ragu (&lt;50% Dicegat!)</strong>
            <div style="font-size:11.3px; line-height:1.5;">Skor di bawah ambang 50% &rarr; Guardrail memunculkan peringatan <strong>RAGU (PERLU VERIFIKASI MANUSIA)</strong>!</div>
          </div>
          <div class="card tint-blue" style="padding:12px 15px; border:1.5px solid #4285F4; gap:4px;">
            <strong style="color:#1A73E8; font-size:12.5px;">Coba Foto Kamera HP Sendiri di Colab!</strong>
            <div style="font-size:11.3px; line-height:1.5;">Di <code>Sel 21</code>, centang <code>UPLOAD_CUSTOM_PHOTO = True</code> untuk mengunggah foto figurin baru dari HP peserta secara langsung!</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S31 · STEP 5.2–5.3 APLIKASI WEB INTERAKTIF GRADIO (VIDEO DEMO, SEL 22–23) [3.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 5.2–5.3: Aplikasi Web Gradio (Video Demo)" data-notes="Alokasi waktu: 3.5 menit. Step 5.2 dan 5.3 pada Sel 22-23: menampilkan video simulasi tampilan asli aplikasi web Gradio (app_gradio.py) serta cara meluncurkan link publik share=True di Colab atau Hugging Face Spaces." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; STEP 5.2–5.3 VIDEO DEMO APLIKASI WEB", 'Deploy Cepat dengan <span class="hl-green">Gradio</span> (<code>app_gradio.py</code>)', "SEL 22–23 · VIDEO UI")}</div>
      <div style="display:grid; grid-template-columns:1.25fr 0.75fr; gap:12px; flex:1; min-height:0; margin-top:9px;">
        <div class="card" style="padding:8px 10px; border:1.8px solid #34A853; justify-content:center; align-items:center;">
          <div class="vid-wrap" style="max-height:368px; cursor:pointer;" title="Klik video untuk Pause / Play">
            <video class="vid-live" src="assets/P08/vid_s31_gradio_demo.webm" poster="assets/P08/vid_s31_poster.png" autoplay loop muted playsinline onclick="this.paused?this.play():this.pause()" style="max-height:362px;"></video>
            <img class="vid-print-poster" src="assets/P08/vid_s31_poster.png" alt="Demo Antarmuka Web Gradio" style="max-height:362px;"/>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:8px; justify-content:space-between;">
          <div class="card" style="padding:11px 13px; background:#202124; color:#E8EAED; justify-content:center;">
            <div style="font-family:var(--font-title); font-size:10.3px; font-weight:700; color:#81C995; margin-bottom:4px;">INTI app_gradio.py</div>
            <pre style="font-family:var(--font-code); font-size:9.2px; line-height:1.52; margin:0; color:#E8EAED;">gr.Interface(
  fn=run_demo,
  inputs=[gr.Image, gr.Slider],
  outputs=[gr.Label, gr.Image,
           gr.Markdown],
).launch(share=True)</pre>
          </div>
          <div class="card tint-green" style="flex:1; padding:10px 12px; border:1.5px solid #34A853; justify-content:center; gap:4px;">
            <span class="pill green" style="align-self:flex-start; font-size:9.3px;">1. DEMO INSTAN COLAB (SEL 23)</span>
            <div style="font-size:10.8px; line-height:1.45;">Centang <code>LAUNCH_GRADIO = True</code> &rarr; muncul URL <code>*.gradio.live</code> siap dibuka dari HP!</div>
          </div>
          <div class="card tint-blue" style="flex:1; padding:10px 12px; border:1.5px solid #4285F4; justify-content:center; gap:4px;">
            <span class="pill blue" style="align-self:flex-start; font-size:9.3px;">2. DEPLOY PERMANEN GRATIS</span>
            <div style="font-size:10.8px; line-height:1.45;">Unggah isi folder <code>p08-final-deployment/</code> ke <strong>Hugging Face Spaces</strong>!</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S32 · MONITORING, DATA DRIFT & SIKLUS BALIK CRISP-DM [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Monitoring, Data Drift &amp; Siklus CRISP-DM" data-notes="Alokasi waktu: 2.5 menit. Menjelaskan mengapa deployment bukan garis akhir: bagaimana mendeteksi Data Drift dan kapan harus memutar balik siklus CRISP-DM ke Fase 1-3." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; OPERASIONAL PASCA-DEPLOY", 'Setelah Deploy Belum Selesai: <span class="hl-red">Data Drift</span> &amp; Siklus Iterasi', "CONTINUOUS IMPROVEMENT")}</div>
      <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:13px; flex:1; min-height:0; margin-top:10px;">
        <div class="card tint-red" style="padding:12px 14px; border:1.6px solid #EA4335; justify-content:space-between; gap:7px;">
          <span class="pill red" style="align-self:flex-start; font-size:9.5px;">1. DATA DRIFT</span>
          <div class="illus-box" style="height:146px; padding:4px;"><img src="assets/P08/s32_c1.jpg" alt="Ilustrasi Data Drift" style="max-height:136px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14.2px; color:#C5221F; margin:0 0 3px;">Dunia Nyata Terus Berubah</h3>
            <p style="font-size:11px; line-height:1.46;">Foto luar ruangan, lampu neon, atau kamera HP baru yang belum ada di 8 lokasi Train.</p>
          </div>
          <div style="background:#FFF; border:1px solid #F6AEA9; border-radius:7px; padding:5px 9px; font-size:10px; color:#C5221F; font-weight:700;">Alarm dini: lonjakan status "RAGU (&lt;50%)"!</div>
        </div>
        <div class="card tint-yellow" style="padding:12px 14px; border:1.6px solid #FBBC04; justify-content:space-between; gap:7px;">
          <span class="pill yellow" style="align-self:flex-start; font-size:9.5px;">2. CLOSED-SET (KELAS BARU)</span>
          <div class="illus-box" style="height:146px; padding:4px;"><img src="assets/P08/s32_c2.jpg" alt="Ilustrasi Closed-Set Kelas Ke-6" style="max-height:136px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14.2px; color:#B06000; margin:0 0 3px;">Muncul Karakter Ke-6?</h3>
            <p style="font-size:11px; line-height:1.46;">Model 5 kelas hanya bisa memilih <code>[Anna..Sven]</code>. Guardrail menandai foto asing sebagai RAGU.</p>
          </div>
          <div style="background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:5px 9px; font-size:10px; color:#B06000; font-weight:700;">Solusi: kumpulkan foto kelas ke-6 &rarr; latih v2!</div>
        </div>
        <div class="card tint-green" style="padding:12px 14px; border:1.6px solid #34A853; justify-content:space-between; gap:7px;">
          <span class="pill green" style="align-self:flex-start; font-size:9.5px;">3. SIKLUS CRISP-DM v2</span>
          <div class="illus-box" style="height:146px; padding:4px;"><img src="assets/P08/s32_c3.jpg" alt="Ilustrasi Siklus Retraining CRISP-DM v2" style="max-height:136px;"/></div>
          <div>
            <h3 style="font-family:var(--font-title); font-size:14.2px; color:#137333; margin:0 0 3px;">Putar Kembali dengan Bukti</h3>
            <p style="font-size:11px; line-height:1.46;">Kumpulkan foto lapangan gagal, gabung Group Split baru, jalankan P1&ndash;P3 P07 &rarr; <code>model_v2.keras</code>!</p>
          </div>
          <div style="background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:5px 9px; font-size:10px; color:#137333; font-weight:700;">Siklus hidup nyata proyek AI di industri!</div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S33 · CHECKLIST 6 KESIAPAN PRODUKSI (PRODUCTION READINESS) [2.5m]
    # =========================================================================
    def _ico(path_svg: str, color: str) -> str:
        return (
            f'<div class="ico-badge" style="border-color:{color};">'
            f'<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{path_svg}</svg>'
            f'</div>'
        )

    slides.append(f"""
    <section class="slide" data-title="Checklist 6 Kesiapan Produksi" data-notes="Alokasi waktu: 2.5 menit. Merangkum 6 pilar Production Readiness sebelum model ML/DL dirilis ke pengguna nyata." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; STANDAR INDUSTRI", 'Checklist <span class="hl-green">6 Kesiapan Produksi</span> (<em>Production Readiness</em>)', "SEL 26 · MANIFEST")}</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:11px; flex:1; min-height:0; margin-top:11px;">
        <div class="card tint-blue" style="padding:11px 14px; border:1.5px solid #4285F4; flex-direction:row; align-items:center; gap:11px;">
          {_ico('<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>', '#1A73E8')}
          <div style="flex:1;">
            <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#1A73E8; font-size:12.5px;">1. Preprocessing Identik (Anti-Skew)</strong><span class="gate-pill gate-ok">&#10003; 10/10</span></div>
            <div style="font-size:11px; margin-top:3px;">EXIF + Letterbox <code>512&times;512</code> terkunci di <code>inference_utils.py</code>.</div>
          </div>
        </div>
        <div class="card tint-green" style="padding:11px 14px; border:1.5px solid #34A853; flex-direction:row; align-items:center; gap:11px;">
          {_ico('<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>', '#137333')}
          <div style="flex:1;">
            <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#137333; font-size:12.5px;">2. Ukuran &amp; Kecepatan Terukur</strong><span class="gate-pill gate-ok">&#10003; {bench['predict_only_mean_ms']} ms</span></div>
            <div style="font-size:11px; margin-top:3px;"><code>{bench['model_size_mb']} MB</code>, <code>~{bench['throughput_img_per_sec']}</code> foto/dtk di CPU gratis.</div>
          </div>
        </div>
        <div class="card tint-yellow" style="padding:11px 14px; border:1.5px solid #FBBC04; flex-direction:row; align-items:center; gap:11px;">
          {_ico('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>', '#B06000')}
          <div style="flex:1;">
            <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#B06000; font-size:12.5px;">3. Guardrail &amp; Pesan Jujur</strong><span class="gate-pill gate-ok">&#10003; {guard['accuracy_kept_at_50pct']:.1f}%</span></div>
            <div style="font-size:11px; margin-top:3px;">Threshold 50% cegat kasus ragu + disclaimer Grad-CAM non-kausal.</div>
          </div>
        </div>
        <div class="card tint-blue" style="padding:11px 14px; border:1.5px solid #4285F4; flex-direction:row; align-items:center; gap:11px;">
          {_ico('<path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>', '#1A73E8')}
          <div style="flex:1;">
            <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#1A73E8; font-size:12.5px;">4. Paket Mandiri (Self-Contained)</strong><span class="gate-pill gate-ok">&#10003; Siap</span></div>
            <div style="font-size:11px; margin-top:3px;"><code>app_gradio.py</code> + <code>requirements_deploy.txt</code> + <code>model_final.keras</code>.</div>
          </div>
        </div>
        <div class="card tint-red" style="padding:11px 14px; border:1.5px solid #EA4335; flex-direction:row; align-items:center; gap:11px;">
          {_ico('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/>', '#C5221F')}
          <div style="flex:1;">
            <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#C5221F; font-size:12.5px;">5. Kontrak &amp; Batasan Tercatat</strong><span class="gate-pill gate-ok">&#10003; JSON</span></div>
            <div style="font-size:11px; margin-top:3px;"><code>deployment_manifest.json</code> mencatat input, blind spot, &amp; batas data.</div>
          </div>
        </div>
        <div class="card tint-green" style="padding:11px 14px; border:1.5px solid #34A853; flex-direction:row; align-items:center; gap:11px;">
          {_ico('<polyline points="23 4 23 10 17 10"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/>', '#137333')}
          <div style="flex:1;">
            <div style="display:flex; justify-content:space-between; align-items:center;"><strong style="color:#137333; font-size:12.5px;">6. Monitoring Drift &amp; Rencana v2</strong><span class="gate-pill gate-ok">&#10003; Aktif</span></div>
            <div style="font-size:11px; margin-top:3px;">Pantau porsi status "RAGU" &amp; jalankan roadmap P1&ndash;P4 untuk v2.</div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S34 · CEK PEMAHAMAN #3 — DEPLOYMENT & SKEW (Q&A REVEAL) [2.5m]
    # =========================================================================
    slides.append(
        make_qa_slide(
            qa_id="qa-p08-3",
            qa_num=3,
            kicker="CEK PEMAHAMAN #3 &middot; BAGIAN 3 MODEL DEPLOYMENT",
            title_html='Kenapa Aplikasi Web <span class="hl-red">Salah Total</span> Saat Menerima Foto HP?',
            question_html=(
                'Sebuah tim men-deploy <code>model_final.keras</code> ke web, namun lupa menyalin <code>preprocess_for_inference()</code>: '
                'foto HP langsung di-<code>resize((512,512))</code> paksa (stretch) <strong>dan</strong> dibagi <code>255.0</code> lagi sebelum masuk model. '
                'Masalah apa yang terjadi?'
            ),
            choices=[
                "<strong>A.</strong> Tidak masalah, CNN 4 blok otomatis memperbaiki gambar gepeng dan angka piksel 0.002.",
                "<strong>B.</strong> Terjadi Training-Serving Skew parah (bentuk gepeng + normalisasi ganda 1/255 × 1/255) sehingga performa di aplikasi anjlok drastis.",
                "<strong>C.</strong> Solusinya cukup menaikkan Confidence Threshold dari 50% menjadi 80%.",
            ],
            answer_html=(
                "<strong>Jawaban B benar!</strong> Ini contoh buku teks <strong>Training-Serving Skew</strong>: model dilatih memakai Letterbox dan input <code>0..255</code> "
                "(karena <code>Rescaling(1/255)</code> ada di dalam model). Membagi 255 dua kali mengubah foto jadi hampir hitam total! Selalu kunci preprocessing dalam 1 modul bersama (<code>inference_utils.py</code>)."
            ),
            vis_q_html=(
                '<span class="pill red">FOTO YANG DITERIMA MODEL (SKEW!)</span>'
                '<img src="assets/P08/s34_qa_skew_bad.jpg" alt="Foto Rusak Stretch + Hitam 0.002" style="width:162px; height:162px; object-fit:cover; border-radius:10px; border:2.5px solid #EA4335; margin:8px auto 6px; display:block;"/>'
                '<div style="font-family:var(--font-code); font-size:10.3px; color:#C5221F; font-weight:700;">Stretch + Dobel /255 &rarr; Piksel 0.002 (HITAM!)</div>'
            ),
            vis_a_html=(
                '<span class="pill green">&#10003; FOTO BERSIH inference_utils.py</span>'
                '<img src="assets/P08/s34_qa_skew_ok.jpg" alt="Foto Bersih Letterbox 512" style="width:162px; height:162px; object-fit:cover; border-radius:10px; border:2.5px solid #34A853; margin:8px auto 6px; display:block;"/>'
                '<div style="font-size:11px; color:#137333; font-weight:700;">EXIF + Letterbox 512 + 1&times; Rescaling &rarr; 10/10 Identik!</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Cek Pemahaman #3: memastikan peserta mampu mendiagnosis bug Training-Serving Skew dan double-rescaling saat deployment.",
            bar_color="green",
            correct_choice="B",
            data_title="Cek Pemahaman #3: Training-Serving Skew",
        )
    )

    # =========================================================================
    # S35 · STEP 6.1 PETA ARTEFAK P06–P08 KE STRUKTUR LAPORAN (SEL 25–26) [2.5m]
    # =========================================================================
    rmap_rows = "".join(
        f'<tr>'
        f'<td><strong>{r["bab_laporan"]}</strong></td>'
        f'<td>{r["fase_crisp_dm"]}</td>'
        f'<td><span class="pill {"blue" if "P06" in r["sumber_sesi"] else ("yellow" if r["sumber_sesi"]=="P07" else "green")}" style="font-size:9.3px; padding:2px 7px;">{r["sumber_sesi"]}</span></td>'
        f'<td style="font-size:10.5px;">{r["artefak_rujukan"]}</td>'
        f'</tr>'
        for r in rmap
    )
    slides.append(f"""
    <section class="slide" data-title="Step 6.1: Pemetaan Artefak ke Bab Laporan" data-notes="Alokasi waktu: 2.5 menit. Step 6.1 pada Sel 25-26: memetakan seluruh file artefak dari P06, P07, dan P08 ke bab laporan penelitian tanpa menuliskan laporan untuk peserta." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; STEP 6.1 PANDUAN PENYUSUNAN LAPORAN", 'Pemetaan Artefak <span class="hl-blue">P06 + P07 + P08</span> ke Bab Laporan', "SEL 25–26 · 06_report_artifact_map.csv")}</div>
      <div style="display:grid; grid-template-columns:1fr 20px 1fr 20px 1fr; align-items:center; gap:6px; margin-top:8px;">
        <div class="card tint-blue" style="padding:7px 10px; border:1.4px solid #4285F4; flex-direction:row; align-items:center; gap:9px;">
          <img src="assets/P08/s40_p06.jpg" alt="P06 Dataset" style="width:52px; height:36px; border-radius:6px; object-fit:cover;"/>
          <div style="font-size:10.3px;"><strong style="color:#1A73E8;">P06 Artefak</strong><br/>Bab 1–3 (Data &amp; Split)</div>
        </div>
        <div style="text-align:center; font-weight:800; color:#5F6368;">+</div>
        <div class="card tint-yellow" style="padding:7px 10px; border:1.4px solid #FBBC04; flex-direction:row; align-items:center; gap:9px;">
          <img src="assets/P08/s40_p07.jpg" alt="P07 Model" style="width:52px; height:36px; border-radius:6px; object-fit:cover;"/>
          <div style="font-size:10.3px;"><strong style="color:#B06000;">P07 Artefak</strong><br/>Bab 3–4 (Model &amp; Test)</div>
        </div>
        <div style="text-align:center; font-weight:800; color:#5F6368;">+</div>
        <div class="card tint-green" style="padding:7px 10px; border:1.4px solid #34A853; flex-direction:row; align-items:center; gap:9px;">
          <img src="assets/P08/s40_p08.jpg" alt="P08 Audit &amp; Deploy" style="width:52px; height:36px; border-radius:6px; object-fit:cover;"/>
          <div style="font-size:10.3px;"><strong style="color:#137333;">P08 Artefak</strong><br/>Bab 4–5 (Grad-CAM &amp; Web)</div>
        </div>
      </div>
      <div class="card" style="padding:9px 13px; flex:1; min-height:0; margin-top:8px; justify-content:center;">
        <table class="tbl-clean" style="font-size:10.7px;">
          <thead>
            <tr><th>Bab Laporan / Paper</th><th>Fase CRISP-DM</th><th>Sumber</th><th>Artefak &amp; Bukti Nyata Rujukan</th></tr>
          </thead>
          <tbody>
            {rmap_rows}
          </tbody>
        </table>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S36 · SIMULASI MOCK DEFENSE INTERAKTIF (6 PERTANYAAN PENGUJI, SEL 29) [4.0m]
    # =========================================================================
    def_labels = [
        ("Q1 · EVALUASI", "Kenapa akurasi 37.5%? Gagal?"),
        ("Q2 · SPLIT", "Kenapa Group Split bukan Random?"),
        ("Q3 · MODELING", "Kenapa C2 bukan C3/C5?"),
        ("Q4 · TRAINING", "Kenapa Run A menang atas Run B?"),
        ("Q5 · GRAD-CAM", "Apakah Grad-CAM bukti kausal?"),
        ("Q6 · DEPLOY", "Bagaimana jika ada karakter ke-6?"),
    ]
    def_btns = "".join(
        f'<button type="button" id="def-btn-{i}" class="cand-btn" style="flex:1; padding:7px 10px; justify-content:center;" onclick="setP08Def({i})">'
        f'<span style="font-family:var(--font-code); font-size:9px; font-weight:700; color:#1A73E8;">{tag}</span>'
        f'<span style="font-family:var(--font-title); font-size:11px; font-weight:700; color:#202124;">{short}</span>'
        f'</button>'
        for i, (tag, short) in enumerate(def_labels)
    )
    slides.append(f"""
    <section class="slide" id="sim-def-slide" data-title="Simulasi Mock Defense (6 Pertanyaan Penguji)" data-notes="Alokasi waktu: 4.0 menit. Simulasi interaktif Mock Defense: melatih peserta menjawab 6 pertanyaan kritis penguji secara jujur, terstruktur, dan didukung bukti visual & file nyata P06-P08." style="justify-content:space-between;">
      <div>{_head("FASE 6 &middot; PERSIAPAN SIDANG / PRESENTASI (INTERAKTIF)", 'Simulasi <span class="hl-blue">Mock Defense</span>: 6 Pertanyaan Kritis Penguji', "SEL 29 · KLIK + BUKTI VISUAL")}</div>
      <div style="display:grid; grid-template-columns:0.78fr 1.22fr; gap:13px; flex:1; min-height:0; margin-top:9px;">
        <div style="display:flex; flex-direction:column; gap:5px; justify-content:space-between;">
          {def_btns}
        </div>
        <div class="card" style="padding:14px 16px; border:2px solid #4285F4; justify-content:space-between; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <div>
            <span id="def-det-tag" class="pill blue" style="margin-top:2px;"></span>
            <h3 id="def-det-q" style="font-family:var(--font-title); font-size:15.5px; color:#202124; margin:7px 0 0; line-height:1.34;"></h3>
          </div>
          <div style="display:grid; grid-template-columns:1.08fr 0.92fr; gap:11px; flex:1; min-height:0; align-items:stretch;">
            <div style="background:#E6F4EA; border-left:4px solid #34A853; border-radius:0 10px 10px 0; padding:11px 13px; display:flex; align-items:center;">
              <p id="def-det-a" style="font-size:11.6px; line-height:1.56; color:#202124; margin:0;"></p>
            </div>
            <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:10px; padding:8px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:5px;">
              <img id="def-det-img" src="assets/P08/06_threshold_tradeoff.png" alt="Bukti Visual Sidang" style="width:100%; max-height:165px; object-fit:contain; border-radius:7px;"/>
              <div id="def-det-cap" style="font-size:9.8px; color:#5F6368; text-align:center; font-weight:700;"></div>
            </div>
          </div>
          <div id="def-det-ev" style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:8px; padding:7px 11px; font-family:var(--font-code); font-size:9.9px; color:#1A73E8; font-weight:700;"></div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S37 · STEP 7.1 PAKET p08-final-deployment.zip & RUN ALL COLAB [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 7.1: Isi p08-final-deployment.zip &amp; Run All" data-notes="Alokasi waktu: 2.5 menit. Step 7.1 pada Sel 01-30: memetakan seluruh struktur p08-final-deployment.zip serta urutan eksekusi 30 sel di Google Colab termasuk auto-download dan launcher Gradio." style="justify-content:space-between;">
      <div>{_head("BAGIAN 4 &middot; STEP 7.1 PAKET FINAL &amp; COLAB", f'Isi <span class="hl-green"><code>p08-final-deployment.zip</code></span> ({zip_mb:.2f} MB) &amp; Run All', "SEL 01–30 · AUTO-DOWNLOAD")}</div>
      <div style="display:grid; grid-template-columns:1.04fr 0.96fr; gap:13px; flex:1; min-height:0; margin-top:10px;">
        <div class="card" style="padding:14px 16px; background:#202124; color:#E8EAED; justify-content:center;">
          <div style="font-family:var(--font-title); font-size:11.2px; font-weight:700; color:#81C995; margin-bottom:6px;">POHON FOLDER DEPLOYMENT &amp; AUDIT FINAL</div>
          <pre style="font-family:var(--font-code); font-size:9.8px; line-height:1.58; margin:0; color:#E8EAED;">p08-final-deployment/
├── app_gradio.py                 # Aplikasi web Gradio siap deploy
├── inference_utils.py            # EXIF + Letterbox + Guardrail + Grad-CAM
├── requirements_deploy.txt       # Dependensi minimal produksi
├── models/model_final.keras      # Model CNN bersih ({d['model_size_mb']} MB)
├── model_card.json               # Metadata &amp; last_conv='{gc_layer}'
├── 05_error_analysis.csv         # 25 kasus salah + taksonomi
├── 05_gradcam_attention.csv      # Skor fokus Tengah vs Tepi (40 foto)
├── 06_deployment_benchmark.json  # Latency ({bench['predict_only_mean_ms']} ms) &amp; threshold
├── 06_report_artifact_map.csv    # Pemetaan artefak P06–P08 ke laporan
├── deployment_manifest.json      # Kontrak input/output &amp; drift plan
├── gradcam_40/gc_*.jpg           # 40 overlay Grad-CAM Test Set
└── figures/*.png                 # 8 grafik audit &amp; demo resolusi tinggi</pre>
        </div>
        <div style="display:flex; flex-direction:column; gap:9px; justify-content:space-between;">
          <div class="card tint-blue" style="flex:1; padding:10px 13px; border:1.5px solid #4285F4; flex-direction:row; align-items:center; gap:11px;">
            <img src="assets/P08/05_error_taxonomy.png" alt="Run All Audit" style="width:74px; height:58px; object-fit:cover; border-radius:7px; border:1.5px solid #4285F4; flex-shrink:0;"/>
            <div><strong style="color:#1A73E8; font-size:12px;">1. Run All di Colab (~25 dtk)</strong><div style="font-size:10.7px; line-height:1.42; margin-top:2px;">Unggah 2 zip P06/P07 di <code>Sel 04</code> (atau centang <code>USE_GOOGLE_DRIVE</code>).</div></div>
          </div>
          <div class="card tint-green" style="flex:1; padding:10px 13px; border:1.5px solid #34A853; flex-direction:row; align-items:center; gap:11px;">
            <img src="assets/P08/quad_ok_polos_gc.jpg" alt="40 Grad-CAM Zip" style="width:74px; height:58px; object-fit:cover; border-radius:7px; border:1.5px solid #34A853; flex-shrink:0;"/>
            <div><strong style="color:#137333; font-size:12px;">2. Auto-Download di Sel 30</strong><div style="font-size:10.7px; line-height:1.42; margin-top:2px;"><code>AUTO_DOWNLOAD_COLAB = True</code> mengunduh <code>p08-final-deployment.zip</code> otomatis!</div></div>
          </div>
          <div class="card tint-yellow" style="flex:1; padding:10px 13px; border:1.5px solid #FBBC04; flex-direction:row; align-items:center; gap:11px;">
            <img src="assets/P08/vid_s31_poster.png" alt="Gradio Demo Live" style="width:74px; height:58px; object-fit:cover; border-radius:7px; border:1.5px solid #FBBC04; flex-shrink:0;"/>
            <div><strong style="color:#B06000; font-size:12px;">3. Demo Live Gradio di Sel 23</strong><div style="font-size:10.7px; line-height:1.42; margin-top:2px;">Centang <code>LAUNCH_GRADIO = True</code> untuk URL publik <code>*.gradio.live</code> dari HP!</div></div>
          </div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S38 · STEP 7.2 CHECKLIST AKHIR 6 SYARAT KELULUSAN P08 (SEL 28) [2.5m]
    # =========================================================================
    slides.append(f"""
    <section class="slide" data-title="Step 7.2: Checklist 6 Syarat Kelulusan P08" data-notes="Alokasi waktu: 2.5 menit. Step 7.2 pada Sel 28: pemeriksaan otomatis 6 gerbang kualitas akhir P08 Final Project." style="justify-content:space-between;">
      <div>{_head("BAGIAN 4 &middot; STEP 7.2 PENGECEKAN OTOMATIS (SEL 28)", 'Checklist Akhir: <span class="hl-green">6 Syarat P08 Final Project Lulus</span>', "SEL 28 · 6/6 PASS")}</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:11px; flex:1; min-height:0; margin-top:11px;">
        <div class="card tint-red" style="padding:11px 14px; border:1.5px solid #EA4335; flex-direction:row; align-items:center; gap:11px;">
          <img src="assets/P08/oc_0_orig.jpg" alt="Error Analysis" style="width:46px; height:46px; border-radius:8px; object-fit:cover; border:1.5px solid #EA4335; flex-shrink:0;"/>
          <div style="flex:1;"><div style="display:flex; justify-content:space-between;"><strong style="color:#C5221F; font-size:12.4px;">1. Error Analysis 25 kasus + taksonomi?</strong><span class="gate-pill gate-ok">&#10003; PASS</span></div><div style="font-size:10.9px; margin-top:2px;"><code>05_error_analysis.csv</code> mencatat <code>{es['overconfident_errors_ge_50pct']}</code> Overconfident Errors.</div></div>
        </div>
        <div class="card tint-yellow" style="padding:11px 14px; border:1.5px solid #FBBC04; flex-direction:row; align-items:center; gap:11px;">
          <img src="assets/P08/quad_ok_polos_gc.jpg" alt="Grad-CAM 40" style="width:46px; height:46px; border-radius:8px; object-fit:cover; border:1.5px solid #FBBC04; flex-shrink:0;"/>
          <div style="flex:1;"><div style="display:flex; justify-content:space-between;"><strong style="color:#B06000; font-size:12.4px;">2. Grad-CAM 40/40 foto + disclaimer?</strong><span class="gate-pill gate-ok">&#10003; PASS</span></div><div style="font-size:10.9px; margin-top:2px;">Layer <code>{gc_layer}</code>, <code>{es['peak_in_border_bg_pct']:.1f}%</code> tepi, batasan non-kausal jelas.</div></div>
        </div>
        <div class="card tint-green" style="padding:11px 14px; border:1.5px solid #34A853; flex-direction:row; align-items:center; gap:11px;">
          <img src="assets/P08/s34_qa_skew_ok.jpg" alt="Anti Skew" style="width:46px; height:46px; border-radius:8px; object-fit:cover; border:1.5px solid #34A853; flex-shrink:0;"/>
          <div style="flex:1;"><div style="display:flex; justify-content:space-between;"><strong style="color:#137333; font-size:12.4px;">3. Pipeline inferensi lolos Anti-Skew?</strong><span class="gate-pill gate-ok">&#10003; 10/10</span></div><div style="font-size:10.9px; margin-top:2px;"><code>inference_utils.py</code> identik P07 (selisih maks <code>{ic['training_serving_skew_verified_diff_pct']}%</code>).</div></div>
        </div>
        <div class="card tint-blue" style="padding:11px 14px; border:1.5px solid #4285F4; flex-direction:row; align-items:center; gap:11px;">
          <img src="assets/P08/s29_benchmark_chart.png" alt="Benchmark" style="width:46px; height:46px; border-radius:8px; object-fit:cover; border:1.5px solid #4285F4; flex-shrink:0;"/>
          <div style="flex:1;"><div style="display:flex; justify-content:space-between;"><strong style="color:#1A73E8; font-size:12.4px;">4. Benchmark latency &amp; Threshold?</strong><span class="gate-pill gate-ok">&#10003; PASS</span></div><div style="font-size:10.9px; margin-top:2px;"><code>{bench['predict_only_mean_ms']} ms</code> CPU; Thr 50% naikkan Acc ke <code>{guard['accuracy_kept_at_50pct']:.1f}%</code>.</div></div>
        </div>
        <div class="card tint-green" style="padding:11px 14px; border:1.5px solid #34A853; flex-direction:row; align-items:center; gap:11px;">
          <img src="assets/P08/vid_s31_poster.png" alt="Gradio App" style="width:46px; height:46px; border-radius:8px; object-fit:cover; border:1.5px solid #34A853; flex-shrink:0;"/>
          <div style="flex:1;"><div style="display:flex; justify-content:space-between;"><strong style="color:#137333; font-size:12.4px;">5. Aplikasi web Gradio mandiri?</strong><span class="gate-pill gate-ok">&#10003; PASS</span></div><div style="font-size:10.9px; margin-top:2px;"><code>app_gradio.py</code> + <code>requirements_deploy.txt</code> + <code>model_final.keras</code>.</div></div>
        </div>
        <div class="card tint-blue" style="padding:11px 14px; border:1.5px solid #4285F4; flex-direction:row; align-items:center; gap:11px;">
          <img src="assets/P08/s04_c3.jpg" alt="Paket Zip" style="width:46px; height:46px; border-radius:8px; object-fit:contain; background:#FFF; border:1.5px solid #4285F4; flex-shrink:0;"/>
          <div style="flex:1;"><div style="display:flex; justify-content:space-between;"><strong style="color:#1A73E8; font-size:12.4px;">6. Peta laporan &amp; paket zip utuh?</strong><span class="gate-pill gate-ok">&#10003; {zip_mb:.2f} MB</span></div><div style="font-size:10.9px; margin-top:2px;"><code>06_report_artifact_map.csv</code> &amp; <code>deployment_manifest.json</code> siap!</div></div>
        </div>
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S39 · KAMUS ISTILAH KUNCI P08 (INTERAKTIF · 14 ISTILAH) [2.5m]
    # =========================================================================
    slides.append(
        make_glossary_slide(
            kicker="BAGIAN 4 &middot; REFERENSI CEPAT PEMULA",
            title_html='Kamus Istilah Kunci <span class="hl-green">P08 Final Project</span>',
            groups=[
                {
                    "ch": "error",
                    "label": "Error Analysis",
                    "heading": "Bagian 1 · Error Analysis (Fase 5A)",
                    "color": "b1",
                    "col": "left",
                    "items": [
                        ("Overconfident Error", "Kasus salah prediksi tetapi skor Softmax tinggi (&ge;50%); paling berbahaya karena bisa lolos guardrail produksi.", 8, "overconfident error salah yakin"),
                        ("Error Taxonomy", "Pengelompokan sistematis penyebab kegagalan model (latar ramai, blind spot, cahaya redup, margin tipis).", 10, "taxonomy kategori penyebab"),
                        ("Shortcut Learning", "Kecenderungan CNN memilih jalan pintas menghafal warna/tekstur latar alih-alih bentuk objek utama.", 11, "shortcut learning jalan pintas"),
                        ("Dataset Bias", "Ketimpangan pola data latih (mis. 75.8% Polos) yang membuat model berat sebelah pada kondisi tertentu.", 11, "dataset bias ketimpangan"),
                    ],
                },
                {
                    "ch": "gradcam",
                    "label": "Grad-CAM",
                    "heading": "Bagian 2 · Grad-CAM (Fase 5B)",
                    "color": "b2",
                    "col": "left",
                    "items": [
                        ("Grad-CAM", "Teknik visualisasi kasar yang membobot peta fitur konvolusi terakhir dengan gradien kelas target menjadi heatmap.", 14, "grad-cam heatmap overlay"),
                        ("tf.GradientTape", "Mekanisme perekam turunan otomatis TensorFlow untuk menghitung seberapa kuat tiap feature map memengaruhi skor kelas.", 14, "gradienttape gradien"),
                        ("Counterfactual CAM", "Membandingkan peta panas kelas tebakan salah melawan peta panas kelas asli pada foto yang sama.", 19, "counterfactual blind spot"),
                        ("Korelasi &ne; Kausal", "Prinsip kejujuran ilmiah: warna merah pada heatmap adalah indikasi korelasi visual, bukan bukti sebab-akibat.", 21, "korelasi kausal batasan"),
                    ],
                },
                {
                    "ch": "deploy",
                    "label": "Deployment",
                    "heading": "Bagian 3 · Deployment (Fase 6)",
                    "color": "b3",
                    "col": "right",
                    "items": [
                        ("Training-Serving Skew", "Perbedaan preprocessing saat latihan vs saat produksi (EXIF, Letterbox, skala 1/255) yang merusak prediksi.", 26, "training serving skew preprocessing"),
                        ("Confidence Threshold", "Ambang batas probabilitas minimum (mis. 50%) sebelum jawaban ditampilkan otomatis; di bawahnya ditandai RAGU.", 28, "confidence threshold guardrail"),
                        ("Coverage vs Accuracy", "Trade-off produksi: menaikkan ambang membuat jawaban otomatis lebih akurat, tetapi lebih banyak foto dialihkan ke manusia.", 28, "coverage accuracy tradeoff"),
                        ("Latency (ms) &amp; P95", "Waktu respon per foto; P95 berarti 95% foto selesai diproses lebih cepat dari angka tersebut.", 29, "latency p95 throughput ms"),
                        ("Gradio Interface", "Pustaka Python untuk membangun aplikasi demo web interaktif model AI lengkap dengan link publik di Colab.", 31, "gradio web demo"),
                        ("Data Drift", "Pergeseran distribusi foto di dunia nyata (kamera/cahaya/kelas baru) yang memicu kebutuhan retraining v2.", 32, "data drift monitoring"),
                    ],
                },
            ],
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Kamus 14 istilah kunci P08 (Error Analysis, Grad-CAM, dan Model Deployment) lengkap dengan pencarian, filter, dan tombol lompat slide SXX.",
            data_title="Kamus Istilah Kunci P08",
            root_id="dict-p08",
        )
    )

    # =========================================================================
    # S40 · PERJALANAN UTUH TRACK DEEP LEARNING (P01 → P08) [3.0m]
    # =========================================================================
    journey_items = [
        ("P01", "Piksel & EDA", "Matriks angka [0..1]", "#4285F4", "#E8F0FE", "assets/P08/s40_p01.jpg"),
        ("P02", "Neural Network", "Neuron & Softmax", "#EA4335", "#FCE8E6", "assets/P08/s40_p02.jpg"),
        ("P03", "Data Pipeline", "Split & Letterbox", "#FBBC04", "#FEF7E0", "assets/P08/s40_p03.jpg"),
        ("P04", "Arsitektur CNN", "Conv2D & Feature Map", "#34A853", "#E6F4EA", "assets/P08/s40_p04.jpg"),
        ("P05", "Model Lifecycle", "Callbacks & Evaluasi", "#4285F4", "#E8F0FE", "assets/P08/s40_p05.jpg"),
        ("P06", "Half-Project 1", "CRISP-DM 1–3 (Split)", "#EA4335", "#FCE8E6", "assets/P08/s40_p06.jpg"),
        ("P07", "Half-Project 2", "CRISP-DM 4–5 (C2)", "#FBBC04", "#FEF7E0", "assets/P08/s40_p07.jpg"),
        ("P08", "Final Project", "Grad-CAM & Gradio!", "#34A853", "#E6F4EA", "assets/P08/s40_p08.jpg"),
    ]
    j_cards = "".join(
        f'<div class="card" style="padding:8px 10px; background:{tint}; border:1.6px solid {col}; justify-content:space-between; gap:5px;">'
        f'<div style="display:flex; justify-content:space-between; align-items:center;"><strong style="font-family:var(--font-code); font-size:11.2px; color:#202124;">{pid}</strong>'
        f'<span style="font-family:var(--font-title); font-size:11.5px; font-weight:700; color:#202124;">{ttl}</span></div>'
        f'<img src="{img_p}" alt="{pid} {ttl}" style="width:100%; height:78px; object-fit:contain; background:#FFF; border-radius:7px; border:1px solid rgba(32,33,36,0.10);"/>'
        f'<div style="font-size:10px; color:#3C4043; line-height:1.3; text-align:center; font-weight:700;">{sub}</div>'
        f'</div>'
        for pid, ttl, sub, col, tint, img_p in journey_items
    )
    slides.append(f"""
    <section class="slide" data-title="Perjalanan Utuh Track Deep Learning (P01 → P08)" data-notes="Alokasi waktu: 3.0 menit. Merangkum seluruh perjalanan belajar peserta secara visual dari P01 (1 piksel) hingga P08 (aplikasi CNN + Grad-CAM siap deploy)." style="justify-content:space-between;">
      <div>{_head("REKAP AKHIR TRACK &middot; EVOLUSI VISUAL 1 FOTO", 'Perjalanan Utuh <span class="hl-blue">Deep Learning Track</span> (<span class="hl-green">P01 &rarr; P08</span>)', "8 PERTEMUAN TUNTAS")}</div>
      <div style="display:grid; grid-template-columns:repeat(4,1fr); gap:10px; flex:1; min-height:0; margin-top:10px;">
        {j_cards}
      </div>
      <div class="callout green" style="margin-top:9px; font-size:11.3px; padding:8px 13px;">
        <strong>Selamat!</strong> Kamu kini menguasai alur Computer Vision end-to-end: dari foto kamera HP mentah &rarr; 100% CNN bersih &rarr; evaluasi jujur &rarr; Grad-CAM &rarr; aplikasi web siap pakai!
      </div>
      {ftr}
    </section>
""")

    # =========================================================================
    # S41 · 3 PELAJARAN UTAMA P08 [2.5m]
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P08",
            kicker="BAGIAN 4 &middot; 3 PESAN KUNCI FINAL PROJECT",
            title_html='3 Pelajaran Utama <span class="hl-green">Error, Grad-CAM &amp; Deployment</span>',
            pillars=[
                {
                    "bar": "red",
                    "pill_cls": "red",
                    "badge": "01 · ERROR ANALYSIS",
                    "title": "Bedah Kesalahan, Bukan Sekadar Mengejar Angka",
                    "bullets": [
                        f"Seluruh <strong>{es['overconfident_errors_ge_50pct']} Overconfident Errors</strong> terjadi di latar Ramai &rarr; sinyal kuat <em>Shortcut Learning</em>.",
                        "Taksonomi 25 error mengungkap <strong>56%</strong> berasal dari blind spot Elsa &amp; Sven.",
                        "Error Analysis mengubah angka mentah menjadi target perbaikan data yang presisi.",
                    ],
                    "foot_html": "Prinsip: Pahami pola gagal sebelum melatih ulang!",
                },
                {
                    "bar": "yellow",
                    "pill_cls": "yellow",
                    "badge": "02 · GRAD-CAM JUJUR",
                    "title": "Visualisasi Membantu Audit, Bukan Bukti Kausal",
                    "bullets": [
                        f"Audit 40 foto (<code>{gc_layer}</code>): <code>{es['peak_in_border_bg_pct']:.0f}%</code> puncak jatuh di tepi/latar; energi tengah turun <code>5.5 pp</code> di latar Ramai.",
                        "<code>IMG_6846</code> (64.3% di tengah tapi tetap salah) membuktikan heatmap tidak otomatis menjamin benar.",
                        "Selalu cantumkan keterbatasan Grad-CAM secara jujur di laporan.",
                    ],
                    "foot_html": "Prinsip: Gunakan Grad-CAM sebagai kompas audit, bukan vonis!",
                },
                {
                    "bar": "green",
                    "pill_cls": "green",
                    "badge": "03 · DEPLOYMENT AMAN",
                    "title": "Model Ringan + Guardrail + Bebas Skew = Siap Pakai",
                    "bullets": [
                        f"<code>inference_utils.py</code> mengunci EXIF + Letterbox 512 (<code>10/10</code> identik P07, bebas skew).",
                        f"Threshold 50% menaikkan akurasi foto terjawab <code>{ts['accuracy']:.1f}% &rarr; {guard['accuracy_kept_at_50pct']:.1f}%</code> (<code>{bench['predict_only_mean_ms']} ms</code> CPU!).",
                        "<code>app_gradio.py</code> siap demo link publik Colab &amp; deploy permanen!",
                    ],
                    "foot_html": "Prinsip: Deployment membuka siklus iterasi v2 berikutnya!",
                },
            ],
            banner_left_html=(
                "<strong>6 Fase Baku CRISP-DM Tuntas 100%:</strong> "
                "<strong>P06</strong> (Fase 1–3) &rarr; <strong>P07</strong> (Fase 4–5) &rarr; <strong>P08</strong> (Pendalaman Evaluation + <strong>Fase 6 Deployment</strong>)."
            ),
            banner_quote="“AI yang andal bukan yang mengklaim sempurna, melainkan yang jujur memahami batasnya.”",
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Merangkum 3 pelajaran utama P08 (Error Analysis, Grad-CAM jujur, dan Deployment aman).",
        )
    )

    # =========================================================================
    # S42 · CLOSING — TRACK DEEP LEARNING TUNTAS! [2.5m]
    # =========================================================================
    slides.append(
        make_closing_slide(
            session_id="P08 Final Project",
            status_badge="&#10003; 6 Fase Baku CRISP-DM Tuntas — Siap Demo, Laporan &amp; Mock Defense!",
            headline_html='<span class="hl-blue">Selamat!</span> Proyek <span class="hl-green">100% CNN End-to-End</span> Tuntas dari Piksel hingga <span class="hl-red">Deployment</span>!',
            subtext_html=(
                f'3 Final Output siap dijalankan &amp; didemokan di Google Colab ({d["model_size_mb"]} MB &middot; {bench["predict_only_mean_ms"]} ms CPU &middot; Guardrail {guard["accuracy_kept_at_50pct"]:.1f}% Acc &middot; Grad-CAM 40/40 foto &middot; Web Gradio).'
                f'<div style="display:flex; flex-wrap:wrap; justify-content:center; gap:8px; margin-top:16px;">'
                f'<span class="pill green">&#10003; 1. final-code-project.ipynb</span>'
                f'<span class="pill blue">&#10003; 2. final-guideline-project.pdf</span>'
                f'<span class="pill red">&#10003; 3. p08-final-deployment.zip</span>'
                f'</div>'
            ),
            footer_label=footer,
            notes="Alokasi waktu: 2.5 menit. Penutup resmi P08 Final Project sekaligus penutup track Deep Learning P01-P08.",
        )
    )

    # =========================================================================
    # S43 · REFERENSI RESMI P08 (100% DARI PLAN.md · 0 MENIT) [0.0m]
    # =========================================================================
    slides.append(
        make_references_slide(
            kicker="REFERENSI RESMI &middot; SUMBER PLAN.md (0 MENIT)",
            title_html='Rujukan <span class="hl-blue">Grad-CAM</span>, <span class="hl-red">Shortcut Learning</span> &amp; <span class="hl-green">Keras</span>',
            cards=[
                {
                    "num": "01",
                    "title": "Keras Example: Grad-CAM Visualization",
                    "url": "https://keras.io/examples/vision/grad_cam",
                    "tag": "Tutorial Resmi",
                    "desc": "Panduan implementasi resmi Grad-CAM menggunakan tf.GradientTape dan Keras Functional API.",
                    "ctx": "S14–S16 · Mesin Grad-CAM",
                    "accent": "acc-blue",
                    "featured": True,
                },
                {
                    "num": "02",
                    "title": "Selvaraju dkk. — Grad-CAM (ICCV 2017 / IJCV 2019)",
                    "url": "https://arxiv.org/abs/1610.02391",
                    "tag": "Paper Utama",
                    "desc": "Paper asli Visual Explanations from Deep Networks via Gradient-based Localization.",
                    "ctx": "S14 & S21 · Teori & Batasan",
                    "accent": "acc-yellow",
                    "num_cls": "yellow",
                    "tag_cls": "yellow",
                },
                {
                    "num": "03",
                    "title": "PyImageSearch — Grad-CAM with Keras & TF",
                    "url": "https://pyimagesearch.com/2020/03/09/grad-cam-visualize-class-activation-maps-with-keras-tensorflow-and-deep-learning/",
                    "tag": "Panduan Praktis",
                    "desc": "Penjelasan step-by-step konstruksi overlay heatmap warna Jet pada gambar uji nyata.",
                    "ctx": "S16–S19 · Overlay Visual",
                    "accent": "acc-green",
                    "num_cls": "green",
                    "tag_cls": "green",
                },
                {
                    "num": "04",
                    "title": "Geirhos dkk. — Shortcut Learning in DNNs [CEK LINK]",
                    "url": "https://arxiv.org/abs/2004.07780",
                    "tag": "Paper [CEK LINK]",
                    "desc": "Analisis mengapa jaringan saraf dalam kerap memilih jalan pintas latar/tekstur dibanding fitur objek.",
                    "ctx": "S11 & S20 · Shortcut Learning",
                    "accent": "acc-red",
                    "num_cls": "red",
                    "tag_cls": "red",
                },
                {
                    "num": "05",
                    "title": "Kapoor & Narayanan — Leakage & Reproducibility [CEK LINK]",
                    "url": "https://www.sciencedirect.com/science/article/pii/S2666389923001599",
                    "tag": "Metodologi [CEK LINK]",
                    "desc": "Rujukan mengapa pemisahan data bebas leakage dan evaluasi jujur adalah pondasi sains ML.",
                    "ctx": "S36 · Mock Defense Q2",
                    "accent": "acc-blue",
                },
                {
                    "num": "06",
                    "title": "Dokumentasi TensorFlow & Keras Guides [CEK LINK]",
                    "url": "https://www.tensorflow.org/guide/keras/serialization_and_saving",
                    "tag": "Dokumentasi [CEK LINK]",
                    "desc": "Panduan resmi penyimpanan dan pemuatan ulang model .keras untuk inferensi produksi.",
                    "ctx": "S26–S31 · Deployment .keras",
                    "accent": "acc-green",
                    "num_cls": "green",
                    "tag_cls": "green",
                },
            ],
            route_title="Rute Pendalaman Mandiri Pasca P08 (Opsional)",
            route_badge="0 menit · Semua tautan merujuk PLAN.md",
            route_steps=[
                ("#1A73E8", "1. Grad-CAM:", "Baca Keras Example (#01) lalu bandingkan dengan fungsi di Sel 10."),
                ("#C5221F", "2. Shortcut Learning:", "Pelajari paper Geirhos (#04) untuk inspirasi Bab Diskusi laporan."),
                ("#137333", "3. Deploy Mandiri:", "Unggah folder p08-final-deployment/ ke Hugging Face Spaces (Gradio)."),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Daftar referensi resmi P08 Final Project yang seluruhnya merujuk PLAN.md (sumber belum diverifikasi ulang diberi label [CEK LINK]).",
            data_title="Referensi Resmi P08",
        )
    )

    return slides
