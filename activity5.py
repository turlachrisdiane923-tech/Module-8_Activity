# Activity 5: Merge k sorted arrays
# Uses the min-heap from Activity 1, storing (value, source array index) pairs.

import random
from activity1 import MinHeap


def merge_sorted(arrays):
    heap = MinHeap()
    position = [0] * len(arrays)        # next index to take from each array

    # 1. Put the first element of each array into the heap
    for a in range(len(arrays)):
        if len(arrays[a]) > 0:
            heap.insert((arrays[a][0], a))

    # 2. Extract the minimum, output it, push the next one from the same array
    result = []
    while heap.size() > 0:
        value, a = heap.extract()
        result.append(value)
        position[a] += 1
        if position[a] < len(arrays[a]):
            heap.insert((arrays[a][position[a]], a))
    return result


def is_sorted(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True


def test(name, arrays):
    result = merge_sorted(arrays)
    print(name, "->", arrays)
    print("   merged:", result, "| Fully sorted:", is_sorted(result))


if __name__ == "__main__":
    test("Three arrays", [[1, 5, 9], [2, 6], [0, 12, 15, 20]])
    test("Empty", [[], [], []])
    test("Single element", [[4], [], []])
    test("Duplicates", [[1, 3, 3], [3, 5], [1, 1, 3, 7]])
    test("Random", [sorted(random.randint(1, 50) for _ in range(5)),
                    sorted(random.randint(1, 50) for _ in range(8)),
                    sorted(random.randint(1, 50) for _ in range(3))])
