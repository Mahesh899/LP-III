import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return (x + 3)**2

def df(x):
    return 2 * (x + 3)

x = 2.0
learning_rate = 0.1
epochs = 50

x_history = [x]
y_history = [f(x)]

print("Starting Gradient Descent...\n")
for i in range(epochs):
    grad = df(x)
    x = x - learning_rate * grad
    y = f(x)
    x_history.append(x)
    y_history.append(y)
    
    print(f"Iteration {i+1:2d}: x = {x:.6f}, f(x) = {y:.6f}, gradient = {grad:.6f}")

print("Local minimum occurs at:")
print(f"x = {x:.6f}, f(x) = {f(x):.6f}")

plt.figure(figsize=(7, 4))
x_vals = np.linspace(-6, 4, 100)
y_vals = f(x_vals)
plt.plot(x_vals, y_vals, label='y = (x + 3)^2', color='blue')
plt.scatter(x_history, y_history, color='red', label='Gradient descent steps')
plt.title('Gradient Descent to find local minima')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()
plt.grid(True)
plt.show()
