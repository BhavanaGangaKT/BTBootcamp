from decision_making.challenge6_even_odd import check_even_odd
from decision_making.challenge7_tax_check import check_tax
from decision_making.challenge8_largest_of_three import find_largest
from decision_making.challenge9_leap_year import is_leap_year
from decision_making.challenge10_report_card import student_report

print("=" * 75)

# ================= CHALLENGE 6 =================
print("Challenge 6: Even or Odd Check")

cases = [("Positive Case", 10), ("Negative Case", -7), ("Edge Case", 0)]
for case, num in cases:
    print(f"{case} → Input: {num} | Output: {check_even_odd(num)}")

print("=" * 75)

# ================= CHALLENGE 7 =================
print("Challenge 7: Salary Tax Check")

cases = [
    ("Positive Case", "Rahul", 450000),
    ("Edge Case", "Anita", 300000),
    ("Negative Case", "Ravi", -20000)
]

for case, name, salary in cases:
    print(f"{case} → Input: Name={name}, Salary={salary} | Output: {check_tax(name, salary)}")

print("=" * 75)

# ================= CHALLENGE 8 =================
print("Challenge 8: Largest of Three Numbers")

cases = [
    ("Positive Case", 10, 20, 30),
    ("Negative Case", -5, -10, -3),
    ("Edge Case", 5, 5, 5)
]

for case, a, b, c in cases:
    print(f"{case} → Input: {a}, {b}, {c} | Output: Largest={find_largest(a, b, c)}")

print("=" * 75)

# ================= CHALLENGE 9 =================
print("Challenge 9: Leap Year Check")

cases = [
    ("Positive Case", 2024),
    ("Negative Case", 2019),
    ("Edge Case", 2000)
]

for case, year in cases:
    print(f"{case} → Input: Year={year} | Output: Leap Year={is_leap_year(year)}")

print("=" * 75)

# ================= CHALLENGE 10 =================
print("Challenge 10: Student Report Card")

cases = [
    ("Positive Case", "Arjun", 70, 65, 60),
    ("Edge Case", "Meera", 35, 35, 35),
    ("Negative Case", "Rohit", 20, 25, 30)
]

for case, name, s1, s2, s3 in cases:
    total, avg, grade = student_report(name, s1, s2, s3)
    print(f"{case} → Input: Name={name}, Marks={s1},{s2},{s3} | "
          f"Output: Total={total}, Average={avg:.2f}, Class={grade}")

print("=" * 75)
