import numpy as np
def mae(predictions, prices):
    return np.abs(predictions - prices).mean()

def mse(predictions, prices):
    return ((predictions - prices) ** 2).mean()

appartements=np.array([30, 1, 10, 45, 2, 6, 60, 2, 4, 80, 3, 2, 50, 1, 8, 70, 3, 3])
appartements=appartements.reshape(-1,3)
print(appartements)
print(appartements.shape)
areas=appartements[:,0]
print(areas)

y_train = np.array([3., 4., 5., 6.])
y_test = np.array([4., 6., 8., 7.])
print(y_train.mean())
baseline_predictions = np.full(len(y_test), y_train.mean())
print(baseline_predictions)
print(mae(baseline_predictions, y_test)*1_000_000, "baseline mae")
print(mse(baseline_predictions, y_test), "baseline mse")
print(baseline_predictions-y_test)