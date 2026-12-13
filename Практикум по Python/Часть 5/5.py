import math

w, h, s = map(int, input().split())
n = int(input())

t = []
for _ in range(n):
    x, y = map(int, input().split())
    k = x // s

    t.append(((k, k % 2 and -y or y, x), x, y))

t.sort()

o = 0
for i in range(1, n):
    x1, y1 = t[i - 1][1], t[i - 1][2]
    x2, y2 = t[i][1], t[i][2]
    o += math.hypot(x1 - x2, y1 - y2)

print(o)