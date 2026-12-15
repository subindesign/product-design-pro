"""Rank local method cards without sending the brief to a service."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REFERENCES = ROOT / "references"

ALIASES = {
    "5-whys": "root cause churn spike recurring bug incident why chain diagnosis",
    "a-b-testing": "experiment split ab a/b variant randomisation hypothesis statistical power sample size",
    "accessibility-guidelines": "wcag inclusive contrast focus order ring a11y requirements pre build",
    "accessibility-qa": "keyboard focus trap accessibility audit screen reader wcag a11y nvda voiceover modal",
    "adoption-metrics": "activation repeat usage retention adoption launch active users actually used uptake",
    "affinity-mapping": "interview notes affinity research synthesis cluster sticky notes themes",
    "agent-autonomy-and-approval": "agent autonomy human in the loop hitl approval undo rollback tool call multi step deletes confirmation",
    "ai-generated-assets": "ai copy illustration placeholder hero image icons variants licensing",
    "ai-trust-and-uncertainty": "ai trust confidence citation provenance hallucination hallucinates streaming latency uncertainty chatbot",
    "behavioural-analytics": "churn retention drop off product analytics cohorts session replay telemetry paths",
    "big-ideas": "bold concepts radical blue sky unconstrained ideation moonshot fresh direction",
    "brainstorming": "ideate diverge volume ideas silent brainstorm groupthink workshop concepts",
    "card-sorting": "card sort taxonomy categories menu labels navigation grouping",
    "competitive-analysis": "competitor competition market positioning differentiation pricing strategy rivals",
    "competitor-feature-analysis": "competitor teardown parity comparison rival benchmark compare against",
    "continuous-feedback-loop": "ongoing feedback triage intake backlog customer complaints release cycle loop",
    "crazy-8s": "crazy 8s rapid sketching eight variations fixation divergent layouts",
    "customer-journey-mapping": "journey map end to end experience touchpoints lifecycle stages handoffs",
    "data-analysis-report": "dataset spreadsheet metrics readout numbers summary findings statistics",
    "design-heuristics": "design principles team rules recurring debate UI guidelines consistency standards",
    "design-language": "visual identity motion voice tone cross platform coherence design pillars",
    "design-rationale": "decision record adr why we chose trade offs rejected options defend design",
    "design-sprint-ideation": "design sprint 5 day sprint storyboard rapid concept lightning demos",
    "design-system": "design system component library reuse governance pattern library props variants",
    "design-tokens": "tokens colours colors typography spacing theming dark mode light mode palette",
    "developer-handoff": "developer engineering handoff implementation specification redline acceptance checklist",
    "dot-voting": "dot vote shortlist voting narrow down converge selection workshop",
    "ecosystem-mapping": "ecosystem actors partners channels external systems org dependencies stakeholders",
    "edge-case-mapping": "interruption timeout offline duplicate retry submission partial failure empty error modal",
    "elevator-pitch": "60 second pitch executive summary sponsor buy in concise proposal funding",
    "empathy-mapping": "says thinks does feels empathy quadrants interview attitudes emotions",
    "feedback-synthesis": "reconcile sources tickets surveys interviews disagree conflicting evidence",
    "focus-group": "group discussion moderator participants panel shared attitudes language perception",
    "funnel-analysis": "checkout onboarding signup dropoff drop off abandonment exits leak",
    "funnel-conversion-metrics": "conversion rate denominator metric dictionary baseline signup instrumentation",
    "gestalt-principles": "proximity similarity alignment visual hierarchy clutter grouping whitespace scan",
    "heuristic-evaluation": "review screen critique screenshot usability audit heuristics severity violations",
    "hopes-fears-exercise": "kickoff alignment hopes fears team risks unspoken concerns workshop",
    "how-might-we": "hmw reframe problem ideation prompt opportunity solution request feature ask",
    "ideation-workshops": "facilitate ideation design studio group sketching workshop session concepts",
    "impact-effort-matrix": "prioritise prioritize backlog quick wins matrix effort sprint trade off build",
    "information-architecture": "navigation hierarchy sitemap taxonomy findability menu structure",
    "interaction-design-principles": "affordance feedback latency microinteraction gesture undo constraints slips",
    "iteration-planning": "next sprint cycle findings backlog plan fixes retest scope",
    "jobs-to-be-done": "jtbd jobs to be done job story switching forces workaround hire fire mvp startup",
    "kano-model": "kano must have delighter basic expectations prioritisation prioritization release",
    "kpis": "kpi kpis metrics indicator dashboard measurement scorecard targets",
    "mental-model-mapping": "mental model user expectations conceptual gap confusion terminology mismatch",
    "okrs": "okr okrs objectives key results quarterly goals outcome targets",
    "opportunity-mapping": "opportunity tree ost discovery what to build next unmet needs",
    "pain-point-analysis": "complaints nps support tickets friction severity frequency rank problems",
    "peer-feedback": "design critique peer review feedback session studio review",
    "persona-development": "persona personas user segment target audience archetype behavioural",
    "pilot-testing": "dry run dress rehearsal test script proxy participant protocol check",
    "platform-guidelines": "ios android mobile native hig material design cross platform conventions",
    "post-launch-retrospective": "retro retrospective postmortem launch review lessons learned shipped",
    "post-test-surveys": "seq single ease question post task rating perception survey after test",
    "presenting-design-alternatives": "compare options tradeoffs design options review decision presentation alternatives",
    "prioritised-fixes": "ux debt bug triage severity backlog fix order usability issues",
    "problem-statement": "problem framing vague brief feature request stakeholder ask no evidence mvp vibe coding start",
    "product-goal-setting": "product goal charter scope boundaries anti goals outcome alignment",
    "prototyping": "prototype prototyping clickable mockup fidelity interactive demo testable",
    "qa-documentation": "qa test cases acceptance criteria bug verification reproduction red routes",
    "quantitative-survey": "survey questionnaire poll sample size likert quantitative prevalence",
    "release-notes": "changelog launch announcement user facing update rollout communication",
    "retesting-criteria": "retest verify fix pass condition regression check close issue",
    "roi-estimation": "roi business case payback sensitivity cost benefit justify investment build",
    "service-blueprint": "service blueprint frontstage backstage operational swimlane support staff",
    "sketching-concepts": "sketch paper wireframe rough concepts explore layouts diverge fast",
    "stakeholder-meeting-facilitation": "stakeholder alignment executive decision meeting facilitation agenda governance",
    "stakeholder-storytelling": "executive narrative persuasive story incidents trade off alignment",
    "storyboarding": "storyboard comic frames real world scenario context trigger journey",
    "sus-score": "sus questionnaire scale usability score benchmark 10 item",
    "swot-analysis": "swot strengths weaknesses opportunities threats strategy audit",
    "task-analysis": "workflow steps subtasks preconditions decisions complex procedure",
    "task-completion-rate": "task completion success rate unassisted assisted completion rate",
    "theme-clustering": "cluster ideas group sticky notes workshop synthesis themes patterns",
    "tree-testing": "tree test tree testing findability directness first click navigation test",
    "ui-specifications": "state matrix interaction behaviour spec component states pending modal focus",
    "usability-testing": "usability test participant moderator tasks observe users prototype",
    "user-business-impact-mapping": "impact map business goal user behaviour shift deliverables alignment",
    "user-interview": "interviews interviewing discussion interview guide qualitative why",
    "ux-goals": "ux goals heart framework signals outcome framing mvp start",
    "ux-writing": "microcopy button label error message empty state copy wording cta invalid",
    "value-proposition-canvas": "value prop positioning pains gains customer profile fit mvp",
    "version-control-change-logs": "semver breaking changes changelog diff release history versioning",
    "vision-roadmap": "roadmap vision now next later strategy themes horizon",
    "visual-style-guide": "visual design typography colour color palette brand style guide contrast",
    "wireframing": "wireframe wireframes layout hierarchy responsive low fidelity mvp",
    "workshop-planning": "workshop agenda runbook timebox facilitation remote exercises",
}

PHRASE_BOOSTS: list[tuple[re.Pattern[str], list[tuple[str, float]]]] = [
    (
        re.compile(
            r"\b(?:leave|leaving|left)\b.{1,55}\b(?:for|in favou?r of)\b"
        ),
        [("jobs-to-be-done", 12.0)],
    ),
    (
        re.compile(r"\b(?:build|design|create) (?:a|an|our) (?:new )?(?:[\w-]+ ){0,4}(?:app|product|service) for\b"),
        [("problem-statement", 12.0), ("jobs-to-be-done", 10.0)],
    ),
    (
        re.compile(r"\b(?:fewer (?:completed|successful)|(?:completion|conversion|orders?|signups?) (?:fell|dropped|declined)|drop in (?:completion|conversion))\b"),
        [("funnel-analysis", 18.0), ("funnel-conversion-metrics", 8.0)],
    ),
    (
        re.compile(r"\b(?:switch(?:ing|ed)?|mov(?:e|ed|ing)) (?:away )?from\b.{1,60}\bto\b"),
        [("jobs-to-be-done", 8.0)],
    ),
    (
        re.compile(r"\b(?:expert (?:usability |ux )?review|critique (?:this |a )?screenshot)\b"),
        [("heuristic-evaluation", 10.0)],
    ),
    (
        re.compile(r"\bunsaved (?:changes|edits|work|draft)\b"),
        [("edge-case-mapping", 12.0), ("interaction-design-principles", 6.0)],
    ),
    (
        re.compile(r"\b(?:time[sd]? out|timeout|duplicate (?:write|send|submission)|sending twice)\b"),
        [("edge-case-mapping", 12.0), ("ui-specifications", 6.0)],
    ),
    (
        re.compile(r"\b(?:existing|current|proposed) (?:menu|hierarchy|navigation|tree)\b.{0,55}\b(?:test|find|validate)\b"),
        [("tree-testing", 10.0)],
    ),
    (
        re.compile(r"\b(vibe cod\w*|from scratch|where to start|new mvp|plan\w* an mvp|\bmvp\b)"),
        [("problem-statement", 12.0), ("jobs-to-be-done", 10.0), ("ux-goals", 9.0), ("wireframing", 8.0)],
    ),
    (
        re.compile(r"\b(no user evidence|shiny feature|feature request|stakeholder wants|pm wants)\b"),
        [("problem-statement", 14.0), ("how-might-we", 11.0), ("user-interview", 8.0)],
    ),
    (
        re.compile(r"\b(compare\b.{0,40}\b(against|with|to|vs|versus)\b|\bvs\b|\bversus\b|rivals?|competitors?)"),
        [("competitor-feature-analysis", 12.0), ("competitive-analysis", 9.0)],
    ),
    (
        re.compile(r"\b(feature [ab] or feature [ab]|which feature|prioriti[sz]\w*|this sprint|what to build next)\b"),
        [("impact-effort-matrix", 12.0), ("roi-estimation", 10.0), ("kano-model", 9.0), ("opportunity-mapping", 8.0)],
    ),
    (
        re.compile(r"\b(actually used|is anyone using|feature adoption|post[- ]launch usage|launched feature)\b"),
        [("adoption-metrics", 15.0), ("behavioural-analytics", 8.0)],
    ),
    (
        re.compile(r"\b(keyboard focus|focus trap|loses focus|focus ring|focus order|focus return|modal.{0,25}focus)\b"),
        [("accessibility-qa", 12.0), ("accessibility-guidelines", 10.0), ("ui-specifications", 9.0)],
    ),
]

KEYBOARD_FOCUS_RE = re.compile(r"\b(keyboard|modal|dialog|tab|wcag|a11y|ring|trap|closed|screen reader)\b")

STOP = {
    "an", "a", "the", "our", "on", "in", "up", "at", "for", "from", "it", "and", "of",
    "by", "to", "my", "is", "how", "can", "we", "with", "me", "i", "do", "be", "this",
    "that", "are", "or", "as", "into", "what", "when", "where", "which", "but", "have",
    "has", "had", "should", "would", "could", "their", "them", "they", "you", "your",
    "whether", "before", "after", "about", "just", "very", "more", "some", "any",
}

GENERIC = {
    "test", "design", "user", "analys", "map", "guid", "review", "plan", "metric",
    "report", "feedback", "product", "system", "research", "model", "feature",
    "app", "build", "want", "need", "start", "screen", "flow", "page", "used",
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
    "analyzing": "analyzing",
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
    "analyzing": "analys",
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
    "features": "feature",
    "ab": "ab",
    "jtbd": "jtbd",
    "sus": "sus",
    "ux": "ux",
    "ui": "ui",
    "ia": "ia",
    "qa": "qa",
    "hmw": "hmw",
    "mvp": "mvp",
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
    is_ui_focus = "focus" in q_norm and bool(KEYBOARD_FOCUS_RE.search(q_norm))
    is_group_verb = "group" in terms and not ({"focus", "panel", "discuss", "moderat", "attitud", "participant"} & terms)

    phrase_bonus: dict[str, float] = {}
    for pattern, boosts in PHRASE_BOOSTS:
        if pattern.search(q_norm):
            for slug, pts in boosts:
                phrase_bonus[slug] = phrase_bonus.get(slug, 0.0) + pts

    # Require both the actor and a control decision. A generic AI question may
    # concern uncertainty or content quality rather than permission to act.
    if (terms & {"agent", "assistant", "ai", "automation"}
            and terms & {"approve", "approv", "approval", "irreversible", "authorise", "permission"}):
        slug = "agent-autonomy-and-approval"
        phrase_bonus[slug] = phrase_bonus.get(slug, 0.0) + 14.0

    matches = []
    for title, slug, use, returns in _load_cards():
        effective_terms = terms
        if slug == "focus-group":
            if is_ui_focus:
                effective_terms = effective_terms - {"focus"}
            if is_group_verb:
                effective_terms = effective_terms - {"group"}
        heading = words(title)
        hints = words(ALIASES.get(slug, ""))
        trigger = words(use)
        artefact = words(returns)
        score = (
            sum(_term_weight(t, 6) for t in (effective_terms & heading))
            + sum(_term_weight(t, 5) for t in (effective_terms & hints))
            + sum(_term_weight(t, 2) for t in (effective_terms & trigger))
            + sum(_term_weight(t, 1) for t in (effective_terms & artefact))
            + phrase_bonus.get(slug, 0.0)
        )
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
