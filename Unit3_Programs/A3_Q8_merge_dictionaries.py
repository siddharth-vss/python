# Assignment 3 - Q8
# Merge two dictionaries and add values for common keys.

dict1 = {"a": 10, "b": 20, "c": 30}
dict2 = {"b": 5, "c": 15, "d": 40}
print("Dictionary 1:", dict1)
print("Dictionary 2:", dict2)

merged = {}
for key in dict1:
    merged[key] = dict1[key]
for key in dict2:
    if key in merged:
        merged[key] = merged[key] + dict2[key]
    else:
        merged[key] = dict2[key]

print("\nMerged Dictionary (common keys added):", merged)

# -------Output-------
# Dictionary 1: {'a': 10, 'b': 20, 'c': 30}
# Dictionary 2: {'b': 5, 'c': 15, 'd': 40}
# Merged Dictionary (common keys added): {'a': 10, 'b': 25, 'c': 45, 'd': 40}
