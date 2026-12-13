p = [None, 2]
P = [0, 0, 1] + [1, 0] * 10002

for i in range(3, 10001, 2):
    if P[i]:
        p.append(i)

        for j in range(2 * i, 10001, i):
            P[j] = 0

n = int(input())

print(p[n])
