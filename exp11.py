import matplotlib.pyplot as plt
import networkx as nx
def greedy_colouring(G):
    colours = ["R", "G", "B", "Y", "O", "P"]
    result = {}
    for node in G.nodes():
        used_colours = set()
        for neighbor in G.neighbors(node):
            if neighbor in result:
                used_colours.add(result[neighbor])
        for colour in colours:
            if colour not in used_colours:
                result[node] = colour
                break
    chromatic_number = len(set(result.values()))
    return result, chromatic_number
G = nx.Graph()
nodes = [1, 2, 3, 4, 5, 6, 7]
edges = [
    (1,7), (1,6),
    (2,3), (2,5),
    (3,4), (3,7),
    (4,5), (4,6)
]
G.add_nodes_from(nodes)
G.add_edges_from(edges)
pos = {
    1: (0, 4),
    2: (3, 2),
    3: (3, -2),
    4: (1, -4),
    5: (-1, -4),
    6: (-3, -1),
    7: (-3, 2)
}
colouring, chromatic_number = greedy_colouring(G)
print("GREEDY GRAPH COLOURING")
for v in colouring:
    print(f"Vertex {v} --> {colouring[v]}")
print("Chromatic Number =", chromatic_number)
plt.figure(figsize=(6,6))
nx.draw(
    G,
    pos,
    with_labels=False,
    node_color="lightblue",
    node_size=1200,
    edge_color="black"
)
labels = {}
for node in G.nodes():
    labels[node] = f"{node}\n{colouring[node]}"
nx.draw_networkx_labels(
    G,
    pos,
    labels=labels,
    font_size=10,
    font_weight="bold"
)
plt.title(f"Greedy Graph Colouring\nChromatic Number = {chromatic_number}")
plt.axis('off')
plt.show()