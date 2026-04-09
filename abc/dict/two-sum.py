from __future__ import annotations

from typing import Sequence, Tuple


def two_sum(nums: Sequence[int], target: int) -> Tuple[int, int] | None:
    """Return indices of the two numbers that add up to target.

    If no valid pair exists, returns None.
    """

    seen: dict[int, int] = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return seen[complement], index
        seen[num] = index
    return None


def run_example() -> None:
    arr = [1, 5, 3, 7]
    target = 8
    result = two_sum(arr, target)
    if result is None:
        print(f"No two numbers in {arr} add up to {target}.")
    else:
        i, j = result
        print(f"Array: {arr}")
        print(f"Target: {target}")
        print(f"Indices: [{i}, {j}]")
        print(f"Values: [{arr[i]}, {arr[j]}]")


if __name__ == "__main__":
    run_example()
