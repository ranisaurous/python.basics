#tuples-store multiple items in one variable
#tuples are ordered, unchangeable and allow duplicates
cities = ["New York", "Los Angeles", "New York"]
print(cities)
print(type(cities))
#access the item using index
print(cities[0])
print(cities[2])
#len
print(len(cities))
#loop
for city in cities:
    print(city)