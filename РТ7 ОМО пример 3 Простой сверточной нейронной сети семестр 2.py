#Полный код из примера выше
from tensorflow import keras
from tensorflow.keras import layers
inputs = keras.Input(shape=(28, 28, 1))#входной слой (высота-28, ширина-28,цветовой канал-1(чб))

x = layers.Conv2D(filters=32, kernel_size=3, activation='relu')(inputs)
#filters=32 - 32 сверточных ядра будут обучены
#kernel_size=3 - размер яжра 3 на 3 пикселя
x = layers.MaxPooling2D(pool_size=2)(x)
#pool_size=2 - окно 2 на 2, выбирает макс. значениев каждом окне, уменьшая размерность в 2 раза 
x = layers.Conv2D(filters=64, kernel_size=3, activation='relu')(x)#64 фильра 3 на 3
x = layers.MaxPooling2D(pool_size=2)(x)
x = layers.Conv2D(filters=128, kernel_size=3, activation='relu')(x)#128 фильтров 3 на 3 
x = layers.Flatten()(x) 
#Flatten-превращает многомерный тензор в одномерный вектор. Из 128 карт 1 на 1 получаем 128 чисел.
outputs = layers.Dense(10, activation='softmax')(x) #полносвязный слой c 10 нейронам
model = keras.Model(inputs=inputs, outputs=outputs) #сборка модели
model.summary()#выводит таблицу со слоями, выходными формами и количеством обучаемых параметров
from tensorflow.keras.datasets import mnist
(train_images, train_labels), (test_images, test_labels) = mnist.load_data()
train_images = train_images.reshape((60000, 28, 28, 1))
train_images = train_images.astype('float32') / 255
test_images = test_images.reshape((10000, 28, 28, 1))
test_images = test_images.astype('float32') / 255
model.compile(optimizer='rmsprop',
# optimizer='rmsprop'- оптимизатор хорошо работает для KNN
              loss='sparse_categorical_crossentropy',
#loss='sparse_categorical_crossentropy' - функция потерь для многоклассовой классификации, когда метки даны как числы(0-9)
              metrics=['accuracy'])
model.fit(train_images, train_labels, epochs=5, batch_size=64)
test_loss, test_acc = model.evaluate(test_images, test_labels)
print(f'test_accuracy: {test_acc:.3f}')