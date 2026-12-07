import math

input_name="input01.txt"

number_elements = 3

with open("../../Input/2026/"+input_name) as f:
    inp = []
    for line in f:
        inp.append(int(line.rstrip()))

inp_unique = list(set(inp))

inp_unique_count = [sum([1 for i in inp if i==iu]) for iu in inp_unique]

list_count = sorted(zip(inp_unique_count, inp_unique))

elements_sorted = [u for (c, u) in list_count]

# Alternative with dictionary:
counts = {}
for v in inp:
    counts[v] = counts.get(v, 0) + 1

elements_sorted2 = sorted(counts, key=lambda k: (counts[k], k))


#
# Part 1
#

res1 = math.prod(elements_sorted[-number_elements:])
print(f"{res1 = }")

#
# Part 2
#

res2 = math.prod(elements_sorted[:number_elements])
print(f"{res2 = }")