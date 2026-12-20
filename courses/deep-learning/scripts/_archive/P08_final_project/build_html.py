"""Generate 43-slide Structured Step-by-Step Project Guide HTML5 deck (`final-guideline-project.html`)
for P08 Final Project: Error Analysis, Grad-CAM & Model Deployment (100% CNN).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from _sim_js import build_sim_js  # noqa: E402
from _slides_final import build_final_slides  # noqa: E402
from core.html_shell import write_deck_html  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P08")
FOOTER = SESSION.short_title
ASSETS_DIR = SESSION.assets_dir

EXTRA_CSS = """
    .cover-grid { display: grid; gap: 22px; align-items: center; flex: 1; min-height: 0; }
    .badge-pill {
      display: inline-flex; align-items: center; gap: 8px;
      padding: 6px 14px; border-radius: 999px;
      background: rgba(255,255,255,0.92); border: 1px solid #DADCE0;
      box-shadow: 0 2px 8px rgba(32,33,36,0.06);
      font-family: var(--font-title); font-size: 11px; font-weight: 700;
      letter-spacing: 0.06em; color: #3C4043;
    }
    .dot-group { display: inline-flex; align-items: center; gap: 4px; }
    .dot-group span { width: 8px; height: 8px; border-radius: 50%; display: inline-block; }
    .d-b { background: #4285F4; } .d-r { background: #EA4335; } .d-y { background: #FBBC04; } .d-g { background: #34A853; }
    .bar-4color {
      position: absolute; top: 0; left: 0; right: 0; height: 5px;
      background: linear-gradient(90deg, #4285F4 0% 25%, #EA4335 25% 50%, #FBBC04 50% 75%, #34A853 75% 100%);
    }
    .cover-orb-br {
      position: absolute; right: -80px; bottom: -80px; width: 260px; height: 260px;
      border-radius: 50%; border: 26px solid rgba(52,168,83,0.08); pointer-events: none;
    }
    .card.tint-blue .pill.blue { background: #FFFFFF; border: 1px solid #C6DAFC; }
    .card.tint-red .pill.red { background: #FFFFFF; border: 1px solid #F6AEA9; }
    .card.tint-yellow .pill.yellow { background: #FFFFFF; border: 1px solid #FDE293; }
    .card.tint-green .pill.green { background: #FFFFFF; border: 1px solid #A8DAB5; }
    .card.tint-green code, .card.tint-blue code, .card.tint-yellow code { background: rgba(255,255,255,0.88); }
    .gate-pill { display: inline-flex; align-items: center; gap: 5px; padding: 4px 10px; border-radius: 8px; font-family: var(--font-code); font-size: 10.2px; font-weight: 700; }
    .gate-ok { background: #E6F4EA; color: #137333; border: 1px solid #A8DAB5; }
    .gate-bad { background: #FCE8E6; color: #C5221F; border: 1px solid #F6AEA9; }
    .cand-btn {
      cursor: pointer; transition: all 0.16s ease; text-align: left;
      border: 1.5px solid #DADCE0; border-radius: 12px; padding: 10px 12px; background: #FFF;
      display: flex; flex-direction: column; gap: 3px; width: 100%;
    }
    .cand-btn:hover { transform: translateY(-1px); border-color: #4285F4; }
    .tbl-clean { width: 100%; border-collapse: collapse; font-size: 11.4px; }
    .tbl-clean th {
      background: #F1F3F4; color: #202124; font-family: var(--font-title); font-weight: 700;
      padding: 6px 8px; text-align: left; border-bottom: 2px solid #DADCE0; font-size: 10.4px;
    }
    .tbl-clean td { padding: 6px 8px; border-bottom: 1px solid #ECEFF1; color: #202124; vertical-align: middle; }
    .vid-wrap {
      position: relative; width: 100%; display: flex; align-items: center; justify-content: center;
      border-radius: 11px; overflow: hidden; background: #FFF;
    }
    .vid-live { width: 100%; height: auto; display: block; border-radius: 10px; object-fit: contain; }
    .vid-print-poster { display: none; width: 100%; height: auto; border-radius: 10px; object-fit: contain; }
    .illus-box {
      background: #FFFFFF; border-radius: 10px; padding: 6px;
      display: flex; align-items: center; justify-content: center;
      border: 1px solid rgba(32,33,36,0.08);
    }
    .illus-box img { max-width: 100%; object-fit: contain; display: block; border-radius: 6px; }
    .ico-badge {
      width: 34px; height: 34px; border-radius: 9px; flex-shrink: 0;
      display: inline-flex; align-items: center; justify-content: center;
      background: #FFFFFF; border: 1.5px solid #DADCE0;
    }
    @media print {
      .vid-live { display: none !important; }
      .vid-print-poster { display: block !important; }
    }
"""


def main() -> None:
    data_path = ASSETS_DIR / "p08_data.json"
    if not data_path.exists():
        raise SystemExit(f"Jalankan build_assets.py terlebih dulu! Tidak ditemukan: {data_path}")
    d = json.loads(data_path.read_text(encoding="utf-8"))

    slides = build_final_slides(d, FOOTER)
    slides_html = "\n".join(slides)
    extra_js = build_sim_js(d)

    out_path, total = write_deck_html(
        SESSION,
        slides_html,
        extra_css=EXTRA_CSS,
        extra_js=extra_js,
    )
    print(f"HTML Final Project Guideline terbangun: {out_path} ({total} slide)")


if __name__ == "__main__":
    main()
