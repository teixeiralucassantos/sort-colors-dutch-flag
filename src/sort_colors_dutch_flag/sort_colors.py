"""Sorting an array containing only three distinct values (0, 1,
and 2) in place, in a single pass, built from scratch via the
Dutch national flag algorithm - three pointers partition the array
into "known 0s", "known 1s" (implicitly, the untouched middle
region), and "known 2s" regions that grow inward as the scan
proceeds, so the whole array ends up sorted without ever needing a
second pass or a general-purpose comparison sort."""

from __future__ import annotations

__all__ = ["sort_colors"]


def sort_colors(colors: list[int]) -> None:
    """Sorts `colors` in place, where every element is `0`, `1`,
    or `2`, so that all `0`s come first, then all `1`s, then all
    `2`s.

    Three pointers divide the array into four regions as the scan
    proceeds: `colors[:low]` holds only `0`s (already placed),
    `colors[low:mid]` holds only `1`s (already placed),
    `colors[mid:high+1]` is the unexamined region still being
    scanned, and `colors[high+1:]` holds only `2`s (already
    placed). At each step, `colors[mid]` is examined: a `0` is
    swapped to the front of the "known 1s" region (growing `low`
    and `mid` together, since the swapped-in value at `mid` is
    now known to be a `1`), a `1` simply advances `mid` since it is
    already in its correct region, and a `2` is swapped to the
    back of the unexamined region (growing `high` backward without
    advancing `mid`, since the newly swapped-in value at `mid` has
    not been examined yet and must be checked in the next
    iteration).
    """
    low, mid, high = 0, 0, len(colors) - 1

    while mid <= high:
        if colors[mid] == 0:
            colors[low], colors[mid] = colors[mid], colors[low]
            low += 1
            mid += 1
        elif colors[mid] == 1:
            mid += 1
        else:
            colors[mid], colors[high] = colors[high], colors[mid]
            high -= 1
