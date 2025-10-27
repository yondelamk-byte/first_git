#Question 1: Using a for loop with a list

fruits = ["apple", "banana", "cherry", "strawberry", "guava"] #list of fruits

for fruit in fruits: #for loop to print each fruit in the list
    print(fruit)

#-------------------------------------------------------------------------

# Question 2: Using a while loop for countdown

countdown = 5 #starting point for countdown
while countdown > 0: #while loop to create a countdown from 5 to 1
    print(countdown)
    countdown -= 1
print("Countdown finished!")

#-------------------------------------------------------------------------

# Question 3: Using a for loop with range()

for i in range(1, 11): #for loop to print the first 10 square numbers
    print(i**2)

#-------------------------------------------------------------------------

# Question 4: Using the random module

import random #import the random module

colors = ["red", "blue", "green", "yellow", "purple", "orange"] #list of colors

for _ in range(3): #for loop to select and print 3 random colors from the list
    print(random.choice(colors))

#-------------------------------------------------------------------------

# Question 5: Creating and using a custom moduleCreate a new file named 'math_operations.py' with the following content:

"""
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"
"""

import math_operations #import the custom module
while True: #while loop to create a simple calculator
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter choice (1/2/3/4/5): ")

    if choice == '5':
        print("Exiting the calculator.")
        break

    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print(f"{num1} + {num2} = {math_operations.add(num1, num2)}")

        elif choice == '2':
            print(f"{num1} - {num2} = {math_operations.subtract(num1, num2)}")

        elif choice == '3':
            print(f"{num1} * {num2} = {math_operations.multiply(num1, num2)}")

        elif choice == '4':
            print(f"{num1} / {num2} = {math_operations.divide(num1, num2)}")
    else:
        print("Invalid input")
        