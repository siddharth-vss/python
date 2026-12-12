# Assignment 5 - Q2
# Accept an integer and display its square.
# Handle ValueError when non-numeric input is given.

def display_square(value):
    number = int(value)
    print("Number:", number)
    print("Square:", number ** 2)

# Case 1: Valid integer input
try:
    print("Case 1: Valid integer input")
    display_square("9")
except ValueError as e:
    print("ValueError caught:", e)

# Case 2: Float string — int() raises ValueError
try:
    print("\nCase 2: Float string input ('3.14')")
    display_square("3.14")
except ValueError as e:
    print("ValueError caught:", e)

# Case 3: Non-numeric string
try:
    print("\nCase 3: Non-numeric string ('hello')")
    display_square("hello")
except ValueError as e:
    print("ValueError caught:", e)

# -------Output-------
# Case 1: Valid integer input
# Number: 9
# Square: 81
#
# Case 2: Float string input ('3.14')
# ValueError caught: invalid literal for int() with base 10: '3.14'
#
# Case 3: Non-numeric string ('hello')
# ValueError caught: invalid literal for int() with base 10: 'hello'
