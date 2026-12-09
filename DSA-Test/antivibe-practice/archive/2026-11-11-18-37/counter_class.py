# antivibe-problem: counter-class
#
# Counter  (Object-Oriented Programming - Classes & Objects)
#
# Write a class Counter. A new counter has an attribute count equal to 0.
# increment() raises count by one, and reset() sets it back to 0.
#
# Examples:
#   c = Counter()
#   c.increment()
#   c.increment()
#   c.count -> 2
#
#   c = Counter()
#   c.count -> 0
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

class Counter:
    def __init__(self,count = 0):
        self.count = count

    def increment(self):
        self.count = self.count + 1

    def reset(self):
        self.count = 0
        return self.count 
