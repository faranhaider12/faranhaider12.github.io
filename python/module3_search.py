"""Module 3 — BFS, DFS and uniform-cost search on weighted graphs.
Run: python module3_search.py
"""
from collections import deque
from heapq import heappush, heappop
from math import inf

def search(graph, start, goal, algorithm="BFS"):
    if algorithm not in {"BFS", "DFS", "UCS"}:
        raise ValueError("algorithm must be BFS, DFS or UCS")
    if start not in graph or goal not in graph:
        return None, 0
    frontier = deque([(start, [start], 0)])
    best = {start: 0}
    expanded = 0
    while frontier:
        if algorithm == "UCS":
            # Use a heap represented by a list for a concise reference implementation.
            items = list(frontier); frontier.clear()
            items.sort(key=lambda item: item[2])
            node, path, cost = items.pop(0)
            frontier.extend(items)
        elif algorithm == "DFS":
            node, path, cost = frontier.pop()
        else:
            node, path, cost = frontier.popleft()
        if algorithm == "UCS" and cost > best.get(node, inf):
            continue
        expanded += 1
        if node == goal:
            return (path, cost), expanded
        for nxt, weight in graph.get(node, []):
            if weight < 0:
                raise ValueError("UCS requires non-negative edge costs")
            if nxt in path:
                continue
            new_cost = cost + weight
            if algorithm != "UCS" or new_cost < best.get(nxt, inf):
                best[nxt] = new_cost
                frontier.append((nxt, path + [nxt], new_cost))
    return None, expanded

if __name__ == "__main__":
    graph = {"S":[("A",2),("B",1)],"A":[("G",8)],"B":[("C",2)],"C":[("G",3)],"G":[]}
    for alg in ("BFS", "DFS", "UCS"):
        print(alg, search(graph, "S", "G", alg))
