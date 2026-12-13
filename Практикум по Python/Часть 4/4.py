a = "1234567890"
b = "qwertyuiop"
c = "asdfghjkl"
d = "zxcvbnm"

for _ in range(int(input())):
    p = input()

    x, y, z, w = 0, 0, 0, 0

    for sym in p:
        x += sym in a
        y += sym in b
        z += sym in c
        w += sym in d

    if x * y * z * w:
        print("strong")
    else:
        print("weak")
