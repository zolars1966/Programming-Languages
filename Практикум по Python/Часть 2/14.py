n = int(input())

a = 0
b = 0

for i in range(n):
    x = int(input())

    if x % 3 == 0:
        a += 2
    else:
        b += 1

print(a, b, sep=":")
