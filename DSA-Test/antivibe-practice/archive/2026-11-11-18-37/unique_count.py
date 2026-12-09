# antivibe-problem: unique-count
#
# Count the Different Values  (Python Fundamentals - Dictionaries & Sets)
#
# Return how many different values the list nums contains.
#
# Examples:
#   unique_count([1, 1, 2, 3, 3]) -> 3
#   unique_count([2, 2, 2]) -> 1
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

def unique_count(nums):
    count = {}

    for i in nums:
        count[i] = count.get(i,0) + 1

    return len(count)
