import heapq
from collections import deque

from math import prod
from itertools import permutations

from sys import stdin


lines = [line.strip() for line in stdin]
sep = [-1] +  [i for i, l in enumerate(lines) if l == ''] + [len(lines)]
print(sep)
ans = []
to = {}

for linestart, lineend in zip(sep, sep[1:]):

    mp = [[*line] for line in lines[linestart + 1:lineend]]
    n = len(mp)
    m = len(mp[0])
    # print('\n'.join([''.join(mpi) for mpi in mp]))
    cans = 0

    robots = [(i, j) for i in range(n) for j in range(m) if mp[i][j] == '@']

    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    for (i,j) in robots:
        q = [(i, j)]
        dis = {(i, j): 0}

        found = False
        while q and not found:
            i, j = q.pop(0)
            for di, dj in dirs:
                ni, nj = i + di, j + dj
                if 0 <= ni < n and 0 <= nj < m and mp[ni][nj] != '#' and (ni, nj) not in dis:
                    q.append((ni, nj))
                    dis[(ni, nj)] = dis[(i, j)] + 1
                    if mp[ni][nj] == 'S':
                        found = True
                        cans += dis[(ni, nj)]
                        to[(linestart, i, j)] = (ni,nj)

                        break
    ans.append(cans)

print(ans)
print(prod(ans))

def state(pos):
    sum = 0
    for i, j in pos:
        sum = sum * (n * m + 1) + (i * m + j)
    return sum

ans = []
for linestart, lineend in zip(sep, sep[1:]):

    mp = [[*line] for line in lines[linestart + 1:lineend]]
    n = len(mp)
    m = len(mp[0])

    print(f'line {linestart}..{lineend}')
    cans = 0

    robots = [(i, j) for i in range(n) for j in range(m) if mp[i][j] == '@']
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]


    hd = {(i, j): 0 for i in range(n) for j in range(m) if mp[i][j] == 'S'}
    q = deque(hd)
    while q:
        i, j = q.popleft()
        for di, dj in dirs:
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < m and mp[ni][nj] != '#' and (ni, nj) not in hd:
                hd[(ni, nj)] = hd[(i, j)] + 1
                q.append((ni, nj))

    INF = 100000


    def h(pos):
        return max(hd.get(p, INF) for p in pos)

    s = tuple(robots)
    ss = state(s)
    dis = {ss: 0}
    pq = [(h(s), 0, ss, s)]

    while pq:
        f, g, ss, pos = heapq.heappop(pq)
        if g > dis[ss]:
            continue
        if all(mp[i][j] == 'S' for i, j in pos):
            ans.append(g)
            break

        for di, dj in dirs:
            npos = tuple((i+di, j+dj) if 0 <= i+di < n and 0 <= j + dj < m and mp[i+di][j+dj] != '#' else (i,j) for i,j in pos)
            ns = state(npos)
            ng = g + 1
            if ng < dis.get(ns, INF):
                dis[ns] = ng
                heapq.heappush(pq, (ng + h(npos), ng, ns, npos))


print(ans)
print(prod(ans))
