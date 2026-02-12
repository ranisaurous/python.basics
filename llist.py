#list-a collection of items stored in one variable
#lists are ordered,changeable and allow duplicates
students=["john","mary","lewis","ryan","jackson"]
print(students)
print(type(students))
mynum=[39,89,76,78,45,67]
print(mynum)
print(type(mynum))
#list constructor lis()
mycourses=list(("html","css","python","bootstrap"))
print(mycourses)
print(type(mycourses))
#access list item
print(students[1])
print(mycourses[2])
print(mycourses[-1])

#list methods len(),insert(),remove()
#len()
print(len(mycourses))
print(len(students))
#append()-adds an item at the end of a list
students.append("james")
print(students)
#remove
students.remove("lewis")
print(students)
#insert-adds item at a given index
students.insert(1,"anna")
print(students)
#pop,sort
students.pop()
print(students)
students.sort()
print(students)
#loop
for a in students:
    print(a)
for x in mycourses:
    print(x)