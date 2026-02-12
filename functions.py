#function-performs a specific task
#def functionname
    #block of code
#creating a function
import math


def greet():
    print("hello goodmorning")
#calling a function
greet()
greet()
greet()
#another function
def demo():
    print("this is a python function")
demo()
demo()

#function with parameters
def greetings(name):
    print("hello goodmorning " + name)
greetings("ryan")
greetings("john")
greetings("mary")

#function with multiple parameters and a default parameter value
def chrome(fname,age=18):
    print(f"hello {fname} you are {age} years old")
chrome("john",38)
chrome("mary",25)
chrome("ryan",22)
chrome("murray",23)
chrome("jude",)
chrome("bary")

#function that calculates the area of a rectangle
def areaOfRectangle(l,w):
    area=l*w
    print(f"area of rectangle with length {l} and width {w} is {area}")
areaOfRectangle(3,4)
areaOfRectangle(5,6)
areaOfRectangle(7,8)

#function that calculates the area of a circle-3.14*r*r
def areaOfCircle(r):
    area=math.pi*r**2
    print(f"area of circle with radius {r} is {area}")
areaOfCircle(14)
areaOfCircle(35)
areaOfCircle(7)