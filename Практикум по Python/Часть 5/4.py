n, m = map(int, input().split())
matrix = [input().split() for _ in range(n)]
matrix_t = [[0] * n for _ in range(m)]

for j in range(m):
    for i in range(n):
        matrix_t[j][i] = matrix[i][j]
        print(matrix[i][j], end=' ')
    print()
