#импорт необходимых библиотек
import numpy as np
from keras.datasets import cifar10
from keras.models import Sequential
from keras.layers import Dense, Flatten, Activation
from keras.layers import Dropout
from tensorflow.keras.layers import Conv2D, MaxPooling2D
from keras.utils import to_categorical
from keras.optimizers import SGD
import matplotlib.pyplot as plt

np.random.seed(42)
(X_train, y_train), (X_test, y_test) = cifar10.load_data()
#CIFAR-10 классы
class_names = ['airplane', 'automobile', 'bird', 'cat', 'deer','dog', 'frog', 'horse', 'ship', 'truck']
#Создаем новую фигуру
plt.figure(figsize=(15,15))

#Покрутить первые 25 изображений
for i in range(64):
    #Создаем подсюжет (subplot) для каждого изображения
    plt.subplot(8, 8, i+1)
    plt.xticks([])
    plt.yticks([])
    plt.grid(False)
#показать изображение
    plt.imshow(X_train[i])
#установить метку в качестве заголовка
    plt.title(class_names[y_train[i][0]], fontsize=12)
#Показать изображение
plt.show()
#размер мини-выборки
batch_size = 32
#количество классов изображений
nb_classes = 10
#количество эпох для обучения
nb_epoch = 25
#Размер изображений
img_rows, img_cols = 32, 32
#Количество каналов в изображении: RGB
img_channels = 3

#нормализуем данные
X_train = X_train.astype('float32')
X_test = X_test.astype('float32')
X_train /= 255
X_test /= 255
#Преобразуем метки в категории
Y_train = to_categorical(y_train, nb_classes)
Y_test = to_categorical(y_test, nb_classes)
#Создаем последовательную модель
model = Sequential()
#Первый сверточный слой
model.add(Conv2D(32, (3,3), activation='relu', padding='same'))
#первый слой подвыборки
model.add(MaxPooling2D(pool_size=(2,2)))
#слой регуляризации Dropout
model.add(Dropout(0.25))
#третий сверточный слой
model.add(Conv2D(64, (3,3), padding='same', activation='relu'))
#четвертый сверточный слой
model.add(Conv2D(64, (3,3), padding='same', activation='relu'))
#второй слой подвыборки
model.add(MaxPooling2D(pool_size=(2,2)))
#слой регуляризации Dropout
model.add(Dropout(0.25))
#слой преоброзования данных из 2D представления в плоское
model.add(Flatten())
#полносвязный слой для классификации
model.add(Dense(512, activation='relu'))
#слой регуляризации Dropout
model.add(Dropout(0.5))
#выходной полносвязный слой
model.add(Dense(nb_classes, activation='softmax'))
#задаем параметрыы оптимизации
sgd = SGD(learning_rate=0.01, momentum=0.9, nesterov=True)
model.compile(loss='categorical_crossentropy', optimizer=sgd, metrics=['accuracy'])

#обучаем модель
history = model.fit(X_train, Y_train,
                    batch_size=batch_size,
                    epochs=nb_epoch,
                    validation_split=0.1,
                    shuffle=True,
                    verbose=2)
scores = model.evaluate(X_test, Y_test, verbose=0)
print(f"Точность работы на тестовых данных: %.2f%%" % (scores[1]*100))
#подвести итог history для точности (accuracy)
plt.plot(history.history['accuracy'])
plt.plot(history.history['val_accuracy'])
plt.title('model accuracy')
plt.ylabel('accuracy')
plt.xlabel('epoch')
plt.legend(['Train', 'Validation'], loc='upper left')
plt.show()
#подвести итог history для точности (loss)
plt.plot(history.history['loss'])
plt.plot(history.history['val_loss'])
plt.title('model loss')
plt.ylabel('loss')
plt.xlabel('epoch')
plt.legend(['Train', 'Validation'], loc='upper left')
plt.show()