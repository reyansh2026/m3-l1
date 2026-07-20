def addition(a,b):
    print(a+b)
def subtraction(a,b):
    print(a-b)
def multiplication(a,b):
    print(a*b)
def division(a,b):
    print(a/b)

try:
    choice=int(input("Choose between addition (1), subtraction (2), multiplication (3), division (4): "))
    x=float(input("The first number: "))
    y=float(input("The second number: "))
    if choice==1:
        print(f"The addition of {x} and {y}: "), addition(x,y)
    elif choice==2:
        print(f"The subtraction of {x} and {y}: "), subtraction(x,y)
    elif choice==3:
        print(f"The multiplication of {x} and {y}: "), multiplication(x,y)
    elif choice==4:
        print(f"The division of {x} and {y}: "), division(x,y)
    else:
        if choice!=1 or 2 or 3 or 4:
            print("Invalid choice.")
except (ValueError, TypeError):
    print("Invalid choice.")
