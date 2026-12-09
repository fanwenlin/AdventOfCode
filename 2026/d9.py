from itertools import permutations

from sys import stdin

mp = [[*line.strip()] for line in stdin]
n = len(mp)
m = len(mp[0])


d = [(0,1), (1,0), (-1,0), (0,-1)] # right, down, up, left
dd2c = {(1,2):'|', (0,3):'-', (0,2):'L', (2,3):'J', (1,3):'7', (0,1):'F'}
c2d = {v:k for k, v in dd2c.items()}
def next(i, j, ifdir=None):
    dir = mp[i][j]
    if ifdir is not None:
        dir = ifdir
    return [(i + d[idx][0], j + d[idx][1]) for idx in c2d[dir]]
def infer(i, j):
    dirs = []
    chs = []
    for idx, (di, dj) in enumerate(d):
        ni, nj = i + di, j + dj

        if 0 <= ni < n and 0 <= nj < m and mp[ni][nj] != '#' and \
        (mp[ni][nj] == '.' or (i, j) in next(ni, nj)):
            dirs.append(idx)
            chs.append(mp[ni][nj])

    if len(dirs) == 2 and tuple(dirs) in dd2c:
        mp[i][j] = dd2c[tuple(dirs)]
        return True

    for (d1, c1), (d2, c2) in permutations(zip(dirs, chs), 2):
        if c1 != '.' and c2 != '.':
            mp[i][j] = dd2c[(d1, d2)]
            return True
    return False

round = 0
while True:
    flag = False
    cnt = 0
    for i in range(n):
        for j in range(m):
            if mp[i][j] == '.':
                flag |= infer(i, j)
                cnt += 1
    if not flag:
        break
    round += 1
    # print(round, cnt)

cost = 0
c2cost = {'|': 2, '-': 3, 'L': 11, 'J': 13, '7': 7, 'F': 5}
for i in range(n):
    for j in range(m):
        if mp[i][j] != '#' and mp[i][j] != '.':
            cost += c2cost[mp[i][j]] * (i + j * 1000 + 1)


# print('\n'.join([''.join(line) for line in mp]))
print(cost)

from ortools.sat.python import cp_model

model = cp_model.CpModel()
allc = "|-LJ7F"
vars = {(i,j): [model.NewBoolVar(f"c{i}_{j}_c") for c in allc] for i in range(n) for j in range(m) if mp[i][j] == '.'}
for (i,j), vs in vars.items():
    model.Add(sum(vs) == 1)

for i in range(n):
    for j in range(m):
        for (ni, nj) in [(i+di, j+dj) for (di, dj) in d]:
            if (ni, nj) in vars:
                # set constraints to its right and down neighbors

                # fixed direction
                if mp[i][j] != '.':
                    if mp[i][j] != '#' and (ni, nj) in next(i, j): # connected
                        candidates = [c for c in allc if (i,j) in next(ni, nj, c)]
                    else:
                        candidates = [c for c in allc if (i,j) not in next(ni, nj, c)]

                    for c in candidates:
                        model.Add(sum(vars[(ni, nj)][allc.index(c)] for c in candidates) == 1)

                # nonfixed:
                elif mp[ni][nj] == '.':
                    for ii, c in enumerate(allc):
                        for jj, cc in enumerate(allc):
                            # connected constraint
                            if (i, j) in next(ni, nj, cc) and (ni, nj) not in next(i, j, c):
                                model.Add(vars[(i, j)][ii] + vars[(ni, nj)][jj] <= 1)

# edge constraint
for (i, j), vs in vars.items():
    for ii, c in enumerate(allc):
        if any(not (0 <= a < n and 0 <= b < m) for a, b in next(i, j, c)):
            model.Add(vs[ii] == 0)

# circuit constraint
def to(p, q):
    i, j = p
    if p in vars:
        return sum(vars[p][k] for k, c in enumerate(allc) if q in next(i, j, c))
    return int(mp[i][j] != '#' and q in next(i, j))

allp = [(i, j) for i in range(n) for j in range(m) if mp[i][j] != '#']
nodes = {p: idx for idx, p in enumerate(allp)}
arcs = []
for (i, j), k in nodes.items():
    for q in [(i, j + 1), (i + 1, j)]:
        if q in nodes:
            f1, f2 = model.NewBoolVar(f"f1_{k}_{nodes[q]}"), model.NewBoolVar(f"f2_{k}_{nodes[q]}")
            model.Add(f1 + f2 == to((i, j), q))
            arcs += [(k, nodes[q], f1), (nodes[q], k, f2)]
model.AddCircuit(arcs)

solver = cp_model.CpSolver()
status = solver.Solve(model)
if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    print(f"status = {status}")
    for (i, j), vs in vars.items():
        for c, v in zip(allc, vs):
            if solver.Value(v):
                mp[i][j] = c
                break
    cost2 = 0
    for i in range(n):
        for j in range(m):
            if mp[i][j] != '#' and mp[i][j] != '.':
                cost2 += c2cost[mp[i][j]] * (i + j * 1000 + 1)
    print(f"cost2 = {cost2}")

else:
    print(f"status = {status}")
