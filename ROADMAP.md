# Roadmap — v1.0

This roadmap is based on the diagnostic from Dec 12, 2026. It has no deadlines: you move up a level by showing what you can do, not by spending time.

## Mastery scale

| Level | Meaning |
|---|---|
| 0 | Not started / can't recall |
| 1 | Recognition: I know the term |
| 2 | Understanding: I can explain the basic idea |
| 3 | Guided implementation: I can build it with hints |
| 4 | Independent implementation: I can build and apply it alone |
| 5 | Practical mastery: I can explain, debug, optimize, compare and adapt it to new problems |

Understanding an explanation is never enough for level 4+. You need code you wrote and ran yourself.

## Effort split (starting point, adjusts as I improve)

- Python + independent programming: 40%
- DSA + logical thinking: 30%
- Math + ML: 20%
- AI + Deep Learning: 10%

## Level overview

| Level | Focus |
|---|---|
| **1 — Foundations** | Python core, breaking problems down, Big-O intuition, stats/probability basics, what ML actually does |
| **2 — Core toolkit** | Functions in depth, files, exceptions, intro OOP · arrays, strings, hashing, two pointers, sliding window, stacks/queues, binary search, sorting, recursion · vectors/matrices, gradients · NumPy, Pandas · SQL basics · linear regression from scratch |
| **3 — Building real things** | OOP design, pytest, Git workflow · linked lists, trees, heaps, BFS/DFS, backtracking · distributions, MLE · logistic regression, decision trees, ensembles, KNN, k-means, PCA, evaluation · classical AI search · a neural net from scratch in NumPy |
| **4 — Depth** | Generators, decorators, context managers, concurrency · DP, shortest paths, MST, union-find, tries · PyTorch training loops, CNNs, RNNs, attention, transformers · advanced SQL · FastAPI + Docker |
| **5 — Professional** | Embeddings, RAG, tool calling, **a raw agent loop with no framework**, LLM evaluation · MLflow, CI/CD, monitoring · system design + ML system design · rebuilding my past projects |
| **6 — Advanced** | Segment trees, string algorithms, competitive programming · diffusion, distillation, quantization · distributed training · multi-agent systems |

Each level gets broken down in detail when I get close to it.

## Level 1 — Foundations (detailed)

| ID | Track | Topic | Why (diagnostic link) | Status |
|---|---|---|---|---|
| P1.1 | Python | Names, objects, references, mutability, hashability | D1-Q1, D1-Q8 | Assessment pending |
| P1.2 | Python | Numbers and operators: `//`, `%`, `**`, precedence | D1-Q2 | Needs practice |
| P1.3 | Python | Strings: indexing, slicing, methods | D1-Q3 | Needs practice |
| P1.4 | Python | Functions: parameters, `return`, testing with `assert` | D1-Q5, Q6 | Currently learning |
| CT1.1 | Thinking | Breaking a problem down: inputs/outputs, small examples, edge cases, brute force first | D1-Q5 | Currently learning |
| P1.5 | Python | Lists + loops: single-pass patterns | D1-Q5 | Needs practice |
| D1.1 | DSA | Linear scan, tracking state while looping → **redo D1-Q5** ✓ (guided) | D1-Q5 | **Mastered (level 4)** |
| D1.2 | DSA | Counting operations: Big-O intuition | D1-Q5 | Currently learning |
| P1.6 | Python | Dicts and sets, intro to hashing → **redo D1-Q6** | D1-Q4, Q6 | Needs practice |
| P1.7 | Python/DSA | Sorting with `key`, tie-breaking → **redo D1-Q6** ✓ (guided) | D1-Q6 | Needs practice |
| M1.1 | Math | Mean, median, variance, std (by hand + Python) | D2-Q4 | Needs practice |
| M1.2 | Math | Probability basics → conditional probability → Bayes | D2-Q3 | Needs practice |
| M1.3 | Math | Vectors, dot product, norms, cosine similarity | D2-Q1 | Needs practice |
| M1.4 | Math/DL | Derivatives refresher → gradient descent on a 1D function by hand | D2-Q2, Q7 | Needs practice |
| ML1.1 | ML | What ML does; train/val/test; overfitting vs underfitting; leakage | D2-Q5, Q8 | Needs practice |
| ML1.2 | ML | Accuracy trap, confusion matrix, precision/recall | D2-Q6 | Needs practice |

**To finish Level 1:**
- Score 80%+ on a closed-book, AI-free test
- Solve diagnostic Q5 and Q6 independently
- Build one small project on your own: a text frequency analyzer

## Project ladder

1. **Foundational:** text frequency analyzer, expense tracker, student grade manager
2. **Intermediate:** parking management system, spam classifier, document search engine, REST API + DB
3. **Advanced:** polyp segmentation pipeline (rebuild), knowledge distillation, RAG assistant, agent app, end-to-end ML deployment

## Changelog

- **v1.0 (2026-12-12):** First roadmap, built from diagnostic batches 1–2. The DSA diagnostic was skipped because D1-Q5 showed that breaking problems down comes first. The earlier 8-month agentic AI plan is folded in with no timeline, and its raw agent loop became a Level 5 milestone.
