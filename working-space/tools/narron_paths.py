"""Where every Narron file lives. The only Python module that knows the folder layout.

`ws` is the workspace folder, WORKSPACE for this repo. `ident` is an ID such as A1-05.
`side` is "podcast" or "lesson". narron_paths.mjs is the JavaScript twin.
"""

from __future__ import annotations

import re
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[1]
ID = re.compile(r"^[A-Z0-9]+-\d{2}$")
# The short course name shown for a planning course.
SPEC_DIR = {"english-learning-path-c2": "beginning_to_c2"}


def workspace(project_root: Path) -> Path:
    return project_root / WORKSPACE.name


def find_project_root(start: Path) -> Path | None:
    """The nearest folder, `start` included, that holds a workspace with episodes."""
    for folder in (start, *start.parents):
        if _episodes(workspace(folder)).is_dir():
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


def _episodes(ws: Path) -> Path:
    return ws / "episodes" / "scenario"


def _episode(ws: Path, ident: str) -> Path:
    return _episodes(ws) / ident


# planning and specs
def courses(ws: Path) -> Path:
    return ws / "channel_planning" / "courses"


def plannings(ws: Path) -> list[Path]:
    return sorted(p for p in courses(ws).glob("*/planning.md") if p.is_file())


def spec(ws: Path, course: str, ident: str) -> Path:
    return _episode(ws, ident) / "spec.md"


def specs(ws: Path, ident: str) -> list[Path]:
    """The spec file of one ID, as a list that is empty when there is none."""
    path = _episode(ws, ident) / "spec.md"
    return [path] if path.is_file() else []


def spec_course(path: Path) -> str:
    """The course whose planning table has this spec's ID, or "" when none does."""
    row = re.compile(rf"^\|\s*{re.escape(spec_id(path))}\s*\|", re.M)
    for plan in plannings(path.parents[3]):
        if row.search(plan.read_text(encoding="utf-8")):
            return SPEC_DIR.get(plan.parent.name, plan.parent.name)
    return ""


def spec_id(path: Path) -> str:
    """The ID a spec file belongs to. Not checked."""
    return path.parent.name if path.name == "spec.md" else path.stem


# writing
def podcast_dir(ws: Path, course: str, ident: str) -> Path:
    """scenario.md and guest_into.md."""
    return _episode(ws, ident) / "podcast"


def podcast_dirs(ws: Path, ident: str) -> list[Path]:
    """Podcast folders of one ID, found even when its spec is missing."""
    folder = _episode(ws, ident) / "podcast"
    return [folder] if folder.is_dir() else []


def lesson_dir(ws: Path, course: str, ident: str) -> Path:
    """lesson.md, pair.md and stamps.json."""
    return _episode(ws, ident)


def script(ws: Path, ident: str, side: str) -> Path:
    return _episode(ws, ident) / "script" / f"{name(ident, side)}.txt"


def script_ids(ws: Path) -> list[str]:
    found = (episode_of(p.stem) for p in _episodes(ws).glob("*/script/*.txt"))
    return sorted({hit[0] for hit in found if hit})


# audio and video working files
def audio(ws: Path, ident: str, side: str) -> Path:
    return _episode(ws, ident) / "audio" / f"{name(ident, side)}.mp3"


def video_dir(ws: Path, ident: str, side: str) -> Path:
    return _episode(ws, ident) / "video" / name(ident, side)


# publishing and reviews
FORMS = ("long", "short")   # long: YouTube (horizontal). short: TikTok, Reels (vertical).


def publish_dir(ws: Path, ident: str, side: str, form: str) -> Path:
    """Everything uploaded for one video: the mp4, its thumbnail and its text."""
    return ws / "publish" / "media" / ident / side / form


def publish_dirs(ws: Path, ident: str, side: str) -> list[Path]:
    return [publish_dir(ws, ident, side, form) for form in FORMS]


def video_file(ws: Path, ident: str, side: str, form: str) -> Path:
    tail = ".mp4" if form == "long" else ".vertical.mp4"
    return publish_dir(ws, ident, side, form) / (name(ident, side) + tail)


def review_draft_dir(ws: Path, ident: str) -> Path:
    return _episode(ws, ident) / "reviews" / "draft"


def review_id(review: Path) -> str:
    """The ID of the episode whose reviews/ folder holds this file. Not checked."""
    for folder in review.parents:
        if folder.name == "reviews":
            return folder.parent.name
    return review.parent.name
