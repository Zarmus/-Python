x0 = int(input('Введите начальное значение: '))
n = int(input('Сколько чисел вывести: '))
a = 35423
b = 3455
m = 2**32
def generate(x, count):
    if (count == 0):#больше чисел не нужно
        return #выходим из функции
    new_x = (a * x + b) % m #генерируем новое число
    print(new_x)
#вызываем эту же функцию с новым числом и уменьшенным счетчиком
    generate(new_x, count - 1)
generate(x0, n)

