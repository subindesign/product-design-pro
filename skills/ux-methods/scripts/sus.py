"""Score complete standard SUS responses, one anonymous CSV row per participant."""

from __future__ import annotations

import argparse
import csv
import math
import statistics
import sys

# Two-sided 95% Student-t critical values by degrees of freedom (df = n - 1).
T_95 = {
    1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571,
    6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
    11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
    16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086,
    21: 2.080, 22: 2.074, 23: 2.069, 24: 2.064, 25: 2.060,
    26: 2.056, 27: 2.052, 28: 2.048, 29: 2.045, 30: 2.042,
}


def item_contributions(row) -> list[int]:
    values = [value.strip() for value in row]
    if len(values) != 10 or any(value not in {"1", "2", "3", "4", "5"} for value in values):
        raise ValueError("expected ten integers from 1 to 5")
    return [
        int(value) - 1 if position % 2 else 5 - int(value)
        for position, value in enumerate(values, start=1)
    ]


def score(row) -> float:
    return 2.5 * sum(item_contributions(row))


def summarise(rows: list[list[int]]) -> dict:
    scores = [2.5 * sum(contribs) for contribs in rows]
    n = len(scores)
    mean = statistics.mean(scores)
    sd = statistics.stdev(scores) if n >= 2 else None
    ci95 = None
    if sd is not None:
        t_crit = T_95.get(n - 1, 1.960)
        margin = t_crit * sd / math.sqrt(n)
        ci95 = (mean - margin, mean + margin)
    item_means = [
        statistics.mean(contribs[i] for contribs in rows)
        for i in range(10)
    ]
    return {
        "n": n,
        "scores": scores,
        "mean": mean,
        "sd": sd,
        "min": min(scores),
        "max": max(scores),
        "ci95": ci95,
        "item_means": item_means,
    }


def main(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--details",
        action="store_true",
        help="also print per-participant scores and per-item mean contributions (0-4)",
    )
    args = parser.parse_args(argv)

    rows: list[list[int]] = []
    reader = csv.reader(sys.stdin, strict=True)
    try:
        for row in reader:
            rows.append(item_contributions(row))
    except (ValueError, csv.Error) as error:
        sys.exit(f"Invalid row {reader.line_num}: {error}")
    if not rows:
        sys.exit("No responses")

    stats = summarise(rows)
    sd_text = f"{stats['sd']:.2f}" if stats["sd"] is not None else "n/a"
    ci_text = (
        f"{stats['ci95'][0]:.2f}-{stats['ci95'][1]:.2f}"
        if stats["ci95"] is not None
        else "n/a"
    )
    print(
        f"n={stats['n']} mean={stats['mean']:.2f} sd={sd_text} "
        f"min={stats['min']:.1f} max={stats['max']:.1f} ci95={ci_text}"
    )
    if args.details:
        parts = " ".join(
            f"P{i:02d}={s:.1f}" for i, s in enumerate(stats["scores"], start=1)
        )
        print(f"participants: {parts}")
        items = " ".join(
            f"q{i}={m:.2f}" for i, m in enumerate(stats["item_means"], start=1)
        )
        lowest_val = min(stats["item_means"])
        lowest_items = ",".join(
            f"q{i}" for i, m in enumerate(stats["item_means"], start=1) if m == lowest_val
        )
        print(f"items (0-4): {items} (lowest: {lowest_items})")


if __name__ == "__main__":
    main()
