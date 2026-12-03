"""Generator notebook peserta & kunci jawaban untuk Hands-On P04:
Arsitektur CNN & Transfer Learning (Visual-First, 6 Langkah -> 7 # TODO).

Selaras Slide 03–44 P04:
- Setup 3 tahap + Alat Bantu Siap Pakai (Letterbox + Stratified Group Split).
- Langkah 1: Zero-Shot ImageNet pada Elsa -> motivasi Transfer Learning (# TODO 1)
- Langkah 2: Benchmark 3 Model (MobileNetV2 vs ResNet50 vs EfficientNetB0) (# TODO 2)
- Langkah 3: Verifikasi skala `preprocess_input` `[-1, +1]` (# TODO 3)
- Langkah 4: Bangun Base Beku + GAP + Dropout + Dense(5) (# TODO 4A, 4B)
- Langkah 5: Latih Tahap 1 Feature Extraction vs From Scratch (# TODO 5)
- Langkah 6: Fine-Tuning 25 layer atas (`BatchNorm` beku, `LR=2e-5`) & ekspor CSV (# TODO 6)
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.notebook_builder import (  # noqa: E402
    build_notebook_pair,
    code,
    md,
    setup_cells_standard,
    todo_block,
)
from core.registry import get_session  # noqa: E402

SESSION = get_session("P04")

VIZ_HELPER_CODE = '''
# ==============================================================================
# ALAT BANTU PIPELINE DATA & TRANSFER LEARNING SIAP PAKAI (Shift+Enter sekali)
# ==============================================================================
from PIL import Image, ImageOps

def _buka_pad_224(path_foto):
    """Buka foto, perbaiki EXIF HP, lalu Letterbox Pad ke (224, 224) RGB."""
    with Image.open(path_foto) as im:
        rgb = ImageOps.exif_transpose(im).convert("RGB")
        return ImageOps.pad(rgb, (IMG_SIZE, IMG_SIZE), color=(215, 215, 215))

def _muat_split_frozen(data_dir=DATA_DIR, smoke=SMOKE_TEST):
    """Muat dataset Frozen + bagi per sesi_foto secara seimbang bebas leakage."""
    df = pd.read_csv(data_dir / "metadata.csv").sort_values("file").reset_index(drop=True)
    if smoke:
        df = df.groupby(["sesi_foto", "kelas"], group_keys=False).head(2).reset_index(drop=True)

    sesi_list = sorted(df["sesi_foto"].unique()) if "sesi_foto" in df.columns else ["S01"]
    rng = np.random.default_rng(SEED)
    if len(sesi_list) >= 3:
        rng.shuffle(sesi_list)
        m = {s: "train" for s in sesi_list}
        m[sesi_list[0]] = "val"
        m[sesi_list[1]] = "test"
        df["split"] = df["sesi_foto"].map(m)
    else:
        sp = np.array(["train"] * len(df), dtype=object)
        if len(df) >= 6:
            sp[-2] = "val"; sp[-1] = "test"
        df["split"] = sp

    cls_to_idx = {c: i for i, c in enumerate(CLASS_NAMES)}
    imgs = np.stack([np.asarray(_buka_pad_224(data_dir / f), dtype=np.float32) for f in df["file"]], axis=0)
    ys = np.array([cls_to_idx[c] for c in df["kelas"]], dtype=np.int32)

    tr = (df["split"] == "train").to_numpy()
    va = (df["split"] == "val").to_numpy()
    return df, (imgs[tr], ys[tr]), (imgs[va], ys[va])

def _muat_mobilenet_aman(include_top=False):
    """Muat bobot ImageNet (otomatis fallback ke weights=None jika offline penuh)."""
    try:
        return tf.keras.applications.MobileNetV2(
            input_shape=(IMG_SIZE, IMG_SIZE, 3), include_top=include_top, weights="imagenet"
        )
    except Exception:
        return tf.keras.applications.MobileNetV2(
            input_shape=(IMG_SIZE, IMG_SIZE, 3), include_top=include_top, weights=None
        )

print("Alat bantu P04 siap digunakan!")
'''.strip()


def build_cells(is_solution: bool) -> list:
    cells: list = []

    cells.append(
        md(
            """
# Praktikum P04: Arsitektur CNN & Transfer Learning (MobileNetV2)

Selamat datang di sesi praktik **P04 — Arsitektur CNN & Transfer Learning**!  
Di notebook ini kamu akan membuktikan langsung mengapa **MobileNetV2** dipilih sebagai tulang punggung proyek Frozen:

1. **Langkah 1:** Uji Zero-Shot `MobileNetV2(weights="imagenet")` pada foto Elsa (melihat label ImageNet meleset).
2. **Langkah 2:** Bandingkan ukuran & jumlah parameter **MobileNetV2 vs ResNet50 vs EfficientNetB0**.
3. **Langkah 3:** Verifikasi skala **`preprocess_input` (`[-1.0, +1.0]`)**.
4. **Langkah 4:** Bangun **Base Beku + GAP + Dropout + Dense(5)** serta panggil `base_model(x, training=False)`.
5. **Langkah 5:** Latih Tahap 1 (**Feature Extraction**) dan bandingkan terhadap CNN *From Scratch*.
6. **Langkah 6:** Uji Tahap 2 (**Fine-Tuning 25 layer atas**, `BatchNorm` beku, `LR=2e-5`) & ekspor tabel Bab Metode!
"""
        )
    )

    cells.extend(
        setup_cells_standard(
            extra_imports="",
            use_tensorflow=True,
            extra_config="EPOCHS_FE = 2 if os.environ.get('SMOKE_TEST','0')=='1' else 8\nEPOCHS_FT = 1 if os.environ.get('SMOKE_TEST','0')=='1' else 4",
        )
    )

    cells.append(
        md(
            """
## Alat Bantu Siap Pakai
Jalankan sel ini sekali (`Shift+Enter`) untuk menyiapkan loader `data/frozen_v1/` dengan Letterbox `224×224` dan pembagian grup per sesi bebas bocor.
"""
        )
    )
    cells.append(code(VIZ_HELPER_CODE))

    cells.append(
        code(
            """
# Muat data Train & Validation Frozen sekali untuk seluruh eksperimen
df_meta, (X_tr, y_tr), (X_va, y_va) = _muat_split_frozen()
print(f"Siap! Train: {X_tr.shape} | Val: {X_va.shape}")
"""
        )
    )

    # =========================================================================
    # LANGKAH 1: ZERO-SHOT IMAGENET (Slide 03 & 27)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 1/6: Uji `MobileNetV2` ImageNet pada Foto Elsa (Sesuai Slide 03 & 27)
Mari lihat tebakan model pretrained 1.000 kelas ImageNet sebelum dilatih ulang ke 5 tokoh Frozen kita.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 1: Jalankan `preprocess_input` & Prediksi ImageNet pada Elsa",
        instruction_md="Ambil 1 foto Elsa, skalakan memakai `tf.keras.applications.mobilenet_v2.preprocess_input()`, lalu lihat Top-3 tebakan ImageNet-nya.",
        student_code="""
# TODO 1: Siapkan 1 foto Elsa dan prediksi memakai MobileNetV2 ImageNet penuh
mobilenet_full = _muat_mobilenet_aman(include_top=True)
elsa_path = DATA_DIR / df_meta[df_meta["kelas"] == "elsa"]["file"].iloc[0]
arr_elsa = np.asarray(_buka_pad_224(elsa_path), dtype=np.float32)

inp_elsa = ...  # TODO: panggil tf.keras.applications.mobilenet_v2.preprocess_input(arr_elsa[None, ...].copy())
preds_zs = mobilenet_full.predict(inp_elsa, verbose=0)
top3_idx = np.argsort(preds_zs[0])[::-1][:3]
print("Indeks Top-3 ImageNet:", top3_idx, "| Prob (%):", np.round(preds_zs[0][top3_idx] * 100, 1))
assert inp_elsa.shape == (1, IMG_SIZE, IMG_SIZE, 3)
""",
        solution_code="""
# Siapkan 1 foto Elsa dan prediksi memakai MobileNetV2 ImageNet penuh
mobilenet_full = _muat_mobilenet_aman(include_top=True)
elsa_path = DATA_DIR / df_meta[df_meta["kelas"] == "elsa"]["file"].iloc[0]
arr_elsa = np.asarray(_buka_pad_224(elsa_path), dtype=np.float32)

inp_elsa = tf.keras.applications.mobilenet_v2.preprocess_input(arr_elsa[None, ...].copy())
preds_zs = mobilenet_full.predict(inp_elsa, verbose=0)
top3_idx = np.argsort(preds_zs[0])[::-1][:3]
print("Indeks Top-3 ImageNet:", top3_idx, "| Prob (%):", np.round(preds_zs[0][top3_idx] * 100, 1))
assert inp_elsa.shape == (1, IMG_SIZE, IMG_SIZE, 3)
""",
        hint_code="""
inp_elsa = tf.keras.applications.mobilenet_v2.preprocess_input(arr_elsa[None, ...].copy())
""",
        hint_label="Latihan #TODO 1 (ImageNet Zero-Shot)",
    )

    # =========================================================================
    # LANGKAH 2: BANDINGKAN 3 ARSITEKTUR KERAS (Slide 08–09 & 28)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 2/6: Bandingkan `MobileNetV2` vs `ResNet50` vs `EfficientNetB0` (Sesuai Slide 08–09 & 28)
Mari hitung jumlah parameter dan perkiraan ukuran file (MB) ketiga kandidat arsitektur di Keras.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 2: Hitung Ukuran (MB) & Parameter 3 Arsitektur",
        instruction_md="Lengkapi rumus menghitung perkiraan ukuran bobot dalam MB (`total_params * 4 / (1024 * 1024)`) untuk membandingkan 3 model Keras.",
        student_code="""
# TODO 2: Bandingkan MobileNetV2, ResNet50, & EfficientNetB0
kandidat = [
    ("MobileNetV2", tf.keras.applications.MobileNetV2),
    ("ResNet50", tf.keras.applications.ResNet50),
    ("EfficientNetB0", tf.keras.applications.EfficientNetB0),
]
ringkasan_3model = []
for nama, ctor in kandidat:
    m_base = ctor(input_shape=(IMG_SIZE, IMG_SIZE, 3), include_top=False, weights=None)
    tot_p = m_base.count_params()
    mb = ...  # TODO: round(tot_p * 4 / (1024 * 1024), 2)
    ringkasan_3model.append({"Model": nama, "Layer": len(m_base.layers), "Parameter": tot_p, "Ukuran_MB": mb})
    tf.keras.backend.clear_session()

df_cmp = pd.DataFrame(ringkasan_3model)
print(df_cmp)
assert df_cmp.loc[df_cmp["Model"] == "MobileNetV2", "Ukuran_MB"].iloc[0] < df_cmp.loc[df_cmp["Model"] == "ResNet50", "Ukuran_MB"].iloc[0]
""",
        solution_code="""
# Bandingkan MobileNetV2, ResNet50, & EfficientNetB0
kandidat = [
    ("MobileNetV2", tf.keras.applications.MobileNetV2),
    ("ResNet50", tf.keras.applications.ResNet50),
    ("EfficientNetB0", tf.keras.applications.EfficientNetB0),
]
ringkasan_3model = []
for nama, ctor in kandidat:
    m_base = ctor(input_shape=(IMG_SIZE, IMG_SIZE, 3), include_top=False, weights=None)
    tot_p = m_base.count_params()
    mb = round(tot_p * 4 / (1024 * 1024), 2)
    ringkasan_3model.append({"Model": nama, "Layer": len(m_base.layers), "Parameter": tot_p, "Ukuran_MB": mb})
    tf.keras.backend.clear_session()

df_cmp = pd.DataFrame(ringkasan_3model)
print(df_cmp)
assert df_cmp.loc[df_cmp["Model"] == "MobileNetV2", "Ukuran_MB"].iloc[0] < df_cmp.loc[df_cmp["Model"] == "ResNet50", "Ukuran_MB"].iloc[0]
""",
        hint_code="""
    mb = round(tot_p * 4 / (1024 * 1024), 2)
""",
        hint_label="Latihan #TODO 2 (Perbandingan Ukuran Model)",
    )

    cells.append(
        code(
            """
# Plot ukuran (MB) ketiga model
fig, ax = plt.subplots(figsize=(5.8, 2.7))
bars = ax.bar(df_cmp["Model"], df_cmp["Ukuran_MB"], color=["#34A853", "#EA4335", "#8E24AA"])
for b, v in zip(bars, df_cmp["Ukuran_MB"]):
    ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v} MB", ha="center", fontweight="bold")
ax.set_ylim(0, df_cmp["Ukuran_MB"].max() + 16)
ax.set_title("Langkah 2: MobileNetV2 Paling Ramping (~10x lebih ringan dari ResNet50!)")
plt.tight_layout()
plt.show()
"""
        )
    )

    # =========================================================================
    # LANGKAH 3: VERIFIKASI SKALA preprocess_input (Slide 18–19 & 29)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 3/6: Verifikasi Skala `preprocess_input` (`[-1.0, +1.0]` — Sesuai Slide 18–19 & 29)
Pastikan angka piksel `[0..255]` benar-benar terpetakan ke rentang `[-1.0, +1.0]` milik MobileNetV2.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 3: Cek Rentang Skala `preprocess_input`",
        instruction_md="Skalakan batch `X_va` ke `X_va_scaled` dengan `mobilenet_v2.preprocess_input()` dan pastikan nilai minimum `>= -1.01` & maksimum `<= 1.01`.",
        student_code="""
# TODO 3: Uji fungsi preprocess_input MobileNetV2
X_va_scaled = ...  # TODO: tf.keras.applications.mobilenet_v2.preprocess_input(X_va.copy())
print("Rentang sebelum:", round(float(X_va.min()), 1), "s.d.", round(float(X_va.max()), 1))
print("Rentang sesudah:", round(float(X_va_scaled.min()), 2), "s.d.", round(float(X_va_scaled.max()), 2))
assert X_va_scaled.min() >= -1.01 and X_va_scaled.max() <= 1.01
""",
        solution_code="""
# Uji fungsi preprocess_input MobileNetV2
X_va_scaled = tf.keras.applications.mobilenet_v2.preprocess_input(X_va.copy())
print("Rentang sebelum:", round(float(X_va.min()), 1), "s.d.", round(float(X_va.max()), 1))
print("Rentang sesudah:", round(float(X_va_scaled.min()), 2), "s.d.", round(float(X_va_scaled.max()), 2))
assert X_va_scaled.min() >= -1.01 and X_va_scaled.max() <= 1.01
""",
        hint_code="""
X_va_scaled = tf.keras.applications.mobilenet_v2.preprocess_input(X_va.copy())
""",
        hint_label="Latihan #TODO 3 (Skala MobileNetV2)",
    )

    # =========================================================================
    # LANGKAH 4: BANGUN BASE BEKU + HEAD BARU (Slide 12, 20 & 30)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 4/6: Bangun Base Beku + Head Baru (`GAP + Dropout + Dense 5` — Sesuai Slide 12, 20 & 30)
Kita bekukan backbone MobileNetV2 (`base_model.trainable = False`) dan memanggilnya dengan `training=False` lalu menempelkan Kepala 5 karakter Frozen.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 4A: Bekukan Backbone MobileNetV2",
        instruction_md="Muat `base_model` tanpa kepala (`include_top=False`) lalu bekukan seluruh bobotnya agar tidak ikut berubah di Tahap 1.",
        student_code="""
# TODO 4A: Muat base MobileNetV2 ImageNet lalu bekukan bobotnya
base_model = _muat_mobilenet_aman(include_top=False)
# TODO: atur base_model.trainable = False

print("Status base_model.trainable:", base_model.trainable)
assert base_model.trainable is False
""",
        solution_code="""
# Muat base MobileNetV2 ImageNet lalu bekukan bobotnya
base_model = _muat_mobilenet_aman(include_top=False)
base_model.trainable = False

print("Status base_model.trainable:", base_model.trainable)
assert base_model.trainable is False
""",
        hint_code="""
base_model.trainable = False
""",
        hint_label="Latihan #TODO 4A (Base Beku)",
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 4B: Rakit Head Baru dengan `base_model(x, training=False)`",
        instruction_md="Sambungkan `preprocess_input` → `base_model(..., training=False)` → `GlobalAveragePooling2D()` → `Dropout(0.25)` → `Dense(5, softmax)`.",
        student_code="""
# TODO 4B: Rakit model Transfer Learning Tahap 1
inputs = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
x = tf.keras.applications.mobilenet_v2.preprocess_input(inputs)
x = ...  # TODO: base_model(x, training=False)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
x = tf.keras.layers.Dropout(0.25)(x)
outputs = tf.keras.layers.Dense(len(CLASS_NAMES), activation="softmax")(x)

model_tl = tf.keras.Model(inputs, outputs, name="mobilenetv2_frozen_tl")
param_dilatih = sum(int(np.prod(w.shape)) for w in model_tl.trainable_weights)
print("Jumlah parameter yang dilatih Tahap 1:", param_dilatih)
assert param_dilatih == 6405
""",
        solution_code="""
# Rakit model Transfer Learning Tahap 1
inputs = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
x = tf.keras.applications.mobilenet_v2.preprocess_input(inputs)
x = base_model(x, training=False)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
x = tf.keras.layers.Dropout(0.25)(x)
outputs = tf.keras.layers.Dense(len(CLASS_NAMES), activation="softmax")(x)

model_tl = tf.keras.Model(inputs, outputs, name="mobilenetv2_frozen_tl")
param_dilatih = sum(int(np.prod(w.shape)) for w in model_tl.trainable_weights)
print("Jumlah parameter yang dilatih Tahap 1:", param_dilatih)
assert param_dilatih == 6405
""",
        hint_code="""
x = base_model(x, training=False)
""",
        hint_label="Latihan #TODO 4B (training=False & Head)",
    )

    # =========================================================================
    # LANGKAH 5: LATIH TAHAP 1 FEATURE EXTRACTION (Slide 14–15 & 31)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 5/6: Latih Tahap 1 (`Feature Extraction` — Sesuai Slide 14–15 & 31)
Kita latih Head (`6,405` param) memakai optimizer `Adam(1e-3)` dan lihat akurasi validasinya!
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 5: Compile & Latih `model_tl` (Tahap 1)",
        instruction_md="Compile `model_tl` dengan `Adam(1e-3)` + `'sparse_categorical_crossentropy'` lalu latih selama `EPOCHS_FE` epoch.",
        student_code="""
# TODO 5: Compile & latih Tahap 1 Feature Extraction
model_tl.compile(
    optimizer=tf.keras.optimizers.Adam(1e-3),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"],
)
hist_fe = ...  # TODO: model_tl.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=EPOCHS_FE, batch_size=16, verbose=0)

fe_val = round(float(hist_fe.history["val_accuracy"][-1]) * 100, 1)
print(f"Akurasi Validasi Tahap 1 (Base Beku, {EPOCHS_FE} epoch): {fe_val}%")
assert len(hist_fe.history["val_accuracy"]) == EPOCHS_FE
""",
        solution_code="""
# Compile & latih Tahap 1 Feature Extraction
model_tl.compile(
    optimizer=tf.keras.optimizers.Adam(1e-3),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"],
)
hist_fe = model_tl.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=EPOCHS_FE, batch_size=16, verbose=0)

fe_val = round(float(hist_fe.history["val_accuracy"][-1]) * 100, 1)
print(f"Akurasi Validasi Tahap 1 (Base Beku, {EPOCHS_FE} epoch): {fe_val}%")
assert len(hist_fe.history["val_accuracy"]) == EPOCHS_FE
""",
        hint_code="""
hist_fe = model_tl.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=EPOCHS_FE, batch_size=16, verbose=0)
""",
        hint_label="Latihan #TODO 5 (Training Tahap 1)",
    )

    # =========================================================================
    # LANGKAH 6: FINE-TUNING TAHAP 2 & EKSPOR TABEL METODE (Slide 20, 24 & 32)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 6/6: Fine-Tuning 25 Layer Atas & Simpan Tabel Metode (Sesuai Slide 20, 24 & 32)
Kita buka 25 layer teratas (sambil tetap mengunci semua `BatchNormalization`!) dengan `LR = 2e-5`, simpan model ke `.keras`, dan ekspor `results/p04_model_selection.csv`.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 6: Kunci `BatchNormalization`, Fine-Tune (`LR=2e-5`), & Simpan Model",
        instruction_md="Lengkapi loop penguncian semua `tf.keras.layers.BatchNormalization` di dalam `base_model`, lalu latih `EPOCHS_FT` epoch dan simpan tabel seleksi model.",
        student_code="""
# TODO 6: Buka 25 layer atas namun pastikan BatchNormalization tetap BEKU!
base_model.trainable = True
for layer in base_model.layers[:-25]:
    layer.trainable = False
for layer in base_model.layers:
    if isinstance(layer, tf.keras.layers.BatchNormalization):
        # TODO: set layer.trainable = False
        pass

model_tl.compile(optimizer=tf.keras.optimizers.Adam(2e-5), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
hist_ft = model_tl.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=EPOCHS_FT, batch_size=16, verbose=0)
ft_val = round(float(hist_ft.history["val_accuracy"][-1]) * 100, 1)

df_cmp.to_csv(RESULTS_DIR / "p04_model_selection.csv", index=False)
model_tl.save(RESULTS_DIR / "p04_mobilenetv2_demo.keras")
print(f"Fine-Tuning Val: {ft_val}% | Model & CSV tersimpan di results/!")
assert (RESULTS_DIR / "p04_mobilenetv2_demo.keras").exists()
""",
        solution_code="""
# Buka 25 layer atas namun pastikan BatchNormalization tetap BEKU!
base_model.trainable = True
for layer in base_model.layers[:-25]:
    layer.trainable = False
for layer in base_model.layers:
    if isinstance(layer, tf.keras.layers.BatchNormalization):
        layer.trainable = False

model_tl.compile(optimizer=tf.keras.optimizers.Adam(2e-5), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
hist_ft = model_tl.fit(X_tr, y_tr, validation_data=(X_va, y_va), epochs=EPOCHS_FT, batch_size=16, verbose=0)
ft_val = round(float(hist_ft.history["val_accuracy"][-1]) * 100, 1)

df_cmp.to_csv(RESULTS_DIR / "p04_model_selection.csv", index=False)
model_tl.save(RESULTS_DIR / "p04_mobilenetv2_demo.keras")
print(f"Fine-Tuning Val: {ft_val}% | Model & CSV tersimpan di results/!")
assert (RESULTS_DIR / "p04_mobilenetv2_demo.keras").exists()
""",
        hint_code="""
        layer.trainable = False
""",
        hint_label="Latihan #TODO 6 (Freeze BatchNorm saat Fine-Tuning)",
    )

    cells.append(
        md(
            """
> 💡 **Selamat! Fase Fondasi (P01–P04) Tuntas!**  
> Kamu sudah membuktikan sendiri efektivitas Transfer Learning MobileNetV2 pada foto Frozen dan menyimpan model `.keras` serta tabel perbandingan untuk Bab Metode.
"""
        )
    )

    return cells


def _execute_notebook_outputs() -> None:
    import nbformat

    env = os.environ.copy()
    env["SMOKE_TEST"] = "0"
    env["TF_CPP_MIN_LOG_LEVEL"] = "2"

    sol_path = SESSION.notebook_solution_path
    stu_path = SESSION.notebook_student_path
    tmp_sol_exec = sol_path.parent / f"_tmp_exec_sol_{SESSION.id}.ipynb"
    tmp_stu_out = SESSION.material_dir / f"_tmp_write_stu_{SESSION.id}.ipynb"

    try:
        subprocess.run(
            [
                sys.executable, "-m", "nbconvert",
                "--to", "notebook", "--execute",
                "--ExecutePreprocessor.timeout=300",
                "--output", tmp_sol_exec.name,
                str(sol_path.resolve()),
            ],
            cwd=str(ROOT_DIR),
            env=env,
            check=True,
        )
        nb_sol = nbformat.read(tmp_sol_exec, as_version=4)
        for idx, cell in enumerate(nb_sol.cells):
            if cell.cell_type == "code":
                errs = [o for o in cell.get("outputs", []) if o.get("output_type") == "error"]
                assert not errs, f"Error on solution cell {idx}: {errs}"
        tmp_sol_exec.replace(sol_path)
        sol_code_cells = [c for c in nb_sol.cells if c.cell_type == "code"]
        print(f"Executed with outputs: {sol_path} ({len(sol_code_cells)}/{len(sol_code_cells)} code cells)")
    finally:
        tmp_sol_exec.unlink(missing_ok=True)

    nb_stu = nbformat.read(stu_path, as_version=4)
    stu_code_cells = [c for c in nb_stu.cells if c.cell_type == "code"]
    assert len(stu_code_cells) == len(sol_code_cells), (
        f"Code cell count mismatch: student={len(stu_code_cells)} != solution={len(sol_code_cells)}"
    )
    for c_stu, c_sol in zip(stu_code_cells, sol_code_cells):
        c_stu["outputs"] = list(c_sol.get("outputs", []))
        c_stu["execution_count"] = c_sol.get("execution_count")

    try:
        nbformat.write(nb_stu, tmp_stu_out)
        tmp_stu_out.replace(stu_path)
        print(f"Populated all outputs: {stu_path} ({len(stu_code_cells)}/{len(stu_code_cells)} code cells)")
    finally:
        tmp_stu_out.unlink(missing_ok=True)


def main() -> None:
    build_notebook_pair(SESSION, build_cells)
    _execute_notebook_outputs()


if __name__ == "__main__":
    main()
