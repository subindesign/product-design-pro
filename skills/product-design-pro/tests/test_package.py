import ast
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import a11y_check
import build_index
import check_cards
import contrast
import find
import sample_size
import sus


class CatalogueTests(unittest.TestCase):
    def test_skill(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        header, body = text.split("---\n")[1:3]
        self.assertEqual(ROOT.name, "product-design-pro")
        self.assertIn(f"name: {ROOT.name}\n", header)
        # Several public directories read only the first line of a YAML scalar.
        description = next(line for line in header.splitlines() if line.startswith("description: "))
        description = description.removeprefix("description: ").strip()
        self.assertNotIn(description[0], ">|", "Directory previews need a single-line description")
        self.assertTrue(0 < len(description) <= 1024)
        self.assertLess(len(body.splitlines()), 500)

    def test_links(self):
        for page in ROOT.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                if target.startswith("https://"):
                    continue
                relative, _, anchor = target.partition("#")
                path = (page.parent / relative).resolve() if relative else page
                self.assertIn(ROOT, path.parents)
                self.assertTrue(path.is_file(), f"{page.name}: {target}")
                if anchor:
                    headings = re.findall(r"^#{1,6} +(.+)$", path.read_text(encoding="utf-8"), re.M)
                    anchors = {re.sub(r"[^\w -]", "", h.lower()).strip().replace(" ", "-")
                               for h in headings}
                    self.assertIn(anchor, anchors, f"{page.name}: {target}")

    def test_markdown_routes_without_finder(self):
        """Follow links from the entry point, without importing any ranking data."""
        def targets(page):
            links = re.findall(r"\]\(([^)]+\.md)\)", page.read_text(encoding="utf-8"))
            return {(page.parent / link).resolve() for link in links if "://" not in link}

        refs = ROOT / "references"
        direct = targets(ROOT / "SKILL.md")
        self.assertIn(refs / "index.md", direct)
        for slug in ("funnel-analysis", "heuristic-evaluation", "jobs-to-be-done",
                     "problem-statement", "edge-case-mapping", "feedback-synthesis"):
            self.assertIn(refs / f"{slug}.md", direct)

        cards = {p for p in refs.glob("*.md")
                 if re.search(r"^Phase: ", p.read_text(encoding="utf-8"), re.MULTILINE)}
        self.assertEqual(targets(refs / "index.md"), cards)

    def test_coverage(self):
        index = (ROOT / "references/index.md").read_text(encoding="utf-8")
        entries = re.findall(r"^\| \[(.+?)\]\(([\w-]+)\.md\) \|", index, re.MULTILINE)
        self.assertEqual(len(entries), 90)
        self.assertEqual(len({slug for _, slug in entries}), 90)
        self.assertEqual(
            re.findall(r"^## (.+)$", index, re.MULTILINE),
            ["Empathise", "Define", "Ideate", "Prototype", "Test", "Implement"],
        )
        self.assertEqual(build_index.main(["--check"]), 0, "index.md is not generated from the cards")
        aiforpro_urls = set()
        for title, slug in entries:
            page = (ROOT / "references" / f"{slug}.md").read_text(encoding="utf-8")
            self.assertTrue(page.startswith(f"# {title}\n"), f"{slug}: H1 differs from index")
            self.assertEqual(check_cards.check(ROOT / "references" / f"{slug}.md"), [], slug)
            self.assertIn("## Switch or chain", page, f"{slug}: missing Switch or chain section")
            aiforpro_urls.update(re.findall(r"\]\((https://aiforpro\.ai/[^)]+)\)", page))
            self.assertEqual(find.rank(title)[0][2], slug)
        self.assertEqual(len(aiforpro_urls), 90)

    def test_router_columns(self):
        index = (ROOT / "references/index.md").read_text(encoding="utf-8")
        self.assertNotIn("Difficulty", index)
        self.assertNotRegex(index, r"\d+\s*[–-]\s*\d+\s*min\b|⭐")
        self.assertLess(len(index.encode("utf-8")), 22_000, "index.md should stay compact for agent context")
        self.assertEqual(index.count("| Method | Use this when | Returns |"), 6)
        self.assertEqual(index.count("| --- | --- | --- |"), 6)
        rows = re.findall(r"^\| \[(.+?)\]\(([\w-]+)\.md\) \| (.+?) \| (.+?) \|$", index, re.MULTILINE)
        self.assertEqual(len(rows), 90, "every row needs a GFM table row with trigger and Returns")
        for title, slug, use, returns in rows:
            self.assertNotIn(" | ", use, f"{slug}: extra column in trigger")
            self.assertNotIn(" | ", returns, f"{slug}: extra column in Returns")
            self.assertEqual(use.count('"') % 2, 0, f"{slug}: unbalanced quotes in trigger")
            self.assertEqual(returns.count('"') % 2, 0, f"{slug}: unbalanced quotes in Returns")

    def test_card_checker_rejects_missing_or_unfinished_examples(self):
        source = (ROOT / "references/card-sorting.md").read_text(encoding="utf-8")
        opening, rest = source.split("## Output\n")
        _, ending = rest.split("## Rules\n")
        label = "### Worked example · editorial simulation"
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "example.md"
            for fragment in ("A standalone paragraph", label, label + "\n<placeholder>",
                             label + "\nAcceptable when the counts reconcile."):
                with self.subTest(fragment=fragment):
                    path.write_text(opening + "## Output\n" + fragment + "\n## Rules\n" + ending,
                                    encoding="utf-8")
                    self.assertTrue(any("worked" in msg for msg in check_cards.check(path)))

    def test_real_queries(self):
        cases = {
            "Build an invoicing app for freelancers.": "problem-statement",
            "Design an app for warehouse operators": "problem-statement",
            "Our checkout dashboard shows fewer completed orders since we added a review step. "
            "Should we remove it? We have no event data yet. Recommend a decision and tell us "
            "what to check first.": "funnel-analysis",
            "completion dropped on mobile": "funnel-analysis",
            "Can you critique this screenshot?": "heuristic-evaluation",
            "Customers are leaving paper diaries for a calendar service": "jobs-to-be-done",
            "Leaving this page with unsaved edits": "edge-case-mapping",
            "Should a human approve changes made by the assistant?": "agent-autonomy-and-approval",
            "Can the AI explain why a source is missing?": "ai-trust-and-uncertainty",
            "moving from paper logs to our tool": "jobs-to-be-done",
            "Users switch from light to dark mode": "design-tokens",
            "We have an existing menu to test.": "tree-testing",
            "How can we prevent sending twice when a request times out?": "edge-case-mapping",
            "checkout drop off": "funnel-analysis",
            "keyboard focus accessibility audit": "accessibility-qa",
            "microcopy error message": "ux-writing",
            "duplicate submission timeout": "edge-case-mapping",
            "developer handoff": "developer-handoff",
            "interview notes synthesis": "affinity-mapping",
            "colour tokens": "design-tokens",
            "color tokens": "design-tokens",
            "dark mode": "design-tokens",
            "navigation sitemap": "information-architecture",
            "tree test": "tree-testing",
            "retention adoption": "adoption-metrics",
            "SUS score": "sus-score",
            "prototype": "prototyping",
            "wireframe": "wireframing",
            "okr": "okrs",
            "kpi": "kpis",
            "ab test": "a-b-testing",
            "a/b test": "a-b-testing",
            "prioritize features": "impact-effort-matrix",
            "personas": "persona-development",
            "mobile app": "platform-guidelines",
            "visual design": "visual-style-guide",
            "retrospective": "post-launch-retrospective",
            "jtbd": "jobs-to-be-done",
            "jobs to be done": "jobs-to-be-done",
            "ai trust": "ai-trust-and-uncertainty",
            "hallucination citation": "ai-trust-and-uncertainty",
            "human in the loop": "agent-autonomy-and-approval",
            "agent approval": "agent-autonomy-and-approval",
            "vibe coding an MVP invoicing app where to start": "problem-statement",
            "PM wants a shiny feature but we have no user evidence": "problem-statement",
            "compare our signup flow against Stripe and Linear": "competitor-feature-analysis",
            "should we build feature A or feature B this sprint": "impact-effort-matrix",
            "measure whether launched feature is actually used": "adoption-metrics",
            "our modal loses keyboard focus when closed": "accessibility-qa",
            "agent deletes files automatically without asking user": "agent-autonomy-and-approval",
            "AI model hallucinates confidence score on recommendations": "ai-trust-and-uncertainty",
            "prepare handoff spec for frontend engineer": "developer-handoff",
            "post launch check after shipping redesign": "post-launch-retrospective",
        }
        self.assertEqual(len(find.ALIASES), 90, "every method card should have alias coverage in find.py")
        for query, expected in cases.items():
            with self.subTest(query=query):
                self.assertEqual(find.rank(query)[0][2], expected)
        modal_slugs = [slug for _, _, slug, _ in find.rank("our modal loses keyboard focus when closed")[:5]]
        self.assertNotIn("focus-group", modal_slugs)
        self.assertFalse(find.rank("zzzzzzzz"))

    def test_cli_outside_package(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/find.py"), "checkout", "--limit", "1"],
            cwd=ROOT.parent, capture_output=True, text=True, check=True,
        )
        self.assertIn("references/funnel-analysis.md", result.stdout)

    def test_finder_no_match_points_to_markdown(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/find.py"), "zzzzzzzz"],
            cwd=ROOT.parent, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 1)
        self.assertFalse(result.stdout)
        self.assertIn("references/index.md", result.stderr)

    def test_python39_syntax_compatibility(self):
        for script in sorted((ROOT / "scripts").glob("*.py")):
            source = script.read_text(encoding="utf-8")
            ast.parse(source, filename=script.name, feature_version=(3, 9))


class ScoreTests(unittest.TestCase):
    def test_scale(self):
        self.assertEqual(sus.score(["5", "1"] * 5), 100)
        self.assertEqual(sus.score(["3"] * 10), 50)
        self.assertEqual(sus.score(["1", "5"] * 5), 0)

    def test_bad_values(self):
        for row in (["3"] * 9, ["3"] * 11, ["6"] * 10, [""] * 10, ["0"] * 10):
            with self.assertRaises(ValueError):
                sus.score(row)

    def test_no_partial_report(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/sus.py")],
            input="5,1,5,1,5,1,5,1,5,1\n3,3\n",
            capture_output=True, text=True, check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("row 2", result.stderr)

    def test_summary_sd_ci_and_details(self):
        sample = (
            "5,1,5,1,5,1,5,1,5,1\n"
            "4,2,4,2,4,2,4,2,4,2\n"
            "3,3,3,3,3,3,3,3,3,3\n"
        )
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/sus.py"), "--details"],
            input=sample,
            capture_output=True, text=True, check=True,
        )
        lines = result.stdout.strip().splitlines()
        self.assertIn("n=3 mean=75.00 sd=25.00 min=50.0 max=100.0 ci95=", lines[0])
        self.assertIn("P01=100.0 P02=75.0 P03=50.0", lines[1])
        self.assertIn("items (0-4):", lines[2])

    def test_single_response_summary(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/sus.py")],
            input="4,2,5,1,4,2,4,2,4,1\n",
            capture_output=True, text=True, check=True,
        )
        self.assertEqual(
            result.stdout.strip(),
            "n=1 mean=82.50 sd=n/a min=82.5 max=82.5 ci95=n/a",
        )


class ContrastTests(unittest.TestCase):
    def test_known_ratios(self):
        self.assertAlmostEqual(contrast.contrast_ratio("#000000", "#FFFFFF"), 21.0, places=2)
        self.assertAlmostEqual(contrast.contrast_ratio("#FFFFFF", "#FFFFFF"), 1.0, places=2)
        self.assertAlmostEqual(contrast.contrast_ratio("#D5D9E0", "#FFFFFF"), 1.42, places=2)

    def test_suggestion_reaches_target(self):
        sug = contrast.suggest_passing("#D5D9E0", "#FFFFFF", 3.0)
        self.assertIsNotNone(sug)
        self.assertGreaterEqual(contrast.contrast_ratio(sug, "#FFFFFF"), 3.0)

    def test_tokens_strict_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            tok = Path(tmp) / "tokens.json"
            tok.write_text(json.dumps({"color": {"surface": "#FFFFFF", "border": "#D5D9E0", "text": "#17202B"}}), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/contrast.py"), "--tokens", str(tok), "--strict"],
                capture_output=True, text=True, check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("FAIL", result.stdout)
            self.assertIn("color.border", result.stdout)


class SampleSizeTests(unittest.TestCase):
    def test_ab_sample_size(self):
        r = sample_size.ab_sample_size(0.12, 0.02)
        self.assertTrue(4300 <= r["per_variant"] <= 4600)
        self.assertEqual(r["total"], r["per_variant"] * 2)

    def test_eval_proportions_and_directional_flag(self):
        sig = sample_size.evaluate_ab(120, 1000, 150, 1000)
        self.assertTrue(sig["significant"])
        self.assertFalse(sig["directional_warning"])
        small = sample_size.evaluate_ab(10, 50, 15, 50)
        self.assertTrue(small["directional_warning"])

    def test_survey_fpc(self):
        inf_n = sample_size.survey_sample_size(0.05)["sample_size"]
        fin_n = sample_size.survey_sample_size(0.05, population=500)["sample_size"]
        self.assertEqual(inf_n, 385)
        self.assertLess(fin_n, inf_n)


class A11yCheckTests(unittest.TestCase):
    def test_clean_html_passes(self):
        html = """<!doctype html>
<html lang="en">
<body>
  <main>
    <h1>Invoice settings</h1>
    <h2>Delivery</h2>
    <label for="email">Client email</label>
    <input id="email" type="email" />
    <img src="logo.png" alt="" />
    <button type="button" aria-label="Close dialog"><svg aria-hidden="true"></svg></button>
    <button type="submit">Send invoice</button>
    <div aria-live="polite"><span role="status">Saved</span></div>
  </main>
  <script>const x = { a: 1 }; if (a < b) { console.log(x); }</script>
</body>
</html>"""
        self.assertEqual(a11y_check.check_markup(html, "clean.html"), [])

    def test_catches_all_rules(self):
        html = """<html><body>
  <h1>Main</h1>
  <h3>Skipped</h3>
  <h1>Second H1</h1>
  <label><p>Bad block inside label</p><input type="text"></label>
  <button><a href="/x">Nested link</a></button>
  <button type="button"></button>
  <img src="chart.png">
  <input id="orphan" type="text">
  <div aria-live="assertive"><p role="status">Conflict</p></div>
  <div onclick="openRow()" tabindex="2">Row</div>
</body></html>"""
        findings = a11y_check.check_markup(html, "bad.html")
        rules = {f["rule"] for f in findings}
        for expected in (
            "heading-order",
            "multiple-h1",
            "invalid-nesting",
            "nested-interactive",
            "button-type",
            "empty-interactive-name",
            "img-alt",
            "unlabelled-control",
            "live-region-conflict",
            "positive-tabindex",
            "clickable-non-interactive",
        ):
            self.assertIn(expected, rules, f"missing rule {expected} in {rules}")

    def test_jsx_custom_components_and_props(self):
        jsx = """export function Form({ label, onSave }) {
  return (
    <form>
      <CustomButton onClick={onSave}>Ignored custom</CustomButton>
      <label htmlFor="client">Client</label>
      <input id="client" onChange={(e) => setVal(e.target.value)} />
      <button type="button">{label}</button>
      <button type="button">{/* icon only */}</button>
      <div className="row" onClick={() => open()}>Clickable div</div>
    </form>
  );
}"""
        findings = a11y_check.check_markup(jsx, "Form.tsx", is_jsx=True)
        rules = [f["rule"] for f in findings]
        self.assertEqual(rules, ["empty-interactive-name", "clickable-non-interactive"])

    def test_cli_strict_and_json(self):
        bad = '<button>Submit</button><input type="text">'
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts/a11y_check.py"), "-", "--strict", "--json"],
            input=bad,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(res.returncode, 1)
        payload = json.loads(res.stdout)
        self.assertEqual(payload["errors"], 2)
        self.assertEqual({f["rule"] for f in payload["findings"]}, {"button-type", "unlabelled-control"})
