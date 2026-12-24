#!/usr/bin/env python3
"""Move working_space/ to working-space/ (stage 3-4 of the restructure plan).

    python3 _migration/restructure.py            # dry run: print old -> new, change nothing
    python3 _migration/restructure.py --apply    # move, rewrite data, apply code.patch, check
    python3 _migration/restructure.py --reverse  # undo the last --apply (tracked and ignored files)

--apply needs a clean git tree and leaves everything staged, not committed.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OLD, NEW = "working_space", "working-space"
MANIFEST = ROOT / "_migration" / "manifest.json"
PATCH = ROOT / "_migration" / "code.patch"

ID = r"(?:A1|A2|B1|B2|C1|C2|NS)-\d{2}"
E = r"episodes/scenario/\1"
RULES = [  # first match wins; paths are relative to the workspace folder
    (rf"lesson_plan/[^/]+/({ID})\.md", E + "/spec.md"),
    (rf"lesson_plan/[^/]+/conversations/({ID})/(.+)", E + r"/podcast/\2"),
    (rf"lesson/[^/]+/({ID})/(.+)", E + r"/\2"),
    (r"lesson/((?:test_)?pair_status\.py)", r"tools/status/\1"),
    (rf"dialogue/episodes/({ID})((?:-lesson)?\.txt)", E + r"/script/\1\2"),
    (r"dialogue/episodes/(.+)", r"tools/voice/\1"),
    (rf"dialogue/out/({ID})((?:-lesson)?\.mp3)", E + r"/audio/\1\2"),
    (rf"dialogue/out/({ID})((?:-lesson)?(?:-voicebox)?-parts/.+)", E + r"/audio/\1\2"),
    (r"dialogue/(.+)", r"tools/voice/\1"),
    (rf"animation/(({ID})(?:-lesson)?)/(.+)", r"episodes/scenario/\2/video/\1/\3"),
    (r"animation/common/((?:align_words|align_cues|test_align_words)\.py|\.tools/.+)", r"tools/align/\1"),
    (r"animation/common/(.+)", r"tools/render/podcast/\1"),
    (r"animation/(chalk|narron)/(.+)", r"tools/render/\1/\2"),
    (r"animation/readme\.md", "tools/render/readme.md"),
    (rf"evaluations/self-review/({ID})/(.+)", E + r"/reviews/self-review/\2"),
    (rf"evaluations/({ID})/(.+)", E + r"/reviews/\2"),
    (rf"chanel_management/(youtube|tiktok|facebook)/({ID})-lesson/(.+)", r"publish/media/\2/lesson/\1/\3"),
    (rf"chanel_management/(youtube|tiktok|facebook)/({ID})/(.+)", r"publish/media/\2/podcast/\1/\3"),
    (r"chanel_management/youtube/images/(.+)", r"publish/module/channel/\1"),
    (r"chanel_management/(?:youtube/|tiktok/)?(social_link\.md|setup\.md|bio\.md)", r"channel_planning/channel/\1"),
    (r"courses/(.+)", r"channel_planning/courses/\1"),
    (r"idea/(.+)", r"channel_planning/idea/\1"),
    (r"trainning/(.+)", r"channel_planning/reference/\1"),
    (r"(rules/.+|tools/.+)", r"\1"),
    (rf"docs/(lesson-{ID}-tracking\.md)", r"docs/tracking/\1"),
    (r"(docs/.+)", r"\1"),
    (r"RicksClipsSkill/(.+)", r"tools/vendor/ricksclips/\1"),
]
DROP = {"animation/.gitignore"}  # its one rule moves to the root .gitignore
IGNORE_ROOT = f"""
# restructure: rules that used to live in dialogue/ and animation/
{NEW}/episodes/scenario/*/audio/
{NEW}/episodes/scenario/*/video/*-lesson/out/
{NEW}/**/.env
{NEW}/**/voices.json
_migration/manifest.json
"""
NEW_FILES = {f"{NEW}/tools/align/.gitignore": ".tools\n"}


def target(rel: str) -> str | None:
    for pattern, replacement in RULES:
        match = re.fullmatch(pattern, rel)
        if match:
            return match.expand(replacement)
    return None


def junk(rel: str) -> bool:
    parts = rel.split("/")
    return parts[-1] == ".DS_Store" or "__pycache__" in parts or ".pytest_cache" in parts


def inventory():
    """(files to move, junk, files to drop, empty folders, problems)."""
    moves, trash, drop, empty, problems = {}, [], [], [], []
    for folder, dirs, files in os.walk(ROOT / OLD):
        links = [d for d in dirs if (Path(folder) / d).is_symlink()]
        if not dirs and not files:
            empty.append(Path(folder).relative_to(ROOT / OLD).as_posix())
        for name in files + links:
            rel = (Path(folder) / name).relative_to(ROOT / OLD).as_posix()
            if junk(rel):
                trash.append(rel)
            elif rel in DROP:
                drop.append(rel)
            elif (new := target(rel)) is None:
                problems.append(f"no destination: {rel}")
            else:
                moves[rel] = new
    problems += [f"two files go to {n}" for n, c in Counter(moves.values()).items() if c > 1]
    problems += [f"already exists: {NEW}/{n}" for n in moves.values() if os.path.lexists(ROOT / NEW / n)]
    return moves, trash, drop, empty, problems


def relink(old_rel: str, text: str, moves: dict, quoted: str, warnings: list) -> str:
    """Recompute the ../ paths found in one moved file."""
    old_dir, new_dir = os.path.dirname(old_rel), os.path.dirname(moves[old_rel])

    def fix(match):
        value = match.group(2)
        aim = os.path.normpath(os.path.join(old_dir, value))
        new = moves.get(aim)
        if new is None:
            warnings.append(f"{old_rel}: left as is: {value}")
            return match.group(0)
        return match.group(1) + os.path.relpath(new, new_dir or ".") + match.group(3)

    return re.sub(quoted, fix, text)


def rewrites(moves: dict):
    """{old path: new bytes} for data and code files whose content must change."""
    ws, out, warnings = ROOT / OLD, {}, []
    for rel, new in moves.items():
        if any(x in rel for x in ("node_modules/", ".tools/", "pydeps/", "RicksClipsSkill/")):
            continue
        if rel.endswith((".mjs", "/lesson.json")):
            quoted = r"""(['"])(\.\./[^'"\n]*)(['"])"""
        elif rel.endswith("/planning.md"):
            quoted = r"(\]\()(\.\./[^)\s]*)(\))"
        else:
            continue
        old = (ws / rel).read_text(encoding="utf-8")
        text = relink(rel, old, moves, quoted, warnings)
        if text != old:
            out[rel] = text.encode()
    # stamps: rename the keys, keep the hashes. A hash is renewed only when this script
    # changed the file AND the stamp matched it, so a stale stage stays stale.
    for rel in moves:
        if not rel.endswith("/stamps.json"):
            continue
        stamps = json.loads((ws / rel).read_text())
        for stage, files in stamps.items():
            renamed = {}
            for key, digest in files.items():
                if key in out and digest == hashlib.sha256((ws / key).read_bytes()).hexdigest():
                    digest = hashlib.sha256(out[key]).hexdigest()
                new = moves.get(key) or target(key)
                if new is None:
                    warnings.append(f"{rel}: unknown key {key}")
                renamed[new or key] = digest
            stamps[stage] = renamed
        out[rel] = (json.dumps(stamps, indent=2, sort_keys=True) + "\n").encode()
    return out, warnings


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True, text=True).stdout


def listed(*args: str) -> set[str]:
    return {p for p in git("ls-files", "-z", *args).split("\0") if p and not junk(p)}


def renamed(paths: set[str], moves: dict) -> set[str]:
    out = set()
    for path in paths:
        top, _, rel = path.partition("/")
        if top != OLD:
            out.add(path)
        elif rel in moves:
            out.add(f"{NEW}/{moves[rel]}")
    return out


def remove_empty(top: Path) -> None:
    for folder, _, _ in os.walk(top, topdown=False):
        if not os.listdir(folder):
            os.rmdir(folder)


def dry_run() -> int:
    moves, trash, drop, empty, problems = inventory()
    changed, warnings = rewrites(moves)
    bulk = re.compile(r"(node_modules|\.tools|pydeps|tools/vendor|-parts|/out)/")
    hidden = Counter()
    for old, new in sorted(moves.items()):
        if hit := bulk.search(new):
            hidden[new[: hit.end()]] += 1
        else:
            print(f"{OLD}/{old} -> {NEW}/{new}")
    for folder, count in sorted(hidden.items()):
        print(f"... {count} files -> {NEW}/{folder}")
    print(f"\n{len(moves)} files move, {len(changed)} rewritten, {len(drop)} dropped, {len(trash)} junk deleted")
    print("\n".join(["rewritten:"] + [f"  {p}" for p in sorted(changed) if not p.endswith("stamps.json")]))
    print("\n".join(["warnings:"] + warnings) if warnings else "no warnings")
    print("\n".join(["PROBLEMS:"] + problems) if problems else "no problems")
    return 1 if problems else 0


def apply() -> int:
    if git("status", "--porcelain").strip():
        sys.exit("The git tree is not clean. Commit first.")
    if MANIFEST.exists():
        sys.exit(f"{MANIFEST} exists: already applied?")
    moves, trash, drop, empty, problems = inventory()
    if problems:
        sys.exit("\n".join(problems))
    changed, warnings = rewrites(moves)
    tracked = listed()
    ignored = listed("-o", "-i", "--exclude-standard")
    ws, dest = ROOT / OLD, ROOT / NEW
    ignore = ROOT / ".gitignore"
    keep = {p: base64.b64encode((ws / p).read_bytes()).decode() for p in [*changed, *drop]}
    MANIFEST.write_text(json.dumps({"moves": moves, "before": keep, "empty": empty,
                                    "gitignore": ignore.read_text(), "patched": PATCH.exists()}))
    ignore.write_text(ignore.read_text() + IGNORE_ROOT)
    for rel in trash:
        (ws / rel).unlink()
    for rel in drop:
        (ws / rel).unlink()
    for old, new in moves.items():
        (dest / new).parent.mkdir(parents=True, exist_ok=True)
        os.rename(ws / old, dest / new)
    for rel, data in changed.items():
        (dest / moves[rel]).write_bytes(data)
    for path, text in NEW_FILES.items():
        (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / path).write_text(text)
    remove_empty(ws)
    git("add", "-A")
    # nothing may fall out of git, and nothing secret or heavy may get in
    want_tracked = renamed(tracked, moves) | set(NEW_FILES)
    got_tracked = listed()
    got_ignored = listed("-o", "-i", "--exclude-standard")
    want_ignored = renamed(ignored, moves)
    bad = [f"no longer tracked: {p}" for p in want_tracked - got_tracked]
    bad += [f"newly tracked: {p}" for p in got_tracked - want_tracked if not p.startswith("_migration/")]
    bad += [f"no longer ignored: {p}" for p in want_ignored - got_ignored]
    missing = [n for n in moves.values() if not os.path.lexists(dest / n)]
    bad += [f"missing: {n}" for n in missing]
    if PATCH.exists():
        git("apply", "--index", "--whitespace=nowarn", str(PATCH))
    print(f"moved {len(moves)} files, rewrote {len(changed)}; tracked {len(tracked)} -> {len(got_tracked)}, "
          f"ignored {len(ignored)} -> {len(got_ignored)}")
    print("\n".join(warnings))
    if ws.exists():
        bad.append(f"{OLD}/ still holds files")
    print("\n".join(["CHECK FAILED:"] + bad[:50]) if bad else "git check ok")
    return 1 if bad else 0


def reverse() -> int:
    saved = json.loads(MANIFEST.read_text())
    moves, ws, dest = saved["moves"], ROOT / OLD, ROOT / NEW
    if saved["patched"]:
        git("apply", "--index", "-R", "--whitespace=nowarn", str(PATCH))
    for path in NEW_FILES:
        (ROOT / path).unlink(missing_ok=True)
    for old, new in moves.items():
        if os.path.lexists(dest / new):
            (ws / old).parent.mkdir(parents=True, exist_ok=True)
            os.rename(dest / new, ws / old)
        else:
            print(f"missing, not restored: {new}")
    for rel, data in saved["before"].items():
        (ws / rel).parent.mkdir(parents=True, exist_ok=True)
        (ws / rel).write_bytes(base64.b64decode(data))
    for rel in saved["empty"]:
        (ws / rel).mkdir(parents=True, exist_ok=True)
    (ROOT / ".gitignore").write_text(saved["gitignore"])
    for folder, dirs, _ in os.walk(dest):
        for name in [d for d in dirs if d == "__pycache__"]:
            shutil.rmtree(Path(folder) / name)
    remove_empty(dest)
    MANIFEST.unlink()
    git("add", "-A")
    left = f"; files made after --apply stay in {NEW}/" if dest.exists() else ""
    print(f"restored {len(moves)} files{left}")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1:] or ["--dry-run"]
    run = {"--dry-run": dry_run, "--apply": apply, "--reverse": reverse}.get(mode[0])
    if not run or len(mode) > 1:
        sys.exit(__doc__)
    sys.exit(run())
