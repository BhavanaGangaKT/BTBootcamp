number = float(input("Enter a decimal number: "))

whole_part = int(number)
fractional_part = round(number - whole_part, 2)

print("\nWhole Part:", whole_part)
print("Fractional Part:", fractional_part)
