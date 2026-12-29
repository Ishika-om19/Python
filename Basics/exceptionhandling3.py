def check_even():
    try:
        num = int(input("enter a number:"))
        if num % 2 == 0:
            print("Accepted")
        else:
            print("not accepted")

    except ValueError:
        print("Not Accepted! please enter a even number")

check_even()
                      
