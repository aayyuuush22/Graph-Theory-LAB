import matplotlib.pyplot as plt
def draw_graph(nodes, edges, pos, title, subplot, color):
    plt.subplot(2, 2, subplot)
    for (u, v) in edges:
        x = [pos[u][0], pos[v][0]]
        y = [pos[u][1], pos[v][1]]
        plt.plot(x, y)
    for node in nodes:
        plt.scatter(pos[node][0], pos[node][1], s=800, color=color)
        plt.text(pos[node][0], pos[node][1], str(node),
                 ha='center', va='center', color='white', weight='bold')
    plt.title(title)
    plt.axis('off')
nodes = [1,2,3,4,5,6,7,8,9,10]
edges = [(1,2),(2,3),(3,4),(4,5),(5,1),
         (6,7),(7,8),(8,9),(9,10),(10,6),
         (1,6),(2,7),(3,8),(4,9),(5,10)]
pos = {
    1:(3,5.5), 2:(5.5,4), 3:(4.5,1), 4:(1.5,1), 5:(0.5,4),
    6:(3,4.5), 7:(4.5,3.5), 8:(4,2), 9:(2,2), 10:(1.5,3.5)
}
plt.figure(figsize=(12,10))
a = int(input("Enter the edges one vertex to delete: "))
b = int(input("Enter the edges second vertex to delete: "))
draw_graph(nodes, edges, pos, "Original Graph", 1, "pink")
subset = [2,3,4,5,7,8,9,10]
induced_edges = []
for (u, v) in edges:
    if u in subset and v in subset:
        induced_edges.append((u, v))
draw_graph(subset, induced_edges, pos, "Induced Subgraph",2, "red")
spanning_edges = [(1,2),(2,3),(3,4),(4,5),
                  (5,10),(10,9),(9,8),(8,7),
                  (7,6),(6,1)]
draw_graph(nodes, spanning_edges, pos, "Spanning Subgraph", 3, "blue")
edge_deleted = []
for (u, v) in edges:
    if not ((u == a and v == b) or (u == b and v == a)):
        edge_deleted.append((u, v))
draw_graph(nodes, edge_deleted, pos, "Edge Deleted Subgraph", 4, "green")
plt.tight_layout()
plt.show()