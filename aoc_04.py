input_name="input04.txt"

with open("../../Input/2026/"+input_name) as f:
    inp = []
    for line in f:
        inp.append(line.rstrip())

def length_barcode(s):
    d = {}
    for idx, ch in enumerate(s):
        if ch != "?":
            d.setdefault(ch, []).append(idx)
    d_values = list(d.values())
    for bl in range(1, len(s)+1):
        sets = [{p % bl for p in positions} for positions in d_values]
        if len(set().union(*sets)) == sum(map(len, sets)):
            return bl

#
# Part 1
#

res1 = 0
for b in inp:
    res1 += length_barcode(b)
print(f"{res1 = }")

#
# Part 2
#

inp2 = "".join(inp)

res2 = length_barcode(inp2)
print(f"{res2 = }")