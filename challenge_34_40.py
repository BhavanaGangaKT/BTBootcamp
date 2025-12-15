# SkillAssure HandsOn Framework - SAHF
# Pattern Printing : Coding Challenges 34–40

n = int(input("Enter number of rows (N): "))

# ---------------- Challenge 34 ----------------
print("\nChallenge 34: Star Pattern")
for i in range(n):
    print("*****")

# ---------------- Challenge 33 ----------------
print("\nChallenge 33: Same Number Pattern")
for i in range(1, n + 1):
    print(str(i) * 5)

# ---------------- Challenge 34 (Number Pattern) ----------------
print("\nChallenge 34: Fixed Number Sequence Pattern")
for i in range(n):
    print("12345")

# ---------------- Challenge 35 ----------------
print("\nChallenge 35: Increasing Star Pattern")
for i in range(1, n + 1):
    print("*" * i)

# ---------------- Challenge 36 ----------------
print("\nChallenge 36: Increasing Number Pattern (Same Number)")
for i in range(1, n + 1):
    print(str(i) * i)

# ---------------- Challenge 37 ----------------
print("\nChallenge 37: Increasing Number Sequence Pattern")
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# ---------------- Challenge 38 ----------------
print("\nChallenge 38: Fibonacci Pattern")
a, b = 1, 1
count = 0
for i in range(1, n + 1):
    for j in range(i):
        print(a, end=" ")
        a, b = b, a + b
        count += 1
    print()

# ---------------- Challenge 39 ----------------
print("\nChallenge 39: Perfect Squares with Alternating Signs")
num = 1
for i in range(1, n + 1):
    for j in range(i):
        square = num * num
        if num % 2 == 0:
            square = -square
        print(square, end=" ")
        num += 1
    print()

# ---------------- Challenge 40 ----------------
print("\nChallenge 40: Factorial Pattern")
fact = 1
num = 1
for i in range(1, n + 1):
    for j in range(i):
        fact *= num
        print(fact, end=" ")
        num += 1
    print()
