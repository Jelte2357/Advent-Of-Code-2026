# Imports:
from math import floor, sqrt

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split("\n")

# Common Part:
seed = data[0].removeprefix("Seed: ")
password_length = int(data[2].removeprefix("Password length: "))

# Part 1:
password_start = int(data[1].removeprefix("Password start: "))

it = 1
pw = seed
while len(pw) < (password_start+password_length):
    pw += pw[it-1:2*it-1][::-1]
    it += 1

print(pw[password_start-1:password_start+password_length-1])

# Part 2:
# I wish to note I took quite a different approach at first, only thinking of this after a nice approximately 5 hours of struggling with the problem
password_start = int(data[1].removeprefix("Password start: ")) + int(1e14)

def fold_loc(x): # turn the index into the number of fold it is on
    return floor(sqrt(2*(x+1))-0.5)

def get_prev_pos(pos): # from the number of fold a number is on, get the lowest number also on that fold; then see how far along in the fold the first number is.
    lower_loc = (fold_loc(pos)*(fold_loc(pos) + 1)) // 2
    return lower_loc - pos + 2*fold_loc(pos) # +2*fold_loc for the position to turn it into position on the actual

def get_true_pos(position, l):
    while position >= l:
        position = get_prev_pos(position-l)
    return position

password = ""
for position in range(password_start-1, password_start+password_length-1):
    password += seed[get_true_pos(position,len(seed))]
    
print("".join(password))