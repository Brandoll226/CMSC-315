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


## Implementation Summary

I built the graph as an adjacency list using a Python dictionary. I started with six devices: a router, switch, firewall, desktop, laptop, and server. The edges are the connections between them, and I stored each one in both directions.

For BFS, I used a deque as the queue and a set to keep track of visited devices. I started at the router and printed the order the devices were visited. Then I connected a printer to the switch and ran it again to see the new order.

## Traversal Results

- Original: Router, Switch, Firewall, Desktop, Laptop, Server.
- Updated: Router, Switch, Firewall, Desktop, Laptop, Printer, Server.

## Edge Cases

- A starting node that doesn't exist returns an empty list.
- An empty graph also returns an empty list.
- A graph with only the router returns just the router.
- The disconnected tablet never gets visited because there's no way to reach it from the router.

## BFS Analysis and Real-World Application

BFS visits the devices level by level, while DFS would follow one branch as far as it can before backtracking. The queue keeps the devices in the right order, and the visited set stops any of them from being visited twice. On a real network, BFS could be used to find which devices are reachable. If you also tracked where each device was reached from, you could rebuild the path with the fewest connections in an unweighted network. My program only returns the traversal order, not a specific route. DFS could be used to explore one branch of a network at a time. This BFS runs in O(V + E) time and uses O(V) extra space, where V is the number of vertices and E is the number of edges.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.


### Reflection

What stood out to me during this assignment was how much of the work was handled by the queue. The graph itself was just a dictionary containing devices and their connections. Since my connections worked both ways, I needed a way to prevent the program from going back and forth between the same devices. Using a set to keep track of visited devices solved that problem.

I also wanted to see what would happen if I introduced changes to the network. I connected a printer to the switch and ran the program again. I then added a tablet without connecting it to anything. As expected, the printer appeared in the results, but the tablet did not.

As far as BFS and DFS go, I would probably use BFS more often for network troubleshooting. It makes sense to check nearby connections before working your way further out. DFS would be useful if I needed to investigate one particular branch. Something worth mentioning is that fewer network hops do not necessarily mean faster speeds, since the quality of those connections also matters.
