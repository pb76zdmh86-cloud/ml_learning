import numpy as np

y = [5, 8, 3, 10, 15]
pred = [4, 6, 5, 7, 14]

def worst_prediction(y, pred):
    max_er = 0
    current_index = 0
    for index in range(len(y)):
        errors = abs(y[index] - pred[index])
        if max_er < errors:
            max_er = errors
            current_index = index
    return max_er, current_index



x = np.array([3., 4.])
y = np.array([6., 9.])

w = 3
n = 0.002

for i in range(201):
    gradients = np.mean((w * x - y) * 2 * x)

    new_w = w - n * gradients

    new_y = new_w * x

    mse = np.mean((y - new_y)**2)

    w = new_w
    #print(i,w,mse)
   
    