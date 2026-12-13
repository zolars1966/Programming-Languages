a = map(int, input().split())

for el in a:
    for i in range(2, el + 1):
        if el % i == 0:
            print(i, end=' ')
            break
