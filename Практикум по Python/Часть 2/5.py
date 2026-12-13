n, m, c, k = map(int, input().split())

s = max(n * m - k, 0)

print(((s // 200) + (s % 200 != 0)) * c)
