fruits ={
    "Apple": 100,
    "Mango": 80,
    "Banana": 40,
    "Orange":60,
    "Grapes":90
    }
total = 0
for key, value in fruits.items():
    total = total + value

print("Total Price =", total)
