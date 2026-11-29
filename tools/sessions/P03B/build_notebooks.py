"""Generator notebook peserta & kunci jawaban untuk Hands-On P03B:
Data Preparation Pipeline (Visual-First, 6 Langkah -> 8 # TODO).

Selaras penuh dengan Slide 07–59 P03B:
- Urutan 5 Tahap Pipeline: Collection -> Splitting -> Annotation -> Processing -> Augmentation -> tf.data Ready.
- Setup 3 tahap + Alat Visualisasi & Audit Siap Pakai (sel latihan ringkas 4-12 baris).
- 8 latihan `# TODO` + `assert` diagnostik + 8 `<details>` Hint & Jawaban.
- Dieksekusi penuh (`SMOKE_TEST=0`) lalu output nyata disalin ke notebook solusi & peserta secara atomik.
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

SESSION = get_session("P03B")

VIZ_HELPER_CODE = '''
# ==============================================================================
# ALAT BANTU AUDIT & VISUALISASI PIPELINE SIAP PAKAI (Shift+Enter sekali)
# ==============================================================================
from PIL import Image, ImageEnhance, ImageOps

def _buka_foto_aman(path_foto):
    """Buka foto JPG sambil memperbaiki orientasi EXIF kamera HP ke RGB."""
    with Image.open(path_foto) as im:
        return ImageOps.exif_transpose(im).convert("RGB")

def _cek_file_rusak(path_foto):
    """Kembalikan True jika foto aman dibuka, False jika file rusak."""
    try:
        with Image.open(path_foto) as im:
            im.verify()
        return True
    except Exception:
        return False

def _buat_split_grup_seimbang(df_in, seed=42):
    """Membagi sesi_foto ke train/val/test (~70/15/15) tanpa memecah 1 sesi ke >1 split."""
    rng = np.random.default_rng(seed)
    sesi_list = sorted(df_in["sesi_foto"].unique())
    if len(sesi_list) < 3:
        df_res = df_in.copy()
        n = len(df_res)
        sp = np.array(["train"] * n, dtype=object)
        if n >= 5:
            sp[-2] = "val"
            sp[-1] = "test"
        df_res["split"] = sp
        return df_res
    n_tot = len(df_in)
    tgt = {"train": 0.70 * n_tot, "val": 0.15 * n_tot, "test": 0.15 * n_tot}
    global_dist = np.array([(df_in["kelas"] == c).sum() / n_tot for c in CLASS_NAMES])

    best_map, best_err = None, 1e9
    for _ in range(300):
        order = list(sesi_list)
        rng.shuffle(order)
        m = {s: "train" for s in order}
        m[order[0]] = "val"
        m[order[1]] = "test"
        sp = df_in["sesi_foto"].map(m)
        err = 0.0
        for k, t_cnt in tgt.items():
            sub = df_in[sp == k]
            err += abs(len(sub) - t_cnt) / n_tot * 2.0
            if len(sub) == 0:
                err += 100.0
                continue
            r = np.array([(sub["kelas"] == c).sum() / len(sub) for c in CLASS_NAMES])
            err += float(np.abs(r - global_dist).sum()) + int((r == 0).sum()) * 5.0
        if err < best_err:
            best_err, best_map = err, m

    df_res = df_in.copy()
    df_res["split"] = df_res["sesi_foto"].map(best_map)
    return df_res

def _hitung_mean_rgb(rel_paths, data_dir=DATA_DIR):
    """Hitung rata-rata kanal [R, G, B] skala 0..1 dari daftar path foto."""
    sums = np.zeros(3, dtype=np.float64)
    for rel in rel_paths:
        arr = np.asarray(_buka_foto_aman(data_dir / rel).resize((112, 112)), dtype=np.float32) / 255.0
        sums += arr.mean(axis=(0, 1))
    return [round(float(v), 4) for v in (sums / max(1, len(rel_paths)))]

print("Alat bantu pipeline data Frozen siap digunakan!")
'''.strip()


def build_cells(is_solution: bool) -> list:
    cells: list = []

    cells.append(
        md(
            """
# Praktikum P03B: Data Preparation Pipeline (5 Tahap End-to-End)

Selamat datang di sesi praktik **Kandidat P03B — Data Preparation Pipeline**!  
Di notebook ini, kamu membangun **alur kerja data yang bersih, adil, dan bebas *Data Leakage*** pada dataset nyata **Disney Frozen** sesuai urutan 5 tahap di slide:

1. **Data Collection Audit:** Cek file rusak (`Image.verify()`) & sidik jari duplikat (`SHA-256`).
2. **Data Splitting (Anti-Leakage):** Bagi `train / val / test` **berdasarkan `sesi_foto`** sebelum mengolah angka piksel atau melakukan augmentasi.
3. **Data Annotation Check:** Validasi nama kelas kanonik (`CLASS_NAMES`) dan konsistensi `metadata.csv`.
4. **Data Processing:** Koreksi EXIF, *Letterbox Padding* `224×224`, dan statistik normalisasi **khusus dari Train**.
5. **Data Augmentation:** Terapkan variasi aman **hanya saat training** (`Val/Test` tetap 0% steril!).
6. **Pipeline `tf.data` Ready:** Uji 1 batch `(B, 224, 224, 3)` siap masuk model `MobileNetV2`!
"""
        )
    )

    cells.extend(
        setup_cells_standard(
            extra_imports="import hashlib\nimport shutil",
            use_tensorflow=True,
            extra_config="# Rasio pembagian target (Train / Val / Test)\nSPLIT_RATIO = (0.70, 0.15, 0.15)",
        )
    )

    cells.append(
        md(
            """
## Alat Bantu Visualisasi & Audit Siap Pakai
Jalankan sel ini **sekali saja** (`Shift+Enter`). Seluruh helper teknis pembuka EXIF & pembagi sesi sudah diringkas di sini agar sel latihanmu nanti tetap pendek (3–10 baris).
"""
        )
    )
    cells.append(code(VIZ_HELPER_CODE))

    # =========================================================================
    # LANGKAH 1: DATA COLLECTION (Slide 42)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 1/6: Pemeriksaan Koleksi Foto (`Data Collection` — Sesuai Slide 07–10 & 42)
Sebelum membagi atau melatih data, kita membaca `metadata.csv` secara dinamis dan memeriksa dua ancaman awal: **file gambar rusak** dan **foto duplikat identik (SHA-256)**.
"""
        )
    )
    cells.append(
        code(
            """
# Muat tabel metadata.csv secara dinamis (aman jika jumlah foto bertambah nanti)
meta_path = DATA_DIR / "metadata.csv"
df_raw = pd.read_csv(meta_path).sort_values("file").reset_index(drop=True)
if SMOKE_TEST:
    df_raw = df_raw.groupby(["sesi_foto", "kelas"], group_keys=False).head(2).reset_index(drop=True)

print("Total baris dimuat:", len(df_raw))
df_raw[["file", "kelas", "kondisi", "sesi_foto"]].head()
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 1: Cek File Rusak & Hitung Hash SHA-256",
        instruction_md="Lengkapi fungsi `hitung_sha256(path_foto)` dan isi pemeriksaan file rusak/duplikat pada `df_raw`.",
        student_code="""
# TODO 1: Lengkapi fungsi sidik jari SHA-256 dan jalankan audit ke seluruh file
def hitung_sha256(path_foto):
    h = hashlib.sha256()
    with open(path_foto, "rb") as f:
        # TODO: baca isi file f dan masukkan ke h.update(...)
        pass
    return h.hexdigest()

df_raw["file_valid"] = [_cek_file_rusak(DATA_DIR / p) for p in df_raw["file"]]
df_raw["sha256_baru"] = [hitung_sha256(DATA_DIR / p) for p in df_raw["file"]]

rusak = int((~df_raw["file_valid"]).sum())
duplikat = int(df_raw["sha256_baru"].duplicated().sum())
print(f"Hasil Audit Koleksi -> Total: {len(df_raw)} | Rusak: {rusak} | Duplikat: {duplikat}")
assert rusak == 0 and duplikat == 0
""",
        solution_code="""
# Fungsi sidik jari SHA-256 dan audit ke seluruh file
def hitung_sha256(path_foto):
    h = hashlib.sha256()
    with open(path_foto, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

df_raw["file_valid"] = [_cek_file_rusak(DATA_DIR / p) for p in df_raw["file"]]
df_raw["sha256_baru"] = [hitung_sha256(DATA_DIR / p) for p in df_raw["file"]]

rusak = int((~df_raw["file_valid"]).sum())
duplikat = int(df_raw["sha256_baru"].duplicated().sum())
print(f"Hasil Audit Koleksi -> Total: {len(df_raw)} | Rusak: {rusak} | Duplikat: {duplikat}")
assert rusak == 0 and duplikat == 0
""",
        hint_code="""
with open(path_foto, "rb") as f:
    h.update(f.read())
""",
        hint_label="Latihan #TODO 1 (SHA-256)",
    )

    cells.append(
        code(
            """
# Visualisasi ringkas jumlah foto bersih per karakter
fig, ax = plt.subplots(figsize=(6.2, 3.0))
hitung_cls = [int((df_raw["kelas"] == c).sum()) for c in CLASS_NAMES]
bars = ax.bar([c.capitalize() for c in CLASS_NAMES], hitung_cls, color="#4285F4")
for b, v in zip(bars, hitung_cls):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.3, str(v), ha="center", fontweight="bold")
ax.set_ylim(0, max(hitung_cls) + 4)
ax.set_title(f"Langkah 1: Koleksi Bersih ({len(df_raw)} Foto Valid)")
plt.tight_layout()
plt.show()
"""
        )
    )

    cells.append(
        md(
            """
> 💡 **Apa yang perlu diperhatikan setelah Langkah 1?**  
> Walaupun kedua file bernama berbeda (`IMG_01.jpg` vs `cadangan.jpg`), fungsi `hashlib.sha256()` membaca isi *byte*-nya sehingga duplikat identik langsung ketahuan!
"""
        )
    )

    # =========================================================================
    # LANGKAH 2: DATA SPLITTING ANTI-LEAKAGE (Slide 43)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 2/6: Stratified Group Split Anti-Leakage (`Data Splitting` — Sesuai Slide 13–17 & 43)
Kita membagi data menjadi `train`, `val`, dan `test` **sebelum** menyentuh normalisasi atau augmentasi, dengan mengunci setiap `sesi_foto` agar tidak pecah antar-split!
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 2A: Jalankan Group Split per `sesi_foto`",
        instruction_md="Panggil fungsi `_buat_split_grup_seimbang(df_raw, seed=SEED)` jika kolom `sesi_foto` tersedia, lalu cek jumlah masing-masing split.",
        student_code="""
# TODO 2A: Bagi df_raw berdasarkan grup sesi_foto (jangan diacak per file!)
if "sesi_foto" in df_raw.columns:
    df_split = ...  # TODO: panggil _buat_split_grup_seimbang(df_raw, seed=SEED)
else:
    df_split = df_raw.copy()
    df_split["split"] = "train"

print("Distribusi split:")
print(df_split["split"].value_counts())
assert set(df_split["split"].unique()).issubset({"train", "val", "test"})
""",
        solution_code="""
# Bagi df_raw berdasarkan grup sesi_foto agar tidak ada kebocoran antar-sesi
if "sesi_foto" in df_raw.columns:
    df_split = _buat_split_grup_seimbang(df_raw, seed=SEED)
else:
    df_split = df_raw.copy()
    df_split["split"] = "train"

print("Distribusi split:")
print(df_split["split"].value_counts())
assert set(df_split["split"].unique()).issubset({"train", "val", "test"})
""",
        hint_code="""
df_split = _buat_split_grup_seimbang(df_raw, seed=SEED)
""",
        hint_label="Latihan #TODO 2A (Group Split)",
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 2B: Verifikasi Nol Kebocoran Sesi & Simpan `split_log.csv`",
        instruction_md="Periksa irisan himpunan `sesi_foto` antara `train` dan `test`, pastikan panjang irisannya `0`, lalu simpan log split ke `results/p03b_split_log.csv`.",
        student_code="""
# TODO 2B: Cek irisan sesi antara Train dan Test wajib bernilai 0!
sesi_train = set(df_split[df_split["split"] == "train"]["sesi_foto"])
sesi_test  = set(df_split[df_split["split"] == "test"]["sesi_foto"])
irisan_bocor = ...  # TODO: hitung irisan (&) antara sesi_train dan sesi_test

print("Jumlah sesi yang bocor (Train & Test):", len(irisan_bocor))
assert len(irisan_bocor) == 0

df_split[["file", "kelas", "kondisi", "sesi_foto", "split"]].to_csv(RESULTS_DIR / "p03b_split_log.csv", index=False)
""",
        solution_code="""
# Cek irisan sesi antara Train dan Test wajib bernilai 0!
sesi_train = set(df_split[df_split["split"] == "train"]["sesi_foto"])
sesi_test  = set(df_split[df_split["split"] == "test"]["sesi_foto"])
irisan_bocor = sesi_train & sesi_test

print("Jumlah sesi yang bocor (Train & Test):", len(irisan_bocor))
assert len(irisan_bocor) == 0

df_split[["file", "kelas", "kondisi", "sesi_foto", "split"]].to_csv(RESULTS_DIR / "p03b_split_log.csv", index=False)
""",
        hint_code="""
irisan_bocor = sesi_train & sesi_test
""",
        hint_label="Latihan #TODO 2B (Anti-Leakage Assert)",
    )

    cells.append(
        code(
            """
# Plot jumlah foto di Train, Val, dan Test
fig, ax = plt.subplots(figsize=(5.8, 2.8))
sp_order = ["train", "val", "test"]
sp_vals = [int((df_split["split"] == s).sum()) for s in sp_order]
bars = ax.bar([s.upper() for s in sp_order], sp_vals, color=["#4285F4", "#FBBC04", "#34A853"])
for b, v in zip(bars, sp_vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.5, str(v), ha="center", fontweight="bold")
ax.set_ylim(0, max(sp_vals) + 12)
ax.set_title("Langkah 2: Hasil Group Split (0 Sesi Bocor!)")
plt.tight_layout()
plt.show()
"""
        )
    )

    # =========================================================================
    # LANGKAH 3: DATA ANNOTATION (Slide 44)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 3/6: Pemeriksaan Label & Konsistensi Data Annotation (`Data Annotation` — Sesuai Slide 20–22 & 44)
Kita pastikan seluruh teks kelas di `metadata.csv` bersih (tanpa huruf besar liar atau spasi berlebih) dan tepat berjumlah 5 kelas sesuai daftar baku `CLASS_NAMES`.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 3: Seragamkan Teks Label & Cek 5 Kelas Baku",
        instruction_md="Bersihkan kolom `kelas` memakai `.str.strip().str.lower()`, lalu pastikan seluruh nilai uniknya cocok dengan `CLASS_NAMES`.",
        student_code="""
# TODO 3: Bersihkan teks label dan pastikan tepat 5 kelas baku
df_split["kelas_bersih"] = df_split["kelas"].astype(str)  # TODO: tambahkan .str.strip().str.lower()
kelas_unik = set(df_split["kelas_bersih"].unique())

print("Kelas terdeteksi:", sorted(kelas_unik))
assert kelas_unik == set(CLASS_NAMES), f"Ditemukan kelas tidak baku: {kelas_unik}"
""",
        solution_code="""
# Bersihkan teks label dan pastikan tepat 5 kelas baku
df_split["kelas_bersih"] = df_split["kelas"].astype(str).str.strip().str.lower()
kelas_unik = set(df_split["kelas_bersih"].unique())

print("Kelas terdeteksi:", sorted(kelas_unik))
assert kelas_unik == set(CLASS_NAMES), f"Ditemukan kelas tidak baku: {kelas_unik}"
""",
        hint_code="""
df_split["kelas_bersih"] = df_split["kelas"].astype(str).str.strip().str.lower()
""",
        hint_label="Latihan #TODO 3 (Label Baku)",
    )

    cells.append(
        code(
            """
# Tampilkan matriks tabel anotasi kelas x kondisi
tabel_anotasi = pd.crosstab(df_split["kelas_bersih"], df_split["kondisi"])
print(tabel_anotasi)
"""
        )
    )

    # =========================================================================
    # LANGKAH 4: DATA PROCESSING (Slide 45)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 4/6: Letterbox `224×224` & Statistik Train-Only (`Data Processing` — Sesuai Slide 25–29 & 45)
Foto berasio portrait `3:4` akan kita resize menjadi `224×224` tanpa gepeng memakai `ImageOps.pad` (*Letterbox*), lalu kita buktikan perbedaan rata-rata warna jika dihitung hanya dari `Train` vs seluruh dataset.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 4A: Resize Proporsional dengan Letterbox Padding",
        instruction_md="Lengkapi fungsi `proses_letterbox(path_foto)` memakai `ImageOps.pad(im, (IMG_SIZE, IMG_SIZE), color=(215, 215, 215))` dan kembalikan skala `[-1, +1]`.",
        student_code="""
# TODO 4A: Resize foto ke 224x224 tanpa merusak proporsi & ubah skala ke [-1, +1]
def proses_letterbox(path_foto):
    im = _buka_foto_aman(path_foto)
    im_pad = ...  # TODO: pakai ImageOps.pad(im, (IMG_SIZE, IMG_SIZE), color=(215, 215, 215))
    arr = np.asarray(im_pad, dtype=np.float32)
    return (arr / 127.5) - 1.0

sampel_arr = proses_letterbox(DATA_DIR / df_split["file"].iloc[0])
print("Shape hasil:", sampel_arr.shape, "| Min/Max:", round(float(sampel_arr.min()), 2), round(float(sampel_arr.max()), 2))
assert sampel_arr.shape == (IMG_SIZE, IMG_SIZE, 3)
assert sampel_arr.min() >= -1.01 and sampel_arr.max() <= 1.01
""",
        solution_code="""
# Resize foto ke 224x224 tanpa merusak proporsi & ubah skala ke [-1, +1]
def proses_letterbox(path_foto):
    im = _buka_foto_aman(path_foto)
    im_pad = ImageOps.pad(im, (IMG_SIZE, IMG_SIZE), color=(215, 215, 215))
    arr = np.asarray(im_pad, dtype=np.float32)
    return (arr / 127.5) - 1.0

sampel_arr = proses_letterbox(DATA_DIR / df_split["file"].iloc[0])
print("Shape hasil:", sampel_arr.shape, "| Min/Max:", round(float(sampel_arr.min()), 2), round(float(sampel_arr.max()), 2))
assert sampel_arr.shape == (IMG_SIZE, IMG_SIZE, 3)
assert sampel_arr.min() >= -1.01 and sampel_arr.max() <= 1.01
""",
        hint_code="""
im_pad = ImageOps.pad(im, (IMG_SIZE, IMG_SIZE), color=(215, 215, 215))
""",
        hint_label="Latihan #TODO 4A (Letterbox Padding)",
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 4B: Hitung Statistik Normalisasi Hanya dari Train Set",
        instruction_md="Saring `df_split` agar hanya mengambil baris dengan `split == 'train'`, lalu hitung `train_mean_rgb` dan bandingkan dengan `all_mean_rgb`.",
        student_code="""
# TODO 4B: Saring baris Train saja agar statistik Test tidak bocor!
df_train_only = df_split[...]  # TODO: isi kondisi df_split["split"] == "train"
train_mean_rgb = _hitung_mean_rgb(df_train_only["file"])
all_mean_rgb   = _hitung_mean_rgb(df_split["file"])

print("Mean RGB Train-Only (Benar):", train_mean_rgb)
print("Mean RGB All-Data   (Bocor):", all_mean_rgb)
assert len(df_train_only) < len(df_split)
""",
        solution_code="""
# Saring baris Train saja agar statistik Test tidak bocor!
df_train_only = df_split[df_split["split"] == "train"]
train_mean_rgb = _hitung_mean_rgb(df_train_only["file"])
all_mean_rgb   = _hitung_mean_rgb(df_split["file"])

print("Mean RGB Train-Only (Benar):", train_mean_rgb)
print("Mean RGB All-Data   (Bocor):", all_mean_rgb)
assert len(df_train_only) < len(df_split)
""",
        hint_code="""
df_train_only = df_split[df_split["split"] == "train"]
""",
        hint_label="Latihan #TODO 4B (Train-Only Stats)",
    )

    # =========================================================================
    # LANGKAH 5: DATA AUGMENTATION AMAN (Slide 46)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 5/6: Data Augmentation Aman (`Train Only` — Sesuai Slide 33–38 & 46)
Kita susun blok augmentasi `tf.keras.Sequential` yang **hanya mengubah gambar saat `training=True`** dan tetap membiarkan `Val/Test` identik 100% saat `training=False`.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 5: Uji Blok Data Augmentation `training=True` vs `training=False`",
        instruction_md="Lengkapi blok Data Augmentation aman dan pastikan `out_val` saat `training=False` sama persis dengan foto asli (`np.allclose`).",
        student_code="""
# TODO 5: Bangun layer Data Augmentation aman dan uji saat training=True vs training=False
augment_aman = tf.keras.Sequential([
    tf.keras.layers.RandomFlip("horizontal", seed=SEED),
    tf.keras.layers.RandomRotation(0.05, seed=SEED),
    tf.keras.layers.RandomContrast(0.15, seed=SEED),
])

contoh_01 = ((sampel_arr + 1.0) * 0.5)[None, ...]  # ubah sementara ke batch (1, 224, 224, 3) skala [0..1]
out_train = augment_aman(contoh_01, training=True)
out_val   = ...  # TODO: panggil augment_aman(contoh_01, training=False)

assert np.allclose(contoh_01, out_val.numpy(), atol=1e-5), "Val set tidak boleh berubah!"
print("Verifikasi OK -> Train berubah, Val tetap 100% asli (tidak berubah)!")
""",
        solution_code="""
# Bangun layer Data Augmentation aman dan uji saat training=True vs training=False
augment_aman = tf.keras.Sequential([
    tf.keras.layers.RandomFlip("horizontal", seed=SEED),
    tf.keras.layers.RandomRotation(0.05, seed=SEED),
    tf.keras.layers.RandomContrast(0.15, seed=SEED),
])

contoh_01 = ((sampel_arr + 1.0) * 0.5)[None, ...]  # ubah sementara ke batch (1, 224, 224, 3) skala [0..1]
out_train = augment_aman(contoh_01, training=True)
out_val   = augment_aman(contoh_01, training=False)

assert np.allclose(contoh_01, out_val.numpy(), atol=1e-5), "Val set tidak boleh berubah!"
print("Verifikasi OK -> Train berubah, Val tetap 100% asli (tidak berubah)!")
""",
        hint_code="""
out_val   = augment_aman(contoh_01, training=False)
""",
        hint_label="Latihan #TODO 5 (Data Augmentation Train Saja)",
    )

    cells.append(
        code(
            """
# Eksperimen bebas (opsional): bandingkan gambar asli vs hasil augmentasi Train
fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.0, 2.9))
a1.imshow(np.clip(contoh_01[0], 0, 1)); a1.set_title("Asli (Val/Test = Sama Persis)"); a1.axis("off")
a2.imshow(np.clip(out_train[0].numpy(), 0, 1)); a2.set_title("Augmentasi Aman (Train Saja)"); a2.axis("off")
plt.tight_layout()
plt.show()
"""
        )
    )

    # =========================================================================
    # LANGKAH 6: INTEGRASI tf.data READY (Slide 47)
    # =========================================================================
    cells.append(
        md(
            """
---
## Langkah 6/6: Rakit Pipeline `tf.data` Siap `.fit()` (Sesuai Slide 30 & 47)
Kita gabungkan seluruh foto bersih ke `tf.data.Dataset` dengan `.cache().prefetch(AUTOTUNE)` dan simpan ringkasan ke `results/p03b_pipeline_summary.csv`.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="Latihan #TODO 6: Bentuk Batch `tf.data` & Verifikasi Bentuk Akhir",
        instruction_md="Susun `train_ds` memakai `tf.data.Dataset.from_tensor_slices` + `.batch(8).prefetch(tf.data.AUTOTUNE)`, lalu uji 1 batch-nya.",
        student_code="""
# TODO 6: Rakit pipeline tf.data untuk Train dan inspeksi 1 batch siap training
cls_to_idx = {c: i for i, c in enumerate(CLASS_NAMES)}
subset_tr = df_train_only.head(8)
X_mini = np.stack([proses_letterbox(DATA_DIR / f) for f in subset_tr["file"]], axis=0)
y_mini = np.array([cls_to_idx[c] for c in subset_tr["kelas_bersih"]], dtype=np.int32)

train_ds = ...  # TODO: tf.data.Dataset.from_tensor_slices((X_mini, y_mini)).batch(4).prefetch(tf.data.AUTOTUNE)
x_batch, y_batch = next(iter(train_ds))

print("Bentuk 1 batch siap model:", x_batch.shape, "| Label:", y_batch.numpy())
assert x_batch.shape[1:] == (IMG_SIZE, IMG_SIZE, 3)

df_split.groupby(["split", "kelas_bersih"]).size().unstack(fill_value=0).to_csv(RESULTS_DIR / "p03b_pipeline_summary.csv")
print("Ringkasan pipeline tersimpan ke results/p03b_pipeline_summary.csv!")
""",
        solution_code="""
# Rakit pipeline tf.data untuk Train dan inspeksi 1 batch siap training
cls_to_idx = {c: i for i, c in enumerate(CLASS_NAMES)}
subset_tr = df_train_only.head(8)
X_mini = np.stack([proses_letterbox(DATA_DIR / f) for f in subset_tr["file"]], axis=0)
y_mini = np.array([cls_to_idx[c] for c in subset_tr["kelas_bersih"]], dtype=np.int32)

train_ds = tf.data.Dataset.from_tensor_slices((X_mini, y_mini)).batch(4).prefetch(tf.data.AUTOTUNE)
x_batch, y_batch = next(iter(train_ds))

print("Bentuk 1 batch siap model:", x_batch.shape, "| Label:", y_batch.numpy())
assert x_batch.shape[1:] == (IMG_SIZE, IMG_SIZE, 3)

df_split.groupby(["split", "kelas_bersih"]).size().unstack(fill_value=0).to_csv(RESULTS_DIR / "p03b_pipeline_summary.csv")
print("Ringkasan pipeline tersimpan ke results/p03b_pipeline_summary.csv!")
""",
        hint_code="""
train_ds = tf.data.Dataset.from_tensor_slices((X_mini, y_mini)).batch(4).prefetch(tf.data.AUTOTUNE)
""",
        hint_label="Latihan #TODO 6 (Pipeline tf.data)",
    )

    cells.append(
        md(
            """
> 💡 **Selamat! Pipeline Data Preparation 5 Tahap Selesai!**  
> Dataset Disney Frozen kini terbagi adil bebas *leakage*, terlabel rapi, berskala seragam `224×224`, dan siap dimasukkan ke arsitektur CNN/MobileNetV2 pada pertemuan berikutnya.
"""
        )
    )

    return cells


def _execute_notebook_outputs() -> None:
    """Execute full solution notebook & sync saved outputs to student notebook cleanly."""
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
