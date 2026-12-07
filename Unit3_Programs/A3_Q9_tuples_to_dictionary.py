# Assignment 3 - Q9
# Convert a list of tuples into a dictionary.

tuples_list = [("name", "Alice"), ("age", 22), ("course", "MCA"), ("semester", 3)]
print("List of Tuples:", tuples_list)

dictionary = dict(tuples_list)
print("Converted Dictionary:", dictionary)

print("\nAccessing values:")
print("Name:", dictionary["name"])
print("Course:", dictionary["course"])

# -------Output-------
# List of Tuples: [('name', 'Alice'), ('age', 22), ('course', 'MCA'), ('semester', 3)]
# Converted Dictionary: {'name': 'Alice', 'age': 22, 'course': 'MCA', 'semester': 3}
# Name: Alice
# Course: MCA
