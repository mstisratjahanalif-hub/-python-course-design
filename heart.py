import math
import matplotlib.pyplot as plt

x_values = []
y_values = []

# -1.8 theke 1.8 porjonto x neya
for i in range(-1800, 1801):
    x = i / 1000

    # Ei formula tai heart er dag-dag shape banay
    y = (x ** 2) ** (1/3) + 0.9 * math.sqrt(3.3 - x ** 2) * math.sin(9.4 * math.pi * x)

    x_values.append(x)
    y_values.append(y)

plt.figure(figsize=(6, 6))
plt.plot(x_values, y_values, color='red', linewidth=1)

plt.xlim(-3, 3)
plt.ylim(-2, 3)
plt.text(-2.7, 2.6, "LOVE = 9.4s")

plt.show()