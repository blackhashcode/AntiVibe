# antivibe-problem: average
#
# Average  (Python Fundamentals - Lists)
#
# Return the average (mean) of the numbers in nums. If the list is empty,
# return 0.
#
# Examples:
#   average([1, 2, 3]) -> 2.0
#   average([1, 2]) -> 1.5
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

def average(nums):
    sum = 0 
    count = len(nums)

    if nums == []:
        return 0

    for i in range(len(nums)):
        sum = sum + nums[i]

    avg = float (sum/count)

    return avg 


