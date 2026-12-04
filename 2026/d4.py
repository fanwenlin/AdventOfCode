from ast import pattern
from sys import stdin

lines = [line.strip() for line in stdin]
def solve(x:str):
    for i in range(1, len(x)):
        conflict = False
        pattern = [None] * i
        for j, c in enumerate(x):
            if c != '?' and pattern[j % i] and pattern[j %i] != c:
                conflict = True
                break
            if c != '?' and pattern[j % i]  is None:
                pattern[j%i] = c
        if not conflict:
            return i
    return len(x)
print(sum(solve(x) for x in lines))

print(solve(''.join(lines)))
