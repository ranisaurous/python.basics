#elif-to test for multiple conditions
"""
if...elif...else
if condition 1:
    block of code to be eexecuted if condition 1 is true
elif condition 2:
    block of code to be executed if condition 2 is true
else:
    block of code to be executed if neither of the conditions are true
"""

#a program that asks users marks then prints the grade
#80-100 A
#70-80 B
#60-70 C
#50-60 D
#else: Fail
marks=int(input("Enter marks:"))
if(marks>=80 and marks<=100):
    print("grade=A")
elif(marks>=70 and marks<=80):
    print("grade=B")
elif(marks>=60 and marks<=70):
    print("grade=C")
elif(marks>=50 and marks<=60):
    print("grade=D")
else:
    print("grade=Fail")

#a program that asks users for their age
#18-25 young adult
#25-40 adult
#40-60 mature adult
#>60 elderly
#<18 baby
age=int(input("Enter your age:"))
if age>=18 and age<=25:
    print("young adult")
elif age>25 and age<=40:
    print("adult")
elif age>40 and age<=60:
    print("mature adult")
elif age>60:
    print("elderly")
else:
    print("baby")

#a program that asks users for two numbers
#and checks the greater of the two numbers
#a program that asks user for number and checks if it's
#positive,negative or zero

num1=int(input("Enter a number:"))
num2=int(input("Enter another number:"))
if num1>num2:
    print(f"{num1} is greater than {num2}")
else:
    print(f"{num2} is greater than {num1}")

number=int(input("Enter a number:"))
if number>=1:
    print("positive number")
elif number<=-1:
    print("negative number")
else:
    print("zero")