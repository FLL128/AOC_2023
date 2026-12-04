import networkx

file = open("input.txt","r")
lines = file.read().split("\n")

G = networkx.Graph()
points = {}
lefts = []
rights = []
for line in lines:
    lefts.append(line.split(":")[0])
    rights.append(line.split(":")[1].strip().split())
for i in range(len(lefts)):
    if lefts[i] not in points:
        points[lefts[i]] = rights[i]
    else:
        points[lefts[i]] = points[lefts[i]] + rights[i]
    for point in rights[i]:
        G.add_edge(point,lefts[i])
        if point not in points:
            points[point] = [lefts[i]]
        else:
            points[point] = points[point]+[lefts[i]]

edge_centralities = networkx.edge_betweenness_centrality(G)
edges_to_remove = sorted(edge_centralities, key=edge_centralities.get, reverse=True)[:3]

for edge in edges_to_remove:
    points[edge[0]].remove(edge[1])
    points[edge[1]].remove(edge[0])

q = [edges_to_remove[0][0]]
visited = {}
for point in points:
    visited[point] = False
total = 0
while q != []:
    cur = q.pop()
    if not visited[cur]: total+=1
    visited[cur] = True
    for p in points[cur]:
        if not visited[p]:
            q.append(p)
print(total*(len(points)-total))