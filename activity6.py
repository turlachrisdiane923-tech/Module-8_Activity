# Activity 6: Priority scheduler (stretch)
# Uses the max-heap from Activity 2 as the priority queue.
# Each job is stored as (priority, -arrival, name):
#   - higher priority number = released first
#   - if two jobs have the same priority, the one that arrived first goes first

import random
from activity2 import MaxHeap


def run_scheduler(jobs):
    """jobs is a list of (name, priority). Returns the release order."""
    queue = MaxHeap()
    for arrival in range(len(jobs)):
        name, priority = jobs[arrival]
        queue.insert((priority, -arrival, name))

    release_order = []
    step = 1
    while queue.size() > 0:
        priority, _, name = queue.extract()     # highest priority job
        print(f"   Step {step}: released {name} (priority {priority})")
        release_order.append(name)
        step += 1
    return release_order


def test(name, jobs):
    print(name, "->", jobs)
    order = run_scheduler(jobs)
    print("   Release order:", order)
    print()


if __name__ == "__main__":
    test("Example", [("Print report", 2), ("Virus scan", 5),
                     ("Save file", 4), ("Play music", 1)])
    test("Empty", [])
    test("Single job", [("Backup", 3)])
    test("Duplicate priorities", [("Job A", 2), ("Job B", 5),
                                  ("Job C", 2), ("Job D", 5)])
    test("Random", [("Job " + str(i), random.randint(1, 10)) for i in range(1, 9)])
