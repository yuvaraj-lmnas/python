from __future__ import annotations

from typing import Sequence, Tuple


def max_overlap_time(entries: Sequence[int], exits: Sequence[int]) -> Tuple[int, int]:
    """Return the maximum number of overlapping intervals and the earliest time it occurs.

    An entry and exit at the same time counts as the entry happening before the exit.
    """

    if len(entries) != len(exits):
        raise ValueError("Entry and Exit arrays must have the same length")

    events: list[tuple[int, int]] = []
    for t in entries:
        events.append((t, 1))
    for t in exits:
        events.append((t, -1))

    # Process entries before exits at the same time.
    events.sort(key=lambda item: (item[0], -item[1]))

    current = 0
    max_guests = 0
    max_time = 0

    for time, delta in events:
        current += delta
        if current > max_guests:
            max_guests = current
            max_time = time

    return max_guests, max_time


def run_examples() -> None:
	examples: list[tuple[Sequence[int], Sequence[int]]] = [
		([1, 2, 9, 5, 5], [4, 5, 12, 9, 12]),
		([3, 0, 5, 8, 6], [7, 6, 9, 10, 8]),
		([2, 3, 5, 7, 8], [4, 6, 8, 9, 10]),
	]

	for entries, exits in examples:
		max_guests, time = max_overlap_time(entries, exits)
		print(f"Entry={entries}\nExit={exits}\nOutput: {max_guests} {time}\n")


if __name__ == "__main__":
	run_examples()
