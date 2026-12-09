# antivibe-problem: stack-class
#
# Stack  (Object-Oriented Programming - Building Data Structures)
#
# Write a class Stack. push(item) puts an item on top. pop() removes and
# returns the top item. peek() returns the top item without removing it.
# is_empty() returns True when the stack holds nothing, and len(stack) gives
# the number of items. pop() and peek() raise IndexError on an empty stack.
#
# Examples:
#   s = Stack()
#   s.push(1)
#   s.push(2)
#   s.push(3)
#   [s.pop(), s.pop()] -> [3, 2]
#
#   s = Stack()
#   s.pop() -> raises IndexError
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

class Stack:
    def __init__(self):
        self.x = []

    def push(self, item):
        self.x.append(item)

    def pop(self):
        if len(self.x) == 0:
            raise IndexError("Stack is Empty")
        return self.x.pop()

    def peek(self):
        if len(self.x) == 0:
            raise IndexError("Stack is Empty")
        return self.x[-1]

    def is_empty(self):
        return len(self.x) == 0

    def __len__(self):
        return len(self.x)
