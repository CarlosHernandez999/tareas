Name: Carlos Antonio Hernández López
Matriculation: 2530271
Group: IM 1-3 

# ------------------------------------------------------------
# EXECUTIVE SUMMARY
# The Fibonacci series is a sequence where each term is the sum
# of the two previous ones, starting with 0 and 1. Calculating
# "up to n terms" means generating the first n values of this
# sequence. This program reads n from the user, validates it,
# and prints the first n Fibonacci numbers in order.
#
# ------------------------------------------------------------
# PROBLEM: Fibonacci series generator
# Description: Program that reads an integer n and prints the
# first n terms of the Fibonacci series starting at 0 and 1.
#
# Inputs:
# - n (int; number of terms to generate)
#
# Outputs:
# - "Fibonacci series:" followed by the n terms
#
# Validations:
# - n must be an integer
# - n must be >= 1
# - Optional limit: n <= 50
#
# Test cases:
# 1) Normal: n = 7 → expected: 0 1 1 2 3 5 8
# 2) Border: n = 1 → expected: 0
# 3) Error: n = "abc" or n = -3 → expected: "Error: invalid input"
#
# Optional diagrams/tables:
# Flowchart description (text):
# Start → Read n → Validate n → If invalid, print error →
# Else generate Fibonacci with loop → Print series → End
#
# Table of test cases description (text):
# Columns: Case type | Input | Expected output
# ------------------------------------------------------------


# ------------------------------
# PROGRAM STARTS HERE
# ------------------------------

# Read user input
user_input = input("Number of terms: ")

# Validate input: must convert to int
try:
    terms_count = int(user_input)
except ValueError:
    print("Error: invalid input")
    exit()

# Additional validations
if terms_count < 1 or terms_count > 50:
    print("Error: invalid input")
    exit()

# Generate Fibonacci series
fibonacci_series = []

if terms_count >= 1:
    fibonacci_series.append(0)
if terms_count >= 2:
    fibonacci_series.append(1)

current_term = 0
next_term = 1

for _ in range(terms_count - 2):
    new_term = current_term + next_term
    fibonacci_series.append(new_term)
    current_term = next_term
    next_term = new_term

# Output result
print("Fibonacci series:", " ".join(str(num) for num in fibonacci_series))


# ------------------------------------------------------------
# CONCLUSIONS
# Using a loop simplifies the generation of Fibonacci numbers,
# making the algorithm scalable and efficient. Handling the
# special cases n = 1 and n = 2 ensures correctness for all
# valid inputs. This logic can be reused for mathematical
# sequences, iterative algorithms, or dynamic programming tasks.
#
# ------------------------------------------------------------
# REFERENCES
# 1. "Fibonacci Number -- from Wolfram MathWorld"
# 2. "The Fibonacci Sequence: Nature’s Code", Khan Academy
# 3. Cormen, Leiserson, Rivest — Introduction to Algorithms
# ------------------------------------------------------------
