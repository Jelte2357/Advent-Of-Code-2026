# Imports:

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split("\n")

# Common Part:

# Part 1:
class Functions:
    def __init__(self, data):
        self.data = data
        
    def add_func(self, num):
        def add(acc):
            return acc + num
        return add
    
    def sub_func(self, num):
        def sub(acc):
            return num - acc
        return sub
    
    def follows_cond_func(self, func, op, num):
        def follows_cond(acc):
            if (op == "<" and acc < num) or (op == ">" and acc > num):
                return func(acc)
            return acc
        return follows_cond          
    
    def make_functions(self):
        output = []
        for line in self.data:
            l = line.removeprefix("acc = ")
            l = l.split(" if ")
            
            operation = l[0]
            if operation.startswith("acc"):
                func = self.add_func(int(operation.removeprefix("acc + ")))
            else:
                func = self.sub_func(int(operation.removesuffix(" - acc")))
            
            if len(l) == 2:
                cond = l[1].removeprefix("acc ")
                op, num = cond.split(" ")
                func = self.follows_cond_func(func, op, int(num))

            output.append(func)
            
        return output            

functions = Functions(data).make_functions()

acc = 2026
for func in functions:
    acc = func(acc)

print(acc)

# Part 2:
class ReverseFunctions:
    def __init__(self, data):
        self.data = data
        
    def rev_add_func(self, num):
        def rev_add(min, max):
            return tuple(sorted([min - num, max - num]))
        return rev_add
    
    def rev_sub_func(self, num):
        def rev_sub(min, max):
            return tuple(sorted([num - min, num - max]))
        return rev_sub
    

    def follows_cond_func(self, func, op, num):
        def follows_cond(min_num, max_num):
            f = func(min_num, max_num)
            
            if op == "<":
                section = f[0], min(f[1], num - 1)
                non_section = max(min_num, num), max_num
            else:
                section = max(f[0], num + 1), f[1]
                non_section = min_num, min(max_num, num)

            output = []
            if section and section[0] <= section[1]: output.append(section)
            if non_section and non_section[0] <= non_section[1]: output.append(non_section)
            
            return output

        return follows_cond

    def make_functions(self):
        output = []
        for line in self.data:
            l = line.removeprefix("acc = ")
            l = l.split(" if ")
            
            operation = l[0]
            if operation.startswith("acc"):
                func = self.rev_add_func(int(operation.removeprefix("acc + ")))
            else:
                func = self.rev_sub_func(int(operation.removesuffix(" - acc")))
            
            if len(l) == 2:
                cond = l[1].removeprefix("acc ")
                op, num = cond.split(" ")
                func = self.follows_cond_func(func, op, int(num))

            output.append(func)
            
        return output[::-1]  

def compress_ranges(list_of_ranges):
    ranges = sorted(list_of_ranges, key=lambda x: (x[0], x[1]))
    compressed = [ranges[0]]
    for r in ranges[1:]:
        if compressed[-1][0] + 1 <= r[0] <= compressed[-1][1] + 1:
            compressed[-1] = (compressed[-1][0], r[1])
        else:
            compressed.append(r)

    return compressed

functions = ReverseFunctions(data).make_functions()

acc_l = [(2026, 2026)]
for enum, function in enumerate(functions):
    new_acc_l = list()
    for acc in acc_l:
        acc = function(*acc)
        if isinstance(acc, tuple):
            new_acc_l.append(acc)
        else:
            new_acc_l.extend(acc)
    
    new_acc_l = compress_ranges(new_acc_l)
    acc_l = new_acc_l

total = 0
for range in acc_l:
    total += range[1] - range[0] + 1
    
print(total)