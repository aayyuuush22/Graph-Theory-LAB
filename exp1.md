# Experiment 1

Aim: To implement basic graphs such as complete graph, cycle graph, path graph and complete bipartite graph. 



Graph theory is a branch of discrete mathematics that studies graphs, which consist of vertices (nodes) and edges connecting them. It is widely used in computer science, networking, and real-world applications like social networks and communication systems. In Python, libraries like Matplotlib and NetworkX are commonly used to create and visualize such graphs.

Matplotlib is a visualization library that provides tools to create figures and subplots for displaying graphs. It helps in customizing the appearance of graphs by adjusting colors, sizes, labels, and layout. Functions like figure, subplot, title, and show are used to organize and display multiple graphs clearly in a single window.

NetworkX is a library designed for creating and analyzing graph structures. It allows easy addition of nodes and edges and supports various graph types such as path graphs, cycle graphs, complete graphs, and bipartite graphs. It also provides layout functions to arrange graphs properly for better visualization.

A cycle graph forms a closed loop where each vertex is connected to two others, and the number of edges equals the number of vertices. A complete graph connects every pair of vertices, making it highly connected, with edges given by n(n−1)/2. A complete bipartite graph divides vertices into two sets, where each vertex of one set connects to all vertices of the other, with total edges equal to m × n.

plt.figure():

This function is used to create a new figure or canvas where all graphical outputs will be drawn. It allows control over the size and appearance of the plotting area. It acts as the base container for all subplots and graphs.

nx.Graph():

This function initializes an empty undirected graph object. It provides the basic structure where nodes and edges can be added. The graph created does not contain any elements initially until explicitly defined.

add\_nodes\_from():

This function is used to add multiple nodes to the graph at once. It accepts an iterable of nodes and inserts them into the graph structure. It helps in efficiently defining all vertices before creating connections.

add\_edges\_from():

This function adds multiple edges between nodes in the graph. Each edge represents a connection between two nodes. It helps define the relationships and overall structure of the graph.

plt.subplot():

This function divides the figure into a grid and selects a specific section for plotting. It allows multiple graphs to be displayed in a single figure. Each subplot acts as an independent drawing area.

nx.draw():

This function is used to visually represent the graph. It plots nodes and edges with customizable properties like color, size, and labels. It automatically arranges the graph unless a layout is specified.

nx.bipartite\_layout():

This function arranges nodes of a bipartite graph into two distinct sets. It improves visualization by clearly separating the two groups. The layout ensures minimal overlap and better readability.

plt.title():

This function assigns a title to the current subplot. It helps in identifying and describing the graph being displayed. Titles improve clarity when multiple graphs are shown together.

plt.tight\_layout():

This function automatically adjusts spacing between subplots. It prevents overlapping of titles, labels, and graphs. It ensures a clean and well-organized visual output.

plt.show():

This function displays the final figure containing all graphs. It renders the complete visualization on the screen. Without this function, the plots may not be visible.

