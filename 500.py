num = input("Enter numbers: ").split(',')
lists = []

for part in num:
    numbers = [int(x) for x in part.split()]
    lists.append(numbers)

print(lists)

lists.sort(key=lambda x: x[1])
print(lists)

