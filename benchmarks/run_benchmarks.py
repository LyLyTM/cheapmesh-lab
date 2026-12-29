"""Print exact-arithmetic tables for the SLMesh abstract audit."""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from cheapmesh_lab.core import (  # noqa: E402
    BANKING_BASE, BANKING_RETRIEVAL, BANKING_SHORTLIST_7B, CVE_RUNNERS,
    CVE_TFIDF, error_cut, gain_summary, oracle_gain, wilson,
)


def pct(fr):
    return f"{float(fr) * 100:.4f}%"


print("== Pre-specified mesh reward gains ==")
s = gain_summary()
print(f"sum={s['sum']} mean={s['mean']} (~{float(s['mean']):.6f}) "
      f"spread={s['spread']} positive_tasks={s['positive_tasks']}/3")

print("\n== Toy oracle gain = classifier error x repair rate ==")
for err in (Fraction(5, 100), Fraction(10, 100), Fraction(25, 100)):
    row = [oracle_gain(err, r) for r in (Fraction(32, 100), Fraction(44, 100))]
    print(f"error {pct(err)}: gain {pct(row[0])} .. {pct(row[1])}")

print("\n== Banking ==")
for name, acc in (("base", BANKING_BASE), ("shortlist5+7B", BANKING_SHORTLIST_7B),
                  ("retrieval", BANKING_RETRIEVAL)):
    print(f"{name}: acc={acc} error_cut_vs_base={pct(error_cut(BANKING_BASE, acc))}")

print("\n== New CVEs ==")
for name, acc in (("tfidf-shortlist", CVE_TFIDF),
                  ("runner1", CVE_RUNNERS[0]), ("runner2", CVE_RUNNERS[1])):
    print(f"{name}: acc={acc}")

print("\n== Toy Wilson 95% (iid; abstract gives no n) ==")
for n in (200, 500, 1000, 5000):
    lo, hi = wilson(0.788, n)
    lo2, hi2 = wilson(0.790, n)
    print(f"n={n}: 0.788 [{lo:.4f},{hi:.4f}]  0.790 [{lo2:.4f},{hi2:.4f}]")
