"""
P1.7: Sorting with key + diagnostic Q6 redo (top_words)
K1–K3: Mode A predictions · Q6: Guided (plan + skeleton hint)
Date: 2026-12-20
"""

# K1: sorted() returns a new list; .sort() sorts in place and returns None
nums = [3, 1, 2]
a = sorted(nums)
b = nums.sort()
print(a, b, nums)                 # [1, 2, 3] None [1, 2, 3]

# K2: key decides WHAT gets compared
words = ["kiwi", "fig", "banana", "apple"]
print(sorted(words))                           # ['apple', 'banana', 'fig', 'kiwi']
print(sorted(words, key=len))                  # ['fig', 'kiwi', 'apple', 'banana']
print(sorted(words, key=len, reverse=True))    # ['banana', 'apple', 'kiwi', 'fig']

# K3: tuple key = count high->low, then name A->Z
pairs = [("b", 2), ("a", 2), ("c", 5)]
print(sorted(pairs, key=lambda p: (-p[1], p[0])))   # [('c', 5), ('a', 2), ('b', 2)]


# Diagnostic Q6 redo: clean -> split -> count -> filter -> pairs -> sort
def top_words(text):
    words = text.lower().replace("?", ",").replace("!", ",").replace(".", ",").replace(",", "").split()

    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1

    result = []
    for word, count in counts.items():
        if count > 1:                  # only words that appear more than once
            result.append((word, count))

    return sorted(result, key=lambda result: (-result[1], result[0]))


assert top_words("The model learns. The data, the MODEL! Data is key?") == [('the', 3), ('data', 2), ('model', 2)]
assert top_words("Hi! hi? HI.") == [('hi', 3)]
assert top_words("b a b a") == [('a', 2), ('b', 2)]
assert top_words("a b c") == []
assert top_words("") == []
print("all tests passed")

# Known edge case: "hi!hi" -> "hihi" (words get glued together).
# Fix later: replace punctuation with " " instead of "".
