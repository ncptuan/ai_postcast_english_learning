"""Where every Narron file lives. The only Python module that knows the folder layout.

`ws` is the workspace folder, WORKSPACE for this repo. `ident` is an ID such as A1-05.
`side` is "podcast" or "lesson". narron_paths.mjs is the JavaScript twin.
"""

from __future__ import annotations

import re
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[1]
ID = re.compile(r"^[A-Z0-9]+-\d{2}$")
# A planning course whose specs are kept under another folder name.
SPEC_DIR = {"english-learning-path-c2": "beginning_to_c2"}


def workspace(project_root: Path) -> Path:
    return project_root / WORKSPACE.name


def find_project_root(start: Path) -> Path | None:
    """The nearest folder, `start` included, that holds a workspace with scripts."""
    for folder in (start, *start.parents):
        if (workspace(folder) / "dialogue" / "episodes").is_dir():
            return folder
    return None


def name(ident: str, side: str) -> str:
    return ident if side == "podcast" else f"{ident}-lesson"


def episode_of(stem: str) -> tuple[str, str] | None:
    """(ident, side) for a file or folder stem such as A1-05 or A1-05-lesson."""
    ident = stem.removesuffix("-lesson")
    if not ID.match(ident):
        return None
    return ident, "lesson" if ident != stem else "podcast"


# planning and specs
def courses(ws: Path) -> Path:
    return ws / "courses"


def plannings(ws: Path) -> list[Path]:
    return sorted(p for p in courses(ws).glob("*/planning.md") if p.is_file())


def spec(ws: Path, course: str, ident: str) -> Path:
    return ws / "lesson_plan" / SPEC_DIR.get(course, course) / f"{ident}.md"


def specs(ws: Path, ident: str) -> list[Path]:
    """Every spec file of one ID. A healthy repo has exactly one."""
    return sorted((ws / "lesson_plan").glob(f"*/{ident}.md"))


def spec_course(path: Path) -> str:
    return path.parent.name


def spec_id(path: Path) -> str:
    """The ID a spec file is named for. Not checked."""
    return path.stem


# writing
def podcast_dir(ws: Path, course: str, ident: str) -> Path:
    """scenario.md and guest_into.md."""
    return ws / "lesson_plan" / course / "conversations" / ident


def podcast_dirs(ws: Path, ident: str) -> list[Path]:
    """Podcast folders of one ID, found even when its spec is missing."""
    return sorted((ws / "lesson_plan").glob(f"*/conversations/{ident}"))


def lesson_dir(ws: Path, course: str, ident: str) -> Path:
    """lesson.md, pair.md and stamps.json."""
    return ws / "lesson" / course / ident


def script(ws: Path, ident: str, side: str) -> Path:
    return ws / "dialogue" / "episodes" / f"{name(ident, side)}.txt"


def script_ids(ws: Path) -> list[str]:
    found = (episode_of(p.stem) for p in (ws / "dialogue" / "episodes").glob("*.txt"))
    return sorted({hit[0] for hit in found if hit})


# audio and video
def audio(ws: Path, ident: str, side: str) -> Path:
    return ws / "dialogue" / "out" / f"{name(ident, side)}.mp3"


def video_dir(ws: Path, ident: str, side: str) -> Path:
    return ws / "animation" / name(ident, side)


# publishing and reviews
def publish_dir(ws: Path, platform: str, ident: str, side: str) -> Path:
    """platform: youtube, tiktok or facebook."""
    return ws / "chanel_management" / platform / name(ident, side)


def publish_dirs(ws: Path, ident: str, side: str) -> list[Path]:
    return sorted((ws / "chanel_management").glob(f"*/{name(ident, side)}"))


def review_draft_dir(ws: Path, ident: str) -> Path:
    return ws / "evaluations" / ident / "draft"


def review_id(review: Path) -> str:
    """The ID folder a review file sits in. Not checked."""
    return review.parent.name
