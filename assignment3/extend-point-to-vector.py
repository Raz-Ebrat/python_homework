

# Task 5: Extending a Class

import math


class Point:
    # The __init__ method runs when we create a new Point object.
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Equality method.
    # This lets us compare two Point objects using ==.
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # String representation method.
    # This controls how the Point prints.
    def __str__(self):
        return f"Point({self.x}, {self.y})"

    # Euclidean distance method.
    # Formula: square root of ((x2 - x1)^2 + (y2 - y1)^2)
    def distance_to(self, other):
        return math.sqrt((other.x - self.x) ** 2 + (other.y - self.y) ** 2)


class Vector(Point):
    # Vector uses the same __init__ method from Point.
    # So we do not need to write __init__ again.

    # Override string representation.
    # This makes Vector print differently from Point.
    def __str__(self):
        return f"Vector<{self.x}, {self.y}>"

    # Override the + operator for vector addition.
    def __add__(self, other):
        new_x = self.x + other.x
        new_y = self.y + other.y
        return Vector(new_x, new_y)


# Mainline code: demonstrate all classes and methods

# Create Point objects
point1 = Point(3, 4)
point2 = Point(3, 4)
point3 = Point(6, 8)

print(point1)
print(point3)

# Demonstrate equality
print(point1 == point2)  # True
print(point1 == point3)  # False

# Demonstrate Euclidean distance
print(point1.distance_to(point3))

# Create Vector objects
vector1 = Vector(2, 3)
vector2 = Vector(5, 7)

# Demonstrate Vector string representation
print(vector1)
print(vector2)

# Demonstrate vector addition
vector3 = vector1 + vector2
print(vector3)

# Demonstrate that Vector still has Point methods
print(vector1.distance_to(vector2))
print(vector1 == Vector(2, 3))
