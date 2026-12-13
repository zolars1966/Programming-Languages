n = int(input())
arr = list(map(int, input().split()))

res = ""

for x in arr:
    b = bin(x)[2:]
    y = bin(len(b))[2:]
    z = len(y)

    res += "0" * (z - 1) + y + b[1:]

print(res)
