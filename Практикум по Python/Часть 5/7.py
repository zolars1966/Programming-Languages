n = int(input())
b = []

for _ in range(n):
    w, s = map(int, input().split())
    b.append((w + s, w, s))

b.sort()
o = 0
w = 0

for _, w, s in b:


print(o)
