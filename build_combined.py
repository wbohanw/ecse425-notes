#!/usr/bin/env python3
"""Build a single combined markdown with images inline, organised by actual PDF page."""
import re
from pathlib import Path

ROOT = Path("/Users/bohan.wang/Downloads/ECSE425/markdown")
SRC = ROOT / "full_text.txt"
IMG_DIR = ROOT / "images"
OUT = ROOT / "full_lecture.md"

# Drop images smaller than this — mostly McGill shield logos & tiny decorations
MIN_IMG_BYTES = 2000

# Lecture boundaries on actual PDF pages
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

# Index images by page number — filenames are img-PPP-NNN.png
page_to_imgs: dict[int, list[str]] = {}
for p in sorted(IMG_DIR.glob("img-*.png")):
    m = re.match(r"img-(\d+)-(\d+)\.png", p.name)
    if not m:
        continue
    if p.stat().st_size < MIN_IMG_BYTES:
        continue
    page_num = int(m.group(1))
    page_to_imgs.setdefault(page_num, []).append(p.name)

text = SRC.read_text()
pages = text.split("\f")
if pages and not pages[-1].strip():
    pages = pages[:-1]

FOOTER_RE = re.compile(
    r"^\s*©\s*\d{4}[^\n]*ECSE\s*425[^\n]*Lecture\s*\d+\s*\d+\s*$",
    re.MULTILINE,
)

def clean_page(raw: str) -> str:
    cleaned = FOOTER_RE.sub("", raw)
    lines = [ln.rstrip() for ln in cleaned.splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    out, blanks = [], 0
    for ln in lines:
        if ln.strip():
            out.append(ln); blanks = 0
        else:
            blanks += 1
            if blanks == 1:
                out.append("")
    return "\n".join(out)

def lecture_for_page(p: int) -> int:
    for num, start, end in LECTURES:
        if start <= p <= end:
            return num
    return 0

parts = [
    "# ECSE 425 — Full Lecture Notes",
    "",
    "Converted from `full lectire.pdf` (541 pages). Section headings use **actual PDF page numbers**, not the slide-labelled page numbers in PPT footers.",
    "",
    "## Contents",
    "",
]
for num, start, end in LECTURES:
    parts.append(f"- [Lecture {num}](#lecture-{num}) — PDF pages {start}–{end}")
parts.append("")
parts.append("---")
parts.append("")

current_lecture = 0
for p in range(1, len(pages) + 1):
    lec = lecture_for_page(p)
    if lec != current_lecture:
        current_lecture = lec
        _, ls, le = LECTURES[lec - 1]
        parts.append("")
        parts.append(f"# Lecture {lec}")
        parts.append(f"_PDF pages {ls}–{le}._")
        parts.append("")

    body = clean_page(pages[p - 1])
    parts.append(f"## PDF Page {p}")
    parts.append("")
    if body.strip():
        parts.append("```")
        parts.append(body)
        parts.append("```")
        parts.append("")
    imgs = page_to_imgs.get(p, [])
    for img in imgs:
        parts.append(f"![page {p} image](images/{img})")
        parts.append("")

OUT.write_text("\n".join(parts))
kb = OUT.stat().st_size / 1024
total_imgs = sum(len(v) for v in page_to_imgs.values())
print(f"Wrote {OUT} ({kb:.1f} KB) with {total_imgs} images referenced across {len(page_to_imgs)} pages.")
