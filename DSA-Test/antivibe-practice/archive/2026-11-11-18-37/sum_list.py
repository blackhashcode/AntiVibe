# antivibe-problem: sum-list
#
# Sum a List Recursively  (Python Fundamentals - Recursion)
#
# Return the sum of the numbers in nums, recursively - no loops and no sum().
#
# Examples:
#   sum_list([1, 2, 3]) -> 6
#   sum_list([]) -> 0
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

def sum_list(nums):
    if len(nums) == 0:
        return 0
    return nums[0] + sum_list(nums[1:])
