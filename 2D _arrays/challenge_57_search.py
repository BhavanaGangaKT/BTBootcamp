rows = int(input("Enter rows: "))
cols = int(input("Enter columns: "))

matrix = []
found = False

print("Enter elements:")
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(int(input()))
    matrix.append(row)

search = int(input("Enter element to search: "))

for row in matrix:
    if search in row:
        found = True
        break

if found:
    print("Element found")
else:
    print("Element not found")
