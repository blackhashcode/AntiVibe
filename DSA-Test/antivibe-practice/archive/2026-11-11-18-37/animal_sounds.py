# antivibe-problem: animal-sounds
#
# Animal Sounds  (Object-Oriented Programming - Inheritance & Polymorphism)
#
# Write a class Animal created with a name (stored as the attribute name).
# speak() returns "Some sound", and describe() returns text like "Rex says
# Woof", built from the name and whatever speak() returns. Then write Dog and
# Cat as subclasses of Animal: a Dog's speak() returns "Woof" and a Cat's
# returns "Meow". Dog and Cat should not need a describe() of their own.
#
# Examples:
#   Dog('Rex').speak() -> 'Woof'
#   Cat('Tom').describe() -> 'Tom says Meow'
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

class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "Some sound"
    def describe(self):
        return f"{self.name} says {self.speak()}"

class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"
    
