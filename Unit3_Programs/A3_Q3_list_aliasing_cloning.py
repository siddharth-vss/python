# A3 Q3. Demonstrate list aliasing and cloning.

original = [1, 2, 3, 4, 5]
print("Original List:", original)

# Aliasing: alias points to the same object
alias = original
alias[0] = 99
print("\n-- Aliasing --")
print("Alias List:", alias)
print("Original after modifying alias:", original)
print("Same object (alias is original):", alias is original)

# Cloning: clone is an independent copy
original2 = [1, 2, 3, 4, 5]
clone = original2.copy()
clone[0] = 99
print("\n-- Cloning --")
print("Clone List:", clone)
print("Original after modifying clone:", original2)
print("Same object (clone is original2):", clone is original2)

# -------Output-------
# Original List: [1, 2, 3, 4, 5]
# 
# -- Aliasing --
# Alias List: [99, 2, 3, 4, 5]
# Original after modifying alias: [99, 2, 3, 4, 5]
# Same object (alias is original): True
# 
# -- Cloning --
# Clone List: [99, 2, 3, 4, 5]
# Original after modifying clone: [1, 2, 3, 4, 5]
# Same object (clone is original2): False
