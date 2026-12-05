import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

def mse(predictions, prices):
    return ((predictions - prices) ** 2).mean()
def mae(predictions, prices):
    return np.abs(predictions - prices).mean()

areas = np.array([28, 32, 37, 42, 46, 51, 55, 60, 64, 69, 75, 82])
prices = np.array([3.1, 3.5, 3.6, 4.4, 4.5, 5.3, 5.0, 6.1, 6.4, 6.6, 7.5, 8.0])

x=areas.reshape(-1, 1)
y=prices

x_train, x_test, y_train, y_test = train_test_split(
    x,
    y,
    test_size=0.25,
    random_state=42
)
print(y_test.shape, x_train.shape, x_test.shape, y_train.shape, y_test.shape)

mean_y_train = np.mean(y_train)
mean_price = y_train.mean()
baseline_predictions = np.full(len(x_test), mean_price)
print(baseline_predictions)

model = LinearRegression()
model.fit(x_train, y_train)
predictions = model.predict(x_test)
print(predictions)

print(mse(baseline_predictions, y_test),"baseline mse")
print(mae(baseline_predictions, y_test),"baseline mae")

print(mse(predictions, y_test),"model mse")
print(mae(predictions, y_test),"model mae")

for area, real_price, baseline, predicted in zip(
    x_test.ravel(), y_test, baseline_predictions, predictions
):
    print(f"{area} м² | факт: {real_price:.2f} | база: {baseline:.2f} | модель: {predicted:.2f}")
print(mae(baseline_predictions, y_test)-mae(predictions, y_test))