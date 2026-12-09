# antivibe-problem: pair-sum-sorted
#
# Pair Sum in a Sorted List  (Data Structures & Algorithms - Two Pointers)
#
# nums is sorted in ascending order. Return True if two numbers at different
# positions add up to target. Use two pointers - no set or dictionary - for
# O(n) time and O(1) extra memory.
#
# Examples:
#   pair_sum_sorted([1, 2, 4, 7], 9) -> True
#   pair_sum_sorted([1, 2, 3], 10) -> False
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

def pair_sum_sorted(nums, target):
    left , right = 0, len(nums)-1
    steps = []
    while left < right:
        total = nums[left] + nums[right]
        steps.append(total)
        if total == target:
            return True
        elif total < target:
            left = left + 1
        else:
            right = right - 1
    return False 
