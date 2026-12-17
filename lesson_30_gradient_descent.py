import numpy as np

def worst_index(errors):
    min = errors[0]
    position = 0
    for i, x in enumerate(errors):
        if min < abs(x):
            min = abs(x)
            position = i
    return min,position

x = np.array([1.0, 2.0, 3.0])
y = np.array([3.0, 5.0, 7.0])

w = 0.0
b = 0.0
lr = 0.05

predictions = w * x + b
errors = predictions - y
mse_before = np.mean(errors ** 2)

#print( errors)
#print( mse_before)

grad_b = 2 * np.mean(errors)
grad_w = 2 * np.mean(errors * x)
#print(grad_b, grad_w)
for i in range(1,201):
    predictions = w * x + b
    errors = predictions - y
    grad_b = 2 * np.mean(errors)
    grad_w = 2 * np.mean(errors * x)
    w = w - lr * grad_w
    b = b - lr * grad_b
    predictions = w * x + b
    errors_2= predictions - y
    mse_after = np.mean(errors_2 ** 2)
    
    if i==1 or i==10 or i==50 or i==200:
        print(errors_2)
        print(mse_after)
print(w)
print(b)
x=4
prediction = w * x + b
print(prediction)

#def worst_predictions(errors):
errors_3=[0.2, -1.4, 1.4, 0.1]
min=errors_3[0]

