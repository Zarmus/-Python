import numpy as np
import matplotlib.pyplot as plt
alpha = 0.5 #скорость роста
beta = 0.02 #скорость умен. жертв при встрече с хищниками
gamma = 0.5 #скорость умирания хищников
delta = 0.02 #скорость роста хищника
x0 = 40 #начальная численность жертв
y0 = 9 #начальна численность хищников
tmax = 100 #макс. время моделирования
h = 0.01 #шаг
t = np.arange(0, tmax, h)
x = np.zeros(len(t)) #массив для численности жертв
y = np.zeros(len(t)) #массив для численности хищников
x[0] = x0 #начальное значение жертв
y[0] = y0 #начальное значение хищников
for i in range(len(t)-1): #метод Эйлера
    x[i+1] = x[i] + h*(alpha*x[i] - beta*x[i]*y[i])
    y[i+1] = y[i] + h*(-gamma*y[i] + delta*x[i]*y[i])

plt.plot(t, x, label='Жертвы')
plt.plot(t, y, label='Хищниики')
plt.title('Модель Хищник-Жертва')
plt.xlabel('Время')
plt.ylabel('Численность')
plt.show()