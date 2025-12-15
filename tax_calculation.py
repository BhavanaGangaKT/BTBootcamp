STANDARD_DEDUCTION = 50000
REBATE_LIMIT = 700000
REBATE_AMOUNT = 25000


def calculate_tax_new_regime(taxable_income):
    """
    Calculates tax as per New Tax Regime (2023)
    """
    tax = 0

    slabs = [
        (300000, 0.0),
        (300000, 0.05),
        (300000, 0.10),
        (300000, 0.15),
        (300000, 0.20),
        (float("inf"), 0.30)
    ]

    remaining_income = taxable_income

    for slab_limit, rate in slabs:
        if remaining_income <= 0:
            break
        taxable_part = min(remaining_income, slab_limit)
        tax += taxable_part * rate
        remaining_income -= taxable_part

    return tax


def calculate_employee_tax(employee_name, monthly_salary):
    """
    Calculates gross salary, taxable income, tax payable, and net salary
    """
    if monthly_salary < 0:
        raise ValueError("Monthly salary cannot be negative")

    annual_gross = monthly_salary * 12
    taxable_income = max(0, annual_gross - STANDARD_DEDUCTION)

    tax = calculate_tax_new_regime(taxable_income)

    # Apply rebate if eligible
    if taxable_income <= REBATE_LIMIT:
        tax = max(0, tax - REBATE_AMOUNT)

    net_salary = annual_gross - tax

    return {
        "Employee": employee_name,
        "Annual Gross Salary": annual_gross,
        "Taxable Income": taxable_income,
        "Tax Payable": tax,
        "Net Salary": net_salary
    }
