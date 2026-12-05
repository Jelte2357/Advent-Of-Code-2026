# Imports:
import numpy as np
from copy import deepcopy 

# Helper:
class InfiChallenge:
    def __init__(self, filename) -> None:
        with open(filename, "r") as f:
            data = f.read().rstrip("\n").split("\n")
        self.OG_GRID = np.array([list(x) for x in data])
        self.GRID_WIDTH = len(self.OG_GRID[0])
        self.GRID_HEIGHT = len(self.OG_GRID)
        
        self.reset_grid()

        self.l_spin = 1
        self.r_spin = 1
        self.energy = 0
        self.position = [0, -1] # Y,X
        self.direction = [0, 1] # Y,X
        
    def reset_grid(self):
        self.grid = deepcopy(self.OG_GRID)
    
    def print_grid(self, with_char=False):
        for enum_line, line in enumerate(self.grid):
            for enum_char, char in enumerate(line):
                if enum_line == self.position[0] and enum_char == self.position[1]:
                    print("X", end=" ")
                else:
                    print(char, end=" ")
            print()
        
    def update_l_spin(self):
        self.l_spin = self.l_spin % 23 + 1
    def update_r_spin(self):
        self.r_spin = self.r_spin % 23 + 1

    def energy_update(self):
        self.energy =  (self.energy + self.l_spin * self.r_spin) % 94905947

    def turn(self, dir: str):
        if self.direction == [0, 1]:
            if dir == "l":
                self.direction = [-1, 0]
            if dir == "r":
                self.direction = [1, 0]
        elif self.direction == [0, -1]:
            if dir == "l":
                self.direction = [1, 0]
            if dir == "r":
                self.direction = [-1, 0]
        elif self.direction == [1, 0]:
            if dir == "l":
                self.direction = [0, 1]
            if dir == "r":
                self.direction = [0, -1]
        elif self.direction == [-1, 0]:
            if dir == "l":
                self.direction = [0, -1]
            if dir == "r":
                self.direction = [0, 1]
        
        if dir == "l":
            self.update_l_spin()
        if dir == "r":
            self.update_r_spin()
            
    def mirror_turn(self, mirror: str):
        if self.direction == [0, 1]:
            if mirror == "/":
                self.turn("l")
            if mirror == "\\":
                self.turn("r")
        elif self.direction == [0, -1]:
            if mirror == "/":
                self.turn("l")
            if mirror == "\\":
                self.turn("r")
        elif self.direction == [1, 0]:
            if mirror == "/":
                self.turn("r")
            if mirror == "\\":
                self.turn("l")
        elif self.direction == [-1, 0]:
            if mirror == "/":
                self.turn("r")
            if mirror == "\\":
                self.turn("l")

    def spinner_out(self):
        if self.l_spin < self.r_spin:
            self.turn("l")
        elif self.l_spin > self.r_spin:
            self.turn("r")

    def will_hit_side(self):
        if not ((0) <= (self.position[0] + self.direction[0]) <= (self.GRID_HEIGHT-1)) or not \
               ((0) <= (self.position[1] + self.direction[1]) <= (self.GRID_WIDTH-1)):
            return True
        else:
            return False
        
    def move(self):
        self.position[0] += self.direction[0]
        self.position[1] += self.direction[1]
        
    def print_stats(self):
        self.print_grid()
        l_spin, r_spin, energy, position, direction = self.l_spin, self.r_spin, self.energy, str(self.position), str(self.direction)
        print(f"{l_spin=:>10}")
        print(f"{r_spin=:>10}")
        print(f"{energy=:>10}")
        print(f"{position=:>8}")
        print(f"{direction=:>7}")
    
    def hit_side(self):
        if not ((0) <= (self.position[0] + self.direction[0])):
            self.turn("r")
        elif not ((self.position[0] + self.direction[0]) <= (self.GRID_HEIGHT-1)):
            self.turn("l")
        elif not ((0) <= (self.position[1] + self.direction[1])):
            if self.position[0] < (self.GRID_HEIGHT-1)/2:
                self.turn("r")
            elif self.position[0] >= (self.GRID_HEIGHT-1)/2:
                self.turn("l")
        elif not ((self.position[1] + self.direction[1]) <= (self.GRID_WIDTH-1)):
            self.reset_grid()
            self.energy_update()
            self.position = [self.position[0], -1]
            return True
        return False
    
    def act_on_cur_pos(self):
        cur_pos = self.grid[self.position[0]][self.position[1]]
        if cur_pos in ["/", "\\"]:
            self.mirror_turn(cur_pos)
        elif cur_pos == "+":
            self.spinner_out()
        
        self.grid[self.position[0]][self.position[1]] = "."     

# Part 1
chal = InfiChallenge("RORK380NAXY9")

total_rounds = 0

while total_rounds < 10:
    chal.move()
    chal.act_on_cur_pos()
    hit_side = False
    while chal.will_hit_side():
        hit_side = chal.hit_side()
        
    # chal.print_grid(True)
    # input()

    if hit_side:
        # chal.print_stats()
        total_rounds += 1

print(chal.energy)

# Part 2:
chal = InfiChallenge("RORK380NAXY9")

total_rounds = 0

output_args_l = []

# Fun fact, my first idea was looping through all options (23x23x100) and storing the results in a numpy array
# However, Then I realised adding numbers for 1e15 times is a little much.
while True: # loop is guaranteed to start within 23x23x100 loops, which is still well below 10 mins of compute
    chal.move()
    chal.act_on_cur_pos()
    hit_side = False
    while chal.will_hit_side():
        hit_side = chal.hit_side()

    if hit_side:
        output_args = (chal.l_spin, chal.r_spin, chal.position[0])
        if output_args in output_args_l:
            start_loop = output_args_l.index(output_args)
            break
        output_args_l.append(output_args)
        total_rounds += 1

len_loop = len(output_args_l) - start_loop

energy = 0
for output_args in output_args_l[:start_loop]: # before
    l, r, _ = output_args
    energy += l*r

rep = (int(1e15)-start_loop) // len_loop
left = (int(1e15)-start_loop) % len_loop

loop_energy = 0
for output_args in output_args_l[start_loop:]: # skip shit ton of work
    l, r, _ = output_args
    loop_energy += l*r

energy += loop_energy * rep

for output_args in output_args_l[start_loop:start_loop+left]: # small leftover
    l, r, _ = output_args
    energy += l*r

print(energy % 94905947)