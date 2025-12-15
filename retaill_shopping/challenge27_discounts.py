# challenge27_discounts.py

grand_total = float(input("Enter grand total: "))
total_quantity = int(input("Enter total quantity: "))

discount = 0

if grand_total > 10000:
    discount += 0.10 * grand_total

if total_quantity > 20:
    discount += 0.05 * (grand_total - discount)

final_amount = grand_total - discount

print("\nDiscount Applied: ₹", discount)
print("Final Amount: ₹", final_amount)
