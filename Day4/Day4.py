# Imports:

# Data reading
with open("input", "r") as f:
    data = f.read().rstrip("\n").split("\n")

# Common Part:
def total_len_finder(barcode_l: list):
    pos_l = []
    for part in barcode_l:
        part_l = []
        part = part.lstrip("?")
        for enum, letter in enumerate(part):
            if letter != "?":
                part_l.append((enum, letter))
        pos_l.append(part_l)

    total_len = 0

    for barcode in pos_l:
        if not barcode:
            total_len += 1
            continue
        
        for r in range(1, max(barcode, key=lambda x: x[0])[0] + 1 + 1): # +1 for original indexing, +1 for range loop
            barcode_t = barcode.copy()
            for enum, n in enumerate(barcode):
                barcode_t[enum] = (barcode[enum][0]%r, barcode[enum][1])
            barcode_s = set(barcode_t)
            nums = [n[0] for n in barcode_s]
            if len(nums) == len(set(nums)):
                total_len += r
                break

    return total_len

# Part 1:
print(total_len_finder(data))

# Part 2:
print(total_len_finder(["".join(data)]))