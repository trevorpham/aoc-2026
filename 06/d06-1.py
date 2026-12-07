from pathlib import Path
from math import sqrt
from collections import deque

# 2026 Day 6 Part 1
# Solution: Find the middle vertex by performing BFS on each vertex
# until one is found that is located a distance of at most
# the Manhattan distance from the center to any corner (sqrt(num_vertex) - 1)
# Time: O(V^2) with |E| < 4|V|
# Space: Theta(V)

# read input and build adjacency list
# the input contains only unique edges, but a standard
# adjacency list for BFS requires undirected edges to be
# written twice. both (a, b) and (b, a) must be in the list.
input: list[str] = (Path(__file__).parent / "input.txt").read_text().splitlines()

class Vertex:
    def __init__(self, id: int):
        self.id: int = id
        self.visited = False
        self.distance: int = 0

lights: dict[int, Vertex] = {}
adj: dict[int, list[Vertex]] = {}
for line in input:
    split: list[str] = line.split('-')
    current_id: int = int(split[0])
    neighbors: list[int] = [int(x) for x in split[1].split(',')]
    if current_id not in lights:
        lights[current_id] = Vertex(current_id)
    current = lights[current_id]
    for id in neighbors:
        if id not in lights:
            lights[id] = Vertex(id)
        neighbor: Vertex = lights[id]
        adj.setdefault(current_id, []).append(neighbor)
        adj.setdefault(neighbor.id, []).append(current)

# BFS. returns True if distance from a starting light to any other
# light does not exceed max_distance
def is_within_distance(
        V: dict[int, Vertex],
        adj: dict[int, list[Vertex]],
        start: Vertex,
        max_distance: int
    ) -> bool:
    for id, light in V.items():
        light.visited = False
        light.distance = -1
    start.distance = 0
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u.id]:
            if not v.visited:
                if u.distance + 1 > max_distance:
                    return False
                v.visited = True
                v.distance = u.distance + 1
                q.append(v)
    return True

num_vertex: int = len(lights)
max_distance: int = int(sqrt(num_vertex)) - 1
for id in lights:
    v: Vertex = lights[id]
    if is_within_distance(V=lights, adj=adj, start=v, max_distance=max_distance):
        print(f"Found center vertex with id {v.id}")
        break