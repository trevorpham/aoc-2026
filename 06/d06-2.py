from pathlib import Path
from math import sqrt
from sympy import Matrix
from collections import deque

# 2026 Day 6 Part 2
# Solution: Find and use the affine transformation matrix from an arbitrarily chosen
# orientation of the light grid to the one given in the problem statement.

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
        self.row = -1
        self.col = -1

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

# Shortest distance between start and target light using BFS
def distance_to_target(
        start: Vertex,
        target: Vertex
    ) -> int:
    for id, light in lights.items():
        light.visited = False
        light.distance = -1
    start.distance = 0
    target_id: int = target.id
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u.id]:
            if not v.visited:
                v.visited = True
                v.distance = u.distance + 1
                if v.id == target_id:
                    return v.distance
                q.append(v)
    return -1

# number of vertices (NOT edges) to a side
# my input has 1681 vertices -> 41 vertices to a side
side_length: int = int(sqrt(len(lights)))

corners: list[Vertex] = []
for l in lights:
    if len(adj[l]) == 2:
        corners.append(lights[l])

# find the corners. i arbitrarily set one to the top left and one of the
# orthogonal neighboring corners as the top right
top_left_corner: Vertex = corners[0]
top_left_corner.row = 0
top_left_corner.col = 0
top_right_corner = corners[1] # might be overwritten
# pick the first corner found with side_length distance away from top_left_corner
for i in range(1, len(corners)):
    dist: int = distance_to_target(start=corners[0], target=corners[i])
    if dist == side_length - 1:
        top_right_corner = corners[i]
        top_right_corner.row = 0
        top_right_corner.col = side_length - 1
        break

# do bfs from each corner to calculate original coordinates of lights #1, 2, 3, 2026 
for i in [1, 2, 3, 2026]:
    d_topleft: int = distance_to_target(start=top_left_corner, target=lights[i])
    d_topright: int = distance_to_target(start=top_right_corner, target=lights[i])
    lights[i].row = (d_topleft + d_topright - side_length + 1) // 2
    lights[i].col = d_topleft - lights[i].row

# the coordinates are transformed by A' = M*A where M is an affine transform matrix
# calculate M using the original and transformed coords of lights #1, 2, 3. Then do 
# M * original coords of 2026 to get the final answer.
X = Matrix([[lights[i].row, lights[i].col, 1] for i in [1,2,3]])
Y = Matrix([[47, 30], [29, 59], [56, 35]])
M = X.LUsolve(Y).T

final_2026_position = M * Matrix([lights[2026].row, lights[2026].col, 1])
print(final_2026_position)