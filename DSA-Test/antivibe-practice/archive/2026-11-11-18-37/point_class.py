# antivibe-problem: point-class
#
# Point  (Object-Oriented Programming - Protecting State & Special Methods)
#
# Write a class Point with attributes x and y. str(point) gives text like "(1,
# 2)". Two points are equal with == when their x and y values match.
# translate(dx, dy) returns a new Point moved by that amount and leaves the
# original point unchanged.
#
# Examples:
#   str(Point(1, 2)) -> '(1, 2)'
#   Point(1, 2) == Point(1, 2) -> True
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

class Point:
    def __init__(self, x , y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def translate(self,dx,dy):
        return Point(self.x + dx, self.y + dy)

    def __eq__(self, value):
        return self.x == value.x and self.y == value.y
