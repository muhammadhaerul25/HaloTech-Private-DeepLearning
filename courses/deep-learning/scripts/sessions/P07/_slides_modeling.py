"""47-Slide Structured Storytelling CRISP-DM Project Guide (`half-guideline-project-2`)
for P07 Half-Project 2 v3: Model Selection, Model Training, Model Evaluation, Analysis & Recommendations (100% CNN).
"""

from __future__ import annotations

from _slides_part1 import build_part1_slides
from _slides_part2 import build_part2_slides


def build_modeling_slides(d: dict, footer: str) -> list[str]:
    return build_part1_slides(d, footer) + build_part2_slides(d, footer)
