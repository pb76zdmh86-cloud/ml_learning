import numpy as np

rng = np.random.default_rng(42)
areas = np.linspace(0, 10, 100)
noise = rng.normal(0, 1.5, len(areas))
prices = 4 * areas + 7 + noise

avg_value = np.mean(noise)
variance = np.mean((noise - avg_value)**2)
std = np.sqrt(variance)
std_2 = np.std(noise)


indices = rng.permutation(len(prices))
prices_2=prices[indices]
areas_2=areas[indices]
train_end = int(len(prices_2) * 0.70)
val_end = int(len(prices_2) * 0.85)
prices_2_train = prices_2[:train_end]
areas_2_train = areas_2[:train_end]

prices_2_val = prices_2[train_end:val_end]
areas_2_val = areas_2[train_end:val_end]

prices_2_test = prices_2[val_end:]
areas_2_test = areas_2[val_end:]

print(len(prices_2_train), len(prices_2_val), len(prices_2_test))

w = 0.0
b = 0.0
n = 0.01
epochs = 2000
best_val_mse = float("inf")
best_w = 0.0
best_b = 0.0
patience = 20
counter = 0

for i in range(epochs):
    y_pred = w * areas_2_train + b
    error = y_pred - prices_2_train
    w_grad = (2 / len(areas_2_train)) * np.dot(error, areas_2_train)
    b_grad = (2 / len(areas_2_train)) * np.sum(error)
    w -= n * w_grad
    b -= n * b_grad
    train_pred = w * areas_2_train + b
    train_mse = np.mean((train_pred - prices_2_train) ** 2)
    val_pred = w * areas_2_val + b
    val_mse = np.mean((val_pred - prices_2_val) ** 2)
    if val_mse < best_val_mse:
        best_val_mse = val_mse
        best_w = w
        best_b = b
        counter = 0
    else:
        counter += 1

    if counter >= patience:
         break
w = best_w
b = best_b
test_pred = w * areas_2_test + b
test_mse = np.mean((test_pred - prices_2_test) ** 2)
print(f"Test MSE: {test_mse}")