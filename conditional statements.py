#conditional statements
"""
if statement-specifies a block of code to be executed if a given condition is true
if condition:
    block of code to be executed if condition is true
"""

m=10
if m<20:
    print(f" {m} is less than 20")
#if...else
"""
if condition:
    block of code to be executed if condition is true
else:
    block of code to be executed if condition is false
"""

age =12
if age>=18:
    print("you are eligible for admission")
else:
    print("you are not eligible for admission")

#get user input and check if they are eligible to vote
user_age=int(input("enter your age"))
if user_age>=18:
    print("you can drive")
else:
    print("you cannot drive")

#a program that asks users to enter a number
#and checks if the number is even or odd-evennum%2==0
num=int(input("enter a number"))
if num%2==0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")