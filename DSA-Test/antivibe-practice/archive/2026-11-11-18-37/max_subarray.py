# antivibe-problem: max-subarray
#
# Maximum Subarray  (Data Structures & Algorithms - From Recursion to Dynamic Programming)
#
# Given a non-empty list of integers nums, find the contiguous run of elements
# (at least one) with the largest sum, and return that sum.
#
# Examples:
#   max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) -> 6
#   max_subarray([5, 4, -1, 7, 8]) -> 23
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

def max_subarray(nums):
    # Initialize both the running current sum and the global max with the first element
    current_sum = nums[0]
    max_so_far = nums[0]
    
    # Loop through the rest of the elements starting from index 1
    for num in nums[1:]:
        # Choose whether to extend the previous subarray or start fresh from 'num'
        current_sum = max(num, current_sum + num)
        
        # Update the global maximum if our new running sum is higher
        max_so_far = max(max_so_far, current_sum)
        
    return max_so_far
