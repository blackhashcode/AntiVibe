# antivibe-problem: char-count
#
# Character Count  (Python Fundamentals - Dictionaries & Sets)
#
# Return a dictionary that maps each character in s to the number of times it
# appears. Upper and lower case are different characters, and spaces count
# too.
#
# Examples:
#   char_count('hello') -> {'h': 1, 'e': 1, 'l': 2, 'o': 1}
#   char_count('aaa') -> {'a': 3}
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

def char_count(s):
    count = {}
    for i in s:
        count[i] = count.get(i,0) + 1
    return count  
