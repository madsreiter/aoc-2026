import numpy

input_name="input07.txt"

goal1 = "SHOVEL"
goal2 = "X"

with open("../../Input/2026/"+input_name) as f:
    inp = []
    for line in f:
        inp.append(line.rstrip())

rows = []
rhs = []
for line in inp:
    s = line.split(" ")
    if "at" in s:
        rows.append({s[0]: 1}); rhs.append(tuple(int(n) for n in s[3].split(",")))
    elif "from" in s:
        rows.append({s[0]: 1, s[4]: -1}); rhs.append(tuple(int(n) for n in s[2].split(",")))
    elif "between" in s:
        rows.append({s[0]: 2, s[3]: -1, s[5]: -1}); rhs.append((0, 0))

locations = {}
for r in rows:
    for n in r:
        locations.setdefault(n, len(locations))

A = numpy.zeros((len(rows), len(locations)))
for i, r in enumerate(rows):
    for n, c in r.items():
        A[i, locations[n]] = c
b = numpy.array(rhs, dtype=float)

x = numpy.linalg.lstsq(A, b, rcond=None)[0].round().astype(int)

#
# Part 1
#

res1 = tuple(x[locations[goal1]].tolist())
print("res1 =", f"{res1[0]},{res1[1]}")

#
# Part 2
#

res2 = tuple(x[locations[goal2]].tolist())
print("res2 =", f"{res2[0]},{res2[1]}")

#
# Initial solution to part 1.
# Doestn't solve part 2 as there is interplay between relations.
#

# remaining = []
# d = {}
# for i in inp:
#     i_s = i.split(" ")
#     if "at" in i_s:
#         d[i_s[0]] = tuple(int(n) for n in i_s[3].split(","))
#     else:
#         if "from" in i_s:
#             remaining.append([i_s[0], i_s[3], i_s[4], tuple(int(n) for n in i_s[2].split(","))])
#         if "between" in i_s:
#             remaining.append([i_s[0], i_s[2], i_s[3], i_s[5]])
#
# while goal1 not in d:
#     for r in remaining[:]:
#         if r[1] == "from":
#             if r[2] in d:
#                 d[r[0]] = tuple(sum(x) for x in zip(d[r[2]], r[3]))
#                 remaining.remove(r)
#         elif r[1] == "between":
#             if r[2] in d and r[3] in d:
#                 d[r[0]] = tuple(sum(x) // 2 for x in zip(d[r[2]], d[r[3]]))
#                 remaining.remove(r)
#         elif r[1] == "after":
#             if r[2] in d and r[3] in d:
#                 d[r[0]] = tuple(x + (y - x) * 2 for x, y in zip(d[r[2]], d[r[3]]))
#                 remaining.remove(r)
# print("res1 =", f"{d[goal1][0]},{d[goal1][1]}")