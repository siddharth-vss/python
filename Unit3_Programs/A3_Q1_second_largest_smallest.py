# A3 Q1. Find the second-largest and second-smallest elements in a list.

numbers = [15, 3, 42, 8, 27, 56, 11, 34]
print("List:", numbers)

sorted_unique = sorted(set(numbers))
print("Second Smallest:", sorted_unique[1])
print("Second Largest:", sorted_unique[-2])

# -------Output-------
# List: [15, 3, 42, 8, 27, 56, 11, 34]
# Second Smallest: 8
# Second Largest: 42
