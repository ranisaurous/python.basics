#employee class
class Employee:
    raise_amt = 1.04
    def __init__(self, name,job, pay):
        self.name= name
        self.job = job
        self.pay = pay
    def __str__(self):
        return f'my name is {self.name}, i work as the {self.job}, and i get paid approximately {self.pay}'

employee1=Employee('Lil mario','manager',10000)
print(employee1)
employee2=Employee('mario juda','director',5000)
print(employee2)
print(employee2)
print(employee2