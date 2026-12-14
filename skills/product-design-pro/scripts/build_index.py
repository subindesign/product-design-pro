#!/usr/bin/env python3
"""Rebuild references/index.md from the method cards.

Each method card owns its own routing metadata — `Phase:`, a `Use this when …`
paragraph and a `Returns: …` line — and the index is a projection of them, so
the router cannot drift from the cards. Run after adding or editing a card:

    python3 -B scripts/build_index.py            # rewrite index.md
    python3 -B scripts/build_index.py --check    # exit 1 if stale
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"
INDEX = REFERENCES / "index.md"
PHASES = ["Empathise", "Define", "Ideate", "Prototype", "Test", "Implement"]

INTRO = """# Method finder

Read by decision, not by sequence. Each row is a method card: the middle column
is the trigger, the last column is what you hand back. Open the card and follow it;
the card's Procedure, Rules and Failure modes are the contract. For full-text
trigger search across colloquial queries, run `python3 scripts/find.py "<query>"`.

Phase labels come from the source articles and are a filing convenience, not a
required order — read across them whenever the brief does."""

RETURN_SEPS = (
    " — ",
    " in which ",
    " where ",
    " carrying ",
    " drawn from ",
    " reconstructed as ",
    " of the form ",
    " that runs ",
    ", each ",
    ", with ",
    ", plus ",
    " (",
)


def compact_use(text: str) -> str:
    """Keep the diagnostic trigger clause before quoted examples."""
    return text.split(': "', 1)[0].strip().rstrip(".,;:")


def compact_returns(text: str) -> str:
    """Keep the core artefact description concise for the router table."""
    first = re.split(r"(?<=[.?!])\s+", text.strip())[0].rstrip(".")
    hits = [first.find(sep) for sep in RETURN_SEPS if first.find(sep) >= 12]
    if hits:
        first = first[: min(hits)].strip().rstrip(",;:")
    if len(first) <= 85:
        return first
    for sep in ("; ", ", ", " with ", " plus "):
        idx = first.find(sep)
        if 18 <= idx <= 85:
            return first[:idx].strip().rstrip(",;:")
    return first[:82].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def read_card(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    title = re.match(r"# (.+)", text).group(1).strip()
    phase = re.search(r"^Phase: (.+)$", text, re.MULTILINE)
    use = re.search(r"^Use this when (.+?)(?=\n\n)", text, re.MULTILINE | re.DOTALL)
    returns = re.search(r"^Returns: (.+?)(?=\n\n)", text, re.MULTILINE | re.DOTALL)
    if phase is None or use is None or returns is None:
        raise SystemExit(f"error: {path.name} is missing Phase:, Use this when or Returns:")
    phase_name = phase.group(1).strip()
    if phase_name not in PHASES:
        raise SystemExit(f"error: {path.name} has unknown phase {phase_name!r}")
    return {
        "slug": path.stem,
        "title": title,
        "phase": phase_name,
        "use": compact_use(" ".join(use.group(1).split())),
        "returns": compact_returns(" ".join(returns.group(1).split())),
    }


def render(cards: list[dict]) -> str:
    parts = [INTRO]
    for phase in PHASES:
        group = [c for c in cards if c["phase"] == phase]
        if not group:
            continue
        parts.append(f"\n## {phase}\n")
        parts.append("| Method | Use this when | Returns |")
        parts.append("| --- | --- | --- |")
        for card in sorted(group, key=lambda c: c["title"].lower()):
            parts.append(
                f"| [{card['title']}]({card['slug']}.md) | {card['use']} | {card['returns']} |"
            )
    return "\n".join(parts) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if index.md is stale")
    args = parser.parse_args(argv)

    cards = [read_card(p) for p in sorted(REFERENCES.glob("*.md")) if p.name != "index.md" and "Phase:" in p.read_text(encoding="utf-8")]
    output = render(cards)
    if args.check:
        current = INDEX.read_text(encoding="utf-8") if INDEX.exists() else ""
        if current != output:
            print("index.md is stale: run python3 -B scripts/build_index.py", file=sys.stderr)
            return 1
        print(f"index.md in sync with {len(cards)} cards")
        return 0
    INDEX.write_text(output, encoding="utf-8")
    print(f"wrote references/index.md from {len(cards)} cards")
    return 0


if __name__ == "__main__":
    sys.exit(main())
