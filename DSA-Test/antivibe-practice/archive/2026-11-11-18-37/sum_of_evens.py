# antivibe-problem: sum-of-evens
#
# Sum of the Evens  (Python Fundamentals - Loops)
#
# Return the sum of the even numbers from 1 to n inclusive. For example, for n
# = 6 that is 2 + 4 + 6 = 12.
#
# Examples:
#   sum_of_evens(6) -> 12
#   sum_of_evens(10) -> 30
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

def sum_of_evens(n):
    result = 0
    for i in range(2,n+1):
        if i % 2 == 0:
            result = result + i

    return result 


