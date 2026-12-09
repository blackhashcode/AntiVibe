# antivibe-problem: rectangle-class
#
# Rectangle  (Object-Oriented Programming - Classes & Objects)
#
# Write a class Rectangle that is created with a width and a height and stores
# them as attributes of the same names. area() returns width times height,
# perimeter() returns the distance around the edge, and is_square() returns
# True when width and height are equal.
#
# Examples:
#   Rectangle(3, 4).area() -> 12
#   Rectangle(3, 4).perimeter() -> 14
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

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.height + self.width)

    def is_square(self):
        return self.height == self.width
