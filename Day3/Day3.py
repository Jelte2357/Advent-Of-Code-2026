# Imports:
from itertools import combinations

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split("\n")

# Common Part:

# Part 1:
pos_data = [[] for _ in range(len(data))]
for y in range(len(data)):
    for x in range(len(data[y])):
        if data[y][x] == "#":
            pos_data[y].append(x)
  
squares = 0          
for enum, y in enumerate(pos_data):
    combs = combinations(y, 2)
    for comb in combs:
        if enum-comb[0]+comb[1]+1 > len(pos_data):
            continue
        if comb[0] in pos_data[enum-comb[0]+comb[1]] and comb[1] in pos_data[enum-comb[0]+comb[1]]:
            squares += 1

print(squares)

# Part 2:
all_pos = []
for y in range(len(data)):
    for x in range(len(data[y])):
        if data[y][x] == "#":
            all_pos.append((y, x))
            
all_combs = 0
for comb in combinations(all_pos, 2):
    pos_1 = comb[0]
    pos_2 = comb[1]
    if pos_1[0] < pos_2[0] and pos_1[1] <= pos_2[1]: # if on the same Y we calculate square, on same X there is an issue.
        dif_x, dif_y = pos_2[1]-pos_1[1], pos_2[0]-pos_1[0]
        new_pos_1 = (pos_2[0]+dif_x, pos_2[1]-dif_y)
        new_pos_2 = (pos_1[0]+dif_x, pos_1[1]-dif_y)
        if new_pos_1 in all_pos and new_pos_2 in all_pos:
            all_combs += 1
            
print(all_combs)