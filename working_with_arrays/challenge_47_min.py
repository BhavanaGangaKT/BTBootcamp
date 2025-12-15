n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    arr.append(int(input(f"Enter element {i+1}: ")))

minimum = arr[0]
for x in arr:
    if x < minimum:
        minimum = x

print("Array:", arr)
print("Minimum value:", minimum)
