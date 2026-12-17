x = 3
y = 6
w = 3
n = 0.2

y_ = 3 * 3

L = (y_ - y)**2
for i in range(21):
    gradient = (w * x - y) * 2 * x

    new_w = w - n * gradient

    new_y = new_w * x

    w = new_w

    squared_error = (y - new_y)**2
    print(i,new_w,squared_error)
