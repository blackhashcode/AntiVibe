# antivibe-problem: first-unique-char
#
# First Unique Character  (Python Fundamentals - Dictionaries & Sets)
#
# Return the first character in s that appears exactly once. If every
# character repeats (or s is empty), return an empty string.
#
# Examples:
#   first_unique_char('leetcode') -> 'l'
#   first_unique_char('loveleetcode') -> 'v'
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

def first_unique_char(s):
    count = {}

    for i in s:
        count[i] = count.get(i,0) + 1

    for i in count:
        if count[i] == 1:
            return i
    return ""
        
