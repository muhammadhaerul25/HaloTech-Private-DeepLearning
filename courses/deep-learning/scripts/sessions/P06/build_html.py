"""Generate 24-slide CRISP-DM Project Guideline HTML5 deck (`half-guideline-project.html`)
for Half Project: Klasifikasi Karakter Disney Frozen (CRISP-DM Phase 1 -> Phase 3).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from _slides_crisp import build_crisp_slides  # noqa: E402
from core.html_shell import write_deck_html  # noqa: E402
from core.registry import get_session  # noqa: E402

SESSION = get_session("P06")
FOOTER = SESSION.short_title
ASSETS_DIR = SESSION.assets_dir

EXTRA_CSS = """
    .cover-grid { display: grid; gap: 22px; align-items: center; flex: 1; min-height: 0; }
    .gate-pill { display: inline-flex; align-items: center; gap: 5px; padding: 4px 10px; border-radius: 8px; font-family: var(--font-code); font-size: 10.2px; font-weight: 700; }
    .gate-ok { background: #E6F4EA; color: #137333; border: 1px solid #A8DAB5; }
    .gate-bad { background: #FCE8E6; color: #C5221F; border: 1px solid #F6AEA9; }
"""


def main() -> None:
    data_path = ASSETS_DIR / "p06_data.json"
    if not data_path.exists():
        raise SystemExit(f"Jalankan build_assets.py terlebih dulu! Tidak ditemukan: {data_path}")
    d = json.loads(data_path.read_text(encoding="utf-8"))

    slides = build_crisp_slides(d, FOOTER)
    slides_html = "\n".join(slides)

    out_path, total = write_deck_html(
        SESSION,
        slides_html,
        extra_css=EXTRA_CSS,
        extra_js="",
    )
    print(f"HTML Half Project Guideline terbangun: {out_path} ({total} slide)")


if __name__ == "__main__":
    main()
