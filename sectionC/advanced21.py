#Write a program to handle exceptions (division by zero, invalid input).
try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

except ValueError:
    print("Error: Invalid input (enter numbers only)")

finally:
    print("Execution completed")