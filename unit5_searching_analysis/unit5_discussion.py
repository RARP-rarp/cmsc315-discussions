"""
=====================================================
UNIT 5 DISCUSSION: SEARCH ALGORITHMS (LINEAR vs BINARY)
=====================================================

INSTRUCTIONS:
In this assignment, you will implement and analyze two
fundamental search algorithms: linear search and binary search.

You will demonstrate your understanding by modifying the
provided code, running experiments on different dataset sizes,
and clearly explaining your results through code comments
and program output.
"""
import time

def linear_search(lst, target):
    """
    TODO (Student):
    Implement a linear search algorithm.

    Requirements:
    - Search the list from beginning to end.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining why linear search
      has O(n) time complexity.
    """
    # Linear search checks each element from index 0 onward.
    # The worst case is when the element is not present,
    # when the algorithm inspects all elements, and the time complexity is O(n).
    for i in range(len(lst)):
        if lst[i] == target:
            return i  # Target found at index i
    return -1  # Target not found


def binary_search(lst, target):
    """
    TODO (Student):
    Implement a binary search algorithm.

    Requirements:
    - Assume the list is already sorted.
    - Repeatedly reduce the search space by half.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining how each iteration
      reduces the search space.
    """
    left = 0
    right = len(lst) - 1

    while left <= right:
        # Find the middle index of the current search
        mid = (left + right) // 2
        # compares the target with the middle element
        # cuts the remaining search space in half
        # If target matches lst[mid], we return 'mid'.
        if lst[mid] == target:
            return mid
        # If target is greater, we discard the left half by setting left = mid + 1.
        elif lst[mid] < target:
            left = mid + 1
        # If target is smaller, we discard the right half by setting right = mid - 1.
        else:
            right = mid - 1
    # logarithmic halving results in an O(log n) time complexity.
    return -1  # Target not found


def main():
    print("=== UNIT 5: SEARCH ALGORITHMS ===")

    # ===============================
    # TODO (Student): SMALL DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a small sorted dataset.
    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that exists
    #    - a value that does not exist
    # 4. Use comments to clearly explain the results.

    print("\n=== SMALL DATASET TEST ===")
    print("TODO: Create a small dataset and test both searches.")
    small_lst = [3, 11, 25, 42, 59, 78, 91]
    print(f"Small Dataset: {small_lst}")

    # Test existing value
    target_exists = 42
    print(f"\nSearching for existing target ({target_exists}):")
    print(f"Linear Search Index: {linear_search(small_lst, target_exists)}")
    print(f"Binary Search Index: {binary_search(small_lst, target_exists)}")
    # Results explanation: Both algorithms correctly find 42 at index 3.
    # Linear search checked 4 elements, while binary search checked the middle element immediately.

    # Test non-existing value
    target_missing = 50
    print(f"\nSearching for missing target ({target_missing}):")
    print(f"Linear Search Index: {linear_search(small_lst, target_missing)}")
    print(f"Binary Search Index: {binary_search(small_lst, target_missing)}")
    # Results explanation: Both return -1 because 50 is not in the list.

    # ===============================
    # TODO (Student): LARGE DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a much larger sorted dataset.
    # 2. Test both search algorithms.
    # 3. Compare the results.
    # 4. Use comments to explain why binary search becomes more
    #    efficient as datasets grow larger.

    print("\n=== LARGE DATASET TEST ===")
    print("TODO: Create a larger dataset and compare results.")
    # Create a sorted dataset of 1 million elements
    large_lst = list(range(0, 2000000, 2))
    large_target = 1555554

    # Measure Linear Search performance
    start_time = time.time()
    lin_result = linear_search(large_lst, large_target)
    lin_time = time.time() - start_time

    # Measure Binary Search performance
    start_time = time.time()
    bin_result = binary_search(large_lst, large_target)
    bin_time = time.time() - start_time

    print(f"Dataset Size: {len(large_lst):,} elements")
    print(f"Target: {large_target}")
    print(f"Linear Search -> Index: {lin_result}, Time: {lin_time:.6f} seconds")
    print(f"Binary Search -> Index: {bin_result}, Time: {bin_time:.6f} seconds")
    # Comparison:
    # Binary search is exponentially faster on large datasets because O(log n)
    # scales logarithmically (worst case of log_2 n iterations),
    # but O(n) linear search has to iterate through n iterations.

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Single-element list
    # - Value not present
    # - Value at the first position
    # - Value at the last position
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Empty list
    empty_lst = []
    print(f"\n1. Empty List: {empty_lst}")
    print(f"Linear Search (Target 5): {linear_search(empty_lst, 5)}")
    print(f"Binary Search (Target 5): {binary_search(empty_lst, 5)}")
    # Both handle empty lists well. Linear search loop doesn't execute,
    # binary search initializes right = -1, bypassing the while loop immediately. Both return -1.

    # Single-element list
    single_lst = [42]
    print(f"\n2. Single-Element List: {single_lst}")
    print(f"Linear Search (Target 42): {linear_search(single_lst, 42)}")
    print(f"Binary Search (Target 42): {binary_search(single_lst, 42)}")
    print(f"Linear Search (Target 99): {linear_search(single_lst, 99)}")
    print(f"Binary Search (Target 99): {binary_search(single_lst, 99)}")
    # For a single-element list, both algorithms evaluate the single item.
    # If it matches, index 0 is returned; otherwise, -1 is returned.

if __name__ == "__main__":
    main()