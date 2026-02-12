#try...expect
"""
try:
    block of code might cause an error
except:
    code that runs if error happens
"""

try:
    num=int(input("enter a number"))
    print(20/num)
except ZeroDivisionError:
    print("you can't divide by zero")
