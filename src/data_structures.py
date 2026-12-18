"""Shared data structures written from scratch (no dict, set, sorted, heapq or collections).
"""

class HashTable:
    """Key-value store using separate chaining. Average O(1) get and put.

    Keys must be strings.
    """

    def __init__(self, capacity=16):
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0

    def _bucket(self, key):
        h = 0
        for ch in key:                       # polynomial rolling hash
            h = (h * 31 + ord(ch)) % 1_000_000_007
        return self.buckets[h % len(self.buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.size += 1
        if self.size > 0.75 * len(self.buckets):
            self._resize()

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            if k == key:
                return v
        return default

    def __contains__(self, key):
        return any(k == key for k, _ in self._bucket(key))

    def items(self):
        for bucket in self.buckets:
            for k, v in bucket:
                yield k, v

    def _resize(self):
        old = list(self.items())
        self.buckets = [[] for _ in range(len(self.buckets) * 2)]
        self.size = 0
        for k, v in old:
            self.put(k, v)


def merge_sort(items, key):
    """Stable O(n log n) sort, ascending by key(item)."""
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    left, right = merge_sort(items[:mid], key), merge_sort(items[mid:], key)
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(right[j]) < key(left[i]):
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    return merged + left[i:] + right[j:]


class MaxHeap:
    """Array-based binary heap; the largest (priority, value) is at index 0."""

    def __init__(self):
        self.data = []

    def push(self, priority, value):
        self.data.append((priority, value))
        i = len(self.data) - 1
        while i > 0:                                   # sift up
            parent = (i - 1) // 2
            if self.data[i][0] <= self.data[parent][0]:
                break
            self.data[i], self.data[parent] = self.data[parent], self.data[i]
            i = parent

    def pop(self):
        """Remove and return the (priority, value) with the largest priority."""
        if not self.data:
            raise IndexError("pop from an empty MaxHeap")
        top, last = self.data[0], self.data.pop()
        if self.data:
            self.data[0] = last
            i, n = 0, len(self.data)
            while True:                                # sift down
                best = i
                for child in (2 * i + 1, 2 * i + 2):
                    if child < n and self.data[child][0] > self.data[best][0]:
                        best = child
                if best == i:
                    break
                self.data[i], self.data[best] = self.data[best], self.data[i]
                i = best
        return top

    def __len__(self):
        return len(self.data)