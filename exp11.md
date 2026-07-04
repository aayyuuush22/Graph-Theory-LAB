# Experiment 11



Aim: To implement the greedy graph coloring that assigns colors to the vertices such that no two adjacent vertices share the same color with minimal chromatic number. 



Graph colouring is one of the most important concepts in Graph Theory and is widely used in computer science, mathematics, scheduling, networking, compiler design, and optimization problems. A graph consists of a set of vertices connected by edges. The process of graph colouring involves assigning colours to the vertices of a graph in such a way that no two adjacent vertices share the same colour. The main objective of the graph colouring algorithm is to use the minimum possible number of colours while satisfying this condition. The smallest number of colours required to colour a graph properly is known as the chromatic number of the graph.

The graph colouring problem plays a significant role in solving many real-life problems. In examination scheduling, two exams that have common students cannot be scheduled at the same time, so different time slots are assigned using graph colouring techniques. In map colouring, neighbouring countries or states must be coloured differently to avoid confusion. In compiler design, graph colouring is used for register allocation where variables that are simultaneously active are assigned different CPU registers. Because of these practical applications, graph colouring has become an important topic in data structures and algorithm design.

In a graph, vertices that are connected directly by an edge are called adjacent vertices. During colouring, if two adjacent vertices receive the same colour, then the colouring becomes invalid. Therefore, the algorithm ensures that every neighbouring vertex has a different colour. The challenge is not only to colour the graph correctly but also to minimize the total number of colours used. The minimum number of colours required depends on the structure of the graph. For example, a complete graph containing (n) vertices requires (n) different colours because every vertex is connected to every other vertex. On the other hand, a bipartite graph can be coloured using only two colours.

One of the commonly used approaches for graph colouring is the greedy colouring algorithm. In this method, vertices are considered one by one, and each vertex is assigned the smallest available colour that has not been used by its adjacent vertices. Although the greedy algorithm may not always produce the optimal chromatic number for every graph, it provides an efficient and practical solution for many applications. The order in which vertices are selected can affect the number of colours used. In some cases, arranging vertices according to decreasing degree helps in reducing the number of colours.

In this method:

1\.	The vertex having the highest saturation degree is selected first.

2\.	Saturation degree is the number of different colors used by adjacent vertices.

3\.	If saturation degrees are equal, the vertex with the highest ordinary degree is selected.

The working principle of the graph colouring algorithm is simple. Initially, all vertices remain uncoloured. The algorithm starts from the first vertex and assigns the first colour to it. Then the next vertex is examined. If the adjacent vertex already has the same colour, a new colour is assigned. This process continues until all vertices are coloured. At each step, the algorithm checks the colours of neighbouring vertices to ensure that no conflict occurs. Finally, the total number of colours used represents the chromatic number obtained by the algorithm.

The efficiency of graph colouring algorithms is important because the problem becomes more complex as the size of the graph increases. Determining the exact minimum chromatic number for an arbitrary graph is an NP-Complete problem in computer science. This means that no known polynomial-time algorithm can solve all cases optimally. Therefore, heuristic and approximation methods such as greedy colouring are commonly used in practical systems. Despite this complexity, graph colouring remains highly useful because even approximate solutions are often sufficient for real-world applications.

Graph colouring algorithms also help in reducing resource conflicts. In wireless communication networks, nearby transmitters using the same frequency may interfere with each other. By representing transmitters as vertices and interference relations as edges, graph colouring can assign frequencies efficiently. Similarly, operating systems use graph colouring techniques in resource allocation and deadlock prevention. Thus, the concept is not limited to theoretical mathematics but is deeply connected to practical computing systems.

In conclusion, graph colouring is an essential technique in graph theory that focuses on assigning colours to vertices such that adjacent vertices never share the same colour. The objective is to minimize the number of colours used, known as the chromatic number. Various algorithms are available for this purpose, among which the greedy graph colouring algorithm is one of the simplest and most widely implemented methods. The concept has numerous applications in scheduling, networking, compiler optimization, and map colouring. Due to its efficiency and practical importance, graph colouring continues to be an active area of research and application in modern computer science.

Algorithm

Step 1: Start with all vertices uncolored.

Step 2: Select a vertex

Step 3: Assign the smallest possible color that is not used by any adjacent vertex.

Step 4: Update the saturation degree of neighboring vertices.

Step 5: Repeat Steps 2 to 4 until all vertices are colored.

Step 6: Count the total number of colors used.

