# Coding Challenge 41: Number to Words using Mathematical Logic

num = int(input("Enter a number: "))
digits = []

# Step 1: Extract digits
while num > 0:
    digits.append(num % 10)
    num //= 10

# Step 2: Reverse digits to original order
digits.reverse()

# Step 3: Convert digits to words
for d in digits:
    if d == 0:
        print("Zero", end=" ")
    elif d == 1:
        print("One", end=" ")
    elif d == 2:
        print("Two", end=" ")
    elif d == 3:
        print("Three", end=" ")
    elif d == 4:
        print("Four", end=" ")
    elif d == 5:
        print("Five", end=" ")
    elif d == 6:
        print("Six", end=" ")
    elif d == 7:
        print("Seven", end=" ")
    elif d == 8:
        print("Eight", end=" ")
    elif d == 9:
        print("Nine", end=" ")
