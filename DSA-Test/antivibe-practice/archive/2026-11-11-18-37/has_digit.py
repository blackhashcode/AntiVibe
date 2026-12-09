# antivibe-problem: has-digit
#
# Debug: Has a Digit  (Python Fundamentals - Loops)
#
# This function should return True if the string s contains at least one digit
# (0-9) and False otherwise. `ch.isdigit()` is True when the character ch is a
# digit. Some tests pass, some fail. Trace a failing case by hand, find the
# bug, and fix it.
#
# Examples:
#   has_digit('abc1') -> True
#   has_digit('') -> False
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

def has_digit(s):
    for ch in s:
        if ch.isdigit():
            return True
    return False 
