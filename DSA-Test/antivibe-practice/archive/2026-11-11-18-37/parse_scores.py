# antivibe-problem: parse-scores
#
# Parse the Scores  (Python Fundamentals - Functions & Errors)
#
# text holds scores separated by commas, like "90,80,abc,70". Return a list of
# the scores that are valid whole numbers, as ints, in order - skip every
# piece that is not one. Spaces around a number are fine (int() ignores them).
#
# Examples:
#   parse_scores('90,80,abc,70') -> [90, 80, 70]
#   parse_scores('1,2,3') -> [1, 2, 3]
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

def parse_scores(text):
    text = text.split(",")
    score_list = []
    for score in text:
        try:
            score_list.append(int(score))
        except (ValueError):
            pass
    return score_list
