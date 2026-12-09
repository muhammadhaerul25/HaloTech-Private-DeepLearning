"""Build Beginner-Friendly Visual-First Student & Solution Notebooks for P05 (100% Pure CNN).

Follows P02 & P04 Golden Standard:
- Mandatory 3-Stage Setup (`setup_cells_standard` with SEED = 42, dynamic DATA_DIR, SMOKE_TEST).
- Stage 0.2: Ready-to-use visual & metric helpers so student work cells stay short (2-14 lines).
- 6 Steps synced 1:1 with HTML Slides 41-46, 8 focused `# TODO` + 8 `<details>` Hint & Jawaban cells.
- Zero external architecture dependencies & zero `sklearn` dependency: 100% standard CNN + NumPy helpers.
- Saves real CSV outputs into `results/` and passes full execution under `SMOKE_TEST=1`.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.notebook_builder import build_notebook_pair, code, md, setup_cells_standard, todo_block  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P05")


def build_cells(is_solution: bool) -> list:
    cells = []
    mode_badge = "**VERSI KUNCI JAWABAN (SOLUSI)**" if is_solution else "**VERSI PESERTA (LATIHAN `# TODO`)**"

    cells.append(
        md(
            f"""# P05 — Hands-On: Model Selection, Training & Evaluation (100% CNN Biasa)
{mode_badge}

Selamat datang di praktikum **P05**! Hari ini kita menjalankan eksperimen **100% CNN biasa (*from scratch*)** dari pemilihan **Parameters & Hyperparameters** hingga evaluasi **Test Vault** pada **Dataset Frozen Final** (*1 sel = 1 aksi & 1 output nyata*):

1. **Langkah 1 (Slide 42):** Inspeksi perbedaan **Parameters** & ukuran **MB** dari 5 variasi CNN (`GAP` vs `Flatten`, `Dense` kecil vs besar).
2. **Langkah 2 (Slide 43):** Membuat **Stratified Group Split** (`Train / Val / Test`) per `sesi_foto` + audit anti-leakage `SHA-256`.
3. **Langkah 3 (Slide 44):** Mengadu variasi *Parameters* & *Hyperparameters* (`LR=1e-2` vs `1e-3`, `GAP` vs `Flatten`) dengan `EarlyStopping` pada `Validation Set`.
4. **Langkah 4 (Slide 45):** Membuka **Test Vault 1 kali saja** & menggambar **Confusion Matrix 5×5**.
5. **Langkah 5 (Slide 46):** Menghitung `Accuracy, Precision, Recall, F1-Score` (per kelas & *Macro Avg*) serta mencocokkannya ke tabel laporan.
6. **Langkah 6 (Slide 47):** Membandingkan performa kondisi **Polos vs Ramai**, ekspor `results/p05_eval_report.csv`, & menulis kesimpulan.

> **Kebijakan Metodologi:** Test Set tidak boleh dipakai saat memilih model atau *Hyperparameters*. Semua seleksi diputuskan murni berdasar Validation Set!
"""
        )
    )

    cells.extend(
        setup_cells_standard(
            extra_imports="from PIL import Image, ImageOps      # Untuk membuka foto dan koreksi orientasi EXIF",
            use_tensorflow=True,
            extra_config=(
                "EPOCHS_KECIL = 2 if SMOKE_TEST else 35\n"
                "EPOCHS_BADLR = 2 if SMOKE_TEST else 24\n"
                "EPOCHS_GAP   = 2 if SMOKE_TEST else 35\n"
                "EPOCHS_FLAT  = 2 if SMOKE_TEST else 35\n"
                "EPOCHS_RAKS  = 2 if SMOKE_TEST else 25"
            ),
        )
    )

    cells.append(
        md(
            """## Tahap 0.2: Alat Visualisasi & Loader Siap Pakai
Jalankan sel di bawah **sekali saja** (`Shift + Enter`). Sel ini menyiapkan fungsi pembuka foto `data/frozen_v1/` secara dinamis, generator *Stratified Group Split*, builder CNN standar (`Resizing -> Rescaling -> Conv2D + MaxPool -> GAP/Flatten -> Dense`), penghitung Confusion Matrix NumPy, dan grafik siap pakai.
"""
        )
    )
    cells.append(
        code(
            """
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
    rows, imgs, ys = [], [], []
    for idx, cls in enumerate(CLASS_NAMES):
        for p in sorted((DATA_DIR / cls).rglob("*.jpg"))[:10]:
            rows.append({"file": str(p.relative_to(DATA_DIR)), "kelas": cls, "kondisi": "polos", "sesi_foto": f"s_{idx}", "sha256": p.name})
            imgs.append(buka_foto_224(p))
            ys.append(idx)
    return pd.DataFrame(rows), np.stack(imgs, axis=0), np.array(ys, dtype=np.int32)

def buat_group_split_resmi(df):
    df_sp = df.copy()
    sesi_list = sorted(df_sp["sesi_foto"].unique())
    n_tot = len(df_sp)
    if len(sesi_list) < 6:
        rng = np.random.default_rng(SEED)
        sh = list(sesi_list); rng.shuffle(sh)
        m = {s: ("val" if i == 0 else ("test" if i == 1 else "train")) for i, s in enumerate(sh)}
        df_sp["split"] = df_sp["sesi_foto"].map(m)
        return df_sp
    rng = np.random.default_rng(SEED)
    g_dist = np.array([(df_sp["kelas"] == c).sum() / n_tot for c in CLASS_NAMES], dtype=float)
    g_pol = float((df_sp["kondisi"] == "polos").mean())
    sesi_p = [s for s in sesi_list if (df_sp.loc[df_sp["sesi_foto"] == s, "kondisi"] == "polos").any()]
    sesi_r = [s for s in sesi_list if (df_sp.loc[df_sp["sesi_foto"] == s, "kondisi"] == "ramai").any()]
    best_map, best_err = {}, float("inf")
    for _ in range(1500):
        sp_p, sp_r = list(sesi_p), list(sesi_r)
        rng.shuffle(sp_p); rng.shuffle(sp_r)
        m = {s: "train" for s in sesi_list}
        m[sp_p[0]], m[sp_p[1]] = "val", "test"
        if len(sp_r) >= 3:
            m[sp_r[0]], m[sp_r[1]] = "val", "test"
        sps = df_sp["sesi_foto"].map(m)
        c_tr, c_va, c_te = int((sps == "train").sum()), int((sps == "val").sum()), int((sps == "test").sum())
        if c_tr < int(0.50 * n_tot) or min(c_va, c_te) < int(0.15 * n_tot):
            continue
        ok = True
        for sp_k in ("train", "val", "test"):
            sub = df_sp[sps == sp_k]
            if sub["kelas"].nunique() < len(CLASS_NAMES) or sub["kondisi"].nunique() < 2:
                ok = False; break
        if not ok:
            continue
        err = abs(c_tr / n_tot - 0.60) * 1.5 + abs(c_va / n_tot - 0.20) + abs(c_te / n_tot - 0.20)
        for sp_k in ("train", "val", "test"):
            sub = df_sp[sps == sp_k]
            dist = np.array([(sub["kelas"] == c).sum() / len(sub) for c in CLASS_NAMES], dtype=float)
            err += float(np.abs(dist - g_dist).sum()) * 1.5 + abs(float((sub["kondisi"] == "polos").mean()) - g_pol) * 0.4
        if err < best_err:
            best_err, best_map = err, m
    df_sp["split"] = df_sp["sesi_foto"].map(best_map)
    return df_sp

def bangun_cnn(filters=(32, 64, 128), dense_u=64, dropout=0.0, use_gap=True, name="CNN"):
    inp = tf.keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
    x = tf.keras.layers.Resizing(96, 96)(inp)
    x = tf.keras.layers.Rescaling(1.0 / 255.0)(x)
    for f in filters:
        x = tf.keras.layers.Conv2D(f, 3, padding="same", activation="relu")(x)
        x = tf.keras.layers.MaxPooling2D(2)(x)
    x = tf.keras.layers.GlobalAveragePooling2D()(x) if use_gap else tf.keras.layers.Flatten()(x)
    if dropout > 0:
        x = tf.keras.layers.Dropout(dropout)(x)
    x = tf.keras.layers.Dense(dense_u, activation="relu")(x)
    out = tf.keras.layers.Dense(len(CLASS_NAMES), activation="softmax")(x)
    return tf.keras.Model(inp, out, name=name)

def hitung_confusion_matrix(y_true, y_pred, n_cls=5):
    cm = np.zeros((n_cls, n_cls), dtype=np.int32)
    for t, p in zip(y_true, y_pred):
        cm[int(t), int(p)] += 1
    return cm

def ringkas_metrik_cm(cm):
    tot = int(cm.sum())
    acc = float(np.trace(cm)) / tot if tot > 0 else 0.0
    rows = []
    for i, c in enumerate(CLASS_NAMES):
        tp = int(cm[i, i])
        fp = int(cm[:, i].sum() - tp)
        fn = int(cm[i, :].sum() - tp)
        p = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        r = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * p * r / (p + r)) if (p + r) > 0 else 0.0
        rows.append({"kelas": c, "support": int(cm[i, :].sum()), "tp": tp, "fp": fp, "fn": fn,
                     "precision": round(p * 100, 1), "recall": round(r * 100, 1), "f1_score": round(f1 * 100, 1)})
    df_r = pd.DataFrame(rows)
    return acc * 100.0, df_r

def tampilkan_kandidat_model(df_cand):
    fig, ax = plt.subplots(figsize=(8.0, 3.0))
    cols = ["#EA4335", "#FBBC04", "#4285F4", "#34A853", "#8E24AA"][:len(df_cand)]
    bars = ax.bar(df_cand["nama"], df_cand["size_mb"], color=cols, edgecolor="#202124")
    ax.set_ylabel("Ukuran Bobot (MB)")
    ax.set_title("Perbandingan Ukuran & Parameters 5 Variasi CNN Biasa")
    ax.grid(axis="y", ls="--", alpha=0.35)
    for b, row in zip(bars, df_cand.to_dict("records")):
        ax.text(b.get_x() + b.get_width()/2, b.get_height() + 0.7, f"{row['size_mb']:.2f} MB", ha="center", fontsize=8.5, fontweight="bold")
    ax.set_ylim(0, max(df_cand["size_mb"]) * 1.24)
    plt.tight_layout(); plt.show()

def tampilkan_distribusi_split(df_sp):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.1))
    x = np.arange(len(CLASS_NAMES)); w = 0.25
    for idx, (sp_k, col) in enumerate([("train", "#4285F4"), ("val", "#FBBC04"), ("test", "#34A853")]):
        cnt = [int(((df_sp["split"] == sp_k) & (df_sp["kelas"] == c)).sum()) for c in CLASS_NAMES]
        ax1.bar(x + (idx - 1) * w, cnt, width=w, color=col, label=sp_k.title())
    ax1.set_xticks(x); ax1.set_xticklabels([c.title() for c in CLASS_NAMES])
    ax1.set_title("Sebaran Kelas per Split"); ax1.legend(); ax1.grid(axis="y", ls="--", alpha=0.35)
    sp_n = ["train", "val", "test"]
    p_c = [int(((df_sp["split"] == k) & (df_sp["kondisi"] == "polos")).sum()) for k in sp_n]
    r_c = [int(((df_sp["split"] == k) & (df_sp["kondisi"] == "ramai")).sum()) for k in sp_n]
    ax2.bar(["Train", "Val", "Test"], p_c, color="#A8DAB5", label="Polos")
    ax2.bar(["Train", "Val", "Test"], r_c, bottom=p_c, color="#F6AEA9", label="Ramai")
    ax2.set_title("Polos vs Ramai di Tiap Split"); ax2.legend(); ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout(); plt.show()

def tampilkan_kurva_training(h_kcl, h_gap, h_flat, h_rks):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.1))
    ax1.plot(h_kcl.history["val_loss"], "-o", ms=3.5, color="#EA4335", label="CNN Kecil Val")
    ax1.plot(h_gap.history["val_loss"], "-s", ms=3.5, color="#4285F4", label="CNN Sedang GAP Val")
    ax1.plot(h_flat.history["val_loss"], "-^", ms=4, color="#137333", lw=2, label="CNN Flatten Val")
    ax1.plot(h_rks.history["train_loss"] if "train_loss" in h_rks.history else h_rks.history["loss"], "--d", ms=3, color="#8E24AA", label="CNN Raksasa Train")
    ax1.set_title("Loss Kandidat CNN"); ax1.set_xlabel("Epoch"); ax1.legend(fontsize=8); ax1.grid(ls="--", alpha=0.35)
    ax2.plot([v * 100 for v in h_kcl.history["val_accuracy"]], "-o", ms=3.5, color="#EA4335", label="CNN Kecil Val")
    ax2.plot([v * 100 for v in h_gap.history["val_accuracy"]], "-s", ms=3.5, color="#4285F4", label="CNN Sedang GAP Val")
    ax2.plot([v * 100 for v in h_flat.history["val_accuracy"]], "-^", ms=4, color="#137333", lw=2, label="CNN Flatten Val")
    ax2.plot([v * 100 for v in h_rks.history["val_accuracy"]], ":d", ms=3.5, color="#8E24AA", label="CNN Raksasa Val")
    ax2.set_title("Validation Accuracy (%)"); ax2.set_xlabel("Epoch"); ax2.legend(fontsize=8); ax2.grid(ls="--", alpha=0.35)
    plt.tight_layout(); plt.show()

def tampilkan_confusion_matrix(cm):
    fig, ax = plt.subplots(figsize=(5.0, 4.0))
    ax.imshow(cm, cmap="Blues", vmin=0)
    lbls = [c.title() for c in CLASS_NAMES]
    ax.set_xticks(range(len(lbls))); ax.set_xticklabels(lbls, rotation=20)
    ax.set_yticks(range(len(lbls))); ax.set_yticklabels(lbls)
    ax.set_xlabel("Prediksi Model"); ax.set_ylabel("Label Asli")
    ax.set_title("Confusion Matrix Test Set")
    th = cm.max() * 0.55 if cm.max() > 0 else 1
    for r in range(len(lbls)):
        for c in range(len(lbls)):
            ax.text(c, r, str(int(cm[r, c])), ha="center", va="center", fontweight="bold", color="white" if cm[r, c] >= th else "#202124")
    plt.tight_layout(); plt.show()

def tampilkan_laporan_prf1(df_r):
    fig, ax = plt.subplots(figsize=(7.8, 3.0))
    x = np.arange(len(df_r)); w = 0.25
    ax.bar(x - w, df_r["precision"], width=w, color="#4285F4", label="Precision (%)")
    ax.bar(x, df_r["recall"], width=w, color="#FBBC04", label="Recall (%)")
    ax.bar(x + w, df_r["f1_score"], width=w, color="#34A853", label="F1-Score (%)")
    ax.set_xticks(x); ax.set_xticklabels([c.title() for c in df_r["kelas"]])
    ax.set_ylim(0, 115); ax.set_title("Precision, Recall & F1-Score per Karakter (Test Set)")
    ax.legend(ncol=3); ax.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout(); plt.show()

def tampilkan_polos_vs_ramai(acc_p, f1_p, acc_r, f1_r):
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    x = np.arange(2); w = 0.32
    ax.bar(x - w/2, [acc_p, f1_p], width=w, color="#34A853", label="Polos")
    ax.bar(x + w/2, [acc_r, f1_r], width=w, color="#EA4335", label="Ramai")
    ax.set_xticks(x); ax.set_xticklabels(["Accuracy (%)", "Macro F1 (%)"])
    ax.set_ylim(0, 115); ax.set_title("Evaluasi Kondisi Polos vs Ramai pada Test Set")
    ax.legend(); ax.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout(); plt.show()

df_meta, imgs_all, y_all = muat_dataset_frozen()
print(f"✅ Dataset Frozen dimuat: {len(df_meta)} foto ({len(CLASS_NAMES)} kelas)")
"""
        )
    )

    # =========================================================================
    # LANGKAH 1 · INSPECT PARAMETERS 5 KANDIDAT CNN (Sesuai Slide 41)
    # =========================================================================
    cells.append(
        md(
            """## Langkah 1 (Sesuai Slide 42): Inspect Parameters 5 Variasi CNN Biasa
Sebelum melatih model apa pun, periksa bagaimana **Hyperparameter arsitektur** (jumlah blok/filter, `GAP` vs `Flatten`, dan unit `Dense`) mengubah jumlah **Parameters** dan ukuran **MB** CNN!
"""
        )
    )
    cells.append(
        code(
            """
# Bangun variasi CNN dasar: Kecil (2 blok GAP), Sedang (3 blok GAP), & Raksasa (Flatten Dense 512)
cnn_kecil   = bangun_cnn(filters=(16, 32), dense_u=16, dropout=0.0, use_gap=True,  name="CNN_Kecil")
cnn_bad_lr  = bangun_cnn(filters=(32, 64, 128), dense_u=64, dropout=0.3, use_gap=True, name="CNN_Sedang_LR1e2")
cnn_gap     = bangun_cnn(filters=(32, 64, 128), dense_u=64, dropout=0.3, use_gap=True, name="CNN_Sedang_GAP")
cnn_raksasa = bangun_cnn(filters=(32, 64, 128), dense_u=512, dropout=0.0, use_gap=False, name="CNN_Raksasa")

print("Total params CNN Kecil :", f"{cnn_kecil.count_params():,}")
print("Total params CNN GAP   :", f"{cnn_gap.count_params():,}")
print("Total params Raksasa   :", f"{cnn_raksasa.count_params():,}")
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="# TODO 1: Hitung Estimasi Ukuran Bobot (MB) CNN Sedang GAP",
        instruction_md="Setiap parameter `float32` memakan **4 byte**. Hitung ukuran memori `cnn_gap` dalam satuan Megabyte (`total_params * 4 / (1024 ** 2)`).",
        student_code="""
total_params_gap = cnn_gap.count_params()
# TODO 1: Hitung ukuran MB bobot float32 dari total_params_gap
size_mb_gap = None
assert size_mb_gap is not None and 0.35 < size_mb_gap < 0.45
print(f"Ukuran CNN Sedang GAP: {size_mb_gap:.2f} MB")
""",
        solution_code="""
total_params_gap = cnn_gap.count_params()
# Solusi 1: Hitung ukuran MB bobot float32 dari total_params_gap
size_mb_gap = total_params_gap * 4 / (1024 ** 2)
assert size_mb_gap is not None and 0.35 < size_mb_gap < 0.45
print(f"Ukuran CNN Sedang GAP: {size_mb_gap:.2f} MB")
""",
        hint_code="size_mb_gap = total_params_gap * 4 / (1024 ** 2)",
        hint_label="# TODO 1",
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="# TODO 2: Bangun Kandidat CNN 3 Blok + Flatten (`Dense(128)`) & Cek Params",
        instruction_md="Panggil `bangun_cnn(filters=(32, 64, 128), dense_u=128, dropout=0.0, use_gap=False, name='CNN_Flatten')`, lalu buktikan total parameternya tepat `2.453.317`!",
        student_code="""
# TODO 2: Rakit cnn_flat memakai use_gap=False dan dense_u=128
cnn_flat = None
assert cnn_flat is not None and cnn_flat.count_params() == 2453317
print(f"✅ Total Params CNN Flatten: {cnn_flat.count_params():,} ({cnn_flat.count_params()*4/(1024**2):.2f} MB)")
""",
        solution_code="""
# Solusi 2: Rakit cnn_flat memakai use_gap=False dan dense_u=128
cnn_flat = bangun_cnn(filters=(32, 64, 128), dense_u=128, dropout=0.0, use_gap=False, name="CNN_Flatten")
assert cnn_flat is not None and cnn_flat.count_params() == 2453317
print(f"✅ Total Params CNN Flatten: {cnn_flat.count_params():,} ({cnn_flat.count_params()*4/(1024**2):.2f} MB)")
""",
        hint_code="cnn_flat = bangun_cnn(filters=(32, 64, 128), dense_u=128, dropout=0.0, use_gap=False, name='CNN_Flatten')",
        hint_label="# TODO 2",
    )

    cells.append(
        code(
            """
# Bandingkan ukuran ke-5 variasi CNN secara visual
df_cand = pd.DataFrame([
    {"nama": "CNN Kecil\\n(GAP)", "total_params": cnn_kecil.count_params()},
    {"nama": "CNN Sedang\\n(LR=1e-2)", "total_params": cnn_bad_lr.count_params()},
    {"nama": "CNN Sedang\\n(GAP 1e-3)", "total_params": cnn_gap.count_params()},
    {"nama": "CNN 3 Blok\\n(Flatten)", "total_params": cnn_flat.count_params()},
    {"nama": "CNN Raksasa\\n(Dense 512)", "total_params": cnn_raksasa.count_params()},
])
df_cand["size_mb"] = (df_cand["total_params"] * 4 / (1024 ** 2)).round(2)
display(df_cand)
tampilkan_kandidat_model(df_cand)
"""
        )
    )

    # =========================================================================
    # LANGKAH 2 · STRATIFIED GROUP SPLIT TRAIN/VAL/TEST (Sesuai Slide 42)
    # =========================================================================
    cells.append(
        md(
            """## Langkah 2 (Sesuai Slide 43): Stratified Group Split (`Train / Val / Test`)
Agar tidak ada *Data Leakage*, foto dari satu `sesi_foto` wajib ditempatkan utuh pada satu split saja, sekaligus menjaga kondisi *Polos & Ramai* hadir di Train, Val, dan Test.
"""
        )
    )
    cells.append(
        code(
            """
df_sp = buat_group_split_resmi(df_meta)
print(df_sp.groupby(["split", "kondisi"]).size())
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="# TODO 3: Audit Nol Kebocoran (Hash SHA-256 & Sesi Foto)",
        instruction_md="Hitung jumlah irisan (`&`) pada himpunan `sha256` DAN himpunan `sesi_foto` antara `train`, `val`, dan `test`. Keduanya wajib bernilai `0`!",
        student_code="""
h_tr = set(df_sp.loc[df_sp["split"] == "train", "sha256"])
h_va = set(df_sp.loc[df_sp["split"] == "val", "sha256"])
h_te = set(df_sp.loc[df_sp["split"] == "test", "sha256"])
s_tr = set(df_sp.loc[df_sp["split"] == "train", "sesi_foto"])
s_va = set(df_sp.loc[df_sp["split"] == "val", "sesi_foto"])
s_te = set(df_sp.loc[df_sp["split"] == "test", "sesi_foto"])

# TODO 3: Hitung total irisan duplikat hash dan sesi antar ketiga split
hash_overlap = None
sesi_overlap = None
assert hash_overlap == 0 and sesi_overlap == 0
tampilkan_distribusi_split(df_sp)
""",
        solution_code="""
h_tr = set(df_sp.loc[df_sp["split"] == "train", "sha256"])
h_va = set(df_sp.loc[df_sp["split"] == "val", "sha256"])
h_te = set(df_sp.loc[df_sp["split"] == "test", "sha256"])
s_tr = set(df_sp.loc[df_sp["split"] == "train", "sesi_foto"])
s_va = set(df_sp.loc[df_sp["split"] == "val", "sesi_foto"])
s_te = set(df_sp.loc[df_sp["split"] == "test", "sesi_foto"])

# Solusi 3: Hitung total irisan duplikat hash dan sesi antar ketiga split
hash_overlap = len(h_tr & h_va) + len(h_tr & h_te) + len(h_va & h_te)
sesi_overlap = len(s_tr & s_va) + len(s_tr & s_te) + len(s_va & s_te)
assert hash_overlap == 0 and sesi_overlap == 0
tampilkan_distribusi_split(df_sp)
""",
        hint_code="hash_overlap = len(h_tr & h_va) + len(h_tr & h_te) + len(h_va & h_te)\nsesi_overlap = len(s_tr & s_va) + len(s_tr & s_te) + len(s_va & s_te)",
        hint_label="# TODO 3",
    )

    cells.append(
        code(
            """
# Siapkan tensor x_train, x_val, dan simpan x_test di brankas tertutup dulu!
m_tr = (df_sp["split"] == "train").to_numpy()
m_va = (df_sp["split"] == "val").to_numpy()
m_te = (df_sp["split"] == "test").to_numpy()

x_train, y_train = imgs_all[m_tr], y_all[m_tr]
x_val, y_val = imgs_all[m_va], y_all[m_va]
x_test, y_test = imgs_all[m_te], y_all[m_te]
df_test = df_sp[m_te].reset_index(drop=True)
print(f"Train={len(x_train)} | Val={len(x_val)} | Test Vault={len(x_test)}")
"""
        )
    )

    # =========================================================================
    # LANGKAH 3 · TRAINING + CALLBACKS & SELEKSI VALIDATION (Sesuai Slide 43)
    # =========================================================================
    cells.append(
        md(
            """## Langkah 3 (Sesuai Slide 44): Training dengan Callbacks & Seleksi di Validation
Sekarang kita melatih ke-5 variasi CNN biasa hanya pada `Train` & `Val` (mengadu **Parameters** & **Hyperparameters** `LR`). Ingat: jangan menyentuh `x_test` di langkah ini!
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="# TODO 4: Pasang Callback EarlyStopping Pengaman Overfitting",
        instruction_md="Buat `cb_stop` memakai `tf.keras.callbacks.EarlyStopping` dengan `monitor='val_loss'`, `patience=8`, dan `restore_best_weights=True`.",
        student_code="""
# TODO 4: Buat callback EarlyStopping dengan patience=8 & restore_best_weights=True
cb_stop = None
assert isinstance(cb_stop, tf.keras.callbacks.EarlyStopping)
print("✅ Callback EarlyStopping siap:", cb_stop.monitor, cb_stop.patience)
""",
        solution_code="""
# Solusi 4: Buat callback EarlyStopping dengan patience=8 & restore_best_weights=True
cb_stop = tf.keras.callbacks.EarlyStopping(
    monitor="val_loss", patience=8, restore_best_weights=True
)
assert isinstance(cb_stop, tf.keras.callbacks.EarlyStopping)
print("✅ Callback EarlyStopping siap:", cb_stop.monitor, cb_stop.patience)
""",
        hint_code='cb_stop = tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=8, restore_best_weights=True)',
        hint_label="# TODO 4",
    )

    cells.append(
        code(
            """
# Latih 5 kandidat CNN memakai Train & Val saja (perhatikan perbedaan Hyperparameter LR & Parameters!)
cb_lr = tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=3, min_lr=1e-5)

def latih_cnn(mdl, lr, ep):
    mdl.compile(optimizer=tf.keras.optimizers.Adam(lr), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    h = mdl.fit(x_train, y_train, validation_data=(x_val, y_val), epochs=ep, batch_size=16, callbacks=[cb_stop, cb_lr], verbose=0)
    _, va = mdl.evaluate(x_val, y_val, verbose=0)
    return h, float(va)

h_kcl, va_kcl   = latih_cnn(cnn_kecil,   1e-3, EPOCHS_KECIL)
h_bad, va_bad   = latih_cnn(cnn_bad_lr,  1e-2, EPOCHS_BADLR)
h_gap, va_gap   = latih_cnn(cnn_gap,     1e-3, EPOCHS_GAP)
h_flat, va_flat = latih_cnn(cnn_flat,    1e-3, EPOCHS_FLAT)
h_rks, va_rks   = latih_cnn(cnn_raksasa, 1e-3, EPOCHS_RAKS)

print(f"Val CNN Kecil (5.7K)   : {va_kcl*100:.1f}%")
print(f"Val CNN Sedang LR=1e-2 : {va_bad*100:.1f}%  <-- Hyperparameter terlalu besar!")
print(f"Val CNN Sedang LR=1e-3 : {va_gap*100:.1f}%")
print(f"Val CNN 3 Blok Flatten : {va_flat*100:.1f}%")
print(f"Val CNN Raksasa (9.5M) : {va_rks*100:.1f}%")
tampilkan_kurva_training(h_kcl, h_gap, h_flat, h_rks)
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="# TODO 5: Pilih Model Pemenang Berdasarkan Validation Accuracy",
        instruction_md="Pilih `model_pemenang` dengan `Val Acc` tertinggi dari `kandidat` (bila skor seri, pilih `trainable_params` paling kecil).",
        student_code="""
# TODO 5: Tetapkan model_pemenang dari perbandingan 5 variasi CNN di Validation Set
kandidat = [
    (cnn_kecil, va_kcl), (cnn_bad_lr, va_bad), (cnn_gap, va_gap),
    (cnn_flat, va_flat), (cnn_raksasa, va_rks),
]
model_pemenang = None
assert model_pemenang in [m for m, _ in kandidat]
print("🏆 Model pemenang Validation:", model_pemenang.name)
""",
        solution_code="""
# Solusi 5: Tetapkan model_pemenang dari perbandingan 5 variasi CNN di Validation Set
kandidat = [
    (cnn_kecil, va_kcl), (cnn_bad_lr, va_bad), (cnn_gap, va_gap),
    (cnn_flat, va_flat), (cnn_raksasa, va_rks),
]
model_pemenang = max(kandidat, key=lambda x: (round(x[1], 4), -x[0].count_params()))[0]
assert model_pemenang in [m for m, _ in kandidat]
print("🏆 Model pemenang Validation:", model_pemenang.name)
""",
        hint_code="model_pemenang = max(kandidat, key=lambda x: (round(x[1], 4), -x[0].count_params()))[0]",
        hint_label="# TODO 5",
    )

    # =========================================================================
    # LANGKAH 4 · BUKA TEST VAULT 1x & CONFUSION MATRIX (Sesuai Slide 44)
    # =========================================================================
    cells.append(
        md(
            """## Langkah 4 (Sesuai Slide 45): Buka Test Vault 1× & Confusion Matrix
Model terbaik sudah terpilih lewat Validation Set. Sekarang saatnya **membuka brankas `x_test` satu kali saja** dan menggambar *Confusion Matrix 5×5*.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="# TODO 6: Prediksi Test Set 1× & Hitung Confusion Matrix 5×5",
        instruction_md="Ambil indeks kelas dengan probabilitas tertinggi (`np.argmax(probs_test, axis=1)`) lalu panggil `hitung_confusion_matrix(y_test, y_pred, len(CLASS_NAMES))`.",
        student_code="""
probs_test = model_pemenang.predict(x_test, verbose=0)
# TODO 6: Ubah probabilitas Softmax jadi label prediksi (y_pred) & hitung cm 5x5
y_pred = None
cm = None
assert cm is not None and cm.shape == (len(CLASS_NAMES), len(CLASS_NAMES)) and cm.sum() == len(y_test)
tampilkan_confusion_matrix(cm)
""",
        solution_code="""
probs_test = model_pemenang.predict(x_test, verbose=0)
# Solusi 6: Ubah probabilitas Softmax jadi label prediksi (y_pred) & hitung cm 5x5
y_pred = np.argmax(probs_test, axis=1)
cm = hitung_confusion_matrix(y_test, y_pred, len(CLASS_NAMES))
assert cm is not None and cm.shape == (len(CLASS_NAMES), len(CLASS_NAMES)) and cm.sum() == len(y_test)
tampilkan_confusion_matrix(cm)
""",
        hint_code="y_pred = np.argmax(probs_test, axis=1)\ncm = hitung_confusion_matrix(y_test, y_pred, len(CLASS_NAMES))",
        hint_label="# TODO 6",
    )

    # =========================================================================
    # LANGKAH 5 · PRECISION, RECALL, F1 PER KELAS (Sesuai Slide 45)
    # =========================================================================
    cells.append(
        md(
            """## Langkah 5 (Sesuai Slide 46): Hitung Accuracy, Precision, Recall & F1-Score
Cocokkan perhitungan manual `TP / (TP + FP)` (Precision), `TP / (TP + FN)` (Recall), dan harmoni `F1-Score` untuk karakter **Christoph** dengan tabel lengkap 5 kelas.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="# TODO 7: Hitung Precision, Recall & F1-Score Christoph dari Matrix",
        instruction_md="Menggunakan `tp`, `fp`, dan `fn` milik **Christoph**, hitung `p_chr`, `r_chr`, dan `f1_chr` (gunakan guard pembagian 0 jika penyebut 0).",
        student_code="""
idx_chr = CLASS_NAMES.index("christoph")
tp = int(cm[idx_chr, idx_chr])
fp = int(cm[:, idx_chr].sum() - tp)
fn = int(cm[idx_chr, :].sum() - tp)

# TODO 7: Hitung p_chr, r_chr, dan f1_chr (rentang 0.0 s.d. 1.0)
p_chr = None
r_chr = None
f1_chr = None
assert 0.0 <= p_chr <= 1.0 and 0.0 <= r_chr <= 1.0 and 0.0 <= f1_chr <= 1.0

test_acc, df_report = ringkas_metrik_cm(cm)
print(f"Christoph -> TP={tp}, FP={fp}, FN={fn} | P={p_chr*100:.1f}%, R={r_chr*100:.1f}%, F1={f1_chr*100:.1f}%")
print(f"Test Accuracy: {test_acc:.1f}% | Macro F1: {df_report['f1_score'].mean():.1f}%")
display(df_report)
tampilkan_laporan_prf1(df_report)
""",
        solution_code="""
idx_chr = CLASS_NAMES.index("christoph")
tp = int(cm[idx_chr, idx_chr])
fp = int(cm[:, idx_chr].sum() - tp)
fn = int(cm[idx_chr, :].sum() - tp)

# Solusi 7: Hitung p_chr, r_chr, dan f1_chr (rentang 0.0 s.d. 1.0)
p_chr = tp / (tp + fp) if (tp + fp) > 0 else 0.0
r_chr = tp / (tp + fn) if (tp + fn) > 0 else 0.0
f1_chr = (2 * p_chr * r_chr / (p_chr + r_chr)) if (p_chr + r_chr) > 0 else 0.0
assert 0.0 <= p_chr <= 1.0 and 0.0 <= r_chr <= 1.0 and 0.0 <= f1_chr <= 1.0

test_acc, df_report = ringkas_metrik_cm(cm)
print(f"Christoph -> TP={tp}, FP={fp}, FN={fn} | P={p_chr*100:.1f}%, R={r_chr*100:.1f}%, F1={f1_chr*100:.1f}%")
print(f"Test Accuracy: {test_acc:.1f}% | Macro F1: {df_report['f1_score'].mean():.1f}%")
display(df_report)
tampilkan_laporan_prf1(df_report)
""",
        hint_code="p_chr = tp / (tp + fp) if (tp + fp) > 0 else 0.0\nr_chr = tp / (tp + fn) if (tp + fn) > 0 else 0.0\nf1_chr = (2 * p_chr * r_chr / (p_chr + r_chr)) if (p_chr + r_chr) > 0 else 0.0",
        hint_label="# TODO 7",
    )

    # =========================================================================
    # LANGKAH 6 · AUDIT POLOS VS RAMAI & EKSPOR CSV (Sesuai Slide 46)
    # =========================================================================
    cells.append(
        md(
            """## Langkah 6 (Sesuai Slide 47): Audit Kondisi Polos vs Ramai & Ekspor CSV
Sekarang pecah Test Set menjadi dua sub-kondisi (`polos` vs `ramai`), simpan laporan per kelas ke `results/p05_eval_report.csv`, lalu tuliskan kesimpulanmu.
"""
        )
    )

    todo_block(
        cells,
        is_solution=is_solution,
        title="# TODO 8: Audit Polos vs Ramai & Simpan `results/p05_eval_report.csv`",
        instruction_md="Hitung `cm_polos` & `cm_ramai` memakai masker kondisi `df_test['kondisi'] == 'polos'` vs `'ramai'`, tampilkan perbandingan visualnya, dan ekspor `df_report` ke `RESULTS_DIR / 'p05_eval_report.csv'`.",
        student_code="""
mask_polos = (df_test["kondisi"] == "polos").to_numpy()
mask_ramai = (df_test["kondisi"] == "ramai").to_numpy()

# TODO 8: Hitung Confusion Matrix Polos vs Ramai & simpan df_report ke CSV
cm_polos = hitung_confusion_matrix(y_test[mask_polos], y_pred[mask_polos], len(CLASS_NAMES)) if mask_polos.any() else cm
cm_ramai = hitung_confusion_matrix(y_test[mask_ramai], y_pred[mask_ramai], len(CLASS_NAMES)) if mask_ramai.any() else cm
acc_p, rep_p = ringkas_metrik_cm(cm_polos)
acc_r, rep_r = ringkas_metrik_cm(cm_ramai)

csv_path = RESULTS_DIR / "p05_eval_report.csv"
# df_report.to_csv(..., index=False)
assert csv_path.exists(), "Simpan dulu df_report ke csv_path!"
print(f"Polos Acc={acc_p:.1f}% (F1={rep_p['f1_score'].mean():.1f}%) | Ramai Acc={acc_r:.1f}% (F1={rep_r['f1_score'].mean():.1f}%)")
tampilkan_polos_vs_ramai(acc_p, rep_p["f1_score"].mean(), acc_r, rep_r["f1_score"].mean())
""",
        solution_code="""
mask_polos = (df_test["kondisi"] == "polos").to_numpy()
mask_ramai = (df_test["kondisi"] == "ramai").to_numpy()

# Solusi 8: Hitung Confusion Matrix Polos vs Ramai & simpan df_report ke CSV
cm_polos = hitung_confusion_matrix(y_test[mask_polos], y_pred[mask_polos], len(CLASS_NAMES)) if mask_polos.any() else cm
cm_ramai = hitung_confusion_matrix(y_test[mask_ramai], y_pred[mask_ramai], len(CLASS_NAMES)) if mask_ramai.any() else cm
acc_p, rep_p = ringkas_metrik_cm(cm_polos)
acc_r, rep_r = ringkas_metrik_cm(cm_ramai)

csv_path = RESULTS_DIR / "p05_eval_report.csv"
df_report.to_csv(csv_path, index=False)
assert csv_path.exists(), "Simpan dulu df_report ke csv_path!"
print(f"Polos Acc={acc_p:.1f}% (F1={rep_p['f1_score'].mean():.1f}%) | Ramai Acc={acc_r:.1f}% (F1={rep_r['f1_score'].mean():.1f}%)")
tampilkan_polos_vs_ramai(acc_p, rep_p["f1_score"].mean(), acc_r, rep_r["f1_score"].mean())
""",
        hint_code="df_report.to_csv(csv_path, index=False)",
        hint_label="# TODO 8",
    )

    cells.append(
        md(
            """### Refleksi Singkat (Calon Bahan Bab Metode & Hasil)
Tuliskan 1 paragraf kesimpulanmu berdasarkan angka yang baru muncul:
1. Konfigurasi CNN apa yang menang saat **Model Selection** di Validation Set dan mengapa (dari sisi **Parameters** & **Hyperparameters** `LR`/`Flatten`)?
2. Berapa **Accuracy** dan **Macro F1-Score** model tersebut pada Test Set?
3. Berapa selisih (*gap*) antara foto **Polos** dan **Ramai**? (Ini yang akan kita perbaiki lewat *Data Pipeline & Augmentation* di **P06**!)
"""
        )
    )

    return cells


def main() -> None:
    res = build_notebook_pair(SESSION, build_cells)
    print("Notebooks P05 terbangun:", res)


if __name__ == "__main__":
    main()
