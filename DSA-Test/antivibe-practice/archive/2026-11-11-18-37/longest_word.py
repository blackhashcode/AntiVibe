# antivibe-problem: longest-word
#
# Longest Word  (Python Fundamentals - Strings)
#
# Return the longest word in the sentence s. If several words share the
# longest length, return the first of them. If there are no words, return an
# empty string.
#
# Examples:
#   longest_word('the quick brown fox') -> 'quick'
#   longest_word('a bb cc') -> 'bb'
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

def longest_word(s):
    s = s.split()
    if not s:
        return ''
    large = s[0]
    for i in s:
        if len(large) < len(i) :
            large = i
    return large
        
