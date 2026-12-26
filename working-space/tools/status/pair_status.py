#!/usr/bin/env python3
"""Status of one ID's two products, the podcast and the lesson, read from the files themselves.

    python3 working-space/tools/status/pair_status.py A1-05 [A1-06 ...]
    python3 working-space/tools/status/pair_status.py --all [--json]
    python3 working-space/tools/status/pair_status.py record A1-05 lesson audio
    python3 working-space/tools/status/pair_status.py plan A1-05 write [--only lesson] [--redo lesson]
    python3 working-space/tools/status/pair_status.py snapshot A1-05 /tmp/before.json
    python3 working-space/tools/status/pair_status.py verify A1-05 /tmp/before.json
    python3 working-space/tools/status/pair_status.py map A2-03

Stages: write, audio, video, publish. A stage is "co" (all its files), "chua" (none), "do" (some),
or "cu" (complete, but an input changed since `record` stored its hash; nothing is redone).
An empty file counts as missing. An ID that cannot be read is reported and the others still run (exit 2).
`plan` says, before a stage starts, what to do with each side. A side whose previous stage is missing
or "cu" is blocked. `snapshot` hashes every file both sides already have, with the pair file, the links
and the data files; `verify` afterwards lists those that changed or vanished (exit 1).
`record` is run by whoever has just finished a stage. A stage never recorded is never "cu".
`map` checks the section "Bản đồ bài giảng" of the spec: everything a learner has to get from the lesson video.
The lesson script must say every `…` of that table (exit 1 when the map is missing or not complete).
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import narron_paths as P  # noqa: E402

SIDES = ("podcast", "lesson")
STAGES = ("write", "audio", "video", "publish")
STAGE_NAMES = {"write": "viết", "audio": "audio", "video": "video", "publish": "đăng"}
NEEDS = {"audio": "write", "video": "audio", "publish": "write"}
STATE_NAMES = {"co": "có", "chua": "chưa", "do": "làm dở", "cu": "đã cũ"}
MAP_WORDS = (550, 950)      # spoken words of one lesson
NS_WORDS = (400, 650)       # a lesson that teaches a way of practising
WORDS = (400, 550)          # lessons from before the spec had a map
THEME_SHARE = 0.25          # at most this share of a lesson's lines may use the podcast's own words
MAP_PARTS = ("dạng", "cách tạo", "dùng khi", "dấu hiệu", "không dùng khi", "lỗi hay gặp")
PAUSES = {"NS": 2}          # NS lessons: two turns to follow; grammar lessons: three questions


def course_of(root, ident):
    hits = [P.spec_course(p) for p in P.specs(root, ident)]
    if len(hits) != 1:
        raise ValueError(f"{ident}: thiếu file episodes/scenario/{ident}/spec.md")
    return hits[0]


def there(path):
    """An empty file is what a failed render leaves behind, so it does not count."""
    return path.is_file() and path.stat().st_size > 0


def picture(folder, name):
    """A thumbnail may be png or jpg; older podcast sets are png."""
    jpg = folder / f"{name}.jpg"
    return jpg if jpg.exists() else folder / f"{name}.png"


def stage_files(root, course, ident, side, stage):
    txt = P.script(root, ident, side)
    if stage == "write":
        if side == "podcast":
            talk = P.podcast_dir(root, course, ident)
            return [talk / "scenario.md", talk / "guest_into.md", txt]
        return [P.lesson_dir(root, course, ident) / "lesson.md", txt]
    folder = P.video_dir(root, ident, side)
    if stage == "audio":
        words = [folder / "words.json"] if side == "lesson" else []
        return [P.audio(root, ident, side)] + words
    if stage == "video":
        return [P.video_file(root, ident, side, form) for form in P.FORMS]
    long, short = P.publish_dirs(root, ident, side)
    return [picture(long, "wide"), picture(short, "short"), long / "upload.md", short / "caption.md", long / "post.md"]


def stage_inputs(root, course, ident, side, stage):
    """The files a stage was made from. Their hashes decide "cu"."""
    if stage == "write":
        return [P.spec(root, course, ident)]
    if stage == "video":
        drawing = ["lesson.json"] if side == "podcast" else ["board.json", "words.json"]
        return [P.audio(root, ident, side)] + [P.video_dir(root, ident, side) / d for d in drawing]
    return [P.script(root, ident, side)]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def stamps_path(root, course, ident):
    return P.lesson_dir(root, course, ident) / "stamps.json"


def read_stamps(root, course, ident):
    path = stamps_path(root, course, ident)
    return json.loads(path.read_text()) if path.is_file() else {}


def record(root, ident, side, stage):
    course = course_of(root, ident)
    missing = [p for p in stage_files(root, course, ident, side, stage) + stage_inputs(root, course, ident, side, stage) if not there(p)]
    if missing:
        raise ValueError("chưa ghi được, thiếu: " + ", ".join(str(p.relative_to(root)) for p in missing))
    stamps = read_stamps(root, course, ident)
    stamps[f"{side}.{stage}"] = {str(p.relative_to(root)): digest(p) for p in stage_inputs(root, course, ident, side, stage)}
    path = stamps_path(root, course, ident)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(stamps, indent=2, sort_keys=True) + "\n")


def stage_status(root, course, ident, side, stage, stamps):
    files = stage_files(root, course, ident, side, stage)
    missing = [str(p.relative_to(root)) for p in files if not there(p)]
    state = "co" if not missing else "chua" if len(missing) == len(files) else "do"
    changed = []
    if state == "co":
        changed = [name for name, old in stamps.get(f"{side}.{stage}", {}).items() if digest(root / name) != old]
        state = "cu" if changed else "co"
    return {"state": state, "missing": missing, "changed": changed}


def turns(path):
    """Spoken lines of a script file, without speaker, tag and pause lines."""
    return [m.group(1).strip() for line in path.read_text().splitlines()
            if (m := re.match(r"^[^\[\]:]+:\s*(?:\[[^\]]*\]\s*)*(.+)$", line))]


def flat(text):
    return " " + " ".join(re.findall(r"[a-z0-9']+", text.lower().replace("’", "'"))) + " "


def useful_pauses(path):
    """Pauses the viewer can answer in: right after a spoken line, with another spoken line after."""
    lines = [line.strip() for line in path.read_text().splitlines() if line.strip() and not line.strip().startswith("#")]
    pause = [bool(re.fullmatch(r"\[pause \d+(\.\d+)?\]", line, flags=re.I)) for line in lines]
    return sum(1 for i in range(1, len(lines) - 1) if pause[i] and not pause[i - 1] and not pause[i + 1])


def heard_answers(path):
    """Questions with a pause: (how many, the answer turns that give back a sentence the lesson had already said)."""
    lines = [line.strip() for line in path.read_text().splitlines() if line.strip() and not line.strip().startswith("#")]
    said, asked, old = [], 0, []            # said: the spoken turns so far
    for i, line in enumerate(lines):
        if re.fullmatch(r"\[pause \d+(\.\d+)?\]", line, flags=re.I):
            continue
        words = re.sub(r"^[^\[\]:]+:\s*(?:\[[^\]]*\]\s*)*", "", line)
        said.append(words)
        if i > 1 and lines[i - 1].lower().startswith("[pause") and not lines[i - 2].lower().startswith("[pause"):
            asked += 1
            before, answer = flat(" ".join(said[:-2])), re.split(r"(?<=[.?!])\s+", words)      # before: without the question itself
            if any(flat(s) in before for s in answer if len(s.split()) > 3 or s is answer[-1]):
                old.append(len(said))
    return asked, old


def table(spec, heading):
    """Cells of the table under one `## heading` of the spec, without its first row. None when there is no such heading."""
    section = re.search(rf"^## {heading}[^\n]*\n(.*?)(?=^## |\Z)", spec.read_text(encoding="utf-8"), flags=re.M | re.S) if spec.is_file() else None
    if not section:
        return None
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in section.group(1).splitlines() if line.lstrip().startswith("|")]
    return [r for r in rows[1:] if not set("".join(r)) <= set("-: ")]


def lesson_map(spec):
    """Rows of the table under "Bản đồ bài giảng", or None when the spec has no such section."""
    rows = table(spec, "Bản đồ bài giảng")
    return rows and [{"code": r[0], "part": r[1].lower(), "what": r[2], "say": re.findall(r"`([^`]+)`", r[3]),
                      "none": r[3].lower().startswith("không có"), "podcast": r[4].lower().startswith("có")} for r in rows if len(r) >= 5]


def theme_words(spec):
    """The two or three new words of the podcast's story."""
    return [w for r in table(spec, "(?:Hai|Ba) từ của tập") or [] if (w := r[0].strip("*` ").lower())]


def check_map(rows):
    """What the map itself lacks."""
    if not rows:
        return ["spec.md chưa có mục '## Bản đồ bài giảng'"]
    problems = [f"bản đồ thiếu phần '{part}'" for part in MAP_PARTS if not any(r["part"] == part for r in rows)]
    for r in rows:
        if r["part"] not in MAP_PARTS:
            problems.append(f"bản đồ, mục {r['code']}: phần '{r['part']}' không có trong {', '.join(MAP_PARTS)}")
        if not r["say"] and not r["none"]:
            problems.append(f"bản đồ, mục {r['code']}: cột 'Phải nói' cần câu hoặc từ trong dấu `…`, hoặc 'không có: lý do'")
    if not any(r["podcast"] for r in rows):
        problems.append("bản đồ: cột 'Podcast' chưa có mục nào ghi 'có'")
    return problems


def check_lesson(root, course, ident):
    """The lesson script against its own table, the map of its spec, its length and its pauses."""
    txt = P.script(root, ident, "lesson")
    md = P.lesson_dir(root, course, ident) / "lesson.md"
    if not (txt.is_file() and md.is_file()):
        return []
    problems, spoken = [], turns(txt)
    rows = [m.group(1).strip() for line in md.read_text().splitlines() if (m := re.match(r"^\|\s*\d+\s*\|([^|]*)\|", line))]
    if rows != spoken:
        first = next((i + 1 for i, (a, b) in enumerate(zip(rows, spoken)) if a != b), min(len(rows), len(spoken)) + 1)
        problems.append(f"lesson.md và file txt khác nhau từ lượt {first} ({len(rows)} dòng bảng, {len(spoken)} lượt)")
    words, spec, practice = sum(len(t.split()) for t in spoken), P.spec(root, course, ident), ident.startswith("NS")
    chart = lesson_map(spec)
    low, high = MAP_WORDS if chart else NS_WORDS if practice else WORDS
    if not low <= words <= high:
        problems.append(f"lesson có {words} từ, ngoài khoảng {low}–{high}")
    if chart:
        said, theme = flat(" ".join(spoken)), theme_words(spec)
        problems += [f"lesson chưa nói `{text}` (bản đồ, mục {r['code']}: {r['what']})" for r in chart for text in r["say"] if flat(text) not in said]
        near = [n for n, t in enumerate(spoken, 1) if any(re.search(rf"\b{re.escape(w)}(?:s|es)?\b", t.lower()) for w in theme)]
        if len(near) > len(spoken) * THEME_SHARE:
            problems.append(f"{len(near)}/{len(spoken)} lượt của lesson dùng từ của podcast ({', '.join(theme)}), nhiều hơn một phần tư: "
                            f"lấy ví dụ từ chuyện đời thường khác ở các lượt {', '.join(map(str, near))}")
        asked, old = heard_answers(txt)
        if len(old) * 2 > asked:
            problems.append(f"{len(old)}/{asked} câu hỏi có đáp án là câu bài đã nói rồi (lượt {', '.join(map(str, old))}): "
                            "ít nhất một nửa phải hỏi bằng câu mới, để người xem áp dụng chứ không chỉ nhớ lại")
    if practice and "tomorrow" not in flat(" ".join(spoken)).split():
        problems.append("lesson NS chưa nói ngày mai (tomorrow) người xem tự làm gì: lấy đoạn nào, mấy bước, mấy lần")
    pauses = useful_pauses(txt)
    need = PAUSES.get(ident.split("-")[0], 3)
    if pauses < need:
        problems.append(f"lesson có {pauses} dòng [pause] nằm giữa hai lượt nói, cần {need}")
    return problems


def check_link(root, course, ident):
    """What pair.md says both sides must share. Returns (state, problems)."""
    pair = P.lesson_dir(root, course, ident) / "pair.md"
    scripts = {side: P.script(root, ident, side) for side in SIDES}
    problems = check_lesson(root, course, ident)
    if not scripts["lesson"].is_file():
        return "chua", problems
    if not pair.is_file():
        return "loi", problems + ["có lesson nhưng thiếu pair.md"]
    text = pair.read_text()
    said = {side: flat(" ".join(turns(p))) for side, p in scripts.items() if p.is_file()}
    section = re.search(r"^## Câu chung\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
    shared = re.findall(r"^\d+\.\s+(.+)$", section.group(1) if section else "", flags=re.M)
    if not shared:
        problems.append("pair.md không có câu nào trong mục 'Câu chung'")
    for sentence in shared:
        for side, words in said.items():
            if flat(sentence) not in words:
                problems.append(f"câu chung không có trong {side}: {sentence}")
    answer = re.search(r"^\*\*Đáp án.*$", text, flags=re.M)
    quotes = re.findall(r"`([^`]+)`", answer.group(0)) if answer else []
    if not quotes:
        problems.append("pair.md không có dòng '**Đáp án…**' kèm câu trong dấu `…`")
    if quotes and not any(re.search(r'"[^"]+"', quote) for quote in quotes):
        problems.append("dòng Đáp án thiếu dấu \"…\" quanh đáp án, chưa kiểm được lesson có lộ đáp án không")
    for quote in quotes:
        if "podcast" in said and flat(quote.replace('"', " ")) not in said["podcast"]:
            problems.append(f"câu đáp án không có trong podcast: {quote}")
        for secret in re.findall(r'"([^"]+)"', quote):
            if flat(secret) in said["lesson"]:
                problems.append(f"lesson nói lộ đáp án: {secret}")
    return ("loi" if problems else "dat" if "podcast" in said else "chua"), problems


VERBS = {"write": "viết", "audio": "thu", "video": "dựng", "publish": "làm"}


def obstacle(info, need):
    """Why the previous stage cannot be built on, or None. A recorded lesson that only lacks words.json can be."""
    name = STAGE_NAMES[need]
    if info["state"] == "cu":
        return f"chưa làm, {name} đã cũ (đổi: {', '.join(info['changed'])}); hỏi Narron: làm lại {name}, hay vẫn dùng"
    if info["state"] == "chua" or (info["state"] == "do" and not only_words_missing(info)):
        return f"chưa làm được, cần {name}"
    return None


def only_words_missing(info):
    return info["state"] == "do" and all(name.endswith("-lesson/words.json") for name in info["missing"])


def plan(root, ident, stage, only=None, redo=()):
    """What to do with each side at one stage: make, finish, skip, stale, blocked, redo or off."""
    result = status(root, ident)
    sides = {}
    for side in SIDES:
        info, need = result[side][stage], NEEDS.get(stage)
        if only and side != only:
            action, text = "off", "không được gọi"
        elif info["state"] == "chua":
            action, text = "make", f"chưa có, sẽ {VERBS[stage]}"
        elif info["state"] == "do":
            action, text = "finish", "làm dở, chỉ làm file còn thiếu: " + ", ".join(info["missing"])
        elif side in redo:
            action, text = "redo", "đã có, làm lại theo yêu cầu"
        elif info["state"] == "cu":
            action, text = "stale", "đã cũ, không tự làm lại (đổi: " + ", ".join(info["changed"]) + ")"
        else:
            action, text = "skip", "đã có, bỏ qua"
        if need and action in ("make", "finish", "redo"):
            before = result[side][need]
            if why := obstacle(before, need):
                action, text = "blocked", why
            elif only_words_missing(before):
                text += " (tạo words.json trước)"
        sides[side] = {"action": action, "text": text}
    line = f"{ident} · {STAGE_NAMES[stage]}: " + " · ".join(f"{side} {sides[side]['text']}" for side in SIDES)
    return {"line": line, "sides": sides, "link": result["link"]}


def outputs(root, ident):
    """Hash of every file the two sides own. stamps.json is left out: `record` is meant to change it."""
    course = course_of(root, ident)
    files = {p for side in SIDES for stage in STAGES for p in stage_files(root, course, ident, side, stage)}
    files.add(P.lesson_dir(root, course, ident) / "pair.md")
    for side in SIDES:
        for folder in (P.video_dir(root, ident, side), *P.publish_dirs(root, ident, side)):
            files.update(folder.glob("*"))
    return {str(p.relative_to(root)): digest(p) for p in sorted(files) if there(p) and p.name != ".DS_Store"}


def changed_since(root, ident, before):
    """Files that existed at the snapshot and are now different or gone. New files are fine."""
    return sorted(name for name, old in before.items() if digest(root / name) != old)


def status(root, ident):
    course = course_of(root, ident)
    stamps = read_stamps(root, course, ident)
    result = {"id": ident, "course": course}
    for side in SIDES:
        result[side] = {stage: stage_status(root, course, ident, side, stage, stamps) for stage in STAGES}
    state, problems = check_link(root, course, ident)
    result["link"] = {"state": state, "problems": problems}
    result["video_links"] = {side: (P.publish_dir(root, ident, side, "long") / "link.md").is_file() for side in SIDES}
    return result


def report(result):
    if "error" in result:
        return f"{result['id']}\n  lỗi: {result['error']}"
    lines = [f"{result['id']} ({result['course']})"]
    notes = []
    for side in SIDES:
        cells = []
        for stage in STAGES:
            info = result[side][stage]
            cell = f"{STAGE_NAMES[stage]} {STATE_NAMES[info['state']]}"
            need = NEEDS.get(stage)
            if info["state"] == "chua" and need and result[side][need]["state"] in ("chua", "do"):
                cell += f" (cần {STAGE_NAMES[need]})"
            cells.append(cell)
            if info["state"] == "do":
                notes.append(f"    {side} {STAGE_NAMES[stage]} thiếu: " + ", ".join(info["missing"]))
            if info["state"] == "cu":
                notes.append(f"    {side} {STAGE_NAMES[stage]} đã cũ vì đổi: " + ", ".join(info["changed"]))
        lines.append(f"  {side:8}" + " · ".join(cells))
    link = result["link"]
    lines.append("  liên kết " + {"dat": "đạt", "loi": "lỗi", "chua": "chưa kiểm được (cần đủ hai kịch bản)"}[link["state"]])
    lines += [f"    {p}" for p in link["problems"]]
    lines.append("  link YouTube " + " · ".join(f"{side} {'có' if result['video_links'][side] else 'chưa'}" for side in SIDES))
    return "\n".join(lines + notes)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("args", nargs="*", help="IDs, or: record ID podcast|lesson write|audio|video|publish, or: map ID")
    parser.add_argument("--all", action="store_true", help="every ID that has a script")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--only", choices=SIDES, help="plan: the user asked for one side")
    parser.add_argument("--redo", choices=SIDES, action="append", default=[], help="plan: the user asked to redo a side")
    parser.add_argument("--root", type=Path, default=P.WORKSPACE, help="the working-space folder")
    opts = parser.parse_args(argv)
    try:
        if opts.args[:1] == ["record"]:
            if len(opts.args) != 4 or opts.args[2] not in SIDES or opts.args[3] not in STAGES:
                parser.error("record ID podcast|lesson write|audio|video|publish")
            record(opts.root, *opts.args[1:])
            print("đã ghi", " ".join(opts.args[1:]))
            return 0
        if opts.args[:1] == ["plan"]:
            if len(opts.args) != 3 or opts.args[2] not in STAGES:
                parser.error("plan ID write|audio|video|publish")
            result = plan(opts.root, *opts.args[1:], only=opts.only, redo=opts.redo)
            link = result["link"]
            print(json.dumps(result, ensure_ascii=False, indent=2) if opts.json else
                  "\n".join([result["line"]] + [f"  liên kết: {p}" for p in link["problems"]]))
            return 0
        if opts.args[:1] == ["map"]:
            if len(opts.args) != 2:
                parser.error("map ID")
            rows = lesson_map(P.spec(opts.root, course_of(opts.root, opts.args[1]), opts.args[1]))
            problems = check_map(rows)
            for part in MAP_PARTS:
                for r in (r for r in rows or [] if r["part"] == part):
                    print(f"  {part:15} {r['code']:>4}  {r['what']}" + (" · podcast" if r["podcast"] else ""))
            print("\n".join(["bản đồ chưa đủ:"] + problems) if problems else f"bản đồ đủ sáu phần, {len(rows)} mục")
            return 1 if problems else 0
        if opts.args[:1] in (["snapshot"], ["verify"]):
            if len(opts.args) != 3:
                parser.error("snapshot|verify ID FILE")
            command, ident, file = opts.args
            if command == "snapshot":
                Path(file).write_text(json.dumps({"id": ident, "files": outputs(opts.root, ident)}, indent=2) + "\n")
                print("đã chụp", ident)
                return 0
            saved = json.loads(Path(file).read_text())
            if saved.get("id") != ident:
                raise ValueError(f"{file} là bản chụp của {saved.get('id')}, không phải {ident}")
            before = saved["files"]
            changed = changed_since(opts.root, ident, before)
            print("\n".join(["đã đổi file có từ trước:"] + changed) if changed else f"{len(before)} file có từ trước không đổi")
            return 1 if changed else 0
        idents = P.script_ids(opts.root) if opts.all else opts.args
        if not idents:
            parser.error("cần ít nhất một ID, hoặc --all")
        results = []
        for ident in idents:
            try:
                results.append(status(opts.root, ident))
            except ValueError as error:
                results.append({"id": ident, "error": str(error)})
    except (ValueError, FileNotFoundError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(results, ensure_ascii=False, indent=2) if opts.json else "\n".join(report(r) for r in results))
    return 2 if any("error" in r for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
