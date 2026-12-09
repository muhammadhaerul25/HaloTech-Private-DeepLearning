"""Generate 48-slide beginner-friendly HTML5 deck (SSOT) for P05: Model Selection, Training & Evaluation.

Structure (exact 120.0 minutes = 60.0m Teori & Kuis + 60.0m Hands-On & Penutup across 48 slides):
- Pembuka (S01–S04 · 6.0m): Cover, Agenda+Goals, Recap P04, Q&A #1
- Bab 1 · Model Selection & Parameters (S05–S12 · 14.0m)
- Bab 2 · Model Training: Train, Val, Test & Callbacks (S13–S21 · 15.5m)
- Bab 3 · Model Evaluation: Accuracy, Precision, Recall & F1 (S22–S30 · 17.5m)
- Evaluasi & Kamus & Referensi (S31–S39 · 7.0m)
- Hands-On Visual-First & Penutup (S40–S48 · 60.0m)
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

SESSION = get_session("P05")
FOOTER = SESSION.short_title
ASSETS_DIR = SESSION.assets_dir

EXTRA_CSS = """
    .cover-grid { display: grid; gap: 22px; align-items: center; flex: 1; min-height: 0; }
    .sim-bar { display: flex; flex-wrap: wrap; gap: 7px; align-items: center; }
    .prob-track { height: 15px; background: #ECEFF1; border-radius: 999px; overflow: hidden; border: 1px solid #DADCE0; }
    .prob-fill { height: 100%; border-radius: 999px; transition: width 0.45s cubic-bezier(0.22, 1, 0.36, 1); }
    .split-40-60 > div:first-child > .sync-card { flex: 1; justify-content: center; }
"""


def main() -> None:
    data_path = ASSETS_DIR / "p05_data.json"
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
    print(f"HTML P05 terbangun: {out_path} ({total} slide)")


if __name__ == "__main__":
    main()
