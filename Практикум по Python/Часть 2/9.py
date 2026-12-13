s = input()

o = 0

for el in s:
	if '9' >= el >= '0':
		o += ord(el) - ord('0')

print(o)
