
from ortools.sat.python import cp_model

model = cp_model.CpModel()
from sys import stdin

lines = [line.strip() for line in stdin]
base = 100000
d = {}
def getorcreate(name):
    if name in d:
        x, y = d[name]
        return (x,y)
    x = model.new_int_var(0, 30000000000, f"x_{name}")
    y = model.new_int_var(0, 30000000000, f"y_{name}")
    d[name] = (x,y)
    return (x,y)

pos = [l for l in lines if ' at ' in l]
for l in pos:
    s = l.split()
    var = l.split()[0]
    rx, ry = map(int, s[3].split(','))
    d[var] = (rx*base, ry*base)

for l in lines:
    s = l.split()
    var = l.split()[0]
    x, y = getorcreate(var)
    if s[2] == 'at':
        continue
        # rx, ry = map(int, s[3].split(','))
        # model.add(rx == x)
        # model.add(ry == y)
    elif s[-2] == 'from':
        dx, dy = map(int, s[2].split(','))
        bx, by = getorcreate(s[-1])
        model.add(x == bx + dx*base)
        model.add(y == by + dy*base)
    elif s[2] == 'between':
        bx, by = getorcreate(s[-1])
        dx, dy = getorcreate(s[-3])
        model.add(bx + dx -1 <= x*2)
        model.add(x*2 <= (bx + dx))
        model.add(by + dy - 1 <= y*2)
        model.add(y*2 <= (by + dy))
    else:
        print(l)

solver = cp_model.CpSolver()

def printvar(name):
    x, y = getorcreate(name)
    print(f'{name}: {((solver.value(x)+base//2)//base),((solver.value(y)+base//2) // base)}')
status = solver.solve(model)
printvar('SHOVEL')
printvar('X')
