import unittest

from menu import total


class OrderTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(total([]), 0)

    def test_multiple(self):
        self.assertEqual(total([10, 25]), 35)

    def test_negative(self):
        with self.assertRaises(ValueError):
            total([8, -2])
