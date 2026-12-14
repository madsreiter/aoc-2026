input_name="input11.txt"

start_val = 2026

with open("../../Input/2026/"+input_name) as f:
    inp = []
    for line in f:
        inp.append(line.rstrip())

def parse(line):
    t = line.split(" ")
    sign = 1 if t[3] == "+" else -1
    x = int(t[3 + sign])
    cond = None
    if len(t) == 9:
        cond = (-1 if t[7] == "<" else 1, int(t[8]))
    return (sign, x, cond)

instructions = [parse(i) for i in inp]

#
# Part 1
#

acc = start_val
for sign, x, cond in instructions:
    if cond is None or cond[0] * acc > cond[0] * cond[1]:
        acc = sign * acc + x
print(f"res1 = {acc}")

#
# Part 2
#

def merge_intervals(ivs):
    out = []
    for lo, hi in sorted(ivs):
        if out and lo <= out[-1][1] + 1:
            # out[-1][1] = max(out[-1][1], hi)
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out

def intersect_intervals(p, q):
    lo, hi = max(p[0], q[0]), min(p[1], q[1])
    return (lo, hi) if lo <= hi else None

INF = float("inf")

intervals = [(start_val, start_val)]

for sign1, x, cond in reversed(instructions):
    if cond:
        sign2, y = cond
        sign3 = sign1 * sign2
        bound = x + sign1 * y
    else:
        sign2, sign3, y, bound = 1, -1, -INF, INF

    # New value came from a changed old value: sign3 * v > sign3 * bound
    change_value = (bound + 1, INF) if sign3 == 1 else (-INF, bound - 1)
    # New value is an unchanged old value: sign2 * v <= sign2 * y
    keep_value = (-INF, y) if sign2 == 1 else (y, INF)

    new_intervals = []
    for iv in intervals:
        c = intersect_intervals(iv, change_value)
        if c:
            lo, hi = c
            new_intervals.append((lo - x, hi - x) if sign1 == 1 else (x - hi, x - lo))
        k = intersect_intervals(iv, keep_value)
        if k:
            new_intervals.append(k)
    intervals = merge_intervals(new_intervals)
res2 = sum(hi - lo + 1 for lo, hi in intervals)
print(f"{res2 = }")