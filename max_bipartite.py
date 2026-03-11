#!/usr/bin/env python3
"""Maximum bipartite matching — Hopcroft-Karp. Zero deps."""
from collections import deque

def hopcroft_karp(n_left, n_right, adj):
    """adj[u] = list of right nodes that left node u connects to."""
    match_l = [-1]*n_left; match_r = [-1]*n_right
    INF = float('inf')
    def bfs():
        dist = [INF]*n_left; queue = deque()
        for u in range(n_left):
            if match_l[u] == -1: dist[u] = 0; queue.append(u)
        found = False
        while queue:
            u = queue.popleft()
            for v in adj[u]:
                w = match_r[v]
                if w == -1: found = True
                elif dist[w] == INF: dist[w] = dist[u]+1; queue.append(w)
        return found, dist
    def dfs(u, dist):
        for v in adj[u]:
            w = match_r[v]
            if w == -1 or (dist[w] == dist[u]+1 and dfs(w, dist)):
                match_l[u] = v; match_r[v] = u; return True
        dist[u] = INF; return False
    matching = 0
    while True:
        found, dist = bfs()
        if not found: break
        for u in range(n_left):
            if match_l[u] == -1:
                if dfs(u, dist): matching += 1
    return matching, match_l, match_r

def test():
    # Job assignment: 3 workers, 3 jobs
    adj = {0: [0,1], 1: [0,2], 2: [1]}
    m, ml, mr = hopcroft_karp(3, 3, adj)
    assert m == 3, f"Should match all 3, got {m}"
    # Incomplete matching
    adj2 = {0: [0], 1: [0], 2: [0]}
    m2, _, _ = hopcroft_karp(3, 1, adj2)
    assert m2 == 1
    print(f"Matching: {m}, assignments: {list(enumerate(ml))}")
    print("All tests passed!")

if __name__ == "__main__": test()
