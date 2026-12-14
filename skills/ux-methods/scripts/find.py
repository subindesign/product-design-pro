"""Rank local method cards without sending the brief to a service."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"

ALIASES = {
    "a-b-testing": "experiment split ab a/b variant randomisation hypothesis test",
    "accessibility-guidelines": "wcag inclusive contrast focus order a11y requirements",
    "accessibility-qa": "keyboard focus accessibility audit screen reader wcag a11y nvda voiceover",
    "adoption-metrics": "activation repeat usage retention adoption launch active users",
    "affinity-mapping": "interview notes affinity research synthesis cluster sticky notes",
    "agent-autonomy-and-approval": "agent autonomy human in the loop hitl approval undo rollback tool call multi step",
    "ai-generated-assets": "ai copy illustration placeholder hero image icons variants",
    "ai-trust-and-uncertainty": "ai trust confidence citation provenance hallucination streaming latency uncertainty",
    "behavioural-analytics": "churn retention drop off product analytics cohorts session replay",
    "card-sorting": "card sort taxonomy categories menu labels navigation grouping",
    "competitive-analysis": "competitor competition market positioning differentiation pricing strategy",
    "competitor-feature-analysis": "competitor features benchmark teardown parity comparison",
    "customer-journey-mapping": "journey map end to end experience touchpoints lifecycle",
    "design-sprint-ideation": "design sprint 5 day sprint storyboard rapid concept",
    "design-system": "design system component library reuse governance pattern library",
    "design-tokens": "tokens colours colors typography spacing theming dark mode light mode",
    "developer-handoff": "developer engineering handoff implementation specification redline",
    "edge-case-mapping": "interruption timeout offline duplicate retry submission partial failure",
    "funnel-analysis": "checkout onboarding signup dropoff drop off abandonment exits leak",
    "funnel-conversion-metrics": "conversion rate denominator metric dictionary baseline signup",
    "heuristic-evaluation": "review screen critique screenshot usability audit heuristics",
    "how-might-we": "hmw reframe problem ideation prompt opportunity",
    "impact-effort-matrix": "prioritise prioritize features backlog quick wins matrix effort",
    "information-architecture": "navigation hierarchy sitemap taxonomy findability menu",
    "jobs-to-be-done": "jtbd jobs to be done job story switching forces workaround hire fire",
    "kano-model": "kano must have delighter feature prioritisation prioritization",
    "kpis": "kpi kpis metrics indicator dashboard measurement",
    "okrs": "okr okrs objectives key results quarterly goals",
    "opportunity-mapping": "opportunity tree ost discovery what to build next",
    "pain-point-analysis": "complaints nps support tickets friction prioritise prioritize",
    "persona-development": "persona personas user segment target audience archetype",
    "platform-guidelines": "ios android mobile app native hig material design responsive",
    "post-launch-retrospective": "retro retrospective postmortem launch review lessons learned",
    "prototyping": "prototype prototyping clickable mockup fidelity interactive demo",
    "quantitative-survey": "survey questionnaire poll sample size likert quantitative",
    "service-blueprint": "service blueprint frontstage backstage operational swimlane",
    "stakeholder-meeting-facilitation": "stakeholder alignment executive decision meeting governance",
    "sus-score": "sus questionnaire scale usability score benchmark",
    "task-completion-rate": "task completion success rate completion rate",
    "tree-testing": "tree test tree testing findability directness first click navigation test",
    "ui-specifications": "state matrix interaction behaviour spec component states pending",
    "usability-testing": "usability test participant moderator tasks observe users",
    "user-interview": "interviews interviewing discussion interview guide qualitative",
    "ux-writing": "microcopy button label error message empty state copy wording cta",
    "value-proposition-canvas": "value prop positioning pains gains customer profile",
    "visual-style-guide": "visual design typography colour color palette brand style guide",
    "wireframing": "wireframe wireframes layout hierarchy responsive low fidelity",
    "5-whys": "root cause churn spike recurring bug why",
}

STOP = {
    "an", "a", "the", "our", "on", "in", "up", "at", "for", "from", "it", "and", "of",
    "by", "to", "my", "is", "how", "can", "we", "with", "me", "i", "do", "be", "this",
    "that", "are", "or", "as", "into", "what", "when", "where", "which",
}

GENERIC = {
    "test", "design", "user", "analys", "map", "guid", "review", "plan", "metric",
    "report", "feedback", "product", "system", "research", "model",
}

US_TO_UK = {
    "color": "colour",
    "colors": "colours",
    "colored": "coloured",
    "behavior": "behaviour",
    "behaviors": "behaviours",
    "behavioral": "behavioural",
    "center": "centre",
    "centers": "centres",
    "dialog": "dialogue",
    "catalog": "catalogue",
    "modeling": "modelling",
    "labeling": "labelling",
    "labeled": "labelled",
    "program": "programme",
    "analyze": "analyse",
    "analyzed": "analysed",
    "analyzing": "analysing",
}

STEM_OVERRIDES = {
    "prototyping": "prototyp",
    "prototype": "prototyp",
    "prototypes": "prototyp",
    "wireframing": "wirefram",
    "wireframe": "wirefram",
    "wireframes": "wirefram",
    "analysis": "analys",
    "analyse": "analys",
    "analytics": "analyt",
    "mapping": "map",
    "maps": "map",
    "sorting": "sort",
    "voting": "vote",
    "sketching": "sketch",
    "clustering": "cluster",
    "testing": "test",
    "tests": "test",
    "guidelines": "guid",
    "guideline": "guid",
    "guide": "guid",
    "guides": "guid",
    "personas": "persona",
    "okrs": "okr",
    "kpis": "kpi",
    "specs": "spec",
    "specifications": "spec",
    "specification": "spec",
    "retrospectives": "retrospect",
    "retrospective": "retrospect",
    "retro": "retrospect",
    "heuristics": "heurist",
    "heuristic": "heurist",
    "usability": "usabil",
    "accessibility": "accessib",
    "accessible": "accessib",
    "prioritisation": "prioritis",
    "prioritise": "prioritis",
    "prioritised": "prioritis",
    "prioritising": "prioritis",
    "synthesis": "synthes",
    "synthesise": "synthes",
    "synthesising": "synthes",
    "organisation": "organis",
    "organise": "organis",
    "ab": "ab",
    "jtbd": "jtbd",
    "sus": "sus",
    "ux": "ux",
    "ui": "ui",
    "ia": "ia",
    "qa": "qa",
    "hmw": "hmw",
}


def normalize_word(word: str) -> str:
    w = US_TO_UK.get(word, word)
    if w.endswith("ization") and len(w) > 8:
        w = w[:-7] + "isation"
    elif w.endswith("izing") and len(w) > 6:
        w = w[:-5] + "ising"
    elif w.endswith("ized") and len(w) > 5:
        w = w[:-4] + "ised"
    elif w.endswith("ize") and len(w) > 4:
        w = w[:-3] + "ise"
    if w in STEM_OVERRIDES:
        return STEM_OVERRIDES[w]
    if len(w) > 4 and w.endswith("ies"):
        w = w[:-3] + "y"
    elif len(w) > 5 and w.endswith("ing"):
        w = w[:-3]
        if len(w) > 2 and w[-1] == w[-2]:
            w = w[:-1]
    elif len(w) > 4 and w.endswith("ed") and not w.endswith("eed"):
        w = w[:-2]
    elif len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        w = w[:-1]
    return STEM_OVERRIDES.get(w, w)


def words(value: str) -> set[str]:
    text = re.sub(r"\ba/b\b", "ab", value.lower())
    raw = re.findall(r"[a-z0-9]+", text)
    # Also capture joined hyphenated words (e.g. drop-off -> dropoff)
    joined = [m.replace("-", "") for m in re.findall(r"[a-z0-9]+-[a-z0-9]+", text)]
    tokens = {normalize_word(tok) for tok in raw + joined if tok not in STOP}
    return {tok for tok in tokens if tok and tok not in STOP}


def _load_cards() -> list[tuple[str, str, str, str]]:
    cards = []
    for path in sorted(REFERENCES.glob("*.md")):
        if path.name in ("index.md", "interface.md", "cases.md"):
            continue
        text = path.read_text(encoding="utf-8")
        if not re.search(r"^Phase: ", text, re.MULTILINE):
            continue
        title = re.match(r"# (.+)", text).group(1).strip()
        use_m = re.search(r"^Use this when (.+?)(?=\n\n)", text, re.MULTILINE | re.DOTALL)
        ret_m = re.search(r"^Returns: (.+?)(?=\n\n)", text, re.MULTILINE | re.DOTALL)
        use = " ".join(use_m.group(1).split()) if use_m else ""
        returns = " ".join(ret_m.group(1).split()) if ret_m else ""
        cards.append((title, path.stem, use, returns))
    return cards


def _term_weight(term: str, base: int) -> float:
    return base * 0.5 if term in GENERIC else float(base)


def rank(query: str) -> list[tuple[float, str, str, str]]:
    terms = words(query)
    if not terms:
        return []
    q_norm = re.sub(r"\s+", " ", re.sub(r"\ba/b\b", "ab", query.strip().lower()))
    matches = []
    for title, slug, use, returns in _load_cards():
        heading = words(title)
        hints = words(ALIASES.get(slug, ""))
        trigger = words(use)
        artefact = words(returns)
        score = (
            sum(_term_weight(t, 6) for t in (terms & heading))
            + sum(_term_weight(t, 5) for t in (terms & hints))
            + sum(_term_weight(t, 2) for t in (terms & trigger))
            + sum(_term_weight(t, 1) for t in (terms & artefact))
        )
        # Phrase match bonus inside title or alias string
        alias_text = ALIASES.get(slug, "").lower()
        if len(q_norm) >= 3 and (q_norm in title.lower() or f" {q_norm} " in f" {alias_text} "):
            score += 8.0
        if terms == heading or q_norm == slug or q_norm == title.lower():
            score += 100.0
        if score > 0:
            matches.append((score, title, slug, use))
    return sorted(matches, key=lambda item: (-item[0], item[1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="English keywords, method title or slug")
    parser.add_argument("--limit", type=int, default=3)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("limit must be positive")
    results = rank(args.query)
    if not results:
        parser.exit(1, "No match. Browse references/index.md or try English task words.\n")
    for _, title, slug, use in results[: args.limit]:
        print(f"{title} — references/{slug}.md\n  {use}")


if __name__ == "__main__":
    main()
