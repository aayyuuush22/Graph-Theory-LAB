import matplotlib.pyplot as plt
import itertools

# -------- DRAW FUNCTION --------
def draw_graph(nodes, edges, pos, title, subplot):
    plt.subplot(2, 2, subplot)

    # Draw edges
    for (u, v) in edges:
        x = [pos[u][0], pos[v][0]]
        y = [pos[u][1], pos[v][1]]
        plt.plot(x, y)

    # Draw nodes
    for node in nodes:
        plt.scatter(pos[node][0], pos[node][1], s=800)
        plt.text(pos[node][0], pos[node][1], str(node),
                 ha='center', va='center', color='white', weight='bold')

    plt.title(title)
    plt.axis('off')


# -------- ISOMORPHISM CHECK --------
def is_isomorphic(nodes1, edges1, nodes2, edges2):
    if len(nodes1) != len(nodes2) or len(edges1) != len(edges2):
        return False, None

    nodes1 = list(nodes1)
    nodes2 = list(nodes2)

    edges1_set = set(tuple(sorted(e)) for e in edges1)

    for perm in itertools.permutations(nodes2):
        mapping = dict(zip(nodes1, perm))

        mapped_edges = set(
            tuple(sorted((mapping[u], mapping[v])))
            for (u, v) in edges1
        )

        edges2_set = set(tuple(sorted(e)) for e in edges2)

        if mapped_edges == edges2_set:
            return True, mapping

    return False, None


# -------- PLOTTING --------
plt.figure(figsize=(14, 10))

# -------- Graph 1 (Pentagon) --------
n1 = [1,2,3,4,5]
e1 = {(1,2),(2,3),(3,4),(4,5),(5,1)}
pos1 = {
    1:(0,1), 2:(1,2), 3:(2,1),
    4:(1.5,0), 5:(0.5,0)
}
draw_graph(n1, e1, pos1, "Pentagon Graph", 1)

# -------- Graph 2 (Star-like) --------
n2 = ['a','b','c','d','e']
e2 = {('a','c'),('a','d'),('b','d'),('b','e'),('c','e')}
pos2 = {
    'a': (-1,1),
    'b': (0,1),
    'c': (1,0),
    'd': (0,-1),
    'e': (-1,-1)
}
draw_graph(n2, e2, pos2, "Star Graph", 2)

# -------- Graph 3 --------
n3 = [1,2,3,4,5,6,7,8]
e3 = {(1,2),(2,3),(3,4),(4,1),
      (5,6),(6,7),(7,8),(8,5),
      (1,5),(4,7)}
pos_common = {
    1: (-2,2), 2: (2,2), 3: (2,-2), 4: (-2,-2),
    5: (-1,1), 6: (1,1), 7: (1,-1), 8: (-1,-1)
}
draw_graph(n3, e3, pos_common, "Graph 1", 3)

# -------- Graph 4 --------
n4 = [1,2,3,4,5,6,7,8]
e4 = {(1,2),(2,3),(3,4),(4,1),
      (5,6),(6,7),(7,8),(8,5),
      (1,5),(4,8)}
draw_graph(n4, e4, pos_common, "Graph 2", 4)

plt.tight_layout()
plt.show()

# -------- RESULTS --------
print("---- First Pair Result ----")
iso1, map1 = is_isomorphic(n1, e1, n2, e2)
if iso1:
    print("The Above Graphs are ISOMORPHIC")
    print(map1)
else:
    print("The Above Graphs are NOT ISOMORPHIC")

print("\n---- Second Pair Result ----")
iso2, map2 = is_isomorphic(n3, e3, n4, e4)
if iso2:
    print("The Above Graphs are ISOMORPHIC")
    print(map2)
else:
    print("The Above Graphs are NOT ISOMORPHIC")