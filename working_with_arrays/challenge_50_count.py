n = int(input("Enter number of elements: "))
arr = []
even = 0
odd = 0

for i in range(n):
    num = int(input(f"Enter element {i+1}: "))
    arr.append(num)
    if num % 2 == 0:
        even += 1
    else:
        odd += 1

print("Array:", arr)
print("Even numbers count:", even)
print("Odd numbers count:", odd)
