#Write a program using lambda, map, and filter to process a list of numbers.
numbers = [1, 2, 3, 4, 5, 6]

squares = list(map(lambda x: x**2, numbers))

evens = list(filter(lambda x: x % 2 == 0, numbers))

print("Original:", numbers)
print("Squares:", squares)
print("Even Numbers:", evens)