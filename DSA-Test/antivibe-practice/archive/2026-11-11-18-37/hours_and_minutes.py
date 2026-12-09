# antivibe-problem: hours-and-minutes
#
# Hours and Minutes  (Python Fundamentals - Values, Variables & Functions)
#
# Convert a number of minutes into whole hours and leftover minutes. Return
# the two numbers as a list: [hours, minutes].
#
# Examples:
#   hours_and_minutes(135) -> [2, 15]
#   hours_and_minutes(60) -> [1, 0]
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

def hours_and_minutes(total_minutes):
    return [int(total_minutes//60),total_minutes%60]
