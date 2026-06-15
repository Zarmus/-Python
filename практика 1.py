from math import *
import matplotlib.pyplot as plt
R = 0.3
r = 0.1
f = 0
res = []
X = []
Y = []
f = 0
while(f <= 30):
    x = (R - r) * cos(f) + r * cos(f - r / R * f)
    y = (R - r) * sin(f) - r * sin(f - r / R * f)
    f += 0.01
    f = round(f,2)
    X.append(x)
    Y.append(y)
    res.append([x,y])
#print(res)
plt.plot(X, Y)
plt.show()


