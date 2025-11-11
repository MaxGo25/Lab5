num = input("Enter number: ")

min_num = ''.join(sorted(num))
max_num = ''.join(sorted(num, reverse=True))

print(min_num, max_num)

