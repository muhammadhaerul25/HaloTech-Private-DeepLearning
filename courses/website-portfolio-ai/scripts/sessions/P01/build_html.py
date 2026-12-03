"""Generate 43-slide interactive HTML5 deck (SSOT) for Building Website Portfolio with AI.

Structure (1 session · exact 120.0 minutes = 45.0m Chronological Theory & Quiz + 75.0m 7-Phase Live Hands-On & Closing · 43 slides):
- Intro (S01–S04 · 5.0m): Cover (muhammadhaerul.tech), Agenda+Goals, 7-Phase Map (2m), Warm-Up WHY (4 opts · 1m)
- Part 1 (S05–S11 · 12.0m): 3 Core Layers, ★ Web Portfolio System Architecture (2.5m), Sim #1 (2m), 6-Second Rule, Sim #2 (2m), P-A-R + NDA (2m)
- Part 2 (S12–S18 · 12.5m): ★ Design Thinking × Prompt Architecture (2.5m), Sim #3 Weak vs Wizard, Phase 1 (10 Dim A–J), Phase 2–3 Form+APPROVE (2.5m), Sim #4 Live Spec Builder (2.5m), Phase 4 Static Build
- Part 3 (S19–S23 · 7.5m): Golden Rule 1 Focus, Sim #5 Debug Lab (2m), Sim #6 Mobile 375px + F12 Console (2m), Privacy/NDA
- Part 4 (S24–S26 · 4.0m): Phase 6 GitHub → Phase 7 Vercel UI + Linux Lowercase Rule (2m), 10-Point Launch Checklist & Readiness Meter
- Quiz & Ref (S27–S33 · 4.0m active + 0.0m ref): Quick Quiz 1–4 (4 options · 1.0m each), Self-Study 16-Term Glossary (0m), 12 Free Tools (0m)
- Hands-On (S34–S41 · 72.0m): Cover (1m) + 7 Steps matching exact Phase 1–Phase 7 (10+10+8+14+12+9+8m)
- Closing (S42–S43 · 3.0m): 3 Key Takeaways (2m) + Closing (1m)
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
      padding: 6.5px 8px; border-radius: 8px; border: 1.5px solid #DADCE0;
      background: #FFFFFF; color: #3C4043; font-family: var(--font-title);
      font-size: 10.3px; font-weight: 600; cursor: pointer; text-align: center;
      transition: all 0.16s ease;
    }
    .pb-opt:hover { border-color: #4285F4; background: #F8FAFF; }
    .pb-opt.active {
      border-color: #1A73E8; background: #E8F0FE; color: #174EA6; font-weight: 700;
      box-shadow: 0 2px 6px rgba(26, 115, 232, 0.16);
    }

    .pipe-node {
      background: #FFFFFF; border: 1.5px solid #DADCE0; border-radius: 10px;
      padding: 7px 5px; text-align: center; transition: all 0.2s ease;
    }
    .pipe-node .pn-ttl { font-family: var(--font-title); font-size: 10.4px; font-weight: 700; color: #202124; line-height: 1.2; }
    .pipe-node .pn-shp { font-family: var(--font-code); font-size: 9.2px; font-weight: 700; color: #1A73E8; margin-top: 2px; }
    .pipe-node.active-node { background: #E8F0FE; border-color: #1A73E8; box-shadow: 0 0 0 2.5px rgba(66,133,244,0.35); transform: translateY(-2px); }
    .pipe-node.done-node { background: #E6F4EA; border-color: #34A853; }
    .pipe-node.done-node .pn-shp { color: #137333; }

    /* Compact 4-option Q&A / Quiz spacing so 4 choices + revealed answer never overflow */
    .qa-box { gap: 8px !important; }
    .qa-question { font-size: 14.4px !important; line-height: 1.38 !important; }
    .qa-choice { padding: 7px 12px !important; font-size: 12.6px !important; line-height: 1.32 !important; }
    .qa-answer { padding: 8px 12px !important; font-size: 11.9px !important; line-height: 1.4 !important; }

    /* Balanced full-height left columns in simulator slides */
    .split-40-60 > div:first-child > .sync-card { flex: 1; justify-content: center; }

    /* Slightly tighter 7-step hands-on stepper so 7 pills fit cleanly on one row */
    .ho-stepper { gap: 4px !important; }
    .ho-step-dot { padding: 3px 7px !important; font-size: 9.6px !important; }

    /* Print-safe subtle SVG flow & micro-interaction styles */
    @keyframes flowDash {
      to { stroke-dashoffset: -18; }
    }
    .anim-flow {
      animation: flowDash 1.4s linear infinite;
    }
    .phase-step-card {
      cursor: pointer; transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
    }
    .phase-step-card:hover { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(26, 115, 232, 0.14); }
    .phase-step-card.is-active {
      border-color: #1A73E8 !important; box-shadow: 0 0 0 2.5px rgba(66,133,244,0.32); transform: translateY(-2px);
    }

    .dim-card {
      cursor: pointer; transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
    }
    .dim-card:hover { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(32,33,36,0.1); border-color: #4285F4; }
    .dim-card.is-active {
      border-color: #1A73E8 !important; box-shadow: 0 0 0 2px rgba(66,133,244,0.3);
    }

    .gate-btn {
      border-radius: 10px; padding: 11px 8px; font-family: var(--font-title);
      font-size: 12px; font-weight: 700; cursor: pointer; text-align: center;
      transition: transform 0.16s ease, box-shadow 0.16s ease, opacity 0.16s ease;
      border: 1.8px solid transparent;
    }
    .gate-btn:hover { transform: translateY(-1.5px); }
    .gate-btn.is-active { box-shadow: 0 0 0 3px rgba(26,115,232,0.28); transform: translateY(-1px); }

    .qa-chk-row {
      display: flex; align-items: flex-start; gap: 9px; padding: 9.5px 11px;
      border-radius: 9px; border: 1.2px solid #E8EAED; background: #FFFFFF;
      cursor: pointer; transition: all 0.16s ease; font-size: 11.9px; line-height: 1.38; color: #202124;
    }
    .qa-chk-row:hover { border-color: #4285F4; background: #F8FAFF; }
    .qa-chk-row.checked { background: #F4FBF6; border-color: #A8DAB5; }
    .qa-chk-box {
      width: 17px; height: 17px; border-radius: 5px; border: 1.6px solid #BDC1C6;
      display: grid; place-items: center; font-size: 11px; font-weight: 700;
      flex-shrink: 0; margin-top: 1px; background: #FFFFFF; color: transparent;
      transition: all 0.15s ease;
    }
    .qa-chk-row.checked .qa-chk-box {
      background: #34A853; border-color: #137333; color: #FFFFFF;
    }

    .meter-track {
      flex: 1; height: 10px; border-radius: 999px; background: #E8EAED; overflow: hidden;
    }
    .meter-fill {
      height: 100%; border-radius: 999px; background: linear-gradient(90deg, #4285F4, #34A853);
      transition: width 0.25s ease;
    }

    .ft-row {
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      padding: 8px 11px; border-radius: 8px; background: #FFFFFF; border: 1px solid #E8EAED;
      font-family: var(--font-code); font-size: 11.3px; color: #202124;
    }
    .ft-badge {
      font-family: var(--font-title); font-size: 8.6px; font-weight: 700;
      padding: 1.5px 6px; border-radius: 5px; flex-shrink: 0;
    }

    @media print {
      .anim-flow { animation: none !important; }
    }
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
