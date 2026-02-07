import turtle
import math
import random
import datetime
import calendar
import array
from functools import reduce
from abc import ABC, abstractmethod
import pygame

# ==========================================
# MODULE: Let’s Begin with Loops
# ==========================================

# Lesson 9: Nested Conditional Statements
score = 85
if score >= 50:
    if score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    else:
        print("Grade: C")
else:
    print("Grade: F")

# Lesson 10: Loops
for i in range(1, 6):
    print(f"Counting: {i}")

# Lesson 11: While loop
i = 5
while i > 0:
    print(f"Countdown: {i}")
    i -= 1

# Lesson 12: Nested loop
for i in range(1, 4):
    for j in range(1, 4):
        print(f"({i}, {j})", end=" ")
    print()

# Lesson 13: Patterns
for i in range(1, 6):
    print("*" * i)

# Lesson 14: Introduction to Turtle
# screen = turtle.Screen()
# t = turtle.Turtle()
# for _ in range(4):
#     t.forward(100)
#     t.left(90)
# turtle.done()

# ==========================================
# MODULE: Python Functions and Modules
# ==========================================

# Lesson 15: Function
def say_hello():
    print("Hello, Python!")

say_hello()

# Lesson 16: Arguments
def power(base, exp):
    return base ** exp

print(power(2, 3))

# Lesson 17: Keywords
def info(name, age=20):
    print(f"Name: {name}, Age: {age}")

info(name="Sam", age=25)

# Lesson 18: Exception Handling
try:
    num = int("abc")
except ValueError as e:
    print(f"Caught error: {e}")

# Lesson 19: Random and math module
print(math.factorial(5))
print(random.randint(1, 50))

# Lesson 20: Date, time, and calendar module
print(datetime.datetime.now())
print(calendar.month(2026, 2))

# ==========================================
# MODULE: Data Structures in Python
# ==========================================

# Lesson 21: Getting Started with Lists
nums = [1, 2, 3]
nums.append(4)
nums[0] = 10
print(nums)

# Lesson 22: Tuples
colors = ("red", "green", "blue")
print(colors[1])

# Lesson 23: All About Dictionary
car = {"brand": "Ford", "year": 2020}
print(car["brand"])

# Lesson 24: Sets and Arrays
my_set = {1, 2, 3, 3}
my_arr = array.array('i', [1, 2, 3])
print(my_set)

# Lesson 25: Advanced Python Functions
items = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, items))
print(squared)

# Lesson 26: Python Challenges
# Reverse a string
text = "Python"
print(text[::-1])

# ==========================================
# MODULE: Object Oriented Programming
# ==========================================

# Lesson 27: Object-Oriented Programming
class Dog:
    pass

# Lesson 28: More on Object-Oriented Programming
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        print(f"{self.name} makes a sound.")

# Lesson 29: Inheritance
class Cat(Animal):
    def speak(self):
        print(f"{self.name} says Meow.")

# Lesson 30: Encapsulation and Special Functions
class Bank:
    def __init__(self, balance):
        self.__balance = balance
    def __str__(self):
        return f"Balance is {self.__balance}"

# Lesson 31: Abstraction and Polymorphism
class Shape(ABC):
    @abstractmethod
    def area(self): pass

class Circle(Shape):
    def area(self): return 3.14 * 5 * 5

# Lesson 32: Challenges on Object-Oriented Programming
# Simple inheritance structure
cat = Cat("Whiskers")
cat.speak()

# ==========================================
# MODULE: Game Building with Pygame
# ==========================================

# Lesson 33: Let’s Begin with Pygame
# pygame.init()
# screen = pygame.display.set_mode((400, 300))

# Lesson 34: Basic Game Building Concepts
# running = True
# while running:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False

# Lesson 35: Let’s Add Sprites
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.rect = self.image.get_rect()

# Lesson 36: Let’s Level Up The Game
# (Includes adding movement logic)
# keys = pygame.key.get_pressed()
# if keys[pygame.K_LEFT]: player.rect.x -= 5

# Lesson 37: Space Invader Project – Part 1
# (Setup screen, player, and enemy positions)
player_pos = [200, 250]
enemy_pos = [random.randint(0, 400), 50]

# Lesson 38: Space Invader Project – Part 2
# (Collision detection and scoring)
# if player_rect.colliderect(enemy_rect):
#     score += 1