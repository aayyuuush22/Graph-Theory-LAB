import networkx as nx
import matplotlib.pyplot as plt
G = nx.Graph()
edges = [
    ('A', 'B', 4), ('A', 'C', 6), ('A', 'D', 5),
    ('B', 'C', 1), ('B', 'E', 7),
    ('C', 'D', 2), ('C', 'E', 5), ('C', 'F', 4),
    ('D', 'F', 5),
    ('E', 'F', 1), ('E', 'G', 6),
    ('F', 'G', 8)
]
for u, v, w in edges:
    G.add_edge(u, v, weight=w)
pos = {
    'A': (-8, 0),
    'B': (0, 3),
    'C': (0, 0),
    'D': (0, -3),
    'E': (6, 2),
    'F': (6, -2),
    'G': (18, 0)
}
fig, axes = plt.subplots(3, 3, figsize=(12, 8))
axes = axes.flatten()
mst_graph = nx.Graph()
for node in G.nodes:
    mst_graph.add_node(node)
sorted_edges = sorted(edges, key=lambda x: x[2])
mst_edges = []
mst_labels = {}
i = 0
j = 0
total_cost = 0
v = len(G.nodes)
while True:
    if len(mst_edges) == v - 1:
        break
    if j >= len(sorted_edges):
        break
    u, vtx, w = sorted_edges[j]
    if not nx.has_path(mst_graph, u, vtx):
        mst_graph.add_edge(u, vtx)
        mst_edges.append((u, vtx))
        mst_labels[(u, vtx)] = w
        total_cost += w
        ax = axes[i]
        ax.set_title(
            f"Step {i+1}\nAdd ({u},{vtx})\nCost={total_cost}",
            fontsize=9,
            fontweight='bold'
        )
        nx.draw_networkx_nodes(
            G, pos,
            node_color='white',
            edgecolors='black',
            node_size=400,
            ax=ax
        )
        nx.draw_networkx_labels(G, pos, ax=ax)
        nx.draw_networkx_edges(
            G, pos,
            edge_color='gray',
            style='dotted',
            ax=ax
        )
        nx.draw_networkx_edges(
            G, pos,
            edgelist=mst_edges,
            width=3,
            edge_color='black',
            ax=ax
        )
        all_labels = {
            (a, b): c
            for a, b, c in edges
        }
        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels=all_labels,
            font_size=8,
            ax=ax
        )
        ax.axis("off")
        i += 1
    j += 1
ax_final = axes[8]
ax_final.set_title(
    f"Final MST\nTotal Cost = {total_cost}",
    fontsize=12,
    fontweight='bold'
)
nx.draw_networkx_nodes(
    G, pos,
    node_color='white',
    edgecolors='black',
    node_size=450,
    ax=ax_final
)
nx.draw_networkx_labels(G, pos, ax=ax_final)
nx.draw_networkx_edges(
    G,
    pos,
    edgelist=mst_edges,
    width=3,
    edge_color='black',
    ax=ax_final
)
nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=mst_labels,
    font_size=8,
    ax=ax_final
)
ax_final.axis("off")
plt.suptitle(
    "Minimum Spanning Tree using Kruskal's Algorithm",
    fontsize=14,
    fontweight='bold'
)
plt.tight_layout()
plt.show()