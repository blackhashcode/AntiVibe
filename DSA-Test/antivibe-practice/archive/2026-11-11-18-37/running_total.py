# antivibe-problem: running-total
#
# Running Total  (Python Fundamentals - Lists)
#
# Return a new list in which each position holds the sum of all the numbers up
# to and including that position in nums. Do not change nums itself.
#
# Examples:
#   running_total([1, 2, 3]) -> [1, 3, 6]
#   running_total([2, 2, 2, 2]) -> [2, 4, 6, 8]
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

def running_total(nums):
    new_list  = []
    sum = 0
    for i in range(len(nums)):
        sum = sum + nums[i]
        new_list.append(sum)
    return new_list


