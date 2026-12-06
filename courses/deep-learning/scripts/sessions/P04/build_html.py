"""Generate 48-slide beginner-friendly HTML5 deck (SSOT) for P04: CNN & Transfer Learning (P02 Standard).

Structure (exact 120.0 minutes = 60.0m Teori & Kuis + 60.0m Hands-On & Penutup across 48 slides):
- Pembuka (S01–S04 · 6.5m): Cover, Agenda+Goals, Recap P02–P03, Q&A #1
- Bab 1 · Cara Kerja CNN (S05–S15 · 18.0m): Mengapa CNN vs Dense, #1 Patch 3×3, #2 Kernel 3×3, #3 Konvolusi & Feature Map, Sim #1 Live + YouTube, Stride/Padding/Banyak Filter/ReLU, MaxPooling 2×2, Penggabungan Anatomi CNN Utuh, Sim #2 Aliran CNN, Batas CNN Dari Nol
- Bab 2 · Pretrained CNN (S16–S20 · 9.0m): ImageNet & Pretrained Weights, Sim #3 Feature Map 4 Kedalaman, Sim #4 Uji Zero-Shot, Q&A #2
- Bab 3 · Transfer Learning (S21–S26 · 12.0m): Konsep Inti 3 Langkah, Sim #5 Rakit Model, Feature Extraction vs Fine-Tuning, Sim #6 Bukti Nyata, Q&A #3
- Bab 4 · Skala Input, BatchNorm & Alur End-to-End (S27–S30 · 7.5m): Sim #7 preprocess_input [-1,+1], Aturan #2 training=False, Rangkuman Alur Utuh End-to-End
- Evaluasi (S31–S39 · 7.0m): Cover Evaluasi, Kuis 1–5, Kamus 12 Istilah Esensial, Referensi 1/2 & 2/2
- Hands-On (S40–S46 · 57.0m): Cover Hands-On + 6 Langkah Visual-First (4 × 9.0m + 2 × 10.0m)
- Penutup (S47–S48 · 3.0m): 3 Poin Utama Putih + Closing Putih Google I/O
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
    .cover-grid { display: grid; gap: 22px; align-items: center; flex: 1; min-height: 0; }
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

    /* Full CNN End-to-End Simulator Controls (P02 Panorama Standard) */
    .fcnn-char-btn { display: inline-flex; align-items: center; gap: 4px; padding: 2.5px 7px 2.5px 3px; border-radius: 999px; border: 1.5px solid #DADCE0; background: #FFFFFF; font-family: var(--font-title); font-size: 9.6px; font-weight: 700; color: #3C4043; cursor: pointer; transition: all 0.16s ease; }
    .fcnn-char-btn:hover { border-color: #4285F4; background: #F8FAFF; }
    .fcnn-char-btn.active { border-color: #1A73E8; background: #E8F0FE; color: #1A73E8; box-shadow: 0 2px 6px rgba(26,115,232,0.18); }
    .fcnn-char-btn img { width: 18px; height: 18px; border-radius: 50%; object-fit: cover; border: 1.5px solid #DADCE0; }
    .fcnn-char-dot { width: 7px; height: 7px; border-radius: 50%; display: inline-block; flex-shrink: 0; border: 1px solid rgba(0,0,0,0.12); }
    .fcnn-stage-card { cursor: pointer; }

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
