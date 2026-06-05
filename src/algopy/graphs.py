from __future__ import annotations

import heapq
from collections import deque, defaultdict
from typing import Hashable

Graph = dict[Hashable, list[Hashable]]
WeightedGraph = dict[Hashable, list[tuple[Hashable, float]]]


def bfs(graph: Graph, source: Hashable) -> dict[Hashable, int]:
    dist = {source: 0}
    q = deque([source])
    while q:
        u = q.popleft()
        for v in graph.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def dfs_order(graph: Graph, source: Hashable) -> list[Hashable]:
    seen, order = set(), []
    def dfs(u):
        seen.add(u); order.append(u)
        for v in graph.get(u, []):
            if v not in seen: dfs(v)
    dfs(source)
    return order


def dijkstra(graph: WeightedGraph, source: Hashable) -> dict[Hashable, float]:
    dist = {source: 0.0}
    pq = [(0.0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]: continue
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, float('inf')):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def topological_sort(graph: Graph) -> list[Hashable]:
    indeg = defaultdict(int)
    nodes = set(graph)
    for u, nbrs in graph.items():
        for v in nbrs:
            indeg[v] += 1; nodes.add(v)
    q = deque([u for u in nodes if indeg[u] == 0])
    order = []
    while q:
        u = q.popleft(); order.append(u)
        for v in graph.get(u, []):
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    if len(order) != len(nodes):
        raise ValueError('graph has a cycle')
    return order
