# Unit 5 Discussion: Search Algorithms

## Overview

This assignment compares linear search and binary search.

## Learning Objectives

- Implement linear search
- Implement binary search
- Compare performance
- Analyze algorithm efficiency

## Requirements

1. Test both algorithms on a small dataset.
2. Test both algorithms on a large dataset.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world search scenario.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain when to use linear versus binary search, including tradeoffs in real-world scenarios.
   In this assignment, I learned that linear search and binary search have significant performance differences, i.e. O(n) versus O(log n). A linear search is appropriate in smaller datasets and smaller programs, or when the dataset is unsorted. A binary search will only function properly in sorted datasets, but can handle large datasets extremely fast. In my tests, I found that with a dataset of one million elements, the linear search took 0.013387 seconds and binary search took 0.000008 seconds. A further implementation could compare the worst cases for each search type. The best cases for each search type are roughly the same time complexity. A linear search is easy to code, so it may save resources such as personnel hours on a larger project in the short term, but it will cost the users more time. A binary search carries the costs of sorting the dataset, which are not small, but can be worth it for more long-term time-saving advantages. In the real-world, it spreads the time cost over a longer period of time so that the search itself takes much less time.
   I encountered a few challenges in this assignment. One was the design of how to test the time complexity. If the dataset was too small, the difference would not show as clearly. Also, the program itself could be used to test the time, but that would also include the creation of a large dataset, which would have skewed the results. So I needed a timer that could start just before the search and ended after the search.