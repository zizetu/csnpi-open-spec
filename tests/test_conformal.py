import unittest
from csnpi_conformal_demo import evaluate_demo, split_conformal_quantile


class TestConformalDemo(unittest.TestCase):
    def test_quantile_monotonic(self):
        res = [0.1, 0.2, 0.3, 0.4, 0.5]
        self.assertGreaterEqual(split_conformal_quantile(res, 0.1), split_conformal_quantile(res, 0.4))

    def test_demo_coverage_and_shift_detection(self):
        summary = evaluate_demo(alpha=0.10)
        self.assertGreaterEqual(summary.in_dist_coverage, 0.85)
        self.assertLess(summary.shifted_coverage, summary.in_dist_coverage)
        self.assertGreater(summary.shifted_abstain_rate, 0.25)


if __name__ == "__main__":
    unittest.main()
