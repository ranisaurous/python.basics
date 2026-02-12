"""
while loop executes a block of code as long as the condition is true
while condition:
    block of code
"""
num=1
while num<=5:
    print("the number is",num)
    num=num+1 #increment

#print 10...20 break at 15
x=10
while x>=10:
    print(x)
    if x==15:
        break #terminates the loop
    x = x + 1

#hello
y=1
while y<=5:
    print("hello python")
    y=y+1