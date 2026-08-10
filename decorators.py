def decorator(func):

    def wrapper(*args, **kwargs):
        print("Running...")

        result = func(*args, **kwargs)

        return result

    return wrapper


@decorator
def add(a, b):
    return a + b


result = add(5, 3)

print(result)


# generator
def numbers():
    yield 1
    yield 2
    yield 3


generator = numbers()


print(next(generator))
print(next(generator))
print(next(generator))


def evenNo(n):
    numbers = (
        x for x in range(n) if x % 2 == 0
    )  # () is used for generators [] for lists
    for number in numbers:
        yield number


result = evenNo(10)

for number in result:
    print(number)
