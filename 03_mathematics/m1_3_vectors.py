"""
M1.3: Vectors, dot product, norm, cosine similarity + mini recommender
By hand: Mode A · Code: Guided (review rounds, no skeleton)
Date: 2026-12-27

By hand:
  a=[1,2,2], b=[2,0,1]: a.b = 4, |a| = 3, |b| = sqrt(5), cos = 4/(3*sqrt(5)) ~ 0.596
  c=[3,4], d=[6,8]:     cos = 1 (same direction), distance = 5 (different size)
  e=[1,0], f=[0,1]:     dot = 0, cos = 0 -> perpendicular = unrelated
  user=[5,1,0] (action, comedy, romance):
      movie A=[4,0,1] -> cos ~ 0.95,  movie B=[0,5,4] -> cos ~ 0.15  -> recommend A
Cosine: bigger = more similar. Distance: smaller = more similar.
"""


def dot(a, b):
    if len(a) != len(b):
        return None
    suum = 0                       # not "sum": don't shadow the built-in
    for i in range(len(a)):
        suum = suum + a[i] * b[i]
    return suum


def norm(lis):
    norm_sum = 0
    for i in lis:
        norm_sum = norm_sum + i ** 2
    return norm_sum ** 0.5


def cosine(a, b):
    dot_product = dot(a, b)
    if not any(a) or not any(b):   # all-zero vector: length 0, can't divide
        return None
    if dot_product == 0:
        return 0
    return dot_product / (norm(a) * norm(b))


def recommend(user, movies):
    highest_sim = 0
    best_movie = None
    for key, value in movies.items():          # .items() gives (name, vector) pairs
        cosine_value = cosine(user, value)
        if cosine_value is None:               # skip bad items, keep searching
            continue
        if cosine_value > highest_sim:         # D1.1: keep the best so far
            highest_sim = cosine_value
            best_movie = key
    return best_movie


assert dot([2, -1, 3], [4, 0, 1]) == 11
assert dot([1, 2], [1, 2, 3]) is None
assert norm([3, 4]) == 5
assert abs(cosine([1, 2, 2], [2, 0, 1]) - 0.5963) < 1e-3
assert abs(cosine([3, 4], [6, 8]) - 1) < 1e-9
assert cosine([1, 0], [0, 1]) == 0
assert cosine([0, 0], [1, 1]) is None

movies = {"A": [4, 0, 1], "B": [0, 5, 4], "C": [1, 1, 1]}
assert recommend([5, 1, 0], movies) == "A"
assert recommend([0, 1, 1], movies) == "B"
assert recommend([5, 1, 0], {}) is None
assert recommend([5, 1, 0], {"Z": [0, 0, 0], "A": [4, 0, 1]}) == "A"
print("all tests passed")
