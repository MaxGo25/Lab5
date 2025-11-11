numbers = input("Enter numbers: ").split()
numbers = [int(x) for x in numbers]
evens = [x for x in numbers if x % 2 == 0]
odds = [x for x in numbers if x % 2 != 0]
result = evens + odds
print(result)

