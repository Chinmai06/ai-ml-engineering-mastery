"""
M1.2: Probability, conditional probability, Bayes
By hand: Mode A · bayes(): Mode A · simulate(): Guided (skeleton)
Date: 2026-12-24

By hand:
  Die: P(even) = 3/6, P(>4) = 2/6, P(even and >4) = 1/6, P(even or >4) = 4/6
  P(>4 | even): shrink the world to {2, 4, 6} -> only 6 -> 1/3

  Fraud (base rate 1%): 10,000 -> 100 fraud (90 flagged) + 9,900 legit (495 flagged)
      P(fraud | flagged) = 90 / 585 ~ 15%
  Spam (base rate 20%): 1,000 -> 200 spam (190 flagged) + 800 legit (80 flagged)
      P(spam | flagged) = 190 / 270 ~ 70%
  Fraud (base rate 50%): 4,500 / 4,750 ~ 94.7%

Base-rate trap: the rarer the thing, the bigger the normal group, so even a
small false-alarm rate produces more false alarms than real catches.
"""
import random


def bayes(base_rate, catch_rate, false_alarm_rate):
    real_catches = catch_rate * base_rate
    false_alarms = false_alarm_rate * (1 - base_rate)
    return real_catches / (real_catches + false_alarms)


def simulate(n, base_rate, catch_rate, false_alarm_rate):
    total_flagged = 0
    fraud_flagged = 0
    for _ in range(n):                                   # one transaction per loop
        is_fraud = random.random() < base_rate           # roll 1: fraud?
        if is_fraud:
            flagged = random.random() < catch_rate       # roll 2 if fraud
        else:
            flagged = random.random() < false_alarm_rate # roll 2 if legit
        if flagged:
            total_flagged += 1
            if is_fraud:
                fraud_flagged += 1
    return fraud_flagged / total_flagged


for args in [(0.01, 0.90, 0.05), (0.20, 0.95, 0.10), (0.50, 0.90, 0.05)]:
    exact = bayes(*args)
    sim = simulate(100000, *args)
    print(f"exact {exact:.4f}  simulated {sim:.4f}")
    assert abs(exact - sim) < 0.02     # close, never exact: it's random
print("simulation agrees with Bayes")
