#Use compound arithmetic operators to modify values of a, b, and c.
#Then calculate the square root of the sum of their squares.
#Tip: Use the math module.

import math #importing math module to use mathematical functions, if not imported it will give error

#Start with some base values
a = 5
b = 10
c = 7

a += 3  # Add 3 to a using +=
b *= 2  # Multiply b by 2 using *=
c %= 4  # Modulo c by 4 using %=

result = math.sqrt(a**2 + b**2 + c**2) #Calculate the square root of (a^2 + b^2 + c^2)

print("Final Result=", round(result, 2))  # Print the final result rounded to 2 decimal places

# -------------------------------------------

# Question 2: Complex Conditional Evaluation

#Ask the user to input three integers (x, y, z).
x = int(input("Enter an integer x:"))
y = int(input("Enter an integer y:"))
z = int(input("Enter an integer z:"))

#Then evaluate and print whether:

if x % 2 == 0:  #X is even
 is_even = True

else:
 is_even = False

if y > 0: #y is positive
 is_positive = True
else:
 is_positive = False

if 10 <= z <= 50: #Z is in range
 is_in_range = True

else:
 is_in_range = False

final_condition = is_even and is_positive and is_in_range  #Create final_condition

print("The final condition is: ", final_condition)

print("x is even: ", is_even)
print("y is positive: ", is_positive)
print("z is betweeen 10 and 50: ", is_in_range)

#Question 3: Grading with adjustments

base_score = int(input("Enter your base score:")) #Ask the user for their base score
base_score += 5 #bonus points
base_score -= 10 #late penalty

base_score = max(0, min(100, base_score)) #Clamp score between 0 and 100

if 90 <= base_score <= 100: #Use if,elif,else to determine the grade and print it
    grade = 'A'
elif 80 <= base_score < 90:
    grade = 'B'
elif 70 <= base_score < 80:
    grade = 'C'
elif 60 <= base_score < 70:
    grade = 'D'
else:
    grade = 'F'

print("The final score is:", base_score)
print("The final grade is:", grade)

#Question 4: Advanced Calculator

num1 = float(input("Enter the first number:")) #Ask the user to enter the first number
num2 = float(input("Enter the second number")) #Ask the user to enter the second number
operation = input("Enter an operator (+, -, %, *, **)")  #Ask the user to enter an operator


if operation == '+':
    result = num1 + num2

elif operation == '-':
    result = num1 - num2

elif operation == '%':
    if num2 != 0:
     result = num1 % num2
    else:
     result = "Error: Modulus by zero not allowed"
    
elif operation == '*':
    result = num1 * num2

elif operation == '/': #Handle the case of division by zero
 if num2 != 0:
    result = num1 / num2
 else:
  result = "Error:Division  by zero"

elif operation == '**':
    result = num1 ** num2
else:
  result = "Invalid operation"

#Handle the division/modulus by zero with try-except
try:
    if operation == '+':
      result = num1 + num2
    elif operation == '-':
      result = num1 - num2
    elif operation == '%':
      result = num1 % num2
    elif operation == '/':
      result = num1 / num2
    elif operation == '*':
      result = num1 * num2
    elif operation == '**':
      result = num1 ** num2
    else:
      result = "Error: Invalid operator"

except ZeroDivisionError:
   result = "Error: Division or modulus by zero is not allowed"

except Exception as e:
    result = "An unexpected error has occured:" + str(e)

print("The result is :", result)

print("The result of the operator is:", result)