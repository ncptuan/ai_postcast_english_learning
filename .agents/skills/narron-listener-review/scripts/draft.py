#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# ///
"""Keep the reviewed script and a trial copy of its fixes beside the review.

start <episode.txt>   save base.txt (what was heard) and draft.txt (to edit) in
                      evaluations/{ID}/draft/, then print the numbered script and
                      every line that says a number, a time or a day.
show <episode.txt>    print the numbered draft.
diff <episode.txt>    print every line that differs between base and draft.
since <episode.txt>   print every line that differs between base and the episode now.
status <episode.txt>  print whether the episode is still base, already draft, or other.

Exit 0 on success, 1 when a file is missing, 2 on usage errors.
"""

from __future__ import annotations

import argparse
import difflib
import re
import sys
from pathlib import Path

# narron_paths is found from the repo root, so this works from every skill copy.
for _folder in Path(__file__).resolve().parents:
    for _space in ("working_space", "working-space"):
        if (_folder / _space / "tools" / "narron_paths.py").is_file():
            sys.path.insert(0, str(_folder / _space / "tools"))
import narron_paths as P  # noqa: E402

EPISODE_ID = re.compile(r"(?:NS|[A-C][12])-\d{2,}")
FACT = re.compile(
    r"\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|"
    r"fifteen|twenty|thirty|forty|fifty|half|once|twice|first|last|next|again|"
    r"before|after|until|today|tonight|tomorrow|yesterday|morning|afternoon|evening|night|"
    r"monday|tuesday|wednesday|thursday|friday|saturday|sunday|"
    r"spring|summer|autumn|winter|week|month|year|hours?|minutes?|every|always|never|only)\b",
    re.I,
)


def paths(episode: Path) -> tuple[Path, Path, Path]:
    episode = episode.expanduser().resolve()
    match = EPISODE_ID.search(episode.stem)
    if not episode.is_file():
        raise FileNotFoundError(f"episode not found: {episode}")
    if not match:
        raise FileNotFoundError(f"no episode id in file name: {episode.name}")
    root = P.find_project_root(episode.parent)
    if root is None:
        raise FileNotFoundError("project root not found above the episode")
    home = P.review_draft_dir(P.workspace(root), match.group(0))
    return episode, home / "base.txt", home / "draft.txt"


def lines(path: Path) -> list[str]:
    if not path.is_file():
        raise FileNotFoundError(f"missing: {path} (run start first)")
    return path.read_text(encoding="utf-8").splitlines()


def numbered(rows: list[str]) -> str:
    return "\n".join(f"{n:>4} {row}" for n, row in enumerate(rows, 1))


def facts(rows: list[str]) -> str:
    out = []
    for n, row in enumerate(rows, 1):
        spoken = re.sub(r"\[[^\]]*\]", "", row.partition(":")[2])
        found = list(dict.fromkeys(m.lower() for m in FACT.findall(spoken)))
        if found:
            out.append(f"{n:>4} {', '.join(found)}")
    return "\n".join(out)


def changes(old: list[str], new: list[str]) -> str:
    out = []
    for tag, a, b, c, d in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        out += [f"- {n + 1:>4} {old[n]}" for n in range(a, b)]
        out += [f"+ {n + 1:>4} {new[n]}" for n in range(c, d)]
        out.append("")
    return "\n".join(out).rstrip() or "no difference"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("action", choices=["start", "show", "diff", "since", "status"])
    parser.add_argument("episode", type=Path)
    args = parser.parse_args(argv)
    try:
        episode, base, draft = paths(args.episode)
        if args.action == "start":
            base.parent.mkdir(parents=True, exist_ok=True)
            text = episode.read_text(encoding="utf-8")
            base.write_text(text, encoding="utf-8")
            draft.write_text(text, encoding="utf-8")
            rows = lines(base)
            print(f"base:  {base}\ndraft: {draft}\n\nSCRIPT\n{numbered(rows)}")
            print(f"\nLINES WITH A NUMBER, A TIME OR A COUNT\n{facts(rows)}")
        elif args.action == "show":
            print(numbered(lines(draft)))
        elif args.action == "diff":
            print(changes(lines(base), lines(draft)))
        elif args.action == "since":
            print(changes(lines(base), lines(episode)))
        else:
            now = lines(episode)
            heard, trial = lines(base), lines(draft)
            print("base" if now == heard else "draft" if now == trial else "other")
    except FileNotFoundError as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
