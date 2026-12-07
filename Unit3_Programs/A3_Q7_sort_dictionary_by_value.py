# Assignment 3 - Q7
# Sort a dictionary based on its values.

scores = {"Alice": 85, "Bob": 72, "Charlie": 91, "Diana": 68, "Eve": 78}
print("Original Dictionary:", scores)

sorted_asc = dict(sorted(scores.items(), key=lambda x: x[1]))
print("\nSorted by value (Ascending):", sorted_asc)

sorted_desc = dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))
print("Sorted by value (Descending):", sorted_desc)

# -------Output-------
# Original Dictionary: {'Alice': 85, 'Bob': 72, 'Charlie': 91, 'Diana': 68, 'Eve': 78}
# Sorted by value (Ascending): {'Diana': 68, 'Bob': 72, 'Eve': 78, 'Alice': 85, 'Charlie': 91}
# Sorted by value (Descending): {'Charlie': 91, 'Alice': 85, 'Eve': 78, 'Bob': 72, 'Diana': 68}
