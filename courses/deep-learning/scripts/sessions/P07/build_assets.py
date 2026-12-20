"""Generate deterministic visual assets and `p07_data.json` for P07 Half-Project 2.

Single Source of Truth architecture:
- Never re-trains models! Reads all real numbers & artifacts produced by executing
  `half-code-project-2.ipynb` in `materials/P07 Half-Project 2/workspace/p07-model-results/`.
- Renders high-contrast Google I/O-palette Matplotlib charts & thumbnails tailored to 1152x648 slides.
"""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

SESSION = get_session("P07")
WORK_DIR = SESSION.material_dir / "workspace"
RESULTS_DIR = (WORK_DIR / "FrozenVision-model-results") if (WORK_DIR / "FrozenVision-model-results").exists() else (WORK_DIR / "p07-model-results")
ASSETS_DIR = SESSION.assets_dir
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

COLORS = {
    "blue": "#4285F4",
    "blue_dark": "#1A73E8",
    "red": "#EA4335",
    "red_dark": "#C5221F",
    "yellow": "#FBBC04",
    "yellow_dark": "#B06000",
    "green": "#34A853",
    "green_dark": "#137333",
    "dark": "#202124",
    "muted": "#5F6368",
    "border": "#DADCE0",
    "surface": "#F8F9FA",
}

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#DADCE0",
    "axes.linewidth": 1.0,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
})


def _find_dataset_dir() -> Path:
    ext = WORK_DIR / "extracted_dataset"
    if ext.exists():
        m = list(ext.rglob("ready_to_train.json"))
        if m:
            return m[0].parent
    p06_df = SESSION.course_dir / "materials" / "P06 Half-Project" / "workspace" / "dataset-final"
    if (p06_df / "ready_to_train.json").exists():
        return p06_df
    raise FileNotFoundError("dataset-final/ tidak ditemukan di workspace P07 maupun P06!")


def _save_fig(fig: plt.Figure, out_path: Path, dpi: int = 210) -> None:
    fig.savefig(out_path, dpi=dpi, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)


def _save_thumb(src_path: Path, dst_path: Path, size: int = 220) -> None:
    with Image.open(src_path) as im:
        im = im.convert("RGB")
        # Crop away uniform letterbox gray borders slightly for crisp square thumbnails
        w, h = im.size
        crop_x = int(w * 0.125)
        cropped = im.crop((crop_x, 0, w - crop_x, h))
        cw, ch = cropped.size
        side = min(cw, ch)
        top = max(0, int((ch - side) * 0.42))
        sq = cropped.crop((0, top, side, top + side)).resize((size, size), Image.Resampling.LANCZOS)
        sq.save(dst_path, quality=92)


def main() -> None:
    required_json = [
        RESULTS_DIR / "01_baseline_majority.json",
        RESULTS_DIR / "02_selection_histories.json",
        RESULTS_DIR / "02_winner_selection.json",
        RESULTS_DIR / "03_training_comparison.json",
        RESULTS_DIR / "04_eval_report.json",
        RESULTS_DIR / "model_card.json",
    ]
    missing = [p.name for p in required_json if not p.exists()]
    if missing:
        raise SystemExit(
            f"Artefak hasil eksekusi notebook belum lengkap di {RESULTS_DIR}: {missing}\n"
            f"Jalankan eksekusi half-code-project-2.ipynb terlebih dahulu!"
        )

    data_dir = _find_dataset_dir()
    manifest = json.loads((data_dir / "ready_to_train.json").read_text(encoding="utf-8"))
    baseline = json.loads((RESULTS_DIR / "01_baseline_majority.json").read_text(encoding="utf-8"))
    sel_hist = json.loads((RESULTS_DIR / "02_selection_histories.json").read_text(encoding="utf-8"))
    winner_sel = json.loads((RESULTS_DIR / "02_winner_selection.json").read_text(encoding="utf-8"))
    train_cmp = json.loads((RESULTS_DIR / "03_training_comparison.json").read_text(encoding="utf-8"))
    eval_rep = json.loads((RESULTS_DIR / "04_eval_report.json").read_text(encoding="utf-8"))
    model_card = json.loads((RESULTS_DIR / "model_card.json").read_text(encoding="utf-8"))

    df_sel = pd.read_csv(RESULTS_DIR / "02_model_selection.csv")
    df_hA = pd.read_csv(RESULTS_DIR / "03_training_history_runA.csv")
    df_hB = pd.read_csv(RESULTS_DIR / "03_training_history_runB.csv")
    df_preds = pd.read_csv(RESULTS_DIR / "04_test_predictions.csv")
    df_split = pd.read_csv(data_dir / "split_log.csv")

    classes = list(manifest["classes"])
    cls_labels = [c.title() for c in classes]

    # 1. Character thumbnails + Polos/Ramai sample thumbnails (from dataset-final/)
    for cname in classes:
        sub = df_split[(df_split["kelas"] == cname) & (df_split["kondisi"] == "polos")]
        if len(sub) == 0:
            sub = df_split[df_split["kelas"] == cname]
        rel = str(sub.iloc[0]["exported_path"]).replace("\\", "/")
        _save_thumb(data_dir / rel, ASSETS_DIR / f"thumb_{cname}.jpg", size=220)

    p_row = df_split[df_split["kondisi"] == "polos"].iloc[0]
    r_row = df_split[df_split["kondisi"] == "ramai"].iloc[0]
    _save_thumb(data_dir / str(p_row["exported_path"]).replace("\\", "/"), ASSETS_DIR / "sample_polos.jpg", size=220)
    _save_thumb(data_dir / str(r_row["exported_path"]).replace("\\", "/"), ASSETS_DIR / "sample_ramai.jpg", size=220)

    # Copy augmentation preview directly from notebook output
    aug_src = RESULTS_DIR / "figures" / "03_augmentation_preview.png"
    if aug_src.exists():
        shutil.copy2(aug_src, ASSETS_DIR / "augmentation_preview.png")

    # 2. Batch preview (2x4 real train photos, letterbox 512x512)
    fig, axes = plt.subplots(2, 4, figsize=(11.2, 4.7))
    tr_sub = df_split[df_split["split"] == "train"].reset_index(drop=True)
    picks = []
    for ci, cname in enumerate(classes):
        cand_rows = tr_sub[tr_sub["kelas"] == cname]
        picks.append(cand_rows.iloc[0])
        if len(picks) < 8 and len(cand_rows) > 1:
            picks.append(cand_rows.iloc[-1])
    picks = picks[:8]
    for ax, row in zip(axes.flat, picks):
        with Image.open(data_dir / str(row["exported_path"]).replace("\\", "/")) as im:
            ax.imshow(im.convert("RGB"))
        ax.set_title(f"{str(row['kelas']).title()} ({row['kondisi']})", fontsize=9.0, fontweight="bold", color=COLORS["dark"])
        ax.set_xticks([]); ax.set_yticks([])
        for sp_b in ax.spines.values():
            sp_b.set_edgecolor(COLORS["blue"] if row["kondisi"] == "polos" else COLORS["red"])
            sp_b.set_linewidth(1.5)
    fig.suptitle("Sampel Batch Input train_ds: 512×512 Letterbox (Test Set Terkunci)", fontsize=10.5, fontweight="bold", color=COLORS["dark"], y=0.99)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "batch_preview.png")

    # 3. 5-Candidate Small Multiples Selection Curves (S14)
    fig, axes = plt.subplots(1, 5, figsize=(13.6, 3.35), sharey=True)
    cand_cols = ["#5F6368", "#4285F4", "#34A853", "#FBBC04", "#EA4335"]
    for ax, (_, row), col in zip(axes, df_sel.iterrows(), cand_cols):
        h = sel_hist[row["key"]]
        ep = h["epochs"]
        is_win = bool(row["selected"])
        ax.plot(ep, h["accuracy"], color="#1A73E8", lw=1.7, label="Train")
        ax.plot(ep, h["val_accuracy"], color=col, lw=2.3, ls="--", label="Val")
        ax.axvline(h["best_epoch"], color="#9AA0A6", ls=":", lw=1.2)
        title_str = f"{row['code']} ★" if is_win else f"{row['code']}"
        ax.set_title(f"{title_str} (Val {row['val_acc']:.1f}%)", fontsize=9.6, fontweight="bold",
                     color=COLORS["green_dark"] if is_win else COLORS["dark"])
        ax.set_xlabel("Epoch", fontsize=8.4)
        ax.set_ylim(0, 106)
        ax.grid(alpha=0.25)
        if is_win:
            for sp_b in ax.spines.values():
                sp_b.set_edgecolor(COLORS["green"])
                sp_b.set_linewidth(2.2)
    axes[0].set_ylabel("Accuracy (%)", fontsize=9, fontweight="bold")
    axes[0].legend(fontsize=8, loc="lower right")
    fig.suptitle("Kurva Train vs Validation 5 Kandidat CNN (Garis Titik = Best Val Loss)", fontsize=10.8, fontweight="bold", color=COLORS["dark"], y=1.02)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "selection_curves_5cand.png")

    # 4. Callbacks Timeline Chart on Selected Run (S18)
    sel_run_tag = train_cmp["selected_run"]
    df_win_h = df_hB if sel_run_tag == "runB" else df_hA
    run_info = train_cmp[sel_run_tag]
    ep_w = df_win_h["epoch"].values + 1
    vl_w = df_win_h["val_loss"].values
    tl_w = df_win_h["loss"].values
    lr_col = "learning_rate" if "learning_rate" in df_win_h.columns else ("lr" if "lr" in df_win_h.columns else None)
    lr_w = df_win_h[lr_col].values if lr_col else np.full_like(vl_w, float(train_cmp["winner_arch"]["lr"]))
    best_ep_w = int(run_info["best_epoch"])
    best_vl_w = float(run_info["best_val_loss"])

    fig, ax1 = plt.subplots(figsize=(10.5, 3.6))
    ax1.plot(ep_w, tl_w, color="#4285F4", lw=1.9, alpha=0.85, label="Train Loss")
    ax1.plot(ep_w, vl_w, color="#EA4335", lw=2.5, label="Validation Loss")
    ax1.scatter([best_ep_w], [best_vl_w], color="#34A853", s=95, zorder=5, edgecolor="#202124", lw=1.2,
                label=f"ModelCheckpoint & EarlyStopping Restore (Ep {best_ep_w}, val_loss={best_vl_w:.3f})")
    ax1.axvline(best_ep_w, color="#34A853", ls="--", lw=1.4)

    drop_eps = [int(ep_w[i]) for i in range(1, len(lr_w)) if lr_w[i] < lr_w[i - 1] * 0.99]
    for di, dep in enumerate(drop_eps):
        ax1.axvline(dep, color="#FBBC04", ls=":", lw=1.6, label="ReduceLROnPlateau (LR ×0.5)" if di == 0 else None)

    ax1.set_xlabel("Epoch", fontsize=9.5, fontweight="bold")
    ax1.set_ylabel("Loss (Cross-Entropy)", fontsize=9.5, fontweight="bold")
    ax1.set_title(f"Rekaman Nyata 3 Callbacks pada {run_info['label']} (Total {len(ep_w)} Epoch)", fontsize=10.5, fontweight="bold", color=COLORS["dark"])
    ax1.legend(fontsize=8.3, loc="upper right")
    ax1.grid(alpha=0.25)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "training_callbacks_timeline.png")

    # 5. Run A vs Run B Curves (S20)
    epA = df_hA["epoch"].values + 1
    epB = df_hB["epoch"].values + 1
    fig, axes = plt.subplots(1, 2, figsize=(11.8, 3.75))
    axes[0].plot(epA, df_hA["loss"], color="#4285F4", lw=1.6, alpha=0.65, label="Run A Train")
    axes[0].plot(epA, df_hA["val_loss"], color="#1A73E8", lw=2.3, ls="--", label=f"Run A Val (Ep*={train_cmp['runA']['best_epoch']})")
    axes[0].plot(epB, df_hB["loss"], color="#34A853", lw=1.6, alpha=0.65, label="Run B Train")
    axes[0].plot(epB, df_hB["val_loss"], color="#137333", lw=2.3, ls="--", label=f"Run B Val (Ep*={train_cmp['runB']['best_epoch']})")
    axes[0].set_title("Kurva Loss: Run A (Tanpa Aug) vs Run B (Aug)", fontsize=10.0, fontweight="bold")
    axes[0].set_xlabel("Epoch", fontsize=8.8); axes[0].set_ylabel("Loss", fontsize=8.8)
    axes[0].legend(fontsize=7.9); axes[0].grid(alpha=0.25)

    axes[1].plot(epA, df_hA["accuracy"] * 100, color="#4285F4", lw=1.6, alpha=0.65, label="Run A Train")
    axes[1].plot(epA, df_hA["val_accuracy"] * 100, color="#1A73E8", lw=2.3, ls="--", label=f"Run A Val ({train_cmp['runA']['val_acc']:.1f}%)")
    axes[1].plot(epB, df_hB["accuracy"] * 100, color="#34A853", lw=1.6, alpha=0.65, label="Run B Train")
    axes[1].plot(epB, df_hB["val_accuracy"] * 100, color="#137333", lw=2.3, ls="--", label=f"Run B Val ({train_cmp['runB']['val_acc']:.1f}%)")
    axes[1].set_title("Kurva Accuracy (%): Run A vs Run B", fontsize=10.0, fontweight="bold")
    axes[1].set_xlabel("Epoch", fontsize=8.8); axes[1].set_ylabel("Accuracy (%)", fontsize=8.8)
    axes[1].set_ylim(0, 106); axes[1].legend(fontsize=7.9); axes[1].grid(alpha=0.25)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "training_runA_vs_runB.png")

    # 6. Confusion Matrix 5x5 (S26)
    cm = np.array(eval_rep["overall"]["confusion_matrix"])
    fig, ax = plt.subplots(figsize=(5.5, 4.7))
    ax.imshow(cm, cmap="Blues", vmin=0, vmax=max(int(cm.max()), 1))
    ax.set_xticks(range(len(classes))); ax.set_xticklabels(cls_labels, fontsize=9.5, fontweight="bold")
    ax.set_yticks(range(len(classes))); ax.set_yticklabels(cls_labels, fontsize=9.5, fontweight="bold")
    ax.set_xlabel("Prediksi Model CNN", fontsize=10, fontweight="bold", labelpad=8)
    ax.set_ylabel("Label Sebenarnya", fontsize=10, fontweight="bold", labelpad=8)
    ax.set_title(f"Confusion Matrix Test Set ({eval_rep['overall']['total']} Foto)", fontsize=10.8, fontweight="bold", pad=10)
    for r in range(len(classes)):
        for c in range(len(classes)):
            v = int(cm[r, c])
            ax.text(c, r, str(v), ha="center", va="center", fontsize=13, fontweight="bold",
                    color="white" if v > cm.max() * 0.55 else "#202124")
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "confusion_matrix_5x5.png")

    # 7. Polos vs Ramai Bar Chart (S29)
    fig, ax = plt.subplots(figsize=(6.8, 3.8))
    x = np.arange(2)
    w = 0.34
    p_vals = [eval_rep["polos"]["accuracy"], eval_rep["polos"]["macro_f1"]]
    r_vals = [eval_rep["ramai"]["accuracy"], eval_rep["ramai"]["macro_f1"]]
    b1 = ax.bar(x - w / 2, p_vals, width=w, color=COLORS["green"], edgecolor="#202124", lw=0.8, label=f"Polos (n={eval_rep['polos']['total']})")
    b2 = ax.bar(x + w / 2, r_vals, width=w, color=COLORS["red"], edgecolor="#202124", lw=0.8, label=f"Ramai (n={eval_rep['ramai']['total']})")
    ax.set_xticks(x); ax.set_xticklabels(["Accuracy (%)", "Macro F1-Score (%)"], fontsize=10, fontweight="bold")
    ax.set_ylim(0, 110); ax.set_ylabel("Skor (%)", fontsize=9.5, fontweight="bold")
    ax.set_title(f"Polos vs Ramai — Gap Accuracy = {eval_rep['gap_polos_minus_ramai']['accuracy_pp']:+.1f} pp", fontsize=10.5, fontweight="bold")
    ax.legend(fontsize=9); ax.grid(axis="y", alpha=0.25)
    for bars in (b1, b2):
        for b in bars:
            h_v = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, h_v + 2.2, f"{h_v:.1f}%", ha="center", fontweight="bold", fontsize=9.5)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "polos_vs_ramai_bar.png")

    # 8. Bootstrap CI 95% Error Bar Chart (S30)
    ci = eval_rep["bootstrap_ci95"]
    fig, ax = plt.subplots(figsize=(7.6, 3.85))
    items_ci = [
        ("Overall Acc\n(n=40)", ci["overall_accuracy"], COLORS["blue"]),
        ("Overall F1\n(n=40)", ci["overall_macro_f1"], COLORS["blue_dark"]),
        ("Polos Acc\n(n=20)", ci["polos_accuracy"], COLORS["green"]),
        ("Ramai Acc\n(n=20)", ci["ramai_accuracy"], COLORS["red"]),
    ]
    labels_ci = [it[0] for it in items_ci]
    pts = [it[1]["point"] for it in items_ci]
    los = [it[1]["point"] - it[1]["ci_low"] for it in items_ci]
    his = [it[1]["ci_high"] - it[1]["point"] for it in items_ci]
    cols_ci = [it[2] for it in items_ci]
    bars = ax.bar(labels_ci, pts, yerr=[los, his], capsize=7, width=0.52, color=cols_ci,
                  edgecolor="#202124", lw=0.8, error_kw={"lw": 1.8, "ecolor": "#202124"})
    ax.axhline(eval_rep["baseline_majority"]["test_accuracy"], color="#5F6368", ls="--", lw=1.3,
               label=f"Baseline Majority ({eval_rep['baseline_majority']['test_accuracy']:.1f}%)")
    ax.set_ylim(0, 114); ax.set_ylabel("Skor (%) + CI 95%", fontsize=9.5, fontweight="bold")
    ax.set_title("Bootstrap Confidence Interval 95% (1.000 Resample · Data Kecil = Rentang Lebar)", fontsize=10.2, fontweight="bold")
    ax.legend(fontsize=8.5, loc="upper right"); ax.grid(axis="y", alpha=0.25)
    for b, it in zip(bars, items_ci):
        hi = it[1]["ci_high"]
        ax.text(b.get_x() + b.get_width() / 2, min(hi + 3.0, 108), f"{it[1]['point']:.1f}%\n[{it[1]['ci_low']:.0f}–{it[1]['ci_high']:.0f}]",
                ha="center", fontsize=8.2, fontweight="bold")
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "bootstrap_ci95.png")

    # 9. Confidence Histogram (S31)
    conf_ok = df_preds.loc[df_preds["correct"], "confidence"].values
    conf_err = df_preds.loc[~df_preds["correct"], "confidence"].values
    fig, ax = plt.subplots(figsize=(7.6, 3.7))
    bins = np.linspace(0, 100, 11)
    if len(conf_ok):
        ax.hist(conf_ok, bins=bins, alpha=0.75, color=COLORS["green"], edgecolor="#202124",
                label=f"Benar (n={len(conf_ok)}, rata-rata {conf_ok.mean():.1f}%)")
    if len(conf_err):
        ax.hist(conf_err, bins=bins, alpha=0.75, color=COLORS["red"], edgecolor="#202124",
                label=f"Salah (n={len(conf_err)}, rata-rata {conf_err.mean():.1f}%)")
    ax.set_xlabel("Confidence Softmax Tertinggi (%)", fontsize=9.5, fontweight="bold")
    ax.set_ylabel("Jumlah Foto", fontsize=9.5, fontweight="bold")
    ax.set_title("Distribusi Confidence Prediksi Benar vs Salah (Test Set)", fontsize=10.4, fontweight="bold")
    ax.legend(fontsize=8.8); ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    _save_fig(fig, ASSETS_DIR / "confidence_hist.png")

    # 10. Softmax Walkthrough Photo (S24) — pick a confident correct prediction
    ok_sorted = df_preds[df_preds["correct"]].sort_values("confidence", ascending=False)
    sm_row = ok_sorted.iloc[0] if len(ok_sorted) else df_preds.iloc[0]
    _save_thumb(data_dir / str(sm_row["file_path"]).replace("\\", "/"), ASSETS_DIR / "softmax_example_photo.jpg", size=260)
    softmax_example = {
        "filename": str(sm_row["filename"]),
        "true_label": str(sm_row["true_class"]).title(),
        "pred_label": str(sm_row["pred_class"]).title(),
        "correct": bool(sm_row["correct"]),
        "kondisi": str(sm_row["kondisi"]),
        "confidence": float(sm_row["confidence"]),
        "probs": [
            {"class": cn, "label": cn.title(), "prob": float(sm_row[f"prob_{cn}"])}
            for cn in classes
        ],
    }

    # 11. Gallery of 8 Test Photos (4 Correct + 4 Wrong, mixed Polos/Ramai) for S32
    ok_p = df_preds[(df_preds["correct"]) & (df_preds["kondisi"] == "polos")].sort_values("confidence", ascending=False)
    ok_r = df_preds[(df_preds["correct"]) & (df_preds["kondisi"] == "ramai")].sort_values("confidence", ascending=False)
    er_p = df_preds[(~df_preds["correct"]) & (df_preds["kondisi"] == "polos")].sort_values("confidence", ascending=False)
    er_r = df_preds[(~df_preds["correct"]) & (df_preds["kondisi"] == "ramai")].sort_values("confidence", ascending=False)

    picks_ok = pd.concat([ok_p.head(2), ok_r.head(2)], ignore_index=True)
    if len(picks_ok) < 4:
        rem = df_preds[(df_preds["correct"]) & (~df_preds["filename"].isin(picks_ok["filename"]))].head(4 - len(picks_ok))
        picks_ok = pd.concat([picks_ok, rem], ignore_index=True)

    picks_er = pd.concat([er_p.head(2), er_r.head(2)], ignore_index=True)
    if len(picks_er) < 4:
        rem = df_preds[(~df_preds["correct"]) & (~df_preds["filename"].isin(picks_er["filename"]))].head(4 - len(picks_er))
        picks_er = pd.concat([picks_er, rem], ignore_index=True)

    gal_df = pd.concat([picks_ok.head(4), picks_er.head(4)], ignore_index=True)
    gallery_items = []
    for gi, (_, r) in enumerate(gal_df.iterrows()):
        tname = f"gallery_test_{gi}.jpg"
        _save_thumb(data_dir / str(r["file_path"]).replace("\\", "/"), ASSETS_DIR / tname, size=200)
        gallery_items.append({
            "img": f"assets/P07/{tname}",
            "filename": str(r["filename"]),
            "true_label": str(r["true_class"]).title(),
            "pred_label": str(r["pred_class"]).title(),
            "correct": bool(r["correct"]),
            "confidence": float(r["confidence"]),
            "kondisi": str(r["kondisi"]),
        })

    # 12. Assemble Run A & Run B epoch histories for Interactive S19 Slider
    def _pack_hist(df_h: pd.DataFrame) -> dict:
        lr_c = "learning_rate" if "learning_rate" in df_h.columns else ("lr" if "lr" in df_h.columns else None)
        return {
            "epochs": (df_h["epoch"].astype(int) + 1).tolist(),
            "loss": [round(float(v), 4) for v in df_h["loss"]],
            "val_loss": [round(float(v), 4) for v in df_h["val_loss"]],
            "accuracy": [round(float(v) * 100.0, 2) for v in df_h["accuracy"]],
            "val_accuracy": [round(float(v) * 100.0, 2) for v in df_h["val_accuracy"]],
            "lr": [float(v) for v in df_h[lr_c]] if lr_c else [float(train_cmp["winner_arch"]["lr"])] * len(df_h),
        }

    zip_path = (WORK_DIR / "FrozenVision_model_results.zip") if (WORK_DIR / "FrozenVision_model_results.zip").exists() else (WORK_DIR / "p07-model-results.zip")
    zip_mb = round(zip_path.stat().st_size / (1024 * 1024), 2) if zip_path.exists() else 0.0

    p07_data = {
        "session_id": SESSION.id,
        "material_folder": SESSION.dir_name,
        "dataset_name": manifest["dataset_name"],
        "seed": manifest["seed"],
        "img_size": manifest["img_size"],
        "batch_size": manifest["batch_size"],
        "total_images": manifest["total_images"],
        "dataset_final_size_mb": manifest["dataset_final_size_mb"],
        "classes": classes,
        "class_labels": cls_labels,
        "splits": manifest["splits"],
        "leakage_audit": manifest["leakage_audit"],
        "baseline": baseline,
        "candidates": df_sel.to_dict(orient="records"),
        "selection_histories": sel_hist,
        "winner_selection": winner_sel,
        "training": {
            "runA": train_cmp["runA"],
            "runB": train_cmp["runB"],
            "selected_run": train_cmp["selected_run"],
            "selected_label": train_cmp["selected_label"],
            "final_model_file": train_cmp["final_model_file"],
            "final_model_size_mb": train_cmp["final_model_size_mb"],
            "history_runA": _pack_hist(df_hA),
            "history_runB": _pack_hist(df_hB),
            "lr_drop_epochs": drop_eps,
        },
        "evaluation": eval_rep,
        "softmax_example": softmax_example,
        "gallery_test": gallery_items,
        "model_card": model_card,
        "results_zip_mb": zip_mb,
    }

    out_json = ASSETS_DIR / "p07_data.json"
    out_json.write_text(json.dumps(p07_data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Aset P07 & p07_data.json berhasil dibangun di {ASSETS_DIR}")


if __name__ == "__main__":
    main()
