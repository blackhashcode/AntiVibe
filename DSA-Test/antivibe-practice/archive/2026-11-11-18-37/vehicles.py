# antivibe-problem: vehicles
#
# Debug: Vehicles  (Object-Oriented Programming - Inheritance & Polymorphism)
#
# summary() should give text like "Car has 4 wheels". A Bike has 2 wheels; a
# Truck has 6 and also remembers its load. There are two bugs: one in Vehicle
# and one in Truck. Use the errors in the results panel to find them.
#
# Examples:
#   Vehicle('Car').summary() -> 'Car has 4 wheels'
#   Truck('Big', 10).name -> 'Big'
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

class Vehicle:
    def __init__(self, name):
        self.name = name

    def wheels(self):
        return 4

    def summary(self):
        return f"{self.name} has {self.wheels()} wheels"


class Bike(Vehicle):
    def wheels(self):
        return 2


class Truck(Vehicle):
    def __init__(self, name, load):
        super().__init__(name)
        self.load = load

    def wheels(self):
        return 6

    def load(self):
        return self.load 
