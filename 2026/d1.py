from collections import Counter
from sys import stdin

lines = [line.strip() for line in stdin]
Xs = list(map(int, lines))
count = Counter(Xs)
a, b, c = count.most_common(3)
print(a[0]*b[0]*c[0])

rc = {(elem[1], elem[0]) for elem in count.items()}
rc = sorted(rc)
print(rc[0][1] * rc[1][1] * rc[2][1])
