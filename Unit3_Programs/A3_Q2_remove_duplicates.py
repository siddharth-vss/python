# A3 Q2. Remove duplicate elements from a list.

original = [10, 20, 30, 20, 40, 10, 50, 30, 60]
print("Original List:", original)

unique = list(set(original))
unique.sort()
print("List after removing duplicates:", unique)

# -------Output-------
# Original List: [10, 20, 30, 20, 40, 10, 50, 30, 60]
# List after removing duplicates: [10, 20, 30, 40, 50, 60]
