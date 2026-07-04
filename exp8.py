import matplotlib.pyplot as plt
import networkx as nx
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
nodes2 = [1,2,3,4,5,6]
edges2 = [(1,2),(1,6),(2,6),(2,5),(3,4),(3,5),(4,6),(5,6)]
G2.add_nodes_from(nodes2)
G2.add_edges_from(edges2)
pos2 = {
    1 : (0, 5),
    2 : (2, 3),
    3 : (2,-3),
    4 : (0,-5),
    5 : (-2,-3),
    6 : (-2,3)
}
def get_largest_cycle(G):
    cycles = nx.cycle_basis(G)
    if not cycles:
        return []
    max_cycle = max(cycles, key=len)
    return max_cycle
def draw_graph_analysis(G, pos, row, name):
    largest_cycle = get_largest_cycle(G)
    print(f"\n{name}")
    print("Maximum Closed Path :", largest_cycle)
    print("Maximum Closed Trail:", largest_cycle)
    closed_walk = largest_cycle + [largest_cycle[0]]
    print("Maximum Closed Walk :", closed_walk)
    cycle_edges = []
    for i in range(len(largest_cycle)):
        u = largest_cycle[i]
        v = largest_cycle[(i+1) % len(largest_cycle)]
        cycle_edges.append((u, v))
    nx.draw(
        G, pos,
        ax=axes[row,0],
        with_labels=True,
        node_color="pink",
        node_size=900,
        edge_color="black"
    )
    axes[row,0].set_title(f"{name}")
    nx.draw(
        G, pos,
        ax=axes[row,1],
        with_labels=True,
        node_color="lightgreen",
        node_size=900,
        edge_color="gray"
    )
    nx.draw_networkx_edges(
        G, pos,
        edgelist=cycle_edges,
        edge_color="red",
        width=4,
        ax=axes[row,1]
    )
    axes[row,1].set_title("Maximum Closed Path")
    nx.draw(
        G, pos,
        ax=axes[row,2],
        with_labels=True,
        node_color="orange",
        node_size=900,
        edge_color="gray"
    )
    nx.draw_networkx_edges(
        G, pos,
        edgelist=cycle_edges,
        edge_color="blue",
        width=4,
        ax=axes[row,2]
    )
    axes[row,2].set_title("Maximum Closed Trail")
    nx.draw(
        G, pos,
        ax=axes[row,3],
        with_labels=True,
        node_color="violet",
        node_size=900,
        edge_color="gray"
    )
    nx.draw_networkx_edges(
        G, pos,
        edgelist=cycle_edges,
        edge_color="green",
        width=4,
        ax=axes[row,3]
    )
    axes[row,3].set_title("Maximum Closed Walk")
fig, axes = plt.subplots(2, 4, figsize=(22,12))
draw_graph_analysis(G1, pos1, 0, "Graph 1")
draw_graph_analysis(G2, pos2, 1, "Graph 2")
plt.tight_layout()
plt.show()