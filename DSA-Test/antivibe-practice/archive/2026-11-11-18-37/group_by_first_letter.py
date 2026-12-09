# antivibe-problem: group-by-first-letter
#
# Group by First Letter  (Python Fundamentals - Dictionaries & Sets)
#
# words is a list of non-empty lower-case words. Return a dictionary that maps
# each first letter to the list of words starting with it, keeping the words
# in their original order.
#
# Examples:
#   group_by_first_letter(['apple', 'banana', 'avocado']) -> {'a': ['apple', 'avocado'], 'b': ['banana']}
#   group_by_first_letter(['cat']) -> {'c': ['cat']}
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

def group_by_first_letter(words):

    by_initial = {}

    for name in words:
        key = name[0]
        if key not in by_initial:
            by_initial[key] = []
        by_initial[key].append(name)

    return by_initial 
