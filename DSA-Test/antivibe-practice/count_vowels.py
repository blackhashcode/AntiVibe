# antivibe-problem: count-vowels
#
# Count the Vowels  (Python Fundamentals - Loops)
#
# Return how many vowels (a, e, i, o, u) the string s contains. Upper-case and
# lower-case vowels both count.
#
# Examples:
#   count_vowels('hello') -> 2
#   count_vowels('sky') -> 0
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

def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count
