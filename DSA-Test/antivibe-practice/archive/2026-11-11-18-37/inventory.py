# antivibe-problem: inventory
#
# Inventory  (Object-Oriented Programming - Protecting State & Special Methods)
#
# Write a class Inventory that tracks how many of each item is in stock, using
# a dictionary stored in an attribute. add(item, qty) adds qty units of item.
# remove(item, qty) takes qty units away. quantity(item) returns how many are
# in stock, 0 for an item never added. total() returns the number of units
# across all items. add and remove raise ValueError if qty is not positive,
# and remove also raises ValueError if there are fewer than qty in stock -
# leaving the stock unchanged.
#
# Examples:
#   inv = Inventory()
#   inv.add('apple', 5)
#   inv.add('apple', 3)
#   inv.quantity('apple') -> 8
#
#   inv = Inventory()
#   inv.add('apple', 2)
#   inv.remove('apple', 5) -> raises ValueError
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

# class Inventory:

#     def __init__(self, inventory = {}):
#         self.inventory = inventory

#     def add(self,item, qty):
#         if qty <= 0:
#             raise ValueError
#         self.inventory[item] = self.inventory.get(item,0) + qty

#     def quantity(self,item):
#         return self.inventory.get(item,0)

#     def remove(self,item,qty):
#         if qty <= 0:
#             raise ValueError
#         if self.inventory[item] < qty:
#             raise ValueError
#         self.inventory[item] = self.inventory[item] - qty

#     def tota(self):
#         total = 0

#         for item in self.inventory:
#             total = total + self.inventory[item]

#         return total    

class Inventory:
    def __init__(self):
        self.inventory = {}

    def add(self, item, qty):
        if qty <= 0:
            raise ValueError("Quantity must be positive")
        # Add to existing quantity or start at 0 if it's new
        self.inventory[item] = self.inventory.get(item, 0) + qty

    def remove(self, item, qty):
        if qty <= 0:
            raise ValueError("Quantity must be positive")
        # Check if item exists and has enough stock
        if self.quantity(item) < qty:
            raise ValueError("Not enough items in stock")
        self.inventory[item] -= qty

    def quantity(self, item):
        # Return 0 if the item doesn't exist in the dictionary
        return self.inventory.get(item, 0)

    def total(self):
        # Sum up all the quantities across all items
        total_units = 0
        for item in self.inventory:
            total_units += self.inventory[item]
        return total_units




