import random

from sort_colors_dutch_flag import sort_colors


class TestSortColors:
    def test_a_classic_example(self):
        colors = [2, 0, 2, 1, 1, 0]
        sort_colors(colors)
        assert colors == [0, 0, 1, 1, 2, 2]

    def test_three_distinct_colors(self):
        colors = [2, 0, 1]
        sort_colors(colors)
        assert colors == [0, 1, 2]

    def test_a_single_element(self):
        colors = [1]
        sort_colors(colors)
        assert colors == [1]

    def test_an_empty_array(self):
        colors = []
        sort_colors(colors)
        assert colors == []

    def test_all_the_same_color(self):
        colors = [2, 2, 2]
        sort_colors(colors)
        assert colors == [2, 2, 2]

    def test_already_sorted_input(self):
        colors = [0, 0, 1, 1, 2, 2]
        sort_colors(colors)
        assert colors == [0, 0, 1, 1, 2, 2]

    def test_reverse_sorted_input(self):
        colors = [2, 2, 1, 1, 0, 0]
        sort_colors(colors)
        assert colors == [0, 0, 1, 1, 2, 2]


class TestRandomStressAgainstBuiltinSorted:
    def test_many_random_arrays_match_pythons_builtin_sort(self):
        """The core correctness property: the single-pass three-
        pointer Dutch national flag partition must produce exactly
        the same result as Python's own general-purpose sort,
        across many random arrays of 0s, 1s, and 2s."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(0, 15)
            colors = [rng.randint(0, 2) for _ in range(n)]
            expected = sorted(colors)
            sort_colors(colors)
            assert colors == expected
