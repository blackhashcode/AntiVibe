# antivibe-problem: count-words
#
# Count the Words  (Python Fundamentals - Strings)
#
# Return the number of words in s. Words are separated by one or more spaces,
# and there may be extra spaces at the start or end.
#
# Examples:
#   count_words('hello world') -> 2
#   count_words('  lots   of   space  ') -> 3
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

def count_words(s):
    s = s.split()
    return len(s)
