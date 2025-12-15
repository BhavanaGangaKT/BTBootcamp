# challenge30_promo.py

item_code = input("Enter item code: ")
total = float(input("Enter item total: "))

if item_code == "PROMO10":
    discount = 0.10 * total
    total -= discount
    print("Promo Discount Applied: ₹", discount)
else:
    print("No Promo Discount")

print("Final Item Total: ₹", total)
