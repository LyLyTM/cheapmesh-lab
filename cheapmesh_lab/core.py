"""Exact-arithmetic audit of the SLMesh abstract (arXiv:2612.45058).

Abstract-only: this module does not reimplement SLMesh, any classifier,
or any language model.  Reported decimals are treated as exact Fractions
unless a function explicitly models rounding.
"""
from fractions import Fraction
import math

# Pre-specified mesh reward gains over the cheap classifier, three tasks.
GAINS = (Fraction(10, 10000), Fraction(-2, 10000), Fraction(0))
REPAIR_RANGE = (Fraction(32, 100), Fraction(44, 100))  # of classifier errors
BANKING_BASE = Fraction(746, 1000)
BANKING_SHORTLIST_7B = Fraction(788, 1000)
BANKING_RETRIEVAL = Fraction(790, 1000)
CVE_TFIDF = Fraction(622, 1000)
CVE_RUNNERS = (Fraction(579, 1000), Fraction(533, 1000))
FORCED_STRONG = (Fraction(44, 1000), Fraction(8, 1000))  # 4.4%, 0.8%
DEV_CVES = 800
SHORTLIST_SIZE = 5
FEW_LABELS = 300


def gain_summary():
    return {
        "sum": sum(GAINS, Fraction(0)),
        "mean": sum(GAINS, Fraction(0)) / len(GAINS),
        "spread": max(GAINS) - min(GAINS),
        "positive_over_negative_magnitude": GAINS[0] / abs(GAINS[1]),
        "positive_tasks": sum(1 for g in GAINS if g > 0),
    }


def rounding_interval(value: Fraction, places: int):
    """Half-open interval of true values rounding to `value` at `places` dp."""
    half = Fraction(1, 2 * 10 ** places)
    return (value - half, value + half)


def oracle_gain(classifier_error: Fraction, repair: Fraction) -> Fraction:
    """Toy: oracle escalates exactly the errors the large model repairs."""
    return classifier_error * repair


def unrepaired_range():
    lo, hi = REPAIR_RANGE
    return (1 - hi, 1 - lo)


def error_cut(base: Fraction, new: Fraction) -> Fraction:
    """Fraction of the base error removed moving base -> new accuracy."""
    return (new - base) / (1 - base)


def calls_per_extra_correct(gain: Fraction) -> Fraction:
    """Items processed per extra correct answer at the given gain."""
    return Fraction(1, 1) / gain


def forced_ratio() -> Fraction:
    return FORCED_STRONG[0] / FORCED_STRONG[1]


def wilson(p: float, n: int, z: float = 1.959963984540054):
    """Toy iid Wilson interval; abstract gives no n for most accuracies."""
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return (centre - half, centre + half)
