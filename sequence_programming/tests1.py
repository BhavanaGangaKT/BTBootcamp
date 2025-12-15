from sequence_programming.challenge1_sum_avg import sum_and_average
from sequence_programming.challenge2_simple_interest import calculate_simple_interest
from sequence_programming.challenge3_discount import calculate_discount
from sequence_programming.challenge4_swap import swap_numbers
from sequence_programming.challenge5_farmer_problem import farmer_sales

print("=" * 70)

# ================= CHALLENGE 1 =================
print("Challenge 1: Sum and Average of Two Numbers")

cases = [
    ("Positive Case", 10, 20),
    ("Negative Case", -10, 10),
    ("Edge Case", 0, 0)
]

for case, a, b in cases:
    total, avg = sum_and_average(a, b)
    print(f"{case} → Input: a={a}, b={b} | Output: Sum={total}, Average={avg}")

print("=" * 70)

# ================= CHALLENGE 2 =================
print("Challenge 2: Simple Interest Calculation")

cases = [
    ("Positive Case", 1000, 5, 2),
    ("Edge Case", 0, 5, 2),
    ("Negative Case", -1000, 5, 2)
]

for case, p, r, t in cases:
    si = calculate_simple_interest(p, r, t)
    print(f"{case} → Input: P={p}, R={r}, T={t} | Output: SI={si}")

print("=" * 70)

# ================= CHALLENGE 3 =================
print("Challenge 3: Discount Calculation")

cases = [
    ("Positive Case", 1000, 10),
    ("Edge Case", 1000, 0),
    ("Edge Case", 0, 10)
]

for case, amount, discount in cases:
    disc, final = calculate_discount(amount, discount)
    print(f"{case} → Input: Amount={amount}, Discount={discount}% | "
          f"Output: Discount={disc}, Final Amount={final}")

print("=" * 70)

# ================= CHALLENGE 4 =================
print("Challenge 4: Swap Two Numbers")

cases = [
    ("Positive Case", 5, 10),
    ("Negative Case", -1, -2),
    ("Edge Case", 0, 0)
]

for case, a, b in cases:
    x, y = swap_numbers(a, b)
    print(f"{case} → Input: a={a}, b={b} | Output: a={x}, b={y}")

print("=" * 70)

# ================= CHALLENGE 5 =================
print("Challenge 5: Farmer Problem")

total_sales, chemical_free_sales = farmer_sales()

print("Positive Case → Normal land and yield values")
print(f"Input: 80 acres divided into 5 segments")
print(f"Output: Total Sales = Rs. {total_sales}")
print(f"Output: Chemical-Free Sales (after 11 months) = Rs. {chemical_free_sales}")

print("=" * 70)
