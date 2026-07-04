import matplotlib.pyplot as plt
import networkx as nx
plt.figure(figsize=(14, 10))
G1 = nx.Graph()
G2 = nx.Graph()
n1 = [1,2,3,4,5]
n2 = ['a','b','c','d','e']
e1 = {(1,2),(2,3),(3,4),(4,5),(5,1)}
e2 = {('a','c'),('a','d'),('b','d'),('b','e'),('c','e')}
pos_star = {
    'a': (-1,1),
    'b': (0,1),
    'c': (1,0),
    'd': (0,-1),
    'e': (-1,-1)
}
G1.add_nodes_from(n1)
G1.add_edges_from(e1)
plt.subplot(2,2,1)
nx.draw(G1, with_labels=True, node_size=800)
plt.title("Pentagon Graph")
G2.add_nodes_from(n2)
G2.add_edges_from(e2)
plt.subplot(2,2,2)
nx.draw(G2, pos_star, with_labels=True, node_size=800)
plt.title("Star Graph")
G3 = nx.Graph()
G4 = nx.Graph()
n3 = [1,2,3,4,5,6,7,8]
n4 = [1,2,3,4,5,6,7,8]
e3 = {(1,2),(2,3),(3,4),(4,1),
      (5,6),(6,7),(7,8),(8,5),
      (1,5),(4,7)}
e4 = {(1,2),(2,3),(3,4),(4,1),
      (5,6),(6,7),(7,8),(8,5),
      (1,5),(4,8)}
pos_common = {
    1: (-2,2), 2: (2,2), 3: (2,-2), 4: (-2,-2),
    5: (-1,1), 6: (1,1), 7: (1,-1), 8: (-1,-1)
}
G3.add_nodes_from(n3)
G3.add_edges_from(e3)
plt.subplot(2,2,3)
nx.draw(G3, pos_common, with_labels=True, node_size=800)
plt.title("Graph 1")
G4.add_nodes_from(n4)
G4.add_edges_from(e4)
plt.subplot(2,2,4)
nx.draw(G4, pos_common, with_labels=True, node_size=800)
plt.title("Graph 2")
plt.tight_layout()
plt.show()
print("---- First Pair Result ----")
GM1 = nx.isomorphism.GraphMatcher(G1, G2)
if GM1.is_isomorphic():
    print("The Above Graphs are ISOMORPHIC")
    print(GM1.mapping)
else:
    print("The Above Graphs are NOT ISOMORPHIC")
print("\n---- Second Pair Result ----")
GM2 = nx.isomorphism.GraphMatcher(G3, G4)
if GM2.is_isomorphic():
    print("The Above Graphs are ISOMORPHIC")
    print(GM2.mapping)
else:
    print("The Above Graphs are NOT ISOMORPHIC")