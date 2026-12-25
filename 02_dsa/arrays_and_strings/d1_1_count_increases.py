"""
D1.1 independence check: count_increases
Mode: Independent (Mode A): plan, trace and code all mine, no hints
Date: 2026-12-23
Time O(n), memory O(1)
"""


def count_increases(readings):
    if len(readings) == 0:
        return 0
    current_reading = readings[0]      # really the PREVIOUS reading ("prev" would be a clearer name)
    count = 0
    for reading in readings:
        if reading > current_reading:
            count += 1
        current_reading = reading      # move "previous" forward every step
    return count


assert count_increases([1, 3, 2, 4, 5]) == 3
assert count_increases([5, 4, 3]) == 0
assert count_increases([3, 3, 3]) == 0
assert count_increases([7]) == 0
assert count_increases([]) == 0
print("all tests passed")
