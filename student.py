#class-is a blueprinr for cresting objects
#object-is an instance of a class
#objects-are attributes and methods
#student attributes:what it has-name,age,course
#method-what it can do
class Student:
    #constructor
    #it's automatically called when creating an object
    def __init__(self,name,age,course):
        self.name=name
        self.age=age
        self.course=course

    def __str__(self):
        return f'name:{self.name} age:{self.age} course:{self.course}'

    #email
    def getemail(self):
        return f'{self.name}@emobilis.co.ke'

    #a method that  displays student name and course
    def display_info(self):
        return f'i am {self.name} and i am learning {self.course}'

#creating an object
#object name=classname(values)
student1=Student("ryan",18,"Python")
print(student1)
std2=Student("aj",17,"html")
print(std2)
std3=Student("mary",27,"cybersecurity")
print(std3)

#accessing the values
print(student1.name)
print(std2.age)
print(std3.course)

#calling the getemail
print(student1.getemail())
print(std2.getemail())
print(std3.getemail())

#calling the display info
print(student1.display_info())
print(std2.display_info())


class Car:
    def __init__(self,make,model,year,colour):
        self.make=make
        self.model=model
        self.year=year
        self.colour=colour

    def __str__(self):
        return f'this is a {self.make} {self.model}, {self.year} edition. it is available in {self.colour}'

    def display_info(self):
        return f'the {self.make} {self.model} first rolled out in {self.year}'

car1=Car("porsche","gt3",2006,"blue")
car2=Car("bmw","m4",2016,"white")
car3=Car("mercedes","amg",2020,"black")
print(car1)
print(car2)
print(car3)

#displayinfo
print(car1.display_info())
print(car2.display_info())
print(car3.display_info())

#attributes
print(car1.model)
print(car2.colour)
print(car3.make)

