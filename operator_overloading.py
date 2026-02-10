# Operator Overloading

# Vector class with operators
print("=== Vector Class ===")
class Vector:
  def __init__(self, x, y):
    self.x = x
    self.y = y

  def __str__(self):
    return f"Vector({self.x}, {self.y})"

  def __repr__(self):
    return f"Vector({self.x}, {self.y})"

  def __add__(self, other):
    return Vector(self.x + other.x, self.y + other.y)

  def __sub__(self, other):
    return Vector(self.x - other.x, self.y - other.y)

  def __mul__(self, scalar):
    return Vector(self.x * scalar, self.y * scalar)

  def __eq__(self, other):
    return self.x == other.x and self.y == other.y

  def __len__(self):
    return int((self.x ** 2 + self.y ** 2) ** 0.5)


v1 = Vector(3, 4)
v2 = Vector(1, 2)
print(f"  v1 = {v1}")
print(f"  v2 = {v2}")

print()

# Addition and subtraction
print("=== Add and Subtract ===")
print(f"  v1 + v2 = {v1 + v2}")
print(f"  v1 - v2 = {v1 - v2}")

print()

# Scalar multiply and magnitude
print("=== Multiply and Length ===")
print(f"  v1 * 3 = {v1 * 3}")
print(f"  len(v1) = {len(v1)}")

print()

# Equality
print("=== Equality ===")
v3 = Vector(3, 4)
print(f"  v1 == v3: {v1 == v3}")
print(f"  v1 == v2: {v1 == v2}")

print()

# Money class with comparison
print("=== Money Class ===")
class Money:
  def __init__(self, amount, currency="USD"):
    self.amount = amount
    self.currency = currency

  def __str__(self):
    return f"${self.amount:.2f} {self.currency}"

  def __add__(self, other):
    if self.currency != other.currency:
      raise ValueError("Cannot add different currencies")
    return Money(self.amount + other.amount, self.currency)

  def __gt__(self, other):
    return self.amount > other.amount

  def __ge__(self, other):
    return self.amount >= other.amount


price = Money(29.99)
tax = Money(2.40)
total = price + tax
print(f"  Price: {price}")
print(f"  Tax: {tax}")
print(f"  Total: {total}")
print(f"  Price > Tax: {price > tax}")
print(f"  Price >= 29.99: {price >= Money(29.99)}")
