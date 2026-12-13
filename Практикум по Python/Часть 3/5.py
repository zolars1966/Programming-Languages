s = input()
i = 0
res = []

while i < len(s):
    z = 1
    
    while s[i] == '0':
        z += 1
        i += 1
    
    y_str = s[i : i + z]
    i += z
    y = int(y_str, 2)
    
    x_str = "1" + s[i : i + y - 1]
    i += y - 1

    res.append(int(x_str, 2))

print(len(res))
print(*res)
