input_name="input10.txt"

with open("../../Input/2026/"+input_name) as f:
    inp = []
    for line in f:
        inp.append(line.rstrip())

grids = [block.split("\n") for block in "\n".join(inp).split("\n\n")]

dirs = ((-1, 0), (0, 1), (1, 0), (0, -1))

#
# Part 1
#

def steps_simultaneous(grid):
    h, w = len(grid), len(grid[0])
    # All non-# cells
    cells = [(r, c) for r in range(h) for c in range(w) if grid[r][c] != "#"]
    # dict with index of all cells
    idx = {p: i for i, p in enumerate(cells)}
    # moves[i][k] is index of new cell going from cell with index i in direction k.
    # So moves[i][k] = i if cell i is blocked in direction k.
    moves = [
        [idx.get((r + dr, c + dc), i) for dr, dc in dirs]
        for i, (r, c) in enumerate(cells)
    ]

    # Single-robot distance to the nearest S: BFS from all S cells at once
    dist = {i: None for i in range(len(cells))}
    frontier = [idx[p] for p in cells if grid[p[0]][p[1]] == "S"]
    for i in frontier:
        dist[i] = 0
    d = 0
    while frontier:
        d += 1
        nxt = []
        for i in frontier:
            for j in moves[i]:
                if dist[j] is None:
                    dist[j] = d
                    nxt.append(j)
        frontier = nxt

    part1 = sum(dist[idx[(r, c)]] for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@")

    # Index of starting positions
    start = tuple(idx[(r, c)] for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@")

    # Prioritized queue (bucket queue) keyed by f = g + max(dist)
    # where g is number of steps taken and max(dist) is minimum number of steps to goal.
    # Hence opposite Dijkstra where all directions are searched equally, here steps towards goal is prioritized.
    buckets = {max(dist[i] for i in start): [(start, 0)]}
    closed = set()
    while buckets:
        f = min(buckets)

        state, g = buckets[f].pop()
        if not buckets[f]:
            del buckets[f]
        if state in closed:
            continue
        closed.add(state)
        if f == g:  # Same as "all(dist[i] == 0 for i in state)"
            part2 = g
            return [part1, part2]
        for k in range(len(dirs)):
            new = tuple(moves[i][k] for i in state)
            if new not in closed:
                nf = g + 1 + max(dist[i] for i in new)
                buckets.setdefault(nf, []).append((new, g + 1))

res1 = 1
res2 = 1
for grid in grids:
    p1, p2 = steps_simultaneous(grid)
    res1 *= p1
    res2 *= p2
print(f"{res1 = }")

#
# Part 2
#

print(f"{res2 = }")

# My first solution to part 1:
# def steps_marginal(grid, start):
#     seen = {start}
#     frontier = [start]
#     d = 0
#     while frontier:
#         nxt = []
#         for r, c in frontier:
#             if grid[r][c] == "S":
#                 return d
#             for dr, dc in dirs:
#                 new = (r + dr, c + dc)
#                 if grid[new[0]][new[1]] != "#" and new not in seen:
#                     seen.add(new)
#                     nxt.append(new)
#         frontier = nxt
#         d += 1
#
# res1 = 1
# for grid in grids:
#     instructions = 0
#     for r, row in enumerate(grid):
#         for c, ch in enumerate(row):
#             if ch == "@":
#                 instructions += steps_marginal(grid, (r, c))
#     res1 *= instructions
# print(f"{res1 = }")