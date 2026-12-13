s = input().strip()

if '.' in s:
	r, k = s.split('.')

	if len(k) == 2:
		k = int(k)
	elif len(k) == 1:
		k = int(k) * 10
	else:
		k = 0

	if len(r):
		r = int(r)
	else:
		r = 0

else:
	k = 0

	if len(s):
		r = int(s)
	else:
		r = 0

print(r, "rub", k, "kop")
