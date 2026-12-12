# Assignment 5 - Q1
# Perform division of two numbers.
# Demonstrate ZeroDivisionError (divide by zero) and ValueError (invalid input).

def perform_division(a, b):
    result = a / b
    return result

# Case 1: Normal division
try:
    print("Case 1: Normal division")
    print("10 / 2 =", perform_division(10, 2))
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except ValueError:
    print("Error: Invalid input. Please enter numeric values.")

# Case 2: Division by zero
try:
    print("\nCase 2: Division by zero")
    print("10 / 0 =", perform_division(10, 0))
except ZeroDivisionError as e:
    print("ZeroDivisionError caught:", e)
except ValueError as e:
    print("ValueError caught:", e)

# Case 3: Invalid (non-numeric) input
try:
    print("\nCase 3: Invalid non-numeric input")
    num1 = int("abc")
    num2 = int("5")
    print(perform_division(num1, num2))
except ZeroDivisionError as e:
    print("ZeroDivisionError caught:", e)
except ValueError as e:
    print("ValueError caught:", e)

# -------Output-------
# Case 1: Normal division
# 10 / 2 = 5.0
#
# Case 2: Division by zero
# ZeroDivisionError caught: division by zero
#
# Case 3: Invalid non-numeric input
# ValueError caught: invalid literal for int() with base 10: 'abc'
