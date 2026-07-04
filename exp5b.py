import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
n = int(input("Enter number of vertices: "))
print("Enter the adjacency matrix:")
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)
adj_matrix = np.array(matrix)
edges = []
for i in range(n):
    for j in range(i+1,n):
        if adj_matrix[i][j] == 1:
            edges.append((i,j))
print("Edges of Original Graph:", edges)
L = nx.Graph()
for e in edges:
    L.add_node(e)
for i in range(len(edges)):
    for j in range(i+1,len(edges)):
        e1 = edges[i]
        e2 = edges[j]
        if (e1[0] in e2) or (e1[1] in e2):
            L.add_edge(e1,e2)
G = nx.from_numpy_array(adj_matrix)
plt.figure(figsize=(10,5))
plt.suptitle("Conversion of Graph to Line Graph")
plt.subplot(1,2,1)
nx.draw(G, with_labels=True, node_color="lightblue")
plt.title("Original Graph")
plt.subplot(1,2,2)
nx.draw(L, with_labels=True, node_color="lightgreen")
plt.title("Line Graph")
plt.tight_layout()
plt.show()