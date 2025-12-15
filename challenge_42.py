# Coding Challenge 42: Alternating Series

n = int(input("Enter number of terms (N): "))

for i in range(1, n + 1):
    value = 4 * i - 3
    if i % 2 == 0:
        value = -value
    print(value, end=" ")
