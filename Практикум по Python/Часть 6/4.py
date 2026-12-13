n = int(input())

*a, = map(int, input().split())

i = 0

o = []

while a[i]:
    o.append(i + 1)
    i = a[i] - 1

print(*o, i + 1, *o[::-1])
