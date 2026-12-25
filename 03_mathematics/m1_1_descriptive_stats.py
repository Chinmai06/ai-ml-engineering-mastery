"""
M1.1: Mean, median, variance, standard deviation
By hand: Mode A · From scratch: Guided (variance skeleton)
Date: 2026-12-23

By hand, [3, 7, 7, 2, 6]:
  mean      = 25 / 5 = 5
  median    = sorted [2, 3, 6, 7, 7] -> 6
  mode      = 7
  deviations: -2, 2, 2, -3, 1  (sum = 0, always)
  squared   : 4, 4, 4, 9, 1    (sum = 22)
  variance  = 22 / 5 = 4.4,  std = sqrt(4.4) ~ 2.10

Outlier test, add 100:
  mean   5 -> 20.83 (+15.83)
  median 6 -> 6.5   (+0.5)   -> the median is robust, the mean is not
"""
import random
import statistics


def my_mean(nums):
    if len(nums) == 0:
        return None
    sum = 0                      # note: shadows the built-in sum(); "total" is better
    for num in nums:
        sum = sum + num
    mean = sum / len(nums)
    return mean


def my_median(nums):
    if len(nums) == 0:
        return None
    sort_list = sorted(nums)     # sorted() = new list; nums unchanged
    if len(nums) % 2 == 0:
        median = (sort_list[len(nums) // 2 - 1] + sort_list[len(nums) // 2]) / 2
    else:
        median = sort_list[len(nums) // 2]
    return median


def my_variance(nums):           # population variance (divide by n)
    if len(nums) == 0:
        return None
    m = my_mean(nums)            # CALL the function to get its returned value
    total = 0
    for num in nums:
        total = total + (m - num) ** 2
    return total / len(nums)


# Stress test against the standard library
for _ in range(1000):
    data = [random.randint(-50, 50) for _ in range(random.randint(1, 12))]
    assert abs(my_mean(data) - statistics.mean(data)) < 1e-9
    assert my_median(data) == statistics.median(data)
    assert abs(my_variance(data) - statistics.pvariance(data)) < 1e-9
assert my_mean([]) is None and my_median([]) is None and my_variance([]) is None
print("all tests passed")
