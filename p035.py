a = [1, 2, 3]
b = (4, 5, 6)

for i, j in zip(a, b):
  print(i + j)

print(zip(a, b))
print(list(zip(a, b)))