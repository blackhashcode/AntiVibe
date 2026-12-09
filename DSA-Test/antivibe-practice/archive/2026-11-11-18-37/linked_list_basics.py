# antivibe-problem: linked-list-basics
#
# Linked List  (Data Structures & Algorithms - Linked Lists)
#
# Complete the LinkedList class (Node is given). append(value) adds a node at
# the end, prepend(value) adds a node at the front, to_list() returns the
# values as an ordinary Python list from head to tail, and len(linked_list)
# gives the number of nodes. Store the values in Node objects linked through
# next - do not keep them in a Python list.
#
# Examples:
#   ll = LinkedList()
#   ll.append(1)
#   ll.append(2)
#   ll.append(3)
#   ll.to_list() -> [1, 2, 3]
#
#   ll = LinkedList()
#   ll.prepend(1)
#   ll.prepend(2)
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

    def append(self, value):
            node = Node(value)
            if self.head is None:
                self.head = node
                return
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node


    def prepend(self, value):
        node = Node(value)
        # Point the new node to the current head
        node.next = self.head
        # Make the new node the new head of the list
        self.head = node

    def to_list(self):
            values = []
            current = self.head
            while current is not None:
                values.append(current.value)
                current = current.next
            return values

    def __len__(self):
        count = 0
        current = self.head
        while current is not None:
             count = count + 1
             current = current.next
        return count 
