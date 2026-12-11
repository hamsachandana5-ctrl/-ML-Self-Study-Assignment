
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

x = sp.symbols('x')

# Q12. Derivative of 3x^2 + 5x + 2
f1 = 3*x**2 + 5*x + 2
print("Q12. Derivative:")
print(sp.diff(f1, x))

# Q13. Derivative of x^3 + 4x^2 + 6x + 5
f2 = x**3 + 4*x**2 + 6*x + 5
print("\nQ13. Derivative:")
print(sp.diff(f2, x))

# Q14. Derivative of 2x^2 + 3x at x = 2
f3 = 2*x**2 + 3*x
derivative = sp.diff(f3, x)
print("\nQ14. Derivative at x = 2:")
print(derivative.subs(x, 2))

# Q15. Gradient Descent for f(x) = x^2
x_value = 4
learning_rate = 0.1

print("\nQ15. Gradient Descent:")
for i in range(5):
    gradient = 2 * x_value
    x_value = x_value - learning_rate * gradient
    print("Iteration", i+1, ":", x_value)

# Q16. Plot f(x) = x^2 and Gradient Descent updates
x_value = 4
updates = [x_value]

for i in range(5):
    gradient = 2 * x_value
    x_value = x_value - learning_rate * gradient
    updates.append(x_value)

x = np.linspace(-5, 5, 100)
y = x**2

plt.plot(x, y, label="f(x) = x^2")
plt.scatter(updates, [i**2 for i in updates],
            label="Gradient Descent Updates")

plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Gradient Descent")
plt.legend()
plt.grid()
plt.show()
