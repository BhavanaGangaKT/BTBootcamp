# ============================================================
# Coding Challenge 12: Taxable Income Calculation
# Objective: Calculate taxable income after standard deduction
# ============================================================

STANDARD_DEDUCTION = 50000


def calculate_taxable_income(annual_gross_salary):
    """
    Calculates taxable income after applying standard deduction.
    """

    if annual_gross_salary < 0:
        raise ValueError("Annual gross salary cannot be negative")

    taxable_income = max(0, annual_gross_salary - STANDARD_DEDUCTION)
    return taxable_income


# ======================= TEST CASES ==========================
print("=" * 80)
print("Challenge 12: Taxable Income Calculation")
print("=" * 80)

test_cases = [
    # Positive Case
    ("Positive Case", 850000),

    # Edge Case (exact deduction limit)
    ("Edge Case", 50000),

    # Edge Case (zero salary)
    ("Edge Case", 0),

    # Negative Case
    ("Negative Case", -300000)
]

for case_type, gross_salary in test_cases:
    print(f"\n{case_type}")
    print(f"Input → Annual Gross Salary: ₹{gross_salary}")

    try:
        taxable_income = calculate_taxable_income(gross_salary)

        print("Intermediate Calculations →")
        print(f"  Gross Salary: ₹{gross_salary}")
        print(f"  Standard Deduction: ₹{STANDARD_DEDUCTION}")

        print("Output →")
        print(f"  Taxable Income: ₹{taxable_income}")

    except Exception as error:
        print(f"Output → Error: {error}")

print("=" * 80)
