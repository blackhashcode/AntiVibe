# antivibe-problem: leap-year
#
# Leap Year  (Python Fundamentals - Making Decisions)
#
# Return True if the year is a leap year, otherwise False. A year is a leap
# year if it is divisible by 4 - except years divisible by 100, which are not
# leap years unless they are also divisible by 400.
#
# Examples:
#   is_leap_year(2024) -> True
#   is_leap_year(2023) -> False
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

def is_leap_year(year):
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False
