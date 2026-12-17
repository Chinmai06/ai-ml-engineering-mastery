"""
P1.3: Strings, indexing, slicing, methods
Mode: Predictions on my own (Mode A); S4 one-liner guided
Date: 2026-12-13
"""

t = "data science"
print(t[0], t[-1], t[5], t[2:6], t[:4], t[-7:])   # d e s ta s data science
print(t[::2], t[::-1][:3], len(t), t[100:])       # dt cec ecn 12 (empty slice, no crash)

# Methods return a NEW string, so you have to keep the result
word = "Model"
word.lower()          # result thrown away
print(word)           # Model
word = word.lower()   # result kept
print(word, word.split("d"))   # model ['mo', 'el']

# Strings can't be changed: w[0] = "b" raises a TypeError
w = "cat"
print("b" + w[1:])    # bat: build a new string instead
