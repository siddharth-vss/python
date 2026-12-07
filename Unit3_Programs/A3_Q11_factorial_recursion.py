# Assignment 3 - Q11
# Find the factorial of a number using recursion.

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("factorial(0) =", factorial(0))
print("factorial(1) =", factorial(1))
print("factorial(5) =", factorial(5))
print("factorial(7) =", factorial(7))
print("factorial(10) =", factorial(10))

# -------Output-------
# factorial(0) = 1
# factorial(1) = 1
# factorial(5) = 120
# factorial(7) = 5040
# factorial(10) = 3628800
