from sklearn.linear_model import LinearRegression
import numpy as np
from sklearn.model_selection import train_test_split

def mae(predictions,prices):
    return ((predictions-prices)**2).mean()

X = np.array([
    [30, 10], [35, 4], [42, 8], [48, 3],
    [53, 9], [59, 5], [65, 2], [72, 7],
    [79, 4], [87, 6], [95, 3], [105, 8],
])
y = np.array([2.6, 3.9, 3.8, 5.0, 4.6, 5.7,
              6.6, 6.5, 7.6, 7.9, 9.0, 9.1])

x_train,x_test,y_train,y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(x_train)
print(x_test)
print(x_test.shape)

model = LinearRegression()
model.fit(x_train, y_train)
predictions = model.predict(x_test)
print(predictions)

print("Веса:", model.coef_)
print("Свободный член:", model.intercept_)

manuel_predictions = x_test @ model.coef_ + model.intercept_
print(manuel_predictions)
print(np.allclose(predictions, manuel_predictions))

squere_x_train=x_train[:,:1]
squere_x_test=x_test[:,:1]

model_2=LinearRegression()
model_2.fit(squere_x_train,y_train)
predictions_2 = model_2.predict(squere_x_test)

difference=mae(predictions,y_test)
difference_2=mae(predictions_2,y_test)

print(difference*1_000_000)
print(difference_2*1_000_000)