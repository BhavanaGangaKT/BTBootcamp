# challenge26_grand_total.py

grand_total = 0
n = int(input("Enter number of items: "))

for i in range(n):
    print(f"\nItem {i+1}")
    qty = int(input("Enter quantity: "))
    price = float(input("Enter price: "))
    item_total = qty * price
    grand_total += item_total

print("\nGrand Total: ₹", grand_total)
