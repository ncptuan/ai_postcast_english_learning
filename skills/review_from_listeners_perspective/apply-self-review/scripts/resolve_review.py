#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""Resolve a self-review file to its Narron episode.

The episode id is the name of the folder that contains the review, for both
evaluations/{ID}/self-review.md and evaluations/self-review/{ID}/self-review.md.
Stdout is one JSON object. Diagnostics go to stderr.
Exit 0 when the spoken episode exists, 1 when the id or episode does not, 2 on usage errors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# narron_paths is found from the repo root, so this works from every skill copy.
for _folder in Path(__file__).resolve().parents:
    for _space in ("working_space", "working-space"):
        if (_folder / _space / "tools" / "narron_paths.py").is_file():
            sys.path.insert(0, str(_folder / _space / "tools"))
import narron_paths as P  # noqa: E402

EPISODE_ID = re.compile(r"^(?:NS|[A-C][12])-\d{2,}$")


def one_match(paths: list[Path]) -> Path | None:
    if len(paths) == 1:
        return paths[0]
    return None


def resolve(review: Path) -> tuple[dict, int]:
    review = review.expanduser().resolve()
    if not review.is_file():
        return {"error": "review file not found", "review": str(review)}, 1

    episode_id = P.review_id(review)
    if not EPISODE_ID.match(episode_id):
        return {
            "error": "folder name is not an episode id",
            "review": str(review),
            "folder": episode_id,
        }, 1

    root = P.find_project_root(review)
    if root is None:
        return {
            "error": "project root not found from the review path",
            "review": str(review),
            "id": episode_id,
        }, 1

    ws = P.workspace(root)
    episode = P.script(ws, episode_id, "podcast")
    talks = P.podcast_dirs(ws, episode_id)
    scenarios = [t / "scenario.md" for t in talks if (t / "scenario.md").is_file()]
    guests = [t / "guest_into.md" for t in talks if (t / "guest_into.md").is_file()]
    scenario = one_match(scenarios)
    guest = one_match(guests)
    missing = []
    if not episode.is_file():
        missing.append("episode")
    if scenario is None:
        missing.append("scenario")
    payload = {
        "id": episode_id,
        "review": str(review),
        "project_root": str(root),
        "episode": str(episode) if episode.is_file() else None,
        "scenario": str(scenario) if scenario else None,
        "guest": str(guest) if guest else None,
        "missing": missing,
    }
    if len(scenarios) > 1:
        payload["scenarios"] = [str(path) for path in scenarios]
        payload["error"] = "more than one scenario"
        return payload, 1
    if "episode" in missing:
        payload["error"] = "spoken episode not found"
        return payload, 1
    return payload, 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path, help="Path to the self-review file")
    parser.add_argument("-o", type=Path, help="Write JSON here instead of stdout")
    parser.add_argument("--verbose", action="store_true", help="Print the resolved id to stderr")
    args = parser.parse_args(argv)

    payload, code = resolve(args.review)
    if args.verbose:
        print(payload.get("id", payload.get("error", "")), file=sys.stderr)
    text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if args.o:
        args.o.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return code


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
