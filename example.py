# student = {
#     "name": "Shivam",
#     "age": 25
# }

# print("name" in student)
# print("25" in student)

#Program 1: Check even or odd
# num = int(input("eenter an number:"))

# if num % 2 == 0:
#     print("the number is even")

# else:
#     print("the number is odd")    

#Program 2: Find the largest of three numbers

# a = 10
# b = 99
# c = 19

# if a > b and a > c:
#     print("a is largest number")

# elif b > a and b > c:
#     print("b is largest number")

# else:
#     print("c is largest number")        


# Program 3: Check whether a number is within a range

# num = 80

# if num >= 10 and num <= 70:
#     print("number _is_in_range")

# else:
#     print("the_number_is_out_of_range")    

# Real-world login validation

# username = "shivam@123"

# password = "python12345"

# if username == "shivam@123" and password == "python12345":
#     print("login successful")

# elif username != "shivam":
#     print("invalid u_name")

# else:
#     print("invalid_pass")        

# reverse a string.

#name = "shivam"

#print(name[::-1])

# palindrome.

# name = "naman"

# if name == name[::-1]:
#     print("palindrome")

# else:
#     print("not palindrome")    

# for i in range(10,15,1):
#     print

# i = 1
# #num = 0

# while i <= 10:
#     print(i)

#     i = i + 1

#     #print(i)
    

# for i in range(1, 6, 1):
#     print(i)

# name = "python"

# for char in name:
#     print(char)


# name = "shivam singh"

# for char in name:
#     print(char)

# fruits = ["apple", "banana", "mango", "stobary"]

# for fruit in fruits:
#     print(fruit)


# total = 0

# for i in range(1,6):

#     total = total + i
#     print(i)

# A. range(stop)

# for i in range(5):
#     print(i)

# # B. range(start, stop)

# for i in range(1,11):
#     print(i)   


# # C. range(start, stop, step)

# for i in range(1,21,2):
#     print(i)


# Print numbers in reverse order

# for i in range(10,0,-1):
#     print(i)

# Print numbers from 1 to 10

# i = 1

# while i <= 10:
#     print(i)

#     i = i + 1

# i = 1

# total = 0

# while i <= 10:

#     total += i

#     #i = i+ 1
#     i += 1

# print(total)    

# i = 1

# total = 0

# while i <= 10:


#     if i % 2 == 0:

#         total += i

#     i += 1

# print(total)     
# 
# Print the sum of all odd numbers from 1 to 20 using a while loop.

# i = 1

# total = 0

# while i <= 20:

#     if i % 2 != 0:

#         total += i

#     i += 1

# print(total)        

# print even numbers.

# i = 2

# while i <= 100:
#     print(i)

#     i += 2


i = 1

# str = [1,23]
# str[0]
# print(str)

# for number in[12]:
#     print(number)

# #range function . It generates a sequence of integers.
# # range (start)
# for i in range(10):
#     print(i)    

# range(start, stop)

# for i in range(1,21):
#     print(i)   

# range(start, stop, step)     

# for i in range(1,51,2):
#     print(i)

# negative steps in range function    

# for i in range(101,0,-2):
#     print(i)

# for loop using list.

# fruits = ["apple", "banana","pineapple"]

# for fruit in fruits:
    
#     print(fruit)


# string in for loop

# name = "python"

# for char in name:
#     print(char)

# tuple in forloop.    

# numbers = (12,14,16,19,50)

# for num in numbers:
#     print(num)


# set in forloop.    

# num = {13,46,78,24,67}

# for number in num:
#     print(number)  # Note: Sets do not guarantee a particular iteration order.

#dictonary in for loop

# student = {

#     "name" : "shivam",
#     "age" : 22,
#     "subject": "maths"
# }

# for key in student:
#     print(key)

# # To get both keys and values    

# for key ,value in student.items():
#     print(key,value)    


# faculty={

#     "python" : "mr ravi",
#     "java" : "mr bittu",
#     "networking" : "mr prashant",
#     "opreating system" : "mr dipankar"


# }

# for key, values in faculty.items():
#     print(key,values)


# enumerate()
# Sometimes you need both the index and the value while iterating through a list.    

# fruits = ["apple","banana", "mango"]

# for i in range(len(fruits)):
#     print(i, fruits[i])

# Sum of numbers from 1 to 10

# total = 0

# for i in range(1,11):

#     total = total+i

# print("total:",total)

# total = 0

# for i in range(1, 11):
#     total = total + i

# print("Total:", total)    

# Even and odd numbers

# for i in range(1,11):

#     if i % 2 == 0:
#         print(i,"even")

#     else:
#         print(i,"odd")    

# num = int(input("enter a number:"))

# if num % 2 == 0:
#     print( "even")

# else:
#     print("odd")    

# Multiplication table

# num = 10

# for i in range(1,11):

#     print(num,"x"  , i, "=", num * i)


# num = 77

# for i in range(1,11):
#     print(num, "x" ,i, "=", num * i)


# table = 177

# for i in range(1,11):
#     print(table, "x",i, "=", table * i)

table = 187

for i in range(1,11):
    print(table,"x", i, "=",table * i)