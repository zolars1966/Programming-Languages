s = input()
alph = "abcdefghijklmnopqrstuvwxyz"

c = sorted([(-s.count(sym), sym) for sym in alph])

print(s.replace(c[0][1], ""))
