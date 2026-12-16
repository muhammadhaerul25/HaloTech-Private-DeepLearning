"""Scaffold a brand-new course / material track inside `courses/<slug>/` and register it in `courses.json`.

Usage:
    python tools/init_course.py ai-agents --title "AI Agents & Automation" --subtitle "Membangun Agentic Workflow" --sessions 6
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
COURSES_DIR = ROOT_DIR / "courses"
COURSES_JSON = ROOT_DIR / "courses.json"

PALETTE = [
    ("#4285F4", "#E8F0FE"),
    ("#EA4335", "#FCE8E6"),
    ("#FBBC04", "#FEF7E0"),
    ("#34A853", "#E6F4EA"),
]


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "-", text.strip().lower()).strip("-")


def create_course(slug: str, title: str, subtitle: str, instructor: str, n_sessions: int, color: str) -> None:
    slug = slugify(slug)
    if not slug:
        raise SystemExit("Slug kursus tidak valid.")
    cdir = COURSES_DIR / slug
    for sub in ("data", "docs", "materials", "results", "scripts/sessions"):
        (cdir / sub).mkdir(parents=True, exist_ok=True)

    sessions = []
    for i in range(1, n_sessions + 1):
        col, tint = PALETTE[(i - 1) % len(PALETTE)]
        sid = f"P{i:02d}"
        sessions.append({
            "id": sid,
            "slug": f"/{slug}/p{i}",
            "phase": "Fondasi" if i <= max(1, n_sessions // 2) else "Implementasi",
            "color": col,
            "tint": tint,
            "title": f"Pertemuan {i} — (Lengkapi Judul)",
            "description": "Deskripsi singkat materi pertemuan ini.",
            "topics": ["Topik 1", "Topik 2"],
            "duration": "120 menit",
            "status": "coming_soon",
            "links": {},
        })

    sjson_path = cdir / "sessions.json"
    if not sjson_path.exists():
        sjson_path.write_text(
            json.dumps(
                {
                    "courseSlug": slug,
                    "courseTitle": title,
                    "subtitle": subtitle,
                    "instructor": instructor,
                    "sessions": sessions,
                },
                indent=2,
                ensure_ascii=False,
            ) + "\n",
            encoding="utf-8",
        )

    plan_path = cdir / "docs" / "PLAN.md"
    if not plan_path.exists():
        plan_path.write_text(
            f"# PLAN.md — {title}\n\n"
            f"**Track:** `courses/{slug}/`\n"
            f"**Ringkasan:** {subtitle}\n"
            f"**Instruktur:** {instructor}\n\n"
            f"## Daftar Pertemuan (P01–P{n_sessions:02d})\n"
            + "\n".join(f"- **P{i:02d}:** (Lengkapi tujuan, teori, hands-on, dan kriteria berhasil)" for i in range(1, n_sessions + 1))
            + "\n",
            encoding="utf-8",
        )

    prog_path = cdir / "docs" / "PROGRESS.md"
    if not prog_path.exists():
        prog_path.write_text(f"# PROGRESS.md — {title}\n\n- Kursus diinisialisasi di `courses/{slug}/`.\n", encoding="utf-8")

    readme_path = cdir / "README.md"
    if not readme_path.exists():
        readme_path.write_text(
            f"# {title} (`courses/{slug}/`)\n\n"
            f"{subtitle}\n\n"
            f"## Struktur Materi (`materials/`)\n"
            f"Setiap pertemuan disimpan per folder (`materials/P01/`, `materials/P02/`, dst.) berisi Slide HTML/PDF/PPTX & Notebook.\n\n"
            f"## Daftar Pertemuan\n"
            + "\n".join(f"- **P{i:02d}:** `(Belum tersedia)`" for i in range(1, n_sessions + 1))
            + "\n",
            encoding="utf-8",
        )

    # Register in root courses.json
    catalog = json.loads(COURSES_JSON.read_text(encoding="utf-8")) if COURSES_JSON.exists() else {"brand": "HaloTech", "courses": []}
    if not any(c.get("slug") == slug for c in catalog["courses"]):
        catalog["courses"].append({
            "slug": slug,
            "title": title,
            "subtitle": subtitle,
            "instructor": instructor,
            "color": color,
            "badge": f"P01–P{n_sessions:02d} · 120 Menit/Sesi",
            "sessionsFile": f"courses/{slug}/sessions.json",
            "status": "active",
        })
        COURSES_JSON.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"✅ Kursus baru '{slug}' siap di: {cdir.relative_to(ROOT_DIR)}")
    print(f"   Lanjut scaffold sesi 1: python tools/init_session.py P01 --course {slug}")
    print(f"   Lanjut build sesi 1   : python tools/build_session.py P01 --course {slug} --validate")


def main() -> None:
    parser = argparse.ArgumentParser(description="Buat track/materi baru di HaloTech Learning Hub.")
    parser.add_argument("slug", help="Nama folder singkat (mis. ai-agents, python-ml, data-science)")
    parser.add_argument("--title", required=True, help="Judul program/kursus")
    parser.add_argument("--subtitle", default="Program Pembelajaran Interaktif HaloTech", help="Subjudul kursus")
    parser.add_argument("--instructor", default="Muhammad Haerul", help="Nama instruktur")
    parser.add_argument("--sessions", type=int, default=6, help="Jumlah pertemuan awal (default: 6)")
    parser.add_argument("--color", default="#4285F4", help="Warna aksen hex (default: #4285F4)")
    args = parser.parse_args()
    create_course(args.slug, args.title, args.subtitle, args.instructor, args.sessions, args.color)


if __name__ == "__main__":
    main()
