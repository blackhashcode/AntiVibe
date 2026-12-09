# antivibe-problem: remove-adjacent-duplicates
#
# Remove Adjacent Duplicates  (Data Structures & Algorithms - Stacks in Action)
#
# Repeatedly remove pairs of equal letters that sit next to each other until
# none are left, and return what remains. For example "abbaca": removing "bb"
# gives "aaca", then removing "aa" gives "ca".
#
# Examples:
#   remove_adjacent_duplicates('abbaca') -> 'ca'
#   remove_adjacent_duplicates('azxxzy') -> 'ay'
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

def remove_adjacent_duplicates(s):
    stack = []

    for ch in s:
        if stack and stack[-1] == ch:
            stack.pop()
        else:
            stack.append(ch)

    return "".join(stack) 
        

