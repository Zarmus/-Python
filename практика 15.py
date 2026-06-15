import matplotlib.pyplot as plt
def draw(x1, y1, x2, y2, x3, y3, depth):
    if depth == 0:
        x = [x1, x2, x3, x1]
        y = [y1, y2, y3, y1]
        plt.plot(x, y, color='r')
    if depth > 0:
        #середины сторон
        m12 = ((x1 + x2)/ 2, (y1 + y2)/ 2)
        m23 = ((x2 + x3)/ 2, (y2 + y3)/ 2)
        m31 = ((x1 + x3)/ 2, (y1 + y3)/ 2)
        #рекурсивный вызов трех маленьких треугольников
        draw(x1, y1, m12[0], m12[1], m31[0], m31[1], depth-1)
        draw(m12[0], m12[1], x2, y2, m23[0], m23[1], depth-1)
        draw(m31[0], m31[1], m23[0], m23[1], x3, y3, depth-1)


x1, y1 = 0, 1 # верхняя вершина
x2, y2 = -0.5, 0 #левая нижняя вершина
x3, y3 = 0.5, 0 #правая нижняя вершина
draw(x1, y1, x2, y2, x3, y3, 4)
plt.axis('equal') #для того, чтобы изображение не растягивалось
plt.show()
