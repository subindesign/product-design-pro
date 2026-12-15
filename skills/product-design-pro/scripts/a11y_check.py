#!/usr/bin/env python3
"""Static HTML/JSX accessibility and DOM-hygiene checker for Product Design Pro.

Standard library only (Python 3.9+). Enforces static checks from
references/interface.md and WCAG 2.2:

  - button-type (error): native <button> missing explicit type attribute
  - invalid-nesting (error): block elements nested inside <label> or <button>
  - nested-interactive (error): interactive controls nested inside <button> or <a>
  - img-alt (error): native <img> missing alt attribute (alt="" allowed)
  - empty-interactive-name (error): <button> or <a> with no accessible name or empty aria-label
  - unlabelled-control (error): <input>, <select>, or <textarea> without label/aria-label
  - live-region-conflict (error): role="status" or aria-live="polite" inside aria-live="assertive"
  - heading-order (warning): skipped heading level (e.g. h1 -> h3)
  - multiple-h1 (warning): more than one <h1> in a document
  - positive-tabindex (warning): tabindex > 0 disrupts natural keyboard order
  - clickable-non-interactive (warning): click handler on div/span/etc. without role + tabindex

Usage:
    python3 scripts/a11y_check.py path/to/screen.html --strict
    python3 scripts/a11y_check.py src/Form.tsx --json
    cat snippet.html | python3 scripts/a11y_check.py -
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

VOID_ELEMENTS = frozenset(
    {
        "area",
        "base",
        "br",
        "col",
        "embed",
        "hr",
        "img",
        "input",
        "link",
        "meta",
        "param",
        "source",
        "track",
        "wbr",
    }
)

BLOCK_ELEMENTS = frozenset(
    {
        "address",
        "article",
        "aside",
        "blockquote",
        "details",
        "dialog",
        "div",
        "dl",
        "fieldset",
        "figcaption",
        "figure",
        "footer",
        "form",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "header",
        "hr",
        "li",
        "main",
        "nav",
        "ol",
        "p",
        "pre",
        "section",
        "table",
        "ul",
    }
)

INTERACTIVE_ELEMENTS = frozenset({"a", "button", "input", "select", "textarea"})

NON_INTERACTIVE_CLICK_TAGS = frozenset(
    {"article", "div", "figure", "img", "li", "p", "section", "span", "td", "tr"}
)

UNLABELLED_EXEMPT_INPUT_TYPES = frozenset(
    {"button", "hidden", "image", "reset", "submit"}
)

HEADING_TAGS = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}

RAW_TAG_RE = re.compile(r"^<\s*([A-Za-z][A-Za-z0-9_.:-]*)")
JSX_COMMENT_RE = re.compile(r"\{\s*/\*.*?\*/\s*\}", re.DOTALL)
JSX_ATTR_START_RE = re.compile(r"([A-Za-z_:][A-Za-z0-9_.:-]*)\s*=\s*\{")
JSX_HINT_RE = re.compile(r"\b(?:className|htmlFor|onClick|onChange|onSubmit|tabIndex)\s*=")
SCRIPT_STYLE_RE = re.compile(r"<(script|style)\b[^>]*>.*?</\1\s*>", re.IGNORECASE | re.DOTALL)


def _replace_jsx_attr_expressions(source: str) -> str:
    """Normalise JSX attribute={expr} syntax into HTMLParser-safe quoted attributes
    while preserving line numbers."""
    # Protect <script> and <style> blocks if present.
    placeholders: list[str] = []

    def _stash(match: re.Match) -> str:
        idx = len(placeholders)
        placeholders.append(match.group(0))
        return f"__RAW_BLOCK_{idx}__"

    source = SCRIPT_STYLE_RE.sub(_stash, source)
    # Strip JSX comments first, keeping newlines so line numbers stay accurate.
    source = JSX_COMMENT_RE.sub(lambda m: "\n" * m.group(0).count("\n"), source)

    out: list[str] = []
    i = 0
    n = len(source)
    in_tag = False
    quote: str | None = None

    while i < n:
        ch = source[i]
        if not in_tag:
            if ch == "<" and i + 1 < n and (source[i + 1].isalpha() or source[i + 1] in "/!"):
                in_tag = True
            out.append(ch)
            i += 1
            continue

        # Inside a tag
        if quote is not None:
            out.append(ch)
            if ch == "\\" and i + 1 < n:
                out.append(source[i + 1])
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue

        if ch in ('"', "'"):
            quote = ch
            out.append(ch)
            i += 1
            continue

        if ch == ">":
            in_tag = False
            out.append(ch)
            i += 1
            continue

        m = JSX_ATTR_START_RE.match(source, i)
        if m:
            attr_name = m.group(1)
            brace_start = m.end() - 1
            depth = 1
            j = brace_start + 1
            inner_quote: str | None = None
            while j < n and depth > 0:
                c = source[j]
                if inner_quote is not None:
                    if c == "\\" and j + 1 < n:
                        j += 2
                        continue
                    if c == inner_quote:
                        inner_quote = None
                else:
                    if c in ('"', "'", "`"):
                        inner_quote = c
                    elif c == "{":
                        depth += 1
                    elif c == "}":
                        depth -= 1
                j += 1
            expr = source[brace_start + 1 : j - 1].strip()
            newlines = "\n" * source[i:j].count("\n")
            if expr in ('""', "''", "``"):
                val = ""
            elif len(expr) >= 2 and expr[0] == expr[-1] and expr[0] in ('"', "'"):
                val = expr[1:-1]
            elif re.fullmatch(r"-?\d+", expr):
                val = expr
            else:
                val = "__jsx__"
            escaped = val.replace('"', "&quot;")
            out.append(f'{attr_name}="{escaped}"{newlines}')
            i = j
            continue

        out.append(ch)
        i += 1

    result = "".join(out)
    for idx, block in enumerate(placeholders):
        result = result.replace(f"__RAW_BLOCK_{idx}__", block, 1)
    return result


class _A11yParser(HTMLParser):
    def __init__(self, source_name: str, is_jsx: bool = False) -> None:
        super().__init__(convert_charrefs=True)
        self.source_name = source_name
        self.is_jsx = is_jsx
        self.stack: list[dict] = []
        self.findings: list[dict] = []
        self.label_fors: set[str] = set()
        self.controls: list[dict] = []
        self.last_heading_level = 0
        self.h1_count = 0
        self._in_raw_block = 0

    def add_finding(self, rule: str, severity: str, line: int, message: str) -> None:
        self.findings.append(
            {
                "file": self.source_name,
                "line": line,
                "severity": severity,
                "rule": rule,
                "message": message,
            }
        )

    def _raw_tag_name(self, tag: str) -> str:
        raw = self.get_starttag_text() or ""
        m = RAW_TAG_RE.match(raw)
        return m.group(1) if m else tag

    def _is_custom_jsx(self, raw_tag: str) -> bool:
        return bool(raw_tag) and (raw_tag[0].isupper() or "." in raw_tag)

    def _attrs_dict(self, attrs: list[tuple[str, str | None]]) -> dict[str, str | None]:
        result: dict[str, str | None] = {}
        for k, v in attrs:
            result[k.lower()] = v
        return result

    def _has_ancestor(self, pred) -> bool:
        return any(pred(frame) for frame in self.stack)

    def _mark_ancestors_named(self, flag: str) -> None:
        for frame in self.stack:
            frame[flag] = True

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._enter_element(tag, attrs, self_closing=tag in VOID_ELEMENTS)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._enter_element(tag, attrs, self_closing=True)

    def _enter_element(
        self, tag: str, attrs: list[tuple[str, str | None]], self_closing: bool
    ) -> None:
        if tag in ("script", "style"):
            if not self_closing:
                self._in_raw_block += 1
            return
        if self._in_raw_block > 0:
            return

        line = self.getpos()[0]
        raw_tag = self._raw_tag_name(tag)
        custom = self._is_custom_jsx(raw_tag)
        attr_map = self._attrs_dict(attrs)

        # Record <label for="..."> / <label htmlFor="...">
        if tag == "label" and not custom:
            for_val = attr_map.get("for") or attr_map.get("htmlfor")
            if for_val and for_val.strip():
                self.label_fors.add(for_val.strip())

        # Check invalid block nesting inside <label> or <button>
        if not custom and tag in BLOCK_ELEMENTS:
            if self._has_ancestor(lambda f: not f["custom"] and f["tag"] == "label"):
                self.add_finding(
                    "invalid-nesting",
                    "error",
                    line,
                    f"block element <{tag}> must not be nested inside <label>",
                )
            if self._has_ancestor(lambda f: not f["custom"] and f["tag"] == "button"):
                self.add_finding(
                    "invalid-nesting",
                    "error",
                    line,
                    f"block element <{tag}> must not be nested inside <button>",
                )

        # Check nested interactive elements inside <button> or <a>
        if not custom and tag in INTERACTIVE_ELEMENTS:
            is_interactive = True
            if tag == "a" and "href" not in attr_map and "onclick" not in attr_map:
                is_interactive = False
            if tag == "input" and (attr_map.get("type") or "").strip().lower() == "hidden":
                is_interactive = False
            if is_interactive:
                for anc_tag in ("button", "a"):
                    if self._has_ancestor(lambda f, t=anc_tag: not f["custom"] and f["tag"] == t):
                        self.add_finding(
                            "nested-interactive",
                            "error",
                            line,
                            f"interactive <{tag}> must not be nested inside <{anc_tag}>",
                        )

        # Check native <button> missing explicit type
        if not custom and tag == "button":
            btn_type = (attr_map.get("type") or "").strip().lower()
            if not btn_type:
                self.add_finding(
                    "button-type",
                    "error",
                    line,
                    '<button> is missing an explicit type attribute ("button", "submit", or "reset")',
                )

        # Check native <img> missing alt
        if not custom and tag == "img":
            if "alt" not in attr_map or attr_map["alt"] is None:
                self.add_finding(
                    "img-alt",
                    "error",
                    line,
                    '<img> is missing an alt attribute (use alt="" for decorative images)',
                )
            elif attr_map["alt"].strip():
                self._mark_ancestors_named("has_child_name")

        # Check SVG with aria-label providing accessible name to enclosing interactive
        if not custom and tag == "svg":
            svg_label = (attr_map.get("aria-label") or "").strip()
            if svg_label:
                self._mark_ancestors_named("has_child_name")

        # Check heading order and multiple <h1>
        if not custom and tag in HEADING_TAGS:
            level = HEADING_TAGS[tag]
            if level == 1:
                self.h1_count += 1
                if self.h1_count > 1:
                    self.add_finding(
                        "multiple-h1",
                        "warning",
                        line,
                        "document contains multiple <h1> headings; keep one primary page <h1>",
                    )
            if self.last_heading_level > 0 and level > self.last_heading_level + 1:
                self.add_finding(
                    "heading-order",
                    "warning",
                    line,
                    f"heading level skipped from <h{self.last_heading_level}> to <h{level}>",
                )
            self.last_heading_level = level

        # Check live-region conflicts: role="status" or aria-live="polite" inside assertive
        role = (attr_map.get("role") or "").strip().lower()
        aria_live = (attr_map.get("aria-live") or "").strip().lower()
        in_assertive = self._has_ancestor(lambda f: f["is_assertive"])
        if role == "status" and (aria_live == "assertive" or in_assertive):
            self.add_finding(
                "live-region-conflict",
                "error",
                line,
                'role="status" conflicts with aria-live="assertive" (on itself or an ancestor)',
            )
        elif aria_live == "polite" and in_assertive:
            self.add_finding(
                "live-region-conflict",
                "error",
                line,
                'aria-live="polite" is nested inside an aria-live="assertive" / role="alert" region',
            )

        # Check positive tabindex
        tabindex_raw = attr_map.get("tabindex")
        if tabindex_raw is not None:
            try:
                if int(tabindex_raw.strip()) > 0:
                    self.add_finding(
                        "positive-tabindex",
                        "warning",
                        line,
                        f'tabindex="{tabindex_raw.strip()}" disrupts natural keyboard focus order; use 0 or -1',
                    )
            except ValueError:
                pass

        # Check click handler on non-interactive elements without role + tabindex
        if not custom and tag in NON_INTERACTIVE_CLICK_TAGS and "onclick" in attr_map:
            has_role = bool((attr_map.get("role") or "").strip())
            has_tabindex = tabindex_raw is not None and tabindex_raw.strip() != ""
            if not (has_role and has_tabindex):
                self.add_finding(
                    "clickable-non-interactive",
                    "warning",
                    line,
                    f"clickable <{tag}> needs a native <button>/<a> or both role and tabindex for keyboard access",
                )

        # Record form controls for post-pass label verification
        if not custom and tag in ("input", "select", "textarea"):
            input_type = (attr_map.get("type") or "text").strip().lower()
            if tag != "input" or input_type not in UNLABELLED_EXEMPT_INPUT_TYPES:
                wrapped_by_label = self._has_ancestor(
                    lambda f: not f["custom"] and f["tag"] == "label"
                )
                self.controls.append(
                    {
                        "tag": tag,
                        "line": line,
                        "id": (attr_map.get("id") or "").strip(),
                        "aria_label": (attr_map.get("aria-label") or "").strip(),
                        "aria_labelledby": (attr_map.get("aria-labelledby") or "").strip(),
                        "title": (attr_map.get("title") or "").strip(),
                        "wrapped_by_label": wrapped_by_label,
                    }
                )

        # Empty aria-label on native interactive elements is always an error
        if not custom and tag in ("button", "a") and "aria-label" in attr_map:
            if (attr_map.get("aria-label") or "").strip() == "":
                self.add_finding(
                    "empty-interactive-name",
                    "error",
                    line,
                    f'<{tag}> has an empty aria-label=""',
                )

        frame = {
            "tag": tag,
            "raw_tag": raw_tag,
            "custom": custom,
            "line": line,
            "attrs": attr_map,
            "has_text": False,
            "has_child_name": False,
            "is_assertive": aria_live == "assertive" or role == "alert",
        }

        if self_closing:
            self._check_closing_frame(frame)
        else:
            self.stack.append(frame)

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style"):
            if self._in_raw_block > 0:
                self._in_raw_block -= 1
            return
        if self._in_raw_block > 0:
            return

        # Pop matching frame if present
        for idx in range(len(self.stack) - 1, -1, -1):
            if self.stack[idx]["tag"] == tag:
                frame = self.stack.pop(idx)
                self._check_closing_frame(frame)
                return

    def handle_data(self, data: str) -> None:
        if self._in_raw_block > 0:
            return
        if data.strip():
            # If text is inside <svg><title>...</title></svg>, name ancestor interactives too
            if self.stack and self.stack[-1]["tag"] == "title" and self._has_ancestor(
                lambda f: not f["custom"] and f["tag"] == "svg"
            ):
                self._mark_ancestors_named("has_child_name")
            for frame in self.stack:
                frame["has_text"] = True

    def _check_closing_frame(self, frame: dict) -> None:
        if frame["custom"]:
            return
        tag = frame["tag"]
        attrs = frame["attrs"]
        if tag == "button" or (tag == "a" and ("href" in attrs or "onclick" in attrs)):
            # Skip if already flagged for explicit empty aria-label=""
            if "aria-label" in attrs and (attrs.get("aria-label") or "").strip() == "":
                return
            has_attr_name = any(
                (attrs.get(k) or "").strip()
                for k in ("aria-label", "aria-labelledby", "title")
            )
            if not (has_attr_name or frame["has_text"] or frame["has_child_name"]):
                self.add_finding(
                    "empty-interactive-name",
                    "error",
                    frame["line"],
                    f"<{tag}> has no accessible name (add visible text, aria-label, or alt text on child <img>)",
                )

    def finalize(self) -> list[dict]:
        # Flush any unclosed frames
        while self.stack:
            self._check_closing_frame(self.stack.pop())

        # Post-pass: verify all form controls have labels
        for ctrl in self.controls:
            if ctrl["wrapped_by_label"]:
                continue
            if ctrl["aria_label"] or ctrl["aria_labelledby"] or ctrl["title"]:
                continue
            if ctrl["id"] and (ctrl["id"] in self.label_fors or ctrl["id"] == "__jsx__"):
                continue
            self.add_finding(
                "unlabelled-control",
                "error",
                ctrl["line"],
                f"<{ctrl['tag']}> has no associated <label>, aria-label, or aria-labelledby",
            )

        self.findings.sort(key=lambda f: (f["line"], 0 if f["severity"] == "error" else 1, f["rule"]))
        return self.findings


def check_markup(source: str, source_name: str = "<stdin>", is_jsx: bool = False) -> list[dict]:
    """Run static accessibility and DOM-hygiene checks on an HTML or JSX string."""
    stripped = SCRIPT_STYLE_RE.sub("", source)
    effective_jsx = is_jsx or bool(JSX_HINT_RE.search(stripped))
    prepared = _replace_jsx_attr_expressions(source) if effective_jsx else source
    parser = _A11yParser(source_name=source_name, is_jsx=effective_jsx)
    parser.feed(prepared)
    parser.close()
    return parser.finalize()


def check_file(path: Path, force_jsx: bool = False) -> list[dict]:
    is_jsx = force_jsx or path.suffix.lower() in {".jsx", ".tsx"}
    return check_markup(path.read_text(encoding="utf-8"), source_name=str(path), is_jsx=is_jsx)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "paths",
        nargs="+",
        help="HTML/JSX file path(s) to check, or '-' to read from stdin",
    )
    parser.add_argument("--jsx", action="store_true", help="treat input as JSX/TSX")
    parser.add_argument("--json", action="store_true", help="emit findings as JSON")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit non-zero if any error-level findings are reported",
    )
    args = parser.parse_args(argv)

    all_findings: list[dict] = []
    for raw_path in args.paths:
        if raw_path == "-":
            all_findings.extend(check_markup(sys.stdin.read(), "<stdin>", is_jsx=args.jsx))
        else:
            p = Path(raw_path)
            if not p.is_file():
                parser.exit(2, f"error: file not found: {raw_path}\n")
            all_findings.extend(check_file(p, force_jsx=args.jsx))

    errors = sum(1 for f in all_findings if f["severity"] == "error")
    warnings = sum(1 for f in all_findings if f["severity"] == "warning")

    if args.json:
        print(
            json.dumps(
                {
                    "errors": errors,
                    "warnings": warnings,
                    "findings": all_findings,
                },
                indent=2,
            )
        )
    else:
        for f in all_findings:
            tag = "ERROR" if f["severity"] == "error" else "WARN "
            print(f"{tag} {f['file']}:{f['line']} [{f['rule']}] {f['message']}")
        status = "PASS" if errors == 0 else "FAIL"
        print(f"{status}: {errors} error(s), {warnings} warning(s)")

    return 1 if (args.strict and errors > 0) else 0


if __name__ == "__main__":
    sys.exit(main())
