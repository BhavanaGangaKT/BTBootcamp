rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

total_sum = 0
matrix = []

print("Enter elements:")
for i in range(rows):
    row = []
    for j in range(cols):
        value = int(input())
        row.append(value)
        total_sum += value
    matrix.append(row)

print("Sum of all elements:", total_sum)
