import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

def mse(predictions, prices):
    return ((predictions - prices) ** 2).mean()
def mae(predictions, prices):
    return np.abs(predictions - prices).mean()

areas = np.array([28, 32, 37, 42, 46, 51, 55, 60, 64, 69, 75, 82])
prices = np.array([3.1, 3.5, 3.6, 4.4, 4.5, 5.3, 5.0, 6.1, 6.4, 6.6, 7.5, 8.0])


X = areas.reshape(-1, 1) #linear regression models in scikit-learn expect the input features to be in a 2D array format, where each row represents a sample and each column represents a feature. The reshape(-1, 1) method is used to convert the 1D array of areas into a 2D array with one column, making it compatible with the model's requirements.
y = prices

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)#devide the dataset into training and testing sets, with 25% of the data reserved for testing. The random_state parameter ensures that the split is reproducible.

print(y_test)
print(X_train.shape, X_test.shape, y_train.shape, y_test.shape)

mean_y_train = np.mean(y_train)
mean_price = y_train.mean()
baseline_predictions = np.full(len(X_test), mean_price)
print(baseline_predictions)
print(mse(baseline_predictions, y_test),"baseline mse")
print(mae(baseline_predictions, y_test),"baseline mae")
model = LinearRegression()
model.fit(X_train, y_train)#linear regression model is trained using the training data (X_train and y_train). The fit method estimates the coefficients of the linear equation that best fits the training data.
predictions = model.predict(X_test)#linear regression model is used to make predictions on the test data (X_test). The predict method applies the learned coefficients to the input features to generate predicted values.
print(predictions)
print(mse(predictions, y_test),"model mse")
print(mae(predictions, y_test),"model mae")
print("w:", model.coef_[0],"-coefficient of area")
print("b:", model.intercept_,"-coefficient of the model")
print(mae(baseline_predictions, y_test)-mae(predictions, y_test),"mae improvement")