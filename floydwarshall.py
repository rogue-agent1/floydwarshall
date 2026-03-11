#!/usr/bin/env python3
"""Floyd-Warshall all-pairs shortest path. Input: 'src dst weight' per line."""
import sys
edges, nodes = [], set()
for line in sys.stdin:
    p = line.split()
    if len(p)>=3: edges.append((p[0],p[1],float(p[2]))); nodes.update([p[0],p[1]])
nodes = sorted(nodes); idx = {n:i for i,n in enumerate(nodes)}; n = len(nodes)
INF = float('inf')
dist = [[INF]*n for _ in range(n)]
for i in range(n): dist[i][i] = 0
for u,v,w in edges: dist[idx[u]][idx[v]] = min(dist[idx[u]][idx[v]], w)
for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k]+dist[k][j] < dist[i][j]: dist[i][j]=dist[i][k]+dist[k][j]
hdr = "     " + " ".join(f"{n:>5}" for n in nodes)
print(hdr)
for i, name in enumerate(nodes):
    row = " ".join(f"{dist[i][j]:5.1f}" if dist[i][j]<INF else "  inf" for j in range(n))
    print(f"{name:>4} {row}")
