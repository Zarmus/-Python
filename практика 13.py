state = 0 #начальное состояние
s = input('введите строку:')
flag = False
for i in s:
    #проверка на допустимые символы
    if i not in 'abc':
        print('Неправильные символы, введите a, b или c')
        flag = True
        break
    #правила переходов
    if (state == 0 and i == 'a'):
        state = 1
    elif (i == 'b' and state == 1):
        state = 2
    elif (i == 'b' and state == 2):
        state = 4
    elif (i == 'c' and state == 2):
        state = 3
    elif (i == 'b' and state == 4):
        state = 1
    elif state == 3:
        state = 0
    else: #если ни одно правило не подошло, выходим из цикла
        print('Строка непринимается')
        flag = True
        break
if (flag == True):
    print()
else:
    if (state == 4):
        print('Строка принимается', s)
    else:
        print('Строка непринимается')




