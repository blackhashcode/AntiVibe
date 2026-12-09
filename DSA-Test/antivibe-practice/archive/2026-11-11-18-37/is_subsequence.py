# antivibe-problem: is-subsequence
#
# Is Subsequence  (Data Structures & Algorithms - Two Pointers)
#
# Return True if s is a subsequence of t: you can get s by deleting zero or
# more characters from t without changing the order of the rest. For example
# "ace" is a subsequence of "abcde", but "aec" is not.
#
# Examples:
#   is_subsequence('abc', 'ahbgdc') -> True
#   is_subsequence('axc', 'ahbgdc') -> False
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

def is_subsequence(s, t):
    i = 0 
    j = 0 

    count = 0

    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            count = count + 1
            i = i + 1
        j = j + 1

    return count == len(s)
         
        
