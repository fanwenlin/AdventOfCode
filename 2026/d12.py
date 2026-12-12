import heapq
from collections import deque
from functools import cache
from sys import stdin

INF = int(1e18)


lines = [line.strip() for line in stdin if line.strip()]
sep = [i for i, line in enumerate(lines) if line.startswith('Room')]

# rooms[name] = (grid, mp)
#   grid: 上半部分 19x19 字符网格，每个字符是一个 room 名，展开时替换成那个 room
#   mp:   下半部分 19x19 地图，'.' 空地 '#' 墙
rooms = {}
for i, j in zip(sep, sep[1:] + [len(lines)]):
    block = lines[i + 1 : j]
    n = len(block) // 2
    rooms[lines[i][6:-2]] = (block[:n], block[n:])

N = len(next(iter(rooms.values()))[1])  # 19
M = N // 2  # 9

# edge: 0 up, 1 left, 2 down, 3 RIGHT
# d[p] to another rooms age: p + 2
d = [(-1, 0), (0, -1), (1, 0), (0, 1)]


# observed each edge only has one open node in the middle
def port_pos(p):
    return [(0, M), (M, 0), (N - 1, M), (M, N - 1)][p]


edges = [
    [(0, x) for x in range(N)],  # up
    [(x, 0) for x in range(N)],  # left
    [(N - 1, x) for x in range(N)],  # down
    [(x, N - 1) for x in range(N)],  # right
]
for name, (_, mp) in rooms.items():
    for p in range(4):
        assert [(r, c) for r, c in edges[p] if mp[r][c] == '.'] == [port_pos(p)], (name, p)


@cache
def allpaths(room, level):  # {(direction p, direction q): cost}
    grid, mp = rooms[room]
    ans = {}

    if level == 0:
        # bfs
        for p in range(4):
            u = port_pos(p)
            dis = {u: 0}
            q = deque([u])
            while q:
                i, j = q.popleft()
                for di, dj in d:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < N and 0 <= nj < N and mp[ni][nj] == '.' and (ni, nj) not in dis:
                        dis[(ni, nj)] = dis[(i, j)] + 1
                        q.append((ni, nj))
            for q_ in range(4):
                if q_ != p and port_pos(q_) in dis:
                    ans[(p, q_)] = dis[port_pos(q_)]
        return ans

    for p in range(4):
        u = (*port_pos(p), p)
        dis = {u: 0}
        q = [(0, u)]
        while q:
            c, (i, j, pp) = heapq.heappop(q)
            if c > dis[(i, j, pp)]:
                continue
            nextpaths = allpaths(grid[i][j], level - 1)
            nxt = [((i, j, qq), w) for (a, qq), w in nextpaths.items() if a == pp]
            di, dj = d[pp]
            ni, nj = i + di, j + dj
            if 0 <= ni < N and 0 <= nj < N:
                nxt.append(((ni, nj, (pp + 2) % 4), 1))
            for v, w in nxt:
                if c + w < dis.get(v, INF):
                    dis[v] = c + w
                    heapq.heappush(q, (c + w, v))
        for q_ in range(4):
            v = (*port_pos(q_), q_)
            if q_ != p and v in dis:
                ans[(p, q_)] = dis[v]
    return ans


for level in range(10):
    print(level, allpaths('T', level).get((1, 3)))
