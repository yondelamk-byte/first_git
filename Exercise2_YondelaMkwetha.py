#Arithmetic and Assignment Operators

x = 13
y = 4

x += 3  # Add 3 to x using the += operator  
y *= 2  # Multiply y by 2 using the *= operator
result = x / y  # Divide x by y and store the result in a variable called 'result'

print("Result=", result)  # Print the value of 'result

#------------------------------------------------------------------------------------

#Comparison and Logical Operators

a = 15
b = 5
c = 20

if a > b:  # Create a condition that checks if a is greater than b
    condition1 = True
else:
    condition1 = False

if b % 2 == 0:  # Create a condition that checks if b is even (hint: use the modulus operator)
    condition2 = True
else:
    condition2 = False

if c <= a:  # Create a condition that checks if c is less than or equal to a
    condition3 = True
else:
    condition3 = False

# Combine the above conditions using logical operators to create a 'final_condition'
# The 'final_condition' should be True if all three conditions are met:
# a is greater than b
# b is even
# c is less than or equal to a

final_condition = condition1 and condition2 and condition3

print("Final Condition=", final_condition)  # Print the value of 'final_condition

#------------------------------------------------------------------------------------

#Ask the user to input a test score (0-100) and store it in a variable called 'score'

score = int(input("Enter your test score : "))

#Implement a grading system using if-elif-else statements:
#90-100: A
#80-89: B
#70-79: C
#60-69: D
#Below 60: F

if 90 <= score <= 100:
    grade = 'A'
elif 80 <= score < 90:
    grade = 'B'
elif 70 <= score < 80:
    grade = 'C'
elif 60 <= score < 70:
    grade = 'D'
else:
    grade = 'F'

print("Your grade is:", grade)  # Print the grade for the given score
#------------------------------------------------------------------------------------

#Combining Operators and Conditionals
#Ask the user to input two numbers and store them in variables 'num1' and 'num2'

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

#Ask the user to input an operation (+, -, *, /) and store it in a variable called 'operation'

operation = input("Enter operation (+, -, *, /): ")

#Use conditional statements to perform the chosen operation on num1 and num2

if operation == '+':
    result = num1 + num2

elif operation == '-':
    result = num1 - num2
    
elif operation == '*':
    result = num1 * num2

elif operation == '/': #Handle the case of division by zero
 if num2 != 0:
    result = num1 / num2
else:
    result = "Error: Division by zero"

print("Result of the operation:", result)  # Print the result of the operation

