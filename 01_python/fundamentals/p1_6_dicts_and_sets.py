"""
P1.6: Dicts and sets (in progress)
Mode: Predictions on my own (Mode A); D2 fixed with a trace table
Date: 2026-12-19
"""

# D1: add/update; `in` checks KEYS
stock = {"apple": 3, "kiwi": 0}
stock["apple"] += 2
stock["mango"] = 4
print(stock, len(stock))               # {'apple': 5, 'kiwi': 0, 'mango': 4} 3
print("kiwi" in stock, 4 in stock)     # True False  (4 is a value, not a key)
print(4 in stock.values())             # True, but O(n)

# D2: the counting pattern
d = {}
for w in ["to", "be", "or", "not", "to", "be"]:
    d[w] = d.get(w, 0) + 1
print(d)                               # {'to': 2, 'be': 2, 'or': 1, 'not': 1}
print(d.get("maybe"), d.get("maybe", 0))   # None 0

# D3: sets drop duplicates; {} is a DICT
s = {3, 1, 3, 2, 1}
print(len(s), 2 in s)                  # 3 True
print(type({}), type(set()))           # <class 'dict'> <class 'set'>

# D4: reading a missing key
# stock["banana"]                      # KeyError: 'banana'
print(stock.get("banana", 0))          # 0: safe read, dict unchanged
print("banana" in stock)               # False


# C1: first duplicate order ID (session 6)
# v1, dict of counts (guided: hint for the if-condition)
def first_duplicate_v1(order_ids):
    count_dict = {}
    for orders in order_ids:
        count_dict[orders] = count_dict.get(orders, 0) + 1
        if count_dict.get(orders) > 1:
            return orders
    return None                        # only after checking EVERY id


# v2, set: I only need "have I seen it?" (refactor done on my own)
def first_duplicate(order_ids):
    seen = set()
    for orders in order_ids:
        if orders in seen:             # check BEFORE add, or every id "repeats"
            return orders
        seen.add(orders)
    return None


for f in (first_duplicate_v1, first_duplicate):
    assert f([5, 3, 9, 3, 5]) == 3
    assert f([1, 2, 3]) == None
    assert f([]) == None
    assert f([7, 7]) == 7
    assert f([2, 1, 2, 1]) == 2
print("C1 tests passed")
