import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("data.csv", delimiter=",")
X, y = data[:, :2], data[:, 2]

def plot_points(ax):
    ax.scatter(*X[y == 1].T, c="blue", edgecolor="k", label="class 1")
    ax.scatter(*X[y == 0].T, c="red",  edgecolor="k", label="class 0")
    ax.set_xlim(-0.05, 1.05); ax.set_ylim(-0.1, 1.05)
    ax.set_xlabel("x1"); ax.set_ylabel("x2"); ax.legend()

fig, ax = plt.subplots(figsize=(6, 6))
plot_points(ax)
ax.set_title("data.csv")
plt.show()
