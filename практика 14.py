s = input('Введите строку, состоящую из 0 или 1: ')
state = 0 #0 - четное кол-во 1, полседний символ 0
#1 - четное число 1, последний символ 1
#2 - нечетное число 1, последний символ 0
#3 - нечетное число 1, последний символ 1
flag = False
for i in s:
    #обработка символа 0
    if i == '0':
        if (state == 0):
            state = 0
        elif (state == 1):
            state = 0
        elif (state == 2):
            state = 2
        elif (state == 3):
            state = 2
    #обработка символа 1
    elif i == '1':
        if (state == 0):
            state = 2
        elif (state == 1):
            print('Не принимается')
            flag = True
            break
        elif (state == 2):
            state = 1
        elif (state == 3):
            print('Не принимается')
            flag = True
            break
    else:
        print('Не принимается')
        flag = True
        break
if (flag == True):
    print()
else:
    if (state == 0):
        print('Принимается')
    else:
        print('Не принимается')


