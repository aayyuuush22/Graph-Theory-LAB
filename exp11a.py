import matplotlib.pyplot as plt
def greedy_colouring(vertices, adjacency_list):
    colours = ["R", "G", "B", "Y", "O", "P"]
    result = {}
    for node in vertices:
        used_colours = set()
        for neighbor in adjacency_list[node]:
            if neighbor in result:
                used_colours.add(result[neighbor])
        for colour in colours:
            if colour not in used_colours:
                result[node] = colour
                break
    chromatic_number = len(set(result.values()))
    return result, chromatic_number
vertices = [1, 2, 3, 4, 5, 6, 7]
edges = [
    (1,7), (1,6),
    (2,3), (2,5),
    (3,4), (3,7),
    (4,5), (4,6)
]
adjacency_list = {}
for vertex in vertices:
    adjacency_list[vertex] = []
for u, v in edges:
    adjacency_list[u].append(v)
    adjacency_list[v].append(u)
pos = {
    1: (0, 4),
    2: (3, 2),
    3: (3, -2),
    4: (1, -4),
    5: (-1, -4),
    6: (-3, -1),
    7: (-3, 2)
}
colouring, chromatic_number = greedy_colouring(vertices, adjacency_list)
print("GREEDY GRAPH COLOURING")
for v in colouring:
    print(f"Vertex {v} --> {colouring[v]}")
print("Chromatic Number =", chromatic_number)
plt.figure(figsize=(6,6))
for u, v in edges:
    x_values = [pos[u][0], pos[v][0]]
    y_values = [pos[u][1], pos[v][1]]
    plt.plot(x_values, y_values, color='black')
for node in vertices:
    x, y = pos[node]
    circle = plt.Circle((x, y), 0.5, color='lightblue')
    plt.gca().add_patch(circle)
    plt.text(
        x,
        y,
        f"{node}\n{colouring[node]}",
        fontsize=10,
        ha='center',
        va='center',
        fontweight='bold'
    )
plt.title(f"Greedy Graph Colouring\nChromatic Number = {chromatic_number}")
plt.axis('equal')
plt.axis('off')
plt.show()