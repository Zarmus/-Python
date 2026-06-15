import random
def sim_1(n, k): #n - положение пропасти, k - начальная позиция сыщика
    pos = k #начальная позиция
    while(pos > 0 and pos < n):#цикл продолжается пока сыщик строго межде 0 и n
        num = random.randint(0, 1)
#если 1 - сыщик нашел Чиполлино, 0 - упал в пропасть
        if (num == 1):
            pos = pos + 1 #ход вправо
        else:
            pos = pos - 1 #ход влево
    if (pos == 0):
        return 1 #успех
    if (pos == n):
        return 0 #провал
n = 10 #граница
k = 5 #начальная позиция
num_trials = 10000 #кол-во моделирования игр
count = 0 #хранит в себе количество успешных исходов
for i in range(num_trials):
    if(sim_1(n, k) == 1):
        count+=1
P_exp = count / num_trials #вероятность = успехи / все игры
P_t = 1 - k/n
print('Теоретическая: ', P_t)
print('Экспериментальная: ', P_exp)
print('Разница: ', abs(P_t - P_exp))



