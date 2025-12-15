# challenge32_min_purchase.py

final_amount = float(input("Enter final amount: "))

if final_amount < 500:
    print("Minimum purchase ₹500 not met. Invoice cannot be generated.")
else:
    print("Invoice generated successfully.")
