# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.
   In Python, bubble sorting and merge sorting can be compared using the real-world example of a playlist sorted by ratings. In bubble sorting, the largest element is found in each iteration of a loop, placing it at the end of the iterated list. After the last iteration, the list is sorted. In merge sorting, the list is split in half and sorted recursively. Then, each half's front value is compared against the other half's front value. The smallest is appended to the output list while removing the value from one of the half-lists. After one half is gone (within the recursion), any remaining values are appended, already sorted, to the output list. Bubble sort is typically O(n) for time complexity, used for small lists and basic programs with limited memory space. Merge sorting is typically O(n log n) for time complexity, useful in larger lists due to the reduced time complexity. Thank you for reading my post.