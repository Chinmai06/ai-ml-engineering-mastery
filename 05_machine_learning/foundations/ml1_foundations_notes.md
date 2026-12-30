# ML1.1 + ML1.2: Foundations notes

_My answers from session 10 (2026-12-29), Mode A, with corrections_

## ML1.1: What ML does

- **Traditional programming:** I write the rules. **ML:** data + correct answers → the model learns the rules.
- **House prices:** features = size, bedrooms, zip code · label = the **actual sale price** (observed, not a formula)
- **In `gradient_descent`:** `x` = parameter (learned) · `lr`, `steps` = hyperparameters (chosen)
- **Training** = gradient descent on the loss

| Train | Val | Diagnosis | Fix |
|---|---|---|---|
| 98% | 97% | good fit | — |
| 99% | 70% | overfitting | more data, augmentation, regularization, simpler model |
| 60% | 59% | underfitting | more features, more complex model |

**Leaks:**
- standardizing before splitting → fit the scaler on training data only
- using `next_month_returns` (future info)
- random frame split when patients have many frames → **split by patient**
- using last month's sales is fine (it exists at prediction time)

**Test set** = final exam, used once. Tune on validation (the mock exam); tuning on test leaks it.

## ML1.2: Beyond accuracy

| | Predicted + | Predicted − |
|---|---|---|
| Actual + | TP | FN |
| Actual − | FP | TN |

- precision = TP / (TP + FP) = P(real | flagged)
- recall = TP / (TP + FN) = catch rate
- F1 = 2PR / (P + R)

**Spam filter** (1,000 emails): TP 190, FP 80, FN 10, TN 720 → accuracy 91%, precision 70.4%, recall 95%, F1 0.81
**Never-flag baseline:** accuracy 80%, recall 0%. Always compare with a baseline.

**Which metric:**
- disease screening → recall
- spam folder → precision
- recommender → usually precision@K (few slots, millions of options)
