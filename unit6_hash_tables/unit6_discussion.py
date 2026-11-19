"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.


    print("\n=== INSERT OPERATIONS ===")
    print("TODO: Create a dictionary and add multiple key-value pairs.")
    # Python dict acts like a hash table by storing key/value pairs. This example shows servers holding voice channels
    hash_table = dict()
    hash_table = {
        "The Sims": ["Sim Stories", "Mods"],
        "Enshrouded": ["Shroud Nexi", "Shroud Depot"],
        "Elder Scrolls Online": ["Leveling", "Quest Info"],
        "Gamble With Your Friends": ["Random", "Tournament"],
        "R.E.P.O.": ["Vanilla", "Mods"],
    }
    # Python can print the whole dict
    print(hash_table)

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")
    print("TODO: Demonstrate successful key lookups.")
    # Looks up the list stored at "The Sims" key and prints it
    print(hash_table["The Sims"])
    # Looks up the list stored at "Enshrouded" key and prints it
    print(hash_table["Enshrouded"])

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("TODO: Demonstrate updating an existing key.")
    # Print existing values at "The Sims"
    print(hash_table["The Sims"])
    # Replaces index 1 with new value at "The Sims"
    hash_table["The Sims"][1] = "Vanilla"
    # Print changes at "The Sims"
    print(hash_table["The Sims"])

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("TODO: Demonstrate deleting a key-value pair.")
    # Print existing values at "The Sims"
    print(hash_table["The Sims"])
    # Deletes index 0 at "The Sims", shifting existing subsequent elements to the left
    hash_table["The Sims"].remove("Sim Stories")
    # Print changes at "The Sims"
    print(hash_table["The Sims"])

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Lookup a missing key safely
    print("Lookup a missing key safely")
    print(hash_table)
    if "Satisfactory" in hash_table:
        print(hash_table["Satisfactory"])
    print(hash_table)

    # Delete a missing key safely
    print("Delete a missing key safely")
    print(hash_table)
    if "Satisfactory" in hash_table:
        del hash_table["Satisfactory"]
    print(hash_table)

    # Delete a missing value safely
    print("Delete a missing value safely")
    print(hash_table)
    for servers in hash_table.values():
        while "Sim Stories" in servers:
            servers.remove("Sim Stories")
    print(hash_table)



if __name__ == "__main__":
    main()