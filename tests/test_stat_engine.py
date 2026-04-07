import unittest
from src.stat_engine import StatEngine

class TestStatEngine(unittest.TestCase):
    def test_mean(self):
        engine = StatEngine([1, 2, 3])
        self.assertEqual(engine.get_mean(), 2)

    def test_median_odd(self):
        engine = StatEngine([1, 3, 2])
        self.assertEqual(engine.get_median(), 2)

    def test_median_even(self):
        engine = StatEngine([1, 2, 3, 4])
        self.assertEqual(engine.get_median(), 2.5)

    def test_mode_unique(self):
        engine = StatEngine([1, 2, 3])
        self.assertEqual(engine.get_mode(), "All values are unique; no mode.")

    def test_mode_multimodal(self):
        engine = StatEngine([1, 1, 2, 2, 3])
        self.assertEqual(set(engine.get_mode()), {1, 2})

    def test_variance_population(self):
        engine = StatEngine([1, 2, 3])
        # population variance = 2/3 ≈ 0.6667
        self.assertAlmostEqual(engine.get_variance(is_sample=False), 0.6667, places=4)

    def test_variance_sample(self):
        engine = StatEngine([1, 2, 3])
        # sample variance = 1.0
        self.assertAlmostEqual(engine.get_variance(is_sample=True), 1.0, places=4)

    def test_standard_deviation(self):
        engine = StatEngine([1, 2, 3])
        # sample std dev ≈ 1.0
        self.assertAlmostEqual(engine.get_standard_deviation(), 1.0, places=4)

    def test_outliers(self):
        engine = StatEngine([10, 12, 12, 13, 100])
        # lower threshold so 100 is flagged
        self.assertIn(100, engine.get_outliers(threshold=1))

    def test_empty_data(self):
        with self.assertRaises(ValueError):
            StatEngine([])

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            StatEngine([1, "two", 3])

if __name__ == "__main__":
    unittest.main()
