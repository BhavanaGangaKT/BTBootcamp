def check_tax(name, salary):
    """
    Checks whether a person must pay tax.
    Tax applicable if salary > 3,00,000
    """
    if salary > 300000:
        return f"{name} must pay tax"
    else:
        return f"{name} does not need to pay tax"
