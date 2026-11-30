from fractions import Fraction

import unittest

from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        """
        Test that it can sum a list of integers
        """
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

    def test_list_fractions(self):
        """
        Test that it can sum a list of fractions
        """
        data = [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5)]
        result = sum(data)
        self.assertEqual(result, 1)

if __name__ == "__main__":
    unittest.main()

# test_list_int — Passes
    # It passes [1, 2, 3] into sum function.
    # the loop adds 1 + 2 + 3 to get 6.
    # self.assertEqual(result, 6) succeeds because 6 matches 6.

# test_list_fractions — Fails
    # It passes [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5)] into the sum function.
    # Because total starts as integer 0, Python adds Fraction values onto it cleanly, giving Fraction(9, 10) (which equals 0.9, not 1).
    # self.assertEqual(result, 1) fails with an AssertionError because Fraction(9, 10) is not equal to 1.