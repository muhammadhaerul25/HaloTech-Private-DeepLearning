"""43-Slide Structured Storytelling CRISP-DM Project Guide (`final-guideline-project`)
for P08 Final Project: Error Analysis, Grad-CAM & Model Deployment (100% CNN).
"""

from __future__ import annotations

from _slides_part1 import build_part1_slides
from _slides_part2 import build_part2_slides


def build_final_slides(d: dict, footer: str) -> list[str]:
    return build_part1_slides(d, footer) + build_part2_slides(d, footer)
