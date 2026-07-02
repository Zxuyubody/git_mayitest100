a = ["1", 1, "1", 2]
a = list(set(a))
print(a)

c = ["1", 1, "1", 2]
d = []
for i in c:
    if i not in d:
        d.append(i)
print(d)
