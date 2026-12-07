input_name="input02.txt"

standard_order = "roygbv"
starting_pos = "r"

with open("../../Input/2026/"+input_name) as f:
    for line in f:
        inp = line.rstrip()

pos = {w: o for (o, w) in enumerate(standard_order)}

n_standard_order = len(standard_order)

#
# Part 1
#

total_path = starting_pos + inp

# Okay to do "zip(total_path, total_path[1:])" even though different lengths, as zip stops when shortest ends
res1 = sum((pos[b] - pos[a] - 1) % n_standard_order + 1 for (a, b) in zip(total_path, total_path[1:]))
print(f"{res1 = }")

#
# Part 2
#

# Only position of worst element determines length. All other contribute with length n_standard_order.
waypoint_unique = set([w for w in inp])
worst_value = max((6-pos[w]) % n_standard_order for w in waypoint_unique)
res2 = len(inp)*n_standard_order - worst_value
print(f"{res2 = }")