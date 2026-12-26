"""Run one step as a fresh `claude -p` session.

Everything printed here can end up in a public log, so Claude's own words are never printed.
The full transcript goes to a file that the caller keeps private.

    python3 working-space/tools/auto/run_step.py write A1-02 --only lesson     print the task, to do the step by hand
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXTS = json.loads((HERE / "steps.json").read_text(encoding="utf-8"))
STEPS = {k: v for k, v in TEXTS.items() if not k.startswith("_")}
# Only these reach Claude. Keys for R2 and GitHub never do.
KEEP_ENV = re.compile(r"^(PATH|HOME|USER|LOGNAME|SHELL|LANG|LC_.*|TERM|TMPDIR|TZ|CI|UV_.*|PLAYWRIGHT_.*|CLAUDE_CODE_OAUTH_TOKEN)$")
BASE_TOOLS = ["Read", "Write", "Edit", "Glob", "Grep", "Skill", "TodoWrite"] + [
    f"Bash({c} *)" for c in ("python3", "uv run", "ls", "cat", "head", "tail", "wc", "grep", "sort", "diff", "mkdir", "cp", "find", "git diff", "git status")]
WEB_TOOLS = ["WebSearch", "WebFetch"]
CHALK_TOOLS = ["Bash(node *)", "Bash(ffmpeg *)", "Bash(cd *)", "Bash(seq *)"]
AGENT_TOOLS = ["Agent", "Task"]
DENY = ["Bash(git push *)", "Bash(git commit *)", "Bash(git checkout *)", "Bash(git reset *)", "Bash(gh *)", "Bash(curl *)", "Bash(sudo *)", "Bash(env *)", "Bash(printenv *)"]
KINDS = [
    ("quota", re.compile(r"usage limit|rate.?limit|quota|credit balance|limit reached|hit your .*limit|too many requests|\b429\b", re.I)),
    ("auth", re.compile(r"unauthori[sz]ed|authentication|invalid (api key|token|credentials)|oauth token|/login|\b401\b", re.I)),
    ("transient", re.compile(r"overloaded|timed? ?out|econnreset|enotfound|network|socket|\b50[0234]\b|\b529\b", re.I)),
]
RULES = """AUTO_WORKFLOW=1. Nobody can answer you. Follow the section "Running unattended" in AGENTS.md.
Do this one step with the skill `{skill}`, then stop. Do not start another step.
"""
COUNT_MARKER = """
The first line of the review file you write must be exactly this, with the two numbers of faults that stand in it:
<!-- narron-gate: gay=N cung=N -->"""
CHECK_MARKER = """
The first line of the report must be exactly this. Each side is pass or fail; changes is how many changes the report asks for:
<!-- narron-check: podcast=pass lesson=pass link=pass changes=N -->"""


class StepFailed(Exception):
    def __init__(self, kind: str, message: str):
        super().__init__(message)
        self.kind = kind


def prompt(step: str, ident: str, review: str = "", note: str = "", only: str = "") -> str:
    """The whole text of one step. `only` is "lesson" when the podcast is finished and only the lesson is made again."""
    spec, ep = STEPS[step], f"working-space/episodes/scenario/{ident}"
    task = spec[f"{only}_only" if only else "task"].replace("{BOARD}", TEXTS["_board"])
    text = RULES.format(skill=spec["skill"]) + "\n" + task.replace("{REVIEW}", review).replace("{EP}", ep).replace("{ID}", ident)
    text += COUNT_MARKER if spec.get("count_marker") else CHECK_MARKER if spec.get("check_marker") else ""
    return text + (f"\n\n{note}" if note else "")


def command(step: str, text: str, claude: dict) -> list[str]:
    spec = STEPS[step]
    tools = BASE_TOOLS + (WEB_TOOLS if spec.get("web") else []) + (CHALK_TOOLS if spec.get("chalk") else []) + (AGENT_TOOLS if spec.get("agent") else [])
    deny = DENY + ([] if spec.get("web") else WEB_TOOLS) + ([] if spec.get("agent") else AGENT_TOOLS)
    return ["claude", "-p", text, "--model", claude["model"], "--effort", claude["effort"], "--max-turns", str(spec["max_turns"]),
            "--permission-mode", "acceptEdits", "--output-format", "stream-json", "--verbose",
            "--add-dir", "/tmp", "--allowedTools", *tools, "--disallowedTools", *deny]


def classify(text: str) -> str:
    return next((kind for kind, pattern in KINDS if pattern.search(text)), "other")


def refused(denials: list[dict]) -> list[str]:
    """Which tools and programs were not allowed. Only program names: the rest of a command stays private."""
    names = set()
    for d in denials:
        tool, line = d.get("tool_name", "?"), str((d.get("tool_input") or {}).get("command", ""))
        programs = [m[1] for part in re.split(r"&&|\|\||[;|\n]", line) if (m := re.match(r"\s*([a-z][a-z0-9_.-]{0,20})(?=\s|$)", part))]
        names.add(f"{tool}({' '.join(dict.fromkeys(programs))[:60]})" if programs else tool)
    return sorted(names)


def outcome(stdout: str, stderr: str, code: int) -> dict:
    """Turns and seconds of a finished session. Raises StepFailed when it did not finish."""
    result = {}
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "result":
            result = event
    if result.get("subtype") == "error_max_turns":
        raise StepFailed("other", f"hết {result.get('num_turns')} lượt trước khi xong")
    if code or not result or result.get("is_error"):
        kind = classify(f"{result.get('result') or ''}\n{stderr}"[-3000:])
        raise StepFailed(kind, f"Claude dừng với mã {code}, loại lỗi {kind}")
    return {"turns": result.get("num_turns", 0), "denied": refused(result.get("permission_denials") or [])}


def environment() -> dict:
    env = {k: v for k, v in os.environ.items() if KEEP_ENV.match(k)}
    return env | {"AUTO_WORKFLOW": "1", "CLAUDE_CODE_SUBPROCESS_ENV_SCRUB": "1"}   # the token stays out of Claude's own shell commands


def run(root: Path, step: str, ident: str, claude: dict, transcript: Path, review: str = "", note: str = "", only: str = "") -> dict:
    started = time.time()
    try:
        done = subprocess.run(command(step, prompt(step, ident, review, note, only), claude), cwd=root, env=environment(),
                              capture_output=True, text=True, timeout=3600, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired as exc:
        raise StepFailed("transient", "quá 60 phút") from exc
    transcript.parent.mkdir(parents=True, exist_ok=True)
    transcript.write_text(done.stdout + "\n" + done.stderr, encoding="utf-8")
    return outcome(done.stdout, done.stderr, done.returncode) | {"secs": round(time.time() - started)}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Print the task of one step, as the workflow gives it to Claude.")
    ap.add_argument("step", choices=STEPS)
    ap.add_argument("id")
    ap.add_argument("--only", default="", choices=["", "lesson"])
    ap.add_argument("--review", default="", help="apply, recheck: the review file")
    a = ap.parse_args()
    if a.only and f"{a.only}_only" not in STEPS[a.step]:
        raise SystemExit(f"{a.step} is not part of a run that only makes the {a.only}")
    print(prompt(a.step, a.id, a.review, "", a.only))
