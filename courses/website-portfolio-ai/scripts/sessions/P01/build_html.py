"""Generate 48-slide interactive HTML5 deck (SSOT) for Building Website Portfolio with AI.

Structure (1 pertemuan tunggal · exact 120.0 minutes = 45m Materi & Evaluasi + 75m Hands-On & Penutup · 48 slides):
- Pembuka (S01–S04 · 4.5m): Cover, Agenda+Goals, Mindset Creative Director, Q&A #1
- Bab 1 (S05–S11 · 9.0m): Fondasi Web (HTML/CSS/JS), Sim #1 Sakelar Live, Aturan 6 Detik, Sim #2 Bedah 6 Seksi, Rumus P-A-R, Q&A #2
- Bab 2 (S12–S18 · 9.5m): Kenapa Generik, Formula R-C-S-D-C, Sim #3 Lab Prompt, Sim #4 Interactive Prompt Builder, AI Coding Agent & Folder, Q&A #3
- Bab 3 (S19–S25 · 9.5m): Pola Iterasi 1 Fokus, Sim #5 Lab Debugging 4 Kasus, Sim #6 Uji Responsif HP, 5 Micro-Polish, Etika & Privasi, Q&A #4
- Bab 4 (S26–S30 · 7.5m): Hosting/Domain/HTTPS, Sim #7 Deploy Gratis, Checklist 10 Poin, Ultimate Sim Portfolio AI Studio
- Evaluasi (S31–S39 · 5.0m): Cover Evaluasi, Kuis Cepat 1–5, Kamus 16 Istilah, Referensi 1/2 & 2/2 (0.0m)
- Hands-On (S40–S46 · 72.0m): Cover Hands-On (1m) + 6 Langkah Visual-First (9m + 15m + 14m + 12m + 14m + 7m)
- Penutup (S47–S48 · 3.0m): 3 Poin Utama Putih (2m) + Closing Putih Google I/O (1m)
"""

from __future__ import annotations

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

SESSION = get_session("P01", course="website-portfolio-ai")
FOOTER = SESSION.short_title

EXTRA_CSS = """
    .wf-btn {
      display: flex; align-items: center; justify-content: space-between;
      width: 100%; padding: 8px 11px; border-radius: 9px;
      border: 1.5px solid #DADCE0; background: #FFFFFF; cursor: pointer;
      font-family: var(--font-title); font-size: 11.6px; font-weight: 700; color: #202124;
      transition: all 0.16s ease; text-align: left;
    }
    .wf-btn:hover { border-color: #4285F4; background: #F8FAFF; }
    .wf-btn.active {
      border-color: #1A73E8; background: #E8F0FE; color: #174EA6;
      box-shadow: 0 2px 8px rgba(26, 115, 232, 0.16);
    }
    .wf-tag {
      font-family: var(--font-body); font-size: 9.6px; font-weight: 600;
      padding: 2px 7px; border-radius: 999px; background: #F1F3F4; color: #5F6368;
    }
    .wf-btn.active .wf-tag { background: #1A73E8; color: #FFFFFF; }

    .pb-opt {
      padding: 7px 9px; border-radius: 8px; border: 1.5px solid #DADCE0;
      background: #FFFFFF; color: #3C4043; font-family: var(--font-title);
      font-size: 10.6px; font-weight: 600; cursor: pointer; text-align: center;
      transition: all 0.16s ease;
    }
    .pb-opt:hover { border-color: #4285F4; background: #F8FAFF; }
    .pb-opt.active {
      border-color: #1A73E8; background: #E8F0FE; color: #174EA6; font-weight: 700;
      box-shadow: 0 2px 6px rgba(26, 115, 232, 0.16);
    }

    .pipe-node {
      background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 10px;
      padding: 8px 6px; text-align: center; transition: all 0.2s ease;
    }
    .pipe-node .pn-ttl { font-family: var(--font-title); font-size: 10.8px; font-weight: 700; color: #202124; line-height: 1.2; }
    .pipe-node .pn-shp { font-family: var(--font-code); font-size: 9.6px; font-weight: 700; color: #1A73E8; margin-top: 2px; }
    .pipe-node .pn-sub { font-size: 9px; color: #5F6368; margin-top: 1px; }
    .pipe-node.active-node { background: #E8F0FE; border-color: #1A73E8; box-shadow: 0 0 0 2.5px rgba(66,133,244,0.35); transform: translateY(-2px); }
    .pipe-node.done-node { background: #E6F4EA; border-color: #34A853; }
    .pipe-node.done-node .pn-shp { color: #137333; }

    /* Balanced full-height left columns in simulator slides (zero vertical voids) */
    .split-40-60 > div:first-child > .sync-card { flex: 1; justify-content: center; }
"""


def main() -> None:
    slides = build_teori_slides(FOOTER) + build_eval_and_ho_slides(FOOTER)
    slides_html = "\n".join(slides)
    extra_js = build_sim_js()

    out_path, total = write_deck_html(
        SESSION,
        slides_html,
        extra_css=EXTRA_CSS,
        extra_js=extra_js,
    )
    print(f"HTML Website Portfolio AI terbangun: {out_path} ({total} slide)")


if __name__ == "__main__":
    main()
