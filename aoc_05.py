input_name="input05.txt"

# Info from assignment text to use in Part 2
limit2 = 9999

with open("../../Input/2026/"+input_name) as f:
    inp = f.read()

def parse_input(tok):
    if tok.startswith("*"):
        k = int(tok[1:])
        return lambda i: i * k
    if tok.startswith("/"):
        k = int(tok[1:])
        return lambda i: i // k
    if tok == "oct":
        return lambda i: int(f"{i:o}")
    if tok == "bksp":
        return lambda i: i // 10
    if "->" in tok:
        a, b = tok.split("->")
        return lambda i: int(str(i).replace(a, b))
    if tok.isdigit():
        return lambda i: int(str(i) + tok)
    raise ValueError(f"Unknown operation: [{tok}]")

tokens = [p.split("]")[0] for p in inp.split("[")[1:]]
transforms = [parse_input(t) for t in tokens]

def sum_outcomes(presses = float('inf'), limit = float('inf')):
    seen = {0}
    frontier = {0}
    press = 0
    while frontier and press < presses:
        press += 1
        new = {t(i) for i in frontier for t in transforms}
        frontier = {v for v in new if v <= limit} - seen
        seen.update(frontier)
    return sum(seen)

#
# Part 1
#

res1 = sum_outcomes(presses=3)
print(f"{res1 = }")

#
# Part 2
#

res2 = sum_outcomes(limit=limit2)
print(f"{res2 = }")