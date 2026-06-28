"""Merge sort implementation with a small demonstration plot.

Merge sort is a divide-and-conquer algorithm: it splits the list in half,
recursively sorts each half, and merges the two sorted halves back together.
This implementation sorts the list in place (it modifies the input directly).
"""

import matplotlib.pyplot as plt


def merge_sort(values: list) -> None:
    """Sort a list of numbers in ascending order, in place.

    Args:
        values: The list of numbers to sort. It is modified directly.
    """
    # A list with 0 or 1 element is already sorted.
    if len(values) <= 1:
        return

    mid = len(values) // 2
    left = values[:mid]
    right = values[mid:]

    merge_sort(left)
    merge_sort(right)

    left_index = 0
    right_index = 0
    merged_index = 0

    # Merge the two sorted halves by repeatedly taking the smaller
    # of the two current front elements.
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            values[merged_index] = left[left_index]
            left_index += 1
        else:
            values[merged_index] = right[right_index]
            right_index += 1
        merged_index += 1

    # One half may still have leftover elements; copy them over.
    while left_index < len(left):
        values[merged_index] = left[left_index]
        left_index += 1
        merged_index += 1

    while right_index < len(right):
        values[merged_index] = right[right_index]
        right_index += 1
        merged_index += 1


if __name__ == "__main__":
    my_list = [54, 26, 93, 17, 77, 31, 44, 55, 20]
    positions = range(len(my_list))

    # A bar plot fits this data better than a line plot: the values at each
    # position are independent, so a line would imply a trend that isn't there.
    plt.bar(positions, my_list, color="steelblue")
    plt.title(f"List values before sorting (n = {len(my_list)})")
    plt.xlabel("Position in list")
    plt.ylabel("Value")
    plt.show()

    merge_sort(my_list)

    plt.bar(positions, my_list, color="steelblue")
    plt.title(f"List values after sorting (n = {len(my_list)})")
    plt.xlabel("Position in list")
    plt.ylabel("Value")
    plt.show()
