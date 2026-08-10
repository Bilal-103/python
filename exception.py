try:
    number = int("abc")

except ValueError as error:
    print(error)

finally:
    print("Program finished")

age = -5

if age < 0:
    raise ValueError("Age cannot be negative")
