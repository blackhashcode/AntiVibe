# antivibe-problem: index-of
#
# Index Of  (Python Fundamentals - Lists)
#
# Return the index of the first occurrence of target in nums, or -1 if target
# is not in the list. Do not use the list's built-in index() method.
#
# Examples:
#   index_of([5, 3, 7], 7) -> 2
#   index_of([5, 3, 7], 4) -> -1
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

def index_of(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1
