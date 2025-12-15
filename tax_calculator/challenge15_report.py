# ============================================================
# Coding Challenge 15: Employee Tax Report Generation (User Input)
# ============================================================

STANDARD_DEDUCTION = 50000
CESS_RATE = 0.04


def calculate_tax_with_breakdown(taxable_income):
    """
    Calculates tax using New Tax Regime (2023) with slab breakdown.
    """

    if taxable_income <= 700000:
        return 0, [("Section 87A Rebate Applied", taxable_income, 0, 0)]

    slabs = [
        ("0 - 3,00,000", 300000, 0.00),
        ("3,00,001 - 6,00,000", 300000, 0.05),
        ("6,00,001 - 9,00,000", 300000, 0.10),
        ("9,00,001 - 12,00,000", 300000, 0.15),
        ("12,00,001 - 15,00,000", 300000, 0.20),
        ("Above 15,00,000", float("inf"), 0.30)
    ]

    remaining_income = taxable_income
    tax = 0
    breakdown = []

    for slab_name, slab_limit, rate in slabs:
        if remaining_income <= 0:
            break

        taxable_amount = min(remaining_income, slab_limit)
        slab_tax = taxable_amount * rate
        tax += slab_tax

        breakdown.append((slab_name, taxable_amount, rate * 100, slab_tax))
        remaining_income -= taxable_amount

    cess = tax * CESS_RATE
    tax += cess

    breakdown.append(("Health & Education Cess (4%)", "-", "-", cess))

    return round(tax), breakdown


def generate_employee_report():
    """
    Generates a formatted employee tax report with user input.
    """

    # -------------------- USER INPUT --------------------
    name = input("Enter Employee Name: ")
    emp_id = input("Enter Employee ID: ")
    
    while True:
        try:
            basic_salary = float(input("Enter Basic Monthly Salary: ₹"))
            special_allowance = float(input("Enter Special Allowance: ₹"))
            break
        except ValueError:
            print("Please enter a valid numeric value for salary.")

    # Salary Calculations
    gross_monthly_salary = basic_salary + special_allowance
    annual_gross_salary = gross_monthly_salary * 12
    taxable_income = annual_gross_salary - STANDARD_DEDUCTION

    # Tax Calculation
    tax_payable, tax_breakdown = calculate_tax_with_breakdown(taxable_income)
    net_salary = annual_gross_salary - tax_payable

    # ===================== REPORT OUTPUT =====================
    print("\n" + "=" * 65)
    print("               EMPLOYEE TAX REPORT")
    print("        SkillAssure HandsOn Framework (SAHF)")
    print("=" * 65)

    print(f"{'Name':25}: {name}")
    print(f"{'EmpID':25}: {emp_id}")
    print(f"{'Gross Monthly Salary':25}: ₹{gross_monthly_salary:,}")
    print(f"{'Annual Gross Salary':25}: ₹{annual_gross_salary:,}")
    print(f"{'Taxable Income':25}: ₹{taxable_income:,}")

    print("\nTax Breakdown:")
    print("-" * 65)
    print(f"{'Slab':25} {'Amount':15} {'Rate (%)':10} {'Tax'}")

    for slab, amount, rate, slab_tax in tax_breakdown:
        print(f"{slab:25} {str(amount):15} {str(rate):10} ₹{round(slab_tax):,}")

    print("-" * 65)
    print(f"{'Total Tax Payable':25}: ₹{tax_payable:,}")
    print(f"{'Annual Net Salary':25}: ₹{net_salary:,}")
    print("=" * 65)


# -------------------- PROGRAM EXECUTION ---------------------
generate_employee_report()
