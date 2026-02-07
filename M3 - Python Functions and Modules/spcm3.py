import turtle
import math
import random
import datetime
import calendar

# ==========================================
# MODULE: Let’s Begin with Loops
# ==========================================

# Lesson 9: Nested Conditional Statements
age = 20
has_license = True

if age >= 18:
    if has_license:
        print("You are eligible to drive.")
    else:
        print("You need a license to drive.")
else:
    print("You are too young to drive.")

# Lesson 10: Loops (For Loop)
numbers = [1, 2, 3, 4, 5]
sum_total = 0
for num in numbers:
    sum_total += num
print(f"Total Sum: {sum_total}")

# Lesson 11: While loop
count = 5
while count > 0:
    print(f"Countdown: {count}")
    count -= 1

# Lesson 12: Nested loop
for i in range(1, 4):
    for j in range(1, 3):
        print(f"Row {i}, Col {j}")

# Lesson 13: Patterns
rows = 5
for i in range(1, rows + 1):
    print("*" * i)

# Lesson 14: Introduction to Turtle
# t = turtle.Turtle()
# for _ in range(4):
#     t.forward(100)
#     t.left(90)
# turtle.done()

# ==========================================
# MODULE: Python Functions and Modules
# ==========================================

# Lesson 15: Function
def greet_user():
    print("Hello! Welcome to Python Functions.")

greet_user()

# Lesson 16: Arguments
def calculate_area(length, width):
    return length * width

area = calculate_area(10, 5)
print(f"Area: {area}")

# Lesson 17: Keywords
def display_info(name, role="Student"):
    print(f"Name: {name}, Role: {role}")

display_info(name="Alex")
display_info(name="Sam", role="Teacher")

# Lesson 18: Exception Handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
finally:
    print("Execution complete.")

# Lesson 19: Random and math module
print(f"Square root of 16: {math.sqrt(16)}")
print(f"Random number (1-10): {random.randint(1, 10)}")

# Lesson 20: Date, time, and calendar module
now = datetime.datetime.now()
print(f"Current Date and Time: {now}")

cal = calendar.month(2026, 2)
print("February 2026 Calendar:")
print(cal)