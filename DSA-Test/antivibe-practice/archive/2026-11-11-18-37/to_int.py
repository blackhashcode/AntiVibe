# antivibe-problem: to-int
#
# Text to Number  (Python Fundamentals - Functions & Errors)
#
# Convert the string text to a whole number with int(). If text is not a valid
# whole number, return default instead (which is 0 unless the caller passes
# something else).
#
# Examples:
#   to_int('42') -> 42
#   to_int('abc', -1) -> -1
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

def to_int(text, default=0):
    try: 
        return int(text)
    except:
        return default
