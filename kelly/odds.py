"""Implied probability & overround, reading a price as a probability.

Educational only, not betting advice. Pure math on stated odds; no data.

For decimal odds o_i on mutually exclusive, exhaustive outcomes, the
implied probability is 1/o_i. A bookmaker's implied probabilities sum to
more than 1; the excess is the overround (the margin):

    overround = sum(1/o_i) - 1

Removing the margin to get "fair" probabilities requires a convention.
This module implements the proportional method (divide each implied
probability by their sum) and documents its limits: it assumes the margin
is spread proportionally, which is known to be false in practice
(favourite-longshot bias, longshots carry proportionally more margin).
Shin's method and the power method are alternatives, noted as future work.
"""

from __future__ import annotations


def _validate(odds: list[float]) -> None:
    if len(odds) < 2:
        raise ValueError("need at least two outcomes")
    if any(o <= 1.0 for o in odds):
        raise ValueError(f"all decimal odds must be > 1, got {odds}")


def implied_probabilities(odds: list[float]) -> list[float]:
    """1/odds for each outcome (sums to 1 + overround)."""
    _validate(odds)
    return [1.0 / o for o in odds]


def overround(odds: list[float]) -> float:
    """sum(1/o_i) - 1. Zero for a fair book, positive with margin."""
    return sum(implied_probabilities(odds)) - 1.0


def bookmaker_margin(odds: list[float]) -> float:
    """Expected hold per unit staked across the book if stakes arrive in
    proportion to implied probabilities: overround / (1 + overround)."""
    ov = overround(odds)
    return ov / (1.0 + ov)


def fair_probabilities_proportional(odds: list[float]) -> list[float]:
    """Margin removed proportionally; sums to 1. A convention, not truth
    (see module docstring on favourite-longshot bias)."""
    implied = implied_probabilities(odds)
    total = sum(implied)
    return [p / total for p in implied]


def fair_odds(odds: list[float]) -> list[float]:
    """Decimal odds corresponding to the proportional fair probabilities."""
    return [1.0 / p for p in fair_probabilities_proportional(odds)]
