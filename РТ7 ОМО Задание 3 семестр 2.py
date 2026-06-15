from tensorflow import keras
from tensorflow.keras import layers
import tensorflow_datasets as tfds
import tensorflow as tf

#загрузка датасета
(food101_train, food101_test) = tfds.load(
    'food101', #название датасета
    split=['train[:10%]', 'validation[:10%]'], #загрузка только 10% от полного объема
    shuffle_files=True, #перемешивает файлы перед чтением
    as_supervised=True #возвращает пары (изображение, метка)
)

def preprocess(img, label): #предобработка
    img = tf.image.resize(img,(128, 128)) #изменяет размер всех изображений до 128 на 128 пикселей
    img = tf.cast(img, tf.float32) / 255 #нормализация (приводим знач. пикселей в диапазоне (0.0, 1.0)
    return img, label
food101_train = food101_train.map(preprocess).batch(64).prefetch(tf.data.AUTOTUNE)
food101_test = food101_test.map(preprocess).batch(64).prefetch(tf.data.AUTOTUNE)
#.map(preprocess) - применяем предобработку к каждому элементу
#batch(64) - группируем данные в батчи по 64 изображения
#prefetch(tf.data.AUTOTUNE) - загружаем след. батч в фоновом режиме
inputs = keras.Input(shape=(128, 128, 3))#входной слой(128 на 128 пикселей, 3 цветовой канал)
#Сверточные блоки(5 Conv2D + 4 MaxPooling2D)
x = layers.Conv2D(filters=32, kernel_size=3, activation='relu')(inputs)
x = layers.MaxPooling2D(pool_size=2)(x)
x = layers.Conv2D(filters=32, kernel_size=3, activation='relu')(x)
x = layers.MaxPooling2D(pool_size=2)(x)
x = layers.Conv2D(filters=64, kernel_size=3, activation='relu')(x)
x = layers.MaxPooling2D(pool_size=2)(x)
x = layers.Conv2D(filters=64, kernel_size=3, activation='relu')(x)
x = layers.MaxPooling2D(pool_size=2)(x)
x = layers.Conv2D(filters=128, kernel_size=3, activation='relu')(x)
x = layers.Flatten()(x) #превращаем многомерный тензор в одномерный вектор
#полносвязный слой с 101-им нейроном по число классов определяется кол. нейронов
outputs = layers.Dense(101, activation='softmax')(x)
model = keras.Model(inputs=inputs, outputs=outputs)
model.summary()
model.compile(optimizer='rmsprop',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])
model.fit(food101_train, epochs=20, validation_data=food101_test)
#validation_data=food101_test - оцениваем точность на тестовой выборке после каждой эпохи
test_los, test_acc = model.evaluate(food101_test)
print(f'Test accuracy: {test_acc:.3f}')