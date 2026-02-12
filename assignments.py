num1 = int(input("Enter a number:"))
num2 = int(input("Enter another number:"))
if num1 > num2:
    print(f"{num1} is greater than {num2}")
else:
    print(f"{num2} is greater than {num1}")

number = int(input("Enter a number:"))
if number >= 1:
    print("positive number")
elif number <= -1:
    print("negative number")
else:
    print("zero")