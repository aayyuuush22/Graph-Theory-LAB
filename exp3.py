import matplotlib.pyplot as plt
import networkx as nx
G = nx.Graph()
nodes = [1,2,3,4,5,6,7,8,9,10]
edges = [(1,2),(2,3),(3,4),(4,5),(5,1),
         (6,7),(7,8),(8,9),(9,10),(10,6),
         (1,6),(2,7),(3,8),(4,9),(5,10)]
G.add_nodes_from(nodes)
G.add_edges_from(edges)
pos = {
    1:(3,5.5), 2:(5.5,4), 3:(4.5,1), 4:(1.5,1), 5:(0.5,4),
    6:(3,4.5), 7:(4.5,3.5), 8:(4,2), 9:(2,2), 10:(1.5,3.5)
}
plt.figure(figsize=(12,10))
a = int(input("Enter first vertex of edge to delete: "))
b = int(input("Enter second vertex of edge to delete: "))
plt.subplot(2,2,1)
nx.draw(G, pos, with_labels=True, node_color="pink", node_size=800)
plt.title("Original Graph")
subset = [2,3,4,5,7,8,9,10]
G_induced = G.subgraph(subset)
plt.subplot(2,2,2)
nx.draw(G_induced, pos, with_labels=True, node_color="red", node_size=800)
plt.title("Induced Subgraph")
spanning_edges = [(1,2),(2,3),(3,4),(4,5),
                  (5,10),(10,9),(9,8),(8,7),
                  (7,6),(6,1)]
G_spanning = nx.Graph()
G_spanning.add_nodes_from(G.nodes())  
G_spanning.add_edges_from(spanning_edges)
plt.subplot(2,2,3)
nx.draw(G_spanning, pos, with_labels=True, node_color="blue", node_size=800)
plt.title("Spanning Subgraph")
G_edge_deleted = G.copy()
if G_edge_deleted.has_edge(a, b):
    G_edge_deleted.remove_edge(a, b)
plt.subplot(2,2,4)
nx.draw(G_edge_deleted, pos, with_labels=True, node_color="green", node_size=800)
plt.title("Edge Deleted Subgraph")
plt.tight_layout()
plt.show()