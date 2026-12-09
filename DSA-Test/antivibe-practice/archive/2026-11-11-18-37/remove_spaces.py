# antivibe-problem: remove-spaces
#
# Debug: Remove the Spaces  (Python Fundamentals - Strings)
#
# This function should return s with every space removed. It runs without
# errors but never removes anything. Find out why and fix it.
#
# Examples:
#   remove_spaces('a b c') -> 'abc'
#   remove_spaces('hello world') -> 'helloworld'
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

def remove_spaces(s):
    s = s.split()
    s = "".join(s)

    return s 
