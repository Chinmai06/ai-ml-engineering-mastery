"""
P1.2: Numbers and operators
Mode: Guided (math worked out on my own; the return needed hints)
Date: 2026-12-13
"""

# // = how many full groups, % = what's left over
print(103 // 32, 103 % 32)    # 3 full batches of 32, 7 images left over
print(-7 // 2)                # -4  (rounds DOWN toward -infinity, not toward 0)
print(-17 % 5)                # 3   because (-17 // 5) * 5 + (-17 % 5) == -17
print(-3 ** 2, (-3) ** 2)     # -9 9  (** happens before the unary minus)


# P4: turn raw seconds into "1h 2m 5s"
def format_duration(n):
    h = n // 3600              # full hours
    m = (n % 3600) // 60       # full minutes in what's left after the hours
    s = n % 60                 # leftover seconds (an hour is a whole number of minutes)
    return f"{h}h {m}m {s}s"   # build the string INSIDE, where h, m, s exist


print(format_duration(3725))   # 1h 2m 5s
print(format_duration(59))     # 0h 0m 59s
print(format_duration(3600))   # 1h 0m 0s
print(format_duration(0))      # 0h 0m 0s
