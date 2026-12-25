"""Read the marker lines the review steps leave, and score them. Claude counts the faults; the score is worked out here."""

from __future__ import annotations

import re
from pathlib import Path

PASS = 8.0
COUNT = re.compile(r"<!--\s*narron-gate:\s*gay=(\d+)\s+cung=(\d+)\s*-->")
CHECK = re.compile(r"<!--\s*narron-check:\s*podcast=(pass|fail)\s+lesson=(pass|fail)\s+link=(pass|fail)\s+changes=(\d+)\s*-->")


def score(gay: int, cung: int) -> float:
    """The table of the listener review skills. 8 is as high as a recheck goes."""
    if gay:
        return {1: 6.5, 2: 6.0}.get(gay, 5.0)
    return 7.0 if cung >= 9 else 7.5 if cung >= 4 else PASS


def _one(pattern: re.Pattern, path: Path) -> re.Match:
    hits = list(pattern.finditer(path.read_text(encoding="utf-8")))
    if len(hits) != 1:
        raise ValueError(f"{path.name}: cần đúng 1 dòng đánh dấu {pattern.pattern[8:22]!r}, thấy {len(hits)}")
    return hits[0]


def faults(review: Path) -> dict:
    gay, cung = map(int, _one(COUNT, review).groups())
    return {"file": review.name, "gay": gay, "cung": cung, "score": score(gay, cung)}


def verdict(report: Path) -> dict:
    podcast, lesson, link, changes = _one(CHECK, report).groups()
    return {"podcast": podcast, "lesson": lesson, "link": link, "changes": int(changes)}


def clean(v: dict) -> bool:
    return v["podcast"] == v["lesson"] == v["link"] == "pass" and v["changes"] == 0


def newest(reviews: Path) -> Path:
    """review.md, or the highest review-vN.md beside it."""
    found = [(int(m[1] or 1), p) for p in reviews.glob("review*.md") if (m := re.fullmatch(r"review(?:-v(\d+))?\.md", p.name))]
    if not found:
        raise ValueError("chưa có file review nào")
    return max(found)[1]
