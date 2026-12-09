# antivibe-problem: two-sum
#
# Two Sum  (Data Structures & Algorithms - Complexity, Arrays & Hashing)
#
# Given a list of integers nums and an integer target, return the indices of
# the two numbers that add up to target. Exactly one pair works, and you may
# not use the same element twice. The two indices can be in any order.
#
# Examples:
#   two_sum([2, 7, 11, 15], 9) -> [0, 1]
#   two_sum([3, 2, 4], 6) -> [1, 2]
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

def two_sum(nums, target):
    for i in range (len(nums)):
        for j in range (i+1,len(nums)):
            if nums[i] + nums[j] == target:
                return [i , j]
