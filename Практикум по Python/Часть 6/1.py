n = int(input())

*a, = map(int, input().split())

for i in range(n):
    if a[i] >= 270:
        print("Crash", i + 1)
        break
else:
    print("No crash")
