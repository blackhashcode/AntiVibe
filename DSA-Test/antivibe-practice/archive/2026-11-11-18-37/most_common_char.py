# antivibe-problem: most-common-char
#
# Most Common Character  (Python Fundamentals - Dictionaries & Sets)
#
# Return the character that appears most often in s. If several characters
# share the highest count, return the one that appears first in s. Return an
# empty string for an empty s.
#
# Examples:
#   most_common_char('hello') -> 'l'
#   most_common_char('aabb') -> 'a'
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

def most_common_char(s):

    if not s:
        return ""



    count = {}
    for i in s:
        count[i] = count.get(i,0) + 1

    chr = ""
    max_count = 0

    
    for i in count:
        if count[i] > max_count:
            max_count = count[i]
            chr = i

    return chr
