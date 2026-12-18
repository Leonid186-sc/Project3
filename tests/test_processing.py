import unittest
from src.processing import filter_by_state, sort_by_date


class TestProcessing(unittest.TestCase):
    def test_filter_by_state(self):
        # Здесь твои тесты для filter_by_state
        result = filter_by_state(your_data)
        assertEqual(result, expected_result)
        self.assertEqual(...)

    def test_sort_by_date(self):
        # Здесь твои тесты для sort_by_date
        result = sort_by_date(your_data)
        assertEqual(result, expected_result)
        self.assertEqual(...)


if __name__ == '__main__':
    unittest.main()
