# antivibe-problem: without-negatives
#
# Debug: Remove the Negatives  (Python Fundamentals - Lists)
#
# This function should return a list with all the negative numbers left out,
# in the original order, without changing the list it was given. It looks
# reasonable but gets several tests wrong. Trace without_negatives([-1, -2,
# 3]) by hand, find out why, and fix it.
#
# Examples:
#   without_negatives([-1, -2, 3]) -> [3]
#   without_negatives([1, -5, -6, 2]) -> [1, 2]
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

def without_negatives(nums):
    new_list = []
    for n in range(len(nums)):
        if nums[n] > 0:
            new_list.append(nums[n])
    return new_list
