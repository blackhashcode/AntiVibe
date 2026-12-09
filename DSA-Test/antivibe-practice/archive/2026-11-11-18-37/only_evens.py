# antivibe-problem: only-evens
#
# Keep the Evens  (Python Fundamentals - Lists)
#
# Return a new list containing only the even numbers from nums, in their
# original order.
#
# Examples:
#   only_evens([1, 2, 3, 4]) -> [2, 4]
#   only_evens([0, -2, 5]) -> [0, -2]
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

def only_evens(nums):
    even = []
    for i in range(len(nums)):
        if nums[i] % 2 == 0:
            temp = nums[i]
            even.append(temp)

    return even 
            
 