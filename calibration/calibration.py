"""Calibration of implied probabilities, simulation, plus a CSV loader.

Education only, not betting advice.

WHY A SIMULATION AND NOT REAL ODDS (checked 2026-12-13)
-------------------------------------------------------
The natural free source of historical closing odds + results is
football-data.co.uk. Its site states the data is free but "intended for
private individuals only, NOT commercial or data training products using
automated bots/scrapers/AI". This project is a public site built with AI
assistance, so downloading that data for publication would go against the
source's stated terms. We therefore do NOT ship or publish any real odds.

Instead this module does two honest things:

1. A clearly-labelled SIMULATION with known ground truth. We invent the
   "true" probabilities, let a simulated bookmaker quote odds with a margin
   (overround) and a favourite-longshot bias, sample results from the truth,
   and measure calibration: do events priced at X% happen X% of the time?
   Because the truth is known, we can show exactly which part of the
   miscalibration comes from the margin and which from the bias.

2. A loader (`load_matches_csv`) so anyone who personally downloads real
   historical odds under the source's terms can run the identical bucketing
   on their own file. No real data is bundled with this repo.

SIMULATION DESIGN (all parameters explicit, seeded, reproducible)
-----------------------------------------------------------------
Per match, a strength difference d ~ approx. Normal(0, 1) (Irwin-Hall sum of
12 uniforms from the seeded mulberry32 RNG, same generator as kelly/).
True probabilities come from a softmax over logits

    home:  0.30 + 0.90 d      (0.30 = home advantage)
    draw: -0.90 - 0.30 |d|    (draws likelier between equals)
    away: -0.90 d

The simulated bookmaker transforms true p_i into implied q_i as

    q_i = (1 + margin) * p_i**alpha / sum_j p_j**alpha ,   odds_i = 1 / q_i

alpha = 1 spreads the margin proportionally (no bias). alpha < 1 inflates
longshots relative to favourites, the favourite-longshot bias documented in
the literature, so even after removing the margin proportionally, longshots
remain overpriced and favourites underpriced. alpha and margin are sliders
on the site; defaults (alpha=0.90, margin=5%) are illustrative, NOT estimates
from any real market.

Results are sampled from the true p_i. Calibration buckets pool all three
outcomes of every match (3 rows per match) by predicted probability.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path

from kelly.kelly import Mulberry32

# Bucket edges on predicted probability (raw implied or fair).
BUCKET_EDGES = [0.0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 1.01]

DEFAULTS = dict(n_matches=20000, alpha=0.90, margin=0.05, seed=42)


@dataclass
class Bucket:
    lo: float
    hi: float
    n: int
    mean_pred: float        # mean predicted probability in bucket
    realized: float         # fraction of rows that actually happened
    roi_flat: float         # flat-stake return betting every row at its odds
    mean_odds: float


@dataclass
class CalibrationResult:
    n_matches: int
    n_rows: int
    alpha: float | None     # None for real CSV input
    margin: float | None    # simulated margin, or mean observed overround
    seed: int | None
    source: str             # "simulation" or the CSV path description
    mean_overround: float
    brier_raw: float        # Brier score of raw implied probabilities
    brier_fair: float       # Brier score after proportional margin removal
    roi_flat_all: float     # flat-stake ROI betting every outcome row
    buckets_raw: list[Bucket]
    buckets_fair: list[Bucket]


def true_probabilities(d: float) -> tuple[float, float, float]:
    """Softmax true (home, draw, away) probabilities for strength diff d."""
    logits = (0.30 + 0.90 * d, -0.90 - 0.30 * abs(d), -0.90 * d)
    exps = [math.exp(x) for x in logits]
    total = sum(exps)
    return tuple(e / total for e in exps)  # type: ignore[return-value]


MAX_IMPLIED = 0.99  # no real book quotes odds below ~1.01


def bookmaker_implied(p: tuple[float, ...], alpha: float, margin: float) -> list[float]:
    """Implied probabilities q_i with margin and favourite-longshot bias.

    Capped at MAX_IMPLIED (odds >= 1.01): without the cap, a near-certain
    favourite would get q > 1 (odds < 1), which no bookmaker quotes. The
    cap truncates a little margin on extreme mismatches, so the mean
    overround lands a hair below the stated margin.
    """
    if alpha <= 0:
        raise ValueError(f"alpha must be > 0, got {alpha}")
    if margin < 0:
        raise ValueError(f"margin must be >= 0, got {margin}")
    powered = [x ** alpha for x in p]
    total = sum(powered)
    return [min(MAX_IMPLIED, (1.0 + margin) * x / total) for x in powered]



def _bucketize(rows: list[tuple[float, float, int]]) -> list[Bucket]:
    """rows: (predicted_prob, odds, happened 0/1). Returns non-empty buckets."""
    buckets: list[Bucket] = []
    for lo, hi in zip(BUCKET_EDGES, BUCKET_EDGES[1:]):
        sel = [r for r in rows if lo <= r[0] < hi]
        if not sel:
            continue
        n = len(sel)
        buckets.append(Bucket(
            lo=lo, hi=min(hi, 1.0), n=n,
            mean_pred=sum(r[0] for r in sel) / n,
            realized=sum(r[2] for r in sel) / n,
            roi_flat=sum(r[2] * r[1] - 1.0 for r in sel) / n,
            mean_odds=sum(r[1] for r in sel) / n,
        ))
    return buckets


def _summarize(matches: list[tuple[list[float], int]], *, alpha, margin, seed, source):
    """matches: list of (implied probs [h,d,a], winning index)."""
    raw_rows, fair_rows = [], []
    overrounds = []
    brier_raw = brier_fair = roi_sum = 0.0
    for implied, winner in matches:
        total = sum(implied)
        overrounds.append(total - 1.0)
        for i, q in enumerate(implied):
            happened = 1 if i == winner else 0
            odds = 1.0 / q
            fair = q / total
            raw_rows.append((q, odds, happened))
            fair_rows.append((fair, odds, happened))
            brier_raw += (q - happened) ** 2
            brier_fair += (fair - happened) ** 2
            roi_sum += happened * odds - 1.0
    n_rows = len(raw_rows)
    return CalibrationResult(
        n_matches=len(matches), n_rows=n_rows, alpha=alpha, margin=margin,
        seed=seed, source=source,
        mean_overround=sum(overrounds) / len(overrounds),
        brier_raw=brier_raw / n_rows, brier_fair=brier_fair / n_rows,
        roi_flat_all=roi_sum / n_rows,
        buckets_raw=_bucketize(raw_rows), buckets_fair=_bucketize(fair_rows),
    )


def simulate(n_matches: int = DEFAULTS["n_matches"], alpha: float = DEFAULTS["alpha"],
             margin: float = DEFAULTS["margin"], seed: int = DEFAULTS["seed"]
             ) -> CalibrationResult:
    """Seeded simulation. Same algorithm/seed as docs/calibration.js."""
    if n_matches <= 0:
        raise ValueError(f"n_matches must be > 0, got {n_matches}")
    rng = Mulberry32(seed)
    matches = []
    for _ in range(n_matches):
        d = sum(rng.random() for _ in range(12)) - 6.0  # approx N(0,1)
        p = true_probabilities(d)
        implied = bookmaker_implied(p, alpha, margin)
        u = rng.random()
        winner = 0 if u < p[0] else (1 if u < p[0] + p[1] else 2)
        matches.append((implied, winner))
    return _summarize(matches, alpha=alpha, margin=margin, seed=seed,
                      source="simulation (seeded, known ground truth)")


def load_matches_csv(path: str | Path) -> CalibrationResult:
    """Run the identical calibration on a user-supplied CSV of real odds.

    Expected columns: odds_home, odds_draw, odds_away, result (H/D/A).
    The file is NOT bundled with this repo: download historical data yourself
    under its source's terms (see module docstring) and point this at it.
    """
    matches = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        required = {"odds_home", "odds_draw", "odds_away", "result"}
        if reader.fieldnames is None or not required.issubset(
                {c.strip() for c in reader.fieldnames}):
            raise ValueError(
                f"CSV must have columns {sorted(required)}, got {reader.fieldnames}")
        for line, row in enumerate(reader, start=2):
            try:
                odds = [float(row["odds_home"]), float(row["odds_draw"]),
                        float(row["odds_away"])]
            except (TypeError, ValueError):
                continue  # skip rows with missing odds
            if any(o <= 1.0 for o in odds):
                continue
            result = str(row["result"]).strip().upper()
            if result not in ("H", "D", "A"):
                continue
            matches.append(([1.0 / o for o in odds], "HDA".index(result)))
    if not matches:
        raise ValueError(f"no usable rows in {path}")
    return _summarize(matches, alpha=None, margin=None, seed=None,
                      source=f"user CSV: {path} ({len(matches)} matches)")


def _print_table(title: str, buckets: list[Bucket]) -> None:
    print(f"\n{title}")
    print(f"{'bucket':>13} {'n':>7} {'predicha':>9} {'realizada':>10} "
          f"{'cuota med':>10} {'ROI plano':>10}")
    for b in buckets:
        print(f"{b.lo:5.0%}–{b.hi:<6.0%} {b.n:7d} {b.mean_pred:9.1%} "
              f"{b.realized:10.1%} {b.mean_odds:10.2f} {b.roi_flat:+10.1%}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Calibration of implied probabilities (simulation by "
                    "default; --csv for your own downloaded data). "
                    "Education only, not betting advice.")
    ap.add_argument("--n", type=int, default=DEFAULTS["n_matches"])
    ap.add_argument("--alpha", type=float, default=DEFAULTS["alpha"],
                    help="favourite-longshot bias exponent (1 = none)")
    ap.add_argument("--margin", type=float, default=DEFAULTS["margin"])
    ap.add_argument("--seed", type=int, default=DEFAULTS["seed"])
    ap.add_argument("--csv", help="path to user CSV (odds_home,odds_draw,"
                                  "odds_away,result) instead of simulating")
    ap.add_argument("--export", help="write result JSON to this path")
    args = ap.parse_args(argv)

    result = (load_matches_csv(args.csv) if args.csv else
              simulate(args.n, args.alpha, args.margin, args.seed))
    print(f"Fuente: {result.source}")
    print(f"Partidos: {result.n_matches:,} · filas (resultados): {result.n_rows:,}")
    if result.alpha is not None:
        print(f"Parámetros de simulación: alpha={result.alpha}, "
              f"margen={result.margin:.1%}, semilla={result.seed} "
              f"(ilustrativos, no estimados de ningún mercado real)")
    print(f"Overround medio: {result.mean_overround:.2%} · "
          f"Brier cruda {result.brier_raw:.4f} · Brier justa {result.brier_fair:.4f} · "
          f"ROI plano apostando todo: {result.roi_flat_all:+.2%}")
    _print_table("Calibración con probabilidad implícita cruda (1/cuota)",
                 result.buckets_raw)
    _print_table("Calibración tras quitar el margen proporcionalmente",
                 result.buckets_fair)
    if args.export:
        Path(args.export).write_text(
            json.dumps(asdict(result), indent=2) + "\n", encoding="utf-8")
        print(f"\nExportado: {args.export}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
