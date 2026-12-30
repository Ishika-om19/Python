numbers = [ 10, 15, 20, 10, 25, 30, 20, 35]
num = set(numbers)
even_num = []
for n in num :
    if n % 2 == 0:
        even_num.append(n)
print(even_num)
