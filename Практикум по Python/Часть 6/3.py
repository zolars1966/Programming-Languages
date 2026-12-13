n = int(input())
*a, = map(int, input().split())

m = -(1e9 + 1)
c = 1

for i in range(n):
    if a[i] > m:
        m = a[i]
        c = 1
    elif a[i] == m:
        c += 1

    print(m, c, end=" ")
