# antivibe-problem: capitalize-words
#
# Capitalise Each Word  (Python Fundamentals - Strings)
#
# Return s with the first letter of every word in upper case and the rest of
# each word unchanged. Words are separated by single spaces. Do not use the
# built-in title() or capitalize() methods.
#
# Examples:
#   capitalize_words('hello world') -> 'Hello World'
#   capitalize_words('python is fun') -> 'Python Is Fun'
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

def capitalize_words(s):
    new_str = ""
    new_list = []
    for word in s.split():
        new_list.append(word[0].upper() +  word[1:])
    return " ".join(new_list)
        
    
        
