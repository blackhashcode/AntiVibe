# antivibe-problem: safe-divide
#
# Safe Divide  (Python Fundamentals - Functions & Errors)
#
# Return a divided by b. If b is zero, raise a ValueError instead of letting
# Python's own ZeroDivisionError happen.
#
# Examples:
#   safe_divide(10, 2) -> 5.0
#   safe_divide(1, 0) -> raises ValueError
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

def safe_divide(a, b):
    if b == 0:
        raise ValueError
    else:
        c = a / b
        return c 
