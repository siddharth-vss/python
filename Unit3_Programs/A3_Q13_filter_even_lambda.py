# Assignment 3 - Q13
# Filter even numbers from a list using filter() and a lambda expression.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 18, 21, 24]
print("Original List:", numbers)

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", even_numbers)

odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print("Odd Numbers:", odd_numbers)

# -------Output-------
# Original List: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 18, 21, 24]
# Even Numbers: [2, 4, 6, 8, 10, 12, 18, 24]
# Odd Numbers: [1, 3, 5, 7, 9, 11, 15, 21]
