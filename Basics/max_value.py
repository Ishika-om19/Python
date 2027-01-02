data = {
    "A": 45,
    "B": 78,
    "C": 92,
    "D": 65
    }

max_value = 0
max_key = ""

for key, value in data.items():
    if value > max_value:
        max_value = value
        max_key = key

print("Key with max value: ", max_key)
print("Maximum value: ", max_value)
