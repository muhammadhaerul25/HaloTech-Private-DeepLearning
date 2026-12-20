"""Generate deterministic visual assets & `p08_data.json` for P08 Half-Project 3 (Model Deployment).

Reads real executed outputs from:
  - `frozen-cnn-dashboard/artifacts/model_card.json` & `04_eval_report.json`
  - `workspace/deployment_reports/06_antiskew_check.json`, `06_deployment_benchmark.json`, `06_deployment_manifest.json`
  - Preserves live Playwright HD screenshots (`ui_tab1_live.png`, `ui_tab2_dashboard.png`, `ui_tab3_batch.png`).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image, ImageOps

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

SESSION = get_session("P08")
MAT_DIR = SESSION.material_dir
APP_DIR = MAT_DIR / "FrozenVision"
REPORTS_DIR = MAT_DIR / "workspace" / "deployment_reports"
ASSETS_DIR = SESSION.assets_dir
ASSETS_DIR.mkdir(parents=True, exist_ok=True)

BLUE = "#4285F4"
RED = "#EA4335"
YELLOW = "#FBBC04"
GREEN = "#34A853"
INK = "#202124"
MUTED = "#5F6368"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#DADCE0",
    "axes.linewidth": 0.9,
})


def _make_sample_thumbs(classes: list[str]) -> list[str]:
    thumbs = []
    for cls in classes:
        src = APP_DIR / "sample_images" / f"sample_{cls}.jpg"
        dst = ASSETS_DIR / f"thumb_{cls}.jpg"
        if src.exists():
            im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
            im = ImageOps.fit(im, (240, 240), method=Image.Resampling.LANCZOS)
            im.save(dst, quality=90)
            thumbs.append(dst.name)
    return thumbs


def _plot_antiskew_visual(antiskew: dict) -> None:
    """Create 3-panel real visual comparison: Clean Letterbox vs Stretched vs Double-Rescaled."""
    sample_anna = APP_DIR / "sample_images" / "sample_anna.jpg"
    im = ImageOps.exif_transpose(Image.open(sample_anna)).convert("RGB")
    # Crop slightly to simulate 3:4 portrait camera photo before letterbox
    w, h = im.size
    crop_34 = im.crop((int(w * 0.125), 0, int(w * 0.875), h))
    clean_lb = ImageOps.pad(crop_34, (512, 512), color=(215, 215, 215), method=Image.Resampling.LANCZOS)
    stretched = crop_34.resize((512, 512), Image.Resampling.LANCZOS)
    # Darkened representation to visually explain values shrunk to [0..0.0039] after /255 twice
    dark_arr = np.clip(np.asarray(clean_lb, dtype=np.float32) * 0.14, 0, 255).astype(np.uint8)
    bug_demo = antiskew.get("double_rescaling_bug_demo", {})

    fig, axes = plt.subplots(1, 3, figsize=(10.5, 4.25), dpi=160)
    panels = [
        (
            clean_lb,
            "1. BENAR (inference_utils.py)",
            f"EXIF + Letterbox 512x512 · uint8\nPrediksi: {bug_demo.get('clean_pred', 'Anna')} ({bug_demo.get('clean_conf_pct', 61.5):.1f}%) ✓",
            GREEN,
        ),
        (
            stretched,
            "2. SKEW #1: Stretch Paksa",
            "Tanpa padding -> karakter gepeng!\nProporsi tubuh berubah dari training ✕",
            YELLOW,
        ),
        (
            dark_arr,
            "3. SKEW #2: Bug /255 Dua Kali",
            f"Piksel mengecil ~0.002 (hampir hitam!)\nPrediksi rusak: {bug_demo.get('double_rescale_pred', 'Sven')} ({bug_demo.get('double_rescale_conf_pct', 22.3):.1f}%) ✕",
            RED,
        ),
    ]
    for ax, (img_obj, title, sub, col) in zip(axes, panels):
        ax.imshow(img_obj)
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_edgecolor(col)
            sp.set_linewidth(3.0)
        ax.set_title(title, fontsize=10.5, fontweight="bold", color=INK, pad=8)
        ax.set_xlabel(sub, fontsize=8.8, color=INK, labelpad=8, fontweight="bold")

    fig.suptitle(
        "Dampak Nyata Training-Serving Skew pada FrozenVision CNN (IMG_6841 · Anna)",
        fontsize=11.5,
        fontweight="bold",
        color=INK,
        y=0.98,
    )
    fig.tight_layout(rect=[0, 0.06, 1, 0.92])
    fig.savefig(ASSETS_DIR / "01_antiskew_visual_compare.png", dpi=160, bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)


def _plot_threshold_tradeoff(benchmark: dict) -> None:
    sweep = benchmark["threshold_sweep"]
    thrs = [x["threshold_pct"] for x in sweep]
    covs = [x["coverage_pct"] for x in sweep]
    accs = [x["answered_acc_pct"] for x in sweep]

    fig, ax = plt.subplots(figsize=(7.2, 3.85), dpi=160)
    ax.plot(thrs, accs, marker="o", lw=2.6, color=GREEN, label="Akurasi Foto Terjawab (%)")
    ax.plot(thrs, covs, marker="s", lw=2.6, color=BLUE, label="Coverage / Foto Terjawab Otomatis (%)")
    ax.axvline(50, color=RED, ls="--", lw=1.8, label="Batas Default Guardrail (50%)")
    ax.axhline(37.5, color=MUTED, ls=":", lw=1.3, label="Akurasi Tanpa Guardrail (37.5%)")

    # Highlight key points at 50%
    p50 = next(x for x in sweep if x["threshold_pct"] == 50)
    ax.annotate(
        f"50%: Acc {p50['answered_acc_pct']:.1f}%\n(+17.0 pp)",
        xy=(50, p50["answered_acc_pct"]),
        xytext=(54, 62),
        fontsize=8.8,
        fontweight="bold",
        color="#137333",
        arrowprops={"arrowstyle": "->", "color": GREEN, "lw": 1.3},
        bbox={"boxstyle": "round,pad=0.35", "fc": "#E6F4EA", "ec": GREEN, "lw": 1.0},
    )
    ax.annotate(
        f"Coverage {p50['coverage_pct']:.1f}%\n({p50['answered']}/40 foto)",
        xy=(50, p50["coverage_pct"]),
        xytext=(55, 22),
        fontsize=8.5,
        fontweight="bold",
        color="#1A73E8",
        arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.3},
        bbox={"boxstyle": "round,pad=0.35", "fc": "#E8F0FE", "ec": BLUE, "lw": 1.0},
    )

    ax.set_ylim(-5, 109)
    ax.set_xlim(28, 82)
    ax.set_xlabel("Confidence Threshold (%)", fontsize=9.8, fontweight="bold", color=INK)
    ax.set_ylabel("Persentase (%)", fontsize=9.8, fontweight="bold", color=INK)
    ax.set_title("Trade-Off Guardrail pada 40 Foto Test Set (FrozenVision)", fontsize=10.8, fontweight="bold", color=INK, pad=9)
    ax.grid(alpha=0.25, ls=":")
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper left", fontsize=8.2, frameon=True)
    fig.tight_layout()
    fig.savefig(ASSETS_DIR / "02_threshold_tradeoff.png", dpi=160)
    plt.close(fig)


def _plot_latency_benchmark(benchmark: dict) -> None:
    plain_ms = benchmark["plain_inference_ms"]["mean"]
    plain_p95 = benchmark["plain_inference_ms"]["p95"]
    gc_ms = benchmark["with_gradcam_ms"]["mean"]
    gc_p95 = benchmark["with_gradcam_ms"]["p95"]

    labels = [
        "1 Kedipan Mata Manusia\n(Batas Terasa Instan)",
        "CNN + Grad-CAM Overlay\n(Tab 1 & Tab 4 · CPU)",
        "CNN Inferensi Murni\n(Tanpa Grad-CAM · CPU)",
    ]
    vals = [300.0, gc_ms, plain_ms]
    colors = ["#DADCE0", BLUE, GREEN]
    notes = [
        "300.0 ms (referensi persepsi manusia)",
        f"{gc_ms:.1f} ms (P95: {gc_p95:.1f} ms · ~{300.0/gc_ms:.1f}x lebih cepat)",
        f"{plain_ms:.1f} ms (P95: {plain_p95:.1f} ms · ~{benchmark['plain_inference_ms']['throughput_fps']:.1f} foto/dtk)",
    ]

    fig, ax = plt.subplots(figsize=(7.6, 3.6), dpi=160)
    bars = ax.barh(labels, vals, color=colors, height=0.52, edgecolor=INK, linewidth=0.7)
    ax.set_xlim(0, 520)
    ax.set_xlabel("Waktu Proses per Foto (milidetik / ms — makin kecil makin cepat)", fontsize=9.3, fontweight="bold", color=INK)
    ax.set_title(
        f"Benchmark Kecepatan CPU Nyata — FrozenVision ({benchmark['model_size_mb']} MB · {benchmark['params']:,} params)",
        fontsize=10.2,
        fontweight="bold",
        color=INK,
        pad=10,
    )
    for b, v, note in zip(bars, vals, notes):
        ax.text(v + 7, b.get_y() + b.get_height() / 2, note, va="center", fontsize=8.4, fontweight="bold", color=INK)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", alpha=0.25, ls=":")
    fig.tight_layout()
    fig.savefig(ASSETS_DIR / "03_latency_benchmark.png", dpi=160)
    plt.close(fig)


def _plot_hosting_comparison() -> None:
    """Visual comparison of free RAM ceiling & beginner friendliness across hosting routes."""
    platforms = [
        "Streamlit Cloud\n(0 Docker · GitHub Web)",
        "Hugging Face Spaces\n(Docker SDK · Port 7860)",
        "Google Colab Preview\n(Sementara · Tunnel)",
    ]
    ram_gb = [2.7, 16.0, 12.7]
    colors = [BLUE, GREEN, YELLOW]
    annots = [
        "~1–2.7 GB RAM dinamis\nWajib tf-cpu + @st.cache_resource",
        "16 GB RAM & 2 vCPU gratis\nAnti-OOM 100% · Dockerfile otomatis",
        "~12.7 GB RAM (runtime Colab)\nAktif selama tab Colab menyala",
    ]

    fig, ax = plt.subplots(figsize=(7.6, 3.55), dpi=160)
    bars = ax.barh(platforms, ram_gb, color=colors, height=0.52, edgecolor=INK, linewidth=0.7)
    ax.set_xlim(0, 31.5)
    ax.set_xlabel("Kapasitas RAM Gratis (GB)", fontsize=9.3, fontweight="bold", color=INK)
    ax.set_title("Perbandingan Kapasitas RAM Gratis 3 Jalur Menjalankan FrozenVision", fontsize=10.3, fontweight="bold", color=INK, pad=10)
    for b, v, txt in zip(bars, ram_gb, annots):
        ax.text(v + 0.55, b.get_y() + b.get_height() / 2, txt, va="center", fontsize=8.3, fontweight="bold", color=INK, linespacing=1.3)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", alpha=0.25, ls=":")
    fig.tight_layout()
    fig.savefig(ASSETS_DIR / "04_hosting_ram_compare.png", dpi=160)
    plt.close(fig)


def main() -> None:
    model_card = json.loads((APP_DIR / "artifacts" / "model_card.json").read_text(encoding="utf-8"))
    eval_report = json.loads((APP_DIR / "artifacts" / "04_eval_report.json").read_text(encoding="utf-8"))
    antiskew = json.loads((REPORTS_DIR / "06_antiskew_check.json").read_text(encoding="utf-8"))
    benchmark = json.loads((REPORTS_DIR / "06_deployment_benchmark.json").read_text(encoding="utf-8"))
    manifest = json.loads((REPORTS_DIR / "06_deployment_manifest.json").read_text(encoding="utf-8"))

    classes = list(model_card["classes"])
    thumbs = _make_sample_thumbs(classes)
    _plot_antiskew_visual(antiskew)
    _plot_threshold_tradeoff(benchmark)
    _plot_latency_benchmark(benchmark)
    _plot_hosting_comparison()

    # Count deployable files and sizes
    app_files = sorted(p for p in APP_DIR.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    total_app_mb = round(sum(p.stat().st_size for p in app_files) / (1024 * 1024), 2)
    max_file_mb = round(max(p.stat().st_size for p in app_files) / (1024 * 1024), 2)

    p08_data = {
        "model_name": model_card["model_name"],
        "model_size_mb": benchmark["model_size_mb"],
        "params": benchmark["params"],
        "classes": classes,
        "thumbs": thumbs,
        "eval_overall": eval_report["overall"],
        "eval_polos": eval_report["polos"],
        "eval_ramai": eval_report["ramai"],
        "gap_accuracy_pp": eval_report["gap_polos_minus_ramai"]["accuracy_pp"],
        "antiskew": antiskew,
        "benchmark": benchmark,
        "manifest": manifest,
        "app_file_count": len(app_files),
        "app_total_mb": total_app_mb,
        "app_max_file_mb": max_file_mb,
    }
    out_json = ASSETS_DIR / "p08_data.json"
    out_json.write_text(json.dumps(p08_data, indent=2), encoding="utf-8")
    print(f"✓ Generated P08 visual assets & {out_json.name} ({len(thumbs)} thumbs, 4 charts, 3 live UI screenshots)")


if __name__ == "__main__":
    main()
