def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    b = [0] * n

    for i in range(1, n - 1):
        if a[i - 1] < a[i] > a[i + 1]:
            b[i] = 1

    pref = [0] * (n + 1)

    for i in range(n):
        pref[i + 1] = pref[i] + b[i]

    max_pieces = -1
    best_x = -1

    for x in range(n - k + 1):
        left_inner = x + 1
        right_inner = x + k - 2

        peaks = pref[right_inner + 1] - pref[left_inner]
        pieces = peaks + 1

        if pieces > max_pieces:
            max_pieces = pieces
            best_x = x + 1

    print(max_pieces, best_x)


if __name__ == '__main__':
    t = int(input())
    for _ in range(t):
        solve()