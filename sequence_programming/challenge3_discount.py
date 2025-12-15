def calculate_discount(total_amount, discount_percent):
    """
    Returns discount value and final payable amount
    """
    discount = total_amount * (discount_percent / 100)
    final_amount = total_amount - discount
    return discount, final_amount
