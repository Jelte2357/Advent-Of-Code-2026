# Imports:
import numpy as np

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split("\n")
    
# Common Part:
og_data = [list(x) for x in data]
np_data = np.array(og_data)

def in_bounds(y, x, grid):
    return (0 <= x < grid.shape[0]) and (0 <= y < grid.shape[1])

def get_pos(y, x, grid) -> str:
    if in_bounds(y, x, grid):
        return grid[y, x]
    else:
        return "#"

def connecting(dif_y, dif_x, loose):
    if dif_x != 0 and dif_y != 0:
        raise ValueError
    if dif_y == 1: 
        return "L|J" + "."*loose
    if dif_y == -1:
        return "F|7" + "."*loose
    if dif_x == 1:
        return "7-J" + "."*loose
    if dif_x == -1:
        return "F-L" + "."*loose
    
    raise ValueError
    
def get_surrounding_connecting(y, x, grid, loose):
    connecting_l = []
    for dif_y in [-1, 1]:
        if get_pos(y+dif_y, x, grid) in connecting(dif_y, 0, loose):
            connecting_l.append((dif_y, 0))
    for dif_x in [-1, 1]:
        if get_pos(y, x+dif_x, grid) in connecting(0, dif_x, loose):
            connecting_l.append((0, dif_x))
            
    return connecting_l
    
def between(dif_y1, dif_x1, dif_y2, dif_x2):
    dif_x1, dif_x2 = sorted((dif_x1, dif_x2))
    dif_y1, dif_y2 = sorted((dif_y1, dif_y2))
    pos_l = [dif_y1, dif_y2, dif_x1, dif_x2]
    
    if pos_l == [-1,1, 0,0]:
        return "|"
    elif pos_l == [0,0, -1,1]:
        return "-"
    elif pos_l == [-1,0, 0,1]:
        return "L"
    elif pos_l == [-1,0, -1,0]:
        return "J"
    elif pos_l == [0,1, 0,1]:
        return "F"
    elif pos_l == [0,1, -1,0]:
        return "7"
    else:
        raise ValueError(pos_l)
    
def update_grid(grid):
    for y in range(grid.shape[0]):
        for x in range(grid.shape[1]):
            if grid[y,x] == ".":
                surrounding_loose = get_surrounding_connecting(y, x, grid, True)
                if len(surrounding_loose) == 2:
                    grid[y, x] = between(*surrounding_loose[0], *surrounding_loose[1])
                
                surrounding_tight = get_surrounding_connecting(y, x, grid, False)
                if len(surrounding_tight) == 2:
                    grid[y, x] = between(*surrounding_tight[0], *surrounding_tight[1])
    return grid

def keep_updating_grid(grid):
    use_data = grid.copy()
    prev_use_data = np.zeros(use_data.shape)
    while True:
        use_data = update_grid(use_data)
        if use_data.tolist() == prev_use_data.tolist():
            break
        prev_use_data = use_data.copy()
    
    return use_data

def calculate_time(grid):  
    costs = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13
    }

    total_time = 0
    for y in range(grid.shape[0]):
        for x in range(grid.shape[1]):
            location_cost = (1 + y + 1000 * x)
            total_time += costs.get(grid[y,x], 0) * location_cost
    
    return total_time

# Part 1:
out_grid = keep_updating_grid(np_data)
print(calculate_time(out_grid))

# Part 2:
use_data = out_grid

def next_loc(char, dif_loc):
    if char == "|":
        return (1, 0) if dif_loc != (-1,0) else (-1, 0)
    if char == "-":
        return (0,1) if dif_loc != (0,-1) else (0,-1)
    
    if char == "L":
        return (-1, 0) if dif_loc != (1,0) else (0, 1)
    if char == "F":
        return (0,1) if dif_loc != (0,-1) else (1,0)
    if char == "7":
        return (1,0) if dif_loc != (-1,0) else (0,-1)
    if char == "J":
        return (0,-1) if dif_loc != (0,1) else (-1,0)

    raise ValueError

def has_invalid_loop(grid):
    all_visited = set()
    for y in range(grid.shape[0]):
        for x in range(grid.shape[1]):
            if (y,x) in all_visited:
                continue
            
            visited = set([(y,x)])
            new_loc = (y,x)
            dif_loc = (0,0)
            
            while grid[*new_loc] not in ".#":
                all_visited.add(new_loc)
                dif_loc = next_loc(grid[*new_loc], dif_loc)
                new_loc = (new_loc[0]+dif_loc[0], new_loc[1]+dif_loc[1])
                
                if new_loc in visited:
                    if len(visited) == grid.shape[0] * grid.shape[1] - np.count_nonzero(grid == "#"):
                        return False
                    else:
                        return True
                visited.add(new_loc)
    return False
                

def run_permutations(y, x, grid):
    use_grid = grid.copy()
    surrounding_loose = set(get_surrounding_connecting(y, x, use_grid, True))
    surrounding_tight = get_surrounding_connecting(y, x, use_grid, False)
    surrounding_loose -= set(surrounding_tight)
    
    valid_combinations = set()
    for sur_tight in surrounding_tight: # should only be one but to be sure I just do a for loop - saves on if check also
        for sur_dir in surrounding_loose:
            curcomb = (sur_tight, sur_dir)
            valid_combinations.add(curcomb)
            
            tmp_grid = use_grid.copy()
            tmp_grid[y,x] = between(*sur_tight, *sur_dir)
            tmp_grid = keep_updating_grid(tmp_grid)
            if has_invalid_loop(tmp_grid):
                valid_combinations.remove(curcomb)
                
    if len(valid_combinations) == 1:
        p1, p2 = valid_combinations.pop()
        return between(*p1, *p2)
    else:
        return

# You don't actually need to inspect-tree wide? It seems it will solve with 1-depth instructions which is nice.
# Little bit of a cheat but ehh it works.
# Cause I expected to need to basically work through multiple depths / depth-search permutation
prev_use_data = np.zeros(use_data.shape)
while True:
    for y in range(use_data.shape[0]):
        # print(f"{y},{use_data.shape[0]}", end="\r") # For if you want to see how fast/slow it is running
        for x in range(use_data.shape[1]):
            if use_data[y, x] == ".":
                p = run_permutations(y, x, use_data)
                if p:
                    use_data[y, x] = p
                use_data = keep_updating_grid(use_data)

    if use_data.tolist() == prev_use_data.tolist():
        break
    prev_use_data = use_data.copy()
            
print(calculate_time(use_data))