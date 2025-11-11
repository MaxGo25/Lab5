num = input("Enter your list: ").split()
last = num[-1]

for i in range(len(num) - 1, 0, -1):
    num[i] = num[i - 1]

num[0] = last
print("Shifted list:", num)

