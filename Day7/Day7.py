# Imports:
import cvxpy as cp
import numpy as np

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split("\n")

# Common Part:

# Part 1:
class Locations:
    def __init__(self, data):
        self.data_d = {}
        for line in data:
            pos, inst = line.split(" is ")
            self.data_d[pos] = inst
        
    def find(self, charstr):
        inst = self.data_d[charstr]
        if "at" in inst:
            return tuple(map(int, inst[3:].split(',')))
        elif "from" in inst:
            directions, substr = inst.split(" from ")
            loc = self.find(substr)
            directions = tuple(map(int, directions.split(",")))
            return (loc[0] + directions[0], loc[1] + directions[1])
        elif "between" in inst:
            substr1, substr2 = inst[8:].split(" and ")
            pos1, pos2 = self.find(substr1), self.find(substr2)
            return ((pos1[0] + pos2[0])//2, (pos1[1] + pos2[1])//2)
        else:
            raise ValueError

print(*Locations(data).find("SHOVEL"),sep=",")

# Part 2:
class Locations_Solver:
    def __init__(self, data):
        self.point_d = {}
        self.constraints = []
        
        for line in data:
            pos, inst = line.split(" is ")
            if "at" in inst:
                self.point_d[pos] = np.array(list(map(int, inst[3:].split(','))))
            elif "from" in inst:
                _, substr = inst.split(" from ")
                self.point_d[pos] = self.point_d.get(pos, cp.Variable(2, name=pos))
                self.point_d[substr] = self.point_d.get(substr, cp.Variable(2, name=substr))
            elif "between" in inst:
                pos1, pos2 = inst[8:].split(" and ")
                self.point_d[pos] = self.point_d.get(pos, cp.Variable(2, name=pos))
                self.point_d[pos1] = self.point_d.get(pos1, cp.Variable(2, name=pos1))
                self.point_d[pos2] = self.point_d.get(pos2, cp.Variable(2, name=pos2))
        
        for line in data:
            pos, inst = line.split(" is ")
            if "from" in inst:
                directions, substr = inst.split(" from ")
                directions = np.array(list(map(int, directions.split(","))))
                self.constraints.append(self.point_d[pos] == self.point_d[substr] + directions)
            elif "between" in inst:
                pos1, pos2 = inst[8:].split(" and ")
                self.constraints.append((2*self.point_d[pos]) == self.point_d[pos1] + self.point_d[pos2])
    
    def solve(self, word):
        x = self.point_d[word]
        objective = cp.Minimize(0)
        constraints = self.constraints
        prob = cp.Problem(objective, constraints)
        res = prob.solve()
        return x.value

l = Locations_Solver(data)

# print(*l.solve("SHOVEL").round().astype(int),sep=",") # Proof this also works with shovel
print(*l.solve("X").round().astype(int),sep=",")