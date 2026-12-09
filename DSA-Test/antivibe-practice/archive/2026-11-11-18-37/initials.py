# antivibe-problem: initials
#
# Initials  (Python Fundamentals - Strings)
#
# Return the initials of a name: the first letter of each word, in upper case,
# joined together with nothing in between. An empty name gives an empty
# string.
#
# Examples:
#   initials('Ada Lovelace') -> 'AL'
#   initials('grace brewster hopper') -> 'GBH'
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

def initials(name):
    new_str = ''
    for word in name.split():
        new_str = new_str + word[0].upper()
    return new_str

