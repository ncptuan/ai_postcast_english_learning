#!/usr/bin/env python3
import re
import subprocess
from pathlib import Path

base = Path(__file__).resolve().parent
subprocess.check_call(["pdftotext", "-layout", str(base / "eaquals-core-inventory-april2011.pdf"), str(base / "eaquals-core-inventory-april2011.txt")])
subprocess.check_call(["pdftotext", "-layout", str(base / "eaquals-core-inventory-posters-2018.pdf"), str(base / "eaquals-core-inventory-posters-2018.txt")])

keys = re.compile(
    r"love swimming|like dancing|like reading|hate being|waiting for|sitting in the sun|"
    r"going swimming|I['’]d like|I would like|enjoy|likes and dislikes|less core|italic|"
    r"swimming|dancing|\blike\b|\bhate\b|\blove\b|\bswim\b|\bdance\b|\bread\b|"
    r"-ing|to-infinitive|verb \+",
    re.I,
)

out = []

def dump(label, path):
    raw = path.read_text(errors="replace")
    pages = raw.split("\f")
    out.append(f"FILE {path.name} PAGES {len(pages)} CHARS {len(raw)}")
    for i, page in enumerate(pages, 1):
        if not keys.search(page):
            continue
        lines = [ln.rstrip() for ln in page.splitlines()]
        nonempty = [ln for ln in lines if ln.strip()]
        out.append(f"\n##### {label} PAGE {i} #####")
        out.append("HEAD: " + " | ".join(nonempty[:4])[:400])
        for n, ln in enumerate(lines):
            if keys.search(ln):
                start = max(0, n - 1)
                end = min(len(lines), n + 2)
                out.append(f"-- L{n+1}")
                for k in range(start, end):
                    out.append(lines[k])
                out.append("----")

dump("INVENTORY", base / "eaquals-core-inventory-april2011.txt")
dump("POSTERS", base / "eaquals-core-inventory-posters-2018.txt")

# first two inventory pages in full for title/date
raw = (base / "eaquals-core-inventory-april2011.txt").read_text(errors="replace")
pages = raw.split("\f")
out.append("\n\n===== INVENTORY PAGE 1 FULL =====")
out.append(pages[0])
if len(pages) > 1:
    out.append("\n===== INVENTORY PAGE 2 FULL =====")
    out.append(pages[1][:4000])

# legend search across all pages: core, italic
out.append("\n===== LEGEND LINES =====")
for i, page in enumerate(pages, 1):
    for ln in page.splitlines():
        if re.search(r"italic|less core|core exponent|bold|roman|grey|gray", ln, re.I):
            out.append(f"P{i}: {ln.rstrip()}")

(base / "inventory-extract.txt").write_text("\n".join(out))
print("wrote inventory-extract.txt", len(out), "blocks")
print("poster chars", len((base / "eaquals-core-inventory-posters-2018.txt").read_text(errors="replace")))
