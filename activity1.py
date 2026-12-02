# Activity 1: Min-heap
# Array-based min-heap with insert, peek, extract, and size.

import random


class MinHeap:
    def __init__(self):
        self.h = []

    def size(self):
        return len(self.h)

    def peek(self):
        if len(self.h) == 0:
            return None                 # empty heap
        return self.h[0]

    def insert(self, value):
        self.h.append(value)
        i = len(self.h) - 1
        while i > 0:                    # sift up
            p = (i - 1) // 2
            if self.h[p] <= self.h[i]:
                break
            self.h[p], self.h[i] = self.h[i], self.h[p]
            i = p

    def extract(self):
        if len(self.h) == 0:
            return None                 # empty heap
        min_val = self.h[0]
        last = self.h.pop()
        if self.h:
            self.h[0] = last
            self._sift_down(0)
        return min_val

    def _sift_down(self, i):
        n = len(self.h)
        while True:
            s, l, r = i, 2 * i + 1, 2 * i + 2
            if l < n and self.h[l] < self.h[s]: s = l    # smaller child
            if r < n and self.h[r] < self.h[s]: s = r
            if s == i:
                break
            self.h[i], self.h[s] = self.h[s], self.h[i]
            i = s


def extract_all(heap):
    """Extract every element and return them in a list."""
    result = []
    while heap.size() > 0:
        result.append(heap.extract())
    return result


if __name__ == "__main__":
    # Main test from the activity
    heap = MinHeap()
    for x in [5, 9, 11, 14, 19, 17, 18, 13]:
        heap.insert(x)
    print("Size:", heap.size())
    print("Peek:", heap.peek())
    result = extract_all(heap)
    print("Extract order:", result)
    print("Correct:", result == [5, 9, 11, 13, 14, 17, 18, 19])
    print()

    # Test 1: empty structure
    heap = MinHeap()
    print("Empty -> size:", heap.size(), "peek:", heap.peek(), "extract:", heap.extract())

    # Test 2: single element
    heap = MinHeap()
    heap.insert(7)
    print("Single -> peek:", heap.peek(), "extract:", heap.extract(), "size after:", heap.size())

    # Test 3: duplicates
    heap = MinHeap()
    for x in [4, 2, 4, 2, 4]:
        heap.insert(x)
    result = extract_all(heap)
    print("Duplicates ->", result, "Correct:", result == [2, 2, 4, 4, 4])

    # Test 4: longer random sequence
    nums = [random.randint(1, 100) for _ in range(20)]
    heap = MinHeap()
    for x in nums:
        heap.insert(x)
    result = extract_all(heap)
    print("Random ->", result, "Correct:", result == sorted(nums))
