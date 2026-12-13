n = int(input())

a, b, c = 0, 0, 0

for i, x in enumerate(map(int, input().split())):
    a += x == 1
    b += x == 2
    c += x == 3

    if a * b * c:
        print(i + 1)
        break
else:
    print(n)
