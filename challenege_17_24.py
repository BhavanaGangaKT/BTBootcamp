# ============================================================
# Coding Challenges 17–24: Loops and Iterations (Series)
# ============================================================

def print_series(challenge_no, description, series):
    print("\n" + "-" * 60)
    print(f"Challenge {challenge_no}: {description}")
    print("Output →", series)


# ---------------- Challenge 17 ----------------
# Series: 1, 2, 3, 4, 5, 6 … N
def series_17(n):
    return list(range(1, n + 1))


# ---------------- Challenge 18 ----------------
# Series: 1, 3, 5, 7, 9 … N (Odd numbers)
def series_18(n):
    return [2 * i + 1 for i in range(n)]


# ---------------- Challenge 19 ----------------
# Series: 4, 16, 36, 64 … N (Squares of even numbers)
def series_19(n):
    return [(2 * i) ** 2 for i in range(1, n + 1)]


# ---------------- Challenge 20 ----------------
# Series: 1, 2, 4, 7, 11, 16, 22 … N
def series_20(n):
    series = [1]
    diff = 1
    for _ in range(1, n):
        diff += 1
        series.append(series[-1] + diff)
    return series


# ---------------- Challenge 21 ----------------
# Series: 1, 4, 9, 25, 36, 49, 81 … N (Squares, skipping some)
def series_21(n):
    return [(i ** 2) for i in range(1, n + 1)]


# ---------------- Challenge 22 ----------------
# Series: 1, 4, 7, 12, 23 … N
def series_22(n):
    series = [1]
    diff = 3

    for i in range(1, n):
        series.append(series[-1] + diff)
        diff += i * 2

    return series

# ---------------- Challenge 23 ----------------
# Series: 1, 5, 9, 13, 21, 25, 29, 37, 41 … N
def series_23(n):
    series = [1]
    increment = 4
    for i in range(1, n):
        series.append(series[-1] + increment)
        increment = 4 if i % 2 == 0 else 8
    return series


# ---------------- Challenge 24 ----------------
# Series: 1, 1, 2, 3, 5, 8, 13, 21 … N (Fibonacci)
def series_24(n):
    if n <= 1:
        return [1]
    series = [1, 1]
    for _ in range(2, n):
        series.append(series[-1] + series[-2])
    return series


# ===================== MAIN EXECUTION =====================
N = 8  # Number of terms

print(f"\nSeries Generation using Loops | N = {N}")

print_series(17, "1, 2, 3, 4, 5, 6 … N", series_17(N))
print_series(18, "1, 3, 5, 7, 9 … N", series_18(N))
print_series(19, "4, 16, 36, 64 … N", series_19(N))
print_series(20, "1, 2, 4, 7, 11, 16, 22 … N", series_20(N))
print_series(21, "1, 4, 9, 25, 36, 49, 81 … N", series_21(N))
print_series(22, "1, 4, 7, 12, 23 … N", series_22(N))
print_series(23, "1, 5, 9, 13, 21, 25, 29, 37, 41 … N", series_23(N))
print_series(24, "1, 1, 2, 3, 5, 8, 13, 21 … N", series_24(N))
