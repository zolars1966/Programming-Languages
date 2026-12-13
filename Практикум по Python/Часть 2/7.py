from math import ceil


n, t = map(float, input().split())

print(ceil(n * 60 / t))
