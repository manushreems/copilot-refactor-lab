def bubble_sort(items):
	"""Sort a list in ascending order using bubble sort."""
	# Refactored to reduce unnecessary passes.
	result = list(items)
	n = len(result)

	for end in range(n - 1, 0, -1):
		swapped = False
		for i in range(end):
			if result[i] > result[i + 1]:
				result[i], result[i + 1] = result[i + 1], result[i]
				swapped = True
		if not swapped:
			break

	return result


def sum_of_squares(numbers):
	"""Return the sum of the squares of the numbers."""
	# Simplified using a generator expression.
	return sum(number ** 2 for number in numbers)


def bubble_sort(items):
    """Sort a list in ascending order using bubble sort."""
    result = list(items)
    end = len(result) - 1

    while end > 0:
        last_swap = 0

        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                last_swap = i + 1

        end = last_swap

    return result

