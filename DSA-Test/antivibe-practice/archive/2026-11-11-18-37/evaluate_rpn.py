# antivibe-problem: evaluate-rpn
#
# Reverse Polish Notation  (Data Structures & Algorithms - Stacks in Action)
#
# tokens is a list of strings forming an expression in Reverse Polish
# Notation, where each operator comes after its two operands: ["2", "1", "+"]
# means 2 + 1. Each token is a whole number or one of the operators "+", "-"
# and "*". Return the value of the expression as an integer. For "-", the
# operand that appeared first is the one being subtracted from.
#
# Examples:
#   evaluate_rpn(['2', '1', '+', '3', '*']) -> 9
#   evaluate_rpn(['4', '2', '-']) -> 2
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

# def evaluate_rpn(tokens):
#     stack = []

#     for chr in tokens:
#         if chr in ('+', '-', '*', '/'):
#             b = tokens.pop()
#             a = tokens.pop()

#             if chr == '+':
#                 stack.append(a+b)
#             elif chr == '-':
#                 stack.append(a-b)
#             elif chr == '*':
#                 stack.append(a*b)
#             elif chr == '/':
#                 stack.append(a/b)
#         else:
#             stack.append(chr)
#     return stack[0]

def evaluate_rpn(tokens):
    stack = []
    
    for token in tokens:
        if token in ('+', '-', '*'):
            # Pop the two most recent numbers
            # Note: the right operand (b) comes off first, then the left (a)
            b = stack.pop()
            a = stack.pop()
            
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
        else:
            # If it's a number, convert it to an integer and push it to the stack
            stack.append(int(token))
            
    # The final result will be the last remaining item in the stack
    return stack[0]
            

