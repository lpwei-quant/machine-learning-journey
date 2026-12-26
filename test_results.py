import unittest
from check_results import LABELS, TARGET, UTIL, aggregate, describe, read, digits


class TestAudit(unittest.TestCase):
    def test_closed_upper_limits(self):
        rows = [{UTIL: x, TARGET: x > 1} for x in [0, 1, 1.1, 10, 10.1, 1000, 1001]]
        counts = aggregate(rows)
        self.assertEqual([counts[k]["rows"] for k in LABELS], [2, 2, 2, 1])

    def test_invalid_observation(self):
        for ratio, target in [(-1, 0), ("nan", 1), (0, 2), ("", 1)]:
            with self.assertRaises(ValueError):
                aggregate([{UTIL: ratio, TARGET: target}])

    def test_published_snapshot(self):
        groups = read("utilization-bands.json")
        ref = read("credit-risk.json")
        self.assertEqual(describe(groups, ref)[2], 8789/146679)
        groups[">1000"]["positives"] += 1
        with self.assertRaises(ValueError):
            describe(groups, ref)

    def test_digits(self):
        digits()
