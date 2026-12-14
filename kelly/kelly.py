"""Kelly criterion / bankroll simulator, pure math, no market data.

Educational exercise on position sizing. The same arithmetic appears in
betting markets and in trading, but this module is NOT betting or
investment advice.

Model (binary bet, decimal odds)
---------------------------------
Stake a fraction ``f`` of current bankroll on an event that

* wins with (assumed known) probability ``p`` and pays net odds
  ``b = decimal_odds - 1`` per unit staked (you get ``b*f`` profit), or
* loses with probability ``q = 1 - p`` (you lose ``f``).

Expected log-growth per bet:

    g(f) = p * ln(1 + b*f) + q * ln(1 - f)

Maximising ``g`` gives the Kelly fraction

    f* = (b*p - q) / b

``f* <= 0`` means no edge: the growth-optimal stake is zero (do not bet).

Key assumption, and the whole problem in practice: ``p`` is treated as
*known*. In reality ``p`` is estimated, and estimation error is exactly
why practitioners use fractional Kelly (half, quarter). See
:func:`estimation_error_table`.

Monte Carlo paths use a small seeded RNG (mulberry32) implemented
identically in ``docs/app.js``, so the website and this module produce
the same paths for the same inputs and seed. Pure standard library.
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
from dataclasses import asdict, dataclass
from pathlib import Path

MASK32 = 0xFFFFFFFF


# ---------------------------------------------------------------- RNG
class Mulberry32:
    """mulberry32 PRNG, identical implementation in docs/app.js."""

    def __init__(self, seed: int = 42) -> None:
        self.state = seed & MASK32

    def random(self) -> float:
        self.state = (self.state + 0x6D2B79F5) & MASK32
        t = self.state
        t = ((t ^ (t >> 15)) * (t | 1)) & MASK32
        t ^= (t + (((t ^ (t >> 7)) * (t | 61)) & MASK32)) & MASK32
        return ((t ^ (t >> 14)) & MASK32) / 4294967296.0


# ---------------------------------------------------------------- core math
def _validate(p: float, decimal_odds: float) -> None:
    if not 0.0 < p < 1.0:
        raise ValueError(f"p must be in (0, 1), got {p}")
    if decimal_odds <= 1.0:
        raise ValueError(f"decimal_odds must be > 1, got {decimal_odds}")


def implied_probability(decimal_odds: float) -> float:
    """Break-even win probability implied by decimal odds: 1 / odds."""
    if decimal_odds <= 1.0:
        raise ValueError(f"decimal_odds must be > 1, got {decimal_odds}")
    return 1.0 / decimal_odds


def edge(p: float, decimal_odds: float) -> float:
    """Expected profit per unit staked: p * odds - 1."""
    _validate(p, decimal_odds)
    return p * decimal_odds - 1.0


def kelly_fraction_raw(p: float, decimal_odds: float) -> float:
    """Signed Kelly fraction f* = (b*p - q)/b. Negative means no edge."""
    _validate(p, decimal_odds)
    b = decimal_odds - 1.0
    return (b * p - (1.0 - p)) / b


def kelly_fraction(p: float, decimal_odds: float) -> float:
    """Recommended Kelly fraction: raw f* floored at 0 (never bet a
    negative-edge event; this model does not take the other side)."""
    return max(0.0, kelly_fraction_raw(p, decimal_odds))


def fractional_kelly(p: float, decimal_odds: float, multiplier: float) -> float:
    """Fraction actually staked: multiplier * f* (0.5 = half Kelly)."""
    if multiplier < 0:
        raise ValueError(f"multiplier must be >= 0, got {multiplier}")
    return multiplier * kelly_fraction(p, decimal_odds)


def growth_rate(f: float, p: float, decimal_odds: float) -> float:
    """Expected log-growth per bet g(f) = p ln(1+b f) + q ln(1-f).

    Defined for 0 <= f < 1. Returns -inf at f >= 1 (a single loss wipes
    out the bankroll). g(0) = 0.
    """
    _validate(p, decimal_odds)
    if f < 0:
        raise ValueError(f"f must be >= 0, got {f}")
    if f >= 1.0:
        return -math.inf
    b = decimal_odds - 1.0
    return p * math.log1p(b * f) + (1.0 - p) * math.log1p(-f)


def expected_bankroll_multiplier(f: float, p: float, decimal_odds: float,
                                 n_bets: int) -> float:
    """E[bankroll after n bets] / initial = (1 + f * edge)^n.

    Note this is the *mean*, dominated by rare lucky paths; the typical
    (median) path grows like exp(n * g(f)). The gap between the two is
    the central lesson of Kelly sizing.
    """
    _validate(p, decimal_odds)
    return (1.0 + f * edge(p, decimal_odds)) ** n_bets


def typical_bankroll_multiplier(f: float, p: float, decimal_odds: float,
                                n_bets: int) -> float:
    """Median-path approximation exp(n * g(f))."""
    return math.exp(n_bets * growth_rate(f, p, decimal_odds))


# ---------------------------------------------------------------- Monte Carlo
@dataclass
class SimulationResult:
    p: float
    decimal_odds: float
    fraction: float            # fraction of bankroll staked each bet
    bankroll: float
    n_bets: int
    n_paths: int
    seed: int
    ruin_threshold: float      # ruin = bankroll ever <= threshold * initial
    median_final: float
    mean_final: float
    p5_final: float
    p95_final: float
    prob_profit: float         # P(final > initial)
    ruin_probability: float    # P(ever <= ruin_threshold * initial)
    median_max_drawdown: float  # median of per-path max peak-to-trough DD


def simulate(p: float, decimal_odds: float, fraction: float,
             bankroll: float = 1000.0, n_bets: int = 250,
             n_paths: int = 1000, seed: int = 42,
             ruin_threshold: float = 0.10,
             keep_paths: int = 0) -> tuple[SimulationResult, list[list[float]]]:
    """Simulate proportional-staking bankroll paths.

    Proportional staking never reaches exactly zero, so "ruin" is defined
    practically: bankroll at any point <= ``ruin_threshold`` x initial
    (default 10%, i.e. a 90% loss from the start). Drawdown is measured
    peak-to-trough within each path.

    Returns (summary, first ``keep_paths`` paths including the start).
    """
    _validate(p, decimal_odds)
    if not 0.0 <= fraction < 1.0:
        raise ValueError(f"fraction must be in [0, 1), got {fraction}")
    if bankroll <= 0 or n_bets < 1 or n_paths < 1:
        raise ValueError("bankroll, n_bets and n_paths must be positive")

    b = decimal_odds - 1.0
    win_mult = 1.0 + b * fraction
    lose_mult = 1.0 - fraction
    ruin_level = ruin_threshold * bankroll
    rng = Mulberry32(seed)

    finals: list[float] = []
    max_dds: list[float] = []
    ruined = 0
    kept: list[list[float]] = []

    for i in range(n_paths):
        bal = bankroll
        peak = bankroll
        max_dd = 0.0
        hit_ruin = False
        path = [bal] if i < keep_paths else None
        for _ in range(n_bets):
            bal *= win_mult if rng.random() < p else lose_mult
            if bal > peak:
                peak = bal
            dd = 1.0 - bal / peak
            if dd > max_dd:
                max_dd = dd
            if bal <= ruin_level:
                hit_ruin = True
            if path is not None:
                path.append(bal)
        finals.append(bal)
        max_dds.append(max_dd)
        ruined += hit_ruin
        if path is not None:
            kept.append(path)

    finals_sorted = sorted(finals)

    def pct(q: float) -> float:
        idx = min(n_paths - 1, max(0, int(q * n_paths)))
        return finals_sorted[idx]

    result = SimulationResult(
        p=p, decimal_odds=decimal_odds, fraction=fraction,
        bankroll=bankroll, n_bets=n_bets, n_paths=n_paths, seed=seed,
        ruin_threshold=ruin_threshold,
        median_final=statistics.median(finals),
        mean_final=statistics.fmean(finals),
        p5_final=pct(0.05), p95_final=pct(0.95),
        prob_profit=sum(1 for x in finals if x > bankroll) / n_paths,
        ruin_probability=ruined / n_paths,
        median_max_drawdown=statistics.median(max_dds),
    )
    return result, kept


def estimation_error_table(p_assumed: float, decimal_odds: float,
                           deltas: tuple[float, ...] = (0.0, -0.01, -0.02,
                                                         -0.03, -0.05)
                           ) -> list[dict]:
    """What happens if you size with p_assumed but the true p is lower?

    You stake full Kelly for ``p_assumed``; the true growth rate is then
    evaluated at ``p_assumed + delta``. Overestimating p is far more
    costly than underestimating it, the argument for fractional Kelly.
    """
    f = kelly_fraction(p_assumed, decimal_odds)
    rows = []
    for d in deltas:
        p_true = p_assumed + d
        rows.append({
            "p_assumed": p_assumed,
            "p_true": round(p_true, 6),
            "fraction_staked": f,
            "true_edge": edge(p_true, decimal_odds),
            "true_growth_rate": growth_rate(f, p_true, decimal_odds),
            "optimal_fraction_at_true_p": kelly_fraction(p_true, decimal_odds),
        })
    return rows


# ---------------------------------------------------------------- export / CLI
def build_grid(p: float = 0.55, decimal_odds: float = 2.0,
               n_bets: int = 250, n_paths: int = 1000,
               seed: int = 42) -> dict:
    """Precomputed grid for docs/data/kelly.json (stated assumptions)."""
    f_star = kelly_fraction(p, decimal_odds)
    rows = []
    for k in range(0, 17):                      # multiplier 0 .. 2 step 1/8
        mult = k / 8.0
        f = mult * f_star
        sim, _ = simulate(p, decimal_odds, f, n_bets=n_bets,
                          n_paths=n_paths, seed=seed)
        rows.append({
            "multiplier": mult,
            "fraction": f,
            "growth_rate_per_bet": growth_rate(f, p, decimal_odds),
            "ruin_probability": sim.ruin_probability,
            "median_final_per_1000": sim.median_final,
            "median_max_drawdown": sim.median_max_drawdown,
        })
    return {
        "assumptions": {
            "p_win": p, "decimal_odds": decimal_odds,
            "kelly_fraction": f_star, "n_bets": n_bets,
            "n_paths": n_paths, "seed": seed, "bankroll": 1000.0,
            "ruin_definition": "bankroll ever <= 10% of initial",
            "note": "Pure math under stated assumptions; p assumed known. "
                    "Education only, not betting or investment advice.",
        },
        "grid": rows,
        "estimation_error": estimation_error_table(p, decimal_odds),
    }


SCENARIOS = [
    # (label, p, decimal_odds)
    ("Ventaja clara (p=55%, cuota 2.00)", 0.55, 2.00),
    ("Ventaja pequeña (p=52%, cuota 2.00)", 0.52, 2.00),
    ("Favorito (p=65%, cuota 1.70)", 0.65, 1.70),
    ("Sin ventaja (p=50%, cuota 2.00)", 0.50, 2.00),
    ("Ventaja negativa (p=48%, cuota 2.00)", 0.48, 2.00),
]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Kelly criterion simulator (education only, "
                    "not betting or investment advice).")
    ap.add_argument("--bankroll", type=float, default=1000.0)
    ap.add_argument("--bets", type=int, default=250)
    ap.add_argument("--paths", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--export", type=Path, default=None,
                    help="write precomputed grid JSON to this path")
    args = ap.parse_args(argv)

    print("Kelly criterion, escenarios (p supuesta conocida; "
          "ejercicio educativo, no es consejo de apuesta ni de inversión)\n")
    header = (f"{'Escenario':<42} {'implícita':>9} {'edge':>7} {'f*':>7} "
              f"{'stake ½K':>9} {'g(f*)':>9} {'mediana ½K':>11} {'ruina ½K':>9}")
    print(header)
    print("-" * len(header))
    for label, p, odds in SCENARIOS:
        f_star = kelly_fraction(p, odds)
        half = 0.5 * f_star
        sim, _ = simulate(p, odds, half, bankroll=args.bankroll,
                          n_bets=args.bets, n_paths=args.paths,
                          seed=args.seed)
        print(f"{label:<42} {implied_probability(odds):>9.1%} "
              f"{edge(p, odds):>7.1%} {f_star:>7.1%} "
              f"{half * args.bankroll:>9.2f} "
              f"{growth_rate(f_star, p, odds):>9.5f} "
              f"{sim.median_final:>11.2f} {sim.ruin_probability:>9.1%}")
    print(f"\nMediana/ruina: Monte Carlo, {args.paths} trayectorias x "
          f"{args.bets} apuestas, bankroll inicial {args.bankroll:.0f}, "
          f"seed {args.seed}, medio Kelly. Ruina = caer a <=10% del inicial.")

    print("\nError de estimación: apuestas Kelly completo creyendo p=55% "
          "(cuota 2.00), pero la p real es menor:")
    for row in estimation_error_table(0.55, 2.0):
        print(f"  p real {row['p_true']:.0%}: edge real "
              f"{row['true_edge']:+.1%}, g real "
              f"{row['true_growth_rate']:+.5f}/apuesta, "
              f"f* óptima habría sido "
              f"{row['optimal_fraction_at_true_p']:.1%}")

    if args.export:
        data = build_grid(n_bets=args.bets, n_paths=args.paths,
                          seed=args.seed)
        args.export.parent.mkdir(parents=True, exist_ok=True)
        args.export.write_text(json.dumps(data, indent=2) + "\n",
                               encoding="utf-8")
        print(f"\nGrid exportado a {args.export}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
