x = 3
y = 11

w = 2
b = 1

n = 0.01

pred = w * x + b

error = (pred - y )**2

der_w = 2 * x * (pred - y)

der_b = 2 * (pred - y)

new_w = w - n * der_w
new_b = b - n * der_b

new_pred = new_w * x + new_b

new_error = (new_pred - y)**2



