# antivibe-problem: missing-number
#
# Missing Number  (Data Structures & Algorithms - Complexity, Arrays & Hashing)
#
# nums contains n different numbers taken from the range 0 to n, so exactly
# one number of that range is missing. Return the missing number.
#
# Examples:
#   missing_number([3, 0, 1]) -> 2
#   missing_number([0, 1]) -> 2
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

def missing_number(nums):
    for i in range(len(nums)+1):
        if i not in nums:
            return i


