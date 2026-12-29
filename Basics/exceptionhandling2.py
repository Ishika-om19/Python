def even(num):
        if num%2 == 0:
            print('Accepted')
        else:
            print('Not accepted')

try:
    num = int(input("Enter a number: "))
    even(num)
    
except ValueError:
    print("Not Accepted ! please enter even number.")

    
