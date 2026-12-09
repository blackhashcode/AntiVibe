# antivibe-problem: valid-parentheses
#
# Valid Parentheses  (Data Structures & Algorithms - Stacks in Action)
#
# s contains only the characters ( ) [ ] { }. Return True if every opening
# bracket is closed by the same type of bracket and in the correct order,
# otherwise False. An empty string is valid.
#
# Examples:
#   is_valid('()[]{}') -> True
#   is_valid('(]') -> False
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

def is_valid(s):
    new_list = []
    paren = {")" : "(" , "}" : "{" , "]" : "["}

    for i in s:
        if i in paren:
            top = new_list.pop() if new_list else '#'

            if paren[i] != top:
                return False 
        else:
            new_list.append(i)

    return not new_list



        



