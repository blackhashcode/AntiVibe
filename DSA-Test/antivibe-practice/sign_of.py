# antivibe-problem: sign-of
#
# Sign of a Number  (Python Fundamentals - Making Decisions)
#
# Return the string "positive" if n is greater than zero, "negative" if it is
# less than zero, and "zero" if it is exactly zero.
#
# Examples:
#   sign_of(5) -> 'positive'
#   sign_of(-2) -> 'negative'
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

def sign_of(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"
