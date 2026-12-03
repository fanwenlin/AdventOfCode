from itertools import permutations

from sys import stdin

mp = [[*line.strip()] for line in stdin]
n = len(mp)
m = len(mp[0])

ans = 0
for i in range(n):
    for j in range(m):
        if mp[i][j] != '#':
            continue
        k = 1
        while j + k < m and i + k < n:
            if mp[i+k][j+k] == '#' and mp[i+k][j] == '#' and mp[i][j+k] == '#':
                ans += 1
            k += 1

print(ans)

ans2 = 0
points = [(i,j) for i in range(n) for j in range(m) if mp[i][j] == '#']
for a, b in permutations(points, 2):
    vec = (-a[0] + b[0], -a[1] + b[1])
    v1 = (-vec[1], vec[0])
    # v2 = (vec[1], -vec[0])
    b1 = (a[0] + v1[0], a[1] + v1[1])
    # b2 = (a[0] + v2[0], a[1] + v2[1])
    try:
        if 0 <= b1[0] < n and 0 <= b1[1] < m  and mp[b1[0]][b1[1]] == '#'  and 0 <= b1[0] + b[0] - a[0] < n and  0 <= b1[1]+b[1] - a[1] < m and mp[b1[0] + b[0] - a[0]][b1[1]+b[1] - a[1]] == '#':
            ans2 += 1
    except Exception:
        pass

print(ans2 // 4)
