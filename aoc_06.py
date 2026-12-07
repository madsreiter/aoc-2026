input_name="input06.txt"

# Info from assignment text to use in Part 2
known_points = [1, 2, 3]
known_coordinates = [(47, 30), (29, 59), (56, 35)]

with open("../../Input/2026/"+input_name) as f:
    inp = []
    for line in f:
        inp.append(line.rstrip())

d_connections = {}
for i in inp:
    a, b = i.split("-")
    a = int(a)
    b = {int(x) for x in b.split(",")}
    d_connections.setdefault(a, set()).update(b)
    for bb in b:
        d_connections.setdefault(bb, set()).add(a)

nodes = list(d_connections.keys())

d_layer = {}
for n in nodes:
    d_layer[n] = 1 if len(d_connections[n]) <= 3 else float('inf')

changed = True
while changed:
    changed = False
    for n in nodes:
        new = min(d_layer[n], *(d_layer[nn] + 1 for nn in d_connections[n]))
        if new != d_layer[n]:
            d_layer[n] = new
            changed = True

#
# Part 1
#

res1 = max(d_layer, key=d_layer.get)
print(f"{res1 = }")

#
# Part 2
#

def chebyshev_ring(p, r):
    x, y = p
    if r == 0:
        return {p}
    return ({(x + dx, y + s * r) for dx in range(-r, r + 1) for s in (1, -1)} |
            {(x + s * r, y + dy) for dy in range(-r, r + 1) for s in (1, -1)})

def manhattan_ring(p, d):
    x, y = p
    if d == 0:
        return {p}
    return {(x + dx, y + sign * (d - abs(dx)))
            for dx in range(-d, d + 1)
            for sign in (1, -1)}

def bfs(src):
    dist = {n: float('inf') for n in nodes}
    dist[src] = 0
    q = [src]
    for n in q:
        for nn in d_connections[n]:
            if dist[nn] == float('inf'):
                dist[nn] = dist[n] + 1
                q.append(nn)
    return dist

known_layer = [d_layer[k] for k in known_points]

d_dist_2026 = {n: float('inf') for n in nodes}
d_dist_2026[2026] = 0
changed = True
while changed:
    changed = False
    for n in nodes:
        new = min(d_dist_2026[n], *(d_dist_2026[nn] + 1 for nn in d_connections[n]))
        if new != d_dist_2026[n]:
            d_dist_2026[n] = new
            changed = True

# Finding corner coordinates by first finding center
centre_layer = d_layer[res1]
centre_common = set.intersection(*(chebyshev_ring(p, centre_layer - l)
                            for p, l in zip(known_coordinates, known_layer)))
cx, cy = next(iter(centre_common))
# Adding centre info to coordinates doesn't help
#known_points.append(res1)
#known_coordinates.append((cx, cy))
corner_coords = [(cx + sx * (centre_layer-1), cy + sy * (centre_layer-1)) for sx in (-1, 1) for sy in (-1, 1)]

corners = [n for n in nodes if len(d_connections[n]) == 2]

# Which corners belong to which corner_coords
dist_from_known = [bfs(k) for k in known_points]
corner_coordinates = []
remaining = list(corner_coords)
for cn in corners:
    node_d = [dk[cn] for dk in dist_from_known]
    for cc in remaining:
        coord_d = [abs(cc[0] - x) + abs(cc[1] - y) for x, y in known_coordinates]
        if node_d == coord_d:
            corner_coordinates.append(cc)
            remaining.remove(cc)
            break

known_points += corners
known_coordinates += corner_coordinates

known_dists = [d_dist_2026[k] for k in known_points]

common_point = set.intersection(*(manhattan_ring(p, d)
                            for p, d in zip(known_coordinates, known_dists)))
res2 = next(iter(common_point))
print("res2 =", f"{res2[0]},{res2[1]}")