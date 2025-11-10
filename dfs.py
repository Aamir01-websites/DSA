def dfs(graph,start,visited):
    visited.append(start)
    for neighbour in graph[start]:
        if neighbour not in visited:
            dfs(graph,neighbour,visited)

graph={
    '1':['2','5'],
    '2':['3','4'],
    '3':[],
    '4':[],
    '5':[]
}

visited=[]

dfs(graph,'1',visited)

print(visited)