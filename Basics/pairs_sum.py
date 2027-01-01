a = [3, 5, 6, 8, 3, 2, 6, 7]
target = 10

for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] + a[j] == target:
            print(a[i], a[j])
