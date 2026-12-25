"""Stage 1: from a planning row to a pull request with everything written. The only stage that uses Claude.

    python3 working-space/tools/auto/stage1.py [--episode A2-03] [--dry-run] [--no-remote]
        [--stop-after STEP] [--redo STEP] [--accept-below-8]

Progress is episodes/scenario/{ID}/auto/stage1.json on the branch auto/{ID}-script. It is pushed after
every step, so a stopped run goes on where it was. Merging the pull request approves the content.

owner-review.md in the episode's folder, with the sections `## script`, `## visuals`, `## pack`, holds what
the owner wants changed. The next run carries it out and files it under auto/.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE)]
import checks  # noqa: E402
import gate  # noqa: E402
import run_step  # noqa: E402
import select_episode  # noqa: E402
from run_step import StepFailed  # noqa: E402

ROUNDS = 3
ORDER = ["spec", "spec-review", "write", "review", "listen", "fresh", "final", "visuals", "pack"]
SHARED = ["working-space/tools/render/chalk/page/figures.js", "working-space/tools/render/chalk/page/board.js"]
BOT = ("github-actions[bot]", "41898282+github-actions[bot]@users.noreply.github.com")


class Stop(Exception):
    """Work is saved; the run ends here."""


def say(text: str) -> None:
    print(text, flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(text + "\n")


def sections(text: str) -> dict[str, str]:
    """owner-review.md: {section: what the owner wrote}. An unknown name is an error, so nothing is missed."""
    text, found, name = re.sub(r"<!--.*?-->", "", text, flags=re.S), {}, None
    for line in text.splitlines():
        head = re.match(r"^##\s+(\S+)\s*$", line)
        if head:
            name = head[1].lower()
        elif name:
            found[name] = found.get(name, "") + line + "\n"
        elif line.strip() and not line.startswith("# "):
            raise SystemExit("owner-review.md: có chữ nằm ngoài mục ## script, ## visuals hoặc ## pack")
    found = {k: v.strip() for k, v in found.items() if v.strip()}
    if set(found) - {"script", "visuals", "pack"}:
        raise SystemExit(f"owner-review.md: mục không hợp lệ {sorted(set(found) - {'script', 'visuals', 'pack'})}")
    return found


class Stage1:
    def __init__(self, root: Path, row: dict, runner, remote: bool, dry: bool, accept: bool = False, stop_after: str = ""):
        self.root, self.ws, self.id, self.title = root, root / "working-space", row["id"], row["title"]
        self.ep = self.ws / "episodes/scenario" / self.id
        self.state_file = self.ep / "auto/stage1.json"
        self.branch = f"{'dryrun' if dry else 'auto'}/{self.id}-script"
        self.runner, self.remote, self.dry, self.accept, self.stop_after = runner, remote, dry, accept, stop_after
        self.claude = select_episode.config(self.ws)["claude"]
        self.private = Path(os.environ.get("RUNNER_TEMP") or tempfile.gettempdir()) / f"narron-{self.id}"
        self.state: dict = {}

    # git
    def git(self, *args: str, ok=(0,)) -> str:
        done = subprocess.run(["git", *args], cwd=self.root, capture_output=True, text=True, env=git_env())
        if done.returncode not in ok:
            raise SystemExit(f"git {args[0]} lỗi: {done.stderr[-400:]}")
        return done.stdout.strip()

    def open_branch(self) -> None:
        if self.git("status", "--porcelain"):
            raise SystemExit("Thư mục đang có thay đổi chưa commit. Chạy trên một bản clone sạch.")
        start = self.git("rev-parse", "HEAD")
        there = self.git("ls-remote", "--heads", "origin", self.branch) if self.remote else self.git("branch", "--list", self.branch)
        if there:
            if self.remote:
                self.git("fetch", "-q", "origin", f"+refs/heads/{self.branch}:refs/remotes/origin/{self.branch}")
            self.git("checkout", "-q", "-B", self.branch, *([f"origin/{self.branch}"] if self.remote else [self.branch]))
            # An old branch still gets today's tools and skills.
            self.git("-c", f"user.name={BOT[0]}", "-c", f"user.email={BOT[1]}", "merge", "-q", "--no-edit", start)
        else:
            self.git("checkout", "-q", "-b", self.branch)
        self.state = json.loads(self.state_file.read_text(encoding="utf-8")) if self.state_file.is_file() else {
            "id": self.id, "dry_run": self.dry, "done": {}, "failed": {}, "rounds": [], "gate": None}

    def save(self, message: str) -> None:
        """Commit only this episode's files. Anything else a step touched is put back."""
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        self.state_file.write_text(json.dumps(self.state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        mine = [f"working-space/episodes/scenario/{self.id}", f"working-space/publish/media/{self.id}", "working-space/channel_planning/courses", *SHARED]
        self.git("add", "-A", "--", *[p for p in mine if (self.root / p).exists()])
        staged = self.git("diff", "--cached", "--name-only")
        if staged:
            self.git("-c", f"user.name={BOT[0]}", "-c", f"user.email={BOT[1]}", "commit", "-q", "-m", f"{self.id}: {message}")
        stray = self.git("status", "--porcelain")
        if stray:
            say(f"  - trả lại file ngoài phạm vi của tập: {', '.join(line[3:] for line in stray.splitlines()[:6])}")
            self.git("checkout", "-q", "HEAD", "--", ".")
            self.git("clean", "-fdq")
        if self.remote:
            self.git("push", "-q", "origin", f"HEAD:refs/heads/{self.branch}")

    # steps
    def do(self, key: str, step: str, review: str = "", note: str = "") -> dict:
        """Run a step once. A step already done gives back what it found then."""
        done, failed = self.state["done"], self.state["failed"]
        if key in done:
            return done[key]
        if failed.get(key, 0) >= 2:
            raise Stop(f"bước {key} đã lỗi 2 lần chạy. Xem lý do rồi chạy lại với redo_step={key}.")
        extra = note
        for attempt in (1, 2):
            try:
                if step == "visuals":
                    checks.estimate(self.ws, self.id)
                ran = self.runner(self.root, step, self.id, self.claude, self.private / f"{key}-{attempt}.jsonl", review, extra)
                found = checks.CHECKS[step](self.ws, self.id) or {}
                break
            except checks.NotMet as exc:
                kind, why = "check", str(exc)
                extra = f"{note}\n\nThis step was just run and its result does not pass this check. Read what is there and fix only that:\n{why}"
            except StepFailed as exc:
                kind, why = exc.kind, str(exc)
            if attempt == 2 or kind in ("quota", "auth", "other"):
                # Out of quota is not the step's fault: it does not count against it.
                if kind != "quota":
                    failed[key] = failed.get(key, 0) + 1
                self.save(f"dừng ở {key}")
                raise Stop(f"bước {key} dừng ({kind}): {why}")
            say(f"  - {key}: chưa đạt ({kind}), làm lại một lần")
        failed.pop(key, None)
        done[key] = found | {k: ran[k] for k in ("turns", "secs") if k in ran}
        shown = f" · {found['gay']} Gãy, {found['cung']} Cứng → {found['score']:g}" if "score" in found else ""
        say(f"- {key}: xong{shown} · {ran.get('turns', 0)} lượt, {ran.get('secs', 0)} giây" + (f" · bị chặn quyền: {', '.join(ran['denied'])}" if ran.get("denied") else ""))
        self.save(key)
        return done[key]

    def reached(self, name: str) -> None:
        if name == self.stop_after and name != ORDER[-1]:
            raise Stop(f"dừng sau {name} theo yêu cầu")

    def newest(self) -> str:
        return str(gate.newest(self.ep / "reviews").relative_to(self.root))

    def script_hash(self) -> str:
        return hashlib.sha256(checks.P.script(self.ws, self.id, "podcast").read_bytes()).hexdigest()[:16]

    def listen_loop(self) -> dict:
        """First hearing, then fix and rescore, at most ROUNDS times."""
        last = self.do("listen", "listen")
        for n in range(1, ROUNDS + 1):
            self.do(f"apply-{n}", "apply", self.newest())
            now = self.do(f"recheck-{n}", "recheck", self.newest())
            if now["score"] >= gate.PASS:
                return now
            if (now["gay"], now["cung"]) >= (last["gay"], last["cung"]):
                break   # another round of the same would not help
            last = now
        return now

    def fresh_loop(self) -> dict:
        """One more first hearing by someone who cannot see the earlier reviews, fixed and rescored once."""
        if "fresh-listen" not in self.state["done"]:
            aside = Path(tempfile.mkdtemp())
            for name in ("reviews", "auto"):
                shutil.move(self.ep / name, aside / name)
            try:
                try:
                    self.fresh_result = self.runner(self.root, "listen", self.id, self.claude, self.private / "fresh-listen.jsonl", "", "")
                    found = checks.counted(self.ws, self.id)
                except (StepFailed, checks.NotMet) as exc:
                    shutil.rmtree(self.ep / "reviews", ignore_errors=True)
                    shutil.move(aside / "reviews", self.ep / "reviews")
                    kind = getattr(exc, "kind", "check")
                    if kind != "quota":
                        self.state["failed"]["fresh-listen"] = self.state["failed"].get("fresh-listen", 0) + 1
                    raise Stop(f"bước fresh-listen dừng ({kind}): {exc}") from exc
                shutil.move(aside / "reviews", self.ep / "reviews/round-1")
            finally:
                shutil.rmtree(self.ep / "auto", ignore_errors=True)
                shutil.move(aside / "auto", self.ep / "auto")
            self.state["done"]["fresh-listen"] = found | {k: self.fresh_result[k] for k in ("turns", "secs")}
            say(f"- fresh-listen: xong · {found['gay']} Gãy, {found['cung']} Cứng → {found['score']:g}")
            self.save("fresh-listen")
        self.do("fresh-apply", "apply", self.newest())
        return self.do("fresh-recheck", "recheck", self.newest())

    def final(self, score: dict) -> dict:
        """The lesson contract once more, because the listener's fixes may have broken it."""
        before = self.script_hash()
        found = self.do("final-check", "final-check")
        if not gate.clean(found):
            self.state.setdefault("before_final", before)
            self.do("final-fix", "final-fix")
            if self.script_hash() != self.state["before_final"]:
                score = self.do("final-recheck", "recheck", self.newest())
            found = self.do("final-check-2", "final-check")
        self.state["final"] = {k: found[k] for k in ("podcast", "lesson", "link", "changes")}
        return score

    def owner(self) -> None:
        """Carry out owner-review.md: the script first, then whatever is built on it."""
        path = self.ep / "owner-review.md"
        if not path.is_file():
            return
        asked, done = sections(path.read_text(encoding="utf-8")), self.state["done"]
        n = 1 + sum(k.startswith("owner-script-") for k in done)
        if "script" in asked:
            self.do(f"owner-script-{n}", "review-fix", note="Ignore auto/review.md this time. The owner asks for exactly this, and it wins over any earlier review:\n" + asked["script"])
            score = self.do(f"owner-recheck-{n}", "recheck", self.newest())
            self.state["gate"] = {"passed": score["score"] >= gate.PASS, "score": score["score"], "by": f"owner-recheck-{n}"}
            for key in ("final-check", "final-fix", "final-recheck", "final-check-2", "visuals", "pack"):
                done.pop(key, None)
            self.state.pop("before_final", None)
        for key in ("visuals", "pack"):
            if key in asked:
                done.pop(key, None)
                self.state.setdefault("notes", {})[key] = "The files exist. The owner asks for exactly this, change only that:\n" + asked[key]
        path.rename(self.ep / f"auto/owner-review-{len(list((self.ep / 'auto').glob('owner-review-*.md'))) + 1}.md")
        self.save("ý kiến của chủ kênh")

    def write(self) -> None:
        for step in ("spec", "spec-review", "write"):
            self.do(step, step)
            self.reached(step)
        if not gate.clean(self.do("review", "review")):
            self.do("review-fix", "review-fix")
        self.reached("review")
        score = self.listen_loop()
        self.set_gate(score, "listen")
        self.reached("listen")
        score = self.fresh_loop()
        self.set_gate(score, "fresh")
        self.reached("fresh")

    def set_gate(self, score: dict, by: str) -> None:
        if (self.state.get("gate") or {}).get("by", "").startswith("owner"):
            return
        self.state["gate"] = {"passed": score["score"] >= gate.PASS, "score": score["score"], "by": by}
        self.need_gate()

    def need_gate(self) -> None:
        if not self.state["gate"]["passed"] and not self.accept:
            raise Stop("GATE")

    def run(self) -> str:
        """Returns why it stopped, or an empty string when everything is made."""
        try:
            if self.state.get("gate"):
                self.owner()
            if not (self.state.get("gate") or {}).get("by", "").startswith("owner"):
                self.write()
            self.need_gate()
            gate_now = self.state["gate"]
            score = self.final({"score": gate_now["score"]})
            self.state["gate"] |= {"passed": score["score"] >= gate.PASS, "score": score["score"]}
            self.need_gate()
            self.reached("final")
            for step in ("visuals", "pack"):
                self.do(step, step, note=self.state.get("notes", {}).get(step, ""))
                self.reached(step)
            return ""
        except Stop as stop:
            return str(stop)

    # the pull request
    def tag(self, why: str) -> str:
        head = "[CHẠY THỬ] " if self.dry else ""
        if why == "GATE":
            return head + "[CHƯA ĐẠT 8] "
        if why:
            return head + "[DỞ DANG] "
        final = self.state.get("final") or {}
        return head + ("[CÒN LỖI] " if any(final.get(k) == "fail" for k in ("podcast", "lesson", "link")) else "") + ("[CHƯA ĐẠT 8] " if not self.state["gate"]["passed"] else "")

    def body(self, why: str) -> str:
        d, ep = self.state["done"], f"working-space/episodes/scenario/{self.id}"
        scored = [f"| {k} | {v['gay']} | {v['cung']} | {v['score']:g} |" for k, v in d.items() if "score" in v]
        lines = [f"**{self.id} — {self.title}**", ""]
        if why:
            lines += ["**Chưa xong.** " + ("Kịch bản chưa đạt 8 điểm. Đừng merge." if why == "GATE" else why), ""]
        if self.state.get("gate"):
            lines.append(f"- Điểm cuối: **{self.state['gate']['score']:g}** ({'đạt' if self.state['gate']['passed'] else 'chưa đạt'} cổng 8)")
        if self.state.get("final"):
            f = self.state["final"]
            lines.append(f"- Kiểm cuối: podcast {f['podcast']}, lesson {f['lesson']}, liên kết {f['link']}, còn {f['changes']} chỗ đề nghị sửa (`{ep}/auto/final-check.md`)")
        if (self.ep / "auto/gaps.md").is_file():
            lines.append(f"- Nguồn còn thiếu: `{ep}/auto/gaps.md`")
        if scored:
            lines += ["", "| Lượt chấm | Gãy | Cứng | Điểm |", "|---|---|---|---|", *scored]
        lines += ["", "**Đọc gì:**", f"- Podcast: `{ep}/script/{self.id}.txt`", f"- Lesson: `{ep}/script/{self.id}-lesson.txt`",
                  f"- Thumbnail, tiêu đề, caption: `working-space/publish/media/{self.id}/`", "",
                  "**Merge = duyệt nội dung.** Chưa ưng thì tạo "
                  f"`{ep}/owner-review.md` trên nhánh `{self.branch}` với mục `## script`, `## visuals` hoặc `## pack`, rồi chạy lại stage 1 với ID này.",
                  "", "🤖 Generated with [Claude Code](https://claude.com/claude-code)"]
        return "\n".join(lines)

    def pull_request(self, why: str) -> None:
        title, body = f"{self.tag(why)}{self.id}: nội dung ({self.title})", self.body(why)
        if not self.remote:
            say(f"\n(không mở PR)\n{title}\n\n{body}")
            return
        def gh(*args):
            return subprocess.run(["gh", *args], cwd=self.root, capture_output=True, text=True)
        there = gh("pr", "list", "--head", self.branch, "--state", "open", "--json", "url", "--jq", ".[0].url").stdout.strip()
        done = gh("pr", "edit", there, "--title", title, "--body", body) if there else gh("pr", "create", "--base", "main", "--head", self.branch, "--title", title, "--body", body)
        if done.returncode:
            raise SystemExit(f"không mở được PR: {done.stderr[-300:]}")
        say(f"\nPR: {there or done.stdout.strip()}")


def git_env() -> dict:
    """The push key goes to git by environment only. It is not in .git/config, where a step could read it."""
    env, token = dict(os.environ), os.environ.get("GH_TOKEN")
    if token and os.environ.get("GITHUB_ACTIONS"):
        key = base64.b64encode(f"x-access-token:{token}".encode()).decode()
        env |= {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "http.https://github.com/.extraheader", "GIT_CONFIG_VALUE_0": f"AUTHORIZATION: basic {key}"}
    return env


def unmerged(root: Path) -> list[str]:
    """Open pull requests of earlier runs. A new ID waits for them."""
    done = subprocess.run(["gh", "pr", "list", "--state", "open", "--json", "headRefName", "--jq", ".[].headRefName"], cwd=root, capture_output=True, text=True)
    if done.returncode:
        raise SystemExit("không hỏi được danh sách PR đang mở")
    return [b for b in done.stdout.split() if b.startswith("auto/")]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--episode", default="")
    ap.add_argument("--dry-run", action="store_true", help="copy an old episode instead of calling Claude")
    ap.add_argument("--no-remote", action="store_true", help="no push and no pull request")
    ap.add_argument("--stop-after", default="", choices=["", *ORDER])
    ap.add_argument("--redo", default="", help="forget these steps (comma between them) and run them again")
    ap.add_argument("--accept-below-8", action="store_true")
    ap.add_argument("--root", type=Path, default=HERE.parents[2])
    a = ap.parse_args()
    root = a.root.resolve()
    if not a.episode and not a.no_remote and not a.dry_run and (waiting := unmerged(root)):
        say(f"Chưa chọn ID mới: còn PR chưa merge ({', '.join(waiting)}).")
        return 0
    try:
        row = select_episode.select(root / "working-space", a.episode)
    except select_episode.NothingToDo as none:
        say(str(none))
        return 0
    if a.dry_run:
        import fake_claude
        runner = fake_claude.run
    else:
        runner = run_step.run
    job = Stage1(root, row, runner, not a.no_remote, a.dry_run, a.accept_below_8, a.stop_after)
    say(f"## Stage 1: {row['id']} — {row['title']}" + (" (chạy thử, không gọi Claude)" if a.dry_run else ""))
    job.open_branch()
    for key in filter(None, a.redo.replace(" ", "").split(",")):
        if key not in job.state["done"] and key not in job.state["failed"]:
            raise SystemExit(f"redo: {key} chưa chạy lần nào. Đã có: {', '.join(job.state['done'])}")
        job.state["done"].pop(key, None)
        job.state["failed"].pop(key, None)
    why = job.run()
    job.save("kết quả stage 1")
    if why and why != "GATE":
        say(f"\n**Dừng:** {why}")
    job.pull_request(why)
    return 1 if why and why != "GATE" and not why.startswith("dừng sau") else 0


if __name__ == "__main__":
    sys.exit(main())
