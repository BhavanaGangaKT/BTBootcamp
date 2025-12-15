# challenge29_tax.py

amount = float(input("Enter purchase amount: "))

if amount < 5000:
    tax = amount * 0.05
elif amount <= 20000:
    tax = amount * 0.10
else:
    tax = amount * 0.15

print("Tax Amount: ₹", tax)
print("Total Amount with Tax: ₹", amount + tax)
