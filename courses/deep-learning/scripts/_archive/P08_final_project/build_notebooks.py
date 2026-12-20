"""Build complete, production-ready P08 Final Project notebook (`final-code-project.ipynb`).

Architecture (30 crisp, focused cells — 0 TODOs, 100% CNN-only, Google Colab Ready):
- Step 0 (Sel 03–04): Setup Colab/Drive, load `p07-model-results.zip` & `dataset_frozen_final.zip`, load `model_final.keras`.
- Step 1 (Sel 06–08): Systematic Error Analysis (25 errors, Overconfident Errors, Top-8 Gallery, 5-Category Taxonomy).
- Step 2 (Sel 10–12): Real Grad-CAM via `tf.GradientTape` on `conv_4`/`relu_4`, 4-stage anatomy, 40-photo Center vs Border attention audit.
- Step 3 (Sel 14–15): 2×2 Grad-CAM Matrix (Correct/Wrong × Polos/Ramai) & Counterfactual Grad-CAM on Blind Spot classes (Elsa & Sven).
- Step 4 (Sel 17–19): Production Inference Pipeline (`inference_utils.py` anti Training-Serving Skew), Confidence Threshold Trade-off & Latency Benchmark.
- Step 5 (Sel 21–23): Live Inference Demo (custom photo upload option), standalone `app_gradio.py` + `requirements_deploy.txt`, & Colab Gradio Launcher.
- Step 6 (Sel 25–26): End-to-End Artifact-to-Report Map (P06–P08) & `deployment_manifest.json`.
- Step 7 (Sel 28–30): 6-Gate Quality Checklist, End-to-End Mock Defense Summary, & Auto-Download `p08-final-deployment.zip`.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.notebook_builder import code, md, write_notebook  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P08")
OUT_NB_PATH = SESSION.material_dir / "final-code-project.ipynb"


def _project_cover_md() -> str:
    return """# P08 – Final Project: Error Analysis, Grad-CAM & Model Deployment (100% CNN)

<div style="border:1.5px solid #DADCE0; border-radius:12px; overflow:hidden; background:#FFFFFF; color:#202124; margin:6px 0 12px 0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <div style="height:5px; background:linear-gradient(90deg,#4285F4 0%,#4285F4 25%,#EA4335 25%,#EA4335 50%,#FBBC04 50%,#FBBC04 75%,#34A853 75%,#34A853 100%);"></div>
  <div style="padding:16px 18px;">
    <div style="display:inline-block; background:#E6F4EA; color:#137333; font-size:11px; font-weight:700; padding:3px 10px; border-radius:999px; border:1px solid #A8DAB5;">
      FINAL PROJECT &middot; PENDALAMAN CRISP-DM FASE 5 + FASE 6 DEPLOYMENT &middot; 100% CNN
    </div>
    <p style="margin:10px 0 10px 0; font-size:13.5px; color:#202124; line-height:1.5;">
      Penutup resmi trilogi proyek <strong>P06 &rarr; P07 &rarr; P08</strong>. Memakai langsung <code>p07-model-results.zip</code> (<code>model_final.keras</code> + <code>04_test_predictions.csv</code>) dan <code>dataset_frozen_final.zip</code> untuk membedah <strong>Error Analysis</strong>, memvisualisasikan fokus CNN lewat <strong>Grad-CAM</strong> beserta batasannya, hingga membangun <strong>Inference Pipeline &amp; Aplikasi Web Gradio</strong> siap pakai!
    </p>
    <div style="background:#E8F0FE; border:1px solid #C6DAFC; border-left:4px solid #4285F4; border-radius:7px; padding:8px 12px; font-size:12.5px; color:#202124;">
      <strong>Cara Menjalankan di Google Colab:</strong> Klik <strong><em>Runtime &rarr; Run all</em></strong>, unggah <code>p07-model-results.zip</code> &amp; <code>dataset_frozen_final.zip</code> di <strong>Sel 04</strong> (atau centang <code>USE_GOOGLE_DRIVE</code>), lalu <code>p08-final-deployment.zip</code> akan <strong>otomatis terunduh</strong> di <strong>Sel 30</strong>! Untuk membuka link demo web Gradio, centang <code>LAUNCH_GRADIO = True</code> di <strong>Sel 23</strong>.
    </div>
  </div>
</div>

### Struktur Pipeline Proyek (`Step 0 → Step 7` · 30 Sel)

| Tahap | Sel | Apa yang Dilakukan | Buat Apa | Output Utama |
|---|---|---|---|---|
| **Step 0 · Setup** | `03–04` | Siapkan Colab/Drive, ekstrak zip P06 &amp; P07, muat `model_final.keras` | Memastikan input sinkron tanpa melatih ulang | `model_final`, `df_preds`, `LAST_CONV` |
| **Step 1 · Error Analysis** | `06–08` | Audit 25 error, *Overconfident Errors*, galeri Top-8, taksonomi 5 kategori | Memahami pola &amp; penyebab kesalahan model | `05_error_analysis.csv` &amp; grafik |
| **Step 2 · Mesin Grad-CAM** | `10–12` | Bangun `GradientTape` Grad-CAM, anatomi 4 tahap, audit fokus 40 foto | Melihat area piksel paling berpengaruh | `05_gradcam_attention.csv` &amp; anatomi |
| **Step 3 · Bedah Visual** | `14–15` | Matriks 2&times;2 (Benar/Salah &times; Polos/Ramai) &amp; *Counterfactual* Blind Spot | Menguji hipotesis P07 &amp; mencatat batasan | `05_gradcam_matrix_2x2.png` &amp; blindspot |
| **Step 4 · Inference (Fase 6)** | `17–19` | Tulis `inference_utils.py`, cek 0 skew, kurva Threshold &amp; benchmark `ms` | Pipeline produksi + pengaman "Ragu-Ragu" | `inference_utils.py` &amp; `06_deployment_benchmark.json` |
| **Step 5 · Demo &amp; Gradio** | `21–23` | Uji foto baru (+upload HP opsional), ekspor `app_gradio.py` &amp; launcher | Demo aplikasi nyata &amp; siap deploy web | `app_gradio.py` &amp; `requirements_deploy.txt` |
| **Step 6 · Laporan &amp; Manifest** | `25–26` | Pemetaan artefak P06–P08 ke bab laporan &amp; `deployment_manifest.json` | Bahan persiapan laporan &amp; *Mock Defense* | `06_report_artifact_map.csv` &amp; manifest |
| **Step 7 · Verifikasi &amp; Zip** | `28–30` | Cek 6 syarat kelulusan, ringkasan *Mock Defense*, &amp; auto-download zip | Paket final lengkap siap arsip &amp; deploy | `p08-final-deployment.zip` |
"""


def _step_card(
    *,
    heading: str,
    phase: str,
    color: str,
    tint: str,
    what: str,
    why_out: str,
) -> str:
    return f"""---
## {heading}

<div style="border:1.5px solid {color}; border-radius:10px; overflow:hidden; background:#FFFFFF; color:#202124; margin:4px 0 8px 0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;">
  <div style="background:{tint}; padding:6px 12px; border-bottom:1px solid {color}; font-size:11px; font-weight:800; color:{color}; letter-spacing:0.03em;">
    {phase}
  </div>
  <table style="width:100%; table-layout:fixed; border-collapse:collapse; font-size:12.5px;">
    <tr>
      <td style="width:50%; padding:9px 12px; border-right:1px solid #E0E3E7; vertical-align:top; color:#202124; word-break:break-word; overflow-wrap:anywhere;">
        <strong style="color:{color};">Apa Ini:</strong> {what}
      </td>
      <td style="width:50%; padding:9px 12px; vertical-align:top; color:#202124; word-break:break-word; overflow-wrap:anywhere;">
        <strong style="color:#137333;">Buat Apa &amp; Output:</strong> {why_out}
      </td>
    </tr>
  </table>
</div>
"""


def build_project_cells() -> list:
    cells = []

    # =========================================================================
    # SEL 01 · PROJECT HEADER & PIPELINE TABLE
    # =========================================================================
    cells.append(md(_project_cover_md()))

    # =========================================================================
    # SEL 02–04 · STEP 0 SETUP & INPUT DARI P06 + P07
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 0 · Setup Lingkungan & Muat Input P06 + P07",
                phase="PERSIAPAN FINAL PROJECT · PLUG-AND-PLAY DARI P06 & P07",
                color="#1A73E8",
                tint="#E8F0FE",
                what="Memuat TensorFlow/Keras, mengunci <code>SEED=42</code>, lalu mengekstrak <code>p07-model-results.zip</code> (model + prediksi) &amp; <code>dataset_frozen_final.zip</code> (foto uji 512&times;512) dari Colab atau Google Drive.",
                why_out="Menyiapkan <code>model_final.keras</code>, <code>model_card.json</code>, <code>04_test_predictions.csv</code>, dan 40 foto uji tanpa perlu melatih ulang CNN.",
            )
        )
    )
    cells.append(
        code(
            """# @title [0.1] Setup Google Colab, Library, SEED=42 & Cek Perangkat
import json
import os
import random
import shutil
import subprocess
import sys
import time
import zipfile
from pathlib import Path

os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")

try:
    import google.colab  # type: ignore
    IN_COLAB = True
except ImportError:
    IN_COLAB = False

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from PIL import Image, ImageOps

SEED = 42
SMOKE_TEST = os.environ.get("SMOKE_TEST", "0") == "1"
random.seed(SEED)
np.random.seed(SEED)
tf.keras.utils.set_random_seed(SEED)

gpus = tf.config.list_physical_devices("GPU")
DEVICE_NAME = f"GPU ({len(gpus)}x)" if gpus else "CPU"
print(f"Lingkungan : {'Google Colab' if IN_COLAB else 'Lokal'} | Perangkat: {DEVICE_NAME}")
print(f"TensorFlow : {tf.__version__} | NumPy: {np.__version__} | SEED={SEED} | SMOKE_TEST={SMOKE_TEST}")
"""
        )
    )
    cells.append(
        code(
            """# @title [0.2] Upload / Deteksi Input P07 & P06 (Colab & Google Drive) & Muat model_final.keras
USE_GOOGLE_DRIVE = False  # @param {type:"boolean"}
DRIVE_FOLDER = "/content/drive/MyDrive/HaloTech_Frozen"  # @param {type:"string"}

CWD = Path.cwd().resolve()
COURSE_DIR = CWD
for cand in [CWD, CWD.parent, CWD.parent.parent, CWD.parent.parent.parent]:
    if (cand / "materials" / "P07 Half-Project 2").exists():
        COURSE_DIR = cand
        break
    if (cand / "courses" / "deep-learning" / "materials" / "P07 Half-Project 2").exists():
        COURSE_DIR = cand / "courses" / "deep-learning"
        break

P06_DIR = COURSE_DIR / "materials" / "P06 Half-Project"
P07_DIR = COURSE_DIR / "materials" / "P07 Half-Project 2"
P08_DIR = COURSE_DIR / "materials" / "P08 Final Project"
DRIVE_DIR = None


def _extract_if_needed(zip_path: Path, target_dir: Path) -> None:
    stamp_file = target_dir / ".zip_stamp.json"
    cur_stamp = {"name": zip_path.name, "size": zip_path.stat().st_size, "mtime": int(zip_path.stat().st_mtime)}
    old_stamp = json.loads(stamp_file.read_text(encoding="utf-8")) if stamp_file.exists() else None
    if old_stamp != cur_stamp:
        if target_dir.exists():
            shutil.rmtree(target_dir)
        target_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path, "r") as zf:
            for m in zf.infolist():
                if not m.filename.startswith("__MACOSX"):
                    zf.extract(m, target_dir)
        stamp_file.write_text(json.dumps(cur_stamp), encoding="utf-8")


if IN_COLAB:
    WORK_DIR = Path("/content/p08_final_project")
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    search_dirs = [Path("/content"), WORK_DIR, CWD]
    if USE_GOOGLE_DRIVE:
        from google.colab import drive  # type: ignore
        drive.mount("/content/drive")
        DRIVE_DIR = Path(DRIVE_FOLDER)
        DRIVE_DIR.mkdir(parents=True, exist_ok=True)
        search_dirs.insert(0, DRIVE_DIR)

    all_zips = [p for d_s in search_dirs if d_s.exists() for p in sorted(d_s.glob("*.zip"))]
    p07_zips = [p for p in all_zips if "p07" in p.name.lower() and "result" in p.name.lower()]
    ds_zips = [p for p in all_zips if "final" in p.name.lower() and ("frozen" in p.name.lower() or "dataset" in p.name.lower()) and "p08" not in p.name.lower()]

    if not p07_zips:
        from google.colab import files  # type: ignore
        print("[COLAB] Unggah file p07-model-results.zip (output P07):")
        up1 = files.upload()
        z1 = [k for k in up1.keys() if k.lower().endswith(".zip")]
        assert z1, "File p07-model-results.zip wajib diunggah!"
        p07_zips = [(CWD / z1[0]) if (CWD / z1[0]).exists() else (Path("/content") / z1[0])]
    if not ds_zips:
        from google.colab import files  # type: ignore
        print("[COLAB] Unggah file dataset_frozen_final.zip (output P06):")
        up2 = files.upload()
        z2 = [k for k in up2.keys() if k.lower().endswith(".zip")]
        assert z2, "File dataset_frozen_final.zip wajib diunggah!"
        ds_zips = [(CWD / z2[0]) if (CWD / z2[0]).exists() else (Path("/content") / z2[0])]

    P07_ZIP, DS_ZIP = p07_zips[0], ds_zips[0]
else:
    env_work = os.environ.get("P08_WORK_DIR")
    WORK_DIR = Path(env_work) if env_work else ((P08_DIR / "workspace") if P08_DIR.exists() else CWD)
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    P07_ZIP = next((p for p in [
        WORK_DIR / "p07-model-results.zip",
        P07_DIR / "workspace" / "p07-model-results.zip",
        CWD / "p07-model-results.zip",
    ] if p.exists()), None)
    DS_ZIP = next((p for p in [
        WORK_DIR / "dataset_frozen_final.zip",
        P07_DIR / "workspace" / "dataset_frozen_final.zip",
        P06_DIR / "workspace" / "dataset_frozen_final.zip",
        CWD / "dataset_frozen_final.zip",
    ] if p.exists()), None)

if P07_ZIP is not None and P07_ZIP.exists():
    _extract_if_needed(P07_ZIP, WORK_DIR / "input_p07")
    cards = list((WORK_DIR / "input_p07").rglob("model_card.json"))
    assert cards, "model_card.json tidak ditemukan di dalam p07-model-results.zip!"
    P07_RES_DIR = cards[0].parent
else:
    P07_RES_DIR = P07_DIR / "workspace" / "p07-model-results"
    assert (P07_RES_DIR / "model_card.json").exists(), "Tidak ditemukan hasil P07!"

if DS_ZIP is not None and DS_ZIP.exists():
    _extract_if_needed(DS_ZIP, WORK_DIR / "input_dataset")
    mans = list((WORK_DIR / "input_dataset").rglob("ready_to_train.json"))
    assert mans, "ready_to_train.json tidak ditemukan di dalam dataset_frozen_final.zip!"
    DATA_DIR = mans[0].parent
else:
    DATA_DIR = P06_DIR / "workspace" / "dataset-final"
    assert (DATA_DIR / "ready_to_train.json").exists(), "Tidak ditemukan dataset-final!"

DEPLOY_DIR = WORK_DIR / "p08-final-deployment"
FIGS_DIR = DEPLOY_DIR / "figures"
GRADCAM_DIR = DEPLOY_DIR / "gradcam_40"
FIGS_DIR.mkdir(parents=True, exist_ok=True)
GRADCAM_DIR.mkdir(parents=True, exist_ok=True)

MODEL_CARD = json.loads((P07_RES_DIR / "model_card.json").read_text(encoding="utf-8"))
EVAL_REPORT = json.loads((P07_RES_DIR / "04_eval_report.json").read_text(encoding="utf-8"))
MANIFEST = json.loads((DATA_DIR / "ready_to_train.json").read_text(encoding="utf-8"))
df_preds = pd.read_csv(P07_RES_DIR / "04_test_predictions.csv")

CLASS_NAMES = list(MODEL_CARD["classes"])
CLS_LABELS = [c.title() for c in CLASS_NAMES]
IMG_SIZE = int(MODEL_CARD["input_spec"]["shape"][0])
PAD_COLOR = tuple(MANIFEST.get("processing", {}).get("pad_color_rgb", [215, 215, 215]))
LAST_CONV_LAYER = str(MODEL_CARD.get("last_conv_layer", "conv_4"))
LAST_CONV_ACT = str(MODEL_CARD.get("last_conv_activation", "relu_4"))

MODEL_PATH = P07_RES_DIR / MODEL_CARD["model_file"]
model_final = tf.keras.models.load_model(MODEL_PATH, compile=False)
MODEL_SIZE_MB = round(MODEL_PATH.stat().st_size / (1024 * 1024), 2)

print(f"[PASS] Model dimuat  : {MODEL_CARD['model_name']} ({MODEL_SIZE_MB} MB | {model_final.count_params():,} params)")
print(f"[PASS] Target GradCAM: conv='{LAST_CONV_LAYER}' | act='{LAST_CONV_ACT}'")
print(f"[PASS] Data Test     : {len(df_preds)} prediksi siap diaudit | IMG_SIZE={IMG_SIZE} | PAD={PAD_COLOR}")
"""
        )
    )

    # =========================================================================
    # SEL 05–08 · STEP 1 ERROR ANALYSIS SISTEMATIS (PENDALAMAN FASE 5)
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 1 · Error Analysis Sistematis (Pendalaman CRISP-DM Fase 5)",
                phase="PENDALAMAN EVALUATION · MEMBEDAH 25 KESALAHAN & OVERCONFIDENT ERRORS",
                color="#C5221F",
                tint="#FCE8E6",
                what="Memisahkan foto benar vs salah dari <code>04_test_predictions.csv</code>, mengurutkan kasus <strong>Overconfident Error</strong> (salah tapi yakin tertinggi), menampilkan galeri Top-8, dan mengklasifikasikan 5 kategori penyebab error.",
                why_out="Mengubah skor 37.5% menjadi peta kegagalan yang terukur. Output: <code>05_error_analysis.csv</code>, <code>05_error_gallery.png</code>, &amp; <code>05_error_taxonomy.png</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [1.1] Audit Benar vs Salah, Hitung Margin Top-1/Top-2 & Overconfident Errors
prob_cols = [f"prob_{c}" for c in CLASS_NAMES]
probs_mat = df_preds[prob_cols].values.astype(np.float64)

sorted_idx = np.argsort(-probs_mat, axis=1)
top2_ids = sorted_idx[:, 1]
top1_vals = probs_mat[np.arange(len(df_preds)), sorted_idx[:, 0]]
top2_vals = probs_mat[np.arange(len(df_preds)), sorted_idx[:, 1]]

df_audit = df_preds.copy()
df_audit["top2_class"] = [CLASS_NAMES[i] for i in top2_ids]
df_audit["top2_prob"] = np.round(top2_vals, 2)
df_audit["margin_top1_top2"] = np.round(top1_vals - top2_vals, 2)
df_audit["true_class_prob"] = [round(float(probs_mat[i, int(r["true_id"])]), 2) for i, (_, r) in enumerate(df_audit.iterrows())]
df_audit["overconfident_error"] = (~df_audit["correct"]) & (df_audit["confidence"] >= 50.0)

df_err = df_audit[~df_audit["correct"]].sort_values("confidence", ascending=False).reset_index(drop=True)
df_ok = df_audit[df_audit["correct"]].sort_values("confidence", ascending=False).reset_index(drop=True)
n_overconf = int(df_err["overconfident_error"].sum())

print(f"Total Test : {len(df_audit)} foto | Benar: {len(df_ok)} | Salah: {len(df_err)}")
print(f"Overconfident Errors (Salah & Conf >= 50%) : {n_overconf} kasus (prioritas #1 Grad-CAM!)")
print("\\nTop-6 Kesalahan dengan Keyakinan Tertinggi:")
display(df_err[["filename", "kondisi", "true_class", "pred_class", "confidence", "top2_class", "top2_prob", "true_class_prob"]].head(6))
"""
        )
    )
    cells.append(
        code(
            """# @title [1.2] Galeri Top-8 Kesalahan Terparah (Foto + Probabilitas Top-1 vs Top-2)
top8_err = df_err.head(8)
fig, axes = plt.subplots(2, 4, figsize=(13.6, 7.2))
for ax, (_, row) in zip(axes.flat, top8_err.iterrows()):
    im = Image.open(DATA_DIR / row["file_path"]).convert("RGB")
    ax.imshow(im)
    flag = "OVERCONF!" if row["overconfident_error"] else "RAGU"
    col = "#C5221F" if row["overconfident_error"] else "#B06000"
    ax.set_title(
        f"[{flag}] {row['kondisi'].upper()} · {row['filename']}\\n"
        f"Asli: {row['true_class'].title()} ({row['true_class_prob']:.0f}%)\\n"
        f"Pred: {row['pred_class'].title()} ({row['confidence']:.1f}%) | #2 {row['top2_class'].title()} ({row['top2_prob']:.0f}%)",
        fontsize=8.1, fontweight="bold", color=col, pad=5,
    )
    for sp in ax.spines.values():
        sp.set_edgecolor(col); sp.set_linewidth(2.0)
    ax.set_xticks([]); ax.set_yticks([])

fig.suptitle("Top-8 Kesalahan Prediksi Test Set (Diurutkan dari Confidence Tertinggi)", fontweight="bold", fontsize=12.5, y=0.99)
fig.tight_layout()
fig.savefig(FIGS_DIR / "05_error_gallery.png", dpi=180, bbox_inches="tight")
plt.show()
"""
        )
    )
    cells.append(
        code(
            """# @title [1.3] Taksonomi 5 Kategori Penyebab Error & Simpan 05_error_analysis.csv
# Hitung kecerahan & kepadatan tepi cepat untuk setiap foto Test (tanpa dependensi eksternal)
bright_list, edge_list = [], []
for fp in df_audit["file_path"]:
    arr_g = np.asarray(Image.open(DATA_DIR / fp).convert("L"), dtype=np.float32)
    bright_list.append(round(float(arr_g.mean()), 1))
    gx = np.abs(np.diff(arr_g, axis=1))
    gy = np.abs(np.diff(arr_g, axis=0))
    edge_list.append(round(float((gx.mean() + gy.mean()) / 2.0), 2))

df_audit["brightness"] = bright_list
df_audit["edge_strength"] = edge_list
med_bright = float(np.median(df_audit["brightness"]))

blind_classes = {r["class_name"] for r in EVAL_REPORT["overall"]["per_class"] if r["f1"] == 0.0}


def classify_error_cause(r: pd.Series) -> str:
    if bool(r["correct"]):
        return "Prediksi Benar"
    if bool(r["overconfident_error"]) and r["kondisi"] == "ramai":
        return "Latar Ramai + Overconfident"
    if r["true_class"] in blind_classes and r["kondisi"] == "ramai":
        return "Blind Spot di Latar Ramai"
    if r["true_class"] in blind_classes:
        return "Blind Spot (Polos / Sinyal GAP Lemah)"
    if float(r["margin_top1_top2"]) < 10.0:
        return "Margin Tipis / Model Ragu"
    if r["kondisi"] == "ramai" or float(r["brightness"]) < med_bright:
        return "Cahaya Redup / Gangguan Latar"
    return "Kemiripan Warna & Siluet"


df_audit["error_category"] = df_audit.apply(classify_error_cause, axis=1)
df_err_only = df_audit[~df_audit["correct"]].copy()
df_err_only.to_csv(DEPLOY_DIR / "05_error_analysis.csv", index=False)

cat_counts = df_err_only["error_category"].value_counts()
fig, ax = plt.subplots(figsize=(9.5, 4.0))
colors_bar = ["#EA4335", "#FBBC04", "#4285F4", "#E37400", "#5F6368", "#34A853"][:len(cat_counts)]
bars = ax.barh(cat_counts.index[::-1], cat_counts.values[::-1], color=colors_bar[::-1], edgecolor="#202124", lw=0.7)
for b, v in zip(bars, cat_counts.values[::-1]):
    pct = 100.0 * v / len(df_err_only)
    ax.text(v + 0.18, b.get_y() + b.get_height() / 2, f"{v} foto ({pct:.0f}%)", va="center", fontsize=9.5, fontweight="bold")
ax.set_xlim(0, max(cat_counts.values) + 3.2)
ax.set_xlabel("Jumlah Kasus Salah Prediksi (Total = 25 Foto)")
ax.set_title("Taksonomi Kategori Penyebab Kesalahan pada Test Set", fontweight="bold")
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
fig.savefig(FIGS_DIR / "05_error_taxonomy.png", dpi=180, bbox_inches="tight")
plt.show()

print("[PASS] Tersimpan: 05_error_analysis.csv | Ringkasan Kategori:")
for k, v in cat_counts.items():
    print(f"  • {k:38s}: {v:2d} foto ({100.0 * v / len(df_err_only):4.1f}%)")
"""
        )
    )

    # =========================================================================
    # SEL 09–12 · STEP 2 MESIN GRAD-CAM NYATA PADA CONV_4 (PENDALAMAN FASE 5)
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 2 · Mesin Grad-CAM Nyata (Mengintip Fokus CNN)",
                phase="PENDALAMAN EVALUATION · GRADIENT-WEIGHTED CLASS ACTIVATION MAPPING",
                color="#B06000",
                tint="#FEF7E0",
                what="Membangun fungsi <strong>Grad-CAM</strong> memakai <code>tf.GradientTape</code> pada layer fitur konvolusi terakhir (<code>relu_4</code> / <code>conv_4</code>), membedah 4 tahap anatomi pada 1 foto, lalu mengukur fokus <strong>Tengah vs Tepi</strong> pada seluruh 40 foto uji.",
                why_out="Menguji apakah CNN benar-benar fokus ke figurin atau terdistraksi piksel latar. Output: <code>05_gradcam_anatomy.png</code> &amp; <code>05_gradcam_attention.csv</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [2.1] Fungsi Grad-CAM murni TensorFlow + NumPy/PIL (Target: relu_4 / conv_4)
TARGET_LAYER_NAME = LAST_CONV_ACT if any(l.name == LAST_CONV_ACT for l in model_final.layers) else LAST_CONV_LAYER
grad_model = tf.keras.Model(
    inputs=model_final.inputs,
    outputs=[model_final.get_layer(TARGET_LAYER_NAME).output, model_final.output],
)
target_out_shape = tuple(grad_model.output[0].shape[1:])


def compute_gradcam(img_rgb_uint8: np.ndarray, class_idx: int | None = None) -> tuple[np.ndarray, np.ndarray, np.ndarray, int]:
    \"\"\"Hitung peta panas Grad-CAM [0..1], rata-rata feature map mentah, & overlay RGB.\"\"\"
    x = tf.cast(np.expand_dims(img_rgb_uint8, axis=0), tf.float32)
    with tf.GradientTape() as tape:
        conv_out, preds = grad_model(x, training=False)
        if isinstance(preds, (list, tuple)):
            preds = preds[0]
        if class_idx is None:
            class_idx = int(tf.argmax(preds[0]).numpy())
        class_score = preds[:, class_idx]

    grads = tape.gradient(class_score, conv_out)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
    conv_fmap = conv_out[0]
    raw_mean_map = tf.reduce_mean(conv_fmap, axis=-1).numpy()

    heatmap = tf.reduce_sum(conv_fmap * pooled_grads, axis=-1)
    heatmap = tf.maximum(heatmap, 0.0)
    max_val = float(tf.reduce_max(heatmap).numpy())
    hm_small = (heatmap / (max_val + 1e-8)).numpy() if max_val > 1e-10 else np.zeros(conv_fmap.shape[:2], dtype=np.float32)

    hm_pil = Image.fromarray(np.uint8(np.clip(hm_small, 0, 1) * 255)).resize((IMG_SIZE, IMG_SIZE), Image.Resampling.BILINEAR)
    hm_full = np.asarray(hm_pil, dtype=np.float32) / 255.0

    jet_rgb = (matplotlib.colormaps["jet"](hm_full)[..., :3] * 255.0).astype(np.float32)
    overlay = np.clip(0.58 * img_rgb_uint8.astype(np.float32) + 0.42 * jet_rgb, 0, 255).astype(np.uint8)
    return hm_full, raw_mean_map, overlay, int(class_idx)


print(f"[PASS] Mesin Grad-CAM siap | Layer target: '{TARGET_LAYER_NAME}' | Shape fitur: {target_out_shape}")
"""
        )
    )
    cells.append(
        code(
            """# @title [2.2] Anatomi Grad-CAM 4 Tahap pada 1 Foto Nyata Test Set
ex_row = df_ok.iloc[0]
ex_img = np.asarray(Image.open(DATA_DIR / ex_row["file_path"]).convert("RGB"), dtype=np.uint8)
hm_full, raw_fmap, overlay_im, pred_i = compute_gradcam(ex_img, int(ex_row["pred_id"]))

fig, axes = plt.subplots(1, 4, figsize=(13.6, 3.6))
axes[0].imshow(ex_img)
axes[0].set_title(f"1. Input 512x512\\n{ex_row['true_class'].title()} ({ex_row['kondisi']})", fontsize=9.2, fontweight="bold")
axes[1].imshow(raw_fmap, cmap="viridis")
axes[1].set_title(f"2. Feature Map {TARGET_LAYER_NAME}\\n({raw_fmap.shape[0]}x{raw_fmap.shape[1]} spasial)", fontsize=9.2, fontweight="bold")
axes[2].imshow(hm_full, cmap="jet")
axes[2].set_title("3. Heatmap Grad-CAM\\n(Gradien + ReLU)", fontsize=9.2, fontweight="bold")
axes[3].imshow(overlay_im)
axes[3].set_title(f"4. Overlay Final\\nPred: {CLASS_NAMES[pred_i].title()} ({ex_row['confidence']:.1f}%)", fontsize=9.2, fontweight="bold", color="#137333")
for ax in axes:
    ax.axis("off")

fig.suptitle(f"Anatomi Grad-CAM: Bagaimana CNN Menyorot Area Penting ({ex_row['filename']})", fontweight="bold", y=1.01)
fig.tight_layout()
fig.savefig(FIGS_DIR / "05_gradcam_anatomy.png", dpi=180, bbox_inches="tight")
plt.show()
"""
        )
    )
    cells.append(
        code(
            """# @title [2.3] Audit Grad-CAM 40 Foto Test: Proporsi Fokus Tengah (Figurin) vs Tepi (Latar)
# Catatan metodologis: Kotak tengah 50%x50% (x: 25%-75%, y: 25%-75%) adalah proxy kasar area figurin,
# sedangkan area luar 75% piksel kanvas adalah proxy area latar/padding.
h0, h1 = int(IMG_SIZE * 0.25), int(IMG_SIZE * 0.75)
w0, w1 = int(IMG_SIZE * 0.25), int(IMG_SIZE * 0.75)
center_mask = np.zeros((IMG_SIZE, IMG_SIZE), dtype=bool)
center_mask[h0:h1, w0:w1] = True

att_rows = []
for _, row in df_audit.iterrows():
    img_arr = np.asarray(Image.open(DATA_DIR / row["file_path"]).convert("RGB"), dtype=np.uint8)
    hm_full, _, overlay_im, _ = compute_gradcam(img_arr, int(row["pred_id"]))

    total_energy = float(hm_full.sum()) + 1e-8
    center_share = round(100.0 * float(hm_full[center_mask].sum()) / total_energy, 1)
    border_share = round(100.0 - center_share, 1)
    center_mean = float(hm_full[center_mask].mean())
    border_mean = float(hm_full[~center_mask].mean()) + 1e-8
    focus_ratio = round(center_mean / border_mean, 2)
    peak_y, peak_x = np.unravel_index(int(np.argmax(hm_full)), hm_full.shape)
    peak_in_center = bool(center_mask[peak_y, peak_x])

    # Simpan overlay Grad-CAM untuk seluruh 40 foto uji
    out_ov = GRADCAM_DIR / f"gc_{Path(row['filename']).stem}.jpg"
    Image.fromarray(overlay_im).save(out_ov, quality=88)

    att_rows.append({
        "filename": row["filename"], "file_path": row["file_path"],
        "true_class": row["true_class"], "pred_class": row["pred_class"],
        "correct": bool(row["correct"]), "confidence": float(row["confidence"]),
        "kondisi": row["kondisi"],
        "center_energy_pct": center_share, "border_energy_pct": border_share,
        "center_vs_border_ratio": focus_ratio, "peak_in_center": peak_in_center,
        "gradcam_file": out_ov.name,
    })

df_att = pd.DataFrame(att_rows)
df_att.to_csv(DEPLOY_DIR / "05_gradcam_attention.csv", index=False)

grp_cond = df_att.groupby("kondisi")[["center_energy_pct", "border_energy_pct", "center_vs_border_ratio", "peak_in_center"]].mean()
grp_ok = df_att.groupby("correct")[["center_energy_pct", "border_energy_pct", "center_vs_border_ratio", "peak_in_center"]].mean()

fig, axes = plt.subplots(1, 2, figsize=(11.8, 4.1))
labels_c = ["Latar Polos (n=20)", "Latar Ramai (n=20)"]
vals_c = [float(df_att[df_att["kondisi"] == "polos"]["peak_in_center"].mean() * 100),
          float(df_att[df_att["kondisi"] == "ramai"]["peak_in_center"].mean() * 100)]
vals_e = [float(df_att[df_att["kondisi"] == "polos"]["center_energy_pct"].mean()),
          float(df_att[df_att["kondisi"] == "ramai"]["center_energy_pct"].mean())]

x_pos = np.arange(2)
b1 = axes[0].bar(x_pos - 0.18, vals_c, 0.34, color="#34A853", label="Puncak Heatmap di Tengah (%)")
b2 = axes[0].bar(x_pos + 0.18, vals_e, 0.34, color="#4285F4", label="Energi di Area Tengah (%)")
for bars in (b1, b2):
    for b in bars:
        axes[0].text(b.get_x() + b.get_width() / 2, b.get_height() + 1.5, f"{b.get_height():.1f}%", ha="center", fontsize=8.8, fontweight="bold")
axes[0].set_xticks(x_pos); axes[0].set_xticklabels(labels_c)
axes[0].set_ylim(0, 108); axes[0].set_ylabel("Persentase (%)")
axes[0].set_title("Fokus Grad-CAM: Polos vs Ramai", fontweight="bold")
axes[0].legend(fontsize=8.2); axes[0].grid(axis="y", alpha=0.25)

labels_s = [f"Prediksi Benar (n={int(df_att['correct'].sum())})", f"Prediksi Salah (n={int((~df_att['correct']).sum())})"]
vals_sc = [float(df_att[df_att["correct"]]["peak_in_center"].mean() * 100),
           float(df_att[~df_att["correct"]]["peak_in_center"].mean() * 100)]
vals_se = [float(df_att[df_att["correct"]]["center_energy_pct"].mean()),
           float(df_att[~df_att["correct"]]["center_energy_pct"].mean())]
b3 = axes[1].bar(x_pos - 0.18, vals_sc, 0.34, color="#137333", label="Puncak Heatmap di Tengah (%)")
b4 = axes[1].bar(x_pos + 0.18, vals_se, 0.34, color="#EA4335", label="Energi di Area Tengah (%)")
for bars in (b3, b4):
    for b in bars:
        axes[1].text(b.get_x() + b.get_width() / 2, b.get_height() + 1.5, f"{b.get_height():.1f}%", ha="center", fontsize=8.8, fontweight="bold")
axes[1].set_xticks(x_pos); axes[1].set_xticklabels(labels_s)
axes[1].set_ylim(0, 108); axes[1].set_ylabel("Persentase (%)")
axes[1].set_title("Fokus Grad-CAM: Benar vs Salah", fontweight="bold")
axes[1].legend(fontsize=8.2); axes[1].grid(axis="y", alpha=0.25)

fig.suptitle("Audit Kuantitatif Fokus Grad-CAM pada 40 Foto Uji (Proxy Kotak Tengah 50% vs Tepi)", fontweight="bold", y=1.01)
fig.tight_layout()
fig.savefig(FIGS_DIR / "05_gradcam_attention_summary.png", dpi=180, bbox_inches="tight")
plt.show()

bg_peak_pct = round(100.0 * float((~df_att["peak_in_center"]).mean()), 1)
print(f"[PASS] Grad-CAM selesai untuk 40/40 foto -> 05_gradcam_attention.csv")
print(f"Proporsi puncak heatmap jatuh di AREA TEPI/LATAR: {bg_peak_pct:.1f}% ({int((~df_att['peak_in_center']).sum())}/40 foto)")
"""
        )
    )

    # =========================================================================
    # SEL 13–15 · STEP 3 MATRIKS GRAD-CAM 2x2 & BEDAH BLIND SPOT
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 3 · Matriks Grad-CAM 2×2, Blind Spot & Batasan Ilmiah",
                phase="PENDALAMAN EVALUATION · SHORTCUT LEARNING & COUNTERFACTUAL GRAD-CAM",
                color="#B06000",
                tint="#FEF7E0",
                what="Membandingkan langsung 4 kuadran (<strong>Benar/Salah &times; Polos/Ramai</strong>) dan membedah kelas <em>blind spot</em> (Elsa &amp; Sven) dengan membandingkan peta panas kelas <em>prediksi</em> vs kelas <em>asli</em>.",
                why_out="Menguji hipotesis P07 tentang distraksi latar sekaligus mencatat secara jujur bahwa Grad-CAM adalah penjelasan kasar, bukan bukti kausal.",
            )
        )
    )
    cells.append(
        code(
            """# @title [3.1] Matriks Visual 2x2 Grad-CAM (Benar/Salah x Polos/Ramai)
quads = [
    ("BENAR · POLOS", df_audit[(df_audit["correct"]) & (df_audit["kondisi"] == "polos")].sort_values("confidence", ascending=False), "#137333"),
    ("BENAR · RAMAI", df_audit[(df_audit["correct"]) & (df_audit["kondisi"] == "ramai")].sort_values("confidence", ascending=False), "#1A73E8"),
    ("SALAH · POLOS", df_audit[(~df_audit["correct"]) & (df_audit["kondisi"] == "polos")].sort_values("confidence", ascending=False), "#B06000"),
    ("SALAH · RAMAI", df_audit[(~df_audit["correct"]) & (df_audit["kondisi"] == "ramai")].sort_values("confidence", ascending=False), "#C5221F"),
]

fig, axes = plt.subplots(2, 4, figsize=(13.6, 6.8))
for q_idx, (q_title, q_df, q_col) in enumerate(quads):
    r_i, c_base = (0, 0) if q_idx == 0 else ((0, 2) if q_idx == 1 else ((1, 0) if q_idx == 2 else (1, 2)))
    row = q_df.iloc[0] if len(q_df) else df_audit.iloc[q_idx]
    im_arr = np.asarray(Image.open(DATA_DIR / row["file_path"]).convert("RGB"), dtype=np.uint8)
    _, _, ov_im, _ = compute_gradcam(im_arr, int(row["pred_id"]))

    axes[r_i, c_base].imshow(im_arr)
    axes[r_i, c_base].set_title(f"{q_title}\\nAsli: {row['true_class'].title()} ({row['filename']})", fontsize=8.6, fontweight="bold", color=q_col)
    axes[r_i, c_base + 1].imshow(ov_im)
    axes[r_i, c_base + 1].set_title(f"Grad-CAM Pred: {row['pred_class'].title()}\\nConfidence: {row['confidence']:.1f}%", fontsize=8.6, fontweight="bold", color=q_col)
    for cc in (c_base, c_base + 1):
        axes[r_i, cc].set_xticks([]); axes[r_i, cc].set_yticks([])
        for sp in axes[r_i, cc].spines.values():
            sp.set_edgecolor(q_col); sp.set_linewidth(2.0)

fig.suptitle("Matriks Grad-CAM 2x2: Perbandingan Fokus CNN pada 4 Kondisi Uji", fontweight="bold", fontsize=12.5, y=0.99)
fig.tight_layout()
fig.savefig(FIGS_DIR / "05_gradcam_matrix_2x2.png", dpi=180, bbox_inches="tight")
plt.show()
"""
        )
    )
    cells.append(
        code(
            """# @title [3.2] Bedah Blind Spot (Elsa & Sven): Counterfactual Grad-CAM & Keterbatasan
blind_samples = []
for cls_target in ["elsa", "sven"]:
    sub = df_err[df_err["true_class"] == cls_target]
    if len(sub):
        blind_samples.append(sub.iloc[0])
if not blind_samples:
    blind_samples = [df_err.iloc[0], df_err.iloc[1]]

fig, axes = plt.subplots(len(blind_samples), 3, figsize=(11.4, 3.8 * len(blind_samples)))
if len(blind_samples) == 1:
    axes = np.expand_dims(axes, axis=0)

for r_i, row in enumerate(blind_samples):
    im_arr = np.asarray(Image.open(DATA_DIR / row["file_path"]).convert("RGB"), dtype=np.uint8)
    _, _, ov_pred, _ = compute_gradcam(im_arr, int(row["pred_id"]))
    _, _, ov_true, _ = compute_gradcam(im_arr, int(row["true_id"]))

    axes[r_i, 0].imshow(im_arr)
    axes[r_i, 0].set_title(f"Foto Asli: {row['true_class'].title()} ({row['kondisi'].upper()})\\n{row['filename']}", fontsize=9, fontweight="bold")
    axes[r_i, 1].imshow(ov_pred)
    axes[r_i, 1].set_title(f"Grad-CAM Kelas TEBAKAN: {row['pred_class'].title()}\\n(Skor: {row['confidence']:.1f}%)", fontsize=9, fontweight="bold", color="#C5221F")
    axes[r_i, 2].imshow(ov_true)
    axes[r_i, 2].set_title(f"Grad-CAM Kelas ASLI: {row['true_class'].title()}\\n(Skor: {row['true_class_prob']:.1f}%)", fontsize=9, fontweight="bold", color="#1A73E8")
    for c_i in range(3):
        axes[r_i, c_i].axis("off")

fig.suptitle("Counterfactual Grad-CAM pada Kelas Blind Spot: Mengapa CNN Salah Menebak?", fontweight="bold", y=0.99)
fig.tight_layout()
fig.savefig(FIGS_DIR / "05_gradcam_blindspot.png", dpi=180, bbox_inches="tight")
plt.show()

print("PENTING — 3 Keterbatasan Ilmiah Grad-CAM (Wajib Dicatat di Laporan):")
print("  1. Penjelasan kasar: peta fitur resolusi rendah (16x16 / 8x8) diperbesar ke 512x512.")
print("  2. Korelasi, BUKAN sebab-akibat: area merah belum membuktikan model memahami konsep karakter.")
print("  3. Sensitif bias latar: heatmap bisa tampak menyala di figurin walau tebakan keliru, dan sebaliknya.")
"""
        )
    )

    # =========================================================================
    # SEL 16–19 · STEP 4 CRISP-DM FASE 6: INFERENCE PIPELINE & BENCHMARK
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 4 · Inference Pipeline & Guardrail Produksi (CRISP-DM Fase 6)",
                phase="CRISP-DM FASE 6 · DEPLOYMENT — ANTI TRAINING-SERVING SKEW",
                color="#137333",
                tint="#E6F4EA",
                what="Membangun modul produksi mandiri <code>inference_utils.py</code> dengan preprocessing 100% identik P06 (EXIF + Letterbox 512), menguji <strong>Confidence Threshold</strong> (pengaman ragu-ragu), &amp; mengukur <strong>latency (ms/foto)</strong>.",
                why_out="Mencegah <em>Training-Serving Skew</em> dan memastikan model aman saat menerima foto baru di dunia nyata. Output: <code>inference_utils.py</code>, <code>06_threshold_tradeoff.png</code>, &amp; <code>06_deployment_benchmark.json</code>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [4.1] Tulis Modul inference_utils.py & Uji Anti Training-Serving Skew (Selisih = 0.00%)
INFERENCE_MODULE_CODE = f'''\"\"\"Production Inference & Grad-CAM Utilities for Frozen 100% CNN (`model_final.keras`).
Guaranteed identical preprocessing to P06 (EXIF transpose -> RGB -> Letterbox {IMG_SIZE}x{IMG_SIZE} pad {PAD_COLOR}).
\"\"\"
from __future__ import annotations

import json
import time
from pathlib import Path

import matplotlib
import numpy as np
import tensorflow as tf
from PIL import Image, ImageOps

IMG_SIZE = {IMG_SIZE}
PAD_COLOR = {PAD_COLOR}


def load_artifacts(model_path: str | Path, model_card_path: str | Path) -> tuple[tf.keras.Model, dict, tf.keras.Model]:
    card = json.loads(Path(model_card_path).read_text(encoding="utf-8"))
    model = tf.keras.models.load_model(str(model_path), compile=False)
    target_act = card.get("last_conv_activation", "relu_4")
    target_conv = card.get("last_conv_layer", "conv_4")
    layer_name = target_act if any(l.name == target_act for l in model.layers) else target_conv
    grad_model = tf.keras.Model(inputs=model.inputs, outputs=[model.get_layer(layer_name).output, model.output])
    return model, card, grad_model


def preprocess_for_inference(image_input: str | Path | Image.Image) -> np.ndarray:
    \"\"\"EXIF transpose + RGB + Letterbox 512x512 (identik P06 -> mencegah Training-Serving Skew).\"\"\"
    im = Image.open(image_input) if isinstance(image_input, (str, Path)) else image_input
    rgb = ImageOps.exif_transpose(im).convert("RGB")
    if rgb.size != (IMG_SIZE, IMG_SIZE):
        rgb = ImageOps.pad(rgb, (IMG_SIZE, IMG_SIZE), color=PAD_COLOR, method=Image.Resampling.LANCZOS)
    return np.asarray(rgb, dtype=np.uint8)


def predict_with_guardrail(
    image_input: str | Path | Image.Image,
    model: tf.keras.Model,
    grad_model: tf.keras.Model,
    class_names: list[str],
    threshold: float = 0.50,
    with_gradcam: bool = True,
) -> dict:
    t0 = time.perf_counter()
    img_uint8 = preprocess_for_inference(image_input)
    x = tf.cast(np.expand_dims(img_uint8, axis=0), tf.float32)

    if with_gradcam:
        with tf.GradientTape() as tape:
            conv_out, preds = grad_model(x, training=False)
            if isinstance(preds, (list, tuple)):
                preds = preds[0]
            top_id = int(tf.argmax(preds[0]).numpy())
            score = preds[:, top_id]
        grads = tape.gradient(score, conv_out)
        pooled = tf.reduce_mean(grads, axis=(0, 1, 2))
        hm = tf.maximum(tf.reduce_sum(conv_out[0] * pooled, axis=-1), 0.0)
        hm_max = float(tf.reduce_max(hm).numpy())
        hm_small = (hm / (hm_max + 1e-8)).numpy() if hm_max > 1e-10 else np.zeros(conv_out.shape[1:3], dtype=np.float32)
        hm_full = np.asarray(Image.fromarray(np.uint8(np.clip(hm_small, 0, 1) * 255)).resize((IMG_SIZE, IMG_SIZE), Image.Resampling.BILINEAR), dtype=np.float32) / 255.0
        jet_rgb = (matplotlib.colormaps["jet"](hm_full)[..., :3] * 255.0).astype(np.float32)
        overlay = np.clip(0.58 * img_uint8.astype(np.float32) + 0.42 * jet_rgb, 0, 255).astype(np.uint8)
        probs = preds[0].numpy().astype(np.float64)
    else:
        probs = model(x, training=False)[0].numpy().astype(np.float64)
        top_id = int(np.argmax(probs))
        overlay = img_uint8

    latency_ms = round((time.perf_counter() - t0) * 1000.0, 1)
    order = np.argsort(-probs)
    top_conf = float(probs[top_id])
    is_confident = top_conf >= float(threshold)
    return {{
        "pred_class": class_names[top_id],
        "pred_label": class_names[top_id].title(),
        "confidence_pct": round(top_conf * 100.0, 2),
        "threshold_pct": round(float(threshold) * 100.0, 1),
        "status": "YAKIN" if is_confident else "RAGU (PERLU VERIFIKASI MANUSIA)",
        "is_confident": is_confident,
        "top3": [{{"class": class_names[i], "label": class_names[i].title(), "prob_pct": round(float(probs[i]) * 100.0, 2)}} for i in order[:3]],
        "probs_dict": {{class_names[i].title(): round(float(probs[i]), 4) for i in range(len(class_names))}},
        "latency_ms": latency_ms,
        "preprocessed_rgb": img_uint8,
        "gradcam_overlay": overlay,
    }}
'''

(DEPLOY_DIR / "inference_utils.py").write_text(INFERENCE_MODULE_CODE, encoding="utf-8")
if str(DEPLOY_DIR) not in sys.path:
    sys.path.insert(0, str(DEPLOY_DIR))
import importlib
import inference_utils
importlib.reload(inference_utils)

# Uji Anti Training-Serving Skew pada 10 foto Test -> kelas prediksi wajib 100% identik P07!
# Catatan: Perbedaan < 1.0% pada probabilitas wajar karena perbedaan decoder JPEG Pillow vs tf.io.decode_jpeg.
max_diff = 0.0
for _, row in df_audit.head(10).iterrows():
    out = inference_utils.predict_with_guardrail(DATA_DIR / row["file_path"], model_final, grad_model, CLASS_NAMES, threshold=0.50, with_gradcam=False)
    assert out["pred_class"] == row["pred_class"], f"Mismatch kelas pada {row['filename']}!"
    max_diff = max(max_diff, abs(out["confidence_pct"] - float(row["confidence"])))

assert max_diff < 1.0, f"Terdeteksi Training-Serving Skew sebesar {max_diff:.3f}%!"
print(f"[PASS] inference_utils.py siap | Uji Anti Training-Serving Skew (10 foto): 10/10 kelas identik, selisih maks = {max_diff:.2f}% (<1% batas decoder JPEG)")
"""
        )
    )
    cells.append(
        code(
            """# @title [4.2] Kurva Confidence Threshold: Trade-Off Accuracy vs Coverage (Guardrail Produksi)
thresholds = [30, 35, 40, 45, 50, 55, 60, 70, 80]
th_rows = []
for th in thresholds:
    kept = df_audit[df_audit["confidence"] >= th]
    cov = round(100.0 * len(kept) / len(df_audit), 1)
    acc_kept = round(100.0 * float(kept["correct"].mean()), 1) if len(kept) else 0.0
    th_rows.append({"threshold_pct": th, "kept_n": int(len(kept)), "abstained_n": int(len(df_audit) - len(kept)), "coverage_pct": cov, "accuracy_kept_pct": acc_kept})

df_th = pd.DataFrame(th_rows)
DEFAULT_THRESHOLD = 0.50

fig, ax1 = plt.subplots(figsize=(9.2, 4.2))
ax1.plot(df_th["threshold_pct"], df_th["accuracy_kept_pct"], "o-", color="#137333", lw=2.5, label="Accuracy pada Foto yang Dijawab (%)")
ax1.plot(df_th["threshold_pct"], df_th["coverage_pct"], "s--", color="#1A73E8", lw=2.3, label="Coverage / Foto Dijawab Otomatis (%)")
ax1.axvline(50, color="#EA4335", ls=":", lw=1.8, label="Ambang Rekomendasi (50%)")
for _, r in df_th.iterrows():
    if r["threshold_pct"] in (30, 40, 50, 60, 80):
        ax1.annotate(f"{r['accuracy_kept_pct']:.0f}%", (r["threshold_pct"], r["accuracy_kept_pct"]), textcoords="offset points", xytext=(0, 7), ha="center", fontsize=8.3, color="#137333", fontweight="bold")
        ax1.annotate(f"{r['coverage_pct']:.0f}%", (r["threshold_pct"], r["coverage_pct"]), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=8.3, color="#1A73E8", fontweight="bold")
ax1.set_xlabel("Confidence Threshold (%)")
ax1.set_ylabel("Persentase (%)")
ax1.set_ylim(0, 112); ax1.set_xlim(27, 83)
ax1.set_title("Trade-Off Guardrail Produksi: Makin Tinggi Ambang -> Makin Akurat, Tapi Lebih Banyak Foto Ditolak", fontweight="bold")
ax1.legend(loc="lower left", fontsize=8.6); ax1.grid(alpha=0.25)
fig.tight_layout()
fig.savefig(FIGS_DIR / "06_threshold_tradeoff.png", dpi=180, bbox_inches="tight")
plt.show()

th50 = df_th[df_th["threshold_pct"] == 50].iloc[0]
print(f"Pada Threshold 50%: Coverage = {th50['coverage_pct']:.1f}% ({th50['kept_n']}/40 dijawab) -> Accuracy naik menjadi {th50['accuracy_kept_pct']:.1f}% (vs 37.5% tanpa guardrail)!")
"""
        )
    )
    cells.append(
        code(
            """# @title [4.3] Benchmark Kecepatan Inferensi (Latency ms) & Simpan 06_deployment_benchmark.json
sample_paths = [DATA_DIR / fp for fp in df_audit["file_path"].head(10)]
# Warm-up 2x agar kompilasi grafik TensorFlow tidak mendistorsi latency
_ = inference_utils.predict_with_guardrail(sample_paths[0], model_final, grad_model, CLASS_NAMES, with_gradcam=False)
_ = inference_utils.predict_with_guardrail(sample_paths[0], model_final, grad_model, CLASS_NAMES, with_gradcam=True)

lat_pred_only, lat_with_gc = [], []
for p_img in sample_paths:
    r1 = inference_utils.predict_with_guardrail(p_img, model_final, grad_model, CLASS_NAMES, with_gradcam=False)
    r2 = inference_utils.predict_with_guardrail(p_img, model_final, grad_model, CLASS_NAMES, with_gradcam=True)
    lat_pred_only.append(r1["latency_ms"])
    lat_with_gc.append(r2["latency_ms"])

benchmark = {
    "device": DEVICE_NAME,
    "model_file": MODEL_CARD["model_file"],
    "model_size_mb": MODEL_SIZE_MB,
    "params": int(model_final.count_params()),
    "img_size": IMG_SIZE,
    "n_measured": len(sample_paths),
    "predict_only_mean_ms": round(float(np.mean(lat_pred_only)), 1),
    "predict_only_p95_ms": round(float(np.percentile(lat_pred_only, 95)), 1),
    "predict_plus_gradcam_mean_ms": round(float(np.mean(lat_with_gc)), 1),
    "predict_plus_gradcam_p95_ms": round(float(np.percentile(lat_with_gc, 95)), 1),
    "throughput_img_per_sec": round(1000.0 / max(1.0, float(np.mean(lat_pred_only))), 1),
    "default_threshold_pct": 50.0,
    "threshold_curve": th_rows,
    "skew_check_max_diff_pct": round(float(max_diff), 4),
}
(DEPLOY_DIR / "06_deployment_benchmark.json").write_text(json.dumps(benchmark, indent=2), encoding="utf-8")

print("═" * 74)
print(f"  BENCHMARK PRODUKSI ({DEVICE_NAME}) — {MODEL_CARD['model_name']}")
print("═" * 74)
print(f"• Ukuran model bersih    : {MODEL_SIZE_MB} MB ({model_final.count_params():,} parameters)")
print(f"• Inferensi saja         : rata-rata {benchmark['predict_only_mean_ms']} ms/foto (P95: {benchmark['predict_only_p95_ms']} ms | ~{benchmark['throughput_img_per_sec']} foto/dtk)")
print(f"• Inferensi + Grad-CAM   : rata-rata {benchmark['predict_plus_gradcam_mean_ms']} ms/foto (P95: {benchmark['predict_plus_gradcam_p95_ms']} ms)")
print(f"• Guardrail Threshold 50%: Accuracy foto terjawab = {th50['accuracy_kept_pct']:.1f}% | Coverage = {th50['coverage_pct']:.1f}%")
print("═" * 74)
"""
        )
    )

    # =========================================================================
    # SEL 20–23 · STEP 5 DEMO FOTO BARU & APLIKASI WEB GRADIO
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 5 · Demo Inferensi Foto Baru & Aplikasi Web Gradio",
                phase="CRISP-DM FASE 6 · DEPLOYMENT — DEMO INTERAKTIF & SKRIP SIAP DEPLOY",
                color="#137333",
                tint="#E6F4EA",
                what="Menguji <code>predict_with_guardrail()</code> pada 3 skenario nyata (+opsi unggah foto HP sendiri di Colab), mengekspor aplikasi web mandiri <code>app_gradio.py</code>, dan meluncurkan demo web interaktif Gradio.",
                why_out="Membuktikan model benar-benar dapat digunakan pengguna awam lengkap dengan bar Top-3, peringatan ambang keyakinan, dan overlay Grad-CAM.",
            )
        )
    )
    cells.append(
        code(
            """# @title [5.1] Demo Inferensi 3 Skenario Nyata (+Opsi Upload Foto Kamera HP di Colab)
UPLOAD_CUSTOM_PHOTO = False  # @param {type:"boolean"}

demo_cases = [
    ("1. Yakin & Benar", df_ok.iloc[0]),
    ("2. Ragu (<50% -> Guardrail)", df_err[df_err["confidence"] < 45.0].iloc[0] if len(df_err[df_err["confidence"] < 45.0]) else df_err.iloc[-1]),
    ("3. Overconfident Error", df_err.iloc[0]),
]

fig, axes = plt.subplots(3, 2, figsize=(11.2, 10.2))
for r_i, (label_case, row) in enumerate(demo_cases):
    res_d = inference_utils.predict_with_guardrail(DATA_DIR / row["file_path"], model_final, grad_model, CLASS_NAMES, threshold=DEFAULT_THRESHOLD, with_gradcam=True)
    col_st = "#137333" if (res_d["is_confident"] and res_d["pred_class"] == row["true_class"]) else ("#B06000" if not res_d["is_confident"] else "#C5221F")

    axes[r_i, 0].imshow(res_d["gradcam_overlay"])
    axes[r_i, 0].set_title(f"{label_case} ({row['kondisi'].upper()})\\nAsli: {row['true_class'].title()} | Status: {res_d['status']}", fontsize=9, fontweight="bold", color=col_st)
    axes[r_i, 0].axis("off")

    top3_lbls = [x["label"] for x in res_d["top3"]][::-1]
    top3_vals = [x["prob_pct"] for x in res_d["top3"]][::-1]
    bars = axes[r_i, 1].barh(top3_lbls, top3_vals, color=["#9AA0A6", "#4285F4", col_st], height=0.55)
    axes[r_i, 1].axvline(50.0, color="#EA4335", ls="--", lw=1.3, label="Threshold 50%")
    for b, v in zip(bars, top3_vals):
        axes[r_i, 1].text(v + 1.5, b.get_y() + b.get_height() / 2, f"{v:.1f}%", va="center", fontsize=9, fontweight="bold")
    axes[r_i, 1].set_xlim(0, 105)
    axes[r_i, 1].set_xlabel(f"Probabilitas Softmax (%) · Latency: {res_d['latency_ms']} ms")
    axes[r_i, 1].set_title(f"Top-3 Prediksi (Pemenang: {res_d['pred_label']})", fontsize=9, fontweight="bold")
    axes[r_i, 1].grid(axis="x", alpha=0.25)

fig.suptitle("Kartu Demo Inferensi Produksi (Top-3 + Guardrail 50% + Grad-CAM + Latency)", fontweight="bold", fontsize=12.2, y=0.995)
fig.tight_layout()
fig.savefig(FIGS_DIR / "06_demo_inference_card.png", dpi=180, bbox_inches="tight")
plt.show()

if IN_COLAB and UPLOAD_CUSTOM_PHOTO:
    from google.colab import files  # type: ignore
    print("[COLAB] Unggah foto figurin Frozen baru dari HP/komputer:")
    up_custom = files.upload()
    for fname in up_custom.keys():
        out_c = inference_utils.predict_with_guardrail(fname, model_final, grad_model, CLASS_NAMES, threshold=DEFAULT_THRESHOLD, with_gradcam=True)
        print(f"Foto: {fname} -> Prediksi: {out_c['pred_label']} ({out_c['confidence_pct']}%) | Status: {out_c['status']} | {out_c['latency_ms']} ms")
"""
        )
    )
    cells.append(
        code(
            """# @title [5.2] Ekspor Aplikasi Mandiri app_gradio.py & requirements_deploy.txt (Siap Deploy Web)
# Salin model & model_card ke dalam folder deploy agar 100% self-contained!
(DEPLOY_DIR / "models").mkdir(parents=True, exist_ok=True)
shutil.copy2(MODEL_PATH, DEPLOY_DIR / "models" / "model_final.keras")
shutil.copy2(P07_RES_DIR / "model_card.json", DEPLOY_DIR / "model_card.json")

APP_GRADIO_CODE = '''\"\"\"Aplikasi Web Demo Klasifikasi 5 Karakter Disney Frozen (100% CNN + Grad-CAM).
Jalankan lokal: `python app_gradio.py` atau upload folder ini ke Hugging Face Spaces (SDK: Gradio).
\"\"\"
from __future__ import annotations

from pathlib import Path
import gradio as gr
from PIL import Image

from inference_utils import load_artifacts, predict_with_guardrail

BASE_DIR = Path(__file__).resolve().parent
MODEL, MODEL_CARD, GRAD_MODEL = load_artifacts(BASE_DIR / "models" / "model_final.keras", BASE_DIR / "model_card.json")
CLASS_NAMES = list(MODEL_CARD["classes"])


def run_demo(image: Image.Image, threshold_pct: float):
    if image is None:
        return {}, None, "Silakan unggah foto figurin Frozen terlebih dahulu."
    res = predict_with_guardrail(
        image, MODEL, GRAD_MODEL, CLASS_NAMES, threshold=float(threshold_pct) / 100.0, with_gradcam=True
    )
    top3_str = " | ".join(f"{x['label']}: {x['prob_pct']:.1f}%" for x in res["top3"])
    note = (
        f"Prediksi: **{res['pred_label']}** ({res['confidence_pct']:.1f}%)\\n\\n"
        f"Status Guardrail: **{res['status']}** (Ambang {res['threshold_pct']:.0f}%)\\n\\n"
        f"Top-3: {top3_str}\\n\\n"
        f"Kecepatan Inferensi + Grad-CAM: `{res['latency_ms']} ms`\\n\\n"
        f"> *Catatan Ilmiah: Peta panas Grad-CAM adalah indikasi fokus visual kasar, bukan bukti kausal.*"
    )
    return res["probs_dict"], Image.fromarray(res["gradcam_overlay"]), note


demo = gr.Interface(
    fn=run_demo,
    inputs=[
        gr.Image(type="pil", label="Unggah Foto Figurin Frozen (Bebas Rasio — Auto EXIF & Letterbox 512x512)"),
        gr.Slider(minimum=30, maximum=85, value=50, step=5, label="Confidence Threshold / Batas Yakin (%)"),
    ],
    outputs=[
        gr.Label(num_top_classes=5, label="Probabilitas 5 Karakter (Softmax)"),
        gr.Image(type="pil", label="Visualisasi Fokus CNN (Grad-CAM)"),
        gr.Markdown(label="Ringkasan Keputusan & Guardrail"),
    ],
    title="Frozen Figurine Classifier — 100% Pure CNN + Grad-CAM",
    description="Demo CRISP-DM Fase 6 (Deployment) berbasis model_final.keras (98.085 params, 1.19 MB). Mengubah foto otomatis lewat EXIF transpose + Letterbox 512x512 agar bebas Training-Serving Skew.",
)

if __name__ == "__main__":
    demo.launch()
'''

(DEPLOY_DIR / "app_gradio.py").write_text(APP_GRADIO_CODE, encoding="utf-8")
(DEPLOY_DIR / "requirements_deploy.txt").write_text(
    "tensorflow>=2.16.0\\nnumpy>=1.26.0\\npillow>=10.0.0\\nmatplotlib>=3.8.0\\ngradio>=4.36.0\\n",
    encoding="utf-8",
)
print(f"[PASS] Tersimpan skrip deploy mandiri: app_gradio.py, inference_utils.py, requirements_deploy.txt, & models/model_final.keras")
"""
        )
    )
    cells.append(
        code(
            """# @title [5.3] Luncurkan Demo Web Interaktif Gradio di Google Colab (Opsional Interaktif)
LAUNCH_GRADIO = False  # @param {type:"boolean"}

if LAUNCH_GRADIO:
    try:
        import gradio as gr  # type: ignore
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "gradio"])
        import gradio as gr  # type: ignore

    import app_gradio
    print("[GRADIO] Meluncurkan aplikasi web demo (link publik *.gradio.live aktif 72 jam di Colab)...")
    app_gradio.demo.launch(share=IN_COLAB, debug=False)
else:
    print("[INFO] LAUNCH_GRADIO=False agar Run All selesai tanpa menggantung.")
    print("       Untuk mencoba aplikasi web interaktif di Colab, centang LAUNCH_GRADIO = True lalu jalankan sel ini!")
"""
        )
    )

    # =========================================================================
    # SEL 24–26 · STEP 6 PEMETAAN LAPORAN END-TO-END & DEPLOYMENT MANIFEST
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 6 · Peta Artefak Laporan (P06–P08) & Deployment Manifest",
                phase="CRISP-DM FASE 6 · DOKUMENTASI PRODUKSI & PERSIAPAN MOCK DEFENSE",
                color="#1A73E8",
                tint="#E8F0FE",
                what="Memetakan seluruh file hasil <strong>P06 + P07 + P08</strong> ke struktur bab laporan/paper serta menyimpan kontrak produksi <code>deployment_manifest.json</code> (termasuk strategi pantau <em>data drift</em>).",
                why_out="Memudahkan peserta menyusun laporan penelitiannya sendiri &amp; menjawab pertanyaan penguji pada sesi <em>Mock Defense</em>.",
            )
        )
    )
    cells.append(
        code(
            """# @title [6.1] Tabel Pemetaan Artefak P06 + P07 + P08 -> Struktur Bab Laporan
report_map_rows = [
    {"bab_laporan": "Bab 1 · Pendahuluan", "fase_crisp_dm": "Fase 1 Business Understanding", "sumber_sesi": "P06", "artefak_rujukan": "ready_to_train.json (tujuan, 5 kelas, SEED=42)"},
    {"bab_laporan": "Bab 3 · Metode (Data & Split)", "fase_crisp_dm": "Fase 2–3 Data Prep", "sumber_sesi": "P06", "artefak_rujukan": "01_collection_audit.csv, 03_eda_summary.json, split_log.csv (240/63/40)"},
    {"bab_laporan": "Bab 3 · Metode (Arsitektur & Latih)", "fase_crisp_dm": "Fase 4 Modeling", "sumber_sesi": "P07", "artefak_rujukan": "02_model_selection.csv (5 CNN), 03_training_history_runA/B.csv, model_card.json"},
    {"bab_laporan": "Bab 4 · Hasil Evaluasi", "fase_crisp_dm": "Fase 5 Evaluation", "sumber_sesi": "P07", "artefak_rujukan": "04_eval_report.json, 04_per_class.csv, 04_per_condition.csv, Confusion Matrix & CI 95%"},
    {"bab_laporan": "Bab 5 · Diskusi & Interpretabilitas", "fase_crisp_dm": "Fase 5 (Pendalaman)", "sumber_sesi": "P08", "artefak_rujukan": "05_error_analysis.csv, 05_gradcam_attention.csv, 05_gradcam_matrix_2x2.png & blindspot"},
    {"bab_laporan": "Bab 5 · Keterbatasan & Saran", "fase_crisp_dm": "Fase 5–6", "sumber_sesi": "P07 + P08", "artefak_rujukan": "04_analysis_and_recommendations.json (P1–P4), batasan Grad-CAM, CI lebar"},
    {"bab_laporan": "Lampiran · Demo & Deployment", "fase_crisp_dm": "Fase 6 Deployment", "sumber_sesi": "P08", "artefak_rujukan": "app_gradio.py, inference_utils.py, 06_deployment_benchmark.json, deployment_manifest.json"},
]
df_rmap = pd.DataFrame(report_map_rows)
df_rmap.to_csv(DEPLOY_DIR / "06_report_artifact_map.csv", index=False)
display(df_rmap)
print("[PASS] Tersimpan: 06_report_artifact_map.csv (panduan pemetaan artefak — laporan tetap ditulis oleh peserta).")
"""
        )
    )
    cells.append(
        code(
            """# @title [6.2] Susun & Simpan deployment_manifest.json (Kontrak Produksi & Monitoring)
deployment_manifest = {
    "project": "Klasifikasi Karakter Disney Frozen (P08 Final Project — 100% CNN)",
    "crisp_dm_completed_phases": ["1. Business Understanding", "2. Data Understanding", "3. Data Preparation", "4. Modeling", "5. Evaluation (+ Error Analysis & Grad-CAM)", "6. Deployment"],
    "model_name": MODEL_CARD["model_name"],
    "model_file": "models/model_final.keras",
    "model_size_mb": MODEL_SIZE_MB,
    "params": int(model_final.count_params()),
    "classes": CLASS_NAMES,
    "input_contract": {
        "accepted_formats": ["JPG", "PNG", "PIL Image"],
        "preprocessing_required": f"EXIF transpose -> RGB -> Letterbox {IMG_SIZE}x{IMG_SIZE} (pad={list(PAD_COLOR)})",
        "internal_rescaling": "1/255 inside model_final.keras",
        "training_serving_skew_verified_diff_pct": benchmark["skew_check_max_diff_pct"],
    },
    "guardrail_policy": {
        "default_confidence_threshold_pct": 50.0,
        "coverage_at_50pct": float(th50["coverage_pct"]),
        "accuracy_kept_at_50pct": float(th50["accuracy_kept_pct"]),
        "fallback_action": "Tampilkan peringatan 'RAGU' dan sarankan pengambilan ulang foto lebih dekat/terang atau verifikasi manusia.",
    },
    "error_and_gradcam_summary": {
        "total_test": int(len(df_audit)),
        "total_errors": int(len(df_err)),
        "overconfident_errors_ge_50pct": int(n_overconf),
        "error_categories": {str(k): int(v) for k, v in cat_counts.items()},
        "gradcam_target_layer": TARGET_LAYER_NAME,
        "gradcam_feature_shape": [int(x) for x in target_out_shape],
        "peak_in_border_bg_pct": bg_peak_pct,
        "polos_peak_in_center_pct": round(float(df_att[df_att["kondisi"] == "polos"]["peak_in_center"].mean() * 100), 1),
        "ramai_peak_in_center_pct": round(float(df_att[df_att["kondisi"] == "ramai"]["peak_in_center"].mean() * 100), 1),
        "polos_center_energy_pct": round(float(df_att[df_att["kondisi"] == "polos"]["center_energy_pct"].mean()), 1),
        "ramai_center_energy_pct": round(float(df_att[df_att["kondisi"] == "ramai"]["center_energy_pct"].mean()), 1),
        "gradcam_disclaimer": "Grad-CAM adalah penjelasan visual kasar berbasis korelasi gradien, bukan bukti kausal.",
    },
    "benchmark": {
        "device": DEVICE_NAME,
        "predict_only_mean_ms": benchmark["predict_only_mean_ms"],
        "predict_plus_gradcam_mean_ms": benchmark["predict_plus_gradcam_mean_ms"],
        "throughput_img_per_sec": benchmark["throughput_img_per_sec"],
    },
    "monitoring_and_drift_plan": [
        "Catat distribusi confidence harian; jika porsi status 'RAGU' melonjak -> indikasi data drift (kamera/cahaya/latar baru).",
        "Jika muncul karakter ke-6 di dunia nyata -> kumpulkan foto berlabel baru lalu ulangi siklus CRISP-DM Fase 1-5.",
        "Gunakan hasil P1-P4 dari 04_analysis_and_recommendations.json untuk iterasi model v2.",
    ],
}
(DEPLOY_DIR / "deployment_manifest.json").write_text(json.dumps(deployment_manifest, indent=2), encoding="utf-8")
print("[PASS] Tersimpan: deployment_manifest.json (kontrak lengkap input/output, guardrail, & monitoring).")
"""
        )
    )

    # =========================================================================
    # SEL 27–30 · STEP 7 VERIFIKASI 6 SYARAT, MOCK DEFENSE & AUTO-DOWNLOAD ZIP
    # =========================================================================
    cells.append(
        md(
            _step_card(
                heading="Step 7 · Checklist 6 Syarat, Ringkasan Mock Defense & Paket Final",
                phase="CRISP-DM FASE 6 SELESAI · END-TO-END PROYEK CNN TUNTAS",
                color="#202124",
                tint="#F1F3F4",
                what="Memverifikasi otomatis 6 syarat kelulusan P08, mencetak lembar ringkasan <em>Mock Defense</em> end-to-end (P06&rarr;P08), lalu mengemas dan mengunduh otomatis <code>p08-final-deployment.zip</code> di Google Colab.",
                why_out="Menjamin seluruh artefak Error Analysis, Grad-CAM, dan aplikasi web Gradio lengkap, portabel, dan siap dipresentasikan.",
            )
        )
    )
    cells.append(
        code(
            """# @title [7.1] Verifikasi Otomatis 6 Gerbang Kelulusan P08
required_deploy_files = [
    DEPLOY_DIR / "models" / "model_final.keras",
    DEPLOY_DIR / "model_card.json",
    DEPLOY_DIR / "inference_utils.py",
    DEPLOY_DIR / "app_gradio.py",
    DEPLOY_DIR / "requirements_deploy.txt",
    DEPLOY_DIR / "05_error_analysis.csv",
    DEPLOY_DIR / "05_gradcam_attention.csv",
    DEPLOY_DIR / "06_deployment_benchmark.json",
    DEPLOY_DIR / "06_report_artifact_map.csv",
    DEPLOY_DIR / "deployment_manifest.json",
    FIGS_DIR / "05_error_gallery.png",
    FIGS_DIR / "05_error_taxonomy.png",
    FIGS_DIR / "05_gradcam_anatomy.png",
    FIGS_DIR / "05_gradcam_attention_summary.png",
    FIGS_DIR / "05_gradcam_matrix_2x2.png",
    FIGS_DIR / "05_gradcam_blindspot.png",
    FIGS_DIR / "06_threshold_tradeoff.png",
    FIGS_DIR / "06_demo_inference_card.png",
]
missing_f = [str(p.relative_to(DEPLOY_DIR)) for p in required_deploy_files if not p.exists()]
assert not missing_f, f"Artefak P08 belum lengkap: {missing_f}"
assert len(list(GRADCAM_DIR.glob("gc_*.jpg"))) == len(df_audit), "Jumlah gambar Grad-CAM tidak cocok 40 foto!"

print("[PASS] 1. Error Analysis      : 25 kesalahan teraudit + taksonomi 5 kategori + Overconfident flag")
print(f"[PASS] 2. Grad-CAM 40/40 Foto : Layer '{TARGET_LAYER_NAME}' | Fokus tepi/latar = {bg_peak_pct:.1f}%")
print(f"[PASS] 3. Anti-Skew Check     : inference_utils.py selisih maks = {benchmark['skew_check_max_diff_pct']}% (0 skew)")
print(f"[PASS] 4. Benchmark & Guard   : {benchmark['predict_only_mean_ms']} ms/foto | Threshold 50% -> Acc {th50['accuracy_kept_pct']:.1f}% (Cov {th50['coverage_pct']:.1f}%)")
print("[PASS] 5. Aplikasi Web Gradio : app_gradio.py + requirements_deploy.txt + model_final.keras mandiri")
print("[PASS] 6. Dokumentasi Final   : 06_report_artifact_map.csv + deployment_manifest.json lengkap")
"""
        )
    )
    cells.append(
        code(
            """# @title [7.2] Lembar Ringkasan End-to-End (Siap Mock Defense P06 -> P07 -> P08)
print("═" * 78)
print("  RINGKASAN END-TO-END PROYEK DISNEY FROZEN (100% CNN · CRISP-DM FASE 1–6)")
print("═" * 78)
print(f"• P06 (Fase 1–3 Data Prep)   : {MANIFEST['total_images']} foto 512x512 Letterbox | Split 240/63/40 | 0 bocor")
print(f"• P07 (Fase 4–5 Modeling)    : {MODEL_CARD['model_name']} ({model_final.count_params():,} params, {MODEL_SIZE_MB} MB)")
print(f"                               Test Acc {EVAL_REPORT['overall']['accuracy']:.1f}% | Macro-F1 {EVAL_REPORT['overall']['macro_f1']:.1f}% | Gap Polos-Ramai {EVAL_REPORT['gap_polos_minus_ramai']['accuracy_pp']:+.1f} pp")
print(f"• P08 (Error & Grad-CAM)     : {len(df_err)} salah ({n_overconf} overconfident >=50%) | Puncak Grad-CAM di tepi/latar = {bg_peak_pct:.1f}%")
print(f"• P08 (Fase 6 Deployment)    : inference_utils.py + app_gradio.py | Latency {benchmark['predict_only_mean_ms']} ms | Guardrail 50% -> Acc {th50['accuracy_kept_pct']:.1f}%")
print("═" * 78)
"""
        )
    )
    cells.append(
        code(
            """# @title [7.3] Kemas p08-final-deployment.zip, Backup Drive & Auto-Download (Colab)
AUTO_DOWNLOAD_COLAB = True  # @param {type:"boolean"}

zip_base = Path("/content/p08-final-deployment") if IN_COLAB else (WORK_DIR / "p08-final-deployment")
archive_path = Path(shutil.make_archive(str(zip_base), "zip", root_dir=WORK_DIR, base_dir="p08-final-deployment"))
archive_mb = round(archive_path.stat().st_size / (1024 * 1024), 2)
print(f"[PASS] Paket Final Terbentuk: {archive_path} ({archive_mb} MB)")

if IN_COLAB:
    if USE_GOOGLE_DRIVE and DRIVE_DIR is not None:
        shutil.copy2(archive_path, DRIVE_DIR / archive_path.name)
        print(f"[DRIVE] Tersimpan permanen ke Google Drive: {DRIVE_DIR / archive_path.name}")
    if AUTO_DOWNLOAD_COLAB:
        from google.colab import files  # type: ignore
        try:
            print(f"[COLAB] Mengunduh otomatis {archive_path.name} ke komputer...")
            files.download(str(archive_path))
        except Exception as err:
            print(f"[COLAB] Unduh otomatis tertahan browser ({err}). Klik kanan {archive_path} di panel Files kiri -> Download.")
"""
        )
    )

    return cells


def main() -> None:
    cells = build_project_cells()
    write_notebook(OUT_NB_PATH, cells)
    print(f"Notebook Final Project P08 terbangun: {OUT_NB_PATH} ({len(cells)} cells)")


if __name__ == "__main__":
    main()
