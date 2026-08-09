# Immutable Object
from importlib import machinery


def add(x):
    x += 5


num = 10
add(num)
print(num)


# Mutable Object
def add(lst):
    lst.append(5)


nums = [1, 2]
add(nums)
print(nums)


# multiple return
def calc(a, b=2):
    return a + b, a - b


sum_, diff = calc(5, 3)
a, b = (4, 5)
print(a, b)

# ADVANCED FUNCTIONS---------


# keyword argument ---------in these order doesnot matters
def student(name, age):
    print(name, age)


student(age=20, name="Bilal")


# *args
def max(*numbers):
    total = 0
    maxNo = 0
    for num in numbers:
        if num > maxNo:
            maxNo = num

    return maxNo


print(max(1, 2, 3))
print(max(5, 6, 7, 8))


# mixed including kwargs
def demo(name, age=20, *scores, **details):
    print(name)
    print(age)
    print(scores)
    print(details)


demo("Bilal", 21, 90, 85, city="Lahore", cgpa=3.8)

# lambda function
largest = lambda a, b: a if a > b else b

print(largest(10, 20))

even = lambda a: True if a % 2 == 0 else False

print(even(2))

# map func
prices = [100, 250, 75, 60]

string = map(str, prices)

print(list(string))
# filter
marks = [45, 80, 23, 91, 65]

greaterMarks = list(filter(lambda x: x >= 50, marks))

print(greaterMarks)
# zip stops at the shortest iterable.
names = ["Ali", "Bilal", "Sara"]

marks = [90, 85, 95]

for name, mark in zip(names, marks):
    print(name, mark)

student = dict(zip(names, marks))

print(student)
# enumerate
fruits = ["Apple", "Banana", "Orange"]

for i, fruit in enumerate(fruits):
    print(i, fruit)

fruit = ["Apple", "Banana", "Orange"]

for i, fruit in enumerate(fruit, start=3):
    print(i, fruit)
