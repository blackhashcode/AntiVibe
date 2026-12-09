# antivibe-problem: light-switch
#
# Debug: Light Switch  (Object-Oriented Programming - Classes & Objects)
#
# A LightSwitch starts off. toggle() flips it between off and on, and is_on()
# returns True when it is on. The class has two bugs - both are about self.
# Fix them.
#
# Examples:
#   LightSwitch().is_on() -> False
#
#   s = LightSwitch()
#   s.toggle()
#   s.is_on() -> True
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

class LightSwitch:
    def __init__(self):
        self.on = False

    def toggle(self):
        self.on = not self.on

    def is_on(self):
        return self.on
