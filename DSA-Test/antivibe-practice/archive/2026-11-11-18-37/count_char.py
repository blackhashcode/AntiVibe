# antivibe-problem: count-char
#
# Count a Character  (Python Fundamentals - Loops)
#
# Return how many times the character ch appears in the string s. Upper and
# lower case count as different characters.
#
# Examples:
#   count_char('banana', 'a') -> 3
#   count_char('hello', 'z') -> 0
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

def count_char(s, ch):

    count = 0

    for i in range(len(s)):
        if ch == s[i]:
            count = count + 1 

    return count 
