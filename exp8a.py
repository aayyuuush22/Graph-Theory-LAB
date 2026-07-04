import matplotlib.pyplot as plt
nodes1=[1,2,3,4,5,6,7]
edges1=[(1,3),(1,4),(2,7),(2,6),(2,5),(2,3),(3,7),(3,4)]
pos1={
1:(0,6),
2:(3,4),
3:(4,0),
4:(3,-4),
5:(-3,-4),
6:(-3,-2),
7:(-3,2)
}
nodes2=[1,2,3,4,5,6]
edges2=[(1,2),(1,6),(2,6),(2,5),(3,4),(3,5),(4,6),(5,6)]
pos2={
1:(0,5),
2:(2,3),
3:(2,-3),
4:(0,-5),
5:(-2,-3),
6:(-2,3)
}
def adjacency_list(nodes,edges):
    adj={}
    for n in nodes:
        adj[n]=[]
    for u,v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj
def find_cycles(nodes,adj):
    cycles=[]
    def dfs(start,current,visited,path):
        for neighbor in adj[current]:
            if neighbor==start and len(path)>=3:
                cycle=sorted(path)
                if cycle not in cycles:
                    cycles.append(cycle)
            elif neighbor not in visited:
                dfs(start,neighbor,visited|{neighbor},path+[neighbor])
    for node in nodes:
        dfs(node,node,{node},[node])
    return cycles
def get_largest_cycle(nodes,edges):
    adj=adjacency_list(nodes,edges)
    cycles=find_cycles(nodes,adj)
    if not cycles:
        return []
    return max(cycles,key=len)
def draw_graph(nodes,edges,pos,ax,node_color,highlight_color,highlight_edges=[]):
    for u,v in edges:
        x=[pos[u][0],pos[v][0]]
        y=[pos[u][1],pos[v][1]]
        if (u,v) in highlight_edges or (v,u) in highlight_edges:
            ax.plot(x,y,color=highlight_color,linewidth=4)
        else:
            ax.plot(x,y,color="black")
    for n in nodes:
        ax.scatter(pos[n][0],pos[n][1],s=900,color=node_color)
        ax.text(pos[n][0],pos[n][1],str(n),ha='center',va='center')
    ax.set_xticks([])
    ax.set_yticks([])
    ax.axis("off")
def analyze_graph(nodes,edges,pos,row,name):
    largest_cycle=get_largest_cycle(nodes,edges)
    print("\n"+name)
    print("Maximum Closed Path :",largest_cycle)
    print("Maximum Closed Trail:",largest_cycle)
    closed_walk=largest_cycle+[largest_cycle[0]]
    print("Maximum Closed Walk :",closed_walk)
    cycle_edges=[]
    for i in range(len(largest_cycle)):
        u=largest_cycle[i]
        v=largest_cycle[(i+1)%len(largest_cycle)]
        cycle_edges.append((u,v))
    draw_graph(nodes,edges,pos,axes[row,0],"pink","black")
    axes[row,0].set_title(name)
    draw_graph(nodes,edges,pos,axes[row,1],"lightgreen","red",cycle_edges)
    axes[row,1].set_title("Maximum Closed Path")
    draw_graph(nodes,edges,pos,axes[row,2],"orange","blue",cycle_edges)
    axes[row,2].set_title("Maximum Closed Trail")
    draw_graph(nodes,edges,pos,axes[row,3],"violet","green",cycle_edges)
    axes[row,3].set_title("Maximum Closed Walk")
fig,axes=plt.subplots(2,4,figsize=(22,12))
analyze_graph(nodes1,edges1,pos1,0,"Graph 1")
analyze_graph(nodes2,edges2,pos2,1,"Graph 2")
plt.tight_layout()
plt.show()