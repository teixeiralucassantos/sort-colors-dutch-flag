# sort-colors-dutch-flag

Sorting an array containing only three distinct values (`0`, `1`,
and `2`) in place, in a single pass, built entirely from scratch
via the Dutch national flag algorithm.

## Decisions worth knowing

- **Three pointers divide the array into four regions as the
  scan proceeds**: `colors[:low]` holds only `0`s (already
  placed), `colors[low:mid]` holds only `1`s (already placed),
  `colors[mid:high+1]` is the unexamined region still being
  scanned, and `colors[high+1:]` holds only `2`s (already placed).
- **A `0` found at `mid` is swapped to the front of the "known 1s"
  region, advancing both `low` and `mid` together** - since the
  value swapped *into* `mid` from the old `low` position is
  already known to be a `1` (everything between the old `low` and
  `mid` was already established to be `1`s), it does not need to be
  re-examined.
- **A `1` found at `mid` simply advances `mid`**, since it is
  already sitting in its correct region.
- **A `2` found at `mid` is swapped to the back of the unexamined
  region, advancing only `high` (not `mid`)** - the value swapped
  *into* `mid` from the old `high` position has not been examined
  yet, so it must be checked again on the next iteration before
  `mid` can safely advance past it.
- **This sorts the array in a single O(n) pass with O(1) extra
  space**, unlike a general-purpose comparison sort, because the
  problem's constraint to exactly three known values makes a
  three-way partition sufficient.

## Usage

```python
from sort_colors_dutch_flag import sort_colors

colors = [2, 0, 2, 1, 1, 0]
sort_colors(colors)
colors  # [0, 0, 1, 1, 2, 2]
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a red/white/blue-
bead-sorting scenario (evoking the algorithm's own namesake flag),
degenerate cases (single element, empty array, all one color),
already-sorted and reverse-sorted inputs, and 150 random arrays
matched against Python's own built-in `sorted()`.

- `test_many_random_arrays_match_pythons_builtin_sort` is the
  strongest available correctness check - confirming the single-
  pass three-pointer partition produces exactly the same result
  as a general-purpose sort, across many random arrays.

## Known limitations

- Only works for exactly three known, pre-identified values (here
  `0`, `1`, `2`); sorting an array with more than three distinct
  values, or values not known in advance, requires a general-
  purpose comparison sort instead.
- Sorts in place and returns `None`, matching the classic problem's
  own convention (`sort_colors` mutates its argument rather than
  returning a new list) - a caller needing the original list
  preserved must copy it first.
