"""Build Beginner-Friendly Visual-First Student & Solution Notebooks for P04: CNN & Transfer Learning.

Follows the P02 Golden Standard:
- Mandatory 3-Stage Setup (`setup_cells_standard` with SEED = 42, dynamic DATA_DIR, SMOKE_TEST).
- Stage 0.2: Ready-to-use visualization & data helpers so student cells stay short (2-14 lines).
- 6 Steps synced 1:1 with HTML Slides 41-46, 8 focused `# TODO` + 8 `<details>` Hint & Jawaban cells.
- Train/Validation split ONLY (temporary group split by sesi_foto; test set strictly locked until P08).
- Offline-safe (uses cached MobileNetV2 ImageNet weights) & exports `results/p04_scratch_vs_transfer.csv`.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.notebook_builder import build_notebook_pair, code, md, setup_cells_standard, todo_block  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P04")


def build_cells(is_solution: bool) -> list:
    cells = []

    mode_badge = "**VERSI KUNCI JAWABAN (SOLUSI)**" if is_solution else "**VERSI PESERTA (LATIHAN `# TODO`)**"
    cells.append(
        md(
            f"""# P04 — Hands-On: Arsitektur CNN dan Transfer Learning (Disney Frozen)
{mode_badge}

Selamat datang di praktikum **P04**! Di notebook ini kita hanya memakai **CNN + Transfer Learning** (MobileNetV2 sebagai *Pretrained CNN* ringan) secara langkah demi langkah (*1 sel = 1 visual nyata*):

1. **Langkah 1 (Slide 41):** Konvolusi manual (Sobel + MaxPool) & bukti *Parameter Sharing* (`Conv2D` vs `Dense`).
2. **Langkah 2 (Slide 42):** Muat Pretrained CNN ImageNet, cek `model.summary()`, & uji *Zero-Shot* pada 5 karakter Frozen.
3. **Langkah 3 (Slide 43):** Lepas *Old Head* (`include_top=False`) & intip Feature Map di 4 kedalaman.
4. **Langkah 4 (Slide 44):** Verifikasi skala wajib `preprocess_input` (`[-1, +1]`) lewat histogram piksel.
5. **Langkah 5 (Slide 45):** Rakit **Frozen Base + New Classifier Head** (`training=False`) & latih Tahap 1 (*Feature Extraction*).
6. **Langkah 6 (Slide 46):** Bandingkan **CNN from Scratch vs Transfer Learning**, simpan CSV ke `results/`, & tulis draf paragraf Bab Metode.

> **Kebijakan Metodologi:** Semua pelatihan hari ini memakai **split sementara Train/Val saja**. Data *Test* tetap dikunci rapat dan baru dievaluasi sekali di **P08**.
"""
        )
    )

    # Mandatory 3-Stage Setup
    cells.extend(
        setup_cells_standard(
            extra_imports="from PIL import Image, ImageOps      # Untuk membuka foto dan koreksi orientasi EXIF",
            use_tensorflow=True,
            extra_config="EPOCHS_FE = 2 if SMOKE_TEST else 10\nEPOCHS_SCRATCH = 2 if SMOKE_TEST else 10",
        )
    )

    # Stage 0.2: Ready-to-Use Visual & Data Helpers (P02 Standard)
    cells.append(
        md(
            """## Tahap 0.2: Alat Visualisasi & Loader Siap Pakai
Jalankan sel di bawah **sekali saja** (`Shift + Enter`). Sel ini menyiapkan fungsi bantu untuk memuat foto `data/frozen_v1/` secara dinamis, membuat split sementara *Train/Val* per sesi foto, dan menampilkan grafik rapi agar sel latihanmu tetap super ringkas!
"""
        )
    )
    cells.append(
        code(
            """
from tensorflow.keras.applications.mobilenet_v2 import (
    MobileNetV2,
    preprocess_input,
    decode_predictions,
)

def buka_foto_224(path):
    with Image.open(path) as im:
        rgb = ImageOps.exif_transpose(im).convert("RGB")
        return np.asarray(ImageOps.pad(rgb, (IMG_SIZE, IMG_SIZE), color=(215, 215, 215)), dtype=np.float32)

def muat_dataset_frozen():
    meta_file = DATA_DIR / "metadata.csv"
    if meta_file.exists():
        df = pd.read_csv(meta_file)
        imgs = np.stack([buka_foto_224(DATA_DIR / f) for f in df["file"]], axis=0)
        cls_map = {c: i for i, c in enumerate(CLASS_NAMES)}
        y = np.array([cls_map[c] for c in df["kelas"]], dtype=np.int32)
        return df, imgs, y
    # Fallback data/sample jika dijalankan tanpa frozen_v1
    rows, imgs, ys = [], [], []
    for idx, cls in enumerate(CLASS_NAMES):
        for p in sorted((DATA_DIR / cls).rglob("*.jpg"))[:10]:
            rows.append({"file": str(p.relative_to(DATA_DIR)), "kelas": cls, "kondisi": "polos", "sesi_foto": f"s_{idx}"})
            imgs.append(buka_foto_224(p))
            ys.append(idx)
    return pd.DataFrame(rows), np.stack(imgs, axis=0), np.array(ys, dtype=np.int32)

def buat_split_sementara_train_val(df, imgs, y):
    # Split grup per sesi_foto selaras P03 (Test set dikunci untuk P08!)
    sesi_unik = sorted(df["sesi_foto"].unique())
    rng = np.random.default_rng(SEED)
    if len(sesi_unik) >= 6:
        n_tot = len(df)
        tgt = {"train": 0.70 * n_tot, "val": 0.15 * n_tot, "test": 0.15 * n_tot}
        g_dist = np.array([(df["kelas"] == c).sum() / n_tot for c in CLASS_NAMES], dtype=float)
        best_map, best_err = {}, float("inf")
        for _ in range(500):
            urutan = list(sesi_unik)
            rng.shuffle(urutan)
            m = {s: "train" for s in urutan}
            m[urutan[0]], m[urutan[1]] = "val", "test"
            cv = int((df["sesi_foto"] == urutan[0]).sum())
            ct = int((df["sesi_foto"] == urutan[1]).sum())
            ip = 2
            while cv < tgt["val"] * 0.75 and ip < len(urutan) - 3:
                m[urutan[ip]] = "val"; cv += int((df["sesi_foto"] == urutan[ip]).sum()); ip += 1
            while ct < tgt["test"] * 0.75 and ip < len(urutan) - 2:
                m[urutan[ip]] = "test"; ct += int((df["sesi_foto"] == urutan[ip]).sum()); ip += 1
            sp = df["sesi_foto"].map(m)
            err = sum(
                abs((sp == k).sum() - t) / n_tot * 2.0
                + float(np.abs(np.array([(df.loc[sp == k, "kelas"] == c).sum() / max(1, (sp == k).sum()) for c in CLASS_NAMES]) - g_dist).sum())
                for k, t in tgt.items()
            )
            if err < best_err:
                best_err, best_map = err, m
        sp_col = df["sesi_foto"].map(best_map)
        tr_mask, va_mask, te_mask = sp_col == "train", sp_col == "val", sp_col == "test"
    else:
        urutan = list(sesi_unik); rng.shuffle(urutan)
        val_sesi, locked_sesi = urutan[0], (urutan[1] if len(urutan) > 2 else None)
        tr_mask = (df["sesi_foto"] != val_sesi) & (df["sesi_foto"] != locked_sesi)
        va_mask = df["sesi_foto"] == val_sesi
        te_mask = (df["sesi_foto"] == locked_sesi) if locked_sesi else pd.Series(False, index=df.index)
    print(f"Split Grup P03/P04 -> Train: {int(tr_mask.sum())} | Val: {int(va_mask.sum())} | Test Dikunci (P08): {int(te_mask.sum())}")
    return imgs[tr_mask], y[tr_mask], imgs[va_mask], y[va_mask]

def tampilkan_konvolusi_elsa(foto_224):
    gray = np.asarray(Image.fromarray(foto_224.astype(np.uint8)).convert("L").resize((64, 64)), dtype=np.float32) / 255.0
    sobel_v = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float32)
    sobel_h = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=np.float32)
    def conv(img, k):
        p = np.pad(img, 1)
        return np.maximum(0.0, sum(k[r, c] * p[r:r+64, c:c+64] for r in range(3) for c in range(3)))
    fm_v, fm_h = conv(gray, sobel_v), conv(gray, sobel_h)
    mp = fm_v.reshape(32, 2, 32, 2).max(axis=(1, 3))
    fig, ax = plt.subplots(1, 4, figsize=(11, 2.7))
    for a, im, t, cm in zip(ax, [foto_224.astype(np.uint8), fm_v, fm_h, mp],
                            ["Asli Elsa", "Sobel V (+ReLU)", "Sobel H (+ReLU)", "MaxPool 2x2 (32x32)"],
                            [None, "viridis", "magma", "viridis"]):
        a.imshow(im, cmap=cm); a.set_title(t, fontsize=10, fontweight="bold"); a.axis("off")
    plt.tight_layout(); plt.show()

def tampilkan_zeroshot_frozen(model_full, df, imgs):
    fig, axes = plt.subplots(1, len(CLASS_NAMES), figsize=(12, 2.8))
    for ax, cls in zip(axes, CLASS_NAMES):
        idx = int(df[df["kelas"] == cls].index[0])
        x_in = preprocess_input(imgs[idx : idx + 1].copy())
        preds = model_full.predict(x_in, verbose=0)
        try:
            top2 = decode_predictions(preds, top=2)[0]
            lbl = f"{top2[0][1]} ({top2[0][2]*100:.1f}%)\\n{top2[1][1]} ({top2[1][2]*100:.1f}%)"
        except Exception:
            i0 = int(np.argmax(preds[0]))
            lbl = f"class_{i0} ({preds[0][i0]*100:.1f}%)"
        ax.imshow(imgs[idx].astype(np.uint8))
        ax.set_title(f"Asli: {cls.title()}", fontweight="bold", fontsize=10)
        ax.set_xlabel(f"ImageNet:\\n{lbl}", fontsize=8.5, color="#C5221F")
        ax.set_xticks([]); ax.set_yticks([])
    plt.tight_layout(); plt.show()

def tampilkan_feature_map_4_kedalaman(base_mod, foto_224):
    layers_4 = ["Conv1_relu", "block_6_expand_relu", "block_13_expand_relu", "out_relu"]
    probe = tf.keras.Model(base_mod.input, [base_mod.get_layer(n).output for n in layers_4])
    outs = probe.predict(preprocess_input(foto_224[None, ...].copy()), verbose=0)
    fig, axes = plt.subplots(1, 5, figsize=(12.5, 2.6))
    axes[0].imshow(foto_224.astype(np.uint8)); axes[0].set_title("Input 224x224", fontweight="bold"); axes[0].axis("off")
    for ax, name, fm in zip(axes[1:], layers_4, outs):
        ch = int(np.argmax(fm[0].mean(axis=(0, 1))))
        ax.imshow(fm[0, :, :, ch], cmap="viridis")
        ax.set_title(f"{name}\\n{fm.shape[1]}x{fm.shape[2]}x{fm.shape[3]}", fontsize=8.5, fontweight="bold")
        ax.axis("off")
    plt.tight_layout(); plt.show()

def tampilkan_histogram_skala(raw_img, prep_img):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 2.8))
    a1.hist(raw_img.ravel(), bins=32, color="#EA4335", alpha=0.85)
    a1.set_title(f"Mentah [{raw_img.min():.0f}, {raw_img.max():.0f}]"); a1.set_xlabel("Nilai Piksel")
    a2.hist(prep_img.ravel(), bins=32, color="#34A853", alpha=0.85)
    a2.axvline(0.0, color="#202124", ls="--")
    a2.set_title(f"preprocess_input [{prep_img.min():.2f}, {prep_img.max():.2f}]"); a2.set_xlabel("Nilai Piksel")
    plt.tight_layout(); plt.show()

def tampilkan_kurva_training(hist, judul="Feature Extraction (Frozen Base)"):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.0))
    ep = range(1, len(hist.history["accuracy"]) + 1)
    a1.plot(ep, [v*100 for v in hist.history["accuracy"]], "-o", label="Train Acc")
    a1.plot(ep, [v*100 for v in hist.history["val_accuracy"]], "-s", label="Val Acc")
    a1.set_ylim(0, 105); a1.set_title(f"Akurasi — {judul}"); a1.set_xlabel("Epoch"); a1.set_ylabel("%"); a1.legend(); a1.grid(alpha=0.25)
    a2.plot(ep, hist.history["loss"], "-o", label="Train Loss")
    a2.plot(ep, hist.history["val_loss"], "-s", label="Val Loss")
    a2.set_title(f"Loss — {judul}"); a2.set_xlabel("Epoch"); a2.set_ylabel("Loss"); a2.legend(); a2.grid(alpha=0.25)
    plt.tight_layout(); plt.show()

def tampilkan_grafik_perbandingan(df_hasil, save_path=None):
    fig, ax = plt.subplots(figsize=(8.2, 3.2))
    bars = ax.bar(df_hasil["Pendekatan"], df_hasil["Val_Acc_Pct"], color=["#EA4335", "#34A853"], width=0.48)
    for b, v in zip(bars, df_hasil["Val_Acc_Pct"]):
        ax.text(b.get_x() + b.get_width()/2, v + 2.5, f"{v:.1f}%", ha="center", fontweight="bold")
    ax.set_ylim(0, 112); ax.set_ylabel("Validation Accuracy (%)")
    ax.set_title("Perbandingan Nyata Frozen v1 (Train/Val Sementara · Test Dikunci P08)")
    ax.grid(axis="y", alpha=0.25); plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=180, bbox_inches="tight")
    plt.show()

df_meta, X_all, y_all = muat_dataset_frozen()
idx_elsa = int(df_meta[df_meta["kelas"] == "elsa"].index[0])
foto_elsa_224 = X_all[idx_elsa]
print(f"✅ Alat siap! Total foto terbaca dinamis: {len(df_meta)} foto ({len(CLASS_NAMES)} kelas).")
"""
        )
    )

    # =========================================================================
    # LANGKAH 1 (Slide 41) — TODO 1 & TODO 2
    # =========================================================================
    cells.append(
        md(
            """---
## Langkah 1: Konvolusi Manual & Bukti *Parameter Sharing* (`Sesuai Slide 06–12 & 41`)
Di langkah ini kita menguji efek `Stride = 2` dengan `padding="same"` (`# TODO 1`), melihat hasil filter Sobel + MaxPool pada foto Elsa, lalu membuktikan seberapa hemat `Conv2D(32)` dibanding `Dense(32)` (`# TODO 2`).
"""
        )
    )
    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan 1 (`# TODO 1`): Prediksi Ukuran Output saat `Stride = 2`",
        instruction_md="Sesuai **Slide 11**: Ketika `padding='same'` dan `Stride = 2`, tinggi & lebar peta menyusut menjadi **setengahnya** (`N // S`). Hitung ukuran output untuk foto input `N = 224` dan stride `S = 2`.",
        student_code="""N, S = 224, 2
# TODO 1: Hitung ukuran tinggi/lebar output saat Stride = 2 (ganti None dengan N // S)
out_size = None

assert out_size == 112, f"Seharusnya 112, tetapi didapat {out_size}"
print(f"✅ Tepat! Input {N}x{N} dengan Stride 2 menyusut separuh menjadi {out_size}x{out_size}.")
tampilkan_konvolusi_elsa(foto_elsa_224)""",
        solution_code="""N, S = 224, 2
out_size = N // S

assert out_size == 112, f"Seharusnya 112, tetapi didapat {out_size}"
print(f"✅ Tepat! Input {N}x{N} dengan Stride 2 menyusut separuh menjadi {out_size}x{out_size}.")
tampilkan_konvolusi_elsa(foto_elsa_224)""",
        hint_code="out_size = N // S",
        hint_label="# TODO 1 (Ukuran Output Stride=2)",
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan 2 (`# TODO 2`): Bukti *Parameter Sharing* (`Conv2D` vs `Dense`)",
        instruction_md="Sesuai **Slide 06 & 09**: Pasang 1 layer `Conv2D(32, kernel_size=3, padding='same', activation='relu')` pada `inp` lalu bandingkan jumlah parameternya dengan `Dense(32)`.",
        student_code="""inp = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
m_dense = tf.keras.Model(inp, tf.keras.layers.Dense(32, activation="relu")(tf.keras.layers.Flatten()(inp)))

# TODO 2: Buat 1 layer Conv2D(32, kernel_size=3, padding="same", activation="relu") pada inp
conv_out = None
m_conv = tf.keras.Model(inp, conv_out)

assert m_conv.count_params() == 896, f"Seharusnya 896 param, didapat {m_conv.count_params()}"
print(f"Dense(32)  : {m_dense.count_params():,} parameter")
print(f"Conv2D(32) : {m_conv.count_params():,} parameter ({m_dense.count_params()/m_conv.count_params():,.0f}x lebih hemat!)")""",
        solution_code="""inp = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
m_dense = tf.keras.Model(inp, tf.keras.layers.Dense(32, activation="relu")(tf.keras.layers.Flatten()(inp)))

conv_out = tf.keras.layers.Conv2D(32, kernel_size=3, padding="same", activation="relu")(inp)
m_conv = tf.keras.Model(inp, conv_out)

assert m_conv.count_params() == 896, f"Seharusnya 896 param, didapat {m_conv.count_params()}"
print(f"Dense(32)  : {m_dense.count_params():,} parameter")
print(f"Conv2D(32) : {m_conv.count_params():,} parameter ({m_dense.count_params()/m_conv.count_params():,.0f}x lebih hemat!)")""",
        hint_code='conv_out = tf.keras.layers.Conv2D(32, kernel_size=3, padding="same", activation="relu")(inp)',
        hint_label="# TODO 2 (Conv2D 32 Filter)",
    )
    cells.append(
        md("> 💡 **Apa yang perlu diperhatikan di Langkah 1?** Perhatikan garis tepi gaun Elsa muncul jelas hanya dengan filter `3×3`, dan `Conv2D(32)` jauh lebih hemat ribuan kali dibanding `Dense(32)`!")
    )

    # =========================================================================
    # LANGKAH 2 (Slide 42) — TODO 3
    # =========================================================================
    cells.append(
        md(
            """---
## Langkah 2: Muat Pretrained CNN ImageNet & Uji *Zero-Shot* (`Sesuai Slide 17, 19 & 42`)
Sekarang kita memuat **Pretrained CNN** (`MobileNetV2`) berbobot ImageNet secara utuh (`include_top=True`), mengecek jumlah layer & parameternya, lalu melihat tebakan langsungnya pada 5 foto Frozen.
"""
        )
    )
    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan 3 (`# TODO 3`): Muat MobileNetV2 ImageNet Utuh (1.000 Kelas)",
        instruction_md="Sesuai **Slide 17 & 19**: Panggil `MobileNetV2(weights='imagenet', include_top=True)` untuk menguji *Zero-Shot*.",
        student_code="""# TODO 3: Muat MobileNetV2 dengan pretrained weights ImageNet dan classifier 1.000 kelas utuh
model_imagenet = None

assert model_imagenet is not None and model_imagenet.output_shape[-1] == 1000, "Output harus 1000 kelas ImageNet!"
print(f"✅ Berhasil! Total layer: {len(model_imagenet.layers)} | Total param: {model_imagenet.count_params():,}")
tampilkan_zeroshot_frozen(model_imagenet, df_meta, X_all)""",
        solution_code="""model_imagenet = MobileNetV2(weights="imagenet", include_top=True)

assert model_imagenet is not None and model_imagenet.output_shape[-1] == 1000, "Output harus 1000 kelas ImageNet!"
print(f"✅ Berhasil! Total layer: {len(model_imagenet.layers)} | Total param: {model_imagenet.count_params():,}")
tampilkan_zeroshot_frozen(model_imagenet, df_meta, X_all)""",
        hint_code='model_imagenet = MobileNetV2(weights="imagenet", include_top=True)',
        hint_label="# TODO 3 (Muat MobileNetV2 Full)",
    )
    cells.append(
        md("> 💡 **Apa yang perlu diperhatikan di Langkah 2?** Semua label ImageNet meleset (mis. `hammer`, `Band_Aid`, `revolver`) bukan karena modelnya rusak, melainkan karena tidak ada kelas karakter Frozen di dalam 1.000 kelas ImageNet!")
    )

    # =========================================================================
    # LANGKAH 3 (Slide 43) — TODO 4
    # =========================================================================
    cells.append(
        md(
            """---
## Langkah 3: Remove Old Head & Intip Feature Map di 4 Kedalaman (`Sesuai Slide 18 & 43`)
Kita melepas classifier 1.000 kelas ImageNet dengan `include_top=False`, lalu mengamati langsung 4 kedalaman **Slide 18** di kode MobileNetV2: **Early Layer (`Conv1_relu`) → Middle Layer (`block_6_expand_relu`) → Deep Layer (`block_13_expand_relu`) → Final Layer (`out_relu`)**, bahan Grad-CAM di P08.
"""
        )
    )
    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan 4 (`# TODO 4`): Muat Base Pretrained CNN (`include_top=False`)",
        instruction_md="Sesuai **Slide 22 & 43**: Muat `MobileNetV2` dengan `input_shape=(IMG_SIZE, IMG_SIZE, 3)`, `include_top=False`, dan `weights='imagenet'`.",
        student_code="""# TODO 4: Muat Base MobileNetV2 tanpa classifier 1.000 kelas
base_model = None

assert base_model is not None and base_model.output_shape == (None, 7, 7, 1280), f"Shape harus (None, 7, 7, 1280), didapat {getattr(base_model, 'output_shape', None)}"
print(f"✅ Base CNN siap! Layer: {len(base_model.layers)} | Param base: {base_model.count_params():,} | Output: {base_model.output_shape}")
tampilkan_feature_map_4_kedalaman(base_model, foto_elsa_224)""",
        solution_code="""base_model = MobileNetV2(input_shape=(IMG_SIZE, IMG_SIZE, 3), include_top=False, weights="imagenet")

assert base_model is not None and base_model.output_shape == (None, 7, 7, 1280), f"Shape harus (None, 7, 7, 1280), didapat {getattr(base_model, 'output_shape', None)}"
print(f"✅ Base CNN siap! Layer: {len(base_model.layers)} | Param base: {base_model.count_params():,} | Output: {base_model.output_shape}")
tampilkan_feature_map_4_kedalaman(base_model, foto_elsa_224)""",
        hint_code='base_model = MobileNetV2(input_shape=(IMG_SIZE, IMG_SIZE, 3), include_top=False, weights="imagenet")',
        hint_label="# TODO 4 (include_top=False)",
    )
    cells.append(
        md("> 💡 **Apa yang perlu diperhatikan di Langkah 3?** Di `Conv1_relu (112×112)` bentuk Elsa masih tajam seperti sketsa tepi; makin ke kanan hingga `out_relu (7×7×1280)` peta makin ringkas & abstrak!")
    )

    # =========================================================================
    # LANGKAH 4 (Slide 44) — TODO 5
    # =========================================================================
    cells.append(
        md(
            """---
## Langkah 4: Verifikasi Skala Wajib `preprocess_input` (`Sesuai Slide 28 & 44`)
Ingat **Jebakan #1**: MobileNetV2 mengharapkan angka piksel di rentang **`[-1.0, +1.0]`** (bukan `[0, 255]` maupun `[0, 1]`). Mari buktikan lewat histogram piksel nyata foto Elsa!
"""
        )
    )
    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan 5 (`# TODO 5`): Terapkan `preprocess_input` & Cek Rentang `[-1, +1]`",
        instruction_md="Sesuai **Slide 28**: Panggil `preprocess_input(foto_elsa_224.copy())` lalu pastikan nilai minimumnya negatif (`>= -1.01`) dan maksimumnya `<= 1.01` (*toleransi `0.01` untuk pembulatan `float32`*). ",
        student_code="""# TODO 5: Ubah skala piksel foto Elsa dari [0, 255] menjadi [-1, +1]
x_prep = None

assert x_prep is not None and -1.01 <= float(x_prep.min()) < 0.0 and float(x_prep.max()) <= 1.01, "Rentang wajib di [-1, +1] dan memiliki nilai negatif!"
print(f"✅ Rentang terverifikasi: min={x_prep.min():.2f}, mean={x_prep.mean():.2f}, max={x_prep.max():.2f}")
tampilkan_histogram_skala(foto_elsa_224, x_prep)""",
        solution_code="""x_prep = preprocess_input(foto_elsa_224.copy())

assert x_prep is not None and -1.01 <= float(x_prep.min()) < 0.0 and float(x_prep.max()) <= 1.01, "Rentang wajib di [-1, +1] dan memiliki nilai negatif!"
print(f"✅ Rentang terverifikasi: min={x_prep.min():.2f}, mean={x_prep.mean():.2f}, max={x_prep.max():.2f}")
tampilkan_histogram_skala(foto_elsa_224, x_prep)""",
        hint_code="x_prep = preprocess_input(foto_elsa_224.copy())",
        hint_label="# TODO 5 (preprocess_input)",
    )
    cells.append(
        md("> 💡 **Apa yang perlu diperhatikan di Langkah 4?** Histogram hijau sekarang terpusat di sekitar `0.0` (dari `-1` sampai `+1`), sama persis dengan saat MobileNetV2 dilatih di ImageNet.")
    )

    # =========================================================================
    # LANGKAH 5 (Slide 45) — TODO 6 & TODO 7
    # =========================================================================
    cells.append(
        md(
            """---
## Langkah 5: Rakit Frozen Base + New Classifier Head & Latih Tahap 1 (`Sesuai Slide 22–24, 29 & 45`)
Kita siapkan **split sementara Train/Val** (Test set tetap terkunci untuk P08), *freeze* `base_model` dengan `training=False` (`# TODO 6`), pasang *New Classifier Head* (`# TODO 7`), lalu latih modelnya!
"""
        )
    )
    cells.append(
        code(
            """# Siapkan split sementara (group per sesi_foto — split resmi dibangun di P05)
X_tr, y_tr, X_va, y_va = buat_split_sementara_train_val(df_meta, X_all, y_all)"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan 6 (`# TODO 6`): Freeze Base Model & Pasang `training=False`",
        instruction_md="Sesuai **Slide 22 & 29**: Set `base_model.trainable = False` lalu panggil `base_model(x, training=False)` agar *BatchNorm running statistics* ImageNet di dalam *Base Model* tetap aman.",
        student_code="""inputs = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
x = preprocess_input(inputs)

# TODO 6: Freeze base_model dan panggil dengan training=False
base_model.trainable = None
feat_map = None

assert base_model.trainable is False, "base_model.trainable wajib False di Tahap 1!"
assert feat_map is not None and feat_map.shape[1:] == (7, 7, 1280), "Output base_model harus (7, 7, 1280)"
print("✅ Base Model berhasil di-freeze & dipanggil dengan training=False!")""",
        solution_code="""inputs = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
x = preprocess_input(inputs)

base_model.trainable = False
feat_map = base_model(x, training=False)

assert base_model.trainable is False, "base_model.trainable wajib False di Tahap 1!"
assert feat_map is not None and feat_map.shape[1:] == (7, 7, 1280), "Output base_model harus (7, 7, 1280)"
print("✅ Base Model berhasil di-freeze & dipanggil dengan training=False!")""",
        hint_code="base_model.trainable = False\nfeat_map = base_model(x, training=False)",
        hint_label="# TODO 6 (Frozen Base & training=False)",
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan 7 (`# TODO 7`): Attach New Classifier Head (`GAP → Dropout → Dense 5`)",
        instruction_md="Sesuai **Slide 22–23**: Sambungkan `GlobalAveragePooling2D()` → `Dropout(0.25)` → `Dense(len(CLASS_NAMES), activation='softmax')`, lalu pastikan parameter yang dilatih tepat `6.405`!",
        student_code="""# TODO 7: Pasang GAP -> Dropout(0.25) -> Dense(len(CLASS_NAMES), activation="softmax")
x_head = tf.keras.layers.GlobalAveragePooling2D()(feat_map)
x_head = tf.keras.layers.Dropout(0.25)(x_head)
outputs = None

model_tl = tf.keras.Model(inputs, outputs, name="pretrained_cnn_frozen")
trainable_cnt = sum(int(np.prod(w.shape)) for w in model_tl.trainable_weights)
assert trainable_cnt == 6405, f"Trainable param harus 6.405, didapat {trainable_cnt}"
print(f"✅ New Classifier Head terpasang! Trainable params: {trainable_cnt:,} (dari total {model_tl.count_params():,})")""",
        solution_code="""x_head = tf.keras.layers.GlobalAveragePooling2D()(feat_map)
x_head = tf.keras.layers.Dropout(0.25)(x_head)
outputs = tf.keras.layers.Dense(len(CLASS_NAMES), activation="softmax")(x_head)

model_tl = tf.keras.Model(inputs, outputs, name="pretrained_cnn_frozen")
trainable_cnt = sum(int(np.prod(w.shape)) for w in model_tl.trainable_weights)
assert trainable_cnt == 6405, f"Trainable param harus 6.405, didapat {trainable_cnt}"
print(f"✅ New Classifier Head terpasang! Trainable params: {trainable_cnt:,} (dari total {model_tl.count_params():,})")""",
        hint_code='outputs = tf.keras.layers.Dense(len(CLASS_NAMES), activation="softmax")(x_head)',
        hint_label="# TODO 7 (Head Dense 5 Softmax)",
    )

    cells.append(
        md("### Jalankan Training Tahap 1 (*Feature Extraction*)\nSel di bawah melatih Classifier Head `6.405` parameters lalu langsung menampilkan kurva Akurasi & Loss Train/Val.")
    )
    cells.append(
        code(
            """import time
model_tl.compile(optimizer=tf.keras.optimizers.Adam(1e-3), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
t0 = time.perf_counter()
hist_fe = model_tl.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=EPOCHS_FE, batch_size=16, verbose=1)
fe_time = round(time.perf_counter() - t0, 1)
fe_val_acc = round(float(hist_fe.history["val_accuracy"][-1]) * 100.0, 1)
print(f"🎯 Selesai Tahap 1! Val Acc: {fe_val_acc}% dalam {fe_time} detik.")
tampilkan_kurva_training(hist_fe, "Tahap 1: Pretrained CNN (Frozen Base)")"""
        )
    )
    cells.append(
        md("> 💡 **Apa yang perlu diperhatikan di Langkah 5?** Hanya dengan melatih `6.405` parameters (`0,28%` weights), akurasi validasi langsung melompat tinggi dalam hitungan detik!")
    )

    # =========================================================================
    # LANGKAH 6 (Slide 46) — TODO 8
    # =========================================================================
    cells.append(
        md(
            """---
## Langkah 6: Bandingkan CNN from Scratch vs Transfer Learning & Ekspor Bab Metode (`Sesuai Slide 25, 30 & 46`)
Kita latih **CNN Klasik (From Scratch, 101.829 params)** pada split train/val yang sama, lalu menyusun tabel perbandingan resmi dan menyimpannya ke `results/p04_scratch_vs_transfer.csv` (`# TODO 8`).
"""
        )
    )
    cells.append(
        code(
            """# Pembanding: CNN Klasik (From Scratch, 101.829 param acak)
inp_s = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
xs = tf.keras.layers.Rescaling(1.0 / 255.0)(inp_s)
for f_cnt in (32, 64, 128):
    xs = tf.keras.layers.Conv2D(f_cnt, 3, padding="same", activation="relu")(xs)
    xs = tf.keras.layers.MaxPooling2D(2)(xs)
xs = tf.keras.layers.GlobalAveragePooling2D()(xs)
xs = tf.keras.layers.Dense(64, activation="relu")(xs)
model_scratch = tf.keras.Model(inp_s, tf.keras.layers.Dense(len(CLASS_NAMES), activation="softmax")(xs))
model_scratch.compile(optimizer=tf.keras.optimizers.Adam(1e-3), loss="sparse_categorical_crossentropy", metrics=["accuracy"])

t0 = time.perf_counter()
hist_scr = model_scratch.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=EPOCHS_SCRATCH, batch_size=16, verbose=0)
scr_time = round(time.perf_counter() - t0, 1)
scr_val_acc = round(float(hist_scr.history["val_accuracy"][-1]) * 100.0, 1)
print(f"CNN Klasik (From Scratch) -> Param: {model_scratch.count_params():,} | Val Acc: {scr_val_acc}% | Waktu: {scr_time} dtk")"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan 8 (`# TODO 8`): Susun Tabel Bukti & Simpan ke `results/`",
        instruction_md="Sesuai **Slide 30 & 46**: Buat `DataFrame` dari `ringkasan` lalu simpan ke `RESULTS_DIR / 'p04_scratch_vs_transfer.csv'` untuk bahan Bab Metode laporanmu.",
        student_code="""ringkasan = [
    {"Pendekatan": "CNN Klasik (From Scratch)", "Param_Dilatih": model_scratch.count_params(), "Val_Acc_Pct": scr_val_acc, "Waktu_Detik": scr_time},
    {"Pendekatan": "Pretrained CNN (Frozen Base)", "Param_Dilatih": trainable_cnt, "Val_Acc_Pct": fe_val_acc, "Waktu_Detik": fe_time},
]
csv_path = RESULTS_DIR / "p04_scratch_vs_transfer.csv"

# TODO 8: Buat df_hasil dari ringkasan lalu simpan ke csv_path (index=False)
df_hasil = None

assert df_hasil is not None and csv_path.exists(), "File CSV belum tersimpan di results/!"
display(df_hasil) if "display" in globals() else print(df_hasil.to_string(index=False))
tampilkan_grafik_perbandingan(df_hasil, save_path=RESULTS_DIR / "p04_scratch_vs_transfer.png")""",
        solution_code="""ringkasan = [
    {"Pendekatan": "CNN Klasik (From Scratch)", "Param_Dilatih": model_scratch.count_params(), "Val_Acc_Pct": scr_val_acc, "Waktu_Detik": scr_time},
    {"Pendekatan": "Pretrained CNN (Frozen Base)", "Param_Dilatih": trainable_cnt, "Val_Acc_Pct": fe_val_acc, "Waktu_Detik": fe_time},
]
csv_path = RESULTS_DIR / "p04_scratch_vs_transfer.csv"

df_hasil = pd.DataFrame(ringkasan)
df_hasil.to_csv(csv_path, index=False)

assert df_hasil is not None and csv_path.exists(), "File CSV belum tersimpan di results/!"
display(df_hasil) if "display" in globals() else print(df_hasil.to_string(index=False))
tampilkan_grafik_perbandingan(df_hasil, save_path=RESULTS_DIR / "p04_scratch_vs_transfer.png")""",
        hint_code="df_hasil = pd.DataFrame(ringkasan)\ndf_hasil.to_csv(csv_path, index=False)",
        hint_label="# TODO 8 (Simpan CSV Perbandingan)",
    )

    cells.append(
        md(
            """### Refleksi & Draf Paragraf Kandidat Bab Metode (`Sesuai Slide 30 & 46`)
Lengkapi paragraf berikut memakai **angka asli dari tabelmu di atas** (klik dua kali sel ini untuk mengedit):

> *"Karena dataset proyek Disney Frozen saat ini berisi `[isi jumlah foto]` foto (tergolong kecil), melatih CNN Klasik from scratch (`101.829` parameters) hanya menghasilkan akurasi validasi `[isi scr_val_acc]%`. Oleh karena itu, proyek ini memilih strategi **Transfer Learning** menggunakan Pretrained CNN (MobileNetV2 pretrained ImageNet) dengan melakukan freeze pada Base Model / Feature Extractor (`training=False`), menyesuaikan skala input `preprocess_input [-1, +1]`, dan melatih New Classifier Head (`6.405` parameters) yang berhasil meningkatkan akurasi validasi menjadi `[isi fe_val_acc]%`. Split resmi anti-leakage akan dibangun di P05 dan evaluasi test set dilakukan sekali saja di P08."*

---
### Penutup (`Sesuai Slide 47–48`)
Selamat! Kamu telah menuntaskan seluruh **Fase Fondasi (P01–P04)**. Sampai jumpa di **P05 — Metodologi Data: Collection, Splitting & Desain Eksperimen**!
"""
        )
    )

    return cells


def main() -> None:
    res = build_notebook_pair(SESSION, build_cells)
    print(f"Notebooks P04 terbangun: {res}")


if __name__ == "__main__":
    main()
