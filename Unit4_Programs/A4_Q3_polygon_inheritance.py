# Assignment 4 - Q3
# Base class Polygon. Derived classes Triangle, Rectangle, Square with area methods.

class Polygon:
    def __init__(self, sides):
        self.sides = sides

class Triangle(Polygon):
    def __init__(self, base, height):
        super().__init__([base, height])
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height

class Rectangle(Polygon):
    def __init__(self, length, breadth):
        super().__init__([length, breadth])
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

class Square(Polygon):
    def __init__(self, side):
        super().__init__([side])
        self.side = side

    def area(self):
        return self.side * self.side

t = Triangle(10, 5)
r = Rectangle(8, 4)
s = Square(6)

print("Triangle  - base=10, height=5 -> Area:", t.area())
print("Rectangle - length=8, breadth=4 -> Area:", r.area())
print("Square    - side=6 -> Area:", s.area())

# -------Output-------
# Triangle  - base=10, height=5 -> Area: 25.0
# Rectangle - length=8, breadth=4 -> Area: 32
# Square    - side=6 -> Area: 36
