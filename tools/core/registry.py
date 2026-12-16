"""Multi-course session & course metadata registry for HaloTech Learning Hub."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
TOOLS_DIR = ROOT_DIR / "tools"
COURSES_DIR = ROOT_DIR / "courses"
DEFAULT_COURSE = "deep-learning"

# Backward-compatible constants pointing to the default Deep Learning course
DEFAULT_COURSE_DIR = COURSES_DIR / DEFAULT_COURSE
MATERIALS_DIR = DEFAULT_COURSE_DIR / "materials"
SESSIONS_CODE_DIR = DEFAULT_COURSE_DIR / "scripts" / "sessions"
DATA_DIR = DEFAULT_COURSE_DIR / "data"
RESULTS_DIR = DEFAULT_COURSE_DIR / "results"


@dataclass(frozen=True)
class SessionConfig:
    id: str                  # e.g. "P01"
    num: int                 # e.g. 1
    url_slug: str            # e.g. "/p1"
    file_slug: str           # e.g. "understanding_images_processing_eda"
    title: str               # Display title
    short_title: str         # Footer / browser tab short title
    phase: str               # e.g. "Fondasi" | "Eksperimen" | "Analisis & Pelaporan"
    color: str               # Accent hex color
    tint: str                # Card tint hex color
    plan_ref: str            # Reference to course docs/PLAN.md section
    course_slug: str = DEFAULT_COURSE
    duration_minutes: float = 120.0
    is_legacy_p01: bool = False
    has_notebooks: bool = True
    has_presenter_script: bool = True
    standalone_notebook: str = ""  # Optional complete project notebook (e.g. P06/P07 Half-Project)
    folder_name: str = ""    # Optional custom materials folder name (defaults to id)
    code_folder_name: str = ""  # Optional custom scripts/sessions folder name (defaults to id)
    file_stem: str = ""      # Optional custom file stem (defaults to "{id}_{file_slug}")

    @property
    def course_dir(self) -> Path:
        return COURSES_DIR / self.course_slug

    @property
    def data_dir(self) -> Path:
        return self.course_dir / "data"

    @property
    def results_dir(self) -> Path:
        return self.course_dir / "results"

    @property
    def sessions_json_path(self) -> Path:
        return self.course_dir / "sessions.json"

    @property
    def dir_name(self) -> str:
        return self.folder_name or self.id

    @property
    def code_dir_name(self) -> str:
        return self.code_folder_name or self.dir_name

    @property
    def stem(self) -> str:
        return self.file_stem or f"{self.id}_{self.file_slug}"

    @property
    def material_dir(self) -> Path:
        return self.course_dir / "materials" / self.dir_name

    @property
    def assets_dir(self) -> Path:
        return self.material_dir / "assets" / self.id

    @property
    def solutions_dir(self) -> Path:
        return self.material_dir / "solutions"

    @property
    def code_dir(self) -> Path:
        return self.course_dir / "scripts" / "sessions" / self.code_dir_name

    @property
    def html_path(self) -> Path:
        return self.material_dir / f"{self.stem}.html"

    @property
    def pdf_path(self) -> Path:
        return self.material_dir / f"{self.stem}.pdf"

    @property
    def pptx_path(self) -> Path:
        return self.material_dir / f"{self.stem}.pptx"

    @property
    def presenter_script_path(self) -> Path:
        if self.file_stem:
            return self.material_dir / f"{self.stem}_presenter_script.pdf"
        return self.material_dir / f"{self.id}_presenter_script.pdf"

    @property
    def notebook_student_path(self) -> Path:
        return self.material_dir / f"{self.stem}.ipynb"

    @property
    def notebook_solution_path(self) -> Path:
        return self.solutions_dir / f"{self.stem}.ipynb"

    @property
    def standalone_notebook_path(self) -> Path | None:
        return (self.material_dir / self.standalone_notebook) if self.standalone_notebook else None

    @property
    def rel_html(self) -> str:
        return f"courses/{self.course_slug}/materials/{self.dir_name}/{self.stem}.html"

    @property
    def rel_pdf(self) -> str:
        return f"courses/{self.course_slug}/materials/{self.dir_name}/{self.stem}.pdf"

    @property
    def rel_pptx(self) -> str:
        return f"courses/{self.course_slug}/materials/{self.dir_name}/{self.stem}.pptx"

    @property
    def rel_notebook(self) -> str:
        return f"courses/{self.course_slug}/materials/{self.dir_name}/{self.stem}.ipynb"

    @property
    def rel_solution(self) -> str:
        return f"courses/{self.course_slug}/materials/{self.dir_name}/solutions/{self.stem}.ipynb"


SESSIONS: dict[str, SessionConfig] = {
    "P01": SessionConfig(
        id="P01",
        num=1,
        url_slug="/p1",
        file_slug="understanding_images_processing_eda",
        title="Understanding Images, Image Processing & EDA",
        short_title="Memahami Gambar di Komputer & Image Processing",
        phase="Fondasi",
        color="#4285F4",
        tint="#E8F0FE",
        plan_ref="P4",
        is_legacy_p01=True,
    ),
    "P02": SessionConfig(
        id="P02",
        num=2,
        url_slug="/p2",
        file_slug="teori_neural_network",
        title="Teori Neural Network",
        short_title="Teori Neural Network — AI/ML/DL, CV Tasks & Backprop",
        phase="Fondasi",
        color="#EA4335",
        tint="#FCE8E6",
        plan_ref="P5-P6 (Redesign)",
        folder_name="P02",
        code_folder_name="P02",
        file_stem="p02_teori_neural_network",
    ),
    "P03": SessionConfig(
        id="P03",
        num=3,
        url_slug="/p3",
        file_slug="data_preparation_pipeline",
        title="Data Preparation Pipeline",
        short_title="Data Preparation Pipeline",
        phase="Fondasi",
        color="#FBBC04",
        tint="#FEF7E0",
        plan_ref="P03: Data Preparation Pipeline (Collection -> Splitting -> Annotation -> Processing -> Augmentation)",
    ),
    "P04": SessionConfig(
        id="P04",
        num=4,
        url_slug="/p4",
        file_slug="cnn_architectures_transfer_learning",
        title="Arsitektur CNN dan Transfer Learning",
        short_title="Arsitektur CNN dan Transfer Learning",
        phase="Fondasi",
        color="#34A853",
        tint="#E6F4EA",
        plan_ref="P7",
    ),
    "P05": SessionConfig(
        id="P05",
        num=5,
        url_slug="/p5",
        file_slug="model_selection_training_evaluation",
        title="Model Selection, Model Training & Model Evaluation",
        short_title="Model Selection, Model Training & Model Evaluation",
        phase="Eksperimen",
        color="#4285F4",
        tint="#E8F0FE",
        plan_ref="P8-P11 (Adaptasi P05: Model Selection, Training & Evaluation)",
    ),
    "P06": SessionConfig(
        id="P06",
        num=6,
        url_slug="/half-project",
        file_slug="half-guideline-project",
        title="Half Project",
        short_title="P06 Half-Project — Step-by-Step Dataset Preparation Guide",
        phase="Eksperimen",
        color="#EA4335",
        tint="#FCE8E6",
        plan_ref="P06 Half-Project Frozen (Data Collection -> Data Annotation -> EDA -> Data Splitting -> Data Processing -> dataset-final)",
        has_notebooks=False,
        has_presenter_script=False,
        standalone_notebook="half-code-project.ipynb",
        folder_name="P06 Half-Project",
        code_folder_name="P06",
        file_stem="half-guideline-project",
    ),
    "P07": SessionConfig(
        id="P07",
        num=7,
        url_slug="/half-project-2",
        file_slug="half-guideline-project-2",
        title="Half Project 2",
        short_title="P07 Half-Project 2 — Model Selection, Training & Evaluation",
        phase="Eksperimen",
        color="#FBBC04",
        tint="#FEF7E0",
        plan_ref="P07 Half-Project 2 (CRISP-DM Fase 4-5: Model Selection -> Model Training -> Model Evaluation)",
        has_notebooks=False,
        has_presenter_script=False,
        standalone_notebook="half-code-project-2.ipynb",
        folder_name="P07 Half-Project 2",
        code_folder_name="P07",
        file_stem="half-guideline-project-2",
    ),
    "P08": SessionConfig(
        id="P08",
        num=8,
        url_slug="/final-project",
        file_slug="final-guideline-project",
        title="Final Project",
        short_title="P08 Final Project — Error Analysis, Grad-CAM & Deployment",
        phase="Analisis & Pelaporan",
        color="#34A853",
        tint="#E6F4EA",
        plan_ref="P08 Final Project (Pendalaman CRISP-DM Fase 5: Error Analysis & Grad-CAM + Fase 6: Model Deployment & Mock Defense)",
        has_notebooks=False,
        has_presenter_script=False,
        standalone_notebook="final-code-project.ipynb",
        folder_name="P08 Final Project",
        code_folder_name="P08",
        file_stem="final-guideline-project",
    ),
}


def _slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_") or "session"


def _load_course_sessions(course_slug: str) -> dict[str, SessionConfig]:
    """Load sessions dynamically from `courses/<course_slug>/sessions.json` for non-default courses."""
    if course_slug == DEFAULT_COURSE:
        return SESSIONS
    sjson = COURSES_DIR / course_slug / "sessions.json"
    if not sjson.exists():
        raise FileNotFoundError(f"Manifest kursus tidak ditemukan: {sjson}")
    data = json.loads(sjson.read_text(encoding="utf-8"))
    out: dict[str, SessionConfig] = {}
    for idx, item in enumerate(data.get("sessions", []), 1):
        sid = str(item["id"]).upper()
        title = item.get("title", sid)
        fslug = item.get("fileSlug") or _slugify(title)
        dur_str = str(item.get("duration", "120"))
        m_dur = re.search(r"([0-9.]+)", dur_str)
        dur_val = float(m_dur.group(1)) if m_dur else 120.0
        out[sid] = SessionConfig(
            id=sid,
            num=int(item.get("num", idx)),
            url_slug=item.get("slug", f"/{course_slug}/{sid.lower()}"),
            file_slug=fslug,
            title=title,
            short_title=item.get("shortTitle", title),
            phase=item.get("phase", "Utama"),
            color=item.get("color", "#4285F4"),
            tint=item.get("tint", "#E8F0FE"),
            plan_ref=item.get("planRef", sid),
            course_slug=course_slug,
            duration_minutes=dur_val,
            has_notebooks=bool(item.get("hasNotebooks", True)),
            folder_name=item.get("folderName", ""),
            code_folder_name=item.get("codeFolderName", ""),
            file_stem=item.get("fileStem", ""),
        )
    return out


def list_courses() -> list[str]:
    if not COURSES_DIR.exists():
        return [DEFAULT_COURSE]
    return sorted(p.name for p in COURSES_DIR.iterdir() if p.is_dir() and (p / "sessions.json").exists())


def get_session(session_id: str, course: str = DEFAULT_COURSE) -> SessionConfig:
    """Resolve session ID such as 'P02', 'p2', or '2' within `course` to a SessionConfig."""
    sessions_map = _load_course_sessions(course)
    key = session_id.strip().upper()
    if key.isdigit():
        key = f"P{int(key):02d}"
    elif key.startswith("P") and key[1:].isdigit():
        key = f"P{int(key[1:]):02d}"
    if key not in sessions_map:
        valid = ", ".join(sorted(sessions_map.keys()))
        raise KeyError(f"Sesi tidak dikenal di kursus '{course}': '{session_id}'. Pilihan valid: {valid}")
    return sessions_map[key]
