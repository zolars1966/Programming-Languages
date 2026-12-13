n = int(input())

a = [input() for _ in range(n)]
e = False

for i in range(1, n - 1):
    if a[i - 1] == a[i + 1]:
        print(i + 1, end=" ")
        e = True

if not e:
    print(-1)
