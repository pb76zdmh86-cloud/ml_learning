import numpy as np
from sklearn.model_selection import train_test_split

def mae(predictions, prices):
    return np.abs(predictions - prices).mean()

def mse(predictions,prices):
    return ((predictions - prices) ** 2).mean()

areas = np.array([28, 32, 37, 42, 46, 51, 55, 60, 64, 69, 75, 82])
prices = np.array([3.1, 3.5, 3.6, 4.4, 4.5, 5.3, 5.0, 6.1, 6.4, 6.6, 7.5, 8.0])

x=areas.reshape(-1,1)
y=prices

x_train,x_test,y_train,y_test = train_test_split(
    x,
    y,
    test_size=0.25,
    random_state=42
)
print(y_test.shape, x_train.shape, x_test.shape, y_train.shape, y_test.shape)

mean_y_train = np.mean(y_train)
print(mean_y_train)
baseline_predictions = np.full(len(x_test), mean_y_train)
print(baseline_predictions)
print(mae(baseline_predictions, y_test),"baseline mae")
print(mse(baseline_predictions, y_test),"baseline mse")
