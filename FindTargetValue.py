lst = []

print("Enter 7 values:")
for i in range(7):
    lst.append(int(input()))

target = int(input("Enter target value: "))

if target in lst:
    print("Target found at index:", lst.index(target))
else:
    print("Target not found")