import matplotlib.pyplot as plt
import networkx as nx
G = nx.Graph()
edges = [
    (1,2,6),
    (1,3,7),
    (2,4,9),
    (2,6,14),
    (3,4,5),
    (3,5,4),
    (2,3,8),
    (4,5,6),
    (4,6,10),
    (6,7,11),
    (5,7,7),
    (6,8,8),
    (7,8,6)
]
pos = {
    1: (-4,0), 2: (-2,2), 3: (-2,-2),
    4: (0,0), 5: (0,-4), 6: (2,2),
    7: (2,-2), 8: (4,0)
}
G.add_weighted_edges_from(edges)
source = 1
target = 8
path = nx.dijkstra_path(G, source, target)
length = nx.dijkstra_path_length(G, source, target)
print("Shortest Path:", path)
print("Total Cost:", length)
nx.draw(G, pos, with_labels=True, node_size=2000, node_color='lightblue')
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
path_edges = list(zip(path, path[1:]))
nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=3)
plt.title("Shortest Path using NetworkX")
plt.show()  