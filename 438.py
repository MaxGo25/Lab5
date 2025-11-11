num = input("Enter your list: ").split()
items = [float(x) for x in num]
average = sum(items) / len(num)
print(f"Average of input list: {average:.2f}")

