
q = int(input())

for _ in range(q):
    n = int(input())
    t = list(map(int, input().split()))

    e = 0
    for i in range(0, n):
        if t[i - 1] != t[i] and t[i] != t[(i + 1) % n] and t[(i + 1) % n] != t[i - 1]:
            e += 1

    if e:
        print(3)
        for i in range(0, n):
            if t[i - 1] != t[i] and t[i] != t[(i + 1) % n] and t[(i + 1) % n] != t[i - 1]:
                print("3 ", end="")
            else:
                print("12"[i % 2] + " ", end="")
    else:
        if len(set(t)) == 1:
            print(1)
            print("1 " * n)
        else:
            print(2)
            print("1 2 " * (n // 2) + "1" * (n % 2))
