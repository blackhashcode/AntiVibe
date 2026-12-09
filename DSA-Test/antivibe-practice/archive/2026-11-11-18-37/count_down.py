# antivibe-problem: count-down
#
# Debug: Count Down  (Python Fundamentals - Recursion)
#
# count_down(n) should return the list [n, n - 1, ..., 1, 0]. Instead most
# calls crash with a RecursionError. Find the bug and fix it.
#
# Examples:
#   count_down(3) -> [3, 2, 1, 0]
#   count_down(1) -> [1, 0]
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

def count_down(n):
    if n == 0:
        return [0]
    return [n] + count_down(n-1)
