input_name="input09.txt"

cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
cost_h, cost_v = 1, 1000

with open("../../Input/2026/"+input_name) as f:
    inp = []
    for line in f:
        inp.append(line.rstrip())

c_inp = len(inp[0])

def print_time(bb: list):
    n = 0
    for r, vals in enumerate(bb):
        for c, v in enumerate(vals):
            n += cost.get(v, 0)  * (r * cost_h + (c - 1) * cost_v)
    return n

bigger_inp = []
for i in inp:
    bigger_inp.append("#" + i + "#")
bigger_inp = ["#" * (c_inp+2)] + bigger_inp + ["#" * (c_inp+2)]
bigger_inp = [list(row) for row in bigger_inp]

# up, right, down, left
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
UP, RIGHT, DOWN, LEFT = dirs
open_connections = [("|", "F", "7"), ("-", "J", "7"), ("|", "J", "L"), ("-", "F", "L")]
new_connection = {(UP, RIGHT): "L", (UP, DOWN): "|", (UP, LEFT): "J", (RIGHT, DOWN): "F", (RIGHT, LEFT): "-", (DOWN, LEFT): "7"}

#
# Part 1
#

check_cords = {(r, c) for r, row in enumerate(bigger_inp) for c, v in enumerate(row) if v == "."}
while check_cords:
    r, c = check_cords.pop()
    
    neighbors = [bigger_inp[r + dr][c + dc] for dr, dc in dirs]
    states = ["?" if n == "." else "O" if n in a else "C" for n, a in zip(neighbors, open_connections)]

    if states.count("O") == 2:
        keep = "O"
    elif states.count("C") == 2:
        keep = "O?"
    else:
        continue

    open_dirs = [d for d, s in zip(dirs, states) if s in keep]
    bigger_inp[r][c] = new_connection[tuple(open_dirs)]

    check_cords.update((r + dr, c + dc) for dr, dc in dirs if bigger_inp[r + dr][c + dc] == ".")
res1 = print_time(bigger_inp)
print(f"{res1 = }")

#
# Part 2
#

# Added condition that the grid consists of only ONE big network.
# Therefore condition, that no new connection can complete a small network.
# Besides adding that condition, we also ammend the list "check_cords",
# as a change somewhere in the grid can now affect cells all over the grid.

pipe_dirs = {v: k for k, v in new_connection.items()}

def chain_end(r, c, d):
    # From cell (r, c) in direction d follow the pipes and return coordinates of first "." in the other end.
    while True:
        r, c = r + d[0], c + d[1]
        if bigger_inp[r][c] == ".":
            return r, c
        a, b = pipe_dirs[bigger_inp[r][c]]
        d = b if a == (-d[0], -d[1]) else a

dots = sum(row.count(".") for row in bigger_inp)
changed = True
while changed:
    changed = False
    check_cords = {(r, c) for r, row in enumerate(bigger_inp) for c, v in enumerate(row) if v == "."}
    while check_cords:
        r, c = check_cords.pop()
        neighbors = [bigger_inp[r + dr][c + dc] for dr, dc in dirs]
        states = ["?" if n == "." else "O" if n in a else "C" for n, a in zip(neighbors, open_connections)]

        # Avoid creating small closed networks
        if dots > 2:
            ends = {chain_end(r, c, d) for d, s in zip(dirs, states) if s == "O"}
            states = ["C" if s == "?" and (r + d[0], c + d[1]) in ends else s
                      for d, s in zip(dirs, states)]

        if states.count("O") == 2:
            keep = "O"
        elif states.count("C") == 2:
            keep = "O?"
        else:
            continue

        open_dirs = [d for d, s in zip(dirs, states) if s in keep]
        bigger_inp[r][c] = new_connection[tuple(open_dirs)]
        dots -= 1
        changed = True

        if dots:
            check_cords.update(chain_end(r, c, d) for d in open_dirs)
res2 = print_time(bigger_inp)
print(f"{res2 = }")