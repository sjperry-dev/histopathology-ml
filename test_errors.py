import unittest
from errors import COUNTS, evaluate


class Evaluation(unittest.TestCase):
    def test_saved_output(self):
        accuracy, scores = evaluate(COUNTS)
        self.assertAlmostEqual(accuracy, 1772/2359)
        self.assertAlmostEqual(sum(s[2] for s in scores)/4, 0.6275844585046698)
        self.assertEqual(scores[-1][1], 74/377)

    def test_no_predictions(self):
        self.assertEqual(evaluate([[2, 0], [1, 0]])[1], [(2/3, 1, 0.8), (0, 0, 0)])

    def test_bad_counts(self):
        for bad in [[], [[0]], [[1, 2]], [[-1]], [[1.5]]]:
            with self.assertRaises(ValueError):
                evaluate(bad)
