"""Slides 01–19 for P08 Half-Project 3: Model Deployment (Simple Web & Dashboard)."""
from __future__ import annotations

import html as html_lib
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import make_cover_roadmap_slide, make_qa_slide  # noqa: E402


def _sec(title: str, notes: str, body: str, footer: str, *, extra_cls: str = "", slide_id: str = "") -> str:
    id_attr = f' id="{slide_id}"' if slide_id else ""
    cls = f"slide {extra_cls}".strip()
    return f"""
    <section class="{cls}"{id_attr} data-title="{html_lib.escape(title)}" data-notes="{html_lib.escape(notes)}">
      {body}
      <div class="slide-footer"><span>{html_lib.escape(footer)}</span><span>__NUM__</span></div>
    </section>
"""


def build_part1_slides(d: dict, footer: str) -> list[str]:
    slides: list[str] = []
    acc = d["eval_overall"]["accuracy"]
    f1 = d["eval_overall"]["macro_f1"]
    polos_acc = d["eval_polos"]["accuracy"]
    ramai_acc = d["eval_ramai"]["accuracy"]
    size_mb = d["model_size_mb"]
    params = d["params"]
    plain_ms = d["benchmark"]["plain_inference_ms"]["mean"]
    plain_p95 = d["benchmark"]["plain_inference_ms"]["p95"]
    plain_fps = d["benchmark"]["plain_inference_ms"]["throughput_fps"]
    gc_ms = d["benchmark"]["with_gradcam_ms"]["mean"]
    gc_p95 = d["benchmark"]["with_gradcam_ms"]["p95"]
    antiskew = d["antiskew"]
    bug = antiskew.get("double_rescaling_bug_demo", {})

    # ------------------------------------------------------------------
    # S01 · COVER (2.0m)
    # ------------------------------------------------------------------
    thumbs_html = "".join(
        f'<div style="text-align:center;">'
        f'<img src="assets/P08/thumb_{c}.jpg" alt="{c}" style="width:70px; height:70px; object-fit:cover; border-radius:12px; border:2px solid #DADCE0;" />'
        f'<div style="font-size:10px; font-weight:700; color:#3C4043; margin-top:3px;">{c.title()}</div></div>'
        for c in d["classes"]
    )
    slides.append(
        _sec(
            "Cover — P08 Half-Project 3",
            "Alokasi waktu: 2.0 menit. Sambut peserta di P08 Half-Project 3 (Model Deployment). Tunjukkan bahwa model 100% CNN hasil P07 kini akan diubah menjadi aplikasi web & dashboard 4-Tab Streamlit 3 bahasa (ID/EN/DE) yang siap deploy gratis.",
            f"""
      <div class="bar-4color"></div>
      <div class="cover-orb-br"></div>
      <div class="cover-grid" style="grid-template-columns:1.18fr 0.82fr; padding-top:8px;">
        <div style="display:flex; flex-direction:column; gap:14px;">
          <div>
            <span class="badge-pill"><span class="dot-group"><span class="d-b"></span><span class="d-r"></span><span class="d-y"></span><span class="d-g"></span></span>DEEP LEARNING TRACK &middot; FASE DEPLOYMENT &middot; 120 MENIT</span>
          </div>
          <h1 style="font-size:40px; line-height:1.12; margin:0; color:#202124;">
            FrozenVision:<br/><span class="hl-green">Model Deployment</span>
          </h1>
          <p style="font-size:15.5px; color:#5F6368; margin:0; line-height:1.5;">
            Mengubah <code>model_final.keras</code> (100% CNN &middot; <strong>{size_mb} MB</strong>) menjadi
            <strong>FrozenVision</strong> &mdash; <strong>Simple Web &amp; Dashboard Streamlit</strong> bebas <em>Training-Serving Skew</em>,
            dilengkapi <em>Confidence Guardrail</em> &amp; Grad-CAM, siap <strong>deploy gratis ke cloud</strong>.
          </p>
          <div style="display:flex; flex-wrap:wrap; gap:8px; margin-top:2px;">
            <span class="pill blue">CRISP-DM Fase 6</span>
            <span class="pill green">4-Tab: Home·Train·Val·Test</span>
            <span class="pill yellow">3 Bahasa (ID / EN / DE)</span>
            <span class="pill red">100% Pure CNN</span>
          </div>
          <div style="margin-top:6px; font-size:12.5px; color:#5F6368; font-weight:600;">
            Presented by <strong style="color:#202124;">Muhammad Haerul</strong> &middot; HaloTech Learning Hub
          </div>
        </div>
        <div class="card surface" style="padding:14px 16px; gap:10px; box-shadow:0 8px 24px rgba(32,33,36,0.08);">
          <div class="card-top-bar bar-green"></div>
          <div style="font-size:11px; font-weight:800; color:#137333; letter-spacing:0.05em;">PREVIEW HASIL AKHIR (WEB DASHBOARD LIVE)</div>
          <img src="assets/P08/ui_tab1_home.png" alt="Preview Streamlit App 4-Tab ID/EN/DE" style="width:100%; border-radius:9px; border:1px solid #DADCE0;" />
          <div style="display:flex; justify-content:space-between; gap:6px; padding-top:2px;">
            {thumbs_html}
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S02 · POSISI CRISP-DM FASE 6 (2.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Posisi P08 pada 6 Fase Baku CRISP-DM",
            "Alokasi waktu: 1.5 menit. Tunjukkan benang merah 3 proyek berurutan: P06 menuntaskan Fase 1-3 (Data), P07 menuntaskan Fase 4-5 (Modeling & Evaluation), dan P08 menuntaskan Fase 6 (Model Deployment).",
            f"""
      <div class="kicker">PETA BESAR PROYEK &middot; CRISP-DM FASE 6 DARI 6</div>
      <h2>Melengkapi Siklus <span class="hl-green">CRISP-DM</span>: Dari Foto HP ke Web Live</h2>
      <div class="grid-3" style="gap:14px; margin-top:8px;">
        <div class="card tint-red" style="padding:15px 16px; gap:8px;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red" style="width:fit-content;">P06 HALF-PROJECT &middot; SELESAI</span>
          <h3 style="margin:2px 0;">Fase 1–3: Data Preparation</h3>
          <p style="font-size:12.4px; margin:0;">Konversi <code>.HEIC &rarr; .JPG</code>, EXIF, EDA Polos vs Ramai, Group Split 70/20/10 anti-leakage, &amp; Letterbox <code>512&times;512</code>.</p>
          <div style="margin-top:auto; font-family:var(--font-code); font-size:11px; background:#FFF; padding:7px 9px; border-radius:7px; border:1px solid #F6AEA9;">
            Output: <strong>FrozenVision_dataset.zip</strong>
          </div>
        </div>
        <div class="card tint-yellow" style="padding:15px 16px; gap:8px;">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow" style="width:fit-content;">P07 HALF-PROJECT 2 &middot; SELESAI</span>
          <h3 style="margin:2px 0;">Fase 4–5: Modeling &amp; Eval</h3>
          <p style="font-size:12.4px; margin:0;">Seleksi 5 kandidat 100% CNN, training dengan Callbacks, &amp; evaluasi jujur Test Set 1&times; (Acc <strong>{acc:.1f}%</strong>, F1 <strong>{f1:.1f}%</strong>).</p>
          <div style="margin-top:auto; font-family:var(--font-code); font-size:11px; background:#FFF; padding:7px 9px; border-radius:7px; border:1px solid #FDE293;">
            Output: <strong>FrozenVision_model_results.zip</strong>
          </div>
        </div>
        <div class="card tint-green" style="padding:15px 16px; gap:8px; box-shadow:0 6px 18px rgba(52,168,83,0.14);">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="width:fit-content;">P08 HALF-PROJECT 3 &middot; HARI INI</span>
          <h3 style="margin:2px 0;">Fase 6: Model Deployment</h3>
          <p style="font-size:12.4px; margin:0;">Kunci <code>inference_utils.py</code> anti-skew, pasang <em>Confidence Guardrail</em>, bangun Web Dashboard <strong>4-Tab + 3 Bahasa (ID/EN/DE)</strong>, &amp; deploy gratis.</p>
          <div style="margin-top:auto; font-family:var(--font-code); font-size:11px; background:#FFF; padding:7px 9px; border-radius:7px; border:1px solid #A8DAB5;">
            Output: <strong>FrozenVision.zip + URL Live</strong>
          </div>
        </div>
      </div>
      <div class="card surface" style="margin-top:12px; padding:12px 16px; flex-direction:row; align-items:center; justify-content:space-between; gap:14px;">
        <div style="font-size:12.8px; color:#202124;">
          <strong>Prinsip Penting Fase 6:</strong> Model terbaik sekalipun tidak berguna jika hanya tersimpan sebagai file <code>.keras</code> di Google Colab.
          Deployment menjembatani hasil riset AI agar <strong>bisa dipakai langsung lewat HP/laptop siapa saja</strong>.
        </div>
        <span class="pill blue" style="white-space:nowrap;">Tidak Melatih Ulang Model</span>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S03 · PETA 4 BAGIAN & 24 SEL NOTEBOOK (2.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Peta Alur 5 Bagian & 24 Sel Notebook",
            "Alokasi waktu: 1.5 menit. Jelaskan pembagian 5 bagian selama 120 menit (termasuk segmen penutup khusus tips memilih model & pesan perjalanan Computer Science) serta keselarasan 1-to-1 dengan 24 sel pada half-code-project-3.ipynb.",
            """
      <div class="kicker">PETA PERJALANAN &middot; 120 MENIT &middot; 24 SEL NOTEBOOK</div>
      <h2>Alur 5 Bagian: Dari <span class="hl-blue">Konsep</span> Sampai <span class="hl-green">URL Live &amp; Bekal CS</span></h2>
      <div class="grid-2" style="gap:10px; margin-top:6px;">
        <div class="card tint-blue" style="padding:11px 14px; gap:4px;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.4px;">Bagian 1 &middot; Konsep &amp; Pilihan Stack</strong>
            <span class="pill blue">21m &middot; S05–S12</span>
          </div>
          <p style="font-size:11.6px; margin:0;">4 pola deployment, simulator pilih platform (Streamlit Cloud vs HF Spaces vs Gradio), <em>Training-Serving Skew</em>, &amp; <em>Guardrail</em>.</p>
        </div>
        <div class="card tint-red" style="padding:11px 14px; gap:4px;">
          <div class="card-top-bar bar-red"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.4px;">Bagian 2 &middot; Mesin Inferensi Produksi</strong>
            <span class="pill red">21m &middot; Sel 03–12</span>
          </div>
          <p style="font-size:11.6px; margin:0;">Step 0–3: muat zip P07, tulis <code>inference_utils.py</code>, tes anti-skew <code>10/10</code> identik, simulasi threshold, &amp; benchmark CPU.</p>
        </div>
        <div class="card tint-yellow" style="padding:11px 14px; gap:4px;">
          <div class="card-top-bar bar-yellow"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.4px;">Bagian 3 &middot; Dashboard 4-Tab &amp; 3 Bahasa</strong>
            <span class="pill yellow">29m &middot; Sel 14–19</span>
          </div>
          <p style="font-size:11.6px; margin:0;">Step 4–5: <code>i18n.py</code> (ID/EN/DE), aturan anti-OOM, bedah 4 Tab nyata (<strong>Home · Train · Validation · Test</strong>), smoke test &amp; preview.</p>
        </div>
        <div class="card tint-green" style="padding:11px 14px; gap:4px;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.4px;">Bagian 4 &middot; Deploy Cloud &amp; Monitoring</strong>
            <span class="pill green">27m &middot; Sel 21–24</span>
          </div>
          <p style="font-size:11.6px; margin:0;">Step 6–7: deploy Streamlit Cloud &amp; HF Spaces, klinik 5 error umum, monitoring Drift, 6 Gates, &amp; <code>FrozenVision.zip</code>.</p>
        </div>
      </div>
      <div class="card tint-blue" style="margin-top:9px; padding:10px 14px; flex-direction:row; justify-content:space-between; align-items:center; border:1.5px solid #4285F4;">
        <div style="font-size:12px;"><strong>Bagian 5 &middot; Segmen Penutup Khusus (15m &middot; S36–S39):</strong> Tips &amp; Trik Pengambilan Keputusan Memilih Model + Kapan Perbaiki Data vs Ganti Model + Pesan Perjalanan Proyek Computer Science!</div>
        <span class="pill blue" style="white-space:nowrap;">Request Peserta ★</span>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S04 · KONTRAK INPUT P07 & 3 KRITERIA SUKSES (2.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Kontrak Input P07 & 3 Kriteria Sukses",
            "Alokasi waktu: 2.0 menit. Pastikan peserta tahu file input apa saja yang dibawa dari P07 dan 3 ukuran keberhasilan di akhir sesi P08.",
            f"""
      <div class="kicker">HANDOFF P07 &rarr; P08 &middot; TARGET AKHIR SESI</div>
      <h2>Input Handoff &amp; <span class="hl-blue">3 Kriteria Sukses</span> Deployment</h2>
      <div class="split-45-55" style="gap:16px; margin-top:6px;">
        <div class="card surface" style="padding:14px 16px; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <h3 style="margin:0; font-size:15px;">📦 Input Wajib dari P07</h3>
          <p style="font-size:12px; margin:0; color:#5F6368;">Cukup unggah 1 file <code>FrozenVision_model_results.zip</code> (plus opsional <code>FrozenVision_dataset.zip</code> untuk 5 foto contoh &amp; 40 foto Test Explorer):</p>
          <ul style="margin:2px 0 0 16px; font-size:12px; line-height:1.55;">
            <li><code>models/model_final.keras</code> — CNN 4 blok GAP (<strong>{size_mb} MB</strong>, <strong>{params:,}</strong> params)</li>
            <li><code>model_card.json</code> — kontrak input <code>(512,512,3)</code>, 5 kelas, &amp; layer <code>relu_4</code></li>
            <li><code>04_eval_report.json</code> — skor resmi Test Set (Polos <strong>{polos_acc:.0f}%</strong> vs Ramai <strong>{ramai_acc:.0f}%</strong>)</li>
            <li><code>04_test_predictions.csv</code> — 40 baris prediksi untuk simulator guardrail</li>
          </ul>
        </div>
        <div style="display:flex; flex-direction:column; gap:10px;">
          <div class="card tint-green" style="padding:11px 14px; gap:3px;">
            <strong style="font-size:13.2px; color:#137333;">1. Bebas Training-Serving Skew (10/10 Cocok)</strong>
            <span style="font-size:11.8px;">Modul <code>inference_utils.py</code> memproses foto kamera HP 100% identik dengan P06 (EXIF + Letterbox <code>512&times;512</code>, selisih probabilitas &lt; 1%).</span>
          </div>
          <div class="card tint-blue" style="padding:11px 14px; gap:3px;">
            <strong style="font-size:13.2px; color:#1A73E8;">2. Web Dashboard 4-Tab + 3 Bahasa (ID/EN/DE)</strong>
            <span style="font-size:11.8px;">Menampilkan <strong>Beranda (Live) · Training · Validasi · Pengujian (40-Foto Explorer + Analisis Output)</strong> dengan pemilih bahasa ID/EN/DE mulus.</span>
          </div>
          <div class="card tint-yellow" style="padding:11px 14px; gap:3px;">
            <strong style="font-size:13.2px; color:#8A5A00;">3. Paket Siap Deploy Gratis ke Cloud (2 Jalur)</strong>
            <span style="font-size:11.8px;">Tersedia <code>FrozenVision.zip</code> (&lt; 25 MB/file) lengkap dengan <code>requirements.txt</code> (<code>tensorflow-cpu</code>) &amp; <code>Dockerfile</code> untuk Streamlit Cloud / HF Spaces.</span>
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S05 · PEMBATAS BAGIAN 1 (1.5m)
    # ------------------------------------------------------------------
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="BAGIAN 1 &middot; KONSEP MODEL DEPLOYMENT &amp; PILIHAN STACK",
            title="Mengapa &amp; Bagaimana Men-Deploy Model CNN?",
            description="Memahami jembatan dari file eksperimen (.keras) menuju aplikasi web ramah pengguna, membandingkan platform hosting gratis, serta mencegah jebakan Training-Serving Skew.",
            chips=[
                ("01", "Streamlit vs Gradio vs FastAPI", "Bandingkan 4 pola & pilih jalur hosting termudah"),
                ("02", "Training-Serving Skew", "Cegah EXIF terputar, stretch paksa, & /255 ganda"),
                ("03", "Threshold & Closed-Set", "Pasang sabuk pengaman RAGU sebelum live"),
            ],
            footer_label=footer,
            data_title="Bagian 1: Konsep Model Deployment",
            notes="Alokasi waktu: 1.0 menit. Pembatas Bagian 1: kita bahas konsep inti deployment dulu sebelum menyentuh kode agar paham 'kenapa' di balik setiap file.",
        )
    )

    # ------------------------------------------------------------------
    # S06 · MENGAPA .KERAS DI NOTEBOOK BELUM CUKUP (3.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Mengapa File .keras di Notebook Belum Cukup?",
            "Alokasi waktu: 2.5 menit. Bandingkan pengalaman memakai model lewat notebook Colab melawan aplikasi web sederhana agar peserta melihat nilai nyata deployment.",
            """
      <div class="kicker">BAGIAN 1.1 &middot; DARI EKSPERIMEN KE PRODUK NYATA</div>
      <h2>Notebook Eksperimen vs <span class="hl-green">Aplikasi Web Deployment</span></h2>
      <div class="grid-2" style="gap:16px; margin-top:8px;">
        <div class="card tint-red" style="padding:16px 18px; gap:9px;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red" style="width:fit-content;">KONDISI SEBELUM DEPLOY (P07)</span>
          <h3 style="margin:0;">Hanya File <code>model_final.keras</code> di Colab</h3>
          <ul style="margin:0 0 0 16px; font-size:12.4px; line-height:1.6;">
            <li>Pengguna harus buka Google Colab &amp; klik <em>Run all</em> setiap mau menebak 1 foto.</li>
            <li>Runtime Colab mati otomatis setelah idle &rarr; tidak punya alamat URL permanen.</li>
            <li>Orang non-IT (dosen, teman, klien) langsung bingung melihat kode Python.</li>
            <li>Rentan salah preprocessing jika setiap orang menulis ulang fungsi <code>resize()</code>.</li>
          </ul>
        </div>
        <div class="card tint-green" style="padding:16px 18px; gap:9px;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="width:fit-content;">SETELAH MODEL DEPLOYMENT (P08)</span>
          <h3 style="margin:0;">Simple Web &amp; Dashboard Siap Buka di HP</h3>
          <ul style="margin:0 0 0 16px; font-size:12.4px; line-height:1.6;">
            <li>Cukup kirim <strong>1 tautan URL publik</strong> (mis. <code>*.streamlit.app</code>) &rarr; langsung terbuka di browser HP!</li>
            <li>Bisa foto figurin langsung pakai <strong>kamera HP</strong> atau upload file dalam 2 klik.</li>
            <li>Preprocessing terkunci rapi di balik layar (anti-skew) + hasil tampil dengan bar probabilitas &amp; Grad-CAM.</li>
            <li>Menjadi <strong>bukti portofolio nyata</strong> yang bisa dicoba langsung saat presentasi.</li>
          </ul>
        </div>
      </div>
      <div class="card surface" style="margin-top:12px; padding:10px 15px;">
        <div style="font-size:12.4px; color:#3C4043;">
          <strong>Analogi Sehari-hari:</strong> Melatih CNN di P07 ibarat meracik resep kopi terbaik di dapur lab.
          <strong>Model Deployment</strong> adalah membuka kedai depannya agar pelanggan tinggal pesan lewat menu tanpa masuk ke dapur!
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S07 · 4 POLA MODEL DEPLOYMENT DI INDUSTRI (3.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "4 Pola Model Deployment di Dunia Nyata",
            "Alokasi waktu: 2.5 menit. Kenalkan 4 pola deployment utama dan jelaskan mengapa Web App / Dashboard (Streamlit) paling ideal untuk proyek kita saat ini.",
            """
      <div class="kicker">BAGIAN 1.2 &middot; ARSITEKTUR DEPLOYMENT</div>
      <h2>4 Pola <span class="hl-blue">Model Deployment</span> (dan Mana Pilihan Kita?)</h2>
      <div class="grid-2" style="gap:12px; margin-top:6px;">
        <div class="card surface" style="padding:13px 15px; gap:5px;">
          <div class="card-top-bar bar-yellow"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:14px;">1. Batch Script (Offline)</strong>
            <span class="pill yellow">Terjadwal</span>
          </div>
          <p style="font-size:11.8px; margin:0; color:#5F6368;">Memproses ribuan foto di folder sekaligus setiap malam lalu menyimpan tabel CSV. Tidak ada tampilan web interaktif.</p>
          <div style="font-size:11px; color:#202124;"><strong>Contoh:</strong> Audit kualitas katalog gudang tiap tengah malam.</div>
        </div>
        <div class="card tint-green" style="padding:13px 15px; gap:5px; border:2px solid #34A853;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:14px; color:#137333;">2. Web App &amp; Dashboard ★ PILIHAN KITA</strong>
            <span class="pill green">100% Python</span>
          </div>
          <p style="font-size:11.8px; margin:0; color:#202124;">Antarmuka web + grafik KPI + upload/kamera dibangun 100% dengan Python (<strong>Streamlit</strong> / Gradio) tanpa HTML/JS rumit.</p>
          <div style="font-size:11px; color:#137333;"><strong>Contoh:</strong> FrozenVision &mdash; 4-Tab (Home &middot; Train &middot; Val &middot; Test) + 3 Bahasa (ID/EN/DE).</div>
        </div>
        <div class="card surface" style="padding:13px 15px; gap:5px;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:14px;">3. REST API Server (FastAPI / Flask)</strong>
            <span class="pill blue">Backend Industri</span>
          </div>
          <p style="font-size:11.8px; margin:0; color:#5F6368;">Model hanya diekspos sebagai endpoint JSON <code>POST /predict</code> agar bisa dipanggil aplikasi Android, iOS, atau website lain.</p>
          <div style="font-size:11px; color:#202124;"><strong>Catatan:</strong> Butuh tim frontend terpisah untuk tampilan layar.</div>
        </div>
        <div class="card surface" style="padding:13px 15px; gap:5px;">
          <div class="card-top-bar bar-red"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:14px;">4. Edge / Browser (On-Device)</strong>
            <span class="pill red">Offline di HP</span>
          </div>
          <p style="font-size:11.8px; margin:0; color:#5F6368;">Model dikonversi (mis. TFLite / ONNX Web) agar berjalan langsung di chip HP/browser tanpa server cloud.</p>
          <div style="font-size:11px; color:#202124;"><strong>Catatan:</strong> Konversi &amp; Grad-CAM di JavaScript lebih rumit untuk pemula.</div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S08 · SIMULATOR #1: PEMILIH STACK & PLATFORM HOSTING (4.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Simulator Pemilih Stack & Platform Hosting",
            "Alokasi waktu: 4.0 menit. Klik keempat opsi stack (Streamlit Cloud, Hugging Face Spaces Docker, Gradio, FastAPI) agar peserta memahami kelebihan, RAM gratis, dan alasan kita memilih Streamlit.",
            """
      <div class="kicker">BAGIAN 1.3 &middot; SIMULATOR INTERAKTIF #1 &middot; PERBANDINGAN PLATFORM</div>
      <h2>Pilih Stack &amp; Platform <span class="hl-blue">Deploy Gratis</span> yang Paling Pas</h2>
      <div class="split-40-60" style="gap:14px; margin-top:6px;">
        <div style="display:flex; flex-direction:column; gap:8px;">
          <button type="button" class="cand-btn p08-stack-btn" data-stack="streamlit_cloud" onclick="selectStackP08('streamlit_cloud')">
            <div style="display:flex; justify-content:space-between; width:100%;">
              <strong style="font-size:13px;">1. Streamlit + Streamlit Cloud ★</strong>
              <span class="pill blue" style="font-size:9.2px;">Utama</span>
            </div>
            <span style="font-size:11px; color:#5F6368;">0 Docker &middot; 0 Terminal &middot; Dashboard 3-Tab lengkap</span>
          </button>
          <button type="button" class="cand-btn p08-stack-btn" data-stack="hf_docker" onclick="selectStackP08('hf_docker')">
            <div style="display:flex; justify-content:space-between; width:100%;">
              <strong style="font-size:13px;">2. Streamlit + HF Spaces (Docker)</strong>
              <span class="pill green" style="font-size:9.2px;">16 GB RAM</span>
            </div>
            <span style="font-size:11px; color:#5F6368;">Cadangan anti-OOM &middot; Dockerfile otomatis dari Colab</span>
          </button>
          <button type="button" class="cand-btn p08-stack-btn" data-stack="gradio_hf" onclick="selectStackP08('gradio_hf')">
            <div style="display:flex; justify-content:space-between; width:100%;">
              <strong style="font-size:13px;">3. Gradio + HF Spaces (Native)</strong>
              <span class="pill yellow" style="font-size:9.2px;">Prototipe Kilat</span>
            </div>
            <span style="font-size:11px; color:#5F6368;">Paling ringkas (~50 baris) &middot; link Colab 72 jam</span>
          </button>
          <button type="button" class="cand-btn p08-stack-btn" data-stack="fastapi_api" onclick="selectStackP08('fastapi_api')">
            <div style="display:flex; justify-content:space-between; width:100%;">
              <strong style="font-size:13px;">4. FastAPI REST API + Frontend</strong>
              <span class="pill red" style="font-size:9.2px;">Industri</span>
            </div>
            <span style="font-size:11px; color:#5F6368;">Endpoint JSON /predict untuk mobile/web terpisah</span>
          </button>
        </div>
        <div id="p08-stack-detail" class="card surface" style="padding:15px 17px; justify-content:flex-start;">
          <!-- Diisi otomatis oleh selectStackP08() -->
        </div>
      </div>
""",
            footer,
            slide_id="slide-sim-stack",
        )
    )

    # ------------------------------------------------------------------
    # S09 · STRATEGI BUILD ONCE, DEPLOY ANYWHERE (3.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Strategi Build Once, Deploy Anywhere",
            "Alokasi waktu: 2.5 menit. Perlihatkan grafik RAM gratis 3 jalur dan tekankan bahwa 1 folder FrozenVision/ dari notebook kita langsung bisa berjalan di lokal, Streamlit Cloud, maupun Hugging Face Spaces.",
            """
      <div class="kicker">BAGIAN 1.4 &middot; STRATEGI HOSTING ANTI-GAGAL</div>
      <h2>Strategi <span class="hl-green">Build Once, Deploy Anywhere</span> (1 Folder, 3 Jalur)</h2>
      <div class="split-60-40" style="gap:14px; margin-top:6px;">
        <div class="card surface" style="padding:12px 14px; justify-content:center;">
          <img src="assets/P08/04_hosting_ram_compare.png" alt="Perbandingan RAM Gratis" style="width:100%; border-radius:8px;" />
        </div>
        <div style="display:flex; flex-direction:column; gap:9px;">
          <div class="card tint-blue" style="padding:11px 13px; gap:3px;">
            <strong style="font-size:12.6px; color:#1A73E8;">Jalur A (Utama) &middot; Streamlit Cloud</strong>
            <span style="font-size:11.3px;">Paling gampang (tanpa Dockerfile). Aman bagi model <strong>1.19 MB</strong> kita asalkan pakai <code>tensorflow-cpu</code> + <code>@st.cache_resource</code> + Python 3.11.</span>
          </div>
          <div class="card tint-green" style="padding:11px 13px; gap:3px;">
            <strong style="font-size:12.6px; color:#137333;">Jalur B (Cadangan) &middot; HF Spaces Docker</strong>
            <span style="font-size:11.3px;">Punya <strong>16 GB RAM gratis</strong>! Notebook sudah menyertakan <code>Dockerfile</code> port <code>7860</code> siap upload &rarr; 100% bebas OOM.</span>
          </div>
          <div class="card tint-yellow" style="padding:11px 13px; gap:3px;">
            <strong style="font-size:12.6px; color:#8A5A00;">Jalur C (Uji Kelas) &middot; Lokal / Colab</strong>
            <span style="font-size:11.3px;">Jalankan <code>streamlit run app.py</code> di laptop atau preview cepat di Colab sebelum upload permanen.</span>
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S10 · MUSUH #1 DEPLOYMENT: TRAINING-SERVING SKEW (4.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Musuh #1 Deployment: Training-Serving Skew",
            "Alokasi waktu: 3.5 menit. Tunjukkan bukti eksperimen nyata pada IMG_6841 (Anna): preprocessing benar menghasilkan Anna 61.5%, sedangkan bug membagi /255 dua kali langsung menghancurkan prediksi menjadi Sven 22.3%.",
            f"""
      <div class="kicker">BAGIAN 1.5 &middot; BUG PALING MEMATIKAN SAAT DEPLOY</div>
      <h2>Musuh #1 Deployment: <span class="hl-red">Training-Serving Skew</span></h2>
      <div class="card surface" style="padding:10px 14px; margin-top:4px; align-items:center;">
        <img src="assets/P08/01_antiskew_visual_compare.png" alt="Bukti Training-Serving Skew" style="width:94%; border-radius:8px;" />
      </div>
      <div class="grid-3" style="gap:10px; margin-top:8px;">
        <div class="card tint-red" style="padding:9px 12px; gap:2px;">
          <strong style="font-size:11.8px; color:#C5221F;">Jebakan 1: Lupa EXIF Transpose</strong>
          <span style="font-size:11px;">Foto kamera HP portrait sering tersimpan miring 90&deg;. Tanpa <code>ImageOps.exif_transpose()</code>, figurin terbaca tidur!</span>
        </div>
        <div class="card tint-yellow" style="padding:9px 12px; gap:2px;">
          <strong style="font-size:11.8px; color:#8A5A00;">Jebakan 2: Stretch Paksa</strong>
          <span style="font-size:11px;"><code>resize((512,512))</code> tanpa padding membuat figurin gepeng, padahal P06 melatihnya dengan Letterbox abu <code>(215,215,215)</code>.</span>
        </div>
        <div class="card tint-blue" style="padding:9px 12px; gap:2px;">
          <strong style="font-size:11.8px; color:#1A73E8;">Jebakan 3: Double Rescaling</strong>
          <span style="font-size:11px;"><code>Rescaling(1./255)</code> sudah ada di dalam <code>model_final.keras</code>! Membagi <code>/255</code> lagi membuat gambar {bug.get('filename', 'IMG_6841')} salah tebak <strong>{bug.get('clean_pred', 'Anna')} &rarr; {bug.get('double_rescale_pred', 'Sven')}</strong>.</span>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S11 · GUARDRAIL PRODUKSI: THRESHOLD & CLOSED-SET (3.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Guardrail Produksi: Confidence Threshold & Closed-Set",
            "Alokasi waktu: 3.0 menit. Jelaskan mengapa Softmax 5 kelas tidak pernah bilang 'tidak tahu' secara alami, sehingga kita wajib menambahkan Confidence Threshold Guardrail dan disclaimer Closed-Set di UI.",
            """
      <div class="kicker">BAGIAN 1.6 &middot; DESAIN PENGAMAN APLIKASI</div>
      <h2>Sabuk Pengaman Produksi: <span class="hl-yellow">Guardrail</span> &amp; <span class="hl-red">Closed-Set</span></h2>
      <div class="grid-2" style="gap:15px; margin-top:8px;">
        <div class="card tint-green" style="padding:15px 17px; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <h3 style="margin:0; font-size:15px;">🛡️ Confidence Threshold Guardrail</h3>
          <p style="font-size:12.2px; margin:0;">Daripada selalu memaksa menampilkan jawaban meskipun probabilitas tertinggi cuma <code>31%</code>, <strong>FrozenVision</strong> memasang ambang batas (default <strong><code>50%</code></strong>):</p>
          <div style="background:#FFF; border-radius:8px; padding:10px 12px; border:1px solid #A8DAB5; font-size:12px;">
            <div style="margin-bottom:6px;"><strong style="color:#137333;">✓ Confidence &ge; 50% &rarr; STATUS: YAKIN / CONFIDENT / SICHER</strong><br/><span style="color:#5F6368;">Tampilkan prediksi karakter secara tegas.</span></div>
            <div><strong style="color:#8A5A00;">⚠ Confidence &lt; 50% &rarr; STATUS: RAGU / UNCERTAIN / UNSICHER</strong><br/><span style="color:#5F6368;">Minta verifikasi manusia + sarankan foto ulang di latar lebih polos.</span></div>
          </div>
          <div style="margin-top:auto; background:#FFFFFF; border:1px dashed #34A853; border-radius:8px; padding:9px 11px; font-size:11.4px;">
            <strong>Efek Nyata di 40 Foto Test Set:</strong> Tanpa guardrail akurasi <code>37.5%</code> &rarr; dengan Guardrail <code>50%</code>, akurasi foto terjawab langsung naik ke <strong><code>54.5%</code> (+17.0 pp)</strong>!
          </div>
        </div>
        <div class="card tint-yellow" style="padding:15px 17px; gap:8px;">
          <div class="card-top-bar bar-yellow"></div>
          <h3 style="margin:0; font-size:15px;">🚧 Batasan Closed-Set &amp; Kejujuran Grad-CAM</h3>
          <ul style="margin:0 0 0 16px; font-size:12px; line-height:1.55;">
            <li><strong>Closed-Set Classifier:</strong> Output Softmax 5 kelas selalu berjumlah <code>100%</code>. Foto di luar 5 karakter tetap dipaksa masuk salah satu kelas!</li>
            <li><strong>Solusi di UI:</strong> Banner peringatan <em>Closed-Set</em> permanen di Sidebar + Guardrail <code>50%</code>.</li>
            <li><strong>Disclaimer Grad-CAM:</strong> Peta panas hanya indikasi fokus visual kasar, <strong>bukan bukti sebab-akibat (kausal)</strong>.</li>
          </ul>
          <div style="margin-top:auto; background:#FFFFFF; border:1px solid #FDE293; border-radius:8px; padding:9px 11px; font-size:11.2px;">
            <div style="font-weight:800; color:#8A5A00; margin-bottom:4px;">CONTOH JEBAKAN CLOSED-SET:</div>
            <div style="display:flex; align-items:center; justify-content:space-between; gap:6px; font-family:var(--font-code); font-size:10.6px;">
              <span class="pill yellow">Foto Kucing</span>
              <span>&rarr;</span>
              <span class="pill red">Anna 44%</span>
              <span>&rarr;</span>
              <span class="pill green">Guardrail: RAGU ✓</span>
            </div>
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S12 · Q&A #1 CEK PEMAHAMAN (2.0m)
    # ------------------------------------------------------------------
    slides.append(
        make_qa_slide(
            qa_id="qa1",
            qa_num=1,
            kicker="CEK PEMAHAMAN #1 &middot; BAGIAN 1 KONSEP DEPLOYMENT",
            title_html="Diagnosis Bug <span class='hl-red'>Training-Serving Skew</span>",
            question_html="Saat memindahkan <code>model_final.keras</code> ke web Streamlit, seorang pengembang menulis <code>x = np.array(img) / 255.0</code> sebelum memanggil <code>model(x)</code>. Padahal di P07 layer pertama model sudah memiliki <code>Rescaling(1./255)</code>. Apa akibatnya?",
            choices=[
                "A. Prediksi menjadi lebih akurat karena piksel sudah dinormalisasi dua kali dengan ketat.",
                "B. Nilai piksel menyusut menjadi 0.000–0.0039 (hampir hitam total) sehingga prediksi CNN rusak.",
                "C. Streamlit langsung menolak menjalankan kode dan menampilkan error merah otomatis.",
            ],
            answer_html="<strong>Jawaban Tepat: B.</strong> Karena model sudah membagi <code>1/255</code> di dalam layer pertamanya, membagi <code>255.0</code> lagi di luar membuat angka piksel jatuh ke <code>~0.002</code> (hampir nol). Model tidak error — justru diam-diam mengeluarkan prediksi salah! Bukti nyata pada <code>IMG_6841</code>: Anna <code>61.5%</code> langsung rusak menjadi Sven <code>22.3%</code>.",
            vis_q_html='<div style="font-size:12px; font-weight:700; color:#5F6368; margin-bottom:8px;">JEJAK ANGKA PIKSEL (BUG /255 GANDA)</div><div style="font-family:var(--font-code); font-size:12.5px; background:#FCE8E6; border:1px solid #F6AEA9; border-radius:10px; padding:14px; line-height:1.7; text-align:left;">Piksel asli: <strong>200</strong><br/>&rarr; Luar model (/255): <strong>0.784</strong><br/>&rarr; Dalam model (/255 lagi): <strong>0.00307</strong><br/>&rarr; Di mata CNN: <em>foto gelap gulita!</em></div>',
            vis_a_html='<img src="assets/P08/01_antiskew_visual_compare.png" alt="Bukti Anti-Skew" style="width:100%; border-radius:8px; border:1px solid #DADCE0;" /><div style="font-size:11px; color:#137333; font-weight:700; margin-top:6px;">Solusi: Kirim array uint8 [0..255] -> float32 via inference_utils.py!</div>',
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Minta peserta menebak opsi A/B/C sebelum membuka jawaban. Tekankan bahwa Training-Serving Skew adalah silent bug — tidak bikin crash tapi bikin akurasi anjlok.",
            bar_color="red",
            correct_choice="B",
            data_title="Cek Pemahaman #1: Training-Serving Skew",
        )
    )

    # ------------------------------------------------------------------
    # S13 · PEMBATAS BAGIAN 2 (1.5m)
    # ------------------------------------------------------------------
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-red",
            kicker="BAGIAN 2 &middot; MESIN INFERENSI PRODUKSI (STEP 0 – STEP 3)",
            title="Membangun &amp; Menguji <code>inference_utils.py</code>",
            description="Memisahkan logika AI dari tampilan web agar 100% seragam dengan P06–P07, memverifikasi 0 skew pada 10 foto uji, serta mengukur guardrail dan kecepatan CPU.",
            chips=[
                ("0", "Muat Handoff Model", "Ekstrak model_final.keras & model_card.json"),
                ("1–2", "inference_utils & Anti-Skew", "Uji 10/10 kelas identik (<1% selisih)"),
                ("3", "Guardrail & Benchmark", "Sapu threshold 30–80% & ukur latency ms"),
            ],
            footer_label=footer,
            data_title="Bagian 2: Mesin Inferensi Produksi",
            notes="Alokasi waktu: 1.0 menit. Masuk ke praktik inti Bagian 2 (Sel 03 sampai Sel 12 di half-code-project-3.ipynb).",
        )
    )

    # ------------------------------------------------------------------
    # S14 · STEP 0 SETUP COLAB & MUAT INPUT P07 (3.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Step 0: Setup Colab & Muat Input P07",
            "Alokasi waktu: 3.0 menit. Jelaskan Sel 03 dan Sel 04: auto-detect Colab vs lokal, opsi Google Drive, ekstraksi zip ber-stamp anti-cache basi, dan pembacaan kontrak model_card.json.",
            f"""
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 2.1 &middot; STEP 0 PERSIAPAN</div>
          <h2 style="margin-bottom:0;">Setup Colab &amp; Muat <span class="hl-blue">FrozenVision_model_results.zip</span></h2>
        </div>
        <div style="display:flex; gap:6px;">
          <span class="pill blue">SEL 03 · Setup</span>
          <span class="pill blue">SEL 04 · Load Zip</span>
        </div>
      </div>
      <div class="split-55-45" style="gap:14px; margin-top:8px;">
        <div class="card surface" style="padding:13px 15px; gap:8px;">
          <div style="font-size:11px; font-weight:800; color:#1A73E8;">ALUR OTOMATIS SEL 03–04 (TANPA EDIT PATH MANUAL)</div>
          <pre style="margin:0; font-size:10.8px; line-height:1.48; background:#202124; color:#E8EAED; padding:11px 13px; border-radius:9px; overflow:hidden;"><code># Pengaturan Colab (Sel 03)
USE_GOOGLE_DRIVE = False  # @param {{type:"boolean"}}
AUTO_DOWNLOAD_COLAB = True

# Sel 04 otomatis mencari &amp; ekstrak:
# 1. FrozenVision_model_results.zip (wajib -&gt; model &amp; metrik)
# 2. FrozenVision_dataset.zip       (disarankan -&gt; 5 contoh &amp; 40 Test)
MODEL_CARD = json.loads(CARD_SRC.read_text())
CLASS_NAMES = list(MODEL_CARD["classes"])</code></pre>
          <div style="font-size:11.6px; color:#5F6368;">
            <strong>Anti-Cache Basi:</strong> Fungsi <code>_extract_if_zip()</code> mencatat ukuran &amp; timestamp file zip (<code>.zip_stamp.json</code>), sehingga jika Anda mengunggah versi P07 baru, folder otomatis diperbarui.
          </div>
        </div>
        <div class="card tint-green" style="padding:14px 16px; gap:8px;">
          <div class="card-top-bar bar-green"></div>
          <strong style="font-size:13.5px; color:#137333;">✓ Output Nyata Sel 04</strong>
          <div style="font-family:var(--font-code); font-size:11px; background:#FFF; border:1px solid #A8DAB5; border-radius:8px; padding:10px 11px; line-height:1.65;">
            Model FrozenVision : <strong>{d['model_name']}</strong> ({size_mb} MB)<br/>
            Kelas (5)          : {d['classes']}<br/>
            Prediksi Test      : 40 baris (Acc={acc:.1f}%, F1={f1:.1f}%)<br/>
            Dataset Uji        : Tersedia (dataset-final/)
          </div>
          <div style="font-size:11.6px; color:#202124; margin-top:2px;">
            <strong>Catatan Penting:</strong> Seluruh nama kelas dibaca dinamis dari <code>model_card.json</code> — tidak di-hardcode!
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S15 · STEP 1 ARSITEKTUR 5 TAHAP inference_utils.py (4.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Step 1: Arsitektur 5 Tahap inference_utils.py",
            "Alokasi waktu: 4.0 menit. Jelaskan pola desain 'Separation of Concerns': memisahkan logika AI di inference_utils.py agar bisa dipakai ulang oleh Streamlit, CLI, maupun notebook.",
            """
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 2.2 &middot; STEP 1 MODUL INFERENSI MANDIRI</div>
          <h2 style="margin-bottom:0;">Arsitektur 5 Tahap <span class="hl-red">inference_utils.py</span></h2>
        </div>
        <div style="display:flex; gap:6px;">
          <span class="pill blue">SEL 06 · Tulis Modul</span>
          <span class="pill blue">SEL 07 · Cek Kontrak</span>
        </div>
      </div>
      <div style="display:grid; grid-template-columns:repeat(5, 1fr); gap:8px; margin-top:8px;">
        <div class="card tint-blue" style="padding:10px; gap:4px; text-align:center;">
          <span class="pill blue" style="margin:0 auto;">1. EXIF</span>
          <strong style="font-size:11.8px;">Tegakkan Foto</strong>
          <span style="font-size:10.6px;"><code>exif_transpose()</code> &rarr; <code>RGB</code></span>
        </div>
        <div class="card tint-yellow" style="padding:10px; gap:4px; text-align:center;">
          <span class="pill yellow" style="margin:0 auto;">2. LETTERBOX</span>
          <strong style="font-size:11.8px;">Pad 512&times;512</strong>
          <span style="font-size:10.6px;"><code>ImageOps.pad</code> abu <code>(215,215,215)</code></span>
        </div>
        <div class="card tint-red" style="padding:10px; gap:4px; text-align:center;">
          <span class="pill red" style="margin:0 auto;">3. TENSOR</span>
          <strong style="font-size:11.8px;">Tanpa /255!</strong>
          <span style="font-size:10.6px;"><code>(1,512,512,3)</code> <code>float32</code> 0–255</span>
        </div>
        <div class="card tint-green" style="padding:10px; gap:4px; text-align:center;">
          <span class="pill green" style="margin:0 auto;">4. CNN+CAM</span>
          <strong style="font-size:11.8px;">Prediksi &amp; Fokus</strong>
          <span style="font-size:10.6px;">Softmax 5 kelas + <code>GradientTape</code> <code>relu_4</code></span>
        </div>
        <div class="card surface" style="padding:10px; gap:4px; text-align:center; border:1.5px solid #34A853;">
          <span class="pill green" style="margin:0 auto;">5. GUARDRAIL</span>
          <strong style="font-size:11.8px;">YAKIN / RAGU</strong>
          <span style="font-size:10.6px;">Bandingkan <code>conf &ge; thr</code> + <code>gc.collect()</code></span>
        </div>
      </div>
      <div class="card surface" style="margin-top:9px; padding:10px 14px; flex-direction:row; align-items:center; justify-content:space-between; gap:8px;">
        <span style="font-size:11px; font-weight:800; color:#5F6368;">JEJAK BENTUK 1 FOTO:</span>
        <span class="pill blue">HP 3024&times;4032</span><span>&rarr;</span>
        <span class="pill yellow">Letterbox 512&times;512</span><span>&rarr;</span>
        <span class="pill red">(1, 512, 512, 3) float32</span><span>&rarr;</span>
        <span class="pill green">Softmax (5,) + Heatmap</span>
      </div>
      <div class="grid-2" style="gap:12px; margin-top:9px;">
        <div class="card surface" style="padding:11px 14px; gap:4px;">
          <strong style="font-size:12.4px; color:#1A73E8;">Kenapa Dipisah dari <code>app.py</code>?</strong>
          <p style="font-size:11.6px; margin:0; color:#3C4043;">Jika besok Anda ingin mengganti tampilan web dari Streamlit ke REST API FastAPI, mesin <code>inference_utils.py</code> <strong>tidak perlu diubah sedikit pun</strong> (prinsip <em>Separation of Concerns</em>).</p>
        </div>
        <div class="card surface" style="padding:11px 14px; gap:4px;">
          <strong style="font-size:12.4px; color:#137333;">Verifikasi Otomatis di Sel 07</strong>
          <p style="font-size:11.6px; margin:0; color:#3C4043;">Sel 07 otomatis menjalankan <code>assert</code>: input <code>(512,512,3)</code>, output <code>(5,)</code>, dan memastikan layer <code>Rescaling(1./255)</code> aktif di dalam model.</p>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S16 · STEP 2 BUKTI UJI ANTI-SKEW (3.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Step 2: Bukti Uji Anti-Skew (10/10 Identik P07)",
            "Alokasi waktu: 3.0 menit. Tunjukkan hasil nyata eksekusi Sel 09: 10/10 foto Test Set menghasilkan prediksi 100% identik dengan P07 (selisih maks hanya 0.46%).",
            f"""
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 2.3 &middot; STEP 2 QUALITY GATE ANTI-SKEW</div>
          <h2 style="margin-bottom:0;">Verifikasi Nyata: <span class="hl-green">10/10 Kelas Identik P07</span></h2>
        </div>
        <span class="pill blue">SEL 09 · Anti-Skew Check</span>
      </div>
      <div class="grid-3" style="gap:11px; margin-top:6px; flex:none;">
        <div class="card tint-green" style="padding:11px; text-align:center; gap:2px;">
          <div style="font-size:10.5px; font-weight:800; color:#137333;">KECOCOKAN KELAS</div>
          <div style="font-size:30px; font-weight:800; color:#137333;">{antiskew['matched_classes']}/{antiskew['checked_photos']}</div>
          <div style="font-size:11px;">100.0% identik <code>04_test_predictions.csv</code></div>
        </div>
        <div class="card tint-blue" style="padding:11px; text-align:center; gap:2px;">
          <div style="font-size:10.5px; font-weight:800; color:#1A73E8;">SELISIH PROBABILITAS MAKS</div>
          <div style="font-size:30px; font-weight:800; color:#1A73E8;">{antiskew['max_prob_diff_pct']:.2f}%</div>
          <div style="font-size:11px;">Jauh di bawah batas toleransi <code>&lt; 1.0%</code></div>
        </div>
        <div class="card tint-red" style="padding:11px; text-align:center; gap:2px;">
          <div style="font-size:10.5px; font-weight:800; color:#C5221F;">SIMULASI BUG /255 GANDA</div>
          <div style="font-size:21px; font-weight:800; color:#C5221F; margin:4px 0;">{bug.get('clean_pred', 'Anna')} &rarr; {bug.get('double_rescale_pred', 'Sven')}</div>
          <div style="font-size:11px;">Conf anjlok {bug.get('clean_conf_pct', 61.5):.1f}% &rarr; {bug.get('double_rescale_conf_pct', 22.3):.1f}%!</div>
        </div>
      </div>
      <div class="split-55-45" style="gap:12px; margin-top:10px;">
        <div class="card surface" style="padding:10px 13px; gap:5px;">
          <strong style="font-size:11.6px; color:#1A73E8;">CUPLIKAN LOG AUDIT NYATA (SEL 09)</strong>
          <table class="tbl-clean">
            <thead><tr><th>Foto Uji</th><th>Evaluasi</th><th>FrozenVision</th><th>Selisih</th><th>Status</th></tr></thead>
            <tbody>
              <tr><td><code>IMG_6841</code></td><td>Anna (61.2%)</td><td>Anna (61.5%)</td><td>0.25%</td><td><span class="gate-pill gate-ok">COCOK</span></td></tr>
              <tr><td><code>IMG_6842</code></td><td>Anna (57.8%)</td><td>Anna (57.8%)</td><td>0.02%</td><td><span class="gate-pill gate-ok">COCOK</span></td></tr>
              <tr><td><code>IMG_6850</code></td><td>Christoph (88.2%)</td><td>Christoph (88.1%)</td><td>0.08%</td><td><span class="gate-pill gate-ok">COCOK</span></td></tr>
              <tr><td><code>IMG_6862</code></td><td>Anna (51.1%)</td><td>Anna (51.4%)</td><td>0.29%</td><td><span class="gate-pill gate-ok">COCOK</span></td></tr>
            </tbody>
          </table>
        </div>
        <div class="card surface" style="padding:12px 14px; gap:6px;">
          <strong style="font-size:12.4px; color:#202124;">Kenapa Ada Selisih Tipis {antiskew['max_prob_diff_pct']:.2f}% (Bukan 0.00%)?</strong>
          <p style="font-size:11.6px; margin:0; color:#3C4043; line-height:1.5;">
            Saat evaluasi, pipeline <code>tf.data</code> memakai decoder JPEG bawaan TensorFlow (<code>tf.io.decode_jpeg</code>), sedangkan aplikasi web <strong>FrozenVision</strong> memakai decoder <strong>Pillow</strong> (<code>Image.open</code>). Perbedaan pembulatan 1–2 tingkat warna JPEG antar-decoder wajar menimbulkan variasi &lt; 0.5% tanpa pernah mengubah kelas prediksi.
          </p>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S17 · STEP 3A SIMULATOR #2: CONFIDENCE THRESHOLD GUARDRAIL (4.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Step 3A: Simulator Confidence Threshold Guardrail",
            "Alokasi waktu: 4.0 menit. Ajak peserta menggeser slider threshold 30% sampai 80% untuk melihat trade-off nyata pada 40 foto uji P07: di 50% akurasi terjawab naik dari 37.5% menjadi 54.5%.",
            """
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 2.4 &middot; SIMULATOR INTERAKTIF #2 &middot; GUARDRAIL</div>
          <h2 style="margin-bottom:0;">Trade-Off <span class="hl-green">Akurasi</span> vs <span class="hl-blue">Coverage</span> (40 Foto Uji)</h2>
        </div>
        <span class="pill blue">SEL 11 · Threshold Sweep</span>
      </div>
      <div class="split-55-45" style="gap:14px; margin-top:6px;">
        <div class="card surface" style="padding:10px 12px; justify-content:center;">
          <img src="assets/P08/02_threshold_tradeoff.png" alt="Kurva Trade-Off Threshold" style="width:100%; border-radius:8px;" />
        </div>
        <div class="card surface" style="padding:13px 15px; gap:9px;">
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13px;">Geser Confidence Threshold:</strong>
            <span id="p08-thr-val" class="pill blue" style="font-size:13px; font-weight:800;">50%</span>
          </div>
          <input id="p08-thr-slider" type="range" min="30" max="80" step="5" value="50" oninput="setThresholdP08(this.value)" style="width:100%; accent-color:#4285F4; cursor:pointer;" />
          <div style="display:flex; gap:6px; flex-wrap:wrap;">
            <button type="button" class="p08-thr-preset" data-thr="35" onclick="setThresholdP08(35)" style="padding:4px 9px; border-radius:8px; border:1px solid #DADCE0; font-size:11px; font-weight:700; cursor:pointer;">35% Longgar</button>
            <button type="button" class="p08-thr-preset" data-thr="50" onclick="setThresholdP08(50)" style="padding:4px 9px; border-radius:8px; border:1px solid #DADCE0; font-size:11px; font-weight:700; cursor:pointer;">50% Default ★</button>
            <button type="button" class="p08-thr-preset" data-thr="55" onclick="setThresholdP08(55)" style="padding:4px 9px; border-radius:8px; border:1px solid #DADCE0; font-size:11px; font-weight:700; cursor:pointer;">55% Ketat</button>
            <button type="button" class="p08-thr-preset" data-thr="60" onclick="setThresholdP08(60)" style="padding:4px 9px; border-radius:8px; border:1px solid #DADCE0; font-size:11px; font-weight:700; cursor:pointer;">60% 100% Acc</button>
          </div>
          <div style="display:flex; flex-direction:column; gap:6px; font-size:11.6px;">
            <div>
              <div style="display:flex; justify-content:space-between;"><span>Akurasi Foto Terjawab:</span><strong id="p08-thr-acc" style="color:#137333;">54.5% (+17.0 pp)</strong></div>
              <div style="height:8px; background:#ECEFF1; border-radius:999px; overflow:hidden; margin-top:3px;"><div id="p08-bar-acc" style="height:100%; width:54.5%; background:#34A853; transition:width 0.2s;"></div></div>
            </div>
            <div>
              <div style="display:flex; justify-content:space-between;"><span>Coverage (Terjawab Otomatis):</span><strong id="p08-thr-cov" style="color:#1A73E8;">27.5% (11/40)</strong></div>
              <div style="height:8px; background:#ECEFF1; border-radius:999px; overflow:hidden; margin-top:3px;"><div id="p08-bar-cov" style="height:100%; width:27.5%; background:#4285F4; transition:width 0.2s;"></div></div>
            </div>
            <div style="display:flex; justify-content:space-between; color:#5F6368;"><span>Dialihkan ke Manusia (RAGU):</span><strong id="p08-thr-ref">29 foto dicegat</strong></div>
          </div>
          <div id="p08-thr-note" style="background:#E6F4EA; border-left:4px solid #34A853; border-radius:6px; padding:8px 10px; font-size:11.2px; line-height:1.45;"></div>
        </div>
      </div>
""",
            footer,
            slide_id="slide-sim-threshold",
        )
    )

    # ------------------------------------------------------------------
    # S18 · STEP 3B BENCHMARK KECEPATAN CPU NYATA (4.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Step 3B: Benchmark Kecepatan CPU Nyata",
            "Alokasi waktu: 4.0 menit. Tunjukkan bahwa model 100% CNN kita sangat ringan (1.19 MB) dan berjalan di CPU tanpa GPU hanya ~28.5 ms per foto (~35 foto/detik), jauh lebih cepat dari kedipan mata manusia (300 ms).",
            f"""
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 2.5 &middot; STEP 3B PERFORMA PRODUKSI</div>
          <h2 style="margin-bottom:0;">Benchmark CPU Nyata: <span class="hl-green">{plain_ms:.1f} ms/foto</span> (Tanpa GPU!)</h2>
        </div>
        <span class="pill blue">SEL 12 · Latency Benchmark</span>
      </div>
      <div class="split-60-40" style="gap:14px; margin-top:6px;">
        <div class="card surface" style="padding:11px 13px; justify-content:center;">
          <img src="assets/P08/03_latency_benchmark.png" alt="Benchmark Latency CPU" style="width:100%; border-radius:8px;" />
        </div>
        <div style="display:flex; flex-direction:column; gap:9px;">
          <div class="card tint-green" style="padding:11px 13px; gap:3px;">
            <strong style="font-size:12.6px; color:#137333;">Kenapa Tidak Butuh Server GPU Mahal?</strong>
            <span style="font-size:11.4px;">Arsitektur 100% CNN 4 blok GAP kita hanya <strong>{params:,} params ({size_mb} MB)</strong> &rarr; berjalan <strong>~{plain_fps:.0f} foto/detik</strong> di CPU gratisan!</span>
          </div>
          <div class="card tint-blue" style="padding:11px 13px; gap:3px;">
            <strong style="font-size:12.6px; color:#1A73E8;">Apa Arti P95 ({plain_p95:.1f} ms / {gc_p95:.1f} ms)?</strong>
            <span style="font-size:11.4px;"><strong>P95</strong> berarti 95% permintaan selesai lebih cepat dari angka itu. Lebih jujur daripada rata-rata saja karena menangkap lonjakan sesaat.</span>
          </div>
          <div class="card tint-yellow" style="padding:11px 13px; gap:3px;">
            <strong style="font-size:12.6px; color:#8A5A00;">Kenapa Ada Warm-Up 1&times;?</strong>
            <span style="font-size:11.4px;">Prediksi pertama setelah app menyala lebih lambat (~0.5–0.7 detik) karena TensorFlow menyusun graph internal; prediksi ke-2 dst. langsung melesat <strong>{plain_ms:.1f} ms</strong>!</span>
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S19 · Q&A #2 CEK PEMAHAMAN (2.0m)
    # ------------------------------------------------------------------
    slides.append(
        make_qa_slide(
            qa_id="qa2",
            qa_num=2,
            kicker="CEK PEMAHAMAN #2 &middot; BAGIAN 2 GUARDRAIL &amp; BENCHMARK",
            title_html="Memahami Trade-Off <span class='hl-green'>Confidence Threshold</span>",
            question_html="Jika Anda menaikkan batas <em>Confidence Threshold</em> di aplikasi dari <strong>50%</strong> menjadi <strong>60%</strong> pada 40 foto uji kita, apa konsekuensi langsung yang terjadi?",
            choices=[
                "A. Akurasi foto terjawab naik ke 100%, tetapi sebagian besar foto (>90%) ditandai RAGU dan harus dicek manusia.",
                "B. Bobot CNN di dalam file model_final.keras otomatis berubah menjadi lebih pintar.",
                "C. Kecepatan inferensi CPU melambat 10 kali lipat karena model harus menghitung ulang.",
            ],
            answer_html="<strong>Jawaban Tepat: A.</strong> Threshold Guardrail tidak mengubah bobot model maupun kecepatan inferensi — ia hanya menyaring keputusan akhir! Pada ambang <code>60%</code>, hanya <code>3/40</code> foto (Coverage <code>7.5%</code>) yang lolos, namun <code>3/3</code> (<code>100%</code>) tepat. Ini adalah trade-off klasik antara <strong>Presisi</strong> vs <strong>Coverage</strong>.",
            vis_q_html='<div style="font-size:12px; font-weight:700; color:#5F6368; margin-bottom:8px;">BANDINGKAN 2 SETELAN AMBANG</div><table class="tbl-clean"><thead><tr><th>Ambang</th><th>Coverage</th><th>Akurasi Terjawab</th></tr></thead><tbody><tr><td>50% (Default)</td><td>27.5% (11/40)</td><td>54.5%</td></tr><tr><td>60% (Ketat)</td><td>7.5% (3/40)</td><td><strong>? %</strong></td></tr></tbody></table>',
            vis_a_html='<img src="assets/P08/02_threshold_tradeoff.png" alt="Trade-Off Threshold" style="width:100%; border-radius:8px; border:1px solid #DADCE0;" /><div style="font-size:11px; color:#137333; font-weight:700; margin-top:6px;">Ambang makin tinggi = makin hati-hati, makin banyak foto minta dicek manusia.</div>',
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Pastikan peserta paham bahwa threshold adalah kebijakan produk/operasional di lapisan deployment, bukan melatih ulang CNN.",
            bar_color="green",
            correct_choice="A",
            data_title="Cek Pemahaman #2: Trade-Off Guardrail",
        )
    )

    return slides
