#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Keilbot contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Keilbot content check.

Finds slurs, harassment and abusive phrases (English and German) in what a
pull request adds, in issue and pull request text, and finds identifiers in
source code that name a characteristic protected by anti-discrimination law
(AGENTS.md 3.1, rules 1 and 12). Standard library only.

Usage:
  check_terms.py diff --repo DIR --base SHA --head SHA   lines a change adds
  check_terms.py files --repo DIR                         every tracked file
  check_terms.py event --event FILE                       issue/PR/comment text
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
BLOCKED_FILE = HERE / "blocked-terms.txt"
TRAITS_FILE = HERE / "protected-traits.txt"

ALLOW_MARKER = "content-check: allow"
# The check never reads its own rule files and tests.
SELF_DIR = ".github/content-check/"
# Prose: checked for abusive terms, not for protected-trait identifiers.
PROSE_SUFFIXES = {".md", ".txt", ".rst", ".adoc"}
PROSE_DIRS = ("docs/", "LICENSES/", ".github/ISSUE_TEMPLATE/")
LICENCE_FILES = {"LICENSE", "COPYING"}
COMMENT_PREFIXES = ("#", "//", "/*", "*", "--", ";", "<!--", '"""', "'''")

UMLAUTS = str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"})
LEET = str.maketrans(
    {"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t",
     "@": "a", "$": "s", "!": "i"}
)
CAMEL = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")


@dataclass(frozen=True)
class Rule:
    category: str
    pattern: re.Pattern


@dataclass(frozen=True)
class Finding:
    kind: str  # "blocked" or "protected"
    category: str
    where: str  # file path or text label
    line: int


def load_rules(path: Path) -> list[Rule]:
    rules = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        category, pattern = line.split(None, 1)
        rules.append(Rule(category, re.compile(pattern.strip())))
    return rules


def normalise(text: str) -> str:
    return unicodedata.normalize("NFKC", text).lower().translate(UMLAUTS)


def variants(text: str) -> set[str]:
    """The normalised text, and the same with symbols read as letters."""
    base = normalise(text)
    return {base, base.translate(LEET)}


def is_prose(path: str) -> bool:
    return (
        Path(path).suffix.lower() in PROSE_SUFFIXES
        or path.startswith(PROSE_DIRS)
        or Path(path).name in LICENCE_FILES
    )


def is_comment(line: str) -> bool:
    return line.lstrip().startswith(COMMENT_PREFIXES)


class Checker:
    def __init__(self, blocked: list[Rule], traits: list[Rule]):
        self.blocked = blocked
        self.traits = traits

    @classmethod
    def default(cls) -> "Checker":
        return cls(load_rules(BLOCKED_FILE), load_rules(TRAITS_FILE))

    def check_line(self, text: str, where: str, line: int, *, code: bool,
                   honour_allow: bool = True) -> list[Finding]:
        if honour_allow and ALLOW_MARKER in text.lower():
            return []
        found: dict[tuple[str, str], Finding] = {}
        for variant in variants(text):
            for rule in self.blocked:
                if rule.pattern.search(variant):
                    found[("blocked", rule.category)] = Finding(
                        "blocked", rule.category, where, line)
        if code and not is_comment(text):
            ident = normalise(CAMEL.sub("_", text))
            for rule in self.traits:
                if rule.pattern.search(ident):
                    found[("protected", rule.category)] = Finding(
                        "protected", rule.category, where, line)
        return list(found.values())

    def check_file_lines(self, path: str, lines) -> list[Finding]:
        if path.startswith(SELF_DIR):
            return []
        code = not is_prose(path)
        out = []
        for number, text in lines:
            out += self.check_line(text, path, number, code=code)
        return out

    def check_text(self, text: str, label: str) -> list[Finding]:
        # Issue and PR text: abusive terms only; the allow marker is ignored.
        out = []
        for number, line in enumerate(text.splitlines(), 1):
            out += [f for f in self.check_line(line, label, number, code=False,
                                                honour_allow=False)]
        return out


HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")


def added_lines(diff: str) -> dict[str, list[tuple[int, str]]]:
    """Map each changed file to the (line number, text) pairs it adds."""
    files: dict[str, list[tuple[int, str]]] = {}
    path = None
    number = 0
    for line in diff.splitlines():
        if line.startswith("+++ "):
            target = line[4:]
            path = None if target == "/dev/null" else target.removeprefix("b/")
            if path is not None:
                files.setdefault(path, [])
            continue
        if line.startswith("--- ") or line.startswith("diff --git"):
            continue
        match = HUNK.match(line)
        if match:
            number = int(match.group(1))
            continue
        if path is None:
            continue
        if line.startswith("+"):
            files[path].append((number, line[1:]))
            number += 1
        elif line.startswith(" "):
            number += 1
    return files


def git(repo: str, *args: str) -> str:
    return subprocess.run(["git", "-C", repo, *args], check=True,
                          capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stdout


def event_texts(event: dict) -> tuple[str, str] | None:
    """The text an issue, pull request or comment event adds, and a label."""
    if "comment" in event:
        number = event.get("issue", {}).get("number", "?")
        return event["comment"].get("body") or "", f"comment on #{number}"
    item = event.get("pull_request") or event.get("issue")
    if not item:
        return None
    text = f"{item.get('title') or ''}\n{item.get('body') or ''}"
    return text, f"#{item.get('number', '?')}"


def message(f: Finding) -> str:
    if f.kind == "blocked":
        return (f"Abusive or discriminatory wording ({f.category}). Please "
                "rephrase. If this is a false positive, add "
                f"'{ALLOW_MARKER} <reason>' on the same line or say so in "
                "the pull request.")
    return (f"Code names a protected characteristic ({f.category}). Keilbot "
            "never uses or infers origin, gender, religion or belief, "
            "disability, age or sexual identity (AGENTS.md 3.1 rule 12). If "
            "this use is legitimate (for example deleting the field), add "
            f"'{ALLOW_MARKER} <reason>' on the same line.")


def report(findings: list[Finding], *, files: bool) -> None:
    in_actions = os.environ.get("GITHUB_ACTIONS") == "true"
    for f in findings:
        if in_actions and files:
            print(f"::error file={f.where},line={f.line},"
                  f"title=Content check::{message(f)}")
        elif in_actions:
            print(f"::error title=Content check::{f.where}, line {f.line}: "
                  f"{message(f)}")
        else:
            print(f"{f.where}:{f.line}: {message(f)}")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as out:
            out.write("## Content check\n\n")
            if not findings:
                out.write("No abusive wording and no protected "
                          "characteristics in code found.\n")
            for f in findings:
                out.write(f"- `{f.where}` line {f.line}: {f.kind}, "
                          f"{f.category}\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="mode", required=True)
    d = sub.add_parser("diff")
    d.add_argument("--repo", default=".")
    d.add_argument("--base", required=True)
    d.add_argument("--head", required=True)
    f = sub.add_parser("files")
    f.add_argument("--repo", default=".")
    e = sub.add_parser("event")
    e.add_argument("--event", default=os.environ.get("GITHUB_EVENT_PATH"))
    args = parser.parse_args(argv)

    checker = Checker.default()
    findings: list[Finding] = []
    if args.mode == "diff":
        diff = git(args.repo, "diff", "--no-color", "--no-ext-diff",
                   "--unified=0", f"{args.base}...{args.head}")
        changed = added_lines(diff)
        touches_self = [p for p in changed
                        if p.startswith(SELF_DIR)
                        or p == ".github/workflows/content-check.yml"]
        if touches_self and os.environ.get("GITHUB_ACTIONS") == "true":
            print("::warning title=Content check::This change edits the "
                  "content check itself; review those files by hand.")
        for path, lines in changed.items():
            findings += checker.check_file_lines(path, lines)
    elif args.mode == "files":
        for path in git(args.repo, "ls-files", "-z").split("\0"):
            full = Path(args.repo) / path
            if not path or not full.is_file():
                continue
            try:
                text = full.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            findings += checker.check_file_lines(
                path, enumerate(text.splitlines(), 1))
    else:
        event = json.loads(Path(args.event).read_text(encoding="utf-8"))
        texts = event_texts(event)
        if texts:
            findings = checker.check_text(*texts)
    report(findings, files=args.mode != "event")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
