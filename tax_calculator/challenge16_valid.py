# ============================================================
# Coding Challenge 16: Input Validation Rules
# SkillAssure HandsOn Framework (SAHF)
# ============================================================

MAX_SALARY = 10_000_000  # ₹1,00,00,000


def validate_name():
    while True:
        name = input("Enter Employee Name: ").strip()

        if not name:
            print("❌ Error: Name cannot be empty.")
        elif not name.replace(" ", "").isalpha():
            print("❌ Error: Name must contain alphabets only.")
        elif len(name) > 50:
            print("❌ Error: Name cannot exceed 50 characters.")
        else:
            return name


def validate_emp_id():
    while True:
        emp_id = input("Enter Employee ID: ").strip()

        if not emp_id.isalnum():
            print("❌ Error: EmpID must be alphanumeric.")
        elif not (5 <= len(emp_id) <= 10):
            print("❌ Error: EmpID must be 5–10 characters long.")
        else:
            return emp_id


def validate_salary(prompt, allow_zero=False):
    while True:
        try:
            value = float(input(prompt))

            if value < 0 or (value == 0 and not allow_zero):
                print("❌ Error: Value must be positive.")
            elif value > MAX_SALARY:
                print("❌ Error: Value exceeds maximum allowed limit.")
            else:
                return value
        except ValueError:
            print("❌ Error: Please enter a numeric value.")


def validate_bonus_percentage():
    while True:
        try:
            bonus = float(input("Enter Bonus Percentage: "))

            if not (0 <= bonus <= 100):
                print("❌ Error: Bonus percentage must be between 0 and 100.")
            else:
                return bonus
        except ValueError:
            print("❌ Error: Please enter a numeric value.")


def main():
    print("\n=== Coding Challenge 16: Input Validation ===\n")

    # Employee Details
    name = validate_name()
    emp_id = validate_emp_id()

    # Salary Inputs
    basic_salary = validate_salary("Enter Basic Monthly Salary: ")
    special_allowance = validate_salary(
        "Enter Special Allowances (Monthly): ", allow_zero=True
    )
    bonus_percentage = validate_bonus_percentage()

    # Derived Calculations
    gross_monthly_salary = basic_salary + special_allowance

    if gross_monthly_salary <= 0:
        print("❌ Error: Gross Monthly Salary must be greater than zero.")
        return

    annual_gross_salary = gross_monthly_salary * 12

    if annual_gross_salary > 50_000_000:
        print("❌ Error: Annual Gross Salary is unrealistically high.")
        return

    # ===================== OUTPUT =====================
    print("\n✅ All inputs validated successfully!\n")
    print("Employee Details Summary")
    print("-" * 40)
    print(f"Name                 : {name}")
    print(f"EmpID                : {emp_id}")
    print(f"Basic Salary         : ₹{basic_salary:,}")
    print(f"Special Allowances   : ₹{special_allowance:,}")
    print(f"Bonus Percentage     : {bonus_percentage}%")
    print(f"Gross Monthly Salary : ₹{gross_monthly_salary:,}")
    print(f"Annual Gross Salary  : ₹{annual_gross_salary:,}")
    print("-" * 40)


# -------------------- PROGRAM START --------------------
main()
