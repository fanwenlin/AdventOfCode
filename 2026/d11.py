from sys import stdin

lines = [line.strip() for line in stdin]
acc = 2026
for line in lines:
    if 'if' in line:
        line += ' else acc'
    exec(line)
print(acc)


INF = int(1e18)
# (left, right, cnt) : [left, right)
ops = [(-INF, INF, 1)]


for line in lines:
    match line.split():
        case ["acc", "=", oprand1, op, oprand2]:
            number = oprand2 if oprand2 != "acc" else oprand1
            number = int(number)
            if op == '-':
                if oprand2 == 'acc':
                    ops = [(-r + 1 + number, -l + 1 + number, cnt) for (l, r, cnt) in ops]
                else:
                    ops = [(l - number, r - number, cnt) for (l, r, cnt) in ops]
            else:
                ops = [(l + number, r + number, cnt) for (l, r, cnt) in ops]

        case ["acc", "=", oprand1, op, oprand2, "if", "acc", cond, condnumber]:
            condnumber = int(condnumber)

            number = oprand2 if oprand2 != "acc" else oprand1
            number = int(number)
            nops = []

            p = condnumber if cond == '<' else condnumber + 1
            for l, r, cnt in ops:
                if l < p < r:
                    if cond == '<':
                        nops.append((p, r, cnt))
                        if op == '-':
                            if oprand2 == 'acc':
                                nops.append((-p + 1 + number, -l + 1 + number, cnt))
                            else:
                                nops.append((l - number, p - number, cnt))
                        else:
                            nops.append((l + number, p + number, cnt))
                    else:
                        # cond = '>'
                        nops.append((l, p, cnt))
                        if op == '-':
                            if oprand2 == 'acc':
                                nops.append((-r + 1 + number, -p + 1 + number, cnt))
                            else:
                                nops.append((p - number, r - number, cnt))
                        else:
                            nops.append((p + number, r + number, cnt))
                elif (cond == '<' and p <= l) or (cond == '>' and r <= p):
                    nops.append((l, r, cnt))
                else:
                    if op == '-':
                        if oprand2 == 'acc':
                            nops.append((-r + 1 + number, -l + 1 + number, cnt))
                        else:
                            nops.append((l - number, r - number, cnt))
                    else:
                        nops.append((l + number, r + number, cnt))

            xs = [(x) for (x, _, _) in nops] + [(y) for (_, y, _) in nops]
            xs = sorted(list(set(xs)))
            d = {x: i for i, x in enumerate(xs)}
            cntd = {x: 0 for x in xs}
            for l, r, cnt in nops:
                idx = d[l]
                while idx < len(xs) and xs[idx] != r:
                    cntd[xs[idx]] += cnt
                    idx += 1

            ops = [(l, r, cntd[l]) for l, r in zip(xs, xs[1:])]

            # print(ops)

        case _:
            print(line.split())

target = 2026
for l, r, cnt in ops:
    if l <= target and target < r:
        print(cnt)
