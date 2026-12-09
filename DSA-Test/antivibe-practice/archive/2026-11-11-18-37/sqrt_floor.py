# antivibe-problem: sqrt-floor
#
# Whole Square Root  (Data Structures & Algorithms - Binary Search)
#
# Return the largest whole number r with r * r <= n, for a whole number n of 0
# or more. Use binary search over the possible answers - do not use ** 0.5,
# math.sqrt or a loop that tries every number.
#
# Examples:
#   sqrt_floor(16) -> 4
#   sqrt_floor(17) -> 4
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

def sqrt_floor(n):
    left = 0
    right = n
    ans = 0

    while left <= right:
        mid = (left + right) // 2

        if mid * mid <= n:
            ans = mid 
            left = mid + 1
        else:
            right = mid - 1
    return ans 