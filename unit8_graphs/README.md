# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

This assignment displays that breadth-first search (BFS) in Python can be implemented using a deque as a first-in-first-out (FIFO) data structure. BFS is not depth-first search (DFS). DFS dives first down an entire branch, whereas BFS's search is wide through each level first, before moving on to the next level. A real-world example of BFS usage could be a grid-based city navigation system that stores grid identifiers that identify buildings/lots with adjacent grid identifiers and their buildings/lots. Each level of grid is one level of adjacency. Each level makes a concentric square expanding outward, which are searched systematically until the destination is found.