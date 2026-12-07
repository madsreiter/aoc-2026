input_name="input03.txt"

with open("../../Input/2026/"+input_name) as f:
    inp = []
    for line in f:
        inp.append(line.rstrip())

trees_l = [(ir, ic) for ir, row in enumerate(inp) for ic, pos in enumerate(row) if pos == "#"]

trees_s = set(trees_l)

res1 = 0
res2 = 0
for i in range(len(trees_l)-3):
    r1, c1 = trees_l[i]
    for r2, c2 in trees_l[i+1:]:
        dr, dc = r2-r1, c2-c1
        if dc > 0:
            if (r1+dc, c1-dr) in trees_s and (r2+dc, c2-dr) in trees_s:
                res2 += 1
                if dr == 0:
                    res1 += 1

#
# Part 1
#

print(f"{res1 = }")

#
# Part 2
#

print(f"{res2 = }")