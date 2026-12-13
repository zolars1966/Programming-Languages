n = int(input())

print(*sorted(list(map(int, input().split())), key=lambda x: 2 * abs(x) + (x > 0)))
