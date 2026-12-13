from math import floor, ceil


a, b = map(float, input().split())

print(floor(b) - ceil(a) + 1)
