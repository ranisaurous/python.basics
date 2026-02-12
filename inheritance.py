#super/parent class
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return (f'hello')
    def parentmethod(self):
        return f'hello from parentmethod'

#child class
class Dog(Animal):
    def childmethod(self):
        return f'hello from childmethod'
    def speak(self):
        return f'bark bark'
class Cat(Animal):
    def speak(self):
        return f'meow'

#creating an object
dog1 = Dog('Rex')
print(dog1.name)
#calling a method from superclass
print(dog1.parentmethod())
#overrides the parent speak method
print(dog1.speak())
#calling a method inside dogclass
print(dog1.childmethod())

#cat object
cat1=Cat('lila')
print(cat1.name)
print(cat1.speak())
