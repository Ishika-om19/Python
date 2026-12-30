numbers = [39, 45, 33, 66, 22, 75, 31]
largest = sec_largest = 0

for x in numbers:
    if x > largest:
        sec_largest = largest
        largest = x
    elif x != largest and  x > sec_largest:
        sec_largest = x

print(largest)
print(sec_largest)
