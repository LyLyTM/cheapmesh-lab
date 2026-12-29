import unittest
from fractions import Fraction

from cheapmesh_lab.core import (
    BANKING_BASE, BANKING_RETRIEVAL, BANKING_SHORTLIST_7B, CVE_RUNNERS,
    CVE_TFIDF, DEV_CVES, FORCED_STRONG, calls_per_extra_correct, error_cut,
    forced_ratio, gain_summary, oracle_gain, rounding_interval,
    unrepaired_range, wilson,
)


class TestGains(unittest.TestCase):
    def test_sum_and_mean(self):
        s = gain_summary()
        self.assertEqual(s["sum"], Fraction(8, 10000))
        self.assertEqual(s["mean"], Fraction(1, 3750))

    def test_spread_and_ratio(self):
        s = gain_summary()
        self.assertEqual(s["spread"], Fraction(12, 10000))
        self.assertEqual(s["positive_over_negative_magnitude"], 5)
        self.assertEqual(s["positive_tasks"], 1)

    def test_rounding_intervals(self):
        lo, hi = rounding_interval(Fraction(10, 10000), 4)
        self.assertEqual((lo, hi), (Fraction(95, 100000), Fraction(105, 100000)))
        # Retrieval 0.790 vs shortlist+7B 0.788: intervals disjoint at 3dp.
        _, hi_short = rounding_interval(BANKING_SHORTLIST_7B, 3)
        lo_retr, _ = rounding_interval(BANKING_RETRIEVAL, 3)
        self.assertLessEqual(hi_short, lo_retr)
        self.assertEqual(lo_retr - hi_short, Fraction(1, 1000))


class TestOracle(unittest.TestCase):
    def test_unrepaired(self):
        self.assertEqual(unrepaired_range(), (Fraction(56, 100), Fraction(68, 100)))

    def test_oracle_toy(self):
        self.assertEqual(oracle_gain(Fraction(10, 100), Fraction(32, 100)),
                         Fraction(32, 1000))
        self.assertEqual(oracle_gain(Fraction(25, 100), Fraction(44, 100)),
                         Fraction(11, 100))


class TestBanking(unittest.TestCase):
    def test_gain_and_error_cut(self):
        gain = BANKING_SHORTLIST_7B - BANKING_BASE
        self.assertEqual(gain, Fraction(42, 1000))
        self.assertEqual(error_cut(BANKING_BASE, BANKING_SHORTLIST_7B),
                         Fraction(21, 127))

    def test_retrieval_edge(self):
        self.assertEqual(BANKING_RETRIEVAL - BANKING_SHORTLIST_7B,
                         Fraction(2, 1000))
        # Retrieval error is 1/106 lower than shortlist+7B error, relatively.
        err_s = 1 - BANKING_SHORTLIST_7B
        err_r = 1 - BANKING_RETRIEVAL
        self.assertEqual((err_s - err_r) / err_s, Fraction(1, 106))

    def test_calls_per_extra_correct(self):
        self.assertEqual(calls_per_extra_correct(Fraction(42, 1000)),
                         Fraction(500, 21))
        self.assertEqual(calls_per_extra_correct(Fraction(44, 1000)),
                         Fraction(250, 11))


class TestCve(unittest.TestCase):
    def test_tfidf_gaps(self):
        self.assertEqual(CVE_TFIDF - CVE_RUNNERS[0], Fraction(43, 1000))
        self.assertEqual(CVE_TFIDF - CVE_RUNNERS[1], Fraction(89, 1000))
        self.assertEqual(CVE_RUNNERS[0] - CVE_RUNNERS[1], Fraction(46, 1000))

    def test_error_cuts(self):
        self.assertEqual(error_cut(CVE_RUNNERS[0], CVE_TFIDF), Fraction(43, 421))
        self.assertEqual(error_cut(CVE_RUNNERS[1], CVE_TFIDF), Fraction(89, 467))

    def test_dev_resolution(self):
        self.assertEqual(Fraction(1, DEV_CVES), Fraction(125, 100000))


class TestForced(unittest.TestCase):
    def test_ratio_and_diff(self):
        self.assertEqual(forced_ratio(), Fraction(11, 2))
        self.assertEqual(FORCED_STRONG[0] - FORCED_STRONG[1], Fraction(36, 1000))


class TestWilsonToy(unittest.TestCase):
    def test_banking_toy_n500_overlaps(self):
        lo1, hi1 = wilson(0.788, 500)
        lo2, hi2 = wilson(0.790, 500)
        self.assertLess(lo1, hi2)
        self.assertLess(lo2, hi1)


if __name__ == "__main__":
    unittest.main()
