# antivibe-problem: playlist
#
# Playlist  (Object-Oriented Programming - Classes & Objects)
#
# Write a class Playlist. A new playlist is empty. Its attribute songs is the
# list of song titles in the order they were added. add(song) adds a title to
# the end, count() returns how many songs it holds, has(song) returns True if
# that title is in it, and remove(song) removes the first copy of that title -
# raising ValueError if it is not there.
#
# Examples:
#   p = Playlist()
#   p.add('Intro')
#   p.add('Hello')
#   p.songs -> ['Intro', 'Hello']
#
#   p = Playlist()
#   p.add('Intro')
#   p.add('Hello')
#   p.count() -> 2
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

class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def count(self):
        return len(self.songs)

    def has(self, song):
        return song in self.songs

    def remove(self, song):
        self.songs.remove(song)

