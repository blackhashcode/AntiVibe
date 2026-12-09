# antivibe-problem: reverse-linked-list
#
# Reverse a Linked List  (Data Structures & Algorithms - Linked Lists)
#
# Add a reverse() method to LinkedList that reverses the list in place by
# changing where the nodes' next references point. Afterwards head must be the
# node that used to be last. Do not create new nodes and do not copy the
# values into a Python list.
#
# Examples:
#   ll = LinkedList()
#   for v in [1, 2, 3]:
#       ll.append(v)
#   ll.reverse()
#   ll.to_list() -> [3, 2, 1]
#
#   ll = LinkedList()
#   for v in [1, 2]:
#       ll.append(v)
#   ll.reverse()
#   ll.to_list() -> [2, 1]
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

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # append and to_list are given - you only write reverse
    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def to_list(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def reverse(self):
            prev = None
            current = self.head
            
            while current is not None:
                # 1. Save the next node so we don't lose our place
                next_node = current.next
                
                # 2. Flip the pointer backward
                current.next = prev
                
                # 3. Move 'prev' and 'current' one step forward
                prev = current
                current = next_node
                
            # 4. Point self.head to the new front (which is now 'prev')
            self.head = prev

                
