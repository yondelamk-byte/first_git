#Ask the user for their name and store it in a variable
name = input("Please enter your name: ")


#Ask the user for their age and store it in a variable
age = int(input("Please enter your age: "))

#Print a greeting using the name and age variables
print("Hello", name,"! You are", age , "years old.")

#------------------------------------------------------------------------------------

#Ask the user for the length of a rectangle and store it as an integer
length = int(input("Please enter the length of the rectangle: "))

#Ask the user   for the width of a rectangle and store it as an integer
width = int(input("Please enter the width of the rectangle: "))

#Calculate the area of the rectangle
area = length * width

#Print the result
print("The area of the rectangle is:", area)

#------------------------------------------------------------------------------------

#Ask the user for a temperature in Celsius and store it as a float
temperature = float(input("Please enter the  temperature in Celsius: "))

#Convert the temperature to Fahrenheit using the formula: (C * 9/5) + 32
celsius = temperature
fahrenheit = (celsius * 9/5) + 32

#Print the result rounded to two decimal places
print("The temperature in Fahrenheit is:", round(fahrenheit, 2))









