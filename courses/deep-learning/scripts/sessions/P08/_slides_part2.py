"""Slides 20–40 for P08 Half-Project 3 v2: 4-Tab Multi-Language Dashboard (ID/EN/DE), Cloud Deploy,
Model Selection Decision Tips & Computer Science Journey Advice."""
from __future__ import annotations

import html as html_lib
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.html_shell import (  # noqa: E402
    make_cover_roadmap_slide,
    make_glossary_slide,
    make_qa_slide,
    make_references_slide,
    make_summary_3pillars_slide,
)


def _sec(title: str, notes: str, body: str, footer: str, *, extra_cls: str = "", slide_id: str = "") -> str:
    id_attr = f' id="{slide_id}"' if slide_id else ""
    cls = f"slide {extra_cls}".strip()
    return f"""
    <section class="{cls}"{id_attr} data-title="{html_lib.escape(title)}" data-notes="{html_lib.escape(notes)}">
      {body}
      <div class="slide-footer"><span>{html_lib.escape(footer)}</span><span>__NUM__</span></div>
    </section>
"""


def build_part2_slides(d: dict, footer: str) -> list[str]:
    slides: list[str] = []
    size_mb = d["model_size_mb"]
    app_files = d["app_file_count"]
    app_mb = d["app_total_mb"]
    max_mb = d["app_max_file_mb"]
    plain_ms = d["benchmark"]["plain_inference_ms"]["mean"]

    # ------------------------------------------------------------------
    # S20 · PEMBATAS BAGIAN 3 (1.0m)
    # ------------------------------------------------------------------
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="BAGIAN 3 &middot; DASHBOARD 4-TAB &amp; 3 BAHASA ID/EN/DE (STEP 4 – STEP 5)",
            title="Membangun Web Dashboard FrozenVision (4-Tab · 3 Bahasa)",
            description="Menyusun folder FrozenVision/, menerapkan 3 aturan hemat RAM + kamus 3 bahasa i18n.py (ID/EN/DE), dan membedah 4 halaman nyata (Home · Train · Validation · Test).",
            chips=[
                ("01", "Anti-OOM + 3 Bahasa", "tensorflow-cpu + @st.cache_resource + i18n.py"),
                ("02", "4 Tab: Home·Train·Val·Test", "Live Predict, Kurva Epoch, Validasi & 40-Foto Explorer"),
                ("03", "Generate & Smoke Test", "Uji paritas kunci ID==EN==DE & preview lokal/Colab"),
            ],
            footer_label=footer,
            data_title="Bagian 3: Dashboard 4-Tab & 3 Bahasa",
            notes="Alokasi waktu: 1.0 menit. Masuk ke Bagian 3: membangun aplikasi web 4-Tab lengkap (Beranda, Training, Validasi, Pengujian) dengan pemilih bahasa Indonesia, Inggris, dan Jerman.",
        )
    )

    # ------------------------------------------------------------------
    # S21 · ANATOMI FOLDER v2 (3.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Anatomi Folder Siap Deploy FrozenVision/",
            "Alokasi waktu: 3.5 menit. Bedah peran tiap file di dalam FrozenVision/ termasuk i18n.py (3 bahasa), 13 artefak Train/Val/Test, dan folder test_images/ (40 foto uji = 1.57 MB, total app ~3 MB aman GitHub web).",
            f"""
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 3.1 &middot; STEP 4 STRUKTUR PAKET DEPLOY FROZENVISION</div>
          <h2 style="margin-bottom:0;">Anatomi Folder <span class="hl-blue">FrozenVision/</span></h2>
        </div>
        <div style="display:flex; gap:6px;">
          <span class="pill blue">SEL 14 · Salin</span>
          <span class="pill blue">SEL 16 · Config</span>
        </div>
      </div>
      <div class="split-45-55" style="gap:14px; margin-top:8px;">
        <div class="card surface" style="padding:11px 14px; gap:5px;">
          <strong style="font-size:11.6px; color:#1A73E8;">POHON FILE ({app_files} FILE &middot; TOTAL {app_mb:.2f} MB)</strong>
          <pre style="margin:0; font-size:10.3px; line-height:1.46; background:#202124; color:#E8EAED; padding:10px 12px; border-radius:9px;"><code>FrozenVision/
├── app.py                  # UI Streamlit 4-Tab
├── i18n.py                 # Kamus 3 Bahasa (ID/EN/DE)
├── inference_utils.py      # Anti-skew + Grad-CAM
├── requirements.txt        # Daftar library (tf-cpu)
├── Dockerfile              # Khusus HF Spaces (7860)
├── README.md               # Header YAML &amp; panduan
├── .streamlit/config.toml  # Tema terang HaloTech
├── models/model_final.keras# CNN ({size_mb} MB)
├── artifacts/              # 13 file Train/Val/Test
├── sample_images/          # 5 foto contoh 1-klik
└── test_images/            # 40 foto nyata Test (1.57 MB)</code></pre>
        </div>
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="card tint-blue" style="padding:9px 12px; gap:2px;">
            <strong style="font-size:12px; color:#1A73E8;"><code>app.py</code> + <code>i18n.py</code> + <code>inference_utils.py</code></strong>
            <span style="font-size:11.2px;">Pemisahan bersih: tampilan UI, kamus 3 bahasa (<code>ID/EN/DE</code>), dan mesin inferensi CNN berdiri terpisah agar mudah dirawat.</span>
          </div>
          <div class="card tint-green" style="padding:9px 12px; gap:2px;">
            <strong style="font-size:12px; color:#137333;"><code>artifacts/</code> (13 File) + <code>test_images/</code> (40 Foto)</strong>
            <span style="font-size:11.2px;">Menghidupkan Tab <strong>Train</strong> (log 44 epoch), Tab <strong>Validation</strong> (seleksi C1–C5), dan Tab <strong>Test</strong> (uji interaktif 40 foto nyata!).</span>
          </div>
          <div class="card tint-yellow" style="padding:9px 12px; gap:2px;">
            <strong style="font-size:12px; color:#8A5A00;"><code>requirements.txt</code> + <code>Dockerfile</code> + <code>README.md</code></strong>
            <span style="font-size:11.2px;">1 folder langsung cocok untuk <strong>Streamlit Community Cloud</strong> (0 Docker) dan <strong>Hugging Face Spaces</strong> (16 GB RAM).</span>
          </div>
          <div class="card surface" style="padding:8px 12px; flex-direction:row; justify-content:space-between; align-items:center;">
            <span style="font-size:11.3px;">File terbesar: <code>model_final.keras</code> (<strong>{max_mb:.2f} MB</strong>)</span>
            <span class="gate-pill gate-ok">✓ AMAN UPLOAD WEB GITHUB (&lt;25 MB)</span>
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S22 · 3 ATURAN ANTI-OOM + ARSITEKTUR i18n 3 BAHASA (4.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "3 Aturan Anti-OOM + Multi-Bahasa i18n (ID / EN / DE)",
            "Alokasi waktu: 4.0 menit. Ajarkan 3 aturan wajib hemat RAM di Streamlit Cloud sekaligus pola internasionalisasi (i18n.py) agar 1 aplikasi mendukung Bahasa Indonesia, English, dan Deutsch.",
            """
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 3.2 &middot; ANTI-OOM CLOUD &amp; MULTI-LANGUAGE i18n</div>
          <h2 style="margin-bottom:0;">3 Aturan <span class="hl-green">Anti-OOM</span> + Pola <span class="hl-blue">3 Bahasa (ID/EN/DE)</span></h2>
        </div>
        <span class="pill blue">SEL 15 · i18n &amp; app.py</span>
      </div>
      <div class="grid-2" style="gap:12px; margin-top:6px;">
        <div class="card tint-green" style="padding:13px 15px; gap:7px;">
          <div class="card-top-bar bar-green"></div>
          <strong style="font-size:13.5px; color:#137333;">🛡️ 3 Aturan Emas Anti-OOM Streamlit + TensorFlow</strong>
          <ul style="margin:0 0 0 16px; font-size:11.6px; line-height:1.58;">
            <li><strong><code>@st.cache_resource</code>:</strong> Wajib membungkus <code>load_artifacts()</code> agar model CNN hanya dimuat <strong>1&times;</strong> di memori (tidak ulang setiap user klik tab/bahasa!).</li>
            <li><strong><code>tensorflow-cpu</code>:</strong> Ganti <code>tensorflow</code> penuh di <code>requirements.txt</code> agar tidak membawa biner GPU raksasa.</li>
            <li><strong><code>plt.close(fig)</code> + <code>gc.collect()</code>:</strong> Tutup setiap grafik Matplotlib &amp; bersihkan tensor bekas Grad-CAM.</li>
          </ul>
          <pre style="margin:6px 0 0 0; font-size:10.3px; background:#202124; color:#E8EAED; padding:9px 11px; border-radius:7px;"><code>@st.cache_resource
def get_model_bundle():
    return load_artifacts(MODEL_PATH, CARD_PATH)</code></pre>
          <div style="margin-top:auto; background:#FFFFFF; border:1px solid #A8DAB5; border-radius:8px; padding:8px 10px; font-size:10.8px;">
            <div style="display:flex; justify-content:space-between; margin-bottom:4px;"><span>Tanpa optimasi (<code>tensorflow</code> full + rerun):</span><strong style="color:#C5221F;">~1.5+ GB (OOM!)</strong></div>
            <div style="height:7px; background:#FCE8E6; border-radius:999px; overflow:hidden; margin-bottom:6px;"><div style="width:94%; height:100%; background:#EA4335;"></div></div>
            <div style="display:flex; justify-content:space-between; margin-bottom:4px;"><span><strong>FrozenVision</strong> (<code>tf-cpu</code> + <code>@st.cache_resource</code>):</span><strong style="color:#137333;">~550 MB (Aman!)</strong></div>
            <div style="height:7px; background:#E6F4EA; border-radius:999px; overflow:hidden;"><div style="width:38%; height:100%; background:#34A853;"></div></div>
          </div>
        </div>
        <div class="card tint-blue" style="padding:13px 15px; gap:7px;">
          <div class="card-top-bar bar-blue"></div>
          <strong style="font-size:13.5px; color:#1A73E8;">🌐 Arsitektur Multi-Bahasa <code>i18n.py</code> (ID · EN · DE)</strong>
          <p style="font-size:11.6px; margin:0;">Alih-alih menggandakan kode <code>app.py</code> 3 kali, seluruh <strong>140 teks UI</strong> disimpan di 1 kamus <code>TRANSLATIONS["id" | "en" | "de"]</code> lalu dipanggil lewat <code>t(lang, "key")</code>:</p>
          <pre style="margin:4px 0 0 0; font-size:10.2px; background:#202124; color:#E8EAED; padding:9px 11px; border-radius:7px;"><code># Sidebar paling atas:
lang = st.selectbox("Bahasa / Language / Sprache", ["id", "en", "de"])
# Semua tab, grafik &amp; status otomatis ikut berubah:
# ID: YAKIN/RAGU | EN: CONFIDENT/UNCERTAIN | DE: SICHER/UNSICHER</code></pre>
          <div style="margin-top:auto; background:#FFFFFF; border:1px solid #C6DAFC; border-radius:8px; padding:8px 10px; font-size:11px;">
            <strong style="color:#137333;">✓ Quality Gate Otomatis (Sel 18):</strong> <code>verify_i18n_parity()</code> memeriksa <code>set(ID) == set(EN) == set(DE)</code> sehingga <strong>0 kunci terjemahan tertinggal</strong>!
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S23 · BEDAH TAB 1: HOMEPAGE — LIVE PREDICTION + BAHASA (4.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Bedah Tab 1: Homepage — Prediksi Karakter & Switcher 3 Bahasa",
            "Alokasi waktu: 4.0 menit. Tampilkan screenshot nyata Tab 1 Homepage dalam Bahasa Indonesia (kiri) dan bukti terjemahan Bahasa Jerman (kanan bawah). Sorot input upload/kamera/sampel, Guardrail, dan Grad-CAM.",
            """
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 3.3 &middot; HALAMAN 1 DARI 4 (HOMEPAGE)</div>
          <h2 style="margin-bottom:0;">Tab 1 · <span class="hl-blue">Homepage</span> (Prediksi Foto &amp; 3 Bahasa)</h2>
        </div>
        <span class="pill blue">SEL 15 · Tab 1</span>
      </div>
      <div class="split-60-40" style="gap:14px; margin-top:6px;">
        <div class="card surface" style="padding:8px; justify-content:center;">
          <img src="assets/P08/ui_tab1_home.png" alt="Screenshot Tab 1 Homepage" style="width:100%; border-radius:8px; border:1px solid #DADCE0;" />
        </div>
        <div style="display:flex; flex-direction:column; gap:7px;">
          <div class="card tint-blue" style="padding:9px 11px; gap:2px;">
            <strong style="font-size:11.8px; color:#1A73E8;">1. Pemilih Bahasa ID / EN / DE (Sidebar)</strong>
            <span style="font-size:10.9px;">Ubah bahasa 1-klik: seluruh tab, label grafik, guardrail, dan catatan ilmiah ikut berganti.</span>
          </div>
          <div class="card tint-green" style="padding:9px 11px; gap:2px;">
            <strong style="font-size:11.8px; color:#137333;">2. Tambah Gambar untuk Diprediksi</strong>
            <span style="font-size:10.9px;">Upload foto bebas rasio, kamera HP (<code>st.camera_input</code>), atau 5 foto contoh &rarr; langsung cek karakter 1–5 + <strong>Grad-CAM</strong>.</span>
          </div>
          <div class="card surface" style="padding:6px 8px; gap:3px;">
            <div style="font-size:9.8px; font-weight:800; color:#5F6368;">BUKTI LIVE MODE BAHASA JERMAN (DEUTSCH)</div>
            <img src="assets/P08/ui_lang_de.png" alt="Bukti Bahasa Jerman" style="width:100%; border-radius:6px; border:1px solid #DADCE0;" />
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S24 · BEDAH TAB 2: TRAIN — EPOCH, LOSS/ACC & LR (4.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Bedah Tab 2: Train — Informasi Pelatihan, Epoch & Grafik",
            "Alokasi waktu: 4.0 menit. Tampilkan screenshot HD nyata Tab 2 Train: 4 KPI Training, switcher Run A vs Run B, kurva Train Loss & Accuracy per Epoch, jadwal Learning Rate, dan bobot kelas.",
            """
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 3.4 &middot; HALAMAN 2 DARI 4 (TRAIN)</div>
          <h2 style="margin-bottom:0;">Tab 2 · <span class="hl-green">Train</span> (Kurva Epoch, LR &amp; Konfigurasi CNN)</h2>
        </div>
        <span class="pill blue">SEL 15 · Tab 2</span>
      </div>
      <div class="split-60-40" style="gap:14px; margin-top:6px;">
        <div class="card surface" style="padding:8px; justify-content:center;">
          <img src="assets/P08/ui_tab2_train.png" alt="Screenshot Tab 2 Train" style="width:100%; border-radius:8px; border:1px solid #DADCE0;" />
        </div>
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="card tint-blue" style="padding:10px 12px; gap:2px;">
            <strong style="font-size:12px; color:#1A73E8;">1. Ringkasan 4 KPI Pelatihan Nyata</strong>
            <span style="font-size:11.2px;">Data latih <strong>240 foto</strong> (8 lokasi), pemenang <strong>C2 (98.085 params)</strong>, <strong>44 Epoch</strong> (Best Epoch 32), dan <code>Adam</code> dengan 2&times; penurunan LR.</span>
          </div>
          <div class="card tint-green" style="padding:10px 12px; gap:2px;">
            <strong style="font-size:12px; color:#137333;">2. Switcher Run A vs Run B per Epoch</strong>
            <span style="font-size:11.2px;">Membandingkan grafik <strong>Train Loss</strong> &amp; <strong>Train Accuracy</strong> dari <code>03_training_history_runA/B.csv</code> lengkap garis penanda Best Epoch.</span>
          </div>
          <div class="card tint-yellow" style="padding:10px 12px; gap:2px;">
            <strong style="font-size:12px; color:#8A5A00;">3. Jadwal LR &amp; Tabel <code>class_weight</code></strong>
            <span style="font-size:11.2px;">Menampilkan grafik tangga <code>ReduceLROnPlateau</code> (<code>1e-3 &rarr; 2.5e-4</code>) serta bobot tiap karakter untuk menyeimbangkan kelas saat training.</span>
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S25 · BEDAH TAB 3: VALIDATION — DIAGNOSIS & MODEL SELECTION (4.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Bedah Tab 3: Validation — Diagnosis Performa & Model Selection",
            "Alokasi waktu: 4.0 menit. Tampilkan screenshot HD nyata Tab 3 Validation: menjelaskan kenapa kita memantau kurva Train vs Validation dan bagaimana C2 & Run A dipilih secara objektif di Validation Set.",
            """
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 3.5 &middot; HALAMAN 3 DARI 4 (VALIDATION)</div>
          <h2 style="margin-bottom:0;">Tab 3 · <span class="hl-yellow">Validation</span> (Train vs Val &amp; Seleksi C1–C5)</h2>
        </div>
        <span class="pill blue">SEL 15 · Tab 3</span>
      </div>
      <div class="split-60-40" style="gap:14px; margin-top:6px;">
        <div class="card surface" style="padding:8px; justify-content:center;">
          <img src="assets/P08/ui_tab3_validation.png" alt="Screenshot Tab 3 Validation" style="width:100%; border-radius:8px; border:1px solid #DADCE0;" />
        </div>
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="card tint-green" style="padding:10px 12px; gap:2px;">
            <strong style="font-size:12px; color:#137333;">1. KPI Validasi (63 Foto · 3 Lokasi Asing)</strong>
            <span style="font-size:11.2px;"><code>Val Acc 54.0%</code> (+31.8 pp vs Baseline), <code>Val Macro-F1 49.5%</code> (+42.2 pp), dan <code>Best Val Loss 1.1973</code> dikunci <code>EarlyStopping</code>.</span>
          </div>
          <div class="card tint-blue" style="padding:10px 12px; gap:2px;">
            <strong style="font-size:12px; color:#1A73E8;">2. Diagnosis Good Fit vs Underfitting</strong>
            <span style="font-size:11.2px;">Grafik <strong>Train vs Val Loss &amp; Accuracy</strong> menjelaskan langsung kenapa <strong>Run A (Good Fit)</strong> jauh mengungguli Run B (6 augmentasi terlalu berat bagi CNN 98K).</span>
          </div>
          <div class="card tint-yellow" style="padding:10px 12px; gap:2px;">
            <strong style="font-size:12px; color:#8A5A00;">3. Bukti Seleksi 5 Kandidat (C1–C5)</strong>
            <span style="font-size:11.2px;">Grafik &amp; tabel <code>02_model_selection.csv</code> menunjukkan <code>C2</code> (41.8% F1) menang atas <code>C1</code>, <code>C3</code> (BN), <code>C4</code> (LR 1e-2), &amp; <code>C5</code> (Flatten 2.2M).</span>
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S26 · BEDAH TAB 4: TEST — METRIK + 40-FOTO EXPLORER & ANALISIS (4.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Bedah Tab 4: Test — Metrik Keseluruhan & 40-Foto Explorer",
            "Alokasi waktu: 4.0 menit. Tampilkan screenshot HD nyata Tab 4 Test Explorer: menampilkan Confusion Matrix, F1 Per Karakter, filter 40 foto nyata Test Set, prediksi live + Grad-CAM, serta kotak Analisis Output Otomatis.",
            """
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 3.6 &middot; HALAMAN 4 DARI 4 (TEST)</div>
          <h2 style="margin-bottom:0;">Tab 4 · <span class="hl-red">Test</span> (Metrik + 40-Foto Explorer &amp; Analisis)</h2>
        </div>
        <span class="pill blue">SEL 15 · Tab 4</span>
      </div>
      <div class="split-60-40" style="gap:14px; margin-top:6px;">
        <div class="card surface" style="padding:8px; justify-content:center;">
          <img src="assets/P08/ui_tab4_explorer.png" alt="Screenshot Tab 4 Test Explorer" style="width:100%; border-radius:8px; border:1px solid #DADCE0;" />
        </div>
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="card tint-blue" style="padding:10px 12px; gap:2px;">
            <strong style="font-size:12px; color:#1A73E8;">1. Metrik Keseluruhan &amp; Guardrail</strong>
            <span style="font-size:11.2px;"><code>Test Acc 37.5%</code>, <code>Macro-F1 30.9%</code>, Bootstrap CI 95%, Confusion Matrix (filter Semua/Polos/Ramai), &amp; Simulator Threshold sinkron sidebar.</span>
          </div>
          <div class="card tint-green" style="padding:10px 12px; gap:2px;">
            <strong style="font-size:12px; color:#137333;">2. Uji Live 40 Foto Nyata Test Set</strong>
            <span style="font-size:11.2px;">Filter berdasarkan <strong>Karakter Asli</strong>, <strong>Polos/Ramai</strong>, &amp; <strong>Benar / Salah / Overconfident Error</strong> &rarr; prediksi live + Grad-CAM!</span>
          </div>
          <div class="card tint-red" style="padding:10px 12px; gap:2px;">
            <strong style="font-size:12px; color:#C5221F;">3. Panel Analisis Output Otomatis</strong>
            <span style="font-size:11.2px;">Otomatis mendiagnosis tipe kasus (Benar Yakin / Dicegat Guardrail / Overconfident Error), margin Top-1 vs Top-2, &amp; kaitan pola salah P07.</span>
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S27 · STEP 4-5 SMOKE TEST & PREVIEW LIVE (2.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Step 4–5: Smoke Test i18n/App & Preview Live",
            "Alokasi waktu: 2.5 menit. Jelaskan Sel 18 (cek syntax + paritas 140 kunci ID==EN==DE + uji 5 foto contoh) dan Sel 19 (cara jalan lokal streamlit run app.py atau preview sementara di Colab).",
            """
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 3.7 &middot; STEP 5 VERIFIKASI SEBELUM UPLOAD CLOUD</div>
          <h2 style="margin-bottom:0;">Smoke Test <span class="hl-green">i18n &amp; App</span> + Preview Lokal/Colab</h2>
        </div>
        <div style="display:flex; gap:6px;">
          <span class="pill blue">SEL 18 · Smoke Test</span>
          <span class="pill blue">SEL 19 · Preview</span>
        </div>
      </div>
      <div class="grid-2" style="gap:14px; margin-top:8px;">
        <div class="card surface" style="padding:12px 14px; gap:7px;">
          <strong style="font-size:13px; color:#137333;">1. Smoke Test Otomatis (Sel 18)</strong>
          <pre style="margin:0; font-size:10.2px; line-height:1.48; background:#202124; color:#E8EAED; padding:10px 11px; border-radius:8px;"><code>✓ Syntax inference_utils.py, i18n.py &amp; app.py valid
✓ Paritas 3 bahasa (ID/EN/DE): 140 kunci identik!
sample_anna.jpg      -> Anna      (51.4%) YAKIN
sample_christoph.jpg -> Christoph (83.8%) YAKIN
sample_elsa.jpg      -> Olaf      (42.5%) RAGU
sample_olaf.jpg      -> Olaf      (42.5%) RAGU
sample_sven.jpg      -> Olaf      (42.6%) RAGU</code></pre>
          <span style="font-size:11.2px; color:#3C4043;">Kasus <em>blind spot</em> Elsa &amp; Sven langsung tertangkap sebagai <strong>RAGU</strong> oleh Guardrail <code>50%</code>!</span>
        </div>
        <div class="card tint-blue" style="padding:12px 14px; gap:8px;">
          <div class="card-top-bar bar-blue"></div>
          <strong style="font-size:13px; color:#1A73E8;">2. Cara Mencoba Live Sebelum Deploy (Sel 19)</strong>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:8px; padding:9px 11px; font-size:11.4px;">
            <strong>Opsi A · Di Laptop Sendiri (Paling Stabil):</strong>
            <pre style="margin:5px 0 0 0; font-size:10.3px; background:#F8F9FA; padding:6px 8px; border-radius:6px; border:1px solid #DADCE0;"><code>cd FrozenVision
pip install -r requirements.txt
streamlit run app.py</code></pre>
          </div>
          <div style="background:#FFF; border:1px solid #C6DAFC; border-radius:8px; padding:9px 11px; font-size:11.4px;">
            <strong>Opsi B · Preview Instan di Google Colab:</strong><br/>
            Centang <code>LAUNCH_COLAB_PREVIEW = True</code> pada <strong>Sel 19</strong> &rarr; buka link sementara <code>https://*.trycloudflare.com</code>.
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S28 · Q&A #3 CEK PEMAHAMAN (2.0m)
    # ------------------------------------------------------------------
    slides.append(
        make_qa_slide(
            qa_id="qa3",
            qa_num=3,
            kicker="CEK PEMAHAMAN #3 &middot; BAGIAN 3 STREAMLIT ANTI-OOM &amp; i18n",
            title_html="Mengapa Wajib Memakai <span class='hl-blue'>@st.cache_resource</span>?",
            question_html="Di Streamlit Community Cloud, aplikasi web 3-bahasa Anda mendadak crash (<em>\"over resource limits\"</em>) setelah user beberapa kali mengganti bahasa ID &rarr; EN &rarr; DE dan menggeser slider threshold. Apa penyebab utamanya?",
            choices=[
                "A. File i18n.py terlalu besar karena berisi 3 bahasa (Indonesia, Inggris, Jerman).",
                "B. Fungsi load_artifacts() tidak dibungkus @st.cache_resource sehingga model CNN dimuat ulang ke RAM setiap kali user mengganti bahasa atau menggeser slider.",
                "C. Streamlit tidak mendukung 4 Tab secara bersamaan di browser HP.",
            ],
            answer_html="<strong>Jawaban Tepat: B.</strong> Setiap klik di Streamlit (termasuk mengganti dropdown bahasa ID/EN/DE atau menggeser slider) memicu rerun <code>app.py</code> dari atas ke bawah. Tanpa <code>@st.cache_resource</code>, TensorFlow terus memuat salinan model baru sampai menembus batas RAM cloud!",
            vis_q_html='<div style="font-size:12px; font-weight:700; color:#5F6368; margin-bottom:8px;">SIKLUS RERUN STREAMLIT</div><div style="font-size:12px; background:#FEF7E0; border:1px solid #FDE293; border-radius:10px; padding:14px; text-align:left; line-height:1.7;">User ganti bahasa ID &rarr; EN &rarr; DE<br/>&rarr; Streamlit jalankan ulang <code>app.py</code><br/>&rarr; Tanpa cache: <strong>RAM +350 MB tiap klik!</strong><br/>&rarr; Klik 4&times;: <strong>OOM Crash!</strong></div>',
            vis_a_html='<div style="font-family:var(--font-code); font-size:11.5px; background:#E6F4EA; border:1.5px solid #34A853; border-radius:10px; padding:14px; text-align:left; color:#137333; line-height:1.65;"><strong>@st.cache_resource</strong><br/>def get_model_bundle():<br/>&nbsp;&nbsp;return load_artifacts(...)<br/><br/><span style="color:#202124;">✓ Model dimuat 1&times; saja di memori!<br/>✓ Ganti bahasa ID/EN/DE berkali-kali RAM tetap stabil!</span></div>',
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Hubungkan langsung antara interaksi ganti bahasa ID/EN/DE dengan mekanisme rerun Streamlit dan pentingnya @st.cache_resource.",
            bar_color="blue",
            correct_choice="B",
            data_title="Cek Pemahaman #3: Anti-OOM Streamlit",
        )
    )

    # ------------------------------------------------------------------
    # S29 · PEMBATAS BAGIAN 4 (1.0m)
    # ------------------------------------------------------------------
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-green",
            kicker="BAGIAN 4 &middot; DEPLOY LIVE KE CLOUD, TROUBLESHOOTING &amp; MONITORING",
            title="Go Live ke Internet &amp; Menjaga Model di Produksi",
            description="Panduan klik demi klik men-deploy aplikasi 4-Tab ke Streamlit Community Cloud (0 Docker) dan Hugging Face Spaces (16 GB RAM), plus klinik troubleshooting dan monitoring drift.",
            chips=[
                ("6A", "5 Langkah Tanpa Terminal", "Upload web GitHub -> share.streamlit.io -> Python 3.11"),
                ("6B", "Cadangan 16 GB RAM", "Upload folder + Dockerfile port 7860 otomatis"),
                ("7", "Klinik Error & 6 Gates", "5 error umum, Data Drift, & FrozenVision.zip"),
            ],
            footer_label=footer,
            data_title="Bagian 4: Deploy Live & Monitoring",
            notes="Alokasi waktu: 1.0 menit. Bagian 4 memandu proses upload folder siap deploy menjadi URL live di internet.",
        )
    )

    # ------------------------------------------------------------------
    # S30 · STEP 6A: 5 LANGKAH DEPLOY STREAMLIT COMMUNITY CLOUD (5.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Step 6A: 5 Langkah Deploy ke Streamlit Community Cloud",
            "Alokasi waktu: 5.0 menit. Pandu peserta langkah demi langkah tanpa perlu perintah Git CLI. Tekankan langkah ke-4: wajib memilih Python 3.11 di Advanced settings!",
            f"""
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 4.1 &middot; STEP 6A JALUR UTAMA (0 DOCKER · 0 TERMINAL)</div>
          <h2 style="margin-bottom:0;">5 Langkah Deploy ke <span class="hl-blue">Streamlit Community Cloud</span></h2>
        </div>
        <span class="pill blue">SEL 21 · Audit &amp; Panduan</span>
      </div>
      <div style="display:grid; grid-template-columns:repeat(5, 1fr); gap:9px; margin-top:8px;">
        <div class="card tint-blue" style="padding:11px; gap:5px;">
          <span class="pill blue" style="width:fit-content;">LANGKAH 1</span>
          <strong style="font-size:12.2px;">Ekstrak Zip</strong>
          <span style="font-size:11px;">Unduh <code>FrozenVision.zip</code> dari <strong>Sel 24</strong>, ekstrak folder <code>FrozenVision/</code> (~{app_mb:.1f} MB).</span>
        </div>
        <div class="card tint-blue" style="padding:11px; gap:5px;">
          <span class="pill blue" style="width:fit-content;">LANGKAH 2</span>
          <strong style="font-size:12.2px;">Upload ke GitHub</strong>
          <span style="font-size:11px;">Buat repo publik di <code>github.com/new</code> &rarr; <strong>Add file &rarr; Upload files</strong> &rarr; seret semua isi folder (maks {max_mb:.2f} MB &lt; 25 MB!).</span>
        </div>
        <div class="card tint-green" style="padding:11px; gap:5px;">
          <span class="pill green" style="width:fit-content;">LANGKAH 3</span>
          <strong style="font-size:12.2px;">Hubungkan App</strong>
          <span style="font-size:11px;">Buka <code>share.streamlit.io</code> &rarr; Login GitHub &rarr; <strong>Create app</strong> &rarr; pilih repo &amp; Main file: <code>app.py</code>.</span>
        </div>
        <div class="card tint-red" style="padding:11px; gap:5px; border:2px solid #EA4335;">
          <span class="pill red" style="width:fit-content;">LANGKAH 4 ★</span>
          <strong style="font-size:12.2px; color:#C5221F;">Pilih Python 3.11!</strong>
          <span style="font-size:11px;">Klik <strong>Advanced settings</strong> &rarr; ubah Python version ke <strong><code>3.11</code></strong> agar wheel <code>tensorflow-cpu</code> terpasang mulus.</span>
        </div>
        <div class="card tint-green" style="padding:11px; gap:5px; border:2px solid #34A853;">
          <span class="pill green" style="width:fit-content;">LANGKAH 5</span>
          <strong style="font-size:12.2px; color:#137333;">Klik Deploy!</strong>
          <span style="font-size:11px;">Tunggu 2–3 menit &rarr; dapatkan URL permanen <code>https://*.streamlit.app</code> &amp; tes 3 bahasa dari HP!</span>
        </div>
      </div>
      <div class="split-55-45" style="gap:12px; margin-top:11px;">
        <div class="card surface" style="padding:12px 15px; gap:7px;">
          <strong style="font-size:12px; color:#1A73E8;">CONTOH ISIAN FORM DI <code>share.streamlit.io</code> (CREATE APP)</strong>
          <div class="grid-2" style="gap:7px; flex:none;">
            <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:7px 9px; font-size:11px;">
              <div style="color:#5F6368; font-size:9.8px;">Repository</div>
              <strong><code>&lt;username&gt;/FrozenVision</code></strong>
            </div>
            <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:7px 9px; font-size:11px;">
              <div style="color:#5F6368; font-size:9.8px;">Branch</div>
              <strong><code>main</code></strong>
            </div>
            <div style="background:#F8F9FA; border:1px solid #DADCE0; border-radius:7px; padding:7px 9px; font-size:11px;">
              <div style="color:#5F6368; font-size:9.8px;">Main file path</div>
              <strong><code>app.py</code></strong> <span style="color:#5F6368; font-size:9.8px;">(atau <code>FrozenVision/app.py</code>)</span>
            </div>
            <div style="background:#FCE8E6; border:1.5px solid #EA4335; border-radius:7px; padding:7px 9px; font-size:11px;">
              <div style="color:#C5221F; font-size:9.8px; font-weight:700;">Advanced settings ★ WAJIB</div>
              <strong style="color:#C5221F;">Python version: <code>3.11</code></strong>
            </div>
          </div>
          <div style="font-size:11px; color:#5F6368;"><strong>Tip:</strong> File <code>requirements.txt</code> sudah lintas-OS (<code>tensorflow-cpu</code> di cloud Linux &amp; Windows, <code>tensorflow</code> di macOS).</div>
        </div>
        <div class="card tint-green" style="padding:12px 15px; gap:6px;">
          <div class="card-top-bar bar-green"></div>
          <strong style="font-size:12.2px; color:#137333;">📱 Checklist Uji Live 30 Detik Setelah Deploy</strong>
          <ul style="margin:2px 0 0 16px; font-size:11.4px; line-height:1.55;">
            <li>Buka URL <code>https://*.streamlit.app</code> di browser HP.</li>
            <li>Coba ganti bahasa <strong>ID &rarr; EN &rarr; DE</strong> di Sidebar.</li>
            <li>Tes <strong>Tab 1 Kamera HP</strong> pada 1 figurin Frozen asli.</li>
            <li>Buka <strong>Tab 2–4</strong> &amp; pastikan seluruh grafik tampil rapi tanpa error!</li>
          </ul>
          <div style="margin-top:auto;"><span class="pill green">100% Gratis Selamanya &middot; Auto-Update Tiap Commit GitHub</span></div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S31 · STEP 6B: HUGGING FACE SPACES (DOCKER 16 GB RAM) (4.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Step 6B: Jalur Cadangan 16 GB RAM — Hugging Face Spaces",
            "Alokasi waktu: 4.5 menit. Ajarkan jalur kedua memakai Hugging Face Spaces (Docker SDK, 16 GB RAM gratis) menggunakan Dockerfile port 7860 otomatis dari Sel 16.",
            """
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 4.2 &middot; STEP 6B JALUR CADANGAN ANTI-OOM (16 GB RAM GRATIS)</div>
          <h2 style="margin-bottom:0;">Deploy ke <span class="hl-green">Hugging Face Spaces</span> (Docker SDK)</h2>
        </div>
        <span class="pill blue">SEL 16 &amp; 21 · Dockerfile Siap</span>
      </div>
      <div class="split-55-45" style="gap:14px; margin-top:8px;">
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="card tint-green" style="padding:11px 14px; gap:3px;">
            <strong style="font-size:12.5px; color:#137333;">1. Buat Space Baru (SDK: Docker)</strong>
            <span style="font-size:11.5px;">Buka <code>huggingface.co/new-space</code> &rarr; isi nama Space &rarr; pilih <strong>SDK: Docker (Blank)</strong> &rarr; hardware <strong>CPU basic (2 vCPU &middot; 16 GB RAM &middot; Free)</strong>.</span>
          </div>
          <div class="card tint-blue" style="padding:11px 14px; gap:3px;">
            <strong style="font-size:12.5px; color:#1A73E8;">2. Upload Folder <code>FrozenVision/</code></strong>
            <span style="font-size:11.5px;">Buka tab <strong>Files &rarr; Add file &rarr; Upload files</strong> &rarr; seret seluruh isi folder termasuk <code>Dockerfile</code> &amp; <code>README.md</code> (berisi header YAML <code>sdk: docker</code> &amp; <code>app_port: 7860</code>).</span>
          </div>
          <div class="card tint-yellow" style="padding:11px 14px; gap:3px;">
            <strong style="font-size:12.5px; color:#8A5A00;">3. Build Otomatis &amp; Live!</strong>
            <span style="font-size:11.5px;">Tunggu tab <em>Logs</em> berubah dari <code>Building</code> &rarr; <code>Running</code> (3–5 menit). Dashboard 4-Tab Anda berjalan super lega di <strong>16 GB RAM</strong>!</span>
          </div>
        </div>
        <div class="card surface" style="padding:12px 14px; gap:6px;">
          <strong style="font-size:11.8px; color:#202124;">CUPLIKAN <code>Dockerfile</code> (OTOMATIS DARI SEL 16)</strong>
          <pre style="margin:0; font-size:10.3px; line-height:1.48; background:#202124; color:#E8EAED; padding:10px 12px; border-radius:8px;"><code>FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 7860
CMD ["streamlit", "run", "app.py",
     "--server.port=7860",
     "--server.address=0.0.0.0"]</code></pre>
          <span style="font-size:11px; color:#5F6368;"><strong>Kenapa Port 7860?</strong> Default Streamlit adalah <code>8501</code>, tetapi Hugging Face Spaces mewajibkan trafik container masuk lewat port <code>7860</code>.</span>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S32 · SIMULATOR #3: KLINIK TROUBLESHOOTING 5 ERROR DEPLOY (4.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Simulator Klinik Troubleshooting 5 Error Deploy",
            "Alokasi waktu: 4.5 menit. Klik 5 masalah deploy paling sering (OOM, Python 3.13 wheel, Path absolut Windows, App Sleep, Foto Non-Frozen) agar peserta siap menyelesaikan masalah sendiri.",
            """
      <div class="kicker">BAGIAN 4.3 &middot; SIMULATOR INTERAKTIF #3 &middot; PEMECAHAN MASALAH</div>
      <h2>Klinik Troubleshooting: <span class="hl-red">5 Error Deploy</span> &amp; Solusi Instan</h2>
      <div class="split-40-60" style="gap:14px; margin-top:6px;">
        <div style="display:flex; flex-direction:column; gap:7px;">
          <button type="button" class="cand-btn p08-tr-btn" data-tr="oom" onclick="selectTroubleP08('oom')">
            <strong style="font-size:12.4px;">1. Over Resource Limits (OOM RAM)</strong>
            <span style="font-size:10.8px; color:#5F6368;">Aplikasi Streamlit Cloud crash saat load model</span>
          </button>
          <button type="button" class="cand-btn p08-tr-btn" data-tr="py313" onclick="selectTroubleP08('py313')">
            <strong style="font-size:12.4px;">2. Gagal Install tensorflow-cpu</strong>
            <span style="font-size:10.8px; color:#5F6368;">Bentrok versi Python default terlalu baru</span>
          </button>
          <button type="button" class="cand-btn p08-tr-btn" data-tr="abspath" onclick="selectTroubleP08('abspath')">
            <strong style="font-size:12.4px;">3. FileNotFoundError di Server Linux</strong>
            <span style="font-size:10.8px; color:#5F6368;">Lupa ganti path D:\\... atau /content/...</span>
          </button>
          <button type="button" class="cand-btn p08-tr-btn" data-tr="sleep" onclick="selectTroubleP08('sleep')">
            <strong style="font-size:12.4px;">4. App Tertidur (Zzz Sleep)</strong>
            <span style="font-size:10.8px; color:#5F6368;">Tidak diakses 24–48 jam di paket gratis</span>
          </button>
          <button type="button" class="cand-btn p08-tr-btn" data-tr="closedset" onclick="selectTroubleP08('closedset')">
            <strong style="font-size:12.4px;">5. Foto Kucing Ditebak "Anna 44%"</strong>
            <span style="font-size:10.8px; color:#5F6368;">Input di luar 5 karakter (Closed-Set)</span>
          </button>
        </div>
        <div id="p08-trouble-detail" class="card surface" style="padding:15px 17px; justify-content:flex-start;">
          <!-- Diisi otomatis oleh selectTroubleP08() -->
        </div>
      </div>
""",
            footer,
            slide_id="slide-sim-trouble",
        )
    )

    # ------------------------------------------------------------------
    # S33 · MONITORING PASCA-DEPLOY & SIKLUS BALIK CRISP-DM V2 (4.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Monitoring Pasca-Deploy & Siklus Balik CRISP-DM v2",
            "Alokasi waktu: 4.0 menit. Jelaskan konsep Data Drift dan bagaimana temuan kasus RAGU atau salah prediksi di aplikasi live menjadi bahan bakar iterasi dataset v2.",
            """
      <div class="kicker">BAGIAN 4.4 &middot; SETELAH APLIKASI LIVE</div>
      <h2>Monitoring <span class="hl-red">Data Drift</span> &amp; Siklus Balik <span class="hl-blue">CRISP-DM v2</span></h2>
      <div class="grid-3" style="gap:12px; margin-top:8px;">
        <div class="card tint-red" style="padding:14px 15px; gap:6px;">
          <div class="card-top-bar bar-red"></div>
          <strong style="font-size:13.5px; color:#C5221F;">1. Apa Itu Data Drift?</strong>
          <p style="font-size:11.8px; margin:0;">Karakteristik foto baru di lapangan bergeser dari data latih — mis. lampu ruangan kuning, latar rak sangat ramai, atau sudut foto kamera HP baru.</p>
        </div>
        <div class="card tint-yellow" style="padding:14px 15px; gap:6px;">
          <div class="card-top-bar bar-yellow"></div>
          <strong style="font-size:13.5px; color:#8A5A00;">2. Sinyal Dini via Status RAGU</strong>
          <p style="font-size:11.8px; margin:0;">Di produksi kita tak langsung punya label asli. Lonjakan status <strong>RAGU / UNCERTAIN / UNSICHER</strong> adalah alarm awal bahwa data baru makin asing bagi model!</p>
        </div>
        <div class="card tint-green" style="padding:14px 15px; gap:6px;">
          <div class="card-top-bar bar-green"></div>
          <strong style="font-size:13.5px; color:#137333;">3. Siklus Iterasi v2 (100% CNN)</strong>
          <p style="font-size:11.8px; margin:0;">Kumpulkan foto kasus sulit + seimbangkan latar Ramai &amp; pose Elsa/Sven &rarr; ulangi <strong>P06</strong> &rarr; <strong>P07</strong> &rarr; ganti 1 file <code>model_final.keras</code> di repo GitHub!</p>
        </div>
      </div>
      <div class="card surface" style="margin-top:12px; padding:11px 16px; flex-direction:row; justify-content:space-between; align-items:center;">
        <div style="font-size:12.2px;">
          <strong>Keunggulan Arsitektur Modular Kita:</strong> Saat model <strong>v2</strong> selesai dilatih nanti, cukup ganti file <code>models/model_final.keras</code> &amp; <code>artifacts/</code> di GitHub &rarr; Streamlit Cloud otomatis memperbarui web dalam 1 menit!
        </div>
        <span class="pill blue" style="white-space:nowrap;">CI/CD Otomatis GitHub</span>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S34 · STEP 7 CHECKLIST 6 SYARAT PRODUCTION-READY & ZIP (4.5m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Step 7: Checklist 6 Syarat Production-Ready & Paket Zip",
            "Alokasi waktu: 4.5 menit. Tunjukkan 6 gerbang pemeriksaan otomatis di Sel 23 dan auto-download paket FrozenVision.zip di Sel 24.",
            f"""
      <div class="ho-head-row">
        <div>
          <div class="kicker">BAGIAN 4.5 &middot; STEP 7 QUALITY GATES &amp; PACKAGING</div>
          <h2 style="margin-bottom:0;">6 Syarat <span class="hl-green">Production-Ready</span> &amp; Unduh Zip</h2>
        </div>
        <div style="display:flex; gap:6px;">
          <span class="pill blue">SEL 23 · 6 Gates</span>
          <span class="pill blue">SEL 24 · Zip Final</span>
        </div>
      </div>
      <div class="grid-2" style="gap:10px; margin-top:8px;">
        <div class="card tint-green" style="padding:10px 13px; flex-direction:row; align-items:center; justify-content:space-between;">
          <div><strong style="font-size:12px;">1. Anti-Skew Terverifikasi</strong><div style="font-size:11px; color:#3C4043;">10/10 kelas identik P07 (maks selisih {d['antiskew']['max_prob_diff_pct']:.2f}% &lt; 1%)</div></div>
          <span class="gate-pill gate-ok">PASS</span>
        </div>
        <div class="card tint-green" style="padding:10px 13px; flex-direction:row; align-items:center; justify-content:space-between;">
          <div><strong style="font-size:12px;">2. Guardrail Threshold Aktif</strong><div style="font-size:11px; color:#3C4043;">Default 50% + simulator interaktif pada 40 foto uji</div></div>
          <span class="gate-pill gate-ok">PASS</span>
        </div>
        <div class="card tint-green" style="padding:10px 13px; flex-direction:row; align-items:center; justify-content:space-between;">
          <div><strong style="font-size:12px;">3. Latency CPU Terukur</strong><div style="font-size:11px; color:#3C4043;">{d['benchmark']['plain_inference_ms']['mean']:.1f} ms polos / {d['benchmark']['with_gradcam_ms']['mean']:.1f} ms Grad-CAM</div></div>
          <span class="gate-pill gate-ok">PASS</span>
        </div>
        <div class="card tint-green" style="padding:10px 13px; flex-direction:row; align-items:center; justify-content:space-between;">
          <div><strong style="font-size:12px;">4. Optimasi RAM Streamlit Cloud</strong><div style="font-size:11px; color:#3C4043;"><code>tensorflow-cpu</code> + <code>@st.cache_resource</code> terverifikasi</div></div>
          <span class="gate-pill gate-ok">PASS</span>
        </div>
        <div class="card tint-green" style="padding:10px 13px; flex-direction:row; align-items:center; justify-content:space-between;">
          <div><strong style="font-size:12px;">5. Paket Dual-Cloud &amp; 3 Bahasa</strong><div style="font-size:11px; color:#3C4043;"><code>app.py</code>, <code>i18n.py</code> (140 keys), <code>Dockerfile</code>, &amp; 40 foto Test</div></div>
          <span class="gate-pill gate-ok">PASS</span>
        </div>
        <div class="card tint-green" style="padding:10px 13px; flex-direction:row; align-items:center; justify-content:space-between;">
          <div><strong style="font-size:12px;">6. Aman Upload Browser GitHub</strong><div style="font-size:11px; color:#3C4043;">Total ~{app_mb:.1f} MB &middot; file terbesar {max_mb:.2f} MB (&lt; 25 MB)</div></div>
          <span class="gate-pill gate-ok">PASS</span>
        </div>
      </div>
      <div class="card surface" style="margin-top:10px; padding:10px 14px; flex-direction:row; justify-content:space-between; align-items:center;">
        <div style="font-size:12px;"><strong>Sel 24 (Auto-Download):</strong> Mengemas <code>FrozenVision/</code> + <code>deployment_reports/</code> menjadi <strong><code>FrozenVision.zip</code></strong> siap upload!</div>
        <span class="pill green">6/6 GATES PASSED</span>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S35 · KAMUS 12 ISTILAH KUNCI DEPLOYMENT (3.5m)
    # ------------------------------------------------------------------
    slides.append(
        make_glossary_slide(
            kicker="BAGIAN 4.6 &middot; REFERENSI CEPAT PEMULA",
            title_html="Kamus <span class='hl-blue'>12 Istilah Kunci</span> Model Deployment",
            groups=[
                {
                    "ch": "b1",
                    "color": "b1",
                    "label": "Konsep & Inferensi",
                    "heading": "Konsep, Anti-Skew & Guardrail",
                    "col": "left",
                    "items": [
                        ("Model Deployment", "Menempatkan model terlatih (.keras) ke aplikasi nyata agar bisa dipakai pengguna lewat browser/HP.", 6, "deployment produksi web"),
                        ("Inference", "Proses model menebak foto baru tanpa mengubah bobot (bukan training).", 15, "inference prediksi"),
                        ("Training-Serving Skew", "Perbedaan preprocessing antara saat training (P06) dan saat dipakai di aplikasi (P08) yang merusak prediksi.", 10, "skew preprocessing exif rescaling"),
                        ("Confidence Threshold", "Ambang batas minimal probabilitas (mis. 50%) untuk membedakan status YAKIN dan RAGU.", 11, "threshold guardrail batas"),
                        ("Coverage", "Persentase foto yang lolos ambang dan dijawab otomatis oleh sistem.", 17, "coverage guardrail"),
                        ("Latency & P95", "Waktu proses 1 foto (ms); P95 adalah batas waktu bagi 95% permintaan tercepat.", 18, "latency p95 kecepatan ms"),
                    ],
                },
                {
                    "ch": "b2",
                    "color": "b3",
                    "label": "Web, Cloud & i18n",
                    "heading": "Streamlit, i18n, Cloud & Monitor",
                    "col": "right",
                    "items": [
                        ("Streamlit", "Framework Python untuk membangun aplikasi web & dashboard 4-Tab interaktif tanpa HTML/JS.", 8, "streamlit dashboard python"),
                        ("i18n (Multi-Bahasa)", "Pemisahan teks UI ke kamus terpusat (i18n.py) agar 1 aplikasi mendukung ID, EN, dan DE.", 22, "i18n bahasa language deutsch"),
                        ("@st.cache_resource", "Dekorator Streamlit agar model CNN dimuat 1 kali saja di memori (mencegah RAM penuh/OOM).", 22, "cache_resource oom ram"),
                        ("Docker / Container", "Pembungkus kode + Python 3.11 + library agar jalan identik di Hugging Face Spaces (port 7860).", 31, "docker dockerfile huggingface"),
                        ("Closed-Set", "Keterbatasan classifier yang hanya mengenal kelas latih (5 karakter Frozen) dan tak punya kelas 'lainnya'.", 11, "closed-set keterbatasan"),
                        ("Data Drift", "Pergeseran kondisi foto baru di lapangan dibanding data latih, terdeteksi dari lonjakan rasio RAGU.", 33, "drift monitoring ragu"),
                    ],
                },
            ],
            footer_label=footer,
            notes="Alokasi waktu: 3.5 menit. Gunakan kotak cari atau tombol filter untuk meninjau ulang istilah deployment termasuk i18n.",
            data_title="Kamus Istilah Kunci P08",
            root_id="dict-p08",
        )
    )

    # ------------------------------------------------------------------
    # S36 · SEGMEN KHUSUS #1: TIPS & TRIK PENGAMBILAN KEPUTUSAN MEMILIH MODEL (5.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Tips & Trik Pengambilan Keputusan Memilih Model",
            "Alokasi waktu: 5.0 menit. Segmen khusus permintaan peserta: bahas 4 kompas pengambilan keputusan ilmiah saat memilih model di proyek AI/CS mana pun, dilengkapi bukti nyata dari eksperimen C1-C5 kita.",
            f"""
      <div class="kicker">BAGIAN 5.1 &middot; SEGMEN KHUSUS &middot; MODEL SELECTION DECISION FRAMEWORK</div>
      <h2>Tips &amp; Trik Memilih Model: <span class="hl-blue">4 Kompas Keputusan</span></h2>
      <div class="grid-2" style="gap:11px; margin-top:6px;">
        <div class="card tint-blue" style="padding:12px 14px; gap:6px;">
          <div class="card-top-bar bar-blue"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.2px; color:#1A73E8;">1. Mulai dari Baseline &amp; Masalahnya</strong>
            <span class="pill blue">Baseline First</span>
          </div>
          <p style="font-size:11.5px; margin:0;">Jangan langsung melompat ke model paling rumit. Selalu buat pembanding paling sederhana dulu agar tahu apakah modelmu benar-benar belajar.</p>
          <div style="margin-top:auto; background:#FFF; border:1px solid #C6DAFC; border-radius:7px; padding:6px 9px; font-size:10.8px;"><strong>Bukti FrozenVision:</strong> Majority Class <code>20%</code> &rarr; <code>C1</code> (31.9% Val F1) &rarr; <code>C2</code> (<strong>41.8%</strong>).</div>
        </div>
        <div class="card tint-green" style="padding:12px 14px; gap:6px;">
          <div class="card-top-bar bar-green"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.2px; color:#137333;">2. Pilih di Validation + Metrik Jujur</strong>
            <span class="pill green">No Test Peeking</span>
          </div>
          <p style="font-size:11.5px; margin:0;">Bandingkan kandidat hanya pada <strong>Validation Set</strong> dengan anggaran epoch adil &amp; metrik tepat (<code>Macro-F1</code>, bukan cuma <code>Accuracy</code>).</p>
          <div style="margin-top:auto; background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:6px 9px; font-size:10.8px;"><strong>Aturan Keras:</strong> Test Set hanya disentuh <strong>1&times;</strong> di akhir untuk laporan jujur!</div>
        </div>
        <div class="card tint-yellow" style="padding:12px 14px; gap:6px;">
          <div class="card-top-bar bar-yellow"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.2px; color:#8A5A00;">3. Sesuaikan Kapasitas vs Ukuran Data</strong>
            <span class="pill yellow">Anti-Overfit</span>
          </div>
          <p style="font-size:11.5px; margin:0;">Model lebih besar <strong>tidak otomatis lebih bagus</strong>! Data kecil butuh kapasitas pas agar tidak menghafal latar belakang.</p>
          <div style="margin-top:auto; background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:6px 9px; font-size:10.8px;"><strong>Bukti FrozenVision:</strong> <code>C2</code> (<strong>98K params</strong>) menang telak atas <code>C5</code> (<strong>2,2M params</strong> overfit).</div>
        </div>
        <div class="card tint-red" style="padding:12px 14px; gap:6px;">
          <div class="card-top-bar bar-red"></div>
          <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="font-size:13.2px; color:#C5221F;">4. Ongkos Deploy &amp; Aturan Tie-Break</strong>
            <span class="pill red">Production Fit</span>
          </div>
          <p style="font-size:11.5px; margin:0;">Timbang ukuran file (<code>{size_mb} MB</code>), latency CPU (<code>{plain_ms:.1f} ms</code>), batas RAM cloud, &amp; kebutuhan Grad-CAM sebelum memilih pemenang.</p>
          <div style="margin-top:auto; background:#FFF; border:1px solid #F6AEA9; border-radius:7px; padding:6px 9px; font-size:10.8px;"><strong>Tie-Break:</strong> Jika selisih skor <code>&lt; 2 pp</code>, selalu pilih model yang <strong>lebih ringan &amp; cepat</strong>!</div>
        </div>
      </div>
      <div class="card surface" style="margin-top:9px; padding:9px 14px; flex-direction:row; justify-content:space-between; align-items:center;">
        <div style="font-size:11.8px;"><strong>Prinsip Emas Eksperimen:</strong> <em>Change One Thing at a Time!</em> Ubah 1 variabel per percobaan (arsitektur <strong>atau</strong> LR <strong>atau</strong> augmentasi) dan catat hasilnya agar keputusanmu dapat dipertanggungjawabkan.</div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S37 · SEGMEN KHUSUS #2: KAPAN PERBAIKI DATA VS GANTI MODEL (4.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Kapan Perbaiki Data vs Kapan Ganti Model?",
            "Alokasi waktu: 4.0 menit. Berikan peta keputusan praktis (Data-Centric vs Model-Centric): bagaimana membaca gejala kurva Train/Val dan error agar tidak membuang waktu mengganti model saat masalahnya ada di data.",
            """
      <div class="kicker">BAGIAN 5.2 &middot; SEGMEN KHUSUS &middot; DATA-CENTRIC DECISION TREE</div>
      <h2>Kapan <span class="hl-green">Perbaiki Data</span> vs Kapan <span class="hl-blue">Ubah Model</span>?</h2>
      <div class="grid-3" style="gap:12px; margin-top:8px;">
        <div class="card tint-red" style="padding:13px 14px; gap:6px;">
          <div class="card-top-bar bar-red"></div>
          <span class="pill red" style="width:fit-content;">GEJALA 1 &middot; UNDERFITTING</span>
          <strong style="font-size:13px;">Train Loss &amp; Val Loss Sama-Sama Tinggi</strong>
          <p style="font-size:11.4px; margin:0; color:#3C4043;"><em>Contoh di proyek kita:</em> <code>C1</code> (terlalu mini), <code>C4</code> (LR 1e-2 terlalu besar), atau <code>Run B</code> (6 augmentasi terlalu keras).</p>
          <div style="margin-top:auto; background:#FFF; border:1px solid #F6AEA9; border-radius:7px; padding:7px 9px; font-size:11.2px;">
            <strong>Aksi Tepat (Model/Training):</strong> Cek ulang LR, kurangi augmentasi berlebihan, atau tambah kapasitas blok CNN secukupnya.
          </div>
        </div>
        <div class="card tint-yellow" style="padding:13px 14px; gap:6px;">
          <div class="card-top-bar bar-yellow"></div>
          <span class="pill yellow" style="width:fit-content;">GEJALA 2 &middot; OVERFITTING</span>
          <strong style="font-size:13px;">Train Bagus, Tapi Val Cepat Memburuk</strong>
          <p style="font-size:11.4px; margin:0; color:#3C4043;"><em>Contoh di proyek kita:</em> <code>C5</code> (Flatten 2,2M params) cepat hafal 8 lokasi latih, lalu gagal di 3 lokasi Val.</p>
          <div style="margin-top:auto; background:#FFF; border:1px solid #FDE293; border-radius:7px; padding:7px 9px; font-size:11.2px;">
            <strong>Aksi Tepat (Regularisasi + Data):</strong> Pakai model lebih hemat (<code>GAP</code>), <code>Dropout</code>, <code>EarlyStopping</code>, &amp; tambah variasi lokasi foto.
          </div>
        </div>
        <div class="card tint-green" style="padding:13px 14px; gap:6px; border:2px solid #34A853;">
          <div class="card-top-bar bar-green"></div>
          <span class="pill green" style="width:fit-content;">GEJALA 3 &middot; DATA BOTTLENECK ★</span>
          <strong style="font-size:13px; color:#137333;">Error Menumpuk di Kondisi/Kelas Tertentu</strong>
          <p style="font-size:11.4px; margin:0; color:#202124;"><em>Contoh di proyek kita:</em> Latar Ramai cuma 24.2% di Train (gap 25 pp) &amp; figurin terlalu kecil di frame.</p>
          <div style="margin-top:auto; background:#FFF; border:1px solid #A8DAB5; border-radius:7px; padding:7px 9px; font-size:11.2px;">
            <strong>Aksi Tepat (Data-Centric!):</strong> Berhenti utak-atik model dulu &mdash; perbaiki <strong>kualitas, keseimbangan, &amp; framing data</strong>!
          </div>
        </div>
      </div>
      <div class="card surface" style="margin-top:11px; padding:10px 15px;">
        <div style="font-size:12px; color:#202124;">
          <strong>Rahasia Praktisi AI:</strong> Di proyek dunia nyata, <strong>80% lompatan performa terbesar datang dari memperbaiki data</strong> (lebih bersih, seimbang, bebas bias), bukan sekadar mengganti arsitektur secara acak.
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S38 · SEGMEN KHUSUS #3: PESAN & BEKAL PROYEK COMPUTER SCIENCE SELANJUTNYA (4.0m)
    # ------------------------------------------------------------------
    slides.append(
        _sec(
            "Pesan & Bekal untuk Proyek Computer Science Selanjutnya",
            "Alokasi waktu: 4.0 menit. Sampaikan pesan personal yang hangat, membumi, dan memotivasi untuk perjalanan panjang peserta di bidang Computer Science: 5 Prinsip Emas CS Engineer & Peta Langkah Berikutnya.",
            """
      <div class="kicker">BAGIAN 5.3 &middot; SEGMEN KHUSUS &middot; COMPUTER SCIENCE JOURNEY COMPASS</div>
      <h2>Bekal untuk <span class="hl-green">Perjalanan Panjang</span> di Bidang <span class="hl-blue">Computer Science</span></h2>
      <div class="split-55-45" style="gap:14px; margin-top:6px;">
        <div class="card surface" style="padding:13px 15px; gap:7px;">
          <div class="card-top-bar bar-blue"></div>
          <strong style="font-size:13.5px; color:#1A73E8;">🧭 5 Prinsip Emas Engineer Computer Science</strong>
          <div style="display:flex; flex-direction:column; gap:6px; font-size:11.5px; line-height:1.45;">
            <div><strong>1. Problem First, Code Second:</strong> Pahami dulu masalah, pengguna, &amp; ukuran suksesnya sebelum menulis baris kode pertama.</div>
            <div><strong>2. Reproducibility adalah Superpower:</strong> Biasakan mencatat <code>SEED</code>, <code>requirements.txt</code>, <code>README.md</code>, &amp; struktur folder rapi &mdash; dirimu 6 bulan lagi akan berterima kasih.</div>
            <div><strong>3. Jujur pada Data &amp; Keterbatasan:</strong> Di akademik maupun industri CS, mengakui limitasi secara ilmiah jauh lebih terhormat daripada skor tinggi hasil <em>data leakage</em>.</div>
            <div><strong>4. Bangun End-to-End v1 Dulu, Baru Iterasi:</strong> Selesaikan alur utuh dari data sampai demo sederhana (v1), lalu perbaiki bertahap ke v2 &mdash; jangan terjebak perfeksionisme di satu tahap.</div>
            <div><strong>5. Berteman dengan Error &amp; Dokumentasi:</strong> Pesan error bukan tanda gagal; 80% keahlian CS lahir dari ketenangan membaca log error &amp; menguji hipotesis satu per satu.</div>
          </div>
          <div style="margin-top:auto; background:#F8F9FA; border:1px solid #DADCE0; border-radius:8px; padding:8px 10px; font-size:10.6px; display:flex; align-items:center; justify-content:space-between; gap:5px;">
            <span class="pill blue">Piksel &amp; EDA</span><span>&rarr;</span>
            <span class="pill red">Neural Net</span><span>&rarr;</span>
            <span class="pill yellow">CNN &amp; Eval</span><span>&rarr;</span>
            <span class="pill green">FrozenVision Live!</span>
          </div>
        </div>
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="card tint-green" style="padding:11px 13px; gap:3px;">
            <strong style="font-size:12.2px; color:#137333;">Langkah 1 &middot; Kuasai Fondasi Software Engineering</strong>
            <span style="font-size:11.1px;">Biasakan Git/GitHub, kode modular (pisah logika vs UI seperti <code>inference_utils.py</code> + <code>i18n.py</code>), dan uji otomatis sederhana.</span>
          </div>
          <div class="card tint-blue" style="padding:11px 13px; gap:3px;">
            <strong style="font-size:12.2px; color:#1A73E8;">Langkah 2 &middot; Latih Intuisi Evaluasi &amp; Sistem Produksi</strong>
            <span style="font-size:11.1px;">Pahami bagaimana kode &amp; model hidup di dunia nyata: performa CPU/RAM, pengalaman pengguna, monitoring, hingga skalabilitas (Web &rarr; API).</span>
          </div>
          <div class="card tint-yellow" style="padding:11px 13px; gap:3px;">
            <strong style="font-size:12.2px; color:#8A5A00;">Langkah 3 &middot; Ceritakan Karyamu Jadi Portofolio</strong>
            <span style="font-size:11.1px;">Setiap proyek yang tuntas (seperti dashboard 3-bahasa ID/EN/DE ini!) simpan rapi dengan cerita <em>Masalah &rarr; Metode &rarr; Bukti &rarr; Limitasi &rarr; Link Live</em>.</span>
          </div>
        </div>
      </div>
""",
            footer,
        )
    )

    # ------------------------------------------------------------------
    # S39 · 3 PESAN KUNCI & CLOSING (2.0m)
    # ------------------------------------------------------------------
    slides.append(
        make_summary_3pillars_slide(
            session_id="P08 HALF-PROJECT 3",
            title_html="3 Pesan Kunci <span class='hl-green'>Model Deployment</span> &amp; Penutup",
            kicker="BAGIAN 5.4 &middot; PENUTUP TRACK DEEP LEARNING (CRISP-DM FASE 1–6)",
            pillars=[
                {
                    "bar": "blue",
                    "badge": "PILAR 1 · KONSISTENSI",
                    "title": "Kunci Preprocessing & Modularitas",
                    "bullets": [
                        "Pisahkan <code>inference_utils.py</code> &amp; <code>i18n.py</code> dari UI.",
                        "Kunci EXIF + Letterbox 512&times;512 tanpa <code>/255</code> ganda.",
                        "Buktikan uji anti-skew 10/10 identik sebelum upload cloud.",
                    ],
                    "foot_html": "Bebas Training-Serving Skew",
                },
                {
                    "bar": "green",
                    "badge": "PILAR 2 · TRANSPARANSI",
                    "title": "Dashboard 4-Tab + 3 Bahasa Jujur",
                    "bullets": [
                        "Tampilkan siklus utuh: <strong>Home · Train · Validation · Test</strong>.",
                        "Berani menandai <strong>RAGU / UNCERTAIN / UNSICHER</strong> (&lt;50%).",
                        "Sertakan batasan <em>Closed-Set</em> &amp; Grad-CAM non-kausal.",
                    ],
                    "foot_html": "Responsible AI · ID / EN / DE",
                },
                {
                    "bar": "yellow",
                    "badge": "PILAR 3 · CS MINDSET",
                    "title": "Deploy Nyata &amp; Terus Bertumbuh",
                    "bullets": [
                        "<code>tensorflow-cpu</code> + <code>@st.cache_resource</code> &rarr; Streamlit Cloud / HF.",
                        "Pilih model dengan 4 kompas &amp; pola pikir <em>Data-Centric</em>.",
                        "Bawa disiplin dokumentasi &amp; iterasi v1 &rarr; v2 ke proyek CS berikutnya!",
                    ],
                    "foot_html": "Siap Melangkah Lebih Jauh",
                },
            ],
            banner_left_html="<strong>Selamat!</strong> Anda telah menuntaskan seluruh perjalanan <strong>P01–P08</strong> (Data &rarr; CNN &rarr; Evaluasi &rarr; Web Live 3 Bahasa).",
            banner_quote="“Perjalanan Computer Science adalah maraton belajar — terus bangun, uji dengan jujur, dan bagikan karyamu.”",
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Tutup seluruh rangkaian pertemuan dengan apresiasi hangat atas ketekunan peserta dari P01 sampai berhasil membangun aplikasi web dashboard live!",
        )
    )

    # ------------------------------------------------------------------
    # S40 · REFERENSI RESMI (0.0m)
    # ------------------------------------------------------------------
    slides.append(
        make_references_slide(
            kicker="REFERENSI RESMI &middot; BELAJAR MANDIRI (0 MENIT)",
            title_html="Referensi <span class='hl-blue'>Deployment, Keras &amp; Grad-CAM</span>",
            cards=[
                {
                    "num": "01",
                    "title": "Keras Grad-CAM Example (PLAN.md)",
                    "url": "https://keras.io/examples/vision/grad_cam",
                    "tag": "Terverifikasi",
                    "desc": "Referensi resmi implementasi <code>GradientTape</code> Grad-CAM pada layer konvolusi terakhir CNN Keras.",
                    "ctx": "S15 · S23",
                    "accent": "acc-blue",
                    "featured": True,
                },
                {
                    "num": "02",
                    "title": "Paper Grad-CAM — Selvaraju dkk. (PLAN.md)",
                    "url": "https://arxiv.org/abs/1610.02391",
                    "tag": "Paper Resmi",
                    "desc": "Makalah asli Grad-CAM yang menjelaskan peta panas gradien beserta batasan interpretasinya.",
                    "ctx": "S11 · S23",
                    "accent": "acc-green",
                },
                {
                    "num": "03",
                    "title": "Keras Guide: Saving & Serialization [CEK LINK]",
                    "url": "https://keras.io/guides/serialization_and_saving/",
                    "tag": "[CEK LINK]",
                    "desc": "Panduan format baku <code>.keras</code> pada Keras 3 untuk memuat ulang model di produksi tanpa loss.",
                    "ctx": "S04 · S14",
                    "accent": "acc-yellow",
                },
                {
                    "num": "04",
                    "title": "Streamlit Docs: Caching & Deploy [CEK LINK]",
                    "url": "https://docs.streamlit.io/deploy/streamlit-community-cloud",
                    "tag": "[CEK LINK]",
                    "desc": "Panduan resmi <code>@st.cache_resource</code> dan langkah deploy gratis ke Streamlit Community Cloud.",
                    "ctx": "S22 · S30",
                    "accent": "acc-blue",
                },
                {
                    "num": "05",
                    "title": "Hugging Face Spaces Docker SDK [CEK LINK]",
                    "url": "https://huggingface.co/docs/hub/spaces-sdks-docker",
                    "tag": "[CEK LINK]",
                    "desc": "Dokumentasi resmi menjalankan aplikasi Streamlit pada HF Spaces 16 GB RAM via <code>Dockerfile</code> port 7860.",
                    "ctx": "S08 · S31",
                    "accent": "acc-green",
                },
                {
                    "num": "06",
                    "title": "Leakage & Reproducibility — Kapoor dkk. [CEK LINK]",
                    "url": "https://arxiv.org/abs/2207.07048",
                    "tag": "[CEK LINK]",
                    "desc": "Rujukan ilmiah PLAN.md tentang menjaga kejujuran evaluasi, mencegah leakage, & reproducibility di riset CS.",
                    "ctx": "S36 · S38",
                    "accent": "acc-red",
                },
            ],
            route_title="Rute Tindak Lanjut Mandiri Setelah Sesi",
            route_badge="Opsional · 3 Langkah Go Live",
            route_steps=[
                ("#1A73E8", "1. Upload ke GitHub:", "Ekstrak FrozenVision.zip & upload seluruh isi FrozenVision/ (~3 MB)."),
                ("#137333", "2. Deploy Cloud:", "Pilih Python 3.11 di share.streamlit.io atau gunakan Dockerfile di HF Spaces."),
                ("#8A5A00", "3. Tes 3 Bahasa di HP:", "Coba Home, Train, Validation, & Test dalam ID/EN/DE lalu simpan sebagai portofolio CS!"),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Slide referensi opsional untuk belajar mandiri dan dokumentasi deployment resmi.",
            data_title="Referensi Resmi P08",
        )
    )

    return slides
