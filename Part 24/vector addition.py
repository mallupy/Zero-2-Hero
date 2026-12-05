# Vector Addition

# Create a class Vector with x and y coordinates.
# Overload the + operator to add two vector objects.

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def add(self, other):
        return self.x + other.x, self.y + other.y

    def sub(self, other):
        return self.x - other.x, self.y - other.y

    def __add__(self, other):
        return self.x + other.x, self.y + other.y

    def __sub__(self, other):
        return self.x - other.x, self.y - other.y


v1 = Vector(10, 20)
v2 = Vector(30, 50)

print(v1.add(v2))
print(v1.sub(v2))

print(v1 + v2)
print(v1 - v2)