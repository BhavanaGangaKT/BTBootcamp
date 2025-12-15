from tax_calculation import calculate_employee_tax

print("=" * 80)
print("Challenge 11: Tax Calculator – New Tax Regime (2023)")
print("=" * 80)

test_cases = [
    # Positive Case
    ("Positive Case", "Amit", 80000),

    # Edge Case (exact rebate limit)
    ("Edge Case", "Neha", 58333),  # ~7,00,000 annually

    # Edge Case (zero salary)
    ("Edge Case", "Ravi", 0),

    # Negative Case
    ("Negative Case", "Karan", -5000)
]

for case_type, name, salary in test_cases:
    print(f"\n{case_type}")
    print(f"Input → Name: {name}, Monthly Salary: {salary}")

    try:
        result = calculate_employee_tax(name, salary)
        print("Output →")
        for key, value in result.items():
            print(f"  {key}: {value}")
    except Exception as e:
        print(f"Output → Error: {e}")

print("=" * 80)
