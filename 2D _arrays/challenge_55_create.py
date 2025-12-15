m = int(input("Enter number of rows: "))
n = int(input("Enter number of columns: "))

matrix = []

print("Enter elements:")
for i in range(m):
    row = []
    for j in range(n):
        row.append(int(input(f"Element [{i}][{j}]: ")))
    matrix.append(row)

print("\n2D Array (Row-wise):")
for row in matrix:
    print(row)
