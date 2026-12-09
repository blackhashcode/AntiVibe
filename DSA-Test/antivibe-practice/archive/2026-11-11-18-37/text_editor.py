# antivibe-problem: text-editor
#
# Text Editor with Undo  (Object-Oriented Programming - Building Data Structures)
#
# Write a class TextEditor. Its attribute text is the current text and starts
# as an empty string. write(s) adds s to the end of the text. undo() reverts
# the most recent write() that has not been undone yet; with nothing left to
# undo it does nothing.
#
# Examples:
#   e = TextEditor()
#   e.write('Hello')
#   e.write(' world')
#   e.undo()
#   e.text -> 'Hello'
#
#   e = TextEditor()
#   e.write('a')
#   e.write('b')
#   e.write('c')
#   e.undo()
#   e.undo()
#   e.text -> 'a'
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

# class TextEditor:
#     def __init__(self):
#         self.x = ""
#         self.history = []

#     def write(self,word):
#         self.x = self.x + word
#         self.history.append(word)

#     def undo(self):
#         if len(self.history) > 0:
#             last_written = self.history.pop()
#             self.x = [:-len(last_written)]

class TextEditor:
    def __init__(self):
        self.text = ""
        self.history = []  # Keeps track of written chunks in order

    def write(self, s):
        self.text += s
        self.history.append(s)  # Save this write action to our history stack

    def undo(self):
        if len(self.history) > 0:
            # Pop the most recent addition from history
            last_written = self.history.pop()
            
            # Remove that exact chunk from the end of self.text
            # We can use slicing or rfind/len. A clean way is removing it from the end:
            self.text = self.text[:-len(last_written)]

