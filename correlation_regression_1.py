import math

x = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
y = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]

mean_x = sum(x) / len(x)
mean_y = sum(y) / len(y)

numerator = sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y))

denominator = math.sqrt(
    sum((a - mean_x) ** 2 for a in x) *
    sum((b - mean_y) ** 2 for b in y)
)

r = numerator / denominator

print(f"{r:.3f}")
