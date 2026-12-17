"""
P1.4: Functions + CT1.1: Breaking problems down
F1: Mode A (predictions) · F2: Guided (light hints; final refactor shown)
Date: 2026-12-15
"""


# F1: print vs return
def add(a, b):
    print(a + b)      # shows 5 on screen, returns nothing -> None


def add2(a, b):
    return a + b      # hands 5 back to the caller


x = add(2, 3)         # prints 5
y = add2(2, 3)
print(x, y)           # None 5


def check(n):
    if n > 0:
        return "positive"
    return "not positive"
    print("done")     # never runs: return already ended the function


print(check(5), check(-1))   # positive not positive


# F2: my version (passes all tests)
def is_palindrome_v1(s):
    reverse_s = s[::-1]
    x = (s.lower()).replace(" ", "")
    y = (reverse_s.lower()).replace(" ", "")
    return x == y


# F2: refactored. Clean ONCE, then compare with its own reverse
def is_palindrome(s):
    x = s.lower().replace(" ", "")
    return x == x[::-1]


for f in (is_palindrome_v1, is_palindrome):
    assert f("Racecar") == True
    assert f("never odd or even") == True
    assert f("data") == False
    assert f("A") == True
    assert f("") == True
print("all tests passed")
