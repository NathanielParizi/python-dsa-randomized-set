# Insert Delete GetRandom O(1) in Python

Sample uniformly from stored distinct values and remove by moving the last item into the gap.

## Worked test case

```python
import unittest
from solution import RandomizedSet

class Example(unittest.TestCase):
    def test_example(self):
        items = RandomizedSet()
        self.assertTrue(items.insert(1))
        self.assertFalse(items.insert(1))
        items.insert(2)
        self.assertTrue(items.remove(1))
        self.assertEqual(items.get_random(), 2)
```

## Big O complexity

Expected amortized O(1) insert and remove, O(1) random sampling, O(n) space.

## Run the tests

```sh
python3 -m unittest -v
```
