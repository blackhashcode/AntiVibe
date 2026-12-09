# antivibe-problem: shapes
#
# Shapes  (Object-Oriented Programming - Inheritance & Polymorphism)
#
# Write a class Shape created with a name (attribute name); its area() returns
# 0 and its describe() returns text like "square with area 9". Square is a
# Shape created with a side length: its name is "square" and its area is side
# times side. Triangle is a Shape created with a base and a height: its name
# is "triangle" and its area is base times height divided by 2. Finally, write
# a function total_area(shapes) that returns the sum of the areas of a list of
# shapes.
#
# Examples:
#   Square(3).area() -> 9
#   total_area([Square(2), Triangle(4, 5), Square(1)]) -> 15.0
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

class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0

    def describe(self):
        return f"{self.name} with area {self.area()}"


class Square(Shape):
    def __init__(self, l):
        super().__init__("square")
        self.l = l

    def area(self):
        return self.l * self.l



class Triangle(Shape):
    def __init__(self, l , w):
        super().__init__("triangle")
        self.l = l
        self.w = w

    def area(self):
        return 0.5 * self.l * self.w 



def total_area(shapes):
    sum = 0

    for shape in shapes:
        sum = sum + shape.area()

    return sum 
