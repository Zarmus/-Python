import numpy as np
from keras.models import Sequential
from keras.layers import Dense

#генерация данных
X = np.random.rand(1000, 20)
y = np.random.randint(2, size=(1000, 1))
#создание модели
model = Sequential()
model.add(Dense(64, input_dim=20, activation='relu'))
model.add(Dense(1, activation='sigmoid'))
#корреляция модели
model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
#обучение модели
model.fit(X, y, epochs=10, batch_size=32)
#оценка модели
loss, accuracy = model.evaluate(X, y)
print(f'Loss: {loss}, Accuracy: {accuracy}')

