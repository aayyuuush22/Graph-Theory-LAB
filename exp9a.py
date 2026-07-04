import matplotlib.pyplot as plt
import networkx as nx
def is_connected_manual(adj, nodes):
    visited = set()
    def dfs(v):
        visited.add(v)
        for u in adj[v]:
            if u not in visited:
                dfs(u)
    start = nodes[0]
    dfs(start)
    return len(visited) == len(nodes)
def is_eulerian_manual(nodes, edges):
    adj = {v: [] for v in nodes}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    if not is_connected_manual(adj, nodes):
        return False
    for v in nodes:
        if len(adj[v]) % 2 != 0:
            return False
    return True
def find_eulerian_circuit(nodes, edges):
    adj = {v: [] for v in nodes}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    stack = [nodes[0]]
    path = []
    while stack:
        v = stack[-1]
        if adj[v]:
            u = adj[v].pop()
            adj[u].remove(v)
            stack.append(u)
        else:
            path.append(stack.pop())
    return path[::-1]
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
nodes1 = [1,2,3,4,5,6,7]
edges1 = [(1,3),(1,4),(2,7),(2,6),(2,5),(2,3),(3,7),(3,4)]
G1 = nx.Graph()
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
nodes2 = [1,2,3,4,5,6,7]
edges2 = [(1,2),(1,6),(2,6),(2,5),(3,4),(3,5),(4,6),(5,6),(3,2),(7,3),(4,7),(5,4)]
G2 = nx.Graph()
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
if is_eulerian_manual(nodes1, edges1):
    print("Eulerian Circuit EXISTS")
    path1 = find_eulerian_circuit(nodes1, edges1)
    draw_steps_small(G1, pos1, path1, "Graph 1 Steps")
else:
    print("NOT Eulerian")
print("\nGraph 2:")
if is_eulerian_manual(nodes2, edges2):
    print("Eulerian Circuit EXISTS")
    path2 = find_eulerian_circuit(nodes2, edges2)
    draw_steps_small(G2, pos2, path2, "Graph 2 Steps")
else:
    print("NOT Eulerian")