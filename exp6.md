# Experiment 6



Aim: To implement finding the minimum spanning tree for a given graph using Kruskal's algorithm, ensuring all vertices are connected with the minimum possible total edge weight and without forming cycles. 



A graph is a mathematical structure consisting of vertices (nodes) and edges (connections) used to represent relationships between objects. When edges are assigned weights or costs, the graph is called a weighted graph. In many real-world applications such as computer networks, transportation systems, and electrical circuits, it is important to connect all vertices with minimum total cost. This leads to the concept of a Minimum Spanning Tree (MST).

A spanning tree of a connected graph is a subgraph that includes all the vertices and forms a tree, i.e., it is connected and contains no cycles. For a graph with ( n ) vertices, a spanning tree always contains exactly ( n-1 ) edges. Since multiple spanning trees may exist, the one with the minimum total edge weight is called the Minimum Spanning Tree. The MST ensures optimal connectivity with minimum cost, although it may not always be unique if edge weights are equal.

Two important properties used in MST are the cut property and the cycle property. The cut property states that the smallest edge connecting two disjoint sets of vertices must be included in the MST. The cycle property states that the largest edge in any cycle cannot be part of the MST. These properties form the basis of greedy algorithms used to find MST.

Among various algorithms, Kruskal’s Algorithm is one of the most widely used methods for finding the MST. It follows a greedy approach by selecting edges in increasing order of weight and adding them to the spanning tree while avoiding cycles. It uses a data structure called Disjoint Set (Union-Find) to efficiently detect cycles.

Kruskal’s Algorithm

Algorithm Steps:

1\.	Input the graph ( G = (V, E) ) with weighted edges.

2\.	Sort all edges in increasing order of their weights.

3\.	Initialize an empty set ( T ) to store MST edges.

4\.	Make each vertex a separate set (using disjoint set).

5\.	For each edge ( (u, v) ) in sorted order:

o	If ( u ) and ( v ) belong to different sets:

	Add edge ( (u, v) ) to ( T )

	Perform union of the sets

o	Else ignore the edge (to avoid cycle)

6\.	Repeat until ( T ) contains ( n-1 ) edges.

7\.	The set ( T ) forms the Minimum Spanning Tree.

Minimum Spanning Tree is a fundamental concept in graph theory used for cost optimization problems. Algorithms like Kruskal’s provide efficient ways to construct MST using greedy techniques. With tools like Python and NetworkX, MST can be easily implemented and visualized, making it highly useful in both theoretical and practical applications.

