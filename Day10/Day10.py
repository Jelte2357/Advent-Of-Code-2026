# Imports:
import numpy as np
from math import prod
from queue import Queue

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split("\n\n")

# Common Part:
multi_grids = [np.array([list(c) for c in x.split('\n')]) for x in data]

def split_multi_grid_to_grids(grid):
    indexes = [index for index in range(grid.shape[1]) if all(grid[..., index] == ["#"] * grid.shape[0])]
    
    output_grids = []
    for idx_enum in range(len(indexes)-1):
        output_grids.append(grid[..., indexes[idx_enum]:indexes[idx_enum+1]+1])
    
    return output_grids

def pos_of_char(char, grid):
    positions = []
    for y in range(grid.shape[0]):
        for x in range(grid.shape[1]):
            if grid[y,x] == char:
                positions.append((y,x))
    
    if len(positions) == 1:
        return positions[0]
    else:
        raise ValueError

# Part 1:
def solve_maze_grid(grid_to_copy):
    grid = grid_to_copy.copy()
    queue = Queue()
    dx = [-1,1,0,0]
    dy = [0,0,-1,1]
    beginning = pos_of_char("@", grid)
    end = pos_of_char("S", grid)
    grid[beginning] = "#"
    
    for i in range(4):
        if grid[beginning[0]+dy[i], beginning[1]+dx[i]] != "#":
            queue.put((beginning[0]+dy[i], beginning[1]+dx[i], 1))
    
    while queue:
        posY, posX, steps = queue.get()
        if (posY, posX) == end:
            return steps
        
        grid[posY, posX] = "#"
        
        for i in range(4):
            if grid[posY+dy[i], posX+dx[i]] != "#":
                queue.put((posY+dy[i], posX+dx[i], steps+1))
    
    raise ValueError

subgrids_steps = []
for multi_grid in multi_grids:
    subgrids = split_multi_grid_to_grids(multi_grid)
    subgrids_steps.append(sum(map(solve_maze_grid, subgrids)))

print(prod(subgrids_steps))

# Part 2:
def act_out_command(multiple_grids, positions, direction, moves):
    import time
    st = time.perf_counter()
    dx = [-1,1,0,0]
    dy = [0,0,-1,1]
    
    outputs = []
    for enum, pos in enumerate(positions):
        grid = multiple_grids[enum]
        if grid[pos[0] + dy[direction], pos[1] + dx[direction]] == "#":
            outputs.append(pos)
        else:
            outputs.append((pos[0] + dy[direction], pos[1] + dx[direction]))
    
    return outputs + [moves + 1]

def unpack_lol(list_of_lists):
    output = []
    for sublist in list_of_lists:
        output.extend(sublist)
    return output

# Just kind of ignore the fact this takes ~25-30 Gigs of ram + the fact it takes 15-20 minutes to run.
# I was like "I'll let this run for 30 mins and see if it works, otherwise I'll try something else" but it worked, so fine to submit.
def solve_maze_grid_multiple(grids_to_copy):
    grids = np.array([grid.copy() for grid in grids_to_copy])
                
    queue = Queue()
    dx = [-1,1,0,0]
    dy = [0,0,-1,1]
    beginning_positions = [pos_of_char("@", grid) for grid in grids]
    end_positions = [pos_of_char("S", grid) for grid in grids]
    
    beenbefore = {}
    beenbefore[tuple(unpack_lol(beginning_positions))] = 1
    
    valid_moves = set()
    for enum, grid in enumerate(grids):
        for i in range(4):
            beginning = beginning_positions[enum]
            if grid[beginning[0]+dy[i], beginning[1]+dx[i]] != "#":
                valid_moves.add(i)
    
    for move in valid_moves:
        new_dir = act_out_command(grids, beginning_positions, move, 0)
        beenbefore[tuple(unpack_lol(new_dir[:-1]))] = 1
        queue.put(new_dir)
    
    while not queue.empty():        
        *positions, steps = queue.get()

        if positions == end_positions:
            return steps
        
        valid_moves = set()
        for enum, grid in enumerate(grids):
            for i in range(4):
                position = positions[enum]
                if grid[position[0]+dy[i], position[1]+dx[i]] != "#":
                    valid_moves.add(i)
        
        for move in valid_moves:
            new_dir = act_out_command(grids, positions, move, steps)
            if not beenbefore.get(tuple(unpack_lol(new_dir[:-1])), 0):
                beenbefore[tuple(unpack_lol(new_dir[:-1]))] = 1
                if new_dir[:-1] == end_positions:
                    return new_dir[-1]
                queue.put(new_dir)
        
    raise ValueError

subgrids_steps = []
for multi_grid in multi_grids:
    subgrids = split_multi_grid_to_grids(multi_grid)
    steps = solve_maze_grid_multiple(subgrids)
    subgrids_steps.append(steps)

print(prod(subgrids_steps))