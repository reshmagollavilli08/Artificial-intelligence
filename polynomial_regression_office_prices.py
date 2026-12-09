import sys
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

data = sys.stdin.read().strip().split()

F = int(data[0])
N = int(data[1])

index = 2
X = []
Y = []

for i in range(N):
    row = list(map(float, data[index:index + F + 1]))
    X.append(row[:F])
    Y.append(row[F])
    index += F + 1

T = int(data[index])
index += 1

test = []

for i in range(T):
    row = list(map(float, data[index:index + F]))
    test.append(row)
    index += F

poly = PolynomialFeatures(degree=3)

X_poly = poly.fit_transform(X)
test_poly = poly.transform(test)

model = LinearRegression()
model.fit(X_poly, Y)

predictions = model.predict(test_poly)

for p in predictions:
    print(f"{p:.2f}")
