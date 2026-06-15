import numpy as np
from keras.models import Sequential
from keras.layers import Dense

X = np.random.rand(1000, 20)
y = np.random.randint(2, size=(1000,1))

model = Sequential()
model.add(Dense(128, input_dim=20, activation='tanh'))
model.add(Dense(1, activation='softmax'))

model.compile(loss='binary_crossentropy', optimizer='rmsprop', metrics=['accuracy'])
model.fit(X, y, epochs=10, batch_size=32)
loss, accuracy = model.evaluate(X, y)
print(f'Loss: {loss}, Accuracy: {accuracy}')