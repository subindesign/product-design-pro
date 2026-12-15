"""Check the calculations a reader can reproduce from the published examples."""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def example(slug):
    text = (ROOT / "references" / (slug + ".md")).read_text(encoding="utf-8")
    return text.split("## Output\n", 1)[1].split("## Rules\n", 1)[0]


def table(slug):
    rows = [line.strip("|").split("|") for line in example(slug).splitlines()
            if line.startswith("|")]
    return rows[2:]


class WorkedExamples(unittest.TestCase):
    def test_single_placement_counts(self):
        rows = table("card-sorting")
        self.assertTrue(rows)
        for row in rows:
            pairs = re.findall(r"(\d+)/(\d+)", " ".join(row))
            self.assertGreaterEqual(len(pairs), 2)
            total = sum(int(n) for n, _ in pairs)
            self.assertEqual({int(d) for _, d in pairs}, {total})

    def test_segment_means_and_population(self):
        rows = table("quantitative-survey")
        self.assertGreaterEqual(len(rows), 3)
        segments = []
        for label, frequencies, mean in rows:
            counts = [int(n) for n in frequencies.split("/")]
            self.assertEqual(len(counts), 5)
            self.assertEqual(sum(counts), int(label.split()[-1]))
            weighted = sum(i * n for i, n in enumerate(counts, 1))
            self.assertAlmostEqual(weighted / sum(counts), float(mean), places=2)
            segments.append(counts)
        self.assertEqual(segments[-1], list(map(sum, zip(*segments[:-1]))))

    def test_vote_weights_and_distinct_support(self):
        rows = table("dot-voting")
        self.assertTrue(rows)
        for _, votes, weight, spread in rows:
            counts = list(map(int, votes.split("/")))
            self.assertEqual(sum(counts), int(weight))
            self.assertEqual(sum(v > 0 for v in counts), int(spread))

    def test_tree_success_rates_use_distinct_bases(self):
        rows = table("tree-testing")
        direct, indirect = map(int, rows[0][1:3])
        successes = direct + indirect
        attempts = successes + sum(map(int, rows[1][1:3]))
        text = example("tree-testing")
        for numerator, denominator in ((successes, attempts), (direct, attempts), (direct, successes)):
            rate = round(100 * numerator / denominator, 1)
            self.assertIn(f"{numerator}/{denominator} ({rate:g}%)", text)

    def test_brainstorming_votes_reconcile(self):
        rows = table("brainstorming")
        self.assertEqual(len(rows), 10)
        votes = [int(row[1]) for row in rows]
        self.assertEqual(votes, sorted(votes, reverse=True))
        self.assertEqual(sum(votes), 4 * 5)

    def test_sus_csv_through_cli(self):
        text = example("sus-score")
        data = text.split("```csv\n")[1].split("```")[0]
        result = subprocess.run(
            [sys.executable, "-B", "scripts/sus.py", "--details"],
            cwd=ROOT, input=data, text=True, capture_output=True, check=True,
        )
        fields = dict(pair.split("=") for pair in result.stdout.splitlines()[0].split())
        self.assertIn("n=" + fields["n"], text)
        self.assertIn("Mean " + fields["mean"], text)
        self.assertIn("SD " + fields["sd"], text)
        self.assertIn(fields["ci95"].replace("-", "–"), text)

    def test_roi_scenarios(self):
        text = example("roi-estimation")
        rate = int(re.search(r"at \$(\d+) each", text)[1])
        rows = table("roi-estimation")
        self.assertTrue(rows)
        for _, calls, costs, net, roi in rows:
            cost = sum(map(int, re.findall(r"\$(\d+)", costs)))
            amounts = [int(n) * rate - cost for n in calls.split("/")]
            self.assertEqual(amounts, list(map(int, re.findall(r"\$(\d+)", net))))
            self.assertAlmostEqual(100 * amounts[1] / cost, float(roi.rstrip("%")))
