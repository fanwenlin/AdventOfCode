from collections import Counter
s = 'roygbv' * 1000
t = input()
step = 0
ans = 0
for i, c in enumerate(s[1:]):
    if t[step] == c:
        step+=1
        if step >= len(t):
            ans = i+1
            break
print(ans, step)

x = ['oygbvr'.index(c) for c in t]
c = Counter(x)
t = sorted(c.items(), reverse=True)
last = 5
ans = 0
for key, count in t:
    ans += (count-1) * 6
    ans += 6 if key == 5 else (-last + key + 6)%6
    last = key
print(ans)
