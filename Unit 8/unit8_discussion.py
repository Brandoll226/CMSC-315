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

    #Return an empty list if the starting node does not exist.
    if start not in graph:
        return []
    #Create a set to keep track of visited nodes.
    visited = {start}
    #The queue processes nodes in the order they are added.
    queue = deque([start])
    #Store the order in which nodes are visited.
    order = []

    #BFS visits nodes level by level instead of going deep like DFS.
    while queue:
        current = queue.popleft()
        order.append(current)

        #Add unvisited neighbors to explore the next level.
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    #Return the completed traversal order.
    return order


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

    print("\n=== GRAPH STRUCTURE ===")
    #The nodes represent network devices.
    #The edges represent connections between devices.
    graph = {
        "Router": ["Switch", "Firewall"],
        "Switch": ["Router", "Desktop", "Laptop"],
        "Firewall": ["Router", "Server"],
        "Desktop": ["Switch"],
        "Laptop": ["Switch"],
        "Server": ["Firewall"]
    }

    #Display each device and its connected devices.
    for node, neighbors in graph.items():
        print(node, ":", neighbors)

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

    print("\n=== BFS TRAVERSAL ===")
    #Select the router as the starting node.
    start = "Router"

    #BFS visits the closest connected devices first.
    print("Starting node:", start)
    print("BFS order:", bfs(graph, start))

    #Add a new printer to the network.
    graph["Printer"] = ["Switch"]

    #Connect the switch to the printer in both directions.
    graph["Switch"].append("Printer")

    #Display the updated BFS traversal.
    print("Updated BFS order:", bfs(graph, start))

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
    #Edge case 1: The starting node does not exist.
    #Expected: an empty list because the node is not in the graph.
    print("Missing node:", bfs(graph, "Unknown"))

    #Edge case 2: The graph is empty.
    #Expected: an empty list because there are no nodes.
    print("Empty graph:", bfs({}, "Router"))

    #Edge case 3: The graph contains only one node.
    #Expected: only the router because it has no neighbors.
    print("Single node:", bfs({"Router": []}, "Router"))

    #Edge case 4: A device is disconnected from the network.
    #Expected: the tablet is not visited because it is unreachable.
    graph["Tablet"] = []
    print("Disconnected graph:", bfs(graph, "Router"))



if __name__ == "__main__":
    main()