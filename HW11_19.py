# BEGINNER

# Exercise 2.3: Filter and Sort

words = ["kiwi", "fig", "banana", "plum", "apple"]

long_words = list(filter(lambda word: len(word) > 4, words))
print(long_words)

by_length = sorted(words, key=lambda word: len(word))
print(by_length)


# INTERMEDIATE

# Exercise 2.4: Make an Object Callable

class Adder:
    def __init__(self, amount):
        self.amount = amount

    def __call__(self, value):
        return value + self.amount


add_ten = Adder(10)
print(add_ten(5))
print(callable(add_ten))


# INTERMEDIATE

# Exercise 3.1: Add the Missing Line

def count_up_to(n):
    i = 1
    while i <= n:
        yield i
        i += 1


print(list(count_up_to(3)))

gen = count_up_to(2)
print(next(gen))
print(next(gen))


# ADVANCED

# Exercise 3.2: From List to Generator

squares = (x * x for x in range(5))

print(next(squares))
print(next(squares))
print(list(squares))


# ADVANCED

# Exercise 4.1: Any Number of Arguments

def total(*numbers):
    return sum(numbers)


print(total(1, 2, 3))
print(total())

prices = [5, 10, 15]
result = total(*prices)
print(result)


# ADVANCED

# Exercise 4.2: Unpack a Dictionary

def describe(name, age):
    return f"{name} is {age}"


person = {"name": "Ada", "age": 36}
result = describe(**person)
print(result)
