# * * * * *
# * * * *
# * * *
# * *
# *


n = 10

for i in range(n, 0, -1):

    for i in range(i):

        print("*", end = " ")

    print() 


# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

n = 6

for i in range(1,6):

    for j in range(1, i+1):

        print(j, end = " ")

    print()    

n = 5

for i in range(n, 0, -1):

    for j in range(i,0,-1):

        print(j, end = " ")

    print()  



# Simple nested loop

for i in range(1,4):

    for j in range(1,2):

        print(i,j)


# Square Star Pattern

for i in range(10):

    for j in range(10):

        print("*", end = " ")
    print()    


# Right-Angled Triangle

for i in range(1,6):

    for j in range(i):

        print("*", end = " ")

    print()    


# Inverted Right-Angled Triangle

for i in range(10,0,-1):

    for j in range(i):

        print("*", end = " ")

    print()    


# Right-Aligned Triangle

n = 5

for i in range(n):

    for j in range(i, n):

        print("*", end = " ")

    print()  


# paramid

for i in range(1,6):

    for j in range(5 -i):

        print("", end = " ")


    for k in range(i):

        print("*", end = " ")


    print()

# list
nums = [12,38,98,8]
nums.append(100)
nums.insert(0,1)
print(nums)

name = [ "deepa", "anshika", "varuni"]

print(name)

mil = [nums, name]
print(mil)

#append method
nums = [12,88,56,78,99]

nums.append(100)

print(nums)

#insert method

nums.insert(1,25)
print(nums)

#Remove an element by value

nums.remove(34)
print(nums)

#Remove the last element pop

nums.pop()
print(nums)

#Sort the list

nums.sort()
print(nums)

#Reverse the list

nums.reverse()
print(nums)

 #Find the length
print(len(nums))

#Find the sum of all numbers:

nums = [10,20,30,40,50]

total = 0

for num in nums:

    total = total + num

print("sum:", total)    


numbers = [10,20,30,40,50]

largest= numbers[0]

for nums in numbers:

    if nums > largest:

        largest = nums

print(largest)  

#write a program to ask the user to enter name of their 3 favroite movies & store them in a list.

movies = []
mov1 = input("enter 1st movie: ")
movies.append(mov1)
mov2 = input("enter 2st movie: ")
movies.append(mov2)
mov3 = input("enter 3st movie: ")
movies.append(mov3)
print(movies)      

#Create an empty list and add 5 student names into it.

student = []

stud1 = input("enter first student name:")
stud2 = input("enter second student name:")
stud3 = input("enter third student name:")
stud4 = input("enter fourth student name:")
stud5 = input("enter fifth student name:")

student.append(stud1)
student.append(stud2)
student.append(stud3)
student.append(stud4)
student.append(stud5)

print(student)

# Write a program to find the largest and smallest number from a list.

num = [20, 40, 60, 80, 200]

largest = max(num)
smallest = min(num)

print("number in list:", num)

print("largest number:", largest)

print("smallest number:", smallest)
# create a tuples

fruits = ("apple", "banana", "mango")

print(fruits)
print(fruits[0])
print(fruits[1])
print(fruits[2])


# Tuple is immutable

fruits = ("apple", "banana", "mango")

fruits[1] = "graps"

print(fruits)

#tuple methods

number = [10,20,30,40,50,20,20]

print(number.count(20))

print(number.index(30))

print(len(number))

#Create a set

num = {40,46,99,45,200,300,99}

print(num)

#Add and remove elements

numbers = {10, 20, 30}

numbers.add(40)
print(numbers)

numbers.remove(20)
print(numbers)


numbers = {10, 20, 30}

# set operation using union nd intersection.

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))


# Remove duplicates from a list using set

numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = list(set(numbers))

print(unique_numbers)



# Dictionary in Python

student = {

    "name": "shivam",
    "age" : 23,
    "course" : "MCA",
    "subject" : "python fullstack developer"

}

print(student)

# # Access dictionary values

print(student["name"])
print(student["age"])

# we can also use (.get) method.

print(student.get("course"))

# Add and update values
# add new key
# Remove dictionary elements
 
student["city"] = "bengaluru"
student["age"] = 24

student.pop("age")

print(student)


# Dictionary methods

student = {
    "name": "Shivam",
    "age": 25,
    "city": "Bengaluru"
}

print(student.keys())
print(student.values())
print(student.items())

#Loop through a dictionary

student ={


    "name" : "shivam",
    "coure" : "mca",
    "sub" : "java"

}

for key,  value in student.items():
    print(key, ":" , value) 


# write a program to enter marks of 3 subjects from the user and store them in a dictonary. and start with empty dictonary & add one by one . use subjects name as key & marks as value.


marks = {}

x = int(input("Enter Physics marks: "))
marks.update({"phy": x})

x = int(input("Enter Chemistry marks: "))
marks.update({"chem": x})

x = int(input("Enter Math marks: "))
marks.update({"math": x})

print(marks)