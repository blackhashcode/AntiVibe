# antivibe-problem: merge-sorted-lists
#
# Merge Two Sorted Lists  (Data Structures & Algorithms - Two Pointers)
#
# a and b are lists of integers, each already sorted in ascending order.
# Return a new sorted list containing every element of both. Try to do it in a
# single pass, without calling sort() or sorted().
#
# Examples:
#   merge_sorted([1, 3, 5], [2, 4, 6]) -> [1, 2, 3, 4, 5, 6]
#   merge_sorted([1, 1, 2], [1, 3]) -> [1, 1, 1, 2, 3]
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

def merge_sorted(a, b):

    i = 0 
    j = 0
    new_list = []


    while  i < len(a) and j < len(b):

        if a[i] <= b[j]:
            new_list.append(a[i])
            i = i + 1
        else:
            new_list.append(b[j])
            j = j + 1

    while i < len(a):
        new_list.append(a[i])
        i = i + 1

    while j < len(b):
        new_list.append(b[j])
        j = j + 1

    
    return new_list
