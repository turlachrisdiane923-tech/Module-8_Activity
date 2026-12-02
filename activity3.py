# Activity 3: Heap sort (using the max-heap from Activity 2)

import random
from activity2 import MaxHeap


def heap_sort(arr):
    heap = MaxHeap()
    for x in arr:                       # 1. put everything in the max-heap
        heap.insert(x)

    result = [0] * len(arr)
    for i in range(len(arr) - 1, -1, -1):
        result[i] = heap.extract()      # 2. largest goes to the last empty slot
    return result


def test(name, arr):
    result = heap_sort(arr)
    print(name, "->", arr, "sorted:", result, "Correct:", result == sorted(arr))


if __name__ == "__main__":
    test("Example", [4, 10, 3, 5, 1])
    test("Already sorted", [1, 2, 3, 4, 5])
    test("Reverse sorted", [5, 4, 3, 2, 1])
    test("Duplicates", [3, 1, 3, 2, 1, 3])
    test("Empty", [])
    test("Single element", [8])
    test("Random", [random.randint(1, 100) for _ in range(20)])
