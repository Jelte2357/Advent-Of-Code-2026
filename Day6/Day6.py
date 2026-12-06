# Imports:
from math import sqrt
import numpy as np

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split("\n")
    
# Common Part:
connections = {}
for line in data:
    p1, pX = line.split("-")
    pX_l = set(pX.split(","))
    connections[p1] = connections.get(p1, set()) | pX_l
    for pN in pX_l:
        connections[pN] = connections.get(pN, set()) | set([p1])

# Part 1:
gridsize = round(sqrt(len(connections)))
midpoint = gridsize//2 # Gets rounded down but is good cuz 0-index

# Get any of the corners
cur_point = min(connections, key=lambda x: len(connections[x]))
used = set([cur_point])

for _ in range(midpoint):
    cur_min_used = connections[cur_point] - used
    used.update(connections[cur_point])
    (cur_point,) = set.intersection(*[connections[x]-used for x in cur_min_used])
    used.add(cur_point)

print(cur_point)

# Part 2:
id1, id2, id3 = (47, 30), (29,59), (56, 35)
lookfor = 2026

grid = np.zeros((gridsize, gridsize))

cur_point = min(connections, key=lambda x: len(connections[x]))
grid[0,0] = cur_point
grid[0,1] = list(connections[cur_point])[0]
used = set([str(int(grid[0,0])), str(int(grid[0,1]))])

# Yes I could've done it without going around but I realised that after I made it already
for x_dif in range(2, gridsize):
    connections_to_prev = connections[str(int(grid[0, x_dif-1]))] - used
    next_conn = [conn for conn in connections_to_prev if len(connections[conn]) <= 3]
    used.update(next_conn)
    grid[0, x_dif] = next_conn[0]
    
for y_dif in range(1, gridsize):
    connections_to_prev = connections[str(int(grid[y_dif-1, -1]))] - used
    next_conn = [conn for conn in connections_to_prev if len(connections[conn]) <= 3]
    used.update(next_conn)
    grid[y_dif, -1] = next_conn[0]
    
for x_dif in range(gridsize-2, -1, -1):
    connections_to_prev = connections[str(int(grid[-1, x_dif+1]))] - used
    next_conn = [conn for conn in connections_to_prev if len(connections[conn]) <= 3]
    used.update(next_conn)
    grid[-1, x_dif] = next_conn[0]
    
for y_dif in range(gridsize-2, 0, -1):
    connections_to_prev = connections[str(int(grid[y_dif+1, 0]))] - used
    next_conn = [conn for conn in connections_to_prev if len(connections[conn]) <= 3]
    used.update(next_conn)
    grid[y_dif, 0] = next_conn[0]

for x in range(1, gridsize-1):
    for y in range(1, gridsize-1):
        x_conn = connections[str(int(grid[y, x-1]))] - used
        y_conn = connections[str(int(grid[y-1, x]))] - used
        (next_pos,) = (x_conn & y_conn) - used
        used.add(next_pos)
        grid[y,x] = next_pos

locations = {}

def diff(p1, p2):
    return p1[0]-p2[0], p1[1]-p2[1]
def add(p1, p2):
    return p1[0]+p2[0], p1[1]+p2[1]

for i in range(8):
    for x in range(gridsize):
        for y in range(gridsize):
            if grid[y, x] in [1,2,3,lookfor]:
                locations[int(grid[y,x])] = (y,x)

    if diff(locations[1], locations[2]) == diff(id1, id2) and \
    diff(locations[1], locations[3]) == diff(id1, id3) and \
    diff(locations[2], locations[3]) == diff(id2, id3):
        break

    grid = np.rot90(grid)
    if i == 3:
        grid = grid.T

print(*add(diff(locations[lookfor], locations[1]), id1), sep=",")