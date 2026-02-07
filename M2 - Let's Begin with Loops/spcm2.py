# ==========================================
# MODULE: Let's Begin with Loops
# ==========================================

import turtle  # Required for Lesson 14

# ------------------------------------------
# Lesson 9: Nested Conditional Statements
# ------------------------------------------
# Example: Checking loan eligibility based on income and credit score
income = 50000
credit_score = 720

if income > 40000:
    if credit_score > 700:
        print("Loan Approved: Interest rate 5%")
    elif credit_score > 600:
        print("Loan Approved: Interest rate 7%")
    else:
        print("Loan Rejected: Credit score too low")
else:
    print("Loan Rejected: Income insufficient")

# ------------------------------------------
# Lesson 10: Loops (For Loop)
# ------------------------------------------
# Example 1: Calculating the average of a list of numbers
scores = [85, 90, 78, 92, 88]
total_score = 0

for score in scores:
    total_score += score

average = total_score / len(scores)
print(f"Average Score: {average}")

# Example 2: Printing multiples of 5
for i in range(5, 26, 5):
    print(f"Multiple: {i}")

# ------------------------------------------
# Lesson 11: While loop
# ------------------------------------------
# Example: A simple countdown timer
countdown = 5

while countdown > 0:
    print(f"T-minus {countdown}")
    countdown -= 1  # Decrement variable

print("Blast off!")

# Example: Finding the first power of 2 greater than 1000
num = 1
while num <= 1000:
    num *= 2
print(f"First power of 2 greater than 1000 is: {num}")

# ------------------------------------------
# Lesson 12: Nested loop
# ------------------------------------------
# Example: Generating coordinates
print("Coordinates (x, y):")
for x in range(1, 4):  # Outer loop
    for y in range(1, 3):  # Inner loop
        print(f"({x}, {y})")

# Example: Iterating through two lists
colors = ["Red", "Blue"]
items = ["Car", "Bike"]

for color in colors:
    for item in items:
        print(color, item)

# ------------------------------------------
# Lesson 13: Patterns
# ------------------------------------------
# Example: Right-angled triangle pattern
rows = 5
print("Star Pattern:")

for i in range(1, rows + 1):
    # Print '*' repeated i times
    print("*" * i)

# Example: Inverted Triangle
print("Inverted Pattern:")
for i in range(rows, 0, -1):
    print("*" * i)

# ------------------------------------------
# Lesson 14: Introduction to Turtle
# ------------------------------------------
# Note: This will open a separate graphics window when run locally.
# Example: Drawing a Square

screen = turtle.Screen()
screen.title("My First Turtle Program")
t = turtle.Turtle()
t.shape("turtle")
t.color("blue")

# Drawing loop
for _ in range(4):
    t.forward(100)  # Move forward 100 units
    t.right(90)     # Turn right 90 degrees

# Keep window open (uncomment to hold screen)
# turtle.done()