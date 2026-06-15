from math import *
import matplotlib.pyplot as plt
Ax = 5
Ay = 15
wx = 3
wy = 1


X = []
Y = []
for t in range(1, 100):
    x = Ax * sin(wx * t)
    y = Ay * sin(wy*t)
    X.append(x)
    Y.append(y)
plt.plot(X, Y)
plt.show()
