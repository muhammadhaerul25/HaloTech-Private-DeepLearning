"""HaloTech Academy 4-Component Uniform Slide Branding Chrome for `website-portfolio-ai`.

Injects the 4 standardized HaloTech Academy slide components cleanly across ALL 36 slides:
1. Top-Left: Dark navy circular icon badge (`#1E2D5B`) + bold navy slide heading.
2. Top-Right: `Proprietary document of HaloTech Academy 2026`.
3. Bottom-Left: Official `HALOTECH ACADEMY` vector emblem + stacked wordmark.
4. Bottom-Center: `Strictly Private and Confidential` (perfectly centered in 3-col footer grid).
"""

from __future__ import annotations

import re

PROPRIETARY_TEXT = "Proprietary document of HaloTech Academy 2026"
CONFIDENTIAL_TEXT = "Strictly Private and Confidential"

# Clean, ID-free inline SVG recreation of the HaloTech Academy emblem (H-A-L-O monogram)
HALOTECH_LOGO_SVG = (
    '<svg class="ht-brand-svg" viewBox="0 0 42 50" width="21" height="25" '
    'fill="none" aria-hidden="true">'
    # Outer left L-arm cradling the O
    '<path d="M5 17.5V35L14 40.8" stroke="currentColor" stroke-width="3.3" '
    'stroke-linecap="round" stroke-linejoin="round"/>'
    # Middle-left H (left vertical + tallest center vertical + crossbar)
    '<path d="M12.2 10.5V28.5M19.2 4.5V24.5M12.2 19.2H19.2" stroke="currentColor" '
    'stroke-width="3.3" stroke-linecap="round" stroke-linejoin="round"/>'
    # Right A (two vertical stems + double horizontal bars)
    '<path d="M26.5 9.8V24.5M34 13.8V28.2M26.5 14.8H34M26.5 20.6H34" stroke="currentColor" '
    'stroke-width="3.3" stroke-linecap="round" stroke-linejoin="round"/>'
    # Inner subtle blue crescent inside O (no SVG <defs> IDs -> safe when cloned for PDF/PPTX)
    '<path d="M22.2 31.7A6.4 6.4 0 0 0 22.2 43.3" stroke="var(--ht-logo-accent, #3A5BA0)" '
    'stroke-width="2.2" stroke-linecap="round" opacity="0.9"/>'
    # Bold O ring at bottom
    '<circle cx="24.2" cy="37.5" r="8.6" stroke="currentColor" stroke-width="3.5"/>'
    '</svg>'
)

# Minimalist white vector icons (24x24, Lucide-style 2px stroke) for the top-left navy circle badge
_ICONS: dict[str, str] = {
    "swap": (
        '<path d="M7 10h11l-3.5-3.5M17 14H6l3.5 3.5" '
        'stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "globe": (
        '<circle cx="12" cy="12" r="8.5" stroke="currentColor" stroke-width="1.9"/>'
        '<path d="M3.8 12h16.4M12 3.5a12.5 12.5 0 0 1 0 17M12 3.5a12.5 12.5 0 0 0 0 17" '
        'stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>'
    ),
    "compass": (
        '<circle cx="12" cy="12" r="8.5" stroke="currentColor" stroke-width="1.9"/>'
        '<polygon points="15.5,8.5 13.4,13.4 8.5,15.5 10.6,10.6" '
        'stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
    ),
    "help": (
        '<circle cx="12" cy="12" r="8.5" stroke="currentColor" stroke-width="1.9"/>'
        '<path d="M9.5 9.5a2.6 2.6 0 0 1 5 1c0 1.6-2.5 2-2.5 3.3M12 17h.01" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "map": (
        '<path d="M4 6.5l5-2 6 2 5-2v13l-5 2-6-2-5 2v-13zM9 4.5v13M15 6.5v13" '
        'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "layers": (
        '<path d="M12 4.5L3.5 9 12 13.5 20.5 9 12 4.5zM3.5 13l8.5 4.5 8.5-4.5M3.5 16.8l8.5 4.5 8.5-4.5" '
        'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "code": (
        '<path d="M8.5 8l-4 4 4 4M15.5 8l4 4-4 4M13.5 6l-3 12" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "sliders": (
        '<path d="M5 7h14M5 12h14M5 17h14" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/>'
        '<circle cx="9" cy="7" r="2" fill="currentColor"/>'
        '<circle cx="15" cy="12" r="2" fill="currentColor"/>'
        '<circle cx="10" cy="17" r="2" fill="currentColor"/>'
    ),
    "clock": (
        '<circle cx="12" cy="12" r="8.5" stroke="currentColor" stroke-width="1.9"/>'
        '<path d="M12 7.5V12l3.2 2" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "layout": (
        '<rect x="4" y="5" width="16" height="14" rx="2" stroke="currentColor" stroke-width="1.9"/>'
        '<path d="M4 9.5h16M10 9.5V19" stroke="currentColor" stroke-width="1.8"/>'
    ),
    "sparkles": (
        '<path d="M12 4l1.7 5.3L19 11l-5.3 1.7L12 18l-1.7-5.3L5 11l5.3-1.7L12 4z" '
        'stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
    ),
    "palette": (
        '<path d="M12 4a8 8 0 1 0 0 16h1.3a2 2 0 0 0 1.4-3.4 1.6 1.6 0 0 1 1.1-2.7h1.4A3.8 3.8 0 0 0 21 10.2C21 6.7 16.9 4 12 4z" '
        'stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<circle cx="8.5" cy="10.5" r="1" fill="currentColor"/>'
        '<circle cx="11.5" cy="8" r="1" fill="currentColor"/>'
        '<circle cx="15" cy="9.5" r="1" fill="currentColor"/>'
    ),
    "clipboard": (
        '<rect x="5.5" y="5" width="13" height="15" rx="2" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M9 5V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v1M9 11h6M9 15h4" '
        'stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
    ),
    "check_circle": (
        '<circle cx="12" cy="12" r="8.5" stroke="currentColor" stroke-width="1.9"/>'
        '<path d="M8.5 12.2l2.3 2.4 4.8-5" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "folder": (
        '<path d="M4 7.5a2 2 0 0 1 2-2h4l2 2h6a2 2 0 0 1 2 2v7.5a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-9.5z" '
        'stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
    ),
    "devices": (
        '<rect x="2.5" y="5.5" width="11.5" height="8.5" rx="1.5" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M5.5 17.5h5.5M8.25 14v3.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '<rect x="15.8" y="8" width="5.7" height="10" rx="1.2" stroke="currentColor" stroke-width="1.8"/>'
    ),
    "wrench": (
        '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L4.5 16.5a1.6 1.6 0 1 0 2.3 2.3l4.8-4.8a4 4 0 0 0 5.4-5.4l-2.3 2.3-2.3-2.3 2.3-2.3z" '
        'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "shield": (
        '<path d="M12 3.8l7 2.8v5.2c0 4.3-2.9 7.6-7 8.8-4.1-1.2-7-4.5-7-8.8V6.6l7-2.8z" '
        'stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<path d="M9.2 12l2 2 3.8-4" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "git": (
        '<circle cx="7" cy="6.5" r="2.2" stroke="currentColor" stroke-width="1.9"/>'
        '<circle cx="17" cy="8" r="2.2" stroke="currentColor" stroke-width="1.9"/>'
        '<circle cx="7" cy="17.5" r="2.2" stroke="currentColor" stroke-width="1.9"/>'
        '<path d="M7 8.7v6.6M17 10.2c0 3-2.5 4.8-10 4.8" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/>'
    ),
    "cloud_up": (
        '<path d="M7 17.5h10.2a3.5 3.5 0 0 0 .6-6.9A5 5 0 0 0 8.2 9.2 3.8 3.8 0 0 0 7 17.5z" '
        'stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<path d="M12 15v-5m0 0l-2.2 2.2M12 10l2.2 2.2" stroke="currentColor" stroke-width="1.9" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "checklist": (
        '<path d="M4.5 7.5l1.6 1.6 3-3M12 7.5h7.5M4.5 12.5l1.6 1.6 3-3M12 12.5h7.5M4.5 17.5l1.6 1.6 3-3M12 17.5h7.5" '
        'stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "terminal": (
        '<rect x="3.5" y="5" width="17" height="14" rx="2.2" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M7.5 10l2.8 2.3-2.8 2.3M12.2 14.6h4.2" stroke="currentColor" stroke-width="1.9" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "rocket": (
        '<path d="M12 4.5c3.2 1.8 4.8 5.2 4.8 9.2l-2.8 1.5h-4l-2.8-1.5c0-4 1.6-7.4 4.8-9.2z" '
        'stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<circle cx="12" cy="10.2" r="1.4" fill="currentColor"/>'
        '<path d="M9.2 15.2l-1.5 3.3 2.8-1.5M14.8 15.2l1.5 3.3-2.8-1.5" '
        'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "award": (
        '<circle cx="12" cy="9.5" r="5" stroke="currentColor" stroke-width="1.9"/>'
        '<path d="M9.5 14l-1 6 3.5-2 3.5 2-1-6" stroke="currentColor" stroke-width="1.8" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
    ),
}

# Topic-matched icon key per slide (1-indexed for all 36 slides)
SLIDE_ICON_MAP: dict[int, str] = {
    1: "globe",         # Cover
    2: "compass",       # Agenda & Target
    3: "help",          # Warm-Up WHY
    4: "map",           # Peta Besar 7 Langkah
    5: "layers",        # Cover Bab 1
    6: "code",          # 3 Komponen Inti HTML/CSS/JS
    7: "sliders",       # Demo #1 Toggle HTML/CSS/JS
    8: "swap",          # Arsitektur Web Portfolio (same icon style as HaloTech reference!)
    9: "clock",         # Aturan 10 Detik Pertama
    10: "layout",       # Demo #2 7 Essential Sections
    11: "sparkles",     # Cover Bab 2
    12: "palette",      # Phase 1 Pilih Desain
    13: "clipboard",    # Phase 2 Isi Formulir Data
    14: "check_circle", # Phase 3 APPROVE Gate
    15: "folder",       # Phase 4 Static Build
    16: "devices",      # Phase 5 Responsive Multi-Device & PWA
    17: "wrench",       # Phase 5 Debugging Lab
    18: "shield",       # Phase 6 Prep Privasi/NDA/Aset
    19: "git",          # Phase 6 GitHub Upload
    20: "cloud_up",     # Phase 7 Vercel Live
    21: "checklist",    # Checklist Web Portfolio
    22: "help",         # Cover Quick Quiz
    23: "code",         # Quiz 1/3
    24: "swap",         # Quiz 2/3
    25: "cloud_up",     # Quiz 3/3
    26: "rocket",       # Cover Bab 3 Hands-On
    27: "terminal",     # 5 Tools & Tech Stack
    28: "palette",      # Step 1 (Phase 1)
    29: "clipboard",    # Step 2 (Phase 2)
    30: "check_circle", # Step 3 (Phase 3)
    31: "folder",       # Step 4 (Phase 4)
    32: "devices",      # Step 5 (Phase 5)
    33: "git",          # Step 6 (Phase 6)
    34: "cloud_up",     # Step 7 (Phase 7)
    35: "award",        # 3 Poin Utama
    36: "rocket",       # Closing
}


def _icon_badge_html(slide_num: int, *, size: str = "md") -> str:
    key = SLIDE_ICON_MAP.get(slide_num, "swap")
    paths = _ICONS.get(key, _ICONS["swap"])
    cls = "ht-icon-circle" if size == "md" else f"ht-icon-circle ht-icon-{size}"
    svg_sz = 20 if size == "md" else (24 if size == "lg" else 17)
    return (
        f'<span class="{cls}" aria-hidden="true">'
        f'<svg viewBox="0 0 24 24" width="{svg_sz}" height="{svg_sz}" fill="none">'
        f"{paths}</svg></span>"
    )


HALOTECH_CHROME_CSS = """
    /* =====================================================================
       HALOTECH ACADEMY 4-COMPONENT UNIFORM SLIDE CHROME (website-portfolio-ai)
       1. Top-Left Circular Navy Icon Badge + Navy Heading
       2. Top-Right Proprietary Document Notice
       3. Bottom-Left HaloTech Academy Logo (HALOTECH ACADEMY)
       4. Bottom-Center Strictly Private and Confidential
       ===================================================================== */
    .slide {
      padding: 36px 50px 52px;
    }

    /* Component 2: Top-Right Proprietary Notice */
    .ht-proprietary {
      position: absolute;
      top: 11px;
      right: 50px;
      z-index: 6;
      font-family: var(--font-body);
      font-size: 10.2px;
      font-weight: 500;
      letter-spacing: 0.01em;
      color: #4B587C;
      pointer-events: none;
      white-space: nowrap;
    }
    .slide.dark .ht-proprietary,
    .slide.bg-blue .ht-proprietary,
    .slide.bg-red .ht-proprietary {
      color: rgba(255, 255, 255, 0.86);
    }
    .slide.bg-yellow .ht-proprietary,
    .slide.bg-green .ht-proprietary {
      color: rgba(30, 45, 91, 0.86);
    }

    /* Component 1: Top-Left Circular Navy Icon Badge + Heading */
    .ht-icon-circle {
      width: 34px;
      height: 34px;
      border-radius: 50%;
      background: #1E2D5B;
      color: #FFFFFF;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      box-shadow: 0 2px 6px rgba(30, 45, 91, 0.20);
    }
    .ht-icon-circle.ht-icon-sm {
      width: 30px;
      height: 30px;
    }
    .ht-icon-circle.ht-icon-lg {
      width: 46px;
      height: 46px;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.16);
    }
    .slide.bg-blue .ht-icon-circle,
    .slide.bg-red .ht-icon-circle,
    .slide.dark .ht-icon-circle {
      background: #FFFFFF;
      color: #1E2D5B;
    }
    .slide.bg-yellow .ht-icon-circle,
    .slide.bg-green .ht-icon-circle {
      background: #1E2D5B;
      color: #FFFFFF;
    }

    .slide h2.ht-h2 {
      display: flex;
      align-items: center;
      gap: 11px;
      color: #1E2D5B;
      font-size: 24px;
      line-height: 1.18;
      margin-bottom: 7px;
    }
    .slide .ho-head-row h2.ht-h2 {
      margin-bottom: 0;
      font-size: 17.8px;
      gap: 8px;
      white-space: nowrap;
    }
    .slide .ho-head-row .ho-step-dot {
      padding: 2.5px 6px !important;
      font-size: 9.2px !important;
    }
    .slide .ho-head-row h2.ht-h2 .ht-icon-circle {
      width: 30px;
      height: 30px;
    }
    .slide .ho-head-row h2.ht-h2 .ht-icon-circle svg {
      width: 17px;
      height: 17px;
    }
    .ht-h2-text {
      min-width: 0;
    }

    .divider-center h1.ht-h1 {
      display: flex;
      align-items: center;
      gap: 15px;
      font-size: 44px;
      margin-top: 10px;
      line-height: 1.15;
    }
    .ht-h1-text {
      min-width: 0;
    }

    .ht-cover-head-row {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    /* Components 3 & 4: Bottom-Left HaloTech Logo + Bottom-Center Confidential Notice */
    .slide-footer.ht-footer {
      bottom: 8px;
      left: 50px;
      right: 50px;
      display: grid;
      grid-template-columns: 1fr auto 1fr;
      align-items: center;
      gap: 12px;
      padding-top: 6px;
      font-size: 10.5px;
    }
    .ht-footer-brand {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      justify-self: start;
      color: #1B2234;
      --ht-logo-accent: #3A5BA0;
    }
    .ht-brand-svg {
      display: block;
      flex-shrink: 0;
    }
    .ht-brand-text {
      display: flex;
      flex-direction: column;
      font-family: var(--font-title);
      font-size: 8.6px;
      font-weight: 700;
      line-height: 1.08;
      letter-spacing: 0.055em;
      text-transform: uppercase;
    }
    .ht-footer-conf {
      justify-self: center;
      text-align: center;
      font-family: var(--font-body);
      font-size: 10.5px;
      font-weight: 500;
      color: #707582;
      white-space: nowrap;
    }
    .ht-footer-meta {
      justify-self: end;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-size: 10.2px;
      color: var(--muted);
      white-space: nowrap;
    }
    .ht-footer-num {
      font-family: var(--font-code);
      font-weight: 600;
    }

    /* Color adaptations on colored / dark divider slides */
    .slide.dark .ht-footer-brand,
    .slide.bg-blue .ht-footer-brand,
    .slide.bg-red .ht-footer-brand {
      color: #FFFFFF;
      --ht-logo-accent: #A8C7FA;
    }
    .slide.dark .ht-footer-conf,
    .slide.bg-blue .ht-footer-conf,
    .slide.bg-red .ht-footer-conf {
      color: rgba(255, 255, 255, 0.86);
    }
    .slide.dark .ht-footer-meta,
    .slide.bg-blue .ht-footer-meta,
    .slide.bg-red .ht-footer-meta {
      color: rgba(255, 255, 255, 0.88);
    }
    .slide.bg-yellow .ht-footer-brand,
    .slide.bg-green .ht-footer-brand {
      color: #1B2234;
      --ht-logo-accent: #1E2D5B;
    }
    .slide.bg-yellow .ht-footer-conf,
    .slide.bg-green .ht-footer-conf {
      color: rgba(32, 33, 36, 0.80);
    }
    .slide.bg-yellow .ht-footer-meta,
    .slide.bg-green .ht-footer-meta {
      color: rgba(32, 33, 36, 0.84);
    }
"""


_TAG_ATTRS_RE = r'(?:[^>"\']|"[^"]*"|\'[^\']*\')*'


def _transform_single_slide(section_html: str, slide_num: int, total_slides: int) -> str:
    """Inject all 4 HaloTech Academy components into a single `<section class="slide ...">`."""
    # 1. Inject Top-Right Proprietary Notice right after opening <section ...> tag
    #    (respects quoted attributes that may contain `->` arrows)
    section_html = re.sub(
        rf"(<section\b{_TAG_ATTRS_RE}>)",
        rf'\1\n      <div class="ht-proprietary">{PROPRIETARY_TEXT}</div>',
        section_html,
        count=1,
    )

    # 2. Inject Top-Left Circular Navy Icon Badge + Heading Styling
    if re.search(r"<h2\b", section_html):
        icon_html = _icon_badge_html(slide_num, size="md")

        def _wrap_h2(m: re.Match[str]) -> str:
            attrs = m.group(1) or ""
            inner = m.group(2)
            if 'class="' in attrs:
                attrs = re.sub(r'class="([^"]*)"', r'class="\1 ht-h2"', attrs, count=1)
            else:
                attrs = f'{attrs} class="ht-h2"'
            return f'<h2{attrs}>{icon_html}<span class="ht-h2-text">{inner}</span></h2>'

        section_html = re.sub(
            rf"<h2({_TAG_ATTRS_RE})>([\s\S]*?)</h2>",
            _wrap_h2,
            section_html,
            count=1,
        )
    elif 'class="divider-center"' in section_html and re.search(r"<h1\b", section_html):
        # Cover Bab / Roadmap Divider slides (S05, S11, S22, S26)
        icon_html = _icon_badge_html(slide_num, size="lg")

        def _wrap_h1(m: re.Match[str]) -> str:
            attrs = m.group(1) or ""
            inner = m.group(2)
            if 'class="' in attrs:
                attrs = re.sub(r'class="([^"]*)"', r'class="\1 ht-h1"', attrs, count=1)
            else:
                attrs = f'{attrs} class="ht-h1"'
            return f'<h1{attrs}>{icon_html}<span class="ht-h1-text">{inner}</span></h1>'

        section_html = re.sub(
            rf"<h1({_TAG_ATTRS_RE})>([\s\S]*?)</h1>",
            _wrap_h1,
            section_html,
            count=1,
        )
    elif "HALOTECH WORKSHOP" in section_html:
        # S01 Cover slide: pair circular navy badge neatly with the top workshop pill
        icon_html = _icon_badge_html(slide_num, size="sm")
        section_html = re.sub(
            r'(<div style="display:inline-flex; align-items:center; gap:8px; background:#E6F4EA;[\s\S]*?</div>)',
            rf'<div class="ht-cover-head-row">{icon_html}\1</div>',
            section_html,
            count=1,
        )
    elif "CLOSING &middot;" in section_html or "CLOSING ·" in section_html:
        # S36 Closing slide: pair circular navy badge neatly with the CLOSING top-left header
        icon_html = _icon_badge_html(slide_num, size="sm")
        section_html = re.sub(
            r'(<div style="display:flex; align-items:center; gap:10px;">\s*<span style="font-family:var\(--font-title\); font-size:12px;)',
            rf'<div style="display:flex; align-items:center; gap:10px;">{icon_html}<span style="font-family:var(--font-title); font-size:12px;',
            section_html,
            count=1,
        )

    # 3 & 4. Upgrade `.slide-footer` with Bottom-Left HaloTech Logo + Bottom-Center Confidential + Right Meta
    brand_html = (
        f'<span class="ht-footer-brand">{HALOTECH_LOGO_SVG}'
        '<span class="ht-brand-text"><span>HALOTECH</span><span>ACADEMY</span></span>'
        "</span>"
    )
    conf_html = f'<span class="ht-footer-conf">{CONFIDENTIAL_TEXT}</span>'
    num_label = f"{slide_num:02d} / {total_slides}"
    meta_html = (
        '<span class="ht-footer-meta">'
        '<span class="ht-footer-label">Building Website Portfolio with AI</span>'
        f'<span class="ht-footer-num">&middot; {num_label}</span>'
        "</span>"
    )
    new_footer = f'<div class="slide-footer ht-footer">{brand_html}{conf_html}{meta_html}</div>'

    section_html = re.sub(
        r'<div class="slide-footer">[\s\S]*?</div>',
        lambda _: new_footer,
        section_html,
        count=1,
    )

    return section_html


def apply_halotech_chrome(slides: list[str]) -> list[str]:
    """Apply all 4 HaloTech Academy branding components to every slide in the list."""
    total = len(slides)
    return [_transform_single_slide(s, idx, total) for idx, s in enumerate(slides, 1)]
