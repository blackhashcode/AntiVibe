# antivibe-problem: reverse-recursive
#
# Reverse a String Recursively  (Python Fundamentals - Recursion)
#
# Return the string s reversed, using recursion - no loops, no slicing with a
# step, no reversed().
#
# Examples:
#   reverse_recursive('abc') -> 'cba'
#   reverse_recursive('hello') -> 'olleh'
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

def reverse_recursive(s):
    if len(s) == 0:
        return ''
    elif len(s) == 1:
        return s
    return reverse_recursive(s[1:]) + s[0]
