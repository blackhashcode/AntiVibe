# antivibe-problem: factorial
#
# Factorial  (Python Fundamentals - Recursion)
#
# Return n factorial: the product of all whole numbers from 1 to n. By
# definition the factorial of 0 is 1. Write it recursively.
#
# Examples:
#   factorial(5) -> 120
#   factorial(3) -> 6
#
# Plan - before any code, write the steps in plain words:
#   1.
#   2.
#   3.
# If you cannot write the plan, solve example 1 by hand first and note
# what you did. Still stuck? Re-read the lesson, then ask for hint 1.
#
# Write your solution below. No AI, no copy-paste - that is the point.
#   Antivibe: Check My Solution  (Ctrl+Alt+T)    run the tests
#   Antivibe: Get Hint           (Ctrl+Shift+H)  reveal the next hint

def factorial(n):
    if n == 0:
        return 1
    elif n == 1:
        return 1
    else:
        return n * factorial(n-1)
