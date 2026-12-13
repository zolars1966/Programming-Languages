koz = input()
n = int(input())

r = ["6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
res = []

for i in range(n):
    r1, s1 = input().split()
    r2, s2 = input().split()

    f = False
    if s1 == s2:
        if r.index(r2) > r.index(r1):
            f = True
    elif s2 == koz and s1 != koz:
        f = True

    if f:
        res.append("1")
    else:
        res.append("0")

print(" ".join(res))
