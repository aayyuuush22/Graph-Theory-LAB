import matplotlib.pyplot as plt
import networkx as nx
from itertools import combinations
G = nx.Graph()
edges = [
    ('A', 'B', 4), ('A', 'C', 6), ('A', 'D', 5),
    ('B', 'C', 1), ('B', 'E', 7),
    ('C', 'D', 2), ('C', 'E', 5), ('C', 'F', 4),
    ('D', 'F', 5),
    ('E', 'F', 1), ('E', 'G', 6),
    ('F', 'G', 8)
]
G.add_weighted_edges_from(edges)
pos = {
    'A': (-8,0), 'B': (0,3), 'C': (0,0),
    'D': (0,-3), 'E': (6,2), 'F': (6,-2),
    'G': (18,0)
}
nodes = list(G.nodes())
n = len(nodes)
def is_valid_tree(edge_set):
    temp = nx.Graph()
    temp.add_nodes_from(nodes)
    temp.add_weighted_edges_from(edge_set)
    return nx.is_connected(temp) and len(temp.edges()) == n - 1
min_weight = float('inf')
best_tree = None
for comb in combinations(edges, n - 1):
    if is_valid_tree(comb):
        weight = sum(w for _, _, w in comb)
        if weight < min_weight:
            min_weight = weight
            best_tree = comb
mst_edges = list(best_tree)
mst_edges.sort(key=lambda x: x[2])  
mst = nx.Graph()
total_weight = 0
step = 1
plt.figure(figsize=(15,10))
for u, v, w in mst_edges:
    mst.add_edge(u, v, weight=w)
    total_weight += w
    plt.subplot(3, 3, step)
    plt.title(f"Step {step}\nAdd {u}-{v} (w={w})\nTotal Weight = {total_weight}")
    nx.draw(G, pos, with_labels=True, node_color='lightgray')
    nx.draw(mst, pos, with_labels=True,
            node_color='red', edge_color='blue', width=2)
    labels = nx.get_edge_attributes(mst, 'weight')
    nx.draw_networkx_edge_labels(mst, pos, edge_labels=labels)
    step += 1
plt.tight_layout()
plt.show()