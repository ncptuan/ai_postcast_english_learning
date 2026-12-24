#!/usr/bin/env python3
"""publish/media/{ID}/{side}/{youtube,tiktok,facebook}/ and the finished videos -> .../{long,short}/.

Dry run by default; --apply moves. Never overwrites.
"""
import re
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1] / "working-space"
TO = {"youtube/wide.jpg": "long", "youtube/upload.md": "long", "youtube/link.md": "long", "youtube/short.jpg": "short",
      "tiktok/caption.md": "short", "facebook/post.md": "long"}


def plan():
    moves, unknown = {}, []
    for f in sorted((WS / "publish" / "media").glob("*/*/*/*")):
        key = f"{f.parent.name}/{f.name}"
        if f.name == ".DS_Store" or f.parent.name in ("long", "short"):
            continue
        if key in TO:
            moves[f] = f.parents[1] / TO[key] / f.name
        else:
            unknown.append(f)
    for f in sorted(WS.glob("episodes/scenario/*/video/*/*")):
        ident, name = f.parts[-4], f.parts[-2]
        side = "lesson" if name.endswith("-lesson") else "podcast"
        form = {f"{name}.mp4": "long", f"{name}.en.srt": "long", f"{name}.vertical.mp4": "short", "short.mp4": "short"}.get(f.name)
        if form:
            moves[f] = WS / "publish" / "media" / ident / side / form / f.name
    return moves, unknown


moves, unknown = plan()
clash = [t for t in moves.values() if t.exists()] + [t for t in set(moves.values()) if list(moves.values()).count(t) > 1]
if unknown or clash:
    sys.exit(f"unknown: {unknown}\nclash: {clash}")
if "--apply" in sys.argv:
    for old, new in moves.items():
        new.parent.mkdir(parents=True, exist_ok=True)
        old.rename(new)
    for folder in sorted((WS / "publish" / "media").glob("*/*/*")):
        if folder.name in ("youtube", "tiktok", "facebook"):
            (folder / ".DS_Store").unlink(missing_ok=True)
            folder.rmdir()
kinds = {}
for old, new in moves.items():
    key = re.sub(r"(A1|A2|NS)-\d\d", "{ID}", f"{old.relative_to(WS)} -> {new.relative_to(WS)}")
    kinds[key] = kinds.get(key, 0) + 1
for key, count in sorted(kinds.items()):
    print(count, key)
print(len(moves), "files", "moved" if "--apply" in sys.argv else "to move (dry run)")
