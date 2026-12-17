"""
P1.1: Names, objects, references, mutability
Mode: Guided (written by me, with hints)
Date: 2026-12-12
"""


# E4: return a new list with value added; leave the original unchanged
def with_item(nums, value):
    new_list = nums + [value]  # + builds a NEW list (append would change nums)
    return new_list


original = [1, 2]
new = with_item(original, 3)
print(new)              # [1, 2, 3]
print(original)         # [1, 2]  (unchanged)
print(new is original)  # False

# E4 part 2: lists can't be dict keys (unhashable); tuples can
d = {}
d[(1, 2)] = "x"
print(d)  # {(1, 2): 'x'}


# E5: 3x3 grid where each row is its own list
grid = []
for i in range(0, 3):
    grid.append([0, 0, 0])  # new list built every time round

grid[0][0] = 1
print(grid)               # [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
print(grid[0] is grid[1])  # False

# Why [[0] * 3] * 3 fails: the outer * 3 copies the TAG, not the row,
# so all 3 slots point at one shared list.
