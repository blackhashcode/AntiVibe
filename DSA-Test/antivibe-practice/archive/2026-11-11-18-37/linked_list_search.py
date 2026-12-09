# antivibe-problem: linked-list-search
#
# Search a Linked List  (Data Structures & Algorithms - Linked Lists)
#
# append and to_list are written for you. Add two methods that walk the nodes:
# contains(value) returns True if any node holds value, and last() returns the
# value of the last node, or None if the list is empty. Walk the nodes - do
# not call to_list.
#
# Examples:
#   ll = LinkedList()
#   for v in [4, 8, 15]:
#       ll.append(v)
#   [ll.contains(8), ll.contains(5)] -> [True, False]
#
#   ll = LinkedList()
#   for v in [4, 8, 15]:
#       ll.append(v)
#   ll.last() -> 15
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

    # append and to_list are given - read them, then write contains and last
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

    def contains(self, value):
        current = self.head
        while current is not None:
            if value is current.value:
                return True
            current = current.next
        return False
            

    def last(self):
        current = self.head
        while current is not None:
            if current.next is None:
                return current.value
            current = current.next
