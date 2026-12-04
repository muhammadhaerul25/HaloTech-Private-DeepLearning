"""Generate clean Google I/O-style visual mockup assets for Hands-On Steps 1-7 (7-Phase Design Wizard)."""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as patches
import matplotlib.pyplot as plt

ROOT_DIR = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT_DIR / "tools"))

from core.registry import get_session  # noqa: E402

SESSION = get_session("P01", course="website-portfolio-ai")
ASSETS_DIR = SESSION.assets_dir

C = {
    "blue": "#4285F4", "blue_d": "#1A73E8", "t_blue": "#E8F0FE",
    "red": "#EA4335", "red_d": "#C5221F", "t_red": "#FCE8E6",
    "yellow": "#FBBC04", "yellow_d": "#B06000", "t_yellow": "#FEF7E0",
    "green": "#34A853", "green_d": "#137333", "t_green": "#E6F4EA",
    "dark": "#202124", "muted": "#5F6368", "surf": "#F8F9FA", "bd": "#DADCE0",
}

plt.rcParams.update({"font.family": "DejaVu Sans", "savefig.facecolor": "white", "figure.facecolor": "white"})


def _save(fig: plt.Figure, name: str) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    out = ASSETS_DIR / name
    tmp = out.with_name(f"_tmp_{name}")
    fig.savefig(tmp, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    tmp.replace(out)


def _rbox(ax, x, y, w, h, fc, ec, lw=1.4, r=0.06):
    ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                        facecolor=fc, edgecolor=ec, linewidth=lw))


def make_ho1_wizard() -> None:
    fig, ax = plt.subplots(figsize=(8.6, 2.55))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis("off")
    _rbox(ax, 0.1, 0.12, 9.8, 2.76, C["surf"], C["bd"], 1.3, 0.12)
    ax.text(0.32, 2.56, "PHASE 1 — INTERACTIVE DESIGN SELECTION (10 DIMENSI A–J)", fontsize=9.0, fontweight="bold", color=C["blue_d"])
    dims = [
        ("A. Style", "Clean Minimal", C["t_blue"], C["blue"]),
        ("B. Palette", "Ocean / Mono", C["t_green"], C["green"]),
        ("C. Font", "Sora + Inter", C["t_yellow"], C["yellow"]),
        ("D. Layout", "Split / Bento", C["t_red"], C["red"]),
        ("E. Vibe", "Minimal / Data", "#FFFFFF", C["bd"]),
        ("F. Cards", "Soft + Pill", C["t_blue"], C["blue"]),
        ("G. Motion", "Subtle Hover", C["t_green"], C["green"]),
        ("H. Photo", "Circle / Init", C["t_yellow"], C["yellow"]),
        ("I. Projects", "Grid / Bento", C["t_red"], C["red"]),
        ("J. Extras", "Dark + EN/ID", "#FFFFFF", C["bd"]),
    ]
    for i, (k, v, fc, ec) in enumerate(dims):
        col = i % 5
        row = 0 if i < 5 else 1
        x = 0.30 + col * 1.90
        y = 1.40 if row == 0 else 0.30
        _rbox(ax, x, y, 1.76, 0.94, fc, ec, 1.2, 0.08)
        ax.text(x + 0.11, y + 0.60, k, fontsize=8.0, fontweight="bold", color=C["dark"])
        ax.text(x + 0.11, y + 0.24, v, fontsize=7.2, color=C["muted"])
    _save(fig, "ho_step1_wizard.png")


def make_ho2_form() -> None:
    fig, ax = plt.subplots(figsize=(8.6, 2.55))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis("off")
    _rbox(ax, 0.1, 0.12, 9.8, 2.76, C["surf"], C["bd"], 1.3, 0.12)
    ax.text(0.30, 2.56, "PHASE 2 — FORMULIR DATA PORTFOLIO (A–D · 7 ESSENTIAL SECTIONS)", fontsize=8.8, fontweight="bold", color=C["red_d"])
    cols = [
        (0.28, 2.26, C["t_blue"], C["blue"], "A. Profile & Edu", ["Nama, Role, Tagline", "Bio Singkat & Kontak", "Kampus & Jurusan"]),
        (2.68, 2.26, C["t_green"], C["green"], "B. Exp & Skills", ["Kerja/Magang/Org", "Terbaru di Atas", "Skills per Kategori"]),
        (5.08, 2.26, C["t_yellow"], C["yellow"], "C. Projects (2-3)", ["Masalah -> Solusi", "Tech Stack & Hasil", "Dummy jika NDA"]),
        (7.48, 2.24, C["t_red"], C["red"], "D. Awards & Foto", ["Awards & Certs", "Target Audiens", "assets/foto.jpg"]),
    ]
    for x, w, fc, ec, ttl, lines in cols:
        _rbox(ax, x, 0.30, w, 2.04, fc, ec, 1.3, 0.09)
        ax.text(x + 0.12, 2.02, ttl, fontsize=8.1, fontweight="bold", color=C["dark"])
        for j, ln in enumerate(lines):
            ax.text(x + 0.12, 1.56 - j * 0.44, f"• {ln}", fontsize=7.2, color=C["dark"])
    _save(fig, "ho_step2_form.png")


def make_ho3_approve() -> None:
    fig, ax = plt.subplots(figsize=(8.6, 2.55))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis("off")
    _rbox(ax, 0.1, 0.12, 6.2, 2.76, "#FFFFFF", C["blue"], 1.4, 0.12)
    ax.text(0.34, 2.54, "PHASE 3 — DESIGN SPECIFICATION SUMMARY", fontsize=8.8, fontweight="bold", color=C["blue_d"])
    tokens = [
        ("--color-background", "#F8F9FA", "#F8F9FA"),
        ("--color-primary", "#1A73E8", "#1A73E8"),
        ("--color-accent", "#34A853", "#34A853"),
        ("--color-text", "#202124", "#202124"),
    ]
    for i, (k, hx, sw) in enumerate(tokens):
        yy = 2.02 - i * 0.44
        _rbox(ax, 0.36, yy, 0.34, 0.28, sw, C["bd"], 1.0, 0.04)
        ax.text(0.82, yy + 0.08, f"{k}: {hx}", fontsize=7.8, family="monospace", color=C["dark"])
    ax.text(3.75, 2.05, "Font: Sora + Inter", fontsize=8.0, fontweight="bold", color=C["dark"])
    ax.text(3.75, 1.62, "Layout: Split Hero", fontsize=7.8, color=C["muted"])
    ax.text(3.75, 1.20, "Sections: 7 Essential", fontsize=7.8, color=C["muted"])
    ax.text(3.75, 0.78, "JS: Dark + Copy", fontsize=7.8, color=C["muted"])

    # Right: Approval Gate
    _rbox(ax, 6.55, 0.12, 3.35, 2.76, C["t_green"], C["green"], 1.5, 0.12)
    ax.text(6.80, 2.52, "CONFIRMATION GATE", fontsize=8.6, fontweight="bold", color=C["green_d"])
    _rbox(ax, 6.80, 1.78, 2.85, 0.54, C["green"], C["green_d"], 1.0, 0.08)
    ax.text(8.22, 2.05, "APPROVE -> Lanjut Coding!", fontsize=8.2, fontweight="bold", color="white", ha="center", va="center")
    _rbox(ax, 6.80, 1.08, 2.85, 0.50, C["t_yellow"], C["yellow"], 1.1, 0.08)
    ax.text(8.22, 1.33, "REVISE -> Ubah 1 Poin", fontsize=7.8, fontweight="bold", color=C["yellow_d"], ha="center", va="center")
    _rbox(ax, 6.80, 0.38, 2.85, 0.50, C["t_red"], C["red"], 1.1, 0.08)
    ax.text(8.22, 0.63, "RESET -> Ulang Phase 1", fontsize=7.8, fontweight="bold", color=C["red_d"], ha="center", va="center")
    _save(fig, "ho_step3_approve.png")


def make_ho4_build() -> None:
    fig, ax = plt.subplots(figsize=(8.6, 2.55))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis("off")
    _rbox(ax, 0.1, 0.15, 3.6, 2.7, C["dark"], "#3C4043", 1.3, 0.12)
    ax.text(0.32, 2.50, "PURE STATIC FOLDER", fontsize=8.5, fontweight="bold", color=C["yellow"])
    tree = [
        "portfolio/",
        "├── index.html   (Semantic)",
        "├── style.css    (CSS Vars)",
        "├── script.js    (Vanilla JS)",
        "└── assets/",
        "    └── foto.jpg (Relatif)",
    ]
    for i, ln in enumerate(tree):
        ax.text(0.32, 2.08 - i * 0.34, ln, fontsize=7.8, family="monospace",
                color="#81C995" if "index" in ln or "style" in ln or "script" in ln else "#E8EAED")
    ax.annotate("", xy=(4.42, 1.5), xytext=(3.82, 1.5), arrowprops=dict(arrowstyle="->", lw=2.3, color=C["blue"]))
    _rbox(ax, 4.55, 0.15, 5.35, 2.7, "#FFFFFF", C["blue"], 1.5, 0.12)
    _rbox(ax, 4.55, 2.42, 5.35, 0.43, C["t_blue"], C["blue"], 1.0, 0.06)
    ax.text(4.80, 2.58, "file:///.../portfolio/index.html — LIVE LOCAL PREVIEW", fontsize=7.6, fontweight="bold", color=C["blue_d"])
    ax.text(4.80, 2.02, "NO React · NO Next.js · NO npm · NO Database", fontsize=8.2, fontweight="bold", color=C["red_d"])
    ax.text(4.80, 1.62, "Langsung bisa dibuka klik-ganda di browser manapun!", fontsize=7.6, color=C["muted"])
    for k, (lbl, fc, ec) in enumerate([("Hero + CTA", C["t_blue"], C["blue"]), ("Skills Filter", C["t_green"], C["green"]), ("3 Projects", C["t_yellow"], C["yellow"])]):
        _rbox(ax, 4.80 + k * 1.66, 0.40, 1.52, 0.92, fc, ec, 1.1, 0.07)
        ax.text(4.80 + k * 1.66 + 0.76, 0.86, lbl, fontsize=7.8, fontweight="bold", color=C["dark"], ha="center", va="center")
    _save(fig, "ho_step4_build.png")


def make_ho5_qa() -> None:
    fig, ax = plt.subplots(figsize=(8.6, 2.55))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis("off")
    # Laptop 1280px
    _rbox(ax, 0.12, 0.25, 3.18, 2.5, "#FFFFFF", C["blue"], 1.4, 0.12)
    ax.text(0.30, 2.46, "LAPTOP 1280px (3-Col)", fontsize=7.7, fontweight="bold", color=C["blue_d"])
    _rbox(ax, 0.28, 1.66, 2.86, 0.60, C["t_blue"], C["blue"], 1.0, 0.06)
    ax.text(1.71, 1.96, "Hero + Navbar + Dark ✓", fontsize=6.9, color=C["blue_d"], ha="center", va="center")
    for k in range(3):
        _rbox(ax, 0.28 + k * 0.97, 0.48, 0.90, 0.96, C["surf"], C["bd"], 1.0, 0.05)
        ax.text(0.28 + k * 0.97 + 0.45, 0.96, f"C{k+1}", fontsize=7.2, fontweight="bold", color=C["dark"], ha="center", va="center")
    # iPad 768px
    _rbox(ax, 3.48, 0.25, 2.02, 2.5, "#FFFFFF", C["yellow"], 1.5, 0.12)
    ax.text(4.49, 2.46, "iPAD 768px (2-Col)", fontsize=7.5, fontweight="bold", color=C["yellow_d"], ha="center")
    _rbox(ax, 3.62, 1.66, 1.74, 0.60, C["t_yellow"], C["yellow"], 1.0, 0.06)
    ax.text(4.49, 1.96, "Touch-Friendly ✓", fontsize=6.8, color=C["yellow_d"], ha="center", va="center")
    for k in range(2):
        _rbox(ax, 3.62 + k * 0.90, 0.48, 0.84, 0.96, C["surf"], C["bd"], 1.0, 0.05)
        ax.text(3.62 + k * 0.90 + 0.42, 0.96, f"C{k+1}", fontsize=7.1, fontweight="bold", color=C["dark"], ha="center", va="center")
    # Mobile 375px + PWA
    _rbox(ax, 5.68, 0.20, 1.68, 2.6, "#FFFFFF", C["green"], 1.6, 0.14)
    ax.text(6.52, 2.50, "MOBILE 375px", fontsize=7.3, fontweight="bold", color=C["green_d"], ha="center")
    for j, lbl in enumerate(["1-Col Hero", "Card 1", "0 Overflow!", "PWA Ready ✓"]):
        is_hi = j >= 2
        _rbox(ax, 5.80, 1.92 - j * 0.50, 1.44, 0.40, C["t_green"] if is_hi else C["surf"], C["green"] if is_hi else C["bd"], 1.0, 0.05)
        ax.text(6.52, 2.12 - j * 0.50, lbl, fontsize=6.7, fontweight="bold" if is_hi else "normal", color=C["green_d"] if is_hi else C["dark"], ha="center", va="center")
    # QA pills
    _rbox(ax, 7.52, 0.20, 2.38, 2.6, C["t_blue"], C["blue"], 1.3, 0.12)
    ax.text(7.70, 2.48, "PHASE 5 PWA+QA", fontsize=7.9, fontweight="bold", color=C["blue_d"])
    for j, q in enumerate(["✓ 1280 / 768 / 375px", "✓ 0 Console Errors", "✓ 0 Horiz. Overflow", "✓ manifest.json PWA", "✓ WCAG AA Contrast"]):
        ax.text(7.70, 2.05 - j * 0.40, q, fontsize=6.9, fontweight="bold", color=C["dark"])
    _save(fig, "ho_step5_qa.png")


def make_ho6_github() -> None:
    fig, ax = plt.subplots(figsize=(8.6, 2.55))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis("off")
    steps = [
        (0.15, 2.25, C["t_red"], C["red"], "1. Cek Aman", "0 password/API key\nNDA pakai dummy"),
        (2.68, 2.25, C["t_blue"], C["blue"], "2. Public Repo", "Buat repo 'portfolio'\ndi github.com"),
        (5.21, 2.25, C["t_yellow"], C["yellow"], "3. Upload/Push", "Drag & Drop Web\natau git push"),
        (7.74, 2.12, C["t_green"], C["green"], "4. Root OK ✓", "index.html langsung\ndi root repo!"),
    ]
    for x, w, fc, ec, ttl, sub in steps:
        _rbox(ax, x, 0.40, w, 2.18, fc, ec, 1.5, 0.12)
        ax.text(x + w / 2, 2.10, ttl, fontsize=8.4, fontweight="bold", color=C["dark"], ha="center")
        ax.text(x + w / 2, 1.18, sub, fontsize=7.4, color=C["muted"], ha="center", va="center")
    for ax_x in [2.44, 4.97, 7.50]:
        ax.annotate("", xy=(ax_x + 0.22, 1.5), xytext=(ax_x - 0.02, 1.5), arrowprops=dict(arrowstyle="->", lw=2.0, color=C["dark"]))
    _save(fig, "ho_step6_github.png")


def make_ho7_vercel() -> None:
    fig, ax = plt.subplots(figsize=(8.6, 2.55))
    ax.set_xlim(0, 10); ax.set_ylim(0, 3); ax.axis("off")
    _rbox(ax, 0.1, 0.15, 4.7, 2.7, "#FFFFFF", C["blue"], 1.4, 0.12)
    ax.text(0.35, 2.52, "VERCEL STATIC SETTINGS (WAJIB TEPAT!)", fontsize=8.4, fontweight="bold", color=C["blue_d"])
    rows = [
        ("Framework Preset", "Other"),
        ("Root Directory", "./  (berisi index.html)"),
        ("Build Command", "(kosongkan / empty)"),
        ("Output Directory", "./  (root proyek)"),
    ]
    for i, (k, v) in enumerate(rows):
        yy = 2.02 - i * 0.45
        ax.text(0.35, yy, f"• {k}:", fontsize=7.8, fontweight="bold", color=C["dark"])
        ax.text(2.35, yy, v, fontsize=7.8, family="monospace", color=C["green_d"], fontweight="bold")
    ax.annotate("", xy=(5.40, 1.5), xytext=(4.88, 1.5), arrowprops=dict(arrowstyle="->", lw=2.3, color=C["green"]))
    _rbox(ax, 5.52, 0.15, 4.38, 2.7, C["t_green"], C["green"], 1.6, 0.12)
    ax.text(7.71, 2.42, "PORTFOLIO OFFICIALLY LIVE!", fontsize=9.0, fontweight="bold", color=C["green_d"], ha="center")
    _rbox(ax, 5.76, 1.55, 3.90, 0.56, "#FFFFFF", C["green"], 1.2, 0.08)
    ax.text(7.71, 1.83, "https://yourname.vercel.app  [200 OK]", fontsize=7.9, family="monospace", fontweight="bold", color=C["green_d"], ha="center", va="center")
    ax.text(7.71, 0.92, "✓ Checklist Web Portfolio (6/6)\n✓ Test di HP Sendiri (Incognito)\n✓ Pasang di CV & LinkedIn!", fontsize=7.7, color=C["dark"], ha="center", va="center")
    _save(fig, "ho_step7_vercel.png")


def main() -> None:
    # Clean old 6-step files if replaced
    for old in ["ho_step1_brief.png", "ho_step2_generate.png", "ho_step3_polish.png", "ho_step4_responsive.png", "ho_step5_deploy.png", "ho_step6_checklist.png"]:
        p = ASSETS_DIR / old
        if p.exists():
            p.unlink()
    make_ho1_wizard()
    make_ho2_form()
    make_ho3_approve()
    make_ho4_build()
    make_ho5_qa()
    make_ho6_github()
    make_ho7_vercel()
    print(f"Aset visual 7-Phase P01 website-portfolio-ai siap di: {ASSETS_DIR}")


if __name__ == "__main__":
    main()
