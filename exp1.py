import matplotlib.pyplot as plt
import networkx as nx
plt.figure(figsize=(12, 8))
G1 = nx.Graph()
nodes1 = [1, 2, 3, 4, 5]
edges1 = [(1,2), (2,3), (3,4), (4,5)]
G1.add_nodes_from(nodes1)
G1.add_edges_from(edges1)
plt.subplot(2, 2, 1)
nx.draw(G1, with_labels=True,node_color='grey', node_size=800)
plt.title("P5 - Path Graph")
G2 = nx.Graph()
nodes2 = [1,2,3, 4, 5]
edges2 = [(1,2), (2,3), (3,4), (4,5), (5,1)]
G2.add_nodes_from(nodes2)
G2.add_edges_from(edges2)
plt.subplot(2, 2, 2)
nx.draw(G2, with_labels=True,node_color='red', node_size=800)
plt.title("C5 - Cycle Graph")
G3 = nx.Graph()
top_nodes = [1, 2]  
bottom_nodes = [3, 4, 5] 
G3.add_nodes_from(top_nodes, bipartite=0)
G3.add_nodes_from(bottom_nodes, bipartite=1)
edges3 = [(1,3), (1,4), (1,5),(2,3), (2,4), (2,5)]
G3.add_edges_from(edges3)
plt.subplot(2, 2, 3)
pos = nx.bipartite_layout(G3, top_nodes)  
nx.draw(G3, pos, with_labels=True,node_color='blue', node_size=800)
plt.title("K2,3 - Complete Bipartite Graph")
G4 = nx.Graph()
nodes4 = [1, 2, 3, 4, 5]
edges4 = [(1,2), (1,3), (1,4), (1,5),
          (2,3), (2,4), (2,5),
          (3,4), (3,5),
          (4,5)]
G4.add_nodes_from(nodes4)
G4.add_edges_from(edges4)
plt.subplot(2, 2, 4)
nx.draw(G4, with_labels=True,node_color='yellow', node_size=800)
plt.title("K5 - Complete Graph")
plt.tight_layout()
plt.show()