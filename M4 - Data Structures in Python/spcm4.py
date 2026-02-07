import turtle
import math
import random
import datetime
import calendar
import array
from functools import reduce

# ==========================================
# MODULE: Let’s Begin with Loops
# ==========================================

# Lesson 9: Nested Conditional Statements
total_purchase = 150
is_member = True

if total_purchase > 100:
    if is_member:
        discount = 0.20
    else:
        discount = 0.10
    final_price = total_purchase * (1 - discount)
    print(f"Final Price after nested discount: ${final_price}")

# Lesson 10: Loops (For Loop)
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# Lesson 11: While loop
count = 3
while count > 0:
    print(f"Launching in... {count}")
    count -= 1

# Lesson 12: Nested loop
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i}x{j}={i*j}", end="\t")
    print()

# Lesson 13: Patterns
rows = 5
for i in range(1, rows + 1):
    print("*" * i)

# Lesson 14: Introduction to Turtle
# Note: Uncomment to run in a local environment with a GUI
# t = turtle.Turtle()
# for _ in range(4):
#     t.forward(100)
#     t.right(90)
# turtle.done()

# ==========================================
# MODULE: Python Functions and Modules
# ==========================================

# Lesson 15: Function
def welcome_message():
    print("Welcome to the Python Mastery Course!")

welcome_message()

# Lesson 16: Arguments
def add_numbers(a, b):
    return a + b

print(f"Sum: {add_numbers(15, 25)}")

# Lesson 17: Keywords
def profile(name, status="Active"):
    print(f"User: {name} | Status: {status}")

profile(name="Jordan")
profile(name="Taylor", status="Away")

# Lesson 18: Exception Handling
try:
    value = int("abc")
except ValueError:
    print("Error: Could not convert string to integer.")
finally:
    print("Cleanup complete.")

# Lesson 19: Random and math module
print(f"Pi Value: {math.pi}")
print(f"Random Choice: {random.choice(['Red', 'Green', 'Blue'])}")

# Lesson 20: Date, time, and calendar module
today = datetime.date.today()
print(f"Today's Date: {today}")
print(calendar.month(2026, 2))

# ==========================================
# MODULE: Data Structures in Python
# ==========================================

# Lesson 21: Getting Started with Lists
my_list = [10, 20, 30]
my_list.append(40)
my_list.insert(1, 15)
print(f"Updated List: {my_list}")

# Lesson 22: Tuples
coordinates = (4, 5, 12)
x, y, z = coordinates
print(f"Unpacked Tuple: x={x}, y={y}, z={z}")

# Lesson 23: All About Dictionary
user_data = {"id": 1, "name": "Sam", "email": "sam@example.com"}
user_data["status"] = "Online"
print(f"User Email: {user_data.get('email')}")

# Lesson 24: Sets and Arrays
# Set (unique elements)
numbers_set = {1, 2, 2, 3, 4, 4} 
print(f"Set: {numbers_set}")

# Array (type-restricted)
my_array = array.array('i', [1, 2, 3, 4])
print(f"Array element: {my_array[0]}")

# Lesson 25: Advanced Python Functions
nums = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, nums))
filtered = list(filter(lambda x: x > 10, squared))
total = reduce(lambda x, y: x + y, nums)
print(f"Squared: {squared}, Filtered (>10): {filtered}, Total: {total}")

# Lesson 26: Python Challenges
# Challenge: Check for Palindrome
def is_palindrome(s):
    clean_s = s.lower().replace(" ", "")
    return clean_s == clean_s[::-1]

word = "Racecar"
print(f"Is '{word}' a palindrome? {is_palindrome(word)}")