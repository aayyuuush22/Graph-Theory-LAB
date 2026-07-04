import matplotlib.pyplot as plt
def addedge(g,u,v):
    g[u].append(v)
    g[v].append(u)
def hamiltonian(g,path,n):
    if len(path)==n:
        if path[0] in g[path[-1]]:
            path.append(path[0])
            return path
        return None
    for i in g[path[-1]]:
        if i not in path:
            r=hamiltonian(g,path+[i],n)
            if r:
                return r
    return None
def findham(g,n):
    for i in g:
        r=hamiltonian(g,[i],n)
        if r:
            return r
    return None
def drawgraph(g,pos,title,ax,c):
    for i in g:
        x,y=pos[i]
        ax.scatter(x,y,s=500,color=c)
        ax.text(x,y,str(i),ha='center',va='center')
    for i in g:
        for j in g[i]:
            if i<j:
                x1,y1=pos[i]
                x2,y2=pos[j]
                ax.plot([x1,x2],[y1,y2],'black')
    ax.set_title(title)
    ax.axis('off')
def drawsteps(g,pos,path,title):
    e=list(zip(path,path[1:]))
    n=len(e)
    cols=4
    rows=(n//cols)+(n%cols>0)
    fig,axes=plt.subplots(rows,cols,figsize=(12,3*rows))
    axes=axes.flatten()
    for i in range(n):
        ax=axes[i]
        drawgraph(g,pos,"",ax,"lightgray")
        for u,v in e[:i+1]:
            x1,y1=pos[u]
            x2,y2=pos[v]
            ax.plot([x1,x2],[y1,y2],'red',linewidth=2)
        ax.set_title(f"S{i+1}",fontsize=8)
    for j in range(n,len(axes)):
        axes[j].axis('off')
    fig.suptitle(title)
    plt.tight_layout()
    plt.show()
g1={
1:[],2:[],3:[],4:[],5:[],6:[],7:[]
}
e1=[
(1,3),(1,4),(2,7),(2,6),
(2,5),(2,3),(3,7),(3,4)
]
for u,v in e1:
    addedge(g1,u,v)
pos1={
1:(0,6),
2:(3,4),
3:(4,0),
4:(3,-4),
5:(-3,-4),
6:(-3,-2),
7:(-3,2)
}
g2={
1:[],2:[],3:[],4:[],5:[],6:[],7:[]
}
e2=[
(1,2),(1,6),(2,6),(2,5),
(3,4),(3,5),(4,6),(5,6),
(3,2),(7,3),(4,7),(5,4)
]
for u,v in e2:
    addedge(g2,u,v)
pos2={
1:(0,5),
2:(2,3),
3:(2,-3),
4:(0,-5),
5:(-2,-3),
6:(-2,3),
7:(2,-5)
}
fig,axes=plt.subplots(1,2,figsize=(8,4))
drawgraph(g1,pos1,"Graph 1",axes[0],"lightblue")
drawgraph(g2,pos2,"Graph 2",axes[1],"lightgreen")
plt.tight_layout()
plt.show()
print("Graph 1:")
h1=findham(g1,7)
if h1:
    print("Hamiltonian Circuit EXISTS")
    print("Circuit:",h1)
    drawsteps(g1,pos1,h1,"Graph 1 Hamiltonian Steps")
else:
    print("NO Hamiltonian Circuit")
print("\nGraph 2:")
h2=findham(g2,7)
if h2:
    print("Hamiltonian Circuit EXISTS")
    print("Circuit:",h2)
    drawsteps(g2,pos2,h2,"Graph 2 Hamiltonian Steps")
else:
    print("NO Hamiltonian Circuit")