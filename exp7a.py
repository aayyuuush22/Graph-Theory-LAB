import matplotlib.pyplot as plt
graph = {
    1: [(2,4), (3,2)],
    2: [(1,4), (3,1), (4,5)],
    3: [(1,2), (2,1), (4,8), (5,10)],
    4: [(2,5), (3,8), (5,2), (6,6)],
    5: [(3,10), (4,2), (6,3)],
    6: [(4,6), (5,3)]
}
pos = {
    1:(0,2), 2:(2,3), 3:(2,1),
    4:(4,2), 5:(6,1), 6:(6,3)
}
def dijkstra_steps(graph, start):
    dist = {node: float('inf') for node in graph}
    visited = {node: False for node in graph}
    parent = {node: None for node in graph}
    dist[start] = 0
    steps = []
    total = 0
    for _ in range(len(graph)):
        min_node = None
        min_val = float('inf')
        for node in graph:
            if not visited[node] and dist[node] < min_val:
                min_val = dist[node]
                min_node = node
        visited[min_node] = True
        for neigh, w in graph[min_node]:
            if not visited[neigh] and dist[min_node] + w < dist[neigh]:
                dist[neigh] = dist[min_node] + w
                parent[neigh] = min_node
        steps.append((min_node, dict(dist), dict(parent)))
    return steps
steps = dijkstra_steps(graph, 1)
plt.figure(figsize=(14,8))
for i, (current, dist, parent) in enumerate(steps):
    plt.subplot(2,3,i+1)
    for node in graph:
        for neigh, w in graph[node]:
            x1,y1 = pos[node]
            x2,y2 = pos[neigh]
            plt.plot([x1,x2],[y1,y2], linestyle='dashed', color='gray')
            plt.text((x1+x2)/2, (y1+y2)/2, str(w), fontsize=9)
    for node in parent:
        if parent[node]:
            x1,y1 = pos[node]
            x2,y2 = pos[parent[node]]
            plt.plot([x1,x2],[y1,y2], color='blue', linewidth=3)
    for node,(x,y) in pos.items():
        plt.scatter(x, y, s=300, color='red')
        d = dist[node] if dist[node] != float('inf') else "∞"
        plt.text(x, y, f"{node}\n{d}", ha='center', va='center', color='white')
    plt.title(f"Step {i+1}\nVisit {current}", fontsize=12)
    plt.axis('off')
plt.tight_layout()
plt.show()