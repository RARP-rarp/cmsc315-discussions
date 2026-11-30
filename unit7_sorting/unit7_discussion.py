"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Copy the input so the original list stays unchanged
    arr = lst.copy()
    n = len(arr)
    # Iterate, placing the guaranteed largest value at the end
    for i in range(n):
        # Compare subsequent pairs through all unsorted elements
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap adjacent elements when left is greater than right
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Base case; length 0 and 1 are already sorted
    if len(lst) <= 1:
        return lst.copy()
    # Divide the list into two halves around the midpoint
    mid = len(lst) // 2
    left_half = merge_sort(lst[:mid])
    right_half = merge_sort(lst[mid:])
    # Merge the two sorted halves in order
    return merge(left_half, right_half)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    merged = []
    i = 0  # Current index in left
    j = 0  # Current index in right
    # Add the smaller front element until one side is gone
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    # Append items from the remaining list
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")
    dataset_1 = [5,3,7,6,1,9,2]
    bubble_1 = bubble_sort(dataset_1)
    merge_1 = merge_sort(dataset_1)
    print("Original Dataset #1: ", dataset_1)
    print("Bubble Sort Result: ", bubble_1)
    print("Merge Sort Result: ", merge_1)

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")
    dataset_2 = [9,2,6,3,8,1,4]
    bubble_2 = bubble_sort(dataset_2)
    merge_2 = merge_sort(dataset_2)
    print("Original Dataset #2: ", dataset_2)
    print("Bubble Sort Result: ", bubble_2)
    print("Merge Sort Result: ", merge_2)
    print("The results match, True or False: ", bubble_2 == merge_2)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    empty_list = []
    print("1. Empty List: ", empty_list)
    print("Bubble Sort: ", bubble_sort(empty_list))
    print("Merge Sort: ", merge_sort(empty_list))
    print(
        "Both return the empty list without error. "
        "bubble_sort does not need to iterate. "
        "merge_sort is already at the base case."
    )

    reverse_list = [70,60,50,40,30,20,10,0]
    print("2. Reverse-Sorted List: ", reverse_list)
    print("Bubble Sort: ", bubble_sort(reverse_list))
    print("Merge Sort: ", merge_sort(reverse_list))
    print(
        "Reverse order has no error. "
        "It produces the worst case for bubble_sort, one iteration per element. "
        "It produces some levels of recursion in merge_sort."
    )


if __name__ == "__main__":
    main()