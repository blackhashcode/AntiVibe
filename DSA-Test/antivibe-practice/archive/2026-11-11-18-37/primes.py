# antivibe-problem: primes
#
# Primes (Two Functions)  (Python Fundamentals - Functions & Errors)
#
# Write two functions. is_prime(n) returns True if n is a prime number - a
# whole number greater than 1 whose only divisors are 1 and itself - and False
# otherwise. primes_up_to(n) returns a list of all the primes from 2 to n
# inclusive, in order, and must use is_prime to decide.
#
# Examples:
#   primes_up_to(10) -> [2, 3, 5, 7]
#   is_prime(7) -> True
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

import math 

def is_prime(n):
    try:
        if n <= 1:
            return False
        elif n == 2:
            return True
        elif n % 2 == 0:
            return False
        square_root = int(math.sqrt(n)) + 1
        for i in range(3, square_root, 2):
            if n % i == 0:
                return False  
                
        return True
    except ZeroDivisionError:
        return False


def primes_up_to(n):
    prime = []
    for i in range(n):
        if is_prime(i):
            prime.append(i)

    return prime
