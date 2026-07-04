import matplotlib.pyplot as plt
import networkx as nx
def is_eulerian(G):
    return nx.is_connected(G) and all(deg % 2 == 0 for node, deg in G.degree())
def draw_initial(G1, pos1, G2, pos2):
    fig, axes = plt.subplots(1, 2, figsize=(8,4))  
    nx.draw(G1, pos1, ax=axes[0],
            with_labels=True, node_color="lightblue", node_size=500)
    axes[0].set_title("Graph 1")
    nx.draw(G2, pos2, ax=axes[1],
            with_labels=True, node_color="lightgreen", node_size=500)
    axes[1].set_title("Graph 2")
    plt.tight_layout()
    plt.show()
def draw_steps_small(G, pos, path, title):
    edges = list(zip(path, path[1:]))
    n = len(edges)
    cols = 4
    rows = (n // cols) + (n % cols > 0)
    fig, axes = plt.subplots(rows, cols, figsize=(12, 3*rows))
    axes = axes.flatten()
    for i in range(n):
        ax = axes[i]
        nx.draw(G, pos, ax=ax,
                with_labels=True,
                node_color="lightgray",
                node_size=400)
        nx.draw_networkx_edges(
            G, pos,
            edgelist=edges[:i+1],
            edge_color='red',
            width=2,
            ax=ax
        )
        ax.set_title(f"S{i+1}", fontsize=8)  
        ax.axis('off')
    for j in range(n, len(axes)):
        axes[j].axis('off')
    fig.suptitle(title, fontsize=12)
    plt.tight_layout()
    plt.show()
G1 = nx.Graph()
nodes1 = [1,2,3,4,5,6,7]
edges1 = [(1,3),(1,4),(2,7),(2,6),(2,5),(2,3),(3,7),(3,4)]
G1.add_nodes_from(nodes1)
G1.add_edges_from(edges1)
pos1 = {
    1 : (0, 6),
    2 : (3, 4),
    3 : (4, 0),
    4 : (3, -4),
    5 : (-3, -4),
    6 : (-3, -2),
    7 : (-3, 2)
}
G2 = nx.Graph()
nodes2 = [1,2,3,4,5,6,7]
edges2 = [(1,2),(1,6),(2,6),(2,5),(3,4),(3,5),(4,6),(5,6),(3,2),(7,3),(4,7),(5,4)]
G2.add_nodes_from(nodes2)
G2.add_edges_from(edges2)
pos2 = {
    1 : (0, 5),
    2 : (2, 3),
    3 : (2,-3),
    4 : (0,-5),
    5 : (-2,-3),
    6 : (-2,3),
    7 : (2,-5)
}
draw_initial(G1, pos1, G2, pos2)
print("Graph 1:")
if is_eulerian(G1):
    print("Eulerian Circuit EXISTS")
    circuit1 = list(nx.eulerian_circuit(G1))
    path1 = [circuit1[0][0]]
    for u, v in circuit1:
        path1.append(v)
    draw_steps_small(G1, pos1, path1, "Graph 1 Steps")
else:
    print("NOT Eulerian")
print("\nGraph 2:")
if is_eulerian(G2):
    print("Eulerian Circuit EXISTS")
    circuit2 = list(nx.eulerian_circuit(G2))
    path2 = [circuit2[0][0]]
    for u, v in circuit2:
        path2.append(v)
    draw_steps_small(G2, pos2, path2, "Graph 2 Steps")
else:
    print("NOT Eulerian")