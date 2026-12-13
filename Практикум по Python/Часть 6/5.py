a = [input() for _ in range(8)][::-1]
w = 0
b = 0

for r in range(8):
    for c in range(8):
        if a[r][c] == 'w':
            if r + 1 < 8:
                if a[r + 1][c] == '.':
                    w += 1
                    if r == 1 and a[r + 2][c] == '.':
                        w += 1
                if c - 1 >= 0 and a[r + 1][c - 1] == 'b':
                    w += 1
                if c + 1 < 8 and a[r + 1][c + 1] == 'b':
                    w += 1

        elif a[r][c] == 'b':
            if r - 1 >= 0:
                if a[r - 1][c] == '.':
                    b += 1
                    if r == 6 and a[r - 2][c] == '.':
                        b += 1
                if c - 1 >= 0 and a[r - 1][c - 1] == 'w':
                    b += 1
                if c + 1 < 8 and a[r - 1][c + 1] == 'w':
                    b += 1

print(w, b)