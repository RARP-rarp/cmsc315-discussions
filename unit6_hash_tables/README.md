# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.
   In this assignment, I learned that Python dictionaries act as hash tables, storing key/value pairs in memory. I utilized lists to hold values to store multiple entries. These entries within each list represent voice channels within the game server, with the server name being the key. The key (game server name) is used to determine the location to store the values (list of voice channels). Hash tables improve efficiency by operating at an O(1) time complexity in lookups, even in very large datasets. This is even faster than a binary search!

A challenge I encountered was edge cases involving key manipulation. My initial sections of the main method were not capable of handling these edge cases well, so I formed a solution for each edge case.