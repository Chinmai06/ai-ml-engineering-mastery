"""
LeetCode 121: Best Time to Buy and Sell Stock (Easy)
https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Pattern: linear scan with a running minimum + running best
Mode: Guided (plan was mine; hints on keeping the best profit)
Date: 2026-12-19
Time O(n), memory O(1)
"""
import random


def max_profit(prices):
    if len(prices) == 0:
        return 0
    buy = prices[0]
    best_profit = 0
    for price in prices:
        if price < buy:                  # new lowest price -> buy here
            buy = price
        todays_profit = price - buy      # sell today?
        if todays_profit > best_profit:  # keep the best; it never goes down
            best_profit = todays_profit
    return best_profit


assert max_profit([7, 1, 5, 3, 6, 4]) == 5
assert max_profit([7, 6, 4, 3, 1]) == 0
assert max_profit([2, 4, 1]) == 2
assert max_profit([1, 2]) == 1
assert max_profit([5, 5, 5]) == 0
assert max_profit([3]) == 0
assert max_profit([]) == 0
assert max_profit([3, 8, 1, 4]) == 5


# Stress test: compare against a slow brute force that is obviously correct
def brute_force(prices):
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            best = max(best, prices[j] - prices[i])
    return best


for _ in range(5000):
    p = [random.randint(1, 9) for _ in range(random.randint(0, 8))]
    assert max_profit(p) == brute_force(p), p

print("all tests passed")
