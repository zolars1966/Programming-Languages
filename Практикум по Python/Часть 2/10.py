s = input()

o = ""

d = {'(':')', ')':'('}

for sym in s[::-1]:
	o += d[sym]

print(o)
