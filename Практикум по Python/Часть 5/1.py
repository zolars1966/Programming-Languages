n, m = map(int, input().split())
a = list(map(float, input().split()))

for _ in range(m):
    b = []
    for i in range(n):
        if i == 0:
            b.append((2 * a[0] + a[1]) / 3)
        elif i == n - 1:
            b.append((2 * a[-1] + a[-2]) / 3)
        else:
            b.append((a[i - 1] + a[i] + a[i + 1]) / 3)
    a = b

print(*a)
