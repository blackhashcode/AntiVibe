# antivibe-problem: queue-class
#
# Queue  (Object-Oriented Programming - Building Data Structures)
#
# Write a class Queue. enqueue(item) adds an item at the back. dequeue()
# removes and returns the item at the front, and raises IndexError if the
# queue is empty. is_empty() returns True when the queue holds nothing, and
# len(queue) gives the number of items.
#
# Examples:
#   q = Queue()
#   q.enqueue(1)
#   q.enqueue(2)
#   q.enqueue(3)
#   [q.dequeue(), q.dequeue()] -> [1, 2]
#
#   q = Queue()
#   q.dequeue() -> raises IndexError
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

class Queue:
    def __init__(self):
        self.x = []

    def enqueue(self, item):
        self.x.append(item)

    def dequeue(self):
        if len(self.x) == 0:
            raise IndexError("Queue is empty")
        return self.x.pop(0)

    def is_empty(self):
        return len(self.x) == 0

    def __len__(self):
        return len(self.x)


