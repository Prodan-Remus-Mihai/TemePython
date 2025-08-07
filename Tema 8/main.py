####################################
############## Task 1 ##############
####################################

from abc import ABC, abstractmethod
import math

# Abstract class
class Shape(ABC):

    @abstractmethod
    def area(self):
        """Return the area of the shape."""
        pass

class Rectangle(Shape):
    """Represents a rectangle. Calculates area as width × height."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    """Represents a circle. Calculates area as π × radius²."""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


# Demo
print(Rectangle.__doc__)
print(Circle.__doc__)

shapes = [
    Rectangle(3, 4),
    Circle(2),
    Rectangle(5, 6),
    Circle(1),
    Circle(3)
]

num_rectangles = 0
num_circles = 0

for shape in shapes:
    print(f"{shape.__class__.__name__} area: {shape.area():.2f}")
    if isinstance(shape, Rectangle):
        num_rectangles += 1
    elif isinstance(shape, Circle):
        num_circles += 1

print(f"\nTotal rectangles: {num_rectangles}")
print(f"Total circles: {num_circles}")

####################################
############## Task 2 ##############
####################################

class BankAccount:
    """Represents a bank account with controlled balance access and safe operations."""

    def __init__(self, initial_balance=0):
        self._balance = 0
        self.balance = initial_balance  # Use setter to enforce rules

    @property
    def balance(self):
        """Returns the current balance."""
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative.")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self._balance:
            raise ValueError("Insufficient funds.")
        self._balance -= amount


# Demo
acc = BankAccount(100)
print(f"Initial balance: {acc.balance}")
acc.deposit(50)
print(f"After deposit: {acc.balance}")
acc.withdraw(30)
print(f"After withdrawal: {acc.balance}")

try:
    acc.withdraw(999)
except ValueError as e:
    print(f"Error: {e}")

try:
    acc.balance = -10
except ValueError as e:
    print(f"Error: {e}")

####################################
############## Task 3 ##############
####################################

class EmailNotification:
    """Sends notifications via email."""
    def send(self, message):
        print(f"[Email] Sending email: {message}")

class SMSNotification:
    """Sends notifications via SMS."""
    def send(self, message):
        print(f"[SMS] Sending SMS: {message}")

def send_bulk(notifiers, message):
    """Sends a message to all notifiers using polymorphism (duck typing)."""
    for notifier in notifiers:
        notifier.send(message)


# Demo
email = EmailNotification()
sms = SMSNotification()
send_bulk([email, sms, email], "System maintenance at 22:00")
