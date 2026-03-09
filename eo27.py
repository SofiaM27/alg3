n = int(input())

b = bin(n)[2:]
k = len(b)

max_val = 0

for i in range(k):
    rotated = b[i:] + b[:i]
    val = int(rotated, 2)
    max_val = max(max_val, val)

print(max_val)