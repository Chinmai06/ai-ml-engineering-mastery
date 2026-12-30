"""
M1.4: Derivatives -> gradient descent
By hand: Mode A · Code: Mode A (independent)
Date: 2026-12-28

Derivatives:  x^2 -> 2x · 5x^3 -> 15x^2 · 4x+7 -> 4 · (2x+1)^2 -> 4(2x+1)  (chain rule)
Numerical check: (f(3.001) - f(3)) / 0.001 = 6.001 ~ f'(3) = 6

Gradient descent on f(x) = (x-5)^2, f'(x) = 2(x-5), start x = 1:
  lr = 0.25: 1 -> 3 -> 4 -> 4.5 -> ... -> 5   (distance to 5 halves each step)
  lr = 1.0 : 1 -> 9 -> 1 -> 9 ...              (oscillates forever)
  lr = 1.5 : 1 -> 13 -> -11 -> 37 ...          (diverges)

In ML: x is a weight, f is the loss, grad is d(loss)/d(weight).
e.g. model y = w*x, one example (x=2, y=10): loss = (2w - 10)^2 = 4(w - 5)^2
Negative gradient -> weight goes up; positive -> weight goes down.
"""


def grad(x):
    return 2 * (x - 5)          # derivative of (x - 5)**2


def gradient_descent(grad, x0, lr, steps):
    x = x0
    for i in range(steps):
        x_new = x - lr * grad(x)
        x = x_new
    return x


print(gradient_descent(grad, 1, 0.25, 3))      # 4.5
print(gradient_descent(grad, 1, 0.25, 50))     # ~5
print(gradient_descent(grad, 1, 1.0, 4))       # 1.0 (oscillating)
print(gradient_descent(grad, 1, 1.5, 6))       # -251.0 (diverged)
assert abs(gradient_descent(grad, 1, 0.25, 50) - 5) < 1e-6
print("all tests passed")
