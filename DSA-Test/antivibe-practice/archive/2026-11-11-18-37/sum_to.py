# antivibe-problem: sum-to
#
# Sum to N  (Python Fundamentals - Loops)
#
# Return the sum of all whole numbers from 1 to n inclusive. For n = 0 the sum
# is 0. Use a loop.
#
# Examples:
#   sum_to(5) -> 15
#   sum_to(1) -> 1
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

def sum_to(n):
    result = 0
    for i in range(1,n+1):
        result = result + i
    return result 

    
