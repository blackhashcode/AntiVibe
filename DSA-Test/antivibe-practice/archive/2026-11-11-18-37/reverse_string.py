# antivibe-problem: reverse-string
#
# Reverse a String  (Python Fundamentals - Loops)
#
# Return the characters of the string s in reverse order. For practice, try to
# do it without slicing (s[::-1]) or reversed().
#
# Examples:
#   reverse_string('hello') -> 'olleh'
#   reverse_string('ab') -> 'ba'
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

def reverse_string(s):
    result = ""

    for ch in range(len(s)-1,-1,-1):
        result = result + s[ch]

    return result



 
        
