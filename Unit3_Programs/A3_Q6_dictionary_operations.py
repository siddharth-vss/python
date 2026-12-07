# Assignment 3 - Q6
# Create a dictionary of student names and marks.
# Perform insertion, deletion, and updating operations.

students = {"Alice": 85, "Bob": 72, "Charlie": 91, "Diana": 68}
print("Original Dictionary:", students)

# Insertion
students["Eve"] = 78
print("\nAfter inserting Eve:", students)

# Updating
students["Bob"] = 88
print("After updating Bob's marks:", students)

# Deletion
del students["Diana"]
print("After deleting Diana:", students)

# Accessing
print("\nCharlie's marks:", students["Charlie"])
print("All keys:", list(students.keys()))
print("All values:", list(students.values()))
print("All items:", list(students.items()))

# -------Output-------
# Original Dictionary: {'Alice': 85, 'Bob': 72, 'Charlie': 91, 'Diana': 68}
# After inserting Eve: {'Alice': 85, 'Bob': 72, 'Charlie': 91, 'Diana': 68, 'Eve': 78}
# After updating Bob's marks: {'Alice': 85, 'Bob': 88, 'Charlie': 91, 'Diana': 68, 'Eve': 78}
# After deleting Diana: {'Alice': 85, 'Bob': 88, 'Charlie': 91, 'Eve': 78}
# Charlie's marks: 91
