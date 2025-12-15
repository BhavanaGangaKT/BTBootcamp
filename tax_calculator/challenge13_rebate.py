# ============================================================
# Coding Challenge 13: Tax and Rebate Calculation
# ============================================================

CESS_RATE = 0.04
REBATE_LIMIT = 700000


def calculate_tax_new_regime(taxable_income):
    """
    Calculates tax based on New Tax Regime (2023) slabs
    Returns slab-wise tax and total tax before cess
    """

    if taxable_income < 0:
        raise ValueError("Taxable income cannot be negative")

    slabs = [
        (300000, 0.00),
        (300000, 0.05),
        (300000, 0.10),
        (300000, 0.15),
        (300000, 0.20),
        (float("inf"), 0.30)
    ]

    remaining_income = taxable_income
    tax = 0
    breakdown = []

    for slab_amount, rate in slabs:
        if remaining_income <= 0:
            break

        taxable_part = min(remaining_income, slab_amount)
        slab_tax = taxable_part * rate
        tax += slab_tax

        breakdown.append((taxable_part, rate, slab_tax))
        remaining_income -= taxable_part

    return tax, breakdown


def compute_final_tax(taxable_income):
    """
    Computes final tax after rebate and cess
    """

    base_tax, slab_details = calculate_tax_new_regime(taxable_income)

    # Apply rebate
    rebate_applied = False
    if taxable_income <= REBATE_LIMIT:
        base_tax = 0
        rebate_applied = True

    cess = base_tax * CESS_RATE
    total_tax = base_tax + cess

    return base_tax, cess, total_tax, rebate_applied, slab_details


# ======================= TEST CASES ==========================
print("=" * 90)
print("Challenge 13: Tax and Rebate Calculation (New Tax Regime 2023)")
print("=" * 90)

test_cases = [
    # Positive Case
    ("Positive Case", 1200000),

    # Edge Case (Rebate applicable)
    ("Edge Case", 700000),

    # Edge Case (Zero income)
    ("Edge Case", 0),

    # Negative Case
    ("Negative Case", -450000)
]

for case_type, taxable_income in test_cases:
    print(f"\n{case_type}")
    print(f"Input → Taxable Income: ₹{taxable_income}")

    try:
        base_tax, cess, total_tax, rebate, slabs = compute_final_tax(taxable_income)

        print("Tax Breakdown →")
        for idx, (amount, rate, slab_tax) in enumerate(slabs, start=1):
            print(f"  Slab {idx}: ₹{amount} @ {int(rate*100)}% = ₹{slab_tax}")

        print("Summary →")
        print(f"  Base Tax: ₹{base_tax}")
        print(f"  Section 87A Rebate Applied: {'Yes' if rebate else 'No'}")
        print(f"  Health & Education Cess (4%): ₹{cess}")
        print(f"  Total Tax Payable: ₹{total_tax}")

    except Exception as error:
        print(f"Output → Error: {error}")

print("=" * 90)
