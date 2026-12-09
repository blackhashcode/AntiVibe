# antivibe-problem: largest-number
#
# Largest Number  (Python Fundamentals - Lists)
#
# Return the largest number in the non-empty list nums. Do not use the
# built-in max() - write the loop yourself.
#
# Examples:
#   largest([3, 1, 4, 1, 5]) -> 5
#   largest([-3, -1, -2]) -> -1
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

def largest(nums):
    large = nums[0]

    for i in range(len(nums)):
        if large < nums[i]:
            large = nums[i]

    return large 
