from collections import defaultdict
pts  = [x.strip('[]') for x in input().split()]
n = len(pts)
print(pts)

def move(x, i):
    p = pts[i]
    if p[0] == '*':
        b = int(p[1:])
        x= x*b
    elif p[0] == '/':
        b = int(p[1:])
        x= x//b
    elif '->' in p:
        a, c = p.split('->')
        x= int(str(x).replace(a, c))
    elif p == 'oct':
        x = int(oct(x)[2:])
    elif p == 'bksp':
        x= x // 10
    else:
        b = int(p)
        x= x *10 + b
    return x

state = 0
vis = set()
vis.add(0)
dis = defaultdict(int)
dis[0] = 0
q = [state]
ans = 0
while q:
    x = q.pop(0)

    disx = dis[x]

    ans += x

    # # --- part 1 ---
    # if disx == 3:
    #     continue
    # # ---
    #
    for i in range(n):
        nxt = move(x, i)
        # --- part 2 ---
        if nxt > 9999:
            continue
        # ---

        if nxt in vis:
            continue
        # print(x, f'dis[{disx}]', 'next', pts[i], nxt)
        q.append(nxt)
        vis.add(nxt)
        dis[nxt]= disx + 1
print(ans)
