import turtle
import math
import random
import datetime
import calendar
import array
from functools import reduce
from abc import ABC, abstractmethod
import pygame
import tkinter as tk
from tkinter import messagebox

# ==========================================
# MODULE: Python Basics
# ==========================================

# Lesson 1: Setting Up Dev Tools & Intro to Python
print("Python Environment Ready.")

# Lesson 2: Getting started with programming
name = "Gemini"
print(f"Hello, {name}!")

# Lesson 3: Data types in python
x_int = 10
y_float = 20.5
is_python_fun = True
print(type(x_int), type(y_float), type(is_python_fun))

# Lesson 4: Python Operators – I
a, b = 15, 4
print(f"Sum: {a + b}, Quotient: {a / b}, Remainder: {a % b}")

# Lesson 5: Conditional Statements
num = 10
if num > 0:
    print("Positive")
else:
    print("Negative")

# Lesson 6: Python Operator II
val = 25
if val > 10 and val < 30:
    print("Value is within range.")

# Lesson 7: Python Operators III
count = 0
count += 5  # Assignment
print(f"Bitwise AND: {10 & 7}")

# Lesson 8: Python challenge
# Simple BMI Calculator
weight = 70 
height = 1.75
bmi = weight / (height ** 2)
print(f"BMI: {bmi:.2f}")

# ==========================================
# MODULE: Let’s Begin with Loops
# ==========================================

# Lesson 9: Nested Conditional Statements
age = 20
if age >= 18:
    if age >= 65:
        print("Senior Citizen")
    else:
        print("Adult")

# Lesson 10: Loops
for i in range(1, 4):
    print(f"Looping: {i}")

# Lesson 11: While loop
timer = 3
while timer > 0:
    print(timer)
    timer -= 1

# Lesson 12: Nested loop
for i in range(2):
    for j in range(2):
        print(f"i:{i} j:{j}")

# Lesson 13: Patterns
for i in range(1, 5):
    print("*" * i)

# Lesson 14: Introduction to Turtle
# t = turtle.Turtle()
# for _ in range(4): t.forward(50); t.left(90)

# ==========================================
# MODULE: Python Functions and Modules
# ==========================================

# Lesson 15: Function
def greet():
    return "Hello!"

# Lesson 16: Arguments
def area(radius):
    return 3.14 * radius * radius

# Lesson 17: Keywords
def power(base, exp=2):
    return base ** exp

# Lesson 18: Exception Handling
try:
    res = 10 / 0
except ZeroDivisionError:
    res = 0

# Lesson 19: Random and math module
print(math.sqrt(16))
print(random.randint(1, 100))

# Lesson 20: Date, time, and calendar module
print(datetime.datetime.now())
print(calendar.month(2026, 2))

# ==========================================
# MODULE: Data Structures in Python
# ==========================================

# Lesson 21: Getting Started with Lists
l = [1, 2, 3]
l.append(4)

# Lesson 22: Tuples
tup = (10, 20)
x, y = tup

# Lesson 23: All About Dictionary
d = {"id": 1, "name": "Alice"}
print(d.get("name"))

# Lesson 24: Sets and Arrays
s = {1, 2, 2, 3}
arr = array.array('i', [1, 2, 3])

# Lesson 25: Advanced Python Functions
nums = [1, 2, 3, 4]
sq = list(map(lambda x: x**2, nums))

# Lesson 26: Python Challenges
# List comprehension to find even squares
even_sq = [x**2 for x in range(10) if x % 2 == 0]

# ==========================================
# MODULE: Object Oriented Programming
# ==========================================

# Lesson 27: Object-Oriented Programming
class User:
    pass

# Lesson 28: More on Object-Oriented Programming
class Dog:
    def __init__(self, name):
        self.name = name

# Lesson 29: Inheritance
class Lab(Dog):
    def bark(self): print("Woof!")

# Lesson 30: Encapsulation and Special Functions
class Bank:
    def __init__(self, bal):
        self.__bal = bal  # Private
    def __str__(self):
        return f"Balance: {self.__bal}"

# Lesson 31: Abstraction and Polymorphism
class Tool(ABC):
    @abstractmethod
    def use(self): pass

# Lesson 32: Challenges on OOP
# Library Management logic
class Book:
    def __init__(self, title): self.title = title

# ==========================================
# MODULE: Game Building with Pygame
# ==========================================

# Lesson 33: Let’s Begin with Pygame
# pygame.init()

# Lesson 34: Basic Game Building Concepts
# screen = pygame.display.set_mode((400, 300))

# Lesson 35: Let’s Add Sprites
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((30, 30))
        self.rect = self.image.get_rect()

# Lesson 36: Let’s Level Up The Game
# (Collision Detection Example)
# if sprite1.rect.colliderect(sprite2.rect): pass

# Lesson 37 & 38: Space Invader Project Parts 1 & 2
def update_game_score(score):
    return score + 10

# ==========================================
# MODULE: GUI using Python Tkinter
# ==========================================

# Lesson 39: Widgets for Starters
# root = tk.Tk()
# label = tk.Label(root, text="Hi")

# Lesson 40: Tkinter Geometry Managers
# label.pack() # or .grid(row=0, column=0)

# Lesson 41: Where’s the event
def on_click():
    print("Clicked!")
# btn = tk.Button(text="Click", command=on_click)

# Lesson 42: Let’s build a Text Editor
# text_area = tk.Text(root)

# Lesson 43: Denomination Calculator
def calc_notes(amount):
    return amount // 100

# Lesson 44: Restaurant Management System
# Simple dictionary-based billing logic
menu = {"Pizza": 10, "Burger": 5}
total = menu["Pizza"] + menu["Burger"]