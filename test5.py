print("=" * 60)


items = []
grand_total = 0
total_quantity = 0

# ---------------- Challenge 25 & 26 ----------------
print("\n[Challenge 25 & 26] Item Entry and Grand Total")

n = int(input("Enter number of items: "))

for i in range(n):
    print(f"\nEnter details for Item {i + 1}")
    code = input("Item Code: ")
    desc = input("Description: ")
    qty = int(input("Quantity: "))
    price = float(input("Price per item: "))

    item_total = qty * price

    # ---------------- Challenge 30 ----------------
    promo_discount = 0
    if code == "PROMO10":
        promo_discount = 0.10 * item_total
        item_total -= promo_discount

    items.append(item_total)
    grand_total += item_total
    total_quantity += qty

    print("Item Total: ₹", item_total)
    if promo_discount > 0:
        print("Promo Discount Applied: ₹", promo_discount)

print("\nGrand Total Before Discounts: ₹", grand_total)
print("Total Quantity:", total_quantity)

# ---------------- Challenge 27 ----------------
print("\n[Challenge 27] Applying Discounts")

discount = 0
if grand_total > 10000:
    discount += 0.10 * grand_total
    print("10% High-Value Discount Applied")

if total_quantity > 20:
    discount += 0.05 * (grand_total - discount)
    print("5% Quantity Discount Applied")

grand_total -= discount
print("Total Discount: ₹", discount)
print("Amount After Discounts: ₹", grand_total)

# ---------------- Challenge 28 ----------------
print("\n[Challenge 28] Membership Discount")

member = input("Are you a member? (y/n): ").lower()
member_discount = 0

if member == 'y':
    member_discount = 0.02 * grand_total
    grand_total -= member_discount
    print("Membership Discount Applied: ₹", member_discount)
else:
    print("No Membership Discount")

print("Amount After Membership Discount: ₹", grand_total)

# ---------------- Challenge 29 ----------------
print("\n[Challenge 29] Tax Calculation")

if grand_total < 5000:
    tax_rate = 0.05
elif grand_total <= 20000:
    tax_rate = 0.10
else:
    tax_rate = 0.15

tax = grand_total * tax_rate
grand_total += tax

print(f"Tax Rate Applied: {int(tax_rate * 100)}%")
print("Tax Amount: ₹", tax)
print("Amount After Tax: ₹", grand_total)

# ---------------- Challenge 31 ----------------
print("\n[Challenge 31] Payment Mode Rules")

payment_mode = input("Payment Mode (cash/credit): ").lower()
surcharge = 0

if payment_mode == "credit":
    surcharge = 0.02 * grand_total
    grand_total += surcharge
    print("Credit Card Surcharge Applied: ₹", surcharge)
else:
    print("No Surcharge for Cash Payment")

print("Amount After Payment Mode: ₹", grand_total)

# ---------------- Challenge 32 ----------------
print("\n[Challenge 32] Minimum Purchase Check")

if grand_total < 500:
    print("❌ Minimum purchase of ₹500 not met.")
    print("Invoice cannot be generated.")
    exit()
else:
    print("✅ Minimum purchase requirement met.")

# ---------------- Challenge 33 ----------------
print("\n[Challenge 33] Loyalty Points")

loyalty_points = int(grand_total // 100)
print("Loyalty Points Earned:", loyalty_points)

# ---------------- FINAL INVOICE ----------------
print("\n" + "=" * 60)
print("FINAL INVOICE")
print("=" * 60)
print("Final Amount Payable: ₹", round(grand_total, 2))
print("Loyalty Points:", loyalty_points)
print("=" * 60)
