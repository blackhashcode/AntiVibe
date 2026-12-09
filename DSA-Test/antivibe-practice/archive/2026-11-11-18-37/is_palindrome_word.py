# antivibe-problem: is-palindrome-word
#
# Palindrome Word  (Python Fundamentals - Strings)
#
# Return True if word reads the same forwards and backwards, treating upper
# and lower case as the same, and False otherwise. An empty string counts as a
# palindrome.
#
# Examples:
#   is_palindrome_word('racecar') -> True
#   is_palindrome_word('hello') -> False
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

def is_palindrome_word(word):

    word = word.lower()

    return word == word[::-1]


    
