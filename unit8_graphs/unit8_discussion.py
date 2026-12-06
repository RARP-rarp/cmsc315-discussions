"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    if not graph or start not in graph:
        return []

    visited = {start}
    # A queue is used because it uses FIFO which in this case will search one layer before moving onto the next
    queue = deque([start])
    order = []
    while queue:
        current = queue.popleft()
        order.append(current)
        # Neighbors are added to the queue keeps track of which are not visited
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order
    # BFS is not DFS. DFS dives first, rather than BFS's search of each level first


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    campus_graph = {
        "Club": ["Church", "Bar"],
        "Church": ["Club", "Library", "Event Hall"],
        "Bar": ["Club", "Stadium", "Cafe"],
        "Library": ["Church", "Cafe"],
        "Event Hall": ["Church"],
        "Stadium": ["Bar"],
        "Cafe": ["Bar", "Library"],
    }
    print("\n=== GRAPH STRUCTURE ===")
    print("Nodes: [Edges]")
    print(campus_graph)


    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    start_node = "Club"
    traversal_order = bfs(campus_graph, start_node)

    print("\n=== BFS TRAVERSAL ===")
    print(f"Starting from '{start_node}': {traversal_order}")
    campus_graph["Diner"] = ["Library"]
    campus_graph["Library"].append("Diner")

    updated_order = bfs(campus_graph, start_node)
    print("Added node 'Diner' connected to 'Library'.")
    print(f"Updated BFS order from '{start_node}': {updated_order}")


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    # Edge case: Disconnected graph
    disconnected_graph = {
        "A": ["B"],
        "B": ["A"],
        "C": ["D"],
        "D": ["C"],
    }
    print(
        f"1. Disconnected graph starting at 'A': {bfs(disconnected_graph, 'A')} "
        "-> Only reaches the connected elements {'A', 'B'}; 'C' and 'D' are unreachable from 'A'."
    )
    # Edge case: Missing start node
    missing_start = "Missing"
    print(
        f"2. Missing start node ('{missing_start}'): {bfs(campus_graph, missing_start)} "
        "-> Returns an empty list safely."
    )


if __name__ == "__main__":
    main()