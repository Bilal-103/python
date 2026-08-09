import numbers

numbers = [1, 2, 3, 4, 5]

squares = [number**2 for number in numbers]
squaresdic = {number: number**2 for number in numbers}

print(squares)
print(squaresdic)

nums = [1, 2, 3, 4, 5, 6, 7, 9]

odds = [num for num in nums if num % 2 != 0]

print(odds)

numberz = [1, 2, 3, 4, 5, 6]

pattern = ["odd" if num % 2 != 0 else "even" for num in numberz]

print(pattern)

names = ["Ali", "Bilal", "Sara"]

lengths = {name: len(name) for name in names}
print(lengths)

students = {"Ali": 45, "Bilal": 85, "Sara": 92, "Ahmed": 67}

goodstudents = {s for s in students if students.get(s) > 60}
print(goodstudents)

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

result = [num for row in matrix for num in row]
print(result)
