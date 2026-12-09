# antivibe-problem: binary-search
#
# Binary Search  (Data Structures & Algorithms - Binary Search)
#
# nums is a list of distinct integers sorted in ascending order. Return the
# index of target in nums, or -1 if it is not there. Aim for O(log n) time -
# do not just scan the whole list.
#
# Examples:
#   binary_search([-1, 0, 3, 5, 9, 12], 9) -> 4
#   binary_search([-1, 0, 3, 5, 9, 12], 2) -> -1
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

def binary_search(nums, target):
    left = 0
    right = len(nums)-1

    while left <= right:
        mid = (left + right) // 2
        if target == nums[mid]:
            return mid
        elif target < nums[mid]:
            right = mid - 1
        else:
            left = mid + 1
    return -1

    