# Progress

_Last updated: 2026-12-29 (end of session 10) · Roadmap v1.0_

> Most of these are **diagnostic estimates**, unverified until I show them with my own code. P1.1–P1.4 are updated from lesson work.

## Skill dashboard

| Skill | Level (0–5) | Evidence |
|---|---|---|
| Python | 3 | P1.1–P1.7 covered; dict/set retest ✓; set-based `first_duplicate` on my own; Q6 `top_words` pipeline (guided) |
| DSA | 2–3 | Linear scan **independent**: `count_increases` solved with no hints (plan → trace → code, stress-tested); LC 121 + Q5 redo guided |
| Computational thinking | 2 | F2: fixed the plan after tracing the examples; still jumps to code before planning |
| Math: linear algebra | 3 | M1.3: dot/norm/distance/cosine by hand ✓ (fixed the parentheses and "bigger cosine = more similar"); built from scratch + mini recommender (guided by review) |
| Math: calculus | 3 | M1.4: power/chain rule ✓, numerical slope check ✓, gradient descent by hand ✓ (one slip), `gradient_descent()` written on my own |
| Math: probability/stats | 2 | M1.1: mean/median/mode/variance/std by hand (one arithmetic slip); mean vs median with an outlier; built from scratch (guided) and stress-tested; M1.2: dice probabilities ✓, conditional probability ("shrink the world") after one fix, Bayes trees for fraud/spam/50% ✓ with arithmetic slips, base-rate effect explained; Bayes checked with a simulation (guided) |
| Machine learning | 2–3 | ML1.1: features/labels, parameters vs hyperparameters, train/val/test, over/underfitting, leakage hunt all ✓; ML1.2: confusion matrix, precision/recall/F1 computed ✓, metric choice by cost of errors |
| Deep learning | 1–2 | Gradient descent = training loop understood (loss, gradient sign, lr effects); backprop not yet |
| Debugging | 2 | Fixed D1-Q7 (with one lookup); couldn't explain the error |
| SQL, data eng, classical AI, GenAI, SWE, MLOps | — | Not assessed yet |

## Level 1 progress

**How it's calculated:** each Level 1 topic is worth 5 points, one per mastery level. Progress = points earned / max points.

| ID | Topic | Level |
|---|---|---|
| P1.1 | Names, objects, mutability | 3 (guided; needs a closed-book check) |
| P1.2 | Operators | 3 |
| P1.3 | Strings | 3 |
| P1.4 | Functions | 3 |
| CT1.1 | Breaking problems down | 2 |
| P1.5 | Lists + loops | 3 |
| D1.1 | Linear scan | 4 (independent: C2 `count_increases`) |
| D1.2 | Big-O intuition | 3 |
| P1.6 | Dicts and sets | 3 |
| P1.7 | Sorting with key | 3 |
| M1.1 | Descriptive stats | 3 |
| M1.2 | Probability / Bayes | 4 (new Bayes tree + conditional dice solved on my own) |
| M1.3 | Vectors, dot product | 3 |
| M1.4 | Derivatives, gradient descent | 3 (code independent; closed-book check pending) |
| ML1.1 | ML basics, overfitting, leakage | 3 |
| ML1.2 | Evaluation metrics | 3 |

**Total: 49 / 80 = 61%** · all 16 Level 1 topics covered; exit test + project remaining

| After | Total | Change |
|---|---|---|
| Diagnostic | 19/80 (24%) | — |
| Session 1 | 22/80 (27.5%) | P1.1 +2, P1.4 +1 |
| Session 2 | 24/80 (30%) | P1.2 +1, P1.3 +1 |
| Session 3 | 26/80 (32.5%) | P1.4 +1, CT1.1 +1 |
| Session 4 | 33/80 (41%) | P1.5 +2, D1.1 +3, D1.2 +2 |
| Session 5 | 34/80 (42.5%) | D1.2 +1 (P1.6 started; no level change until code) |
| Session 6 | 38/80 (47.5%) | P1.6 +1, P1.7 +3 |
| Session 7 | 40/80 (50%) | D1.1 +1 (first level-4 topic), M1.1 +1 |
| Session 8 | 42/80 (52.5%) | M1.2 +2 |
| Session 9 | 44/80 (55%) | M1.2 +1 (independent), M1.3 +1 |
| Session 10 | 49/80 (61%) | M1.4 +1, ML1.1 +2, ML1.2 +2 |

## Work by mode

| Mode | Count |
|---|---|
| A: Independent | 2 diagnostic batches; P1.1 E1–E3 + checks; P1.1 warm-up W1–W5; P1.2 P1–P3; P1.3 S1–S3; session 3 warm-up; P1.4 F1; session 4 warm-up; `largest` from memory; P1.6 D1–D4 predictions; P1.6 retest R1–R3; C1 set refactor; P1.7 K1–K3; **C2 `count_increases` (first independent unseen problem)**; M1.1 by hand; M1.2 B1–B4 + 50% tree; `bayes()`; session 9 Bayes warm-up; M1.3 V1–V4 by hand; M1.4 G1–G4 + **`gradient_descent()`**; ML1.1 L1–L4; ML1.2 E1–E3 |
| B: Guided | 13 (M1.3 vectors from scratch + `recommend`; M1.2 `simulate()`; P1.1 E4, E5; P1.2 `format_duration`; P1.3 S4 one-liner; P1.4 F2 `is_palindrome`; D1.1 F3 `largest`; **D1-Q5 redo `second_largest`**; **LC 121 `max_profit`**; C1 `first_duplicate` dict version; **D1-Q6 redo `top_words`**; M1.1 stats from scratch) |
| C: AI-assisted (reviewed) | 0 |
