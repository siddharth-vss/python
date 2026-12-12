# Assignment 5 - Q3
# Demonstrate handling of multiple built-in exceptions:
# ZeroDivisionError, ValueError, IndexError, KeyError

# 1. ZeroDivisionError
print("--- ZeroDivisionError ---")
try:
    result = 100 / 0
    print("Result:", result)
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)

# 2. ValueError
print("\n--- ValueError ---")
try:
    number = int("xyz")
    print("Number:", number)
except ValueError as e:
    print("ValueError:", e)

# 3. IndexError
print("\n--- IndexError ---")
try:
    my_list = [10, 20, 30]
    print("List:", my_list)
    print("Accessing index 10:", my_list[10])
except IndexError as e:
    print("IndexError:", e)

# 4. KeyError
print("\n--- KeyError ---")
try:
    student = {"name": "Alice", "marks": 85}
    print("Dictionary:", student)
    print("Accessing key 'grade':", student["grade"])
except KeyError as e:
    print("KeyError:", e)

# 5. Multiple exceptions in one try block
print("\n--- Multiple Exceptions in One Block ---")
data = [5, 0, "abc"]
for item in data:
    try:
        result = 100 / int(item)
        print("100 /", item, "=", result)
    except ZeroDivisionError:
        print("ZeroDivisionError: Cannot divide by zero for item:", item)
    except ValueError:
        print("ValueError: Invalid value for item:", repr(item))

# -------Output-------
# --- ZeroDivisionError ---
# ZeroDivisionError: division by zero
#
# --- ValueError ---
# ValueError: invalid literal for int() with base 10: 'xyz'
#
# --- IndexError ---
# List: [10, 20, 30]
# IndexError: list index out of range
#
# --- KeyError ---
# Dictionary: {'name': 'Alice', 'marks': 85}
# KeyError: 'grade'
#
# --- Multiple Exceptions in One Block ---
# 100 / 5 = 20.0
# ZeroDivisionError: Cannot divide by zero for item: 0
# ValueError: Invalid value for item: 'abc'
