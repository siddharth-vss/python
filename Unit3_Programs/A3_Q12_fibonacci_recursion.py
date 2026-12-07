# Assignment 3 - Q12
# Generate the Fibonacci series using a recursive function.

def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

n_terms = 10
print("Fibonacci Series (first {} terms):".format(n_terms))
for i in range(n_terms):
    print(fibonacci(i), end=" ")
print()

# -------Output-------
# Fibonacci Series (first 10 terms):
# 0 1 1 2 3 5 8 13 21 34
