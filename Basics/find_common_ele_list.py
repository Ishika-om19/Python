a = [10, 20, 30, 40, 50]
b = [30, 40, 50, 60, 70]
c = []

for x in a :
    if x in b :
        c.append(x)

print("common element=", c)
