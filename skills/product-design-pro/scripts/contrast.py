#!/usr/bin/env python3
"""Check WCAG 2.2 contrast ratios for hex colour pairs or a design-tokens JSON file.

Standard library only. Supports both text contrast (4.5:1 AA / 7.0:1 AAA) and
non-text UI control/border/focus contrast (3.0:1 AA, WCAG 1.4.11).

    python3 scripts/contrast.py "#17202B" "#FFFFFF"
    python3 scripts/contrast.py "#D5D9E0" "#FFFFFF" --target 3.0
    python3 scripts/contrast.py --tokens tokens.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def parse_hex(value: str) -> tuple[int, int, int]:
    match = HEX_RE.match(value.strip())
    if not match:
        raise ValueError(f"invalid hex colour: {value!r}")
    raw = match.group(1)
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def format_hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    channels = []
    for c in rgb:
        s = c / 255.0
        channels.append(s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(fg: str, bg: str) -> float:
    l1 = relative_luminance(parse_hex(fg))
    l2 = relative_luminance(parse_hex(bg))
    lighter, darker = (l1, l2) if l1 >= l2 else (l2, l1)
    return (lighter + 0.05) / (darker + 0.05)


def suggest_passing(fg: str, bg: str, target: float) -> str | None:
    """Find the nearest shaded/tinted foreground hex that reaches the target ratio."""
    if contrast_ratio(fg, bg) >= target:
        return None
    fg_rgb = parse_hex(fg)
    bg_lum = relative_luminance(parse_hex(bg))
    # Try moving toward black and toward white; pick the closer passing hex
    candidates: list[tuple[float, str]] = []
    for goal in ((0, 0, 0), (255, 255, 255)):
        lo, hi = 0.0, 1.0
        best = None
        for _ in range(20):
            mid = (lo + hi) / 2.0
            mixed = tuple(round(fg_rgb[i] + (goal[i] - fg_rgb[i]) * mid) for i in range(3))
            hex_c = format_hex(mixed)
            if contrast_ratio(hex_c, bg) >= target:
                best = (mid, hex_c)
                hi = mid
            else:
                lo = mid
        if best is not None:
            candidates.append(best)
    if not candidates:
        return None
    # Prefer smaller shift; break ties away from background luminance
    candidates.sort(key=lambda item: (item[0], abs(relative_luminance(parse_hex(item[1])) - bg_lum)))
    return candidates[0][1]


def flatten_hex_tokens(data: object, prefix: str = "") -> dict[str, str]:
    found: dict[str, str] = {}
    if isinstance(data, dict):
        for k, v in data.items():
            key = f"{prefix}.{k}" if prefix else str(k)
            if isinstance(v, str) and HEX_RE.match(v.strip()):
                found[key] = format_hex(parse_hex(v))
            elif isinstance(v, dict):
                found.update(flatten_hex_tokens(v, key))
    return found


def report_pair(fg: str, bg: str, target: float) -> int:
    ratio = contrast_ratio(fg, bg)
    aa_text = "PASS" if ratio >= 4.5 else "FAIL"
    aaa_text = "PASS" if ratio >= 7.0 else "FAIL"
    aa_large = "PASS" if ratio >= 3.0 else "FAIL"
    aa_nontext = "PASS" if ratio >= 3.0 else "FAIL"
    print(
        f"{format_hex(parse_hex(fg))} on {format_hex(parse_hex(bg))}: "
        f"{ratio:.2f}:1 | AA-text(4.5)={aa_text} AAA-text(7.0)={aaa_text} "
        f"AA-large(3.0)={aa_large} AA-nontext(3.0)={aa_nontext}"
    )
    if ratio < target:
        suggestion = suggest_passing(fg, bg, target)
        if suggestion:
            new_ratio = contrast_ratio(suggestion, bg)
            print(f"  suggestion for >={target:.1f}:1 -> {suggestion} ({new_ratio:.2f}:1)")
        return 1
    return 0


def audit_tokens(path: Path, strict: bool) -> int:
    data = json.loads(path.read_text(encoding="utf-8"))
    tokens = flatten_hex_tokens(data)
    if not tokens:
        sys.exit(f"error: no hex colour tokens found in {path}")
    surfaces = {k: v for k, v in tokens.items() if "surface" in k.lower() or "bg" in k.lower() or "background" in k.lower()}
    if not surfaces:
        surfaces = {"default.surface": "#FFFFFF"}
    foregrounds = {k: v for k, v in tokens.items() if k not in surfaces}
    failures = 0
    for sk, sv in surfaces.items():
        for fk, fv in foregrounds.items():
            lower = fk.lower()
            if "disabled" in lower:
                role, threshold = "disabled (informational)", 0.0
            elif any(tag in lower for tag in ("border", "focus", "divider", "ring", "outline")):
                role, threshold = "non-text (3.0:1)", 3.0
            else:
                role, threshold = "text/action (4.5:1)", 4.5
            ratio = contrast_ratio(fv, sv)
            status = "INFO" if threshold == 0.0 else ("PASS" if ratio >= threshold else "FAIL")
            if status == "FAIL":
                failures += 1
            extra = ""
            if status == "FAIL":
                sug = suggest_passing(fv, sv, threshold)
                if sug:
                    extra = f" -> try {sug} ({contrast_ratio(sug, sv):.2f}:1)"
            print(f"{status:4s} {ratio:5.2f}:1 | {fk} ({fv}) on {sk} ({sv}) [{role}]{extra}")
    return 1 if (strict and failures) else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("colours", nargs="*", help="foreground and background hex colours")
    parser.add_argument("--tokens", type=Path, help="audit hex colour pairs from a tokens JSON file")
    parser.add_argument("--target", type=float, default=4.5, help="minimum target ratio for pair check (default 4.5)")
    parser.add_argument("--strict", action="store_true", help="exit non-zero if any audited token pair fails")
    args = parser.parse_args(argv)

    if args.tokens:
        return audit_tokens(args.tokens, args.strict)
    if len(args.colours) != 2:
        parser.error("supply two hex colours (fg bg) or --tokens <file>")
    try:
        return report_pair(args.colours[0], args.colours[1], args.target)
    except ValueError as exc:
        parser.exit(2, f"error: {exc}\n")


if __name__ == "__main__":
    sys.exit(main())
