# Big-O Simplification Rules

print("\n--- Big-O Simplification ---")

numbers = [10, 20, 30, 40, 50]
operations = 0

for number in numbers:
    operations += 1

for number in numbers:
    operations += 1

print("Total operations:", operations)
print("Time complexity: O(n)")


# Space Complexity O(1)

print("\n--- Constant Space Complexity ---")

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("Largest number:", largest)
print("Auxiliary space complexity: O(1)")


# Space Complexity O(n)

print("\n--- Linear Space Complexity ---")

new_list = []

for number in numbers:
    new_list.append(number)

print("New list:", new_list)
print("Auxiliary space complexity: O(n)")


# Python Functions

print("\n--- Python Functions ---")

def add(a, b):
    return a + b

def calculate_average(values):
    if not values:
        return 0

    return sum(values) / len(values)

def find_maximum(values):
    if not values:
        return None

    largest = values[0]

    for value in values:
        if value > largest:
            largest = value

    return largest


print("Addition:", add(5, 3))
print("Average:", calculate_average(numbers))
print("Maximum:", find_maximum(numbers))


# Recursion - Factorial

print("\n--- Recursive Factorial ---")

def factorial(n):
    if n < 0:
        raise ValueError("Number must be non-negative")

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


print("Factorial of 5:", factorial(5))


# Recursion - Fibonacci

print("\n--- Recursive Fibonacci ---")

def fibonacci(n):
    if n < 0:
        raise ValueError("Number must be non-negative")

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


print("Fibonacci of 10:", fibonacci(10))


# Recursion - Countdown

print("\n--- Recursive Countdown ---")

def countdown(n):
    if n <= 0:
        print("Finished!")
        return

    print(n)
    countdown(n - 1)


countdown(5)

print("\n--- Day 2 Algorithm Basics Completed ---")