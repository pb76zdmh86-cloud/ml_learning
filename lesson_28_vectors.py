import numpy as np
def mae(predictions, prices):
    return np.abs(predictions - prices).mean()
apartment = np.array([45, 2, 6])
weights = np.array([0.08, 0.30, -0.10])
bias = 0.5
predictions = np.array([])
predictions = np.append(predictions, apartment*weights).sum()+bias
print(predictions)
predictions_2 = np.array([])
predictions_2 = np.dot(apartment, weights) + bias
print(predictions_2)
#########2#######
X = np.array([
    [45, 2, 6],
    [30, 1, 10],
    [60, 2, 4]])
print(X @ weights + bias)  # 4.1
print(X[1] @ weights + bias)  # 3.2
print(X[2] @ weights + bias)  # 4.3
print(X.shape)
########3######
y = np.array([4.0, 2.5, 5.2])
predictions = X @ weights + bias
print(predictions-y)
MAE = mae(predictions, y)
print(MAE*1_000_000, "MAE")