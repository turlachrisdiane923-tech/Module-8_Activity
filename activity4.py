# Activity 4: Kth largest (using a min-heap of size k from Activity 1)

import random
from activity1 import MinHeap


def kth_largest(nums, k):
    if k < 1 or k > len(nums):
        return None                     # no kth largest exists

    heap = MinHeap()
    for x in nums:
        if heap.size() < k:
            heap.insert(x)              # heap not full yet
        elif x > heap.peek():
            heap.extract()              # remove the smallest
            heap.insert(x)              # keep the bigger number
    return heap.peek()                  # smallest of the k largest


def by_sorting(nums, k):
    """Check answer: sort the full list from largest to smallest."""
    if k < 1 or k > len(nums):
        return None
    return sorted(nums, reverse=True)[k - 1]


def test(name, nums, k):
    answer = kth_largest(nums, k)
    check = by_sorting(nums, k)
    print(name, "->", nums, "k =", k, "| heap:", answer, "| sorting:", check,
          "| Correct:", answer == check)


if __name__ == "__main__":
    test("Module example", [7, 2, 9, 4, 15, 6], 3)
    test("Empty", [], 1)
    test("Single element", [5], 1)
    test("Duplicates", [5, 5, 3, 5, 1], 2)
    test("Random", [random.randint(1, 100) for _ in range(20)], 4)
