# ============================================================
# Coding Challenge 14: Net Salary Calculation
# Objective: Calculate annual net salary after tax deductions
# ============================================================

def calculate_net_salary(annual_gross_salary, total_tax_payable):
    """
    Calculates annual net salary after tax deduction.
    """

    if annual_gross_salary < 0 or total_tax_payable < 0:
        raise ValueError("Salary and tax cannot be negative")

    if total_tax_payable > annual_gross_salary:
        raise ValueError("Tax cannot be greater than gross salary")

    net_salary = annual_gross_salary - total_tax_payable
    return net_salary


# ======================= TEST CASES ==========================
print("=" * 80)
print("Challenge 14: Net Salary Calculation")
print("=" * 80)

test_cases = [
    # Positive Case
    ("Positive Case", 850000, 36400),

    # Edge Case (No tax)
    ("Edge Case", 600000, 0),

    # Edge Case (Zero salary)
    ("Edge Case", 0, 0),

    # Negative Case (Invalid salary)
    ("Negative Case", -500000, 20000),

    # Negative Case (Tax greater than salary)
    ("Negative Case", 300000, 400000)
]

for case_type, gross_salary, tax in test_cases:
    print(f"\n{case_type}")
    print(f"Input → Annual Gross Salary: ₹{gross_salary}")
    print(f"Input → Total Tax Payable: ₹{tax}")

    try:
        net_salary = calculate_net_salary(gross_salary, tax)

        print("Output →")
        print(f"  Annual Gross Salary : ₹{gross_salary}")
        print(f"  Total Tax Payable   : ₹{tax}")
        print(f"  Annual Net Salary   : ₹{net_salary}")

    except Exception as error:
        print(f"Output → Error: {error}")

print("=" * 80)
