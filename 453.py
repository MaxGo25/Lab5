numbers = input("Enter numbers: ").split()
numbers = [int(x) for x in numbers]
squares = [x**2 for x in numbers]
print("Squares:", squares)

