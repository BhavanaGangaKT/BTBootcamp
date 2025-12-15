n = int(input("Enter number of elements: "))
arr = []
total = 0

for i in range(n):
    val = int(input(f"Enter element {i+1}: "))
    arr.append(val)
    total += val

print("Array:", arr)
print("Sum of elements:", total)
