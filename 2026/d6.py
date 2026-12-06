from itertools import permutations
from collections import defaultdict
from sys import stdin

lines = [line.strip() for line in stdin]

to = defaultdict(list)
cnt = 0
d = defaultdict(int)
for l in lines:
    a, bs = l.split('-')
    a = int(a)
    for b in map(int ,bs.split(',')):
        d[a] += 1
        d[b] += 1
        to[a] += [b]
        to[b] += [a]


vis = {}
dis = defaultdict(int)

e = [b for a,b in sorted([(i[1], i[0]) for i in d.items()])[:4]]
q = e[:]
last = None

while q:
    u = q.pop(0)
    last = u
    for nxt in to[u]:
        if nxt not in vis:
            q.append(nxt)
            vis[nxt] = True
            dis[nxt] = dis[u] + 1
print(last)
print(dis[1], dis[2], dis[3])

cons = {1:[47,30], 2:[29,59], 3:[56,35]}

# print(len(vis))
n = 41
coords = [(0,0), (0,40), (40,0), (40,40)]
def bfs(u, dis):
    dis[u] = 0
    q = [u]
    while q:
        u = q.pop(0)
        last = u
        for nxt in to[u]:
            if nxt not in dis:
                q.append(nxt)
                dis[nxt] = dis[u] + 1
dis4 = [{} for i in range(4)]


for i, u in enumerate(e):
    bfs(u, dis4[i])

combs = zip(e, dis4)

for (p0, dis0), (p1, dis1) in permutations(combs, 2):
    c1x = (dis0[1] + dis1[1] - n)//2
    c1y = dis0[1] - c1x
    shiftx = cons[1][0] - c1x
    shifty = cons[1][1] - c1y
    flag = True
    for i, (u,v) in cons.items():
        cx = (dis0[i] + dis1[i] - n)//2
        cy = dis0[i] - cx
        if shiftx != u - cx or shifty != v - cy:
            flag = False
            break
    if flag:
        t = 2026
        ansx = (dis0[t] + dis1[t] - n)//2
        ansy = dis0[t] - ansx
        print('ans: ', ansx + shiftx, ',', ansy + shifty, sep='')
