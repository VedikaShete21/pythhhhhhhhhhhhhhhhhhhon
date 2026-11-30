# This program demonstrates exception handling in Python.
try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    result = a / b
    print("Division =", result)
#zero division error handling
except ZeroDivisionError:
    print("Invalid: Cannot divide by zero")

except ValueError:
    print("Invalid Input")

except NameError:
    print("Invalid Input")

finally:
    print("Thank you for using the program");