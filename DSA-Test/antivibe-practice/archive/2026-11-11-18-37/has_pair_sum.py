# antivibe-problem: has-pair-sum
#
# Pair With Sum  (Data Structures & Algorithms - Complexity, Arrays & Hashing)
#
# Return True if two numbers at different positions in nums add up to target,
# and False otherwise. First think of the brute-force solution and its
# complexity - then aim for O(n).
#
# Examples:
#   has_pair_sum([1, 4, 6], 10) -> True
#   has_pair_sum([1, 2, 3], 7) -> False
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

def has_pair_sum(nums, target):
    seen = set()
    for i in nums:
        comp = target - i
        if comp in seen:
            return True
        seen.add(i)
    return False

