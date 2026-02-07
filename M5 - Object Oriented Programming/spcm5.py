import turtle
import math
import random
import datetime
import calendar
import array
from abc import ABC, abstractmethod

# ==========================================
# MODULE: Let’s Begin with Loops
# ==========================================

# Lesson 9: Nested Conditional Statements
age = 20
has_ticket = True
if age >= 18:
    if has_ticket:
        print("Entry granted.")
    else:
        print("Ticket required.")
else:
    print("Underage for this event.")

# Lesson 10: Loops
for i in range(1, 6):
    print(f"Iteration number: {i}")

# Lesson 11: While loop
count = 3
while count > 0:
    print(f"Countdown: {count}")
    count -= 1

# Lesson 12: Nested loop
for i in range(1, 3):
    for j in range(1, 3):
        print(f"Outer: {i}, Inner: {j}")

# Lesson 13: Patterns
for i in range(1, 6):
    print("*" * i)

# Lesson 14: Introduction to Turtle
# t = turtle.Turtle()
# for _ in range(4):
#     t.forward(100)
#     t.right(90)
# turtle.done()

# ==========================================
# MODULE: Python Functions and Modules
# ==========================================

# Lesson 15: Function
def greet():
    print("Hello from the function!")

greet()

# Lesson 16: Arguments
def multiply(a, b):
    return a * b

print(multiply(5, 10))

# Lesson 17: Keywords
def describe_pet(name, species="Dog"):
    print(f"{name} is a {species}")

describe_pet(name="Buddy")
describe_pet(name="Milo", species="Cat")

# Lesson 18: Exception Handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero.")

# Lesson 19: Random and math module
print(math.sqrt(64))
print(random.randint(1, 100))

# Lesson 20: Date, time, and calendar module
now = datetime.datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))
print(calendar.month(2026, 2))

# ==========================================
# MODULE: Data Structures in Python
# ==========================================

# Lesson 21: Getting Started with Lists
fruits = ["apple", "banana", "cherry"]
fruits.append("orange")
print(fruits[1:3])

# Lesson 22: Tuples
point = (10, 20)
x, y = point
print(f"X: {x}, Y: {y}")

# Lesson 23: All About Dictionary
student = {"name": "Alice", "grade": "A"}
print(student.get("name"))

# Lesson 24: Sets and Arrays
unique_nums = {1, 2, 3, 3, 4}
data_array = array.array('i', [1, 2, 3])
print(unique_nums)

# Lesson 25: Advanced Python Functions
nums = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, nums))
print(squared)

# Lesson 26: Python Challenges
# Sum of even numbers in a list
data = [1, 2, 3, 4, 5, 6]
evens_sum = sum([x for x in data if x % 2 == 0])
print(f"Sum of evens: {evens_sum}")

# ==========================================
# MODULE: Object Oriented Programming
# ==========================================

# Lesson 27: Object-Oriented Programming
class Robot:
    pass

r1 = Robot()

# Lesson 28: More on Object-Oriented Programming
class Car:
    def __init__(self, brand):
        self.brand = brand
    
    def drive(self):
        print(f"{self.brand} is moving.")

my_car = Car("Toyota")
my_car.drive()

# Lesson 29: Inheritance
class ElectricCar(Car):
    def charge(self):
        print("Charging battery...")

tesla = ElectricCar("Tesla")
tesla.drive()

# Lesson 30: Encapsulation and Special Functions
class Account:
    def __init__(self, balance):
        self.__balance = balance  # Private
    
    def __str__(self):
        return f"Account Balance: {self.__balance}"

acc = Account(1000)
print(acc)

# Lesson 31: Abstraction and Polymorphism
class Shape(ABC):
    @abstractmethod
    def area(self): pass

class Square(Shape):
    def __init__(self, side): self.side = side
    def area(self): return self.side ** 2

s = Square(4)
print(f"Square area: {s.area()}")

# Lesson 32: Challenges on Object-Oriented Programming
# Simple Library System
class Book:
    def __init__(self, title):
        self.title = title

class Library:
    def __init__(self):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    def show_books(self):
        return [b.title for b in self.books]

lib = Library()
lib.add_book(Book("Python Basics"))
print(lib.show_books())