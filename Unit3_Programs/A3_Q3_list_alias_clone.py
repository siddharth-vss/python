# Assignment 3 - Q3
# Demonstrate list aliasing and cloning.

original = [1, 2, 3, 4, 5]
print("Original:", original)

# Aliasing - both point to the same object
alias = original
alias[0] = 99
print("\nAfter alias[0] = 99:")
print("Alias:", alias)
print("Original (also changed):", original)
print("alias is original:", alias is original)

# Cloning - independent copy
original2 = [1, 2, 3, 4, 5]
clone = original2[:]
clone[0] = 99
print("\nAfter clone[0] = 99:")
print("Clone:", clone)
print("Original2 (unchanged):", original2)
print("clone is original2:", clone is original2)

# -------Output-------
# Original: [1, 2, 3, 4, 5]
# After alias[0] = 99:
# Alias: [99, 2, 3, 4, 5]
# Original (also changed): [99, 2, 3, 4, 5]
# alias is original: True
# After clone[0] = 99:
# Clone: [99, 2, 3, 4, 5]
# Original2 (unchanged): [1, 2, 3, 4, 5]
# clone is original2: False
