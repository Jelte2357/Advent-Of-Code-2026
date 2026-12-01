# Imports:

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split("\n")
   
# Common Part:
numericdata = list(map(int, data))
counts = {num: numericdata.count(num) for num in set(numericdata)}
s_counts = sorted(counts.items(), key=lambda x: x[1])
 
# Part 1:
multiple_highest_3 = s_counts[-3][0] * s_counts[-2][0] * s_counts[-1][0]
print(multiple_highest_3)

# Part 2:
multiple_lowest_3 = s_counts[0][0] * s_counts[1][0] * s_counts[2][0]
print(multiple_lowest_3)