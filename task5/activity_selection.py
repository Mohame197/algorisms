"""
Activity Selection - Greedy Algorithm
=====================================
Course  : CS314 - Analysis of Algorithms
Lecture : 4 - Greedy Algorithms

Problem
-------
One lecture hall and n lecture requests. Each request has a start hour and a
finish hour. Choose the LARGEST number of lectures that do not overlap.

Greedy rule
-----------
Sort the lectures by finish time. Take the first one, then walk down the list
and take every lecture that starts at or after the finish of the last lecture
we took. Skip the rest. A decision is never undone.

Pseudocode (from the lecture)
-----------------------------
GREEDY-ACTIVITY-SELECTOR(s, f, n)
1  sort lectures by finish time f
2  A = {a1}; last = f[1]
3  for i = 2 to n
4      if s[i] >= last
5          A = A + {ai}
6          last = f[i]
7  return A

Complexity
----------
Sorting     : O(n log n)
One scan    : O(n)
Total       : O(n log n)   (best, average and worst case)
Extra memory: O(n) for the sorted list and the answer
"""

from itertools import combinations
import random
from typing import List, NamedTuple


class Activity(NamedTuple):
    id: str       # e.g. "a1"
    name: str     # e.g. "Algorithms"
    start: int
    finish: int


def activity_selection(activities: List[Activity], trace: bool = False) -> List[Activity]:
    """Return the largest set of non-overlapping activities (greedy).

    If trace is True, print the decision taken for every activity,
    in the same format as the hands-on slides.
    """
    for a in activities:
        if a.start < 0 or a.start >= a.finish:
            raise ValueError(f"Invalid activity {a.id}: need 0 <= start < finish")

    if not activities:
        return []

    # Line 1: sort by finish time. Python's sort is stable, so activities with
    # the same finish time keep their original order.
    ordered = sorted(activities, key=lambda a: a.finish)

    selected: List[Activity] = []
    last_finish = 0  # nothing is kept yet (hours start at 0)

    # Lines 2-6: the first activity is always taken, then one pass over the rest.
    for a in ordered:
        if a.start >= last_finish:
            selected.append(a)
            if trace:
                print(f"{a.id}: {a.start} >= {last_finish} -> take (last = {a.finish})")
            last_finish = a.finish
        elif trace:
            print(f"{a.id}: {a.start} < {last_finish} -> skip")

    return selected


# ---------------------------------------------------------------------------
# Self-check: compare the greedy answer with brute force on random inputs.
# ---------------------------------------------------------------------------
def _no_overlap(chosen) -> bool:
    chosen = sorted(chosen, key=lambda a: a.start)
    return all(chosen[i].finish <= chosen[i + 1].start for i in range(len(chosen) - 1))


def _brute_force_size(activities: List[Activity]) -> int:
    """Try every subset, from the biggest size down, and return the best size."""
    for size in range(len(activities), 0, -1):
        for subset in combinations(activities, size):
            if _no_overlap(subset):
                return size
    return 0


def self_check(rounds: int = 300) -> None:
    random.seed(314)
    for _ in range(rounds):
        n = random.randint(1, 9)
        acts = []
        for i in range(n):
            s = random.randint(0, 20)
            f = s + random.randint(1, 8)
            acts.append(Activity(f"a{i + 1}", f"Lecture {i + 1}", s, f))

        result = activity_selection(acts)
        assert _no_overlap(result), "chosen lectures overlap!"
        assert len(result) == _brute_force_size(acts), "greedy is not optimal!"
    print(f"Self-check passed: greedy matched brute force on {rounds} random inputs.")


# ---------------------------------------------------------------------------
# Main: the lecture-hall example from the slides.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    lectures = [
        Activity("a1", "Algorithms",       8, 10),
        Activity("a2", "Databases",        9, 11),
        Activity("a3", "Operating Sys.",  10, 12),
        Activity("a4", "AI",              11, 13),
        Activity("a5", "Security",        12, 14),
        Activity("a6", "Networks",         9, 14),
        Activity("a7", "ML",              13, 16),
        Activity("a8", "Compilers",       14, 16),
    ]

    print("Requests (start-finish):")
    for a in lectures:
        print(f"  {a.id} {a.name:<15} {a.start:>2}-{a.finish}")

    print("\nTrace (earliest finish first):")
    answer = activity_selection(lectures, trace=True)

    print(f"\nAnswer: {len(answer)} lectures")
    for a in answer:
        print(f"  {a.id} {a.name:<15} {a.start:>2}-{a.finish}")

    print()
    self_check()
