import numpy as np


inputs = np.array([3, -2, 0, -1.5])
weights = np.array([1, 2, 3, 4])
bias = 1


z = np.dot(weights, inputs) + bias


output = np.tanh(z)

print("Potential (z):", z)
print("Output (tanh(z)):", output)
