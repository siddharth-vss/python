# Assignment 3 - Q4
# Create and access nested lists.

students = [
    ["Alice", 85, "MCA"],
    ["Bob", 72, "MCA"],
    ["Charlie", 91, "MCA"]
]

print("Nested List:")
for student in students:
    print(student)

print("\nAccessing elements:")
print("First student:", students[0])
print("Second student name:", students[1][0])
print("Third student marks:", students[2][1])
print("Element [0][2]:", students[0][2])

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("\nMatrix:")
for row in matrix:
    print(row)
print("Element at [1][2]:", matrix[1][2])

# -------Output-------
# Nested List:
# ['Alice', 85, 'MCA']
# ['Bob', 72, 'MCA']
# ['Charlie', 91, 'MCA']
# First student: ['Alice', 85, 'MCA']
# Second student name: Bob
# Third student marks: 91
# Element [0][2]: MCA
# Element at [1][2]: 6
