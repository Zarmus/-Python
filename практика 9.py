import random
def game(x, y, z):
    rounds = 0  #счетчик раундов
#пока у всех 3-х игроков есть жетон, игра продолжается
    while(x > 0 and y > 0 and z > 0):
        rounds += 1
#в начале раунда все игроки ставят по одному жетону
        x = x - 1
        y = y - 1
        z = z - 1
#после ставки идет бросок кубика
        num = random.randint(1, 6)
        if (num == 4): #выпало 4 или 1 - победитель 1-ый
            winner = 1
            x = x + 3
        elif (num == 5):#выпало 5 или 2 - победитель 2-ой
            winner = 2
            y = y + 3
        elif (num == 6):#выпало 6 или 3 - победитель 3-ий
            winner = 3
            z = z + 3
        else:
            if num == 1:
                x = x + 3
            elif num == 2:
                y = y + 3
            elif num == 3:
                z = z + 3
    return rounds # выводим сколько раундов прошло до того, как кто-то проиграл
n = 10000 #кол-во симуляций игр
total_rounds = 0
for i in range(n): #повторяем симуляцию n раз
    result = game(1, 2, 3) # запкскаем игру
    total_rounds += result #суммируем результаты
average = total_rounds / n #находим  среднее арифмитическое
print(average)

