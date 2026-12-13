a = input().split()

for i, el in enumerate(a):
	a[i] = el[::-1]

print(" ".join(a))
