A = [
    [2.0, 1.0, 4.0, 16.0],
    [3.0, 2.0, 1.0, 10.0],
    [1.0, 3.0, 3.0, 16.0]
]
n = 3
# i - номер строки
# j - номер строки, которую хотим изменить
# k - номер столбца, с которвм работаем в нутри строки

for i in range(n):
    norm = A[i][i] #нормализируем строку i
    for k in range(i, n+1):
        A[i][k] = A[i][k] / norm
    #обнуление строк ниже i
    for j in range(i+1, n):
        port = A[j][i]
        for k in range(i, n+1):
            A[j][k] = A[j][k] - port * A[i][k]
print(A)
x = [0, 0, 0]
for i in range(n-1, -1, -1):
    total = A[i][n]
    for k in range(i+1, n):
        total = total - A[i][k] * x[k]
    x[i] = total
print('Ответ: ', x)





