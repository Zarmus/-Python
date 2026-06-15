#Поностью написанный код из примера
from tensorflow.keras.datasets import mnist
(train_images, train_labels), (test_images, test_labels) = mnist.load_data()
from tensorflow import keras
from tensorflow.keras import layers
model = keras.Sequential([#линейная полседовательность слоев
    layers.Dense(512, activation='relu'), #полносвязный слой с 512 нейронами.
    layers.Dense(10, activation='softmax') # выходной слой с 10(по числу классов) нейронами
    #softmax - превращает выводы в вероятности, сумма равна 1
])
model.compile(optimizer='rmsprop',#оптимизатор с адаптивной скоростью обучения
              loss='sparse_categorical_crossentropy',
#sparse_categorical_crossentropy - функция потерь многоклассовой классификации, метки даны как целые числа (0-9)
#штрафует за неверные предсказывания
              metrics=['accuracy'])

train_images = train_images.reshape((60000, 28*28))#преоброзование в 2d массив
train_images = train_images.astype('float32') / 255
#astype('float32')/255 - приводим значения пикселей к типу float32 и нормализуем в диапазоне [0,1]
test_images = test_images.reshape((10000, 28*28))
test_images = test_images.astype('float32') / 255
model.fit(train_images, train_labels, epochs=5, batch_size=128)
#epochs=5 - полный проход по всем обучающим данным
#batch_size=128 - обновление весов после каждых 128 примеров

test_digits = test_images[0:10] #первые 10 изображений
predictions = model.predict(test_digits)#возвращает вероятности для каждого из 10 изображений
print(predictions[0])
print(predictions[0].argmax()) #возвращает индекс максимального элемента
print(predictions[0][7]) #вероятность того, что 1-ое изображение - цифра 7
print(test_labels[0])
#оценка на всем тестовом наборе
test_loss, test_acc = model.evaluate(test_images, test_labels)
print(f"test_acc: {test_acc}")