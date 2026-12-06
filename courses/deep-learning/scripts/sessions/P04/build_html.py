"""Generate 57-slide interactive HTML5 deck (SSOT) for P04: CNN & Transfer Learning (P02 Standard).

Structure (exact 120.0 minutes across 57 slides):
- Pembuka (S01–S04 · 5.5m): Cover, Agenda+Goals, Recap P03, Q&A #1
- Bab 1 · CNN (S05–S17 · 19.0m): Apa Itu CNN (Dense vs Conv), Bagian Terkecil (Patch & Kernel), 1 Operasi Konvolusi, Sliding Window & Feature Map, Sim #1 Konvolusi Live, Zoom-In Stride/Padding, Banyak Filter+ReLU, Pooling, Q&A #2, Anatomi CNN Utuh, Sim #2 Full CNN, Batas CNN dari Nol
- Bab 2 · Pretrained CNN (S18–S24 · 9.5m): ImageNet & Pretrained Weights, Sim #3 Hierarki Fitur 4 Kedalaman, Sim #4 Zero-Shot, Sim #5 Ruang Fitur PCA, Umum vs Spesifik, Q&A #3
- Bab 3 · Transfer Learning (S25–S34 · 15.0m): Definisi, Sim #6 Bedah Kepala, Zoom-In A/B/C (GAP, Dropout, Dense 5), Q&A #4, Sim #7 FE vs FT, Matriks 2×2, Sim #8 Balapan Training Nyata
- Bab 4 · Penskalaan Input, BatchNorm & Simulasi (S35–S39 · 9.5m): Sim #9 Lab preprocess_input, BatchNorm training=False, Keputusan Proyek, Ultimate Sim End-to-End
- Evaluasi (S40–S48 · 7.5m): Cover Evaluasi, Kuis 1–5, Kamus 16 Istilah, Referensi 1/2 & 2/2
- Hands-On (S49–S55 · 51.0m): Cover Hands-On + 6 Langkah Visual-First
- Penutup (S56–S57 · 3.0m): 3 Poin Utama Putih + Closing Putih Google I/O
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from _sim_js import build_sim_js  # noqa: E402
from _slides_eval_ho import build_eval_and_ho_slides  # noqa: E402
from _slides_teori import build_teori_slides  # noqa: E402
from core.html_shell import write_deck_html  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P04")
FOOTER = SESSION.short_title
ASSETS_DIR = SESSION.assets_dir

EXTRA_CSS = """
    .ds-chip-row { display: grid; grid-template-columns: repeat(5, 1fr); gap: 5px; }
    .ds-chip {
      display: flex; flex-direction: column; align-items: center; gap: 2px;
      padding: 4px; border-radius: 9px; border: 1.5px solid #E0E3E7;
      background: #FFFFFF; cursor: pointer; text-align: center;
      transition: border-color 0.28s ease, background 0.28s ease, box-shadow 0.28s ease;
    }
    .ds-chip:hover { border-color: #4285F4; background: #F8FAFF; }
    .ds-chip.active { border-color: #1A73E8; background: #E8F0FE; box-shadow: 0 2px 8px rgba(26,115,232,0.16); }
    .ds-chip img { width: 28px; height: 28px; border-radius: 6px; object-fit: cover; border: 1.5px solid #DADCE0; }
    .ds-chip .c-name { font-family: var(--font-title); font-size: 9.2px; font-weight: 700; color: #202124; line-height: 1.1; }

    .prob-row { display: grid; grid-template-columns: 82px 1fr 54px; gap: 8px; align-items: center; font-size: 12px; }
    .prob-track { height: 15px; background: #ECEFF1; border-radius: 999px; overflow: hidden; border: 1px solid #DADCE0; }
    .prob-fill { height: 100%; border-radius: 999px; transition: width 0.55s cubic-bezier(0.22, 1, 0.36, 1); }

    .pipe-node {
      background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 10px;
      padding: 7px 6px; text-align: center; transition: all 0.45s ease;
    }
    .pipe-node .pn-ttl { font-family: var(--font-title); font-size: 10.6px; font-weight: 700; color: #202124; line-height: 1.2; }
    .pipe-node .pn-shp { font-family: var(--font-code); font-size: 9.6px; font-weight: 700; color: #1A73E8; margin-top: 2px; }
    .pipe-node .pn-sub { font-size: 9px; color: #5F6368; margin-top: 1px; }
    .pipe-node.active-node { background: #E8F0FE; border-color: #1A73E8; box-shadow: 0 0 0 2.5px rgba(66,133,244,0.35); transform: translateY(-2px); }
    .pipe-node.done-node { background: #E6F4EA; border-color: #34A853; }
    .pipe-node.done-node .pn-shp { color: #137333; }

    /* Balanced full-height left columns in simulator slides (zero vertical voids) */
    .split-40-60 > div:first-child > .sync-card,
    #fm-depth-cards > .sync-card { flex: 1; justify-content: center; }
    #fm-depth-cards { flex: 1; }
    #sim-conv-slide .sync-card,
    #sim-cnn-slide .sync-card,
    #sim-pca-slide .sync-card { justify-content: flex-start; }

    /* Print-safe subtle continuous animations (P02 Standard) */
    @keyframes scanSlide {
      0%   { transform: translate(0, 0); }
      25%  { transform: translate(22px, 0); }
      50%  { transform: translate(44px, 0); }
      75%  { transform: translate(22px, 22px); }
      100% { transform: translate(0, 0); }
    }
    .anim-scan-box { animation: scanSlide 3.6s ease-in-out infinite; }
    @keyframes pulseArrow {
      0%, 100% { transform: translateX(0); opacity: 1; }
      50%      { transform: translateX(4px); opacity: 0.78; }
    }
    .anim-pulse-arrow { animation: pulseArrow 2.8s ease-in-out infinite; }
    @media print {
      .anim-scan-box, .anim-pulse-arrow { animation: none !important; opacity: 1 !important; transform: none !important; }
    }
"""


def main() -> None:
    data_path = ASSETS_DIR / "p04_data.json"
    if not data_path.exists():
        raise SystemExit(f"Jalankan build_assets.py terlebih dulu! Tidak ditemukan: {data_path}")
    d = json.loads(data_path.read_text(encoding="utf-8"))

    slides = build_teori_slides(d, FOOTER) + build_eval_and_ho_slides(d, FOOTER)
    slides_html = "\n".join(slides)
    extra_js = build_sim_js(d)

    out_path, total = write_deck_html(
        SESSION,
        slides_html,
        extra_css=EXTRA_CSS,
        extra_js=extra_js,
    )
    print(f"HTML P04 terbangun: {out_path} ({total} slide)")


if __name__ == "__main__":
    main()
