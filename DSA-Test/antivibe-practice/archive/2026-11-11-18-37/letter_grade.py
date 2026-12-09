# antivibe-problem: letter-grade
#
# Letter Grade  (Python Fundamentals - Making Decisions)
#
# Convert a score from 0 to 100 into a letter grade: 90 or more is "A", 80 or
# more is "B", 70 or more is "C", 60 or more is "D", and anything lower is
# "F".
#
# Examples:
#   letter_grade(95) -> 'A'
#   letter_grade(72) -> 'C'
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

def letter_grade(score):
    if score >= 90:
        return 'A'
    elif score < 90 and score >= 80:
        return 'B'
    elif score < 80 and score >= 70:
        return 'C'
    elif score < 70 and score >= 60:
        return 'D'
    else:
        return 'F'
