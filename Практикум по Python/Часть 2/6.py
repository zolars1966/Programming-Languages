n, m, k = map(int, input().split())

# m %= k

o = n * m

print(o // k + (o % k != 0))
