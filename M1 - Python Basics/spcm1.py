# ==========================================
# MODULE: Python Basics
# ==========================================

# ------------------------------------------
# Lesson 1: Setting Up Dev Tools & Intro to Python
# ------------------------------------------
print("Hello, World!")
print("Welcome to Python programming.")

# ------------------------------------------
# Lesson 2: Getting started with programming
# ------------------------------------------
# Defining variables and printing formatted strings
user_name = "Alice"
user_age = 25
print(f"Name: {user_name}, Age: {user_age}")

# Taking user input (uncomment to run)
# city = input("Enter your city: ")
# print("You live in " + city)

# ------------------------------------------
# Lesson 3: Data types in python
# ------------------------------------------
# Integer
num_items = 10
# Float
price = 19.99
# String
greeting = "Hi there"
# Boolean
is_active = True
# List
colors = ["Red", "Green", "Blue"]

print(type(num_items))
print(type(price))
print(type(greeting))
print(type(is_active))
print(type(colors))

# ------------------------------------------
# Lesson 4: Python Operators - I (Arithmetic)
# ------------------------------------------
a = 15
b = 4

print(f"Addition (a+b): {a + b}")
print(f"Subtraction (a-b): {a - b}")
print(f"Multiplication (a*b): {a * b}")
print(f"Division (a/b): {a / b}")
print(f"Modulus (remainder of a/b): {a % b}")
print(f"Exponentiation (a to power b): {a ** b}")
print(f"Floor Division (integer result): {a // b}")

# ------------------------------------------
# Lesson 5: Conditional Statements
# ------------------------------------------
temperature = 28

if temperature > 30:
    print("It's a hot day")
elif temperature > 20:
    print("It's a pleasant day")
else:
    print("It's a cold day")

# Nested if statement
x = 10
if x > 0:
    print("Positive number")
    if x % 2 == 0:
        print("Even number")

# ------------------------------------------
# Lesson 6: Python Operator II (Comparison & Logical)
# ------------------------------------------
val1 = 10
val2 = 20

# Comparison Operators
print(val1 == val2)  # False
print(val1 != val2)  # True
print(val1 < val2)   # True

# Logical Operators
has_ticket = True
has_id = False

if has_ticket and has_id:
    print("Access Granted")
elif has_ticket or has_id:
    print("Partial Verification - Check Manually")
else:
    print("Access Denied")

# ------------------------------------------
# Lesson 7: Python Operators III (Assignment & Bitwise)
# ------------------------------------------
# Assignment Operators
score = 0
score += 10  # score is now 10
score *= 2   # score is now 20
print(f"Current Score: {score}")

# Bitwise Operators
m = 10  # 1010 in binary
n = 4   # 0100 in binary

print(m & n)  # Bitwise AND -> 0 (0000)
print(m | n)  # Bitwise OR -> 14 (1110)
print(m ^ n)  # Bitwise XOR -> 14 (1110)

# ------------------------------------------
# Lesson 8: Python challenge
# ------------------------------------------
# Challenge: Calculator
# Ask for two numbers and an operation (+, -, *, /)

num1 = 12
num2 = 6
operation = "*"  # Change this to +, -, or / to test

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Division by zero"
else:
    result = "Invalid Operation"

print(f"Result: {result}")