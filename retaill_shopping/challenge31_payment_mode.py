# challenge31_payment_mode.py

amount = float(input("Enter amount: "))
payment_mode = input("Payment mode (cash/credit): ")

if payment_mode.lower() == "credit":
    surcharge = 0.02 * amount
    amount += surcharge
    print("Credit Card Surcharge: ₹", surcharge)
else:
    print("No Surcharge")

print("Final Payable Amount: ₹", amount)
