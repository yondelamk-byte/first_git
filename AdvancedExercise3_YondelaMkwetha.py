#Question 1: Funtion with prameters and conditional logic

#Define a function called 'greet_user' that takes 'name' and 'role' as parameters
#If role is 'admin', greet them with 'Welcome Admin {name}!'
#Otherwise,greet them with 'Hello {name}!,enjoy your session.'

def greet_user(name, role):
    if role.lower() == "admin":
        print(f"Welcome Admin, {name}!")
    else:
        print(f"Hello {name},enjoy your session.")

greet_user("Yondela", "admin")
greet_user("Yondela", "user")

#-----------------------------------------------------------------

#Question 2: Function with default and keyword arguments

#Define a function called 'register_student' with parameters:
#name,course and country=South Africa
#It should print a formatted a formatted registration message  using all the data

def register_student(name, course, country = "South Africa"):
    print(f"Student {name} has registered for {course} course from {country}")


#Call this function twice: once using positional arguments and once using keyword arguments in a different order

register_student("Yondela", "HTML")
register_student(course = "Data Engineering", name = "Yondela", country = "Lesotho")

#------------------------------------------------------------------------------

#Question 3: Returning multiple values

#Define a function 'calculate_scores' that 3 accept  scores (int), and returns  the total and average.
def calculate_scores(score1, score2, score3):
    total = score1 + score2 + score3
    average = total / 3
    return total, average

#Unpack the returned values and print them separately

total, average = calculate_scores(85, 90, 95)
print(f"Total: {total}, Average: {average}")

#------------------------------------------------------------------------------

#Question 4: Nested functions

#Define a function 'student_progress' that:
#Accepts student name and 3 test scores
#Inside it, define another function 'average_score' that calculates the average
#Return a message: "<name>'s average score is: <average>"

def student_progress(name, score1, score2, score3):
    def average_score():
        return (score1 + score2 + score3) / 3
    average = average_score()
    return f"{name}'s average score is: {average}"

message = student_progress("Yondela", 85, 90, 95)
print(message)

#------------------------------------------------------------------------------

#Question 5: Function as arguments with lambdas

#Define a function 'apply_to_list' that takes a list and a function, and applies the function to each item in the list using a loop.

def apply_to_list(lst, func):
    result = []
    for item in lst:
        result.append(func(item))
    return result

#Use 'apply_to_list' to double all items in [1,2,3,4] using a lambda function

doubled = apply_to_list([1, 2, 3, 4], lambda x: x * 2)

print("Doubled:", doubled)

#Then use it again to square all items in the same list using another lambda

squared = apply_to_list([1, 2, 3, 4], lambda x: x ** 2)

print("Squared:", squared)

#------------------------------------------------------------------------------

#Question 6: Optional Challenge - Flexible Arguments

#Create a function 'describe_user' that accepts name, and any number of hobbies using *args
#It should print the name and list of hobbies in a friendly format

def describe_user(name, *hobbies):
    print(f"{name}'s hobbies are:")
    for hobby in hobbies:
        print(f"- {hobby}")

#Call the function with 3 or more hobbies

describe_user("Yondela", "Reading", "Coding", "Hiking")

#TIP: Use a loop to iterate over *args

#-------------------------------------------------------------------------------
