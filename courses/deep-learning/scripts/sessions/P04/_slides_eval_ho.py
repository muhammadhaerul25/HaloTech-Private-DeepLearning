"""Slides 40–57 for P04: Evaluasi (Kuis 5 Soal, Kamus 16 Istilah, 2 Referensi) + Hands-On 6 Langkah + Penutup Putih Google I/O."""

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


def build_eval_and_ho_slides(d: dict, footer: str) -> list[str]:
    n_tot = d["total_images"]
    e2 = d["e2_arch"]
    pre = d["pretrained"]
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

    # =========================================================================
    # S40 · COVER EVALUASI (0.5m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-yellow",
            kicker="EVALUASI &amp; REFERENSI &middot; PEMANTAPAN TEORI",
            title="Kuis 5 Soal, Kamus &amp; Referensi",
            description="Kita cek pemahaman CNN &amp; Transfer Learning dulu sebelum membuka notebook hands-on di Google Colab / lokal.",
            chips=[
                ("1", "Kuis Interaktif 5 Soal", "5.0m &middot; Klik A/B/C langsung cek jawaban"),
                ("2", "Kamus 16 Istilah Kunci", "2.0m &middot; Cari, filter Bab 1–4, &amp; lompat slide"),
                ("3", "12 Referensi Materi", "0.0m &middot; Tautan belajar mandiri terkurasi"),
            ],
            footer_label=footer,
            data_title="Cover — Kuis, Kamus &amp; Referensi P04",
            notes="Alokasi waktu: 0.5 menit. Transisi dari teori Bab 1–4 ke blok Evaluasi 7.5 menit sebelum mulai praktik Hands-On.",
        )
    )

    # =========================================================================
    # S41–S45 · KUIS 1–5 (5 × 1.0m = 5.0m)
    # =========================================================================
    quiz_specs = [
        {
            "id": "quiz1",
            "idx": 1,
            "kicker": "KUIS 1/5 &middot; KONVOLUSI, STRIDE &amp; PADDING",
            "title": 'Menghitung Ukuran Output <span class="hl-blue">Conv2D</span>',
            "q": "Sebuah foto berukuran <code>64&times;64&times;3</code> melewati <code>Conv2D(16, kernel=3, strides=2, padding='same')</code>. Berapa ukuran Feature Map keluarannya?",
            "choices": [
                "A. 64 &times; 64 &times; 16",
                "B. 32 &times; 32 &times; 16",
                "C. 32 &times; 32 &times; 3",
            ],
            "ok": "B",
            "bar": "blue",
            "ans": "<strong>Jawaban: B (32 &times; 32 &times; 16).</strong> <code>strides=2</code> dengan <code>padding='same'</code> membelah tinggi dan lebar jadi separuh (<code>64/2 = 32</code>), sementara jumlah channel selalu mengikuti jumlah filter (<code>16</code>).",
            "vq": """
              <img src="assets/P04/thumb_elsa.jpg" alt="Elsa" style="width:110px; height:110px; object-fit:cover; border-radius:10px; border:1.5px solid #4285F4; margin-bottom:8px;"/>
              <div class="mini-box" style="font-family:var(--font-code); font-size:11.5px; background:#E8F0FE; border-color:#C6DAFC;">64&times;64&times;3 &rarr; Conv2D(16, K=3, S=2, Same)</div>
            """,
            "va": """
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; 32 &times; 32 &times; 16</div>
              <div class="mini-box" style="text-align:left; font-size:12px; background:#E6F4EA; border-color:#A8DAB5;">
                &bull; Tinggi &amp; Lebar: <code>64 / 2 = 32</code> (efek Stride 2).<br/>
                &bull; Channel: <code>16</code> filter = 16 Feature Map.
              </div>
            """,
            "dt": "Kuis 1/5 — Ukuran Output Conv2D",
        },
        {
            "id": "quiz2",
            "idx": 2,
            "kicker": "KUIS 2/5 &middot; POOLING &amp; PARAMETER SHARING",
            "title": 'Mengapa CNN Jauh Lebih Hemat dari <span class="hl-blue">Dense</span>?',
            "q": "Mengapa 1 layer <code>Conv2D(32, 3&times;3)</code> hanya butuh <code>896</code> parameter, sedangkan <code>Dense(32)</code> pada foto <code>224&times;224&times;3</code> meledak ke <code>4,8 juta</code> parameter?",
            "choices": [
                "A. Karena Conv2D menghapus 90% piksel foto sebelum dihitung",
                "B. Karena bobot kernel 3&times;3 yang sama dipakai ulang menggeser seluruh foto (Parameter Sharing)",
                "C. Karena Conv2D tidak punya bias maupun fungsi aktivasi ReLU",
            ],
            "ok": "B",
            "bar": "blue",
            "ans": f"<strong>Jawaban: B.</strong> <em>Parameter Sharing</em> memakai ulang 1 set bobot <code>3&times;3&times;3</code> di semua posisi gambar sehingga <strong>{e2['param_sharing_ratio']:,.0f}&times; lebih hemat</strong> daripada Dense yang memasang bobot terpisah untuk setiap piksel.",
            "vq": f"""
              <div style="display:flex; flex-direction:column; gap:8px;">
                <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9;"><strong>Dense(32):</strong> <code>{e2['single_dense32_params']:,}</code> param</div>
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;"><strong>Conv2D(32):</strong> <code>{e2['single_conv32_params']:,}</code> param</div>
                <div style="font-size:11.5px; color:#5F6368;">Apa rahasia penghematan {e2['param_sharing_ratio']:,.0f}&times; ini?</div>
              </div>
            """,
            "va": """
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Parameter Sharing + Pooling</div>
              <div class="mini-box" style="text-align:left; font-size:12px; background:#E6F4EA; border-color:#A8DAB5;">
                1 filter 3&times;3 punya bobot tetap <code>3&times;3&times;3 + 1 = 28</code> angka dan digeser ke seluruh foto. Ditambah MaxPooling 2&times;2 (0 param) untuk meringkas ukuran peta!
              </div>
            """,
            "dt": "Kuis 2/5 — Parameter Sharing &amp; Pooling",
        },
        {
            "id": "quiz3",
            "idx": 3,
            "kicker": "KUIS 3/5 &middot; PRETRAINED WEIGHTS &amp; ZERO-SHOT",
            "title": 'Makna <span class="hl-red">Zero-Shot</span> &amp; Bobot ImageNet',
            "q": "Saat menguji foto Frozen dengan MobileNetV2 ImageNet (<code>include_top=True</code>), label keluarannya meleset (mis. <em>hammer</em> atau <em>Band_Aid</em>). Langkah perbaikan yang paling tepat adalah...",
            "choices": [
                "A. Membuang seluruh bobot ImageNet dan melatih dari weights=None",
                "B. Melepas classifier 1.000 kelas (include_top=False), membekukan Base CNN, lalu memasang Head 5 kelas baru",
                "C. Mengubah nama kelas Frozen mengikuti label ImageNet",
            ],
            "ok": "B",
            "bar": "red",
            "ans": f"<strong>Jawaban: B.</strong> Fitur dari Base Pretrained CNN sudah mengelompokkan 5 karakter dengan skor 1-NN <strong>{e5['feat_1nn_acc']}%</strong> tanpa training! Cukup lepas classifier 1.000 kelasnya dan latih head 5 kelas.",
            "vq": """
              <img src="assets/P04/thumb_olaf.jpg" alt="Olaf" style="width:112px; height:112px; object-fit:cover; border-radius:10px; border:1.5px solid #EA4335; margin-bottom:8px;"/>
              <div class="mini-box" style="background:#FCE8E6; border-color:#F6AEA9; font-size:11.5px;">ImageNet menebak Olaf bukan 'olaf'. Apa yang perlu diganti?</div>
            """,
            "va": """
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Simpan Base, Ganti Head!</div>
              <div class="mini-box" style="text-align:left; font-size:12px; background:#E6F4EA; border-color:#A8DAB5;">
                <code>include_top=False</code> melepas classifier 1.000 kelas sambil mempertahankan 154 layer ekstraktor fitur tepi, tekstur, &amp; bentuk.
              </div>
            """,
            "dt": "Kuis 3/5 — Pretrained Weights &amp; Zero-Shot",
        },
        {
            "id": "quiz4",
            "idx": 4,
            "kicker": "KUIS 4/5 &middot; FEATURE EXTRACTION VS FINE-TUNING",
            "title": 'Membedakan <span class="hl-green">Tahap 1</span> &amp; <span class="hl-green">Tahap 2</span>',
            "q": "Apa perbedaan utama antara <strong>Feature Extraction</strong> dan <strong>Fine-Tuning</strong> dalam Transfer Learning 2 tahap?",
            "choices": [
                "A. Feature Extraction membekukan base &amp; melatih head saja; Fine-Tuning membuka sebagian layer atas dengan LR kecil",
                "B. Feature Extraction melatih dari bobot acak; Fine-Tuning memakai bobot ImageNet",
                "C. Fine-Tuning selalu memakai Learning Rate besar (1e-1) agar cepat selesai",
            ],
            "ok": "A",
            "bar": "green",
            "ans": f"<strong>Jawaban: A.</strong> Tahap 1 membekukan base (hanya melatih <code>{fe['trainable_params']:,}</code> param head, <code>LR=1e-3</code>). Tahap 2 membuka sebagian layer atas dengan LR sangat kecil (<code>~2e-5</code>) agar bobot ImageNet tidak rusak.",
            "vq": """
              <div style="display:flex; flex-direction:column; gap:8px;">
                <div class="mini-box" style="background:#E8F0FE; border-color:#C6DAFC;"><strong>Tahap 1:</strong> Feature Extraction (&#128274; Base Beku)</div>
                <div class="mini-box" style="background:#E6F4EA; border-color:#A8DAB5;"><strong>Tahap 2:</strong> Fine-Tuning (&#128275; Buka Top Layers)</div>
              </div>
            """,
            "va": f"""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Hasil Nyata 2 Tahap di Frozen v1</div>
              <div class="mini-box" style="text-align:left; font-size:12px; background:#E6F4EA; border-color:#A8DAB5;">
                &bull; <strong>Tahap 1:</strong> Val Acc <code>{fe['final_val_acc']}%</code> (head matang dulu).<br/>
                &bull; <strong>Tahap 2:</strong> Val Acc naik ke <strong>{ft['final_val_acc']}%</strong> dengan <code>LR=2e-5</code>!
              </div>
            """,
            "dt": "Kuis 4/5 — Feature Extraction vs Fine-Tuning",
        },
        {
            "id": "quiz5",
            "idx": 5,
            "kicker": "KUIS 5/5 &middot; PREPROCESS_INPUT &amp; TRAINING=FALSE",
            "title": 'Dua Aturan Wajib <span class="hl-red">Transfer Learning</span>',
            "q": "Saat melatih MobileNetV2 pada foto Frozen, mengapa kita wajib memakai <code>preprocess_input</code> (<code>[-1, +1]</code>) DAN memanggil <code>base_model(x, training=False)</code>?",
            "choices": [
                "A. Hanya agar kode terlihat rapi tanpa pengaruh ke akurasi",
                "B. Agar skala piksel cocok dengan bobot ImageNet &amp; statistik BatchNorm tidak dirusak batch kecil",
                "C. Agar seluruh layer base tetap ikut mengubah statistik rata-rata di setiap foto",
            ],
            "ok": "B",
            "bar": "yellow",
            "ans": f"<strong>Jawaban: B.</strong> Di eksperimen nyata kita, lupa <code>preprocess_input</code> menjatuhkan Val Acc dari <code>{prep['m11']['val_acc']}% &rarr; {prep['255']['val_acc']}%</code>, sedangkan lupa <code>training=False</code> saat fine-tuning menjatuhkannya ke <strong>{bn['val_acc_training_true_bs4']}%</strong>!",
            "vq": """
              <div style="display:flex; flex-direction:column; gap:8px;">
                <div class="mini-box" style="font-family:var(--font-code); font-size:11px; background:#FEF7E0; border-color:#FDE293;">1. preprocess_input(x) &rarr; [-1, +1]</div>
                <div class="mini-box" style="font-family:var(--font-code); font-size:11px; background:#FCE8E6; border-color:#F6AEA9;">2. base_model(x, training=False)</div>
              </div>
            """,
            "va": f"""
              <div style="font-family:var(--font-title); font-size:13px; font-weight:700; color:#137333; margin-bottom:8px;">&#10003; Dua Pelindung Akurasi!</div>
              <div class="mini-box" style="text-align:left; font-size:12px; background:#E6F4EA; border-color:#A8DAB5;">
                &bull; Tanpa <code>[-1,+1]</code>: Val Acc jatuh ke <code>{prep['255']['val_acc']}%</code>.<br/>
                &bull; Tanpa <code>training=False</code>: Val Acc jatuh ke <code>{bn['val_acc_training_true_bs4']}%</code>.
              </div>
            """,
            "dt": "Kuis 5/5 — preprocess_input &amp; training=False",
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
                notes=f"Alokasi waktu: 1.0 menit. Kuis {q['idx']}/5: minta peserta memilih A/B/C terlebih dulu, diskusikan singkat pengecohnya, lalu buka jawaban.",
                bar_color=q["bar"],
                data_title=q["dt"],
                quiz_progress_idx=q["idx"],
                quiz_total=5,
            )
        )

    # =========================================================================
    # S46 · KAMUS ISTILAH (16 ISTILAH · 4 BAB · 2.0m)
    # =========================================================================
    slides.append(
        make_glossary_slide(
            kicker="KAMUS ISTILAH KUNCI &middot; P04 ARSITEKTUR CNN DAN TRANSFER LEARNING",
            title_html='Kamus <span class="hl-blue">16 Istilah Kunci</span> Hari Ini',
            groups=[
                {
                    "ch": "b1",
                    "color": "b1",
                    "label": "Bab 1",
                    "heading": "Bab 1 &middot; Fondasi CNN",
                    "col": "left",
                    "grow": True,
                    "items": [
                        ("Kernel / Filter", "Matriks bobot kecil (mis. 3&times;3) yang digeser untuk mencari pola lokal pada foto.", 7, "kernel filter konvolusi"),
                        ("Stride &amp; Padding", "Besar langkah geser kernel (Stride) &amp; bingkai nol di tepi foto (Padding).", 11, "stride padding same valid"),
                        ("Feature Map", "Peta hasil penyaringan 1 kernel yang menandai lokasi pola cocok (+ ReLU).", 9, "feature map relu aktivasi"),
                        ("MaxPooling &amp; Sharing", "Meringkas blok 2&times;2 jadi nilai terbesar; bobot kernel dipakai ulang seluruh gambar.", 13, "maxpooling parameter sharing"),
                    ],
                },
                {
                    "ch": "b2",
                    "color": "b2",
                    "label": "Bab 2",
                    "heading": "Bab 2 &middot; Pretrained CNN",
                    "col": "left",
                    "grow": True,
                    "items": [
                        ("ImageNet", "Dataset &gt;1 juta foto 1.000 kelas tempat Pretrained CNN belajar pola visual dasar.", 19, "imagenet dataset"),
                        ("Pretrained Weights", "File bobot W &amp; b matang hasil training sebelumnya (weights='imagenet').", 19, "pretrained weights bobot"),
                        ("Zero-Shot", "Menguji model langsung tanpa melatih ulang — label meleset tapi fitur sudah kaya.", 21, "zero shot prediksi"),
                        ("Feature Embedding", "Vektor ringkas (1.280 angka) yang mengelompokkan karakter serupa secara alami.", 22, "embedding pca ruang fitur"),
                    ],
                },
                {
                    "ch": "b3",
                    "color": "b3",
                    "label": "Bab 3",
                    "heading": "Bab 3 &middot; Transfer Learning",
                    "col": "right",
                    "grow": True,
                    "items": [
                        ("Base Beku (Frozen)", "Base CNN dikunci (base.trainable=False) agar bobot ImageNet tidak berubah.", 27, "base beku frozen trainable"),
                        ("include_top=False", "Melepas classifier 1.000 kelas ImageNet agar kita bisa memasang Head 5 kelas baru.", 27, "include_top lepas classifier head"),
                        ("GAP &amp; Dropout", "GAP merata-ratakan peta 7&times;7 jadi 1 angka; Dropout mematikan neuron acak saat latih.", 28, "gap dropout head"),
                        ("Feature Ext. vs Fine-Tune", "Tahap 1 latih head saja; Tahap 2 buka sebagian layer atas dengan LR sangat kecil.", 32, "feature extraction fine tuning"),
                    ],
                },
                {
                    "ch": "b4",
                    "color": "b4",
                    "label": "Bab 4",
                    "heading": "Bab 4 &middot; Penskalaan &amp; BatchNorm",
                    "col": "right",
                    "grow": True,
                    "items": [
                        ("preprocess_input", "Fungsi penskalaan wajib MobileNetV2 untuk mengubah piksel 0–255 jadi [-1, +1].", 36, "preprocess_input skala -1 1"),
                        ("BatchNormalization", "Layer penormalisasi internal CNN yang menyimpan statistik rata-rata &amp; variasi.", 37, "batchnorm batch normalization"),
                        ("training=False", "Wajib dipasang saat memanggil base_model agar statistik BatchNorm tetap beku.", 37, "training false inferensi"),
                        ("Test Set Terkunci", "Data ujian akhir tidak disentuh di P04; hanya dievaluasi sekali di P08.", 38, "test set evaluasi p08"),
                    ],
                },
            ],
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Tunjukkan cara mencari istilah dan klik tombol SXX untuk melompat balik ke slide asalnya kapan saja saat mengerjakan notebook.",
            data_title="Kamus Istilah P04 (16 Istilah)",
        )
    )

    # =========================================================================
    # S47–S48 · REFERENSI MATERI 1/2 & 2/2 (0.0m · URL STRICTLY FROM PLAN.md)
    # =========================================================================
    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 1/2 (FONDASI CNN)",
            title_html='Referensi Belajar Mandiri: <span class="hl-blue">Fondasi CNN</span>',
            cards=[
                {
                    "num": "1",
                    "title": "Coursera — Convolutional Neural Networks (DeepLearning.AI)",
                    "url": "https://www.coursera.org/learn/convolutional-neural-networks",
                    "tag": "Kursus Utama",
                    "tag_cls": "must",
                    "desc": "Week 1 membahas deteksi tepi, konvolusi, stride, padding, dan pooling secara visual langkah demi langkah.",
                    "ctx": "Bab 1 (S06–S15)",
                    "accent": "acc-blue",
                    "featured": True,
                },
                {
                    "num": "2",
                    "title": "CNN Explainer — Visualisasi Interaktif [CEK LINK]",
                    "url": "https://poloclub.github.io/cnn-explainer/",
                    "tag": "Interaktif",
                    "tag_cls": "code",
                    "desc": "Eksplorasi langsung aliran 1 gambar melewati Conv2D, ReLU, MaxPool hingga Softmax di browser.",
                    "ctx": "Bab 1 (S10–S16)",
                    "accent": "acc-green",
                },
                {
                    "num": "3",
                    "title": "Dumoulin &amp; Visin — Convolution Arithmetic [CEK LINK]",
                    "url": "https://arxiv.org/abs/1603.07285",
                    "tag": "Panduan Teknis",
                    "tag_cls": "doc",
                    "desc": "Referensi lengkap rumus ukuran output konvolusi untuk berbagai kombinasi kernel, stride, dan padding.",
                    "ctx": "Bab 1 (S11)",
                    "accent": "acc-blue",
                },
                {
                    "num": "4",
                    "title": "Stanford CS231n — Convolutional Networks [CEK LINK]",
                    "url": "https://cs231n.github.io/convolutional-networks/",
                    "tag": "Catatan Kuliah",
                    "tag_cls": "doc",
                    "desc": "Penjelasan sistematis parameter sharing, receptive field, dan penyusunan blok CNN (opsional).",
                    "ctx": "Bab 1 (S06–S15)",
                    "accent": "acc-yellow",
                },
                {
                    "num": "5",
                    "title": "3Blue1Brown — But What Is a Neural Network?",
                    "url": "https://www.youtube.com/watch?v=aircAruvnKk",
                    "tag": "Video Visual",
                    "desc": "Pengingat intuitif bagaimana gambar dilihat sebagai grid angka piksel yang diproses berlapis.",
                    "ctx": "Recap P02–P04",
                    "accent": "acc-red",
                },
                {
                    "num": "6",
                    "title": "3Blue1Brown — Playlist Neural Networks (Bab 1–4)",
                    "url": "https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi",
                    "tag": "Video Visual",
                    "desc": "Seri lengkap gradient descent &amp; backpropagation sebagai bekal membaca kurva training di Hands-On.",
                    "ctx": "Bab 1 &amp; 3 (S17, S34)",
                    "accent": "acc-red",
                },
            ],
            route_title="&#128218; Rute Belajar Mandiri Bagian 1 (Fondasi CNN)",
            route_steps=[
                ("#1A73E8", "1. Lihat Visual (#2):", "Buka CNN Explainer 10 menit untuk melihat ulang gerak kernel &amp; pooling."),
                ("#137333", "2. Pahami Tepi (#1):", "Tonton video Week 1 Coursera tentang edge detection &amp; stride/padding."),
                ("#B06000", "3. Cek Rumus (#3):", "Simpan panduan Dumoulin &amp; Visin bila ingin mengecek hitung dimensi manual."),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Referensi opsional Bagian 1 khusus Fondasi CNN; seluruh tautan berasal dari docs/PLAN.md.",
            data_title="Referensi Materi (1/2) — Fondasi CNN",
        )
    )

    slides.append(
        make_references_slide(
            kicker="REFERENSI MATERI &middot; BAGIAN 2/2 (TRANSFER LEARNING)",
            title_html='Referensi Belajar Mandiri: <span class="hl-green">Transfer Learning</span>',
            cards=[
                {
                    "num": "7",
                    "title": "TensorFlow — Transfer Learning &amp; Fine-Tuning (Bahasa ID)",
                    "url": "https://www.tensorflow.org/tutorials/images/transfer_learning?hl=id",
                    "tag": "Wajib Baca ★",
                    "tag_cls": "must",
                    "desc": "Tutorial resmi berbahasa Indonesia: base beku, preprocess_input [-1,+1], training=False, &amp; fine-tuning MobileNetV2.",
                    "ctx": "Bab 3 &amp; 4 (S27–S37)",
                    "accent": "acc-green",
                    "featured": True,
                },
                {
                    "num": "8",
                    "title": "Roboflow — How to Train MobileNetV2 on Custom Dataset",
                    "url": "https://roboflow.com/blog/how-to-train-mobilenetv2-on-a-custom-dataset",
                    "tag": "Tutorial Praktis",
                    "tag_cls": "code",
                    "desc": "Contoh praktis menyiapkan dataset custom dan melatih MobileNetV2 untuk klasifikasi gambar.",
                    "ctx": "Hands-On L5–L6",
                    "accent": "acc-blue",
                },
                {
                    "num": "9",
                    "title": "Sandler dkk. — MobileNetV2 (CVPR 2018)",
                    "url": "https://arxiv.org/abs/1801.04381",
                    "tag": "Paper Asli",
                    "tag_cls": "doc",
                    "desc": "Paper resmi Pretrained CNN ringan yang kita jadikan tulang punggung klasifikasi proyek Frozen.",
                    "ctx": "Bab 2 (S19)",
                    "accent": "acc-yellow",
                },
                {
                    "num": "10",
                    "title": "Yosinski dkk. — How Transferable Are Features? [CEK LINK]",
                    "url": "https://arxiv.org/abs/1411.1792",
                    "tag": "Paper Klasik",
                    "tag_cls": "doc",
                    "desc": "Bukti ilmiah mengapa layer awal CNN bersifat umum dan layer akhir bersifat spesifik tugas.",
                    "ctx": "Bab 2 (S23)",
                    "accent": "acc-red",
                },
                {
                    "num": "11",
                    "title": "Keras Guide — Transfer Learning &amp; Fine-Tuning [CEK LINK]",
                    "url": "https://keras.io/guides/transfer_learning/",
                    "tag": "Dokumentasi",
                    "tag_cls": "code",
                    "desc": "Penjelasan resmi perilaku BatchNormalization &amp; base_model(x, training=False) di Keras 3.",
                    "ctx": "Bab 4 (S37) &amp; P07",
                    "accent": "acc-green",
                },
                {
                    "num": "12",
                    "title": "Keras Example — Grad-CAM Visualization",
                    "url": "https://keras.io/examples/vision/grad_cam",
                    "tag": "Jembatan P08",
                    "tag_cls": "doc",
                    "desc": "Pratinjau bagaimana Feature Map out_relu (7&times;7&times;1280) nanti dipakai melihat area perhatian model di P08.",
                    "ctx": "S20 &rarr; P08",
                    "accent": "acc-blue",
                },
            ],
            route_title="&#128218; Rute Belajar Mandiri Bagian 2 (Transfer Learning)",
            route_steps=[
                ("#137333", "1. Baca Utama (#7):", "Pelajari tutorial resmi TensorFlow (ID) — strukturnya 100% sejalan dengan Hands-On hari ini."),
                ("#1A73E8", "2. Pahami BatchNorm (#11):", "Cek bagian 'Important notes about BatchNormalization' agar bebas jebakan training=False."),
                ("#B06000", "3. Intip Proyek Lanjutan (#12):", "Lihat sekilas bagaimana out_relu nanti membantu kita mengaudit foto polos vs ramai di P08."),
            ],
            footer_label=footer,
            notes="Alokasi waktu: 0.0 menit. Referensi opsional Bagian 2 khusus Transfer Learning; seluruh URL berasal dari docs/PLAN.md.",
            data_title="Referensi Materi (2/2) — Transfer Learning",
        )
    )

    # =========================================================================
    # S46 · COVER HANDS-ON (1.0m)
    # =========================================================================
    slides.append(
        make_cover_roadmap_slide(
            bg_class="bg-blue",
            kicker="HANDS-ON VISUAL-FIRST &middot; 51,0 MENIT PRAKTIK NYATA",
            title="Praktik Arsitektur CNN &amp; Transfer Learning",
            description="6 langkah mikro di notebook dengan sel pendek (2–14 baris) dan 8 latihan # TODO — setiap langkah langsung menghasilkan visual &amp; angka nyata dari foto Frozen v1.",
            chips=[
                ("L1", "Konvolusi &amp; Conv2D", "Kernel tepi Sobel + MaxPool pada Elsa"),
                ("L2", "Muat Pretrained CNN", "Zero-shot ImageNet &amp; model.summary()"),
                ("L3", "Intip 4 Kedalaman", "Plot Feature Map Conv1 &rarr; out_relu"),
                ("L4", "Uji preprocess_input", "Verifikasi histogram skala [-1, +1]"),
                ("L5", "Base Beku + Head Baru", "Latih 6.405 param &amp; plot kurva Val"),
                ("L6", "Scratch vs Transfer", "Bandingkan + ekspor CSV &amp; paragraf Metode"),
            ],
            grid_3x2=True,
            env_strip="&#128211; P04_cnn_architectures_transfer_learning.ipynb &nbsp;|&nbsp; &#128193; data/frozen_v1 (dinamis) &nbsp;|&nbsp; &#9989; 1 Sel = 1 Visual Nyata",
            footer_label=footer,
            data_title="Cover — Hands-On Praktik CNN &amp; Transfer Learning",
            notes="Alokasi waktu: 1.0 menit. Minta peserta membuka notebook P04_cnn_architectures_transfer_learning.ipynb dan menjalankan Setup 1/3 sampai 3/3 + Tahap 0.2 Alat Visualisasi Siap Pakai.",
        )
    )

    # =========================================================================
    # S50–S55 · HANDS-ON LANGKAH 1–6 (50.0m)
    # =========================================================================
    step_labels = ["L1 Conv", "L2 Zero-Shot", "L3 FMap", "L4 Scale", "L5 Base Beku", "L6 Banding"]
    nb_name = "P04_cnn_architectures_transfer_learning.ipynb"

    ho_steps = [
        {
            "num": 1,
            "stage": "Langkah 1",
            "title": "Konvolusi Manual &amp; Conv2D pada Elsa",
            "mins": 8.5,
            "color": "blue",
            "goal": "Melihat sendiri bagaimana kernel Sobel mendeteksi tepi &amp; MaxPool meringkas peta fitur.",
            "bullets": (
                '<li><span class="ho-sub-tag"># TODO 1</span><span>Hitung rumus ukuran output konvolusi untuk <code>stride=2</code> &amp; <code>padding="same"</code>.</span></li>'
                '<li><span class="ho-sub-tag">Jalankan</span><span>Terapkan kernel Sobel vertikal/horizontal + <code>MaxPool 2&times;2</code> pada foto Elsa <code>64&times;64</code>.</span></li>'
                '<li><span class="ho-sub-tag"># TODO 2</span><span>Rakit 1 layer <code>Conv2D(32, 3)</code> lalu bandingkan jumlah parameternya dengan <code>Dense(32)</code>.</span></li>'
            ),
            "theory": "Sesuai Bab 1 (Slide 06–13): Kernel, Stride, Padding, ReLU &amp; Parameter Sharing",
            "check": "<code>assert</code> lolos &middot; Foto tepi Elsa muncul jelas &middot; Terbukti Conv32 (<code>896</code>) vs Dense32 (<code>4.816.928</code>).",
            "callout": "<strong>Momen Aha:</strong> Hanya 9 angka kecil per channel sudah cukup melukis garis tubuh &amp; gaun Elsa dengan tajam!",
            "code": (
                "# TODO 1: Hitung output Conv2D (224x224, K=3, S=2, P=1)\n"
                "out_size = (224 - 3 + 2 * 1) // 2 + 1\n"
                "assert out_size == 112\n\n"
                "# Visualisasi konvolusi Sobel + MaxPool nyata pada Elsa\n"
                "tampilkan_konvolusi_elsa(foto_elsa_64)"
            ),
            "img": "assets/P04/ho_step1_conv_edge.png",
            "cap": "Output nyata Langkah 1: Foto Elsa → Sobel Vertikal (+ReLU) → Sobel Horizontal → MaxPool 2×2 (32×32).",
        },
        {
            "num": 2,
            "stage": "Langkah 2",
            "title": "Muat Pretrained CNN &amp; Uji Zero-Shot",
            "mins": 8.0,
            "color": "red",
            "goal": "Membuktikan langsung mengapa label ImageNet meleset sekaligus membedah isi <code>model.summary()</code>.",
            "bullets": (
                '<li><span class="ho-sub-tag red"># TODO 3</span><span>Muat <code>MobileNetV2(weights="imagenet", include_top=True)</code> &amp; cetak jumlah layer + parameter.</span></li>'
                '<li><span class="ho-sub-tag red">Jalankan</span><span>Prediksi 5 foto karakter Frozen secara <em>zero-shot</em> &amp; tampilkan galeri Top-3 ImageNet.</span></li>'
                '<li><span class="ho-sub-tag red">Amati</span><span>Catat label aneh yang muncul (mis. <code>hammer</code>, <code>Band_Aid</code>) dan hubungkan dengan 1.000 kelas.</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 19 &amp; 21): Pretrained Weights &amp; Uji Zero-Shot",
            "check": f"Galeri 5 karakter muncul &middot; Total param full = <code>{pre['full_imagenet_params']:,}</code> &middot; Base = <code>{pre['base_layers']}</code> layer.",
            "callout": "<strong>Momen Aha:</strong> Model sama sekali tidak rusak — ia hanya memakai daftar 1.000 kelas bawaan ImageNet yang belum mengenal Frozen!",
            "code": (
                "# TODO 3: Muat Pretrained CNN ImageNet (utuh 1.000 kelas)\n"
                "model_imagenet = tf.keras.applications.MobileNetV2(\n"
                "    weights='imagenet', include_top=True\n"
                ")\n"
                "tampilkan_zeroshot_frozen(model_imagenet, sample_5_foto)"
            ),
            "img": "assets/P04/ho_step2_zeroshot_summary.png",
            "cap": "Output nyata Langkah 2: 5 foto Frozen beserta 2 tebakan teratas ImageNet sebelum dilakukan Transfer Learning.",
        },
        {
            "num": 3,
            "stage": "Langkah 3",
            "title": "Intip Feature Map di 4 Kedalaman",
            "mins": 8.0,
            "color": "yellow",
            "goal": "Melihat dengan mata sendiri perubahan fitur dari tepi tajam (layer awal) ke konsep abstrak (<code>out_relu</code>).",
            "bullets": (
                '<li><span class="ho-sub-tag yellow"># TODO 4</span><span>Muat Base CNN tanpa classifier lama (<code>include_top=False</code>) dan verifikasi bentuk output <code>(7, 7, 1280)</code>.</span></li>'
                '<li><span class="ho-sub-tag yellow">Jalankan</span><span>Ekstrak Feature Map nyata Elsa di 4 kedalaman: <code>Conv1_relu</code>, <code>block_6</code>, <code>block_13</code>, <code>out_relu</code>.</span></li>'
                '<li><span class="ho-sub-tag yellow">Amati</span><span>Bandingkan ketajaman bentuk figurin di layer awal vs kepadatan konsep di <code>out_relu</code>.</span></li>'
            ),
            "theory": "Sesuai Bab 2 (Slide 20 &amp; 23): Hierarki Fitur &amp; Layer Umum vs Spesifik",
            "check": "<code>assert base_model.output_shape == (None, 7, 7, 1280)</code> lolos &middot; Strip 4 kedalaman tampil rapi.",
            "callout": "<strong>Bekal P08:</strong> Layer <code>out_relu (7&times;7&times;1280)</code> yang baru kita intip inilah yang nanti menjadi bahan baku <strong>Grad-CAM</strong>!",
            "code": (
                "# TODO 4: Muat Base Pretrained CNN tanpa classifier lama\n"
                "base_model = tf.keras.applications.MobileNetV2(\n"
                "    input_shape=(IMG_SIZE, IMG_SIZE, 3),\n"
                "    include_top=False, weights='imagenet'\n"
                ")\n"
                "tampilkan_feature_map_4_kedalaman(base_model, foto_elsa_224)"
            ),
            "img": "assets/P04/ho_step3_fmap_depths.png",
            "cap": "Output nyata Langkah 3: Evolusi Feature Map MobileNetV2 ImageNet dari 112×112×32 hingga 7×7×1280.",
        },
        {
            "num": 4,
            "stage": "Langkah 4",
            "title": "Verifikasi Skala <code>preprocess_input</code>",
            "mins": 8.0,
            "color": "green",
            "goal": "Memastikan piksel foto benar-benar berubah dari <code>[0, 255]</code> menjadi <code>[-1.0, +1.0]</code> sebelum masuk ke CNN.",
            "bullets": (
                '<li><span class="ho-sub-tag green"># TODO 5</span><span>Terapkan <code>mobilenet_v2.preprocess_input(...)</code> pada batch foto Frozen dan cek nilai <code>min</code> &amp; <code>max</code>.</span></li>'
                '<li><span class="ho-sub-tag green">Jalankan</span><span>Plot histogram piksel sebelum vs sesudah agar terlihat pergeseran pusat distribusi ke <code>0.0</code>.</span></li>'
                '<li><span class="ho-sub-tag green">Cek Bug</span><span>Bandingkan hasil pembagian <code>/ 255.0</code> (salah!) vs <code>preprocess_input</code> (benar!).</span></li>'
            ),
            "theory": "Sesuai Bab 4 (Slide 36): Penskalaan Input Wajib [-1, +1]",
            "check": "<code>assert x_prep.min() &gt;= -1.01 and x_prep.max() &lt;= 1.01</code> &amp; ada nilai negatif.",
            "callout": "<strong>Kebiasaan Emas:</strong> Selalu cetak <code>min/max</code> tensor pertama kali sebelum menjalankan <code>model.fit()</code>!",
            "code": (
                "from tensorflow.keras.applications.mobilenet_v2 import preprocess_input\n\n"
                "# TODO 5: Ubah skala piksel [0..255] ke [-1..+1]\n"
                "x_prep = preprocess_input(foto_elsa_224.copy())\n"
                "assert -1.01 <= x_prep.min() < 0.0 and x_prep.max() <= 1.01\n"
                "tampilkan_histogram_skala(foto_elsa_224, x_prep)"
            ),
            "img": "assets/P04/ho_step4_preprocess_hist.png",
            "cap": "Output nyata Langkah 4: Histogram piksel mentah [0..255] (merah) vs hasil preprocess_input [-1..+1] (hijau).",
        },
        {
            "num": 5,
            "stage": "Langkah 5",
            "title": "Base Beku + Head Baru &amp; Latih Tahap 1",
            "mins": 9.0,
            "color": "blue",
            "goal": "Merakit model Transfer Learning lengkap (<code>training=False</code>) dan melatih Head <code>6.405</code> param pada split sementara.",
            "bullets": (
                '<li><span class="ho-sub-tag"># TODO 6</span><span>Bekukan badan (<code>base_model.trainable = False</code>) dan pastikan <code>base_model(x, training=False)</code>.</span></li>'
                '<li><span class="ho-sub-tag"># TODO 7</span><span>Pasang Head Baru: <code>GlobalAveragePooling2D &rarr; Dropout(0.25) &rarr; Dense(5, "softmax")</code>.</span></li>'
                '<li><span class="ho-sub-tag">Jalankan</span><span>Verifikasi <code>trainable_params == 6.405</code>, jalankan <code>model.fit()</code>, dan plot kurva Train/Val!</span></li>'
            ),
            "theory": "Sesuai Bab 3 &amp; 4 (Slide 27–31 &amp; 37): Base Beku, GAP, Dropout, Dense(5), &amp; training=False",
            "check": f"<code>trainable == {fe['trainable_params']:,}</code> &middot; Kurva Loss turun &middot; Val Acc melompat jauh di atas tebakan acak 20%!",
            "callout": "<strong>Pengingat Split:</strong> Split di sel ini bersifat sementara (train/val saja). Split resmi anti-leakage kita bangun di <strong>P05</strong>!",
            "code": (
                "# TODO 6 & 7: Base Beku + training=False + Head Baru\n"
                "base_model.trainable = False\n"
                "x = preprocess_input(inputs)\n"
                "x = base_model(x, training=False)\n"
                "x = tf.keras.layers.GlobalAveragePooling2D()(x)\n"
                "x = tf.keras.layers.Dropout(0.25)(x)\n"
                "outputs = tf.keras.layers.Dense(len(CLASS_NAMES), activation='softmax')(x)"
            ),
            "img": "assets/P04/ho_step5_fe_curves.png",
            "cap": f"Output nyata Langkah 5: Kurva Train/Val Feature Extraction 10 epoch (Val Acc mencapai {fe['final_val_acc']}%).",
        },
        {
            "num": 6,
            "stage": "Langkah 6",
            "title": "Scratch vs Transfer &amp; Paragraf Metode",
            "mins": 8.5,
            "color": "green",
            "goal": "Membandingkan CNN dari nol vs Transfer Learning dalam 1 tabel + menyusun paragraf alasan kandidat Bab Metode.",
            "bullets": (
                '<li><span class="ho-sub-tag green">Jalankan</span><span>Latih pembanding <strong>CNN Klasik (Dari Nol)</strong> (<code>101.829</code> param acak) pada split train/val yang sama persis.</span></li>'
                '<li><span class="ho-sub-tag green"># TODO 8</span><span>Susun tabel perbandingan (Param Dilatih, Val Acc, Waktu) &amp; simpan ke <code>results/p04_scratch_vs_transfer.csv</code>.</span></li>'
                '<li><span class="ho-sub-tag green">Refleksi</span><span>Tulis 1 paragraf "Alasan Memakai Transfer Learning" memakai angka asli dari tabelmu sendiri!</span></li>'
            ),
            "theory": "Sesuai Bab 3 &amp; 4 (Slide 34 &amp; 38): Bukti Empiris &amp; Kandidat Bab Metode",
            "check": "File <code>results/p04_scratch_vs_transfer.csv</code> &amp; grafik <code>.png</code> tersimpan &middot; Paragraf refleksi terisi.",
            "callout": "<strong>Output Wajib Terpenuhi:</strong> Tabel + grafik + draf paragraf ini siap kamu bawa ke Bab Metode laporan akhir!",
            "code": (
                "# TODO 8: Simpan tabel bukti CNN dari nol vs Transfer Learning\n"
                "df_hasil = pd.DataFrame(ringkasan_eksperimen)\n"
                "csv_path = RESULTS_DIR / 'p04_scratch_vs_transfer.csv'\n"
                "df_hasil.to_csv(csv_path, index=False)\n"
                "assert csv_path.exists()\n"
                "tampilkan_grafik_perbandingan(df_hasil)"
            ),
            "img": "assets/P04/ho_step6_scratch_vs_tl.png",
            "cap": f"Output nyata Langkah 6: Perbandingan Val Acc CNN dari nol ({scr['final_val_acc']}%) vs Base Beku ({fe['final_val_acc']}%) vs Fine-Tune ({ft['final_val_acc']}%).",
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
                notes=f"Alokasi waktu: {st['mins']} menit. Pandu peserta menjalankan Hands-On {st['stage']} ({st['title']}), pastikan assert lolos dan diskusikan visual nyata yang muncul di bawah sel.",
                theory_ref=st["theory"],
                output_img=st["img"],
                output_caption=st["cap"],
                checklist_html=st["check"],
                session_badge="P04 NOTEBOOK",
            )
        )

    # =========================================================================
    # S56 · 3 POIN UTAMA HARI INI (WHITE GOOGLE I/O · 2.0m)
    # =========================================================================
    slides.append(
        make_summary_3pillars_slide(
            session_id="P04",
            kicker="RANGKUMAN SESI &middot; P04 ARSITEKTUR CNN DAN TRANSFER LEARNING",
            title_html='3 Poin Utama <span class="hl-green">Hari Ini</span>',
            pillars=[
                {
                    "bar": "blue",
                    "pill_cls": "blue",
                    "badge": "BAB 1 · FONDASI CNN",
                    "title": "CNN Melihat Lokal &amp; Hemat Bobot",
                    "bullets": [
                        "<strong>Kernel 3&times;3</strong> menggeser foto menjaga posisi piksel bertetangga.",
                        f"<strong>Parameter Sharing</strong> memangkas bobot hingga <code>{e2['param_sharing_ratio']:,.0f}&times;</code> dibanding Dense.",
                        f"Namun CNN dari nol pada <code>{sp['train']}</code> foto masih mentok di <strong>{scr['final_val_acc']}%</strong>.",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#1A73E8;">Foto &rarr; Conv+ReLU &rarr; Pool &rarr; GAP &rarr; Dense(5)</span>',
                    "foot_cls": "blue",
                    "foot_html": "<strong>Kunci:</strong> CNN punya 2 bagian — Badan (ekstraktor fitur) &amp; Kepala (klasifikasi).",
                },
                {
                    "bar": "green",
                    "pill_cls": "green",
                    "badge": "BAB 2–3 · TRANSFER LEARNING",
                    "title": "Gunakan Pretrained Weights ImageNet",
                    "bullets": [
                        f"Fitur 1.280-d Pretrained CNN langsung mengelompokkan 5 karakter (<strong>1-NN {e5['feat_1nn_acc']}%</strong> tanpa training!).",
                        f"<strong>Tahap 1:</strong> Bekukan base &#128274; + latih head <code>{fe['trainable_params']:,}</code> param &rarr; Val <strong>{fe['final_val_acc']}%</strong>.",
                        f"<strong>Tahap 2:</strong> Fine-Tuning 30 layer atas (<code>LR=2e-5</code>) &rarr; Val <strong>{ft['final_val_acc']}%</strong>.",
                    ],
                    "strip_html": f'<span style="font-family:var(--font-code); font-size:9.8px; color:#137333;">Scratch {scr["final_val_acc"]}% &rarr; FE {fe["final_val_acc"]}% &rarr; FT {ft["final_val_acc"]}%</span>',
                    "foot_cls": "green",
                    "foot_html": "<strong>Kunci:</strong> Pertahankan Base yang sudah mengekstrak tepi &amp; tekstur, cukup ganti Classifier Head-nya!",
                },
                {
                    "bar": "yellow",
                    "pill_cls": "yellow",
                    "badge": "BAB 4 · DISIPLIN PRAKTIK",
                    "title": "Bebas Jebakan &amp; Siap ke P05",
                    "bullets": [
                        f"Wajib <code>preprocess_input</code> <code>[-1,+1]</code> (tanpanya Val jatuh ke <strong>{prep['255']['val_acc']}%</strong>).",
                        f"Wajib <code>base_model(x, training=False)</code> (tanpanya BatchNorm jatuh ke <strong>{bn['val_acc_training_true_bs4']}%</strong>).",
                        f"Test set (<code>{sp['locked_test_p08']}</code> foto) tetap terkunci sampai evaluasi resmi <strong>P08</strong>.",
                    ],
                    "strip_html": '<span style="font-family:var(--font-code); font-size:9.8px; color:#B06000;">preprocess [-1,+1] + training=False + CSV Metode</span>',
                    "foot_cls": "yellow",
                    "foot_html": "<strong>Output:</strong> <code>results/p04_scratch_vs_transfer.csv</code> &amp; draf paragraf Bab Metode.",
                },
            ],
            banner_left_html="<strong>Kembali kapan saja:</strong> Kamus 16 Istilah (<strong>Slide 46</strong>) &middot; 12 Referensi Materi (<strong>Slide 47–48</strong>) &middot; Hasil di <code>results/</code>.",
            banner_quote="&ldquo;Jangan melatih bobot dari nol bila sudah tersedia pretrained weights dari jutaan foto.&rdquo;",
            footer_label=footer,
            notes="Alokasi waktu: 2.0 menit. Rangkum 3 pilar utama P04 dan cek apakah peserta sudah berhasil mengekspor CSV perbandingan serta menulis draf paragraf alasan Transfer Learning.",
        )
    )

    # =========================================================================
    # S57 · CLOSING & KEY QUOTE (WHITE GOOGLE I/O · 1.0m)
    # =========================================================================
    slides.append(
        make_closing_slide(
            session_id="P04",
            status_badge="&#10003; Fase Fondasi Selesai!",
            headline_html='CNN yang efektif bukan selalu yang paling rumit &mdash; melainkan yang <span class="hl-green">memakai pretrained weights secara tepat</span> dan menjaga skala input serta BatchNorm.',
            subtext_html='Luar biasa! Fase <strong>Fondasi (P01–P04)</strong> resmi tuntas. Di <strong style="color:#1A73E8;">P05 — Metodologi Data, Splitting &amp; Desain Eksperimen</strong>, kita akan membangun split resmi bebas <em>data leakage</em> untuk proyek Frozen!',
            footer_label=footer,
            notes="Alokasi waktu: 1.0 menit. Berikan apresiasi atas selesainya Fase Fondasi (P01–P04) dan berikan gambaran singkat menuju P05 (Metodologi Data & Group Split resmi).",
        )
    )

    return slides
