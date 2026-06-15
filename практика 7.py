import numpy as np
import matplotlib.pyplot as plt
#вариант 9
A = 0.7
w0 = 0.35
phi0 = 0.15
delta = 0.09
T0 = 0.01
n = 5000

t = np.arange(0, T0*n, T0)#массив времени
w_zt = np.sqrt(w0**2 - delta**2)
phi = w_zt * t +phi0
y = A * np.exp(-delta * t) * np.sin(phi) #уравнение затухающего колебания
plt.plot(t, y)
plt.title('Затухающие колебания')
plt.xlabel('Время, t')
plt.ylabel('Амплитуда')
plt.show()


