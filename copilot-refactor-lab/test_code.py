import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
	("items", "expected"),
	[
		([], []),
		([7], [7]),
		([1, 2, 3, 4], [1, 2, 3, 4]),
		([4, 3, 2, 1], [1, 2, 3, 4]),
		([3, 1, 2, 1], [1, 1, 2, 3]),
		([-2, 5, 0, -1], [-2, -1, 0, 5]),
		((3, 1, 2), [1, 2, 3]),
	],
)
def test_bubble_sort_orders_values_without_changing_input(items, expected):
	original = list(items)

	assert bubble_sort(items) == expected
	assert list(items) == original


def test_bubble_sort_accepts_an_iterator():
	assert bubble_sort(iter([5, 2, 4])) == [2, 4, 5]


@pytest.mark.parametrize(
	("numbers", "expected"),
	[
		([], 0),
		([0, 0], 0),
		([1, 2, 3], 14),
		([-2, 3], 13),
		([1.5, 2.0], 6.25),
	],
)
def test_sum_of_squares(numbers, expected):
	assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_an_iterator():
	assert sum_of_squares(iter([1, 2, 3])) == 14
