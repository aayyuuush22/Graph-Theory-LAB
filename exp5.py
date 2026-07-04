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
G = nx.from_numpy_array(adj_matrix)
L = nx.line_graph(G)
plt.figure(figsize=(10,5))
plt.suptitle("Conversion of Graph to Line Graph", fontsize=14)
plt.subplot(1,2,1)
nx.draw(G, with_labels=True, node_color="lightblue")
plt.title("Original Graph")
plt.subplot(1,2,2)
nx.draw(L, with_labels=True, node_color="lightgreen")
plt.title("Line Graph")
plt.tight_layout()
plt.show()
