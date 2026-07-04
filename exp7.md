# Experiment 7



Aim: To implement shortest path algorithm in order to compute shortest path from the source vertex to all the vertices in a weighted graph.  



In graph theory, the shortest path problem is one of the most important problems. It involves finding the minimum distance from a source vertex to all other vertices in a weighted graph. This concept is widely used in real-world applications such as network routing, GPS navigation systems, and transportation planning.

Dijkstra’s Algorithm is a greedy algorithm used to solve the single-source shortest path problem for graphs with non-negative edge weights. It was developed by Edsger W. Dijkstra and is one of the most efficient algorithms for this purpose.

The main idea behind Dijkstra’s Algorithm is to iteratively select the vertex with the smallest known distance from the source and update the distances of its neighboring vertices. Initially, the distance to the source vertex is set to zero, and all other vertices are assigned an infinite distance. A set is maintained to keep track of visited vertices whose shortest distance has already been determined.

At each step, the algorithm selects the unvisited vertex with the smallest distance value. This vertex is considered “finalized,” meaning the shortest path to it has been found. Then, all adjacent vertices are checked, and their distance values are updated if a shorter path is found through the current vertex. This process is called relaxation.

The algorithm continues until all vertices have been visited or the shortest path to all vertices has been determined. The result is a set of shortest distances from the source to every other vertex in the graph.

One important condition of Dijkstra’s Algorithm is that all edge weights must be non-negative. If negative weights are present, the algorithm may produce incorrect results. In such cases, other algorithms like Bellman-Ford are used.

Dijkstra’s Algorithm can be implemented using different data structures such as arrays, priority queues, or min-heaps. Using a priority queue significantly improves efficiency. The time complexity is:

•	O(V²) using arrays

•	O((V + E) log V) using a priority queue (efficient version)

Where:

•	V = number of vertices

•	E = number of edges

Applications of Dijkstra’s Algorithm include:

•	Finding shortest routes in maps (Google Maps)

•	Network routing protocols

•	Robotics and pathfinding

•	Social network analysis

Thus, Dijkstra’s Algorithm is a fundamental and efficient method for solving shortest path problems in weighted graphs.



Shortest Path Algorithm:

•  Initialize distance of all vertices as ∞ (infinity).

•  Set distance of source vertex S = 0.

•  Mark all vertices as unvisited.

•  Repeat until all vertices are visited:

•	Select the unvisited vertex with the smallest distance.

•	Mark it as visited.

•	For each adjacent vertex:

o	Calculate new distance = current distance + edge weight.

o	If new distance < existing distance:

	Update the distance.

•  Stop when all vertices are visited.

