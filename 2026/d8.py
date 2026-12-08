from math import isqrt
s= 'nvwdmbkh'
n = len(s)
p_idx = 1240
p_len = 16
i = 1
while True:
    s = s + s[i-1:(2*i-1)][::-1]
    if len(s) > p_idx + p_len:
        break
    i += 1

print(s[p_idx-1:(p_idx + p_len-1)])
p_idx += 100000000000000
def find(idx, turn=None):
    if turn is None:
        if idx - n < 0:
            return s[idx]
        i = isqrt((idx - n)*2)
        while (i + 1)*i//2 + n <= idx:
            i += 1
        turn = i

    r_sub_idx = idx - n - (turn-1)*turn//2
    sub_idx = turn - r_sub_idx - 1
    return find(sub_idx + turn - 1)

print(''.join([find(i) for i in range(p_idx-1, p_len + p_idx - 1)]))
