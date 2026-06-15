import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap
def mandel(cx, cy, n): #проверяем одну точку комплексной плоскости
#cx - действительная часть числа C(координата по горизонтали)
#cy - мнимая часть (вертикальная координата), n - макс. кол-во итераций
    zx = 0.0
    zy = 0.0
    for i in range(n):
        #формула итераций
        zx_new = zx**2 - zy**2 + cx
        zy_new = 2*zx*zy + cy
        zx = zx_new
        zy = zy_new
        if zx**2 + zy**2 > 4.0: #условие выхода
            return i
    return n
#параметры изображения
n = 100
width = 800
height = 800
xmin = -2.0 #левая граница
xmax= 1.0 #правая граница
ymin = -1.5 #нижняя
ymax = 1.5 #верхняя
photo = np.zeros((width, height)) #пустой массив
#циклы по пикселям
for py in range (height):
    for px in range (width):
        #преоброзование пикселя в координаты
        x = xmin + (px / width) * (xmax - xmin)
#(xmax - xmin)- ширина области по X
        y = ymin + (py / height) * (ymax - ymin)
        res = mandel(x, y, n) #получаем количество итераций для (x,y)
        photo[px, py] = res #закидываем результат в массив
#photo[px, py] - 1-ый индекс горизонталь, 2-ой вертикаль
rainbow_cmap = plt.cm.jet
colors = rainbow_cmap(np.linspace(0, 1, 256))
colors[0] = [1.0, 0.75, 0.8, 1.0]
custom_cmap = ListedColormap(colors)
plt.imshow(photo, cmap = custom_cmap, extent = [xmin, xmax, ymin, ymax])
#plt.imshow - делает изображение из двумерного массива
#extent - задает реальные координаты для осей
plt.show()