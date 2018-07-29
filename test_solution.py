import unittest

from solution import RandomizedSet


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        items = RandomizedSet()
        self.assertTrue(items.insert(1))
        self.assertFalse(items.insert(1))
        items.insert(2)
        self.assertTrue(items.remove(1))
        self.assertEqual(items.get_random(), 2)

    def test_case_2(self):
        items = RandomizedSet()
        self.assertFalse(items.remove(9))
        with self.assertRaises(IndexError):
            items.get_random()


if __name__ == "__main__":
    unittest.main()
