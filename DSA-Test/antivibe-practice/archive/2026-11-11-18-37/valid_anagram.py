# antivibe-problem: valid-anagram
#
# Valid Anagram  (Python Fundamentals - Dictionaries & Sets)
#
# Return True if t is an anagram of s - that is, t uses exactly the same
# characters as s, the same number of times each, in any order. Otherwise
# return False.
#
# Examples:
#   is_anagram('anagram', 'nagaram') -> True
#   is_anagram('rat', 'car') -> False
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

def is_anagram(s, t):
    count_s = {}
    count_t = {}

    for i in s:
        count_s[i] = count_s.get(i,0) + 1
    for i in t:
        count_t[i] = count_t.get(i,0) + 1

    return count_t == count_s
 