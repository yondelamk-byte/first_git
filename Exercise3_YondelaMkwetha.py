#Question 1: Basic Function Definition and Calling

def greet(): #define a function called 'greet' that prints 'Hello world!'
    print("Hello world!")

greet() #Call the 'greet' function

#Question 2: Function With Parameters

def personalized_greeting(name):  #Define a function called 'personalized_greeting' that takes a name as a parameter and prints a personalized greeting
    print(f"Hello, {name}!")

personalized_greeting("Yondela")  #Call the function with your name

#Question 3: Function with Return Value

def square(number): #Define a function called 'square' that takes a number as a parameter and returns its square
    return number ** 2

result = square(5)

print("The square of 5 is:", result)

#Question 4: Function with multiple parameters and return value

def rectangle_area(length, width):  #define a function called 'rectangle_area' that takes 'length' adn 'width' as parameters and returns the area of a rectangle
    return length * width 

area = rectangle_area(4, 5) #Call the function 'rectangle_area' with length 4 and width 5,and print the result

print("The area of a rectangle is: ", area)


#Question 5: Using a function as an Argument

def apply_operation(func,number): #Define a function called 'apply_operation' that takes a function and a number as parameters,and returns the result of applying the function to the number
    return func(number)

def double(number):  #Define a function called 'double' that takes a number as a parameter and returns its double
    return number + number

#Use the 'apply_operation' function with the 'double' function and the number 7,and print the result

result = apply_operation(double, 7)

print("The double of 7 is:", result)

#Use the 'apply_function' with the 'square' function' (defined in Q3) and the number 3,and print the result

result = apply_operation(square, 3)

print("The square of 3 is:", result)


