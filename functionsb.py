#function with return keyword returns a value

#function that adds two numbers and returns the sum
def addTwoNumbers(a,b):
    sum=a+b
    return sum
#calling the function and storing the returned value
result = addTwoNumbers(30,24)
print("the sum is",result)
#way 2
print("the sum is",addTwoNumbers(76,45))

#function that multiplies two numbers
def multiplyTwoNumbers(x,y):
    return x*y
result = multiplyTwoNumbers(30,24)
print("the product is",result)

#function that determines even or odd
def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(even_or_odd(4))   # Even
print(even_or_odd(7))   # Odd

#functions that prints students name and course
def students(name,course):
    print(f"my name is {name} and i am studying {course}")
students("Jude","Maths")
students("James","MIT")

#function that finds the maximum of two numbers
def maximum(a,b):
    if a>b:
        return a
    else:
        return b
print(maximum(10,20))
print(maximum(14,4))
print(maximum(9,9))