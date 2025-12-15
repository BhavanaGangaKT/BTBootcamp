# challenge25_basic_item.py

item_code = input("Enter item code: ")
description = input("Enter item description: ")
quantity = int(input("Enter quantity: "))
price = float(input("Enter price per item: "))

total_cost = quantity * price

print("\n--- Item Details ---")
print("Item Code:", item_code)
print("Description:", description)
print("Quantity:", quantity)
print("Price:", price)
print("Total Cost: ₹", total_cost)
