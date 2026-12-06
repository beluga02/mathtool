import unittest

from calc.selection import statistic


class StatisticTests(unittest.TestCase):
    SAMPLE = [12, 71, 35, 80, 61, 50, 87, 11, 20]

    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_invalid_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)

    def test_all_ranks(self):
        original = [5, -1, 2, 2]
        expected = sorted(original)
        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original[:]
                result = statistic(values, k, seed=1)
                self.assertEqual(result, expected[k - 1])
                self.assertEqual(sorted(values), expected)

    def test_sample_first_middle_last(self):
        for k, expected in ((1, 11), (4, 35), (9, 87)):
            with self.subTest(k=k):
                self.assertEqual(statistic(self.SAMPLE[:], k, seed=1), expected)

    def test_single_element(self):
        self.assertEqual(statistic([7], 1), 7)

    def test_small_arrays_all_ranks_many_seeds(self):
        cases = [[2, 1], [3, 1, 2], [4, 3, 2, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1],
                 [-3, -1, -2], [0, 0, 0], [1, 1, 2, 2, 3], [-100, 100, 0, 100, -100]]
        for original in cases:
            expected = sorted(original)
            for k in range(1, len(original) + 1):
                for seed in (None, 0, 1, 2, 42):
                    with self.subTest(original=original, k=k, seed=seed):
                        values = original[:]
                        self.assertEqual(statistic(values, k, seed=seed), expected[k - 1])
                        self.assertEqual(sorted(values), expected)

    def test_all_equal_values(self):
        for k in (1, 3, 5):
            with self.subTest(k=k):
                self.assertEqual(statistic([4, 4, 4, 4, 4], k, seed=1), 4)

    def test_many_equal_values_k1(self):
        values = [3] * 5000
        self.assertEqual(statistic(values, 1, seed=1), 3)

    def test_negative_values(self):
        self.assertEqual(statistic([-5, -10, -1], 1, seed=3), -10)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_negative_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], -1)

    def test_rank_too_large(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 4)

    def test_float_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 1.5)

    def test_bool_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], True)

    def test_reproducible_with_seed(self):
        a, b = self.SAMPLE[:], self.SAMPLE[:]
        self.assertEqual(statistic(a, 5, seed=7), statistic(b, 5, seed=7))
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()