# antivibe-problem: power
#
# Power  (Python Fundamentals - Recursion)
#
# Return base raised to the power exp, where exp is a whole number 0 or
# greater. Write it recursively, without ** or pow().
#
# Examples:
#   power(2, 10) -> 1024
#   power(3, 2) -> 9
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

def power(base, exp):
    if exp == 0:
        return 1
    elif exp == 1:
        return base
    else:
        return base * power(base, exp-1)
