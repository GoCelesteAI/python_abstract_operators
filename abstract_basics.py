# Abstract Classes

from abc import ABC, abstractmethod
import math

# Abstract Shape class
print("=== Abstract Shape Class ===")
class Shape(ABC):
  @abstractmethod
  def area(self):
    pass

  @abstractmethod
  def perimeter(self):
    pass

  def describe(self):
    return f"{self.__class__.__name__}: area={self.area():.2f}, perimeter={self.perimeter():.2f}"


# Rectangle implements both methods
class Rectangle(Shape):
  def __init__(self, width, height):
    self.width = width
    self.height = height

  def area(self):
    return self.width * self.height

  def perimeter(self):
    return 2 * (self.width + self.height)


# Circle implements both methods
class Circle(Shape):
  def __init__(self, radius):
    self.radius = radius

  def area(self):
    return math.pi * self.radius ** 2

  def perimeter(self):
    return 2 * math.pi * self.radius


# Cannot instantiate abstract class
try:
  s = Shape()
except TypeError as e:
  print(f"  Error: {e}")

print()

# Polymorphic loop
print("=== Polymorphic Shapes ===")
shapes = [Rectangle(5, 3), Circle(4), Rectangle(10, 2)]
for shape in shapes:
  print(f"  {shape.describe()}")

total = sum(s.area() for s in shapes)
print(f"  Total area: {total:.2f}")

print()

# Missing abstract method
print("=== Missing Method ===")
try:
  class Triangle(Shape):
    def area(self):
      return 0.5 * 3 * 4

  t = Triangle()
except TypeError as e:
  print(f"  Error: {e}")
