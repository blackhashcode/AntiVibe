# antivibe-problem: sum-of-digits
#
# Sum of Digits  (Python Fundamentals - Loops)
#
# Return the sum of the digits of the whole number n (n is 0 or more). For
# example 123 gives 1 + 2 + 3 = 6. Use a while loop with % and // - do not
# convert n to a string.
#
# Examples:
#   sum_of_digits(123) -> 6
#   sum_of_digits(9) -> 9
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

def sum_of_digits(n):
    sum = 0 
    while n > 0:
        digit = n % 10
        n = n // 10
        sum = sum + digit

    return sum 
    
