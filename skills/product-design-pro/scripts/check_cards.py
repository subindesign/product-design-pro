#!/usr/bin/env python3
"""Validate the method cards against the agent-facing schema.

A card is an instruction to an agent, not an article summary. This check keeps
that shape from drifting back into human-facing prose:

    python3 -B scripts/check_cards.py [slug ...]

Checks per card: required sections in order, a numbered Procedure with completion
criteria, a labelled example, a source article, no prompt bodies and no
human session logistics (duration, difficulty, team assignments).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"
SECTIONS = ["## Procedure", "## Output", "## Rules", "## Failure modes", "## Switch or chain", "## Source"]
MIN_WORDS = 320
MIN_STEPS = 5
MAX_STEPS = 9
BANNED = [
    "Prompt Template",
    "Specific Info:",
    "Difficulty",
    "min session",
    "⭐",
    "Bring:",
    "Ask your team",
]


def method_cards() -> list[Path]:
    return [p for p in sorted(REFERENCES.glob("*.md")) if p.name != "index.md" and re.search(r"^Phase: ", p.read_text(encoding="utf-8"), re.MULTILINE)]


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    problems: list[str] = []
    if not text.startswith("# "):
        problems.append("does not start with an H1 title")
    if not re.search(r"^Phase: (Empathise|Define|Ideate|Prototype|Test|Implement)$", text, re.MULTILINE):
        problems.append("missing or invalid Phase: line")
    if not re.search(r"^Use this when \S", text, re.MULTILINE):
        problems.append("missing 'Use this when …' trigger paragraph")
    if not re.search(r"^Returns: \S", text, re.MULTILINE):
        problems.append("missing 'Returns: …' line")

    positions = []
    for section in SECTIONS:
        index = text.find(section)
        if index < 0:
            problems.append(f"missing section {section}")
        positions.append(index)
    if all(p >= 0 for p in positions) and positions != sorted(positions):
        problems.append("sections are out of order")

    procedure = re.search(r"## Procedure\n(.*?)\n## ", text, re.DOTALL)
    if not procedure:
        problems.append("cannot read Procedure body")
    else:
        steps = re.findall(r"^\d+\. (.+?)(?=^\d+\. |\Z)", procedure.group(1).strip() + "\n\n", re.DOTALL | re.MULTILINE)
        if not (MIN_STEPS <= len(steps) <= MAX_STEPS):
            problems.append(f"{len(steps)} procedure steps, expected {MIN_STEPS}–{MAX_STEPS}")
        for number, step in enumerate(steps, 1):
            if "done when" not in step:
                problems.append(f"step {number} has no 'done when' completion criterion")

    output = text.partition("## Output\n")[2].partition("## Rules\n")[0]
    label = "### Worked example · editorial simulation"
    if output.splitlines().count(label) != 1:
        problems.append("expected one labelled worked example")
    else:
        example = output.split(label, 1)[1].strip()
        if not example or example.startswith(("Acceptable ", "Acceptable:")):
            problems.append("missing worked example content")
        if re.search(r"…|YYYY-MM-DD|<placeholder>", example):
            problems.append("unfinished placeholder in worked output")

    words = len(re.findall(r"[A-Za-z][A-Za-z'-]+", text))
    if words < MIN_WORDS:
        problems.append(f"{words} words, expected at least {MIN_WORDS}")

    source_section = re.search(r"## Source\n(.+)\Z", text, re.DOTALL)
    sources = (
        re.findall(r"\]\((https://[^)]+)\)", source_section.group(1))
        if source_section
        else []
    )
    if len(sources) < 1:
        problems.append("no https:// source link in ## Source")

    for phrase in BANNED:
        if phrase in text:
            problems.append(f"contains human-facing material: {phrase!r}")
    return problems


def main(argv: list[str]) -> int:
    paths = [REFERENCES / f"{slug}.md" for slug in argv] or method_cards()
    failed = 0
    for path in paths:
        if not path.exists():
            print(f"{path.name}: missing file", file=sys.stderr)
            failed += 1
            continue
        problems = check(path)
        if problems:
            failed += 1
            print(f"{path.name}:", file=sys.stderr)
            for problem in problems:
                print(f"  - {problem}", file=sys.stderr)
    total = len(paths)
    print(f"checked {total} cards, {total - failed} clean, {failed} with problems", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
