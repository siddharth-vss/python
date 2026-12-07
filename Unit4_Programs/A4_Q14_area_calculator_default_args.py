# Assignment 4 - Q14
# Class AreaCalculator using default arguments to calculate area of square or rectangle.

class AreaCalculator:
    def calculate_area(self, length, breadth=None):
        if breadth is None:
            area = length * length
            print("Square with side {}: Area = {}".format(length, area))
        else:
            area = length * breadth
            print("Rectangle with length {} and breadth {}: Area = {}".format(length, breadth, area))

calc = AreaCalculator()

print("--- Square (one argument) ---")
calc.calculate_area(5)
calc.calculate_area(9)

print("\n--- Rectangle (two arguments) ---")
calc.calculate_area(8, 4)
calc.calculate_area(12, 7)

# -------Output-------
# --- Square ---
# Square with side 5: Area = 25
# Square with side 9: Area = 81
# --- Rectangle ---
# Rectangle with length 8 and breadth 4: Area = 32
# Rectangle with length 12 and breadth 7: Area = 84
