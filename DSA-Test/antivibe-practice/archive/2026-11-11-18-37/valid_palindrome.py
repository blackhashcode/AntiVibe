# antivibe-problem: valid-palindrome
#
# Valid Palindrome  (Python Fundamentals - Strings)
#
# Return True if s reads the same forwards and backwards once you ignore
# upper/lower case and skip every character that is not a letter or a digit.
# Otherwise return False. An empty string counts as a palindrome.
#
# Examples:
#   is_palindrome('A man, a plan, a canal: Panama') -> True
#   is_palindrome('race a car') -> False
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

def is_palindrome(s):
    s = s.lower()
    new_str = ""

    for chr in s:
        if chr.isalnum():
            new_str = new_str + chr

    return new_str == new_str[::-1]



