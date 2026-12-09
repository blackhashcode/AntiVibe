# antivibe-problem: fizz-buzz
#
# Fizz Buzz  (Python Fundamentals - Lists)
#
# Return a list of strings for the numbers 1 to n (inclusive). For multiples
# of 3 use "Fizz", for multiples of 5 use "Buzz", for multiples of both use
# "FizzBuzz", and otherwise use the number itself as a string. If n is 0,
# return an empty list.
#
# Examples:
#   fizz_buzz(3) -> ['1', '2', 'Fizz']
#   fizz_buzz(5) -> ['1', '2', 'Fizz', '4', 'Buzz']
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

def fizz_buzz(n):
    fb = []
    for i in range(1,n+1):
        if i % 3 == 0 and i % 5 == 0:
            fb.append('FizzBuzz')
        elif i % 3 == 0 and i % 5 != 0:
            fb.append('Fizz')
        elif i % 5 == 0 and i % 3 != 0:
            fb.append('Buzz')
        else:
            fb.append(f'{i}')

    return fb  
