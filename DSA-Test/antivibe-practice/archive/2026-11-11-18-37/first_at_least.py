# antivibe-problem: first-at-least
#
# First Element At Least X  (Data Structures & Algorithms - Binary Search)
#
# nums is sorted in ascending order and may contain repeated values. Return
# the index of the first element that is greater than or equal to target. If
# every element is smaller than target, return len(nums). Aim for O(log n).
#
# Examples:
#   first_at_least([1, 3, 5, 7], 5) -> 2
#   first_at_least([1, 3, 5, 7], 4) -> 2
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

def first_at_least(nums, target):
    left = 0 
    right = len(nums) - 1
    ans = len(nums)

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] >= target:
            ans = mid
            right = mid - 1
        else:
            left = mid + 1 

    return ans
