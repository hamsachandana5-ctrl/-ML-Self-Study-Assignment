import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# Define variable
x = sp.Symbol('x')

# Question 12
f1 = 3*x**2 + 5*x + 2
print("Q12: Derivative of 3x² + 5x + 2:")
print(sp.diff(f1, x))

# Question 13
f2 = x**3 + 4*x**2 + 6*x + 5
print("\nQ13: Derivative of x³ + 4x² + 6x + 5:")
print(sp.diff(f2, x))

# Question 14
f3 = 2*x**2 + 3*x
derivative = sp.diff(f3, x)

print("\nQ14: Derivative at x = 2:")
print(derivative.subs(x, 2))

# Question 15: Gradient Descent
current_x = 4
learning_rate = 0.1
iterations = 5

print("\nQ15: Gradient Descent Updates:")

for i in range(iterations):
    gradient = 2 * current_x
    current_x = current_x - learning_rate * gradient
    print("Iteration", i + 1, ":", current_x)

# Question 16: Plot f(x) = x²
def f(value):
    return value**2

x_values = np.linspace(-1, 5, 100)
y_values = f(x_values)

plt.plot(x_values, y_values, label="f(x) = x²")

# Display Gradient Descent updates
current_x = 4

for i in range(iterations):
    plt.scatter(current_x, f(current_x))
    gradient = 2 * current_x
    current_x = current_x - learning_rate * gradient

plt.title("Gradient Descent for f(x) = x²")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid()
plt.show()