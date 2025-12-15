n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    arr.append(int(input(f"Enter element {i+1}: ")))

rev = []
for i in range(n - 1, -1, -1):
    rev.append(arr[i])

print("Original array:", arr)
print("Reversed array:", rev)
