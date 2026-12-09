# antivibe-problem: contains-duplicate
#
# Contains Duplicate  (Python Fundamentals - Dictionaries & Sets)
#
# Return True if any value appears at least twice in the list nums, and False
# if every element is distinct.
#
# Examples:
#   contains_duplicate([1, 2, 3, 1]) -> True
#   contains_duplicate([1, 2, 3, 4]) -> False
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

def contains_duplicate(nums):
    count = {}

    for i in nums:
        count[i] = count.get(i,0) + 1

    for i in count:
        if count[i] > 1:
            return True
    return False
