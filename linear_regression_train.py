import numpy as np

x = np.array([1., 2., 3., 4., 5., 6.])
y = np.array([5., 8., 11., 14., 17., 20.])

w = 0.0
b = 0.0

n = 0.01
k=0
for i in range(2001):
    pred = w * x + b
    error = np.mean((pred - y)**2)
    der_w = 2 * np.mean(x * (pred - y))
    der_b = 2 * np.mean(pred - y)
    new = w - n * der_w
    new_b = b - n * der_b
    b = new_b
    w = new
    k+=1
    if k == 100:
        mse = np.mean((w * x + b - y)**2)
        print(i, new, new_b, mse)
        k = 0

x_test = np.array([7., 8., 10., 15.])
pred_2 = w * x_test + b
print(pred_2)