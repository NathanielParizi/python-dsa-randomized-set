from random import choice


class RandomizedSet:
    """Sample uniformly from stored distinct values and remove by moving the last item into the gap."""
    def __init__(self):
        self.items = []
        self.positions = {}

    def insert(self, value):
        if value in self.positions:
            return False
        self.positions[value] = len(self.items)
        self.items.append(value)
        return True

    def remove(self, value):
        if value not in self.positions:
            return False
        index = self.positions.pop(value)
        last = self.items[-1]
        if index != len(self.items) - 1:
            self.items[index] = last
            self.positions[last] = index
        self.items.pop()
        return True

    def get_random(self):
        return choice(self.items)
