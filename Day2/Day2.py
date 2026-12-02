# Imports:

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n")

# Common Part:
color_map = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
n_data = list(map(lambda x: color_map[x], data))

def diff(num, prev): # difference taking the looping into account
    x = num - prev
    if x < 1:
        x += 6
    return x

def dist_count(l_data):
    dist = 0
    prev = 1

    for num in l_data:   
        dist += diff(num, prev)
        prev = num
        
    return dist

# Part 1:
print(dist_count(n_data))

# Part 2:
s_data = [1]

while n_data:
    s_data.append(
        max(
            n_data,
            key=lambda x: diff(x, s_data[-1])
        )
    )
    n_data.remove(s_data[-1])

print(dist_count(s_data[1:]))