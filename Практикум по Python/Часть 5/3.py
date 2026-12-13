s = input().strip()
n = int(input())

d = {}
for _ in range(n):
    w = input().strip()
    r = input().strip()
    d[w] = r

for i in range(1, len(s)):
    p1 = s[:i]
    p2 = s[i:]
    if p1 in d and p2 in d:
        print(d[p1] + d[p2])
        break