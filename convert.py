#!/usr/bin/env python3
"""Split pdftotext output into per-lecture markdown files with actual PDF page numbers."""
import re
from pathlib import Path

ROOT = Path("/Users/bohan.wang/Downloads/ECSE425/markdown")
SRC = ROOT / "full_text.txt"

# Lecture boundaries: (lecture_num, start_page, end_page) — based on actual PDF pages
LECTURES = [
    (1, 1, 56),
    (2, 57, 139),
    (3, 140, 172),
    (4, 173, 227),
    (5, 228, 254),
    (6, 255, 274),
    (7, 275, 354),
    (8, 355, 410),
    (9, 411, 447),
    (10, 448, 512),
    (11, 513, 541),
]

text = SRC.read_text()
pages = text.split("\f")
# pdftotext leaves a trailing empty page after the last \f — trim
if pages and not pages[-1].strip():
    pages = pages[:-1]

# Regex to strip the copyright footer that appears on most slide pages.
# Examples:
#   © 2026 Brett H. Meyer   ECSE 425, W-26, Lecture 1   2
#   © 2026 Harris, Meyer   ECSE 425, W-26, Lecture 1   50
FOOTER_RE = re.compile(
    r"^\s*©\s*\d{4}[^\n]*ECSE\s*425[^\n]*Lecture\s*\d+\s*\d+\s*$",
    re.MULTILINE,
)

def clean_page(raw: str) -> str:
    # Strip footer lines
    cleaned = FOOTER_RE.sub("", raw)
    # Collapse trailing whitespace and excessive blank lines
    lines = [ln.rstrip() for ln in cleaned.splitlines()]
    # Drop leading/trailing empties
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    # Collapse 3+ blank lines to 1 blank line
    out = []
    blanks = 0
    for ln in lines:
        if ln.strip():
            out.append(ln)
            blanks = 0
        else:
            blanks += 1
            if blanks == 1:
                out.append("")
    return "\n".join(out)

def page_to_md(page_num: int, raw: str) -> str:
    body = clean_page(raw)
    return f"## PDF Page {page_num}\n\n```\n{body}\n```\n"

# Write one markdown per lecture
index_lines = ["# ECSE 425 — Full Lecture Notes (Markdown)\n",
               "Converted from `full lectire.pdf`. Headings use **actual PDF page numbers**, not slide-labelled page numbers.\n",
               "## Lectures\n"]

for lec_num, start, end in LECTURES:
    fname = f"lecture_{lec_num:02d}.md"
    out_path = ROOT / fname
    parts = [f"# ECSE 425 — Lecture {lec_num}",
             f"_PDF pages {start}–{end} ({end - start + 1} pages)._\n"]
    for p in range(start, end + 1):
        raw = pages[p - 1] if p - 1 < len(pages) else ""
        parts.append(page_to_md(p, raw))
    out_path.write_text("\n".join(parts))
    index_lines.append(f"- [Lecture {lec_num}]({fname}) — PDF pages {start}–{end}")

(ROOT / "README.md").write_text("\n".join(index_lines) + "\n")
print(f"Wrote {len(LECTURES)} lecture markdown files + README.md to {ROOT}")
