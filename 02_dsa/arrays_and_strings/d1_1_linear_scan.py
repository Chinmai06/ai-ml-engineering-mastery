"""
D1.1: Linear scan (keep state in variables, one pass)
Mode: Guided (F3: approach from a hand walkthrough; Q5 redo: 1 hint)
Date: 2026-12-18
"""


# F3: largest value. O(n) time, O(1) extra memory
def largest(nums):
    n = len(nums)
    if n == 0:
        return None
    heigest = nums[0]          # start with a REAL value, not 0 (negatives!)
    for i in nums:
        if i > heigest:
            heigest = i
    return heigest


assert largest([3, 9, 2]) == 9
assert largest([-5, -2, -9]) == -2
assert largest([7]) == 7
assert largest([4, 4, 1]) == 4
assert largest([]) == None


# Diagnostic Q5 redo: second-largest DISTINCT value. O(n) time, O(1) memory
def second_largest(nums):
    n = len(nums)
    if n == 0:
        return None
    heigest = nums[0]
    second = None              # None = "nothing yet" (0 could be a real answer)
    for i in nums:
        if i > heigest:        # case A: new largest, old one slides down
            second = heigest
            heigest = i
        elif i != heigest and (second == None or i > second):   # case B: new second
            second = i
        # case C: duplicate of the largest, or too small -> do nothing
    return second


assert second_largest([4, 1, 7, 7, 3]) == 4
assert second_largest([5, 5, 5]) == None
assert second_largest([]) == None
assert second_largest([7]) == None
assert second_largest([-2, -8]) == -8
assert second_largest([3, 9]) == 3
assert second_largest([1, 2, 3, 4]) == 3
assert second_largest([9, 3, 1]) == 3
assert second_largest([7, 7]) == None
assert second_largest([0, 5, 1]) == 1
assert second_largest([5, 0]) == 0
print("all tests passed")
