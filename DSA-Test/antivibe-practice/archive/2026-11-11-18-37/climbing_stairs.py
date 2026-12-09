# antivibe-problem: climbing-stairs
#
# Climbing Stairs  (Data Structures & Algorithms - From Recursion to Dynamic Programming)
#
# You are climbing a staircase with n steps (n >= 1). Each move you can go up
# 1 step or 2 steps. Return the number of distinct ways to reach the top.
#
# Examples:
#   climb_stairs(2) -> 2
#   climb_stairs(3) -> 3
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

def climb_stairs(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
        
    a = 1  # ways for 1 step
    b = 2  # ways for 2 steps
    
    for _ in range(3, n + 1):
        next_ways = a + b
        a = b
        b = next_ways
        
    return b