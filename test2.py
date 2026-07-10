def add(x,y):
    return x + y
  
def subtract(x,y):
    return x - y
    
def multiply(x,y):
    return x * y
    
def divide(x,y):
    return x/y
    
try:
    x = float(input("Please enter the first number: "))
    y = float(input("Please enter the second number: "))


    print("The four options of operation are: ")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    choice = int(input("Please pick your operation for the numbers: "))
    if choice == 1:
        print("The addition of the numbers will give: ", add(x,y))
    elif choice == 2:
        print("The subtraction of the numbers will give: ", subtract(x,y))
    elif choice == 3:
        print("The multiplication of the numbers will give: ", multiply(x,y))
    elif choice == 4:
        print("The division of the numbers will give: ", divide(x,y))
    else:
        print("Invalid choice")

except ValueError:
    print("Please enter numbers for the choices")
except ZeroDivisionError:
    print("The number can't be divided by 0")