#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Keilbot contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check the format of the scene-terms table in docs/GLOSSARY.md (D-021).

Every row has five non-empty cells, terms are unique (ignoring case) and in
alphabetical order, and no row contains a link. Exit code 1 lists each problem.
"""
import re
import sys
from pathlib import Path

HEADING = "## 2. Scene terms"
HEADER = ["Term", "Variants", "Meaning", "Region or usage", "Added by"]


def rows(text: str):
    start = text.find(HEADING)
    if start < 0:
        raise SystemExit(f"missing heading '{HEADING}'")
    lines = text[start:].splitlines()[1:]
    table = []
    for number, line in enumerate(lines, 1):
        if line.startswith("## "):
            break
        if line.startswith("|"):
            table.append((number, [c.strip() for c in line.strip().strip("|").split("|")]))
    return table


def check(text: str) -> list[str]:
    table = rows(text)
    problems = []
    if not table or table[0][1] != HEADER:
        return [f"table header must be: {' | '.join(HEADER)}"]
    seen = []
    for number, cells in table[2:]:
        where = f"row {number} after the heading"
        if len(cells) != len(HEADER):
            problems.append(f"{where}: {len(cells)} cells, expected {len(HEADER)}")
            continue
        if any(not c for c in cells):
            problems.append(f"{where}: empty cell (use '-' for no variants)")
        if re.search(r"https?://|www\.|\]\(", " ".join(cells)):
            problems.append(f"{where}: links are not allowed")
        seen.append((cells[0].lower(), cells[0], where))
    keys = [k for k, _, _ in seen]
    for key, term, where in seen:
        if keys.count(key) > 1:
            problems.append(f"{where}: duplicate term '{term}'")
    if keys != sorted(keys):
        problems.append("terms are not in alphabetical order")
    return sorted(set(problems))


if __name__ == "__main__":
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/GLOSSARY.md")
    found = check(path.read_text(encoding="utf-8"))
    for p in found:
        print(p)
    sys.exit(1 if found else 0)
