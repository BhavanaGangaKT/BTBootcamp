rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

matrix = []

print("Enter elements:")
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(input()))
    matrix.append(row)

print("\nMatrix:")
for row in matrix:
    print(row)

print("\nTranspose:")
for j in range(cols):
    for i in range(rows):
        print(matrix[i][j], end=" ")
    print()
