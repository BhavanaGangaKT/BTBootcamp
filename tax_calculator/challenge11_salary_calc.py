# ============================================================
# Coding Challenge 11: Basic Input and Salary Calculation
# ============================================================

def calculate_salary(name, emp_id, basic_salary, allowances, bonus_percent):
    """
    Calculates gross monthly salary and annual gross salary.
    """

    # Input validation
    if basic_salary < 0 or allowances < 0 or bonus_percent < 0:
        raise ValueError("Salary values and bonus percentage cannot be negative")

    gross_monthly_salary = basic_salary + allowances
    annual_bonus = (gross_monthly_salary * 12) * (bonus_percent / 100)
    annual_gross_salary = (gross_monthly_salary * 12) + annual_bonus

    return gross_monthly_salary, annual_gross_salary


# ======================= TEST CASES ==========================
print("=" * 80)
print("Challenge 11: Basic Input and Salary Calculation")
print("=" * 80)

test_cases = [
    # Positive Case
    ("Positive Case", "Rahul", "EMP101", 40000, 10000, 10),

    # Edge Case (zero bonus)
    ("Edge Case", "Anita", "EMP102", 30000, 5000, 0),

    # Edge Case (zero salary)
    ("Edge Case", "Ravi", "EMP103", 0, 0, 5),

    # Negative Case
    ("Negative Case", "Karan", "EMP104", -25000, 5000, 10)
]

for case_type, name, emp_id, basic, allowance, bonus in test_cases:
    print(f"\n{case_type}")
    print(f"Input → Name: {name}, EmpID: {emp_id}, "
          f"Basic Salary: {basic}, Allowances: {allowance}, Bonus%: {bonus}")

    try:
        gross_monthly, annual_gross = calculate_salary(
            name, emp_id, basic, allowance, bonus
        )

        print("Output →")
        print(f"  Gross Monthly Salary: ₹{gross_monthly}")
        print(f"  Annual Gross Salary: ₹{annual_gross}")

    except Exception as error:
        print(f"Output → Error: {error}")

print("=" * 80)
