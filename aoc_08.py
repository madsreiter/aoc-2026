input_name="input08.txt"

# Info from assignment text to use in Part 2
p2_start_add = 100000000000000

with open("../../Input/2026/"+input_name) as f:
    inp = []
    for line in f:
        inp.append(line.rstrip())

for i in inp:
    i_s = i.split(" ")
    if "Seed:" in i_s:
        pw_seed = i_s[1]
    if "start:" in i_s:
        pw_start = int(i_s[2])
    if "length:" in i_s:
        pw_length = int(i_s[2])

l_seed = len(pw_seed)

# All subsequent characters come from copying the seed iteratively.
# After s steps the length of the string is l_seed+1+2+...+s
#                                           = l_seed+s(s+1)/2 .
# Let q = pos-l_seed. The last finished step before pos is the largest s with s(s+1)/2 <= q .
# The solution to s^2+s-2q <= 0 is s = (int(sqrt(8q+1))-1)//2 .
# pos sits in block given by step s+1. In the position offset = q-s(s+1)/2 in that block.
# Step s+1 copied positions s,s+1,...,2s reversed, so pos was copied from position 2s-offset in the step.
# Now repeat with pos = 2s-offset until pos < l_seed, then return original character pw_seed[pos].
def ch_from_pos(pos):
    while pos >= l_seed:
        q = pos - l_seed
        s = (int((8 * q + 1)**0.5) - 1) // 2
        offset = q - s * (s + 1) // 2
        pos = 2 * s - offset
    return pw_seed[pos]

#
# Part 1
#

res1 = "".join([ch_from_pos(p) for p in range(pw_start - 1, pw_start - 1 + pw_length)])
print(f"{res1 = !s}")

#
# Part 2
#

pw_start2 = pw_start + p2_start_add

res2 = "".join([ch_from_pos(p) for p in range(pw_start2 - 1, pw_start2 - 1 + pw_length)])
print(f"{res2 = !s}")

#
# Part 1 constructive solution
#

# pw_s = pw_seed
# step = 0
# while len(pw_s) <= pw_start + pw_length:
#     step += 1
#     pw_s += pw_s[(step-1):(step-1)+step][::-1]
# res1alt = pw_s[pw_start-1:(pw_start-1)+pw_length]
# print(f"{res1alt = !s}")