#!/usr/bin/env python3
"""Offline UX sample-size and two-proportion A/B significance calculator.

Standard library only. Prevents mental-math errors in A/B test plans, funnel
comparisons, and survey sizing.

    python3 scripts/sample_size.py ab --baseline 0.12 --mde 0.02
    python3 scripts/sample_size.py eval --c1 120 --n1 1000 --c2 150 --n2 1000
    python3 scripts/sample_size.py survey --margin 0.05 --population 5000
"""

from __future__ import annotations

import argparse
import math
import sys


def norm_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def norm_ppf(p: float) -> float:
    """Acklam's rational approximation to the inverse standard normal CDF."""
    if not (0.0 < p < 1.0):
        raise ValueError(f"probability must be in (0, 1), got {p}")
    a = (
        -3.969683028665376e01, 2.209460984245205e02, -2.759285104469687e02,
        1.383577518672690e02, -3.066479806614716e01, 2.506628277459239e00,
    )
    b = (
        -5.447609879822406e01, 1.615858368580409e02, -1.556989798598866e02,
        6.680131188771972e01, -1.328068155288572e01,
    )
    c = (
        -7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e00,
        -2.549732539343734e00, 4.374664141464968e00, 2.938163982698783e00,
    )
    d = (
        7.784695709041462e-03, 3.224671290700398e-01,
        2.445134137142996e00, 3.754408661907416e00,
    )
    p_low = 0.02425
    p_high = 1.0 - p_low
    if p < p_low:
        q = math.sqrt(-2.0 * math.log(p))
        return (((((c[0]*q + c[1])*q + c[2])*q + c[3])*q + c[4])*q + c[5]) / (
            ((((d[0]*q + d[1])*q + d[2])*q + d[3])*q) + 1.0
        )
    if p <= p_high:
        q = p - 0.5
        r = q * q
        return (((((a[0]*r + a[1])*r + a[2])*r + a[3])*r + a[4])*r + a[5]) * q / (
            (((((b[0]*r + b[1])*r + b[2])*r + b[3])*r + b[4])*r) + 1.0
        )
    q = math.sqrt(-2.0 * math.log(1.0 - p))
    return -(((((c[0]*q + c[1])*q + c[2])*q + c[3])*q + c[4])*q + c[5]) / (
        ((((d[0]*q + d[1])*q + d[2])*q + d[3])*q) + 1.0
    )


def ab_sample_size(
    baseline: float,
    mde: float,
    *,
    relative: bool = False,
    alpha: float = 0.05,
    power: float = 0.80,
) -> dict:
    if not (0.0 < baseline < 1.0):
        raise ValueError("baseline rate must be strictly between 0 and 1")
    if mde <= 0:
        raise ValueError("mde must be positive")
    if not (0.0 < alpha < 1.0) or not (0.0 < power < 1.0):
        raise ValueError("alpha and power must be strictly between 0 and 1")
    delta = baseline * mde if relative else mde
    variant = baseline + delta
    if not (0.0 < variant < 1.0):
        raise ValueError(f"target variant rate {variant:.4f} must stay strictly between 0 and 1")
    z_alpha = norm_ppf(1.0 - alpha / 2.0)
    z_beta = norm_ppf(power)
    p_bar = (baseline + variant) / 2.0
    term1 = z_alpha * math.sqrt(2.0 * p_bar * (1.0 - p_bar))
    term2 = z_beta * math.sqrt(baseline * (1.0 - baseline) + variant * (1.0 - variant))
    n_per_arm = math.ceil(((term1 + term2) ** 2) / (delta ** 2))
    return {
        "baseline": baseline,
        "variant": variant,
        "abs_mde": delta,
        "rel_mde": delta / baseline,
        "alpha": alpha,
        "power": power,
        "per_variant": n_per_arm,
        "total": n_per_arm * 2,
    }


def evaluate_ab(c1: int, n1: int, c2: int, n2: int, *, alpha: float = 0.05) -> dict:
    if n1 <= 0 or n2 <= 0:
        raise ValueError("denominators n1 and n2 must be positive")
    if not (0 <= c1 <= n1) or not (0 <= c2 <= n2):
        raise ValueError("conversions must be between 0 and their denominator")
    p1 = c1 / n1
    p2 = c2 / n2
    diff = p2 - p1
    rel_lift = (diff / p1) if p1 > 0 else None
    se_unpooled = math.sqrt((p1 * (1.0 - p1)) / n1 + (p2 * (1.0 - p2)) / n2)
    z_crit = norm_ppf(1.0 - alpha / 2.0)
    ci = (diff - z_crit * se_unpooled, diff + z_crit * se_unpooled)
    p_pool = (c1 + c2) / (n1 + n2)
    se_pool = math.sqrt(p_pool * (1.0 - p_pool) * (1.0 / n1 + 1.0 / n2))
    if se_pool == 0:
        z_stat, p_value = 0.0, 1.0
    else:
        z_stat = diff / se_pool
        p_value = 2.0 * (1.0 - norm_cdf(abs(z_stat)))
    return {
        "p1": p1,
        "p2": p2,
        "abs_diff": diff,
        "rel_lift": rel_lift,
        "ci": ci,
        "z": z_stat,
        "p_value": p_value,
        "significant": p_value < alpha,
        "directional_warning": min(n1, n2) < 100,
    }


def survey_sample_size(
    margin: float,
    *,
    confidence: float = 0.95,
    proportion: float = 0.5,
    population: int | None = None,
) -> dict:
    if not (0.0 < margin < 1.0):
        raise ValueError("margin of error must be strictly between 0 and 1")
    if not (0.0 < confidence < 1.0) or not (0.0 < proportion < 1.0):
        raise ValueError("confidence and proportion must be strictly between 0 and 1")
    z = norm_ppf(1.0 - (1.0 - confidence) / 2.0)
    n0 = (z ** 2) * proportion * (1.0 - proportion) / (margin ** 2)
    if population is not None:
        if population <= 0:
            raise ValueError("population must be positive")
        n = math.ceil(n0 / (1.0 + (n0 - 1.0) / population))
    else:
        n = math.ceil(n0)
    return {
        "margin": margin,
        "confidence": confidence,
        "proportion": proportion,
        "population": population,
        "sample_size": n,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ab = sub.add_parser("ab", help="required sample size per variant for a two-proportion A/B test")
    p_ab.add_argument("--baseline", type=float, required=True, help="baseline conversion rate (e.g. 0.12)")
    p_ab.add_argument("--mde", type=float, required=True, help="minimum detectable effect (absolute, or relative with --relative)")
    p_ab.add_argument("--relative", action="store_true", help="interpret --mde as relative lift (e.g. 0.10 = +10%%)")
    p_ab.add_argument("--alpha", type=float, default=0.05)
    p_ab.add_argument("--power", type=float, default=0.80)

    p_ev = sub.add_parser("eval", help="evaluate two observed proportions with 95%% CI and two-sided z-test")
    p_ev.add_argument("--c1", type=int, required=True)
    p_ev.add_argument("--n1", type=int, required=True)
    p_ev.add_argument("--c2", type=int, required=True)
    p_ev.add_argument("--n2", type=int, required=True)
    p_ev.add_argument("--alpha", type=float, default=0.05)

    p_sv = sub.add_parser("survey", help="required sample size for a quantitative survey")
    p_sv.add_argument("--margin", type=float, required=True, help="margin of error (e.g. 0.05 for ±5%%)")
    p_sv.add_argument("--confidence", type=float, default=0.95)
    p_sv.add_argument("--proportion", type=float, default=0.5)
    p_sv.add_argument("--population", type=int, default=None)

    args = parser.parse_args(argv)
    try:
        if args.cmd == "ab":
            r = ab_sample_size(args.baseline, args.mde, relative=args.relative, alpha=args.alpha, power=args.power)
            print(
                f"per_variant={r['per_variant']} total={r['total']} "
                f"(baseline={r['baseline']:.2%} -> variant={r['variant']:.2%}, "
                f"abs_mde={r['abs_mde']:+.2%}, rel_mde={r['rel_mde']:+.1%}, "
                f"alpha={r['alpha']}, power={r['power']:.0%})"
            )
        elif args.cmd == "eval":
            r = evaluate_ab(args.c1, args.n1, args.c2, args.n2, alpha=args.alpha)
            rel = f"{r['rel_lift']:+.1%}" if r["rel_lift"] is not None else "n/a"
            verdict = "significant" if r["significant"] else "not significant"
            warn = " [WARNING: n<100 directional only]" if r["directional_warning"] else ""
            print(
                f"p1={r['p1']:.2%} ({args.c1}/{args.n1}) p2={r['p2']:.2%} ({args.c2}/{args.n2}) "
                f"diff={r['abs_diff']:+.2%} (rel {rel}) "
                f"ci={r['ci'][0]:+.2%}..{r['ci'][1]:+.2%} z={r['z']:.2f} p={r['p_value']:.4f} ({verdict}){warn}"
            )
        elif args.cmd == "survey":
            r = survey_sample_size(args.margin, confidence=args.confidence, proportion=args.proportion, population=args.population)
            pop = f", population={r['population']}" if r["population"] else ""
            print(
                f"sample_size={r['sample_size']} "
                f"(margin=±{r['margin']:.1%}, confidence={r['confidence']:.0%}, p={r['proportion']:.2f}{pop})"
            )
    except ValueError as exc:
        parser.exit(2, f"error: {exc}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
