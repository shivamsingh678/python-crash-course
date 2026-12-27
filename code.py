


# print current date automatically.

# from date time import date

today = date.today()

# # print("current date:" ,today)
# # print("crrent year:",today.year)
# # print("current month:",today.month)
# # print("current day:", today.day)


# #if else condition

age = 24

if age >= 18:
    print("you are eligible for vote")

else:
    print("you are not eligible for vote")

# # Write a program to sum numbers from 1 to 10 using a loop

total = 0

for i in range(1,11):

    total = total + i

print(total)

# # Write a program that asks for a positive number until the user enters one

# # What is the difference between if, elif, and else

marks = 78

if marks >= 90:

    print("grade A")

elif marks >= 60:

    print("grade B")

else:
    print("grade C")  
# # 
# # Write a program to check whether a number is positive, negative, or zero
# # 
# # num = int(input("enter a number"))

# # if num > 0:

# #     print("positive number")

elif num < 0:

    print("negative number:")

else:
    print("zero")    

# # Write a program to check whether a number is even or odd.

num = int(input("enter a number:"))

if num % 2 == 0:

    print("even")

else:
    print("odd")    


# # Write a program to calculate the sum of numbers from 1 to 10.

total = 0

for i in range(1,111):

    total = total + i

print("sum:",total)    

# # Write a program to print a multiplication table

number = int(input("enter a number"))

for i in range(1,11):

    print(number,"x",i, "=", number * i)    

# # break statement using forloop.

for i in range(1,55):

    if i == 45:
        break

    print(i)

# # Write a program to search for a number in a list using break

numbers = [10, 20, 30, 40, 50, 60, 70, 80 ,90, 100]

target = 70

for num in numbers:

    if num == target:

        print("found number")

        break

# # continue statement in for loop

for i in range(1, 88):

    if i == 57:
        continue

    print(i)
    

#Write a program to print only even numbers from 1 to 10 using continue.

for i in range(1, 55):

    if i % 2 != 0:

        continue

    print(i)

#pass statment in for loop.

for i in range(1, 33):

    if i == 22:

        pass

    print(i)    
        

#Write a program to find the factorial of a number.

num = int(input("enter a number:"))

factorial = 1

for i in range(1, num+1):

    factorial *= i

print("factorial:" ,factorial)


#Write a program to check whether a number is prime

text = input("Enter a string: ")

#Write a program to count vowels in a string

text = input("enter a string:")

count = 0

for char in text.lower():

    if char in "aeiou":

        count += 1 

print("vowel count:", count)        

#Write a program to print the Fibonacci series

n = int(input("enter number of terms: "))

a ,b = 0, 1

for i in range(n):
     print(a)

    a, b = b, a + b