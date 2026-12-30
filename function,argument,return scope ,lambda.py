# def welcome():

#     print("welcome python")

# welcome()    
# welcome() 
# welcome() 
# welcome() 
# welcome() 

# Function with a parameter

# def welcome(name):

#     print("Welcome home", name)

# welcome("shivam")    
# welcome("raj") 
# welcome("shina") 
# welcome("rudra") 

# Function with multiple parameters.

# def student(name, age):

#     print("student name:", name)

#     print("student age:", age)

# student("shivam", 21)    

# Calculator by using function

# def add():

#     a = 20
#     b = 55

#     result = a + b

#     print("addition:", result)

# add()

# def add(a,b):

#     result = a + b
#     print("addition:", result)

# add(10 ,30)
# add(40, 30)
# add(90,20) 


# Arguments.
# Positional arguments.

# def student(name , age):

#     print(name)
#     print(age)

# student("shivam", 21)    

# Keyword arguments

# def student(name,age):

#     print("Name",name)
#     print("Age", age)

# student(age = 23,name = "shivam")

# Default arguments

# def greet(name = "ravi"):

#     print("hello",name)

# greet()
# greet("shivam")        

# Write a function to check whether a number is even or odd.

# def check(num):

#     if num % 2 == 0:
#         return "even"

#     else:

#         return "odd"

# print(check(11))

# Write a function to find the largest of three numbers

# def largest(a , b , c ):

#     if a >= b and a >= c:
#         return a

#     elif b >= a and b >= c:
#         return b

#     else:

#         return c

# print(largest(20,40,60))  

# Write a function to reverse a string.

# def reverse_string(text):

#     return text[::-1]

# print(reverse_string("python"))

# Write a function to check palindrome.

# def palindrome(text):

#     return text == text[::-1]

# print(palindrome("shivam"))


# args nd kwargs.
# access indivisual value in args.

# def student(*args):

#     print("Name:" , args[0])

#     print("Age:" , args[1])

#     print("City:" , args[2])


# student("shivam" , 21 , "banglore")

# Use for loop with *args

# def student(*args):

#     for value in args:
#         print(value)


# student("sivam",21, "maths", "banglore")

# Write a function that accepts any number of numbers and calculates their sum. using *args.

# def add(*args):

#     total = 0

#     for num in args:

#         total = total + num

#     return total

# result = add(10,20,30,40,50,60,70,80,90,100)

# print("total:", result)

# Find the largest number

# def largest(*args):

#     return max(args)

# print(largest(10,20,30,40,50,60))

# **kwargs in Python

# def student(**kwargs):

#     print(kwargs)

# student(name = "shivam", age = 21, city = " banglore")    
# student(name = "rana", age = 22, city = " kolkata") 

# Access individual values from **kwargs.

# def faculty_details(**kwargs):

#     print("Name", kwargs["name"])
#     print("Address", kwargs["address"])
#     print("sallery", kwargs["sallery"])
#     print("id", kwargs["id"])


# faculty_details(name = "ravi_ranjan",address = "btm layout",sallery = 200000,id = 123345)    

# Use for loop with **kwargs

# def student(**kwargs):

#     for key , values in kwargs.items():

#         print(key, ":",values)


# student(
#     name = "shivam",
#     city = "banglore",
#     course = " mca",
#     sub = ".NET"
# )        

# Unpacking a list using *

# def add(a, b, c ,d):

#     print(a + b + c + d)

# numbers = [10,20,30,40]

# add(*numbers)

# Unpacking a dictionary using **

# def student(name, age, city):

#     print(name, age, city)



# details = {

#     "name" : "shivam",

#     "age" : 21,
#     "city" : "banglore"

# }

# student(**details)

# Return Statement

# def add(a ,b):

#     result = a + b

#     return result

# answer = add(10,20)

# print(answer)

# Return with multiple values

# def calculate(a,b):

#     addition = a + b

#     subtraction = a - b

#     multiplication = a * b


#     return addition , subtraction , multiplication

# result = calculate(20,10)

# print(result)

# Even or Odd with return statment.

def check_number(num):

    if num % 2 == 0:
        return "even"

    else:

        return "odd"

result = check_number(101)

print(result)