#Write a program to implement a simple calculator using functions.
a = float(input("Enter first: "))
b = float(input("Enter second: "))
output = input("Enter + - * /: ")

if output == "+": 
    print(a+b)
elif output == "-": 
    print(a-b)
elif output == "*": 
    print(a*b)
elif output == "/":
    if b!=0: 
        print(a/b)
    else: print("Cannot divide by zero")
else:
    print("Invalid operator")