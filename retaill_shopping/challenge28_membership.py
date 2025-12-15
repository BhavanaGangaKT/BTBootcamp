# challenge28_membership.py

amount = float(input("Enter amount after discounts: "))
member = input("Are you a member? (y/n): ")

if member.lower() == 'y':
    member_discount = 0.02 * amount
    amount -= member_discount
    print("Membership Discount: ₹", member_discount)
else:
    print("No Membership Discount")

print("Final Amount: ₹", amount)
