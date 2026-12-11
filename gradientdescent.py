import numpy as np
import matplotlib.pyplot as plt

def gradient_descent(learning_rate):

    w = 0.0
    losses = []

    for i in range(50):

        loss = (w - 5) ** 2
        gradient = 2 * (w - 5)

        losses.append(loss)

        w = w - learning_rate * gradient

    return losses


loss_001 = gradient_descent(0.01)
loss_01 = gradient_descent(0.1)
loss_005 = gradient_descent(0.05)

print("Learning Rate 0.01")
print("Initial Loss:", loss_001[0])
print("Final Loss:", loss_001[-1])

print("\nLearning Rate 0.1")
print("Initial Loss:", loss_01[0])
print("Final Loss:", loss_01[-1])

print("\nLearning Rate 0.05")
print("Initial Loss:", loss_005[0])
print("Final Loss:", loss_005[-1])

plt.plot(loss_001, label="Learning Rate 0.01")
plt.plot(loss_01, label="Learning Rate 0.1")
plt.plot(loss_005, label="Learning Rate 0.05")

plt.xlabel("Iterations")
plt.ylabel("Loss")
plt.title("Gradient Descent Comparison")

plt.legend()
plt.grid()

plt.savefig("loss_plot.png")
plt.show()
