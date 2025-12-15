n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    arr.append(int(input(f"Enter element {i+1}: ")))

choice = input("Enter A for Ascending or D for Descending: ").upper()

for i in range(n):
    for j in range(i + 1, n):
        if (choice == 'A' and arr[i] > arr[j]) or (choice == 'D' and arr[i] < arr[j]):
            arr[i], arr[j] = arr[j], arr[i]

print("Sorted array:", arr)
