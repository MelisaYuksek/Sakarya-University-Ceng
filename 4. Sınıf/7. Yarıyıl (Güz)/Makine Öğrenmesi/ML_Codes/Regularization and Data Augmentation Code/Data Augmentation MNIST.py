import tensorflow as tf
from tensorflow.keras.datasets import mnist
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Flatten

# MNIST veri seti yükleniyor.
(x_train, y_train), (x_test, y_test) = mnist.load_data()
# Normalizasyon ve 4D şekillendirme
# 4D olmasının sebebi: ImageDataGenerator gibi veri artırma işlemleri
# girdi verisinin 4 boyutlu olmasını bekler. (num_samples, height, width, channels)
x_train = x_train.reshape(-1, 28, 28, 1) / 255.0
x_test = x_test.reshape(-1, 28, 28, 1) / 255.0

# Veri artırma için ImageDataGenerator ayarı yapılıyor.
datagen = ImageDataGenerator(
    rotation_range=10,       # Rastgele dönüşler
    width_shift_range=0.1,   # Yatay kaydırma
    height_shift_range=0.1,  # Dikey kaydırma
    zoom_range=0.1           # Rastgele yakınlaştırma
)

# Veri artırma eğitim verisetine uygulanıyor
datagen.fit(x_train)

# DNN Modeli oluşturuluyor
model = Sequential()
# Görüntüleri düzleştirerek vektöre dönüştürür
model.add(Flatten(input_shape=(28, 28, 1)))
model.add(Dense(128, activation='relu'))
model.add(Dense(64, activation='relu'))
model.add(Dense(32, activation='relu'))
model.add(Dense(10, activation='softmax'))

# Modeli derleyin
model.compile(optimizer='adam', 
              loss='sparse_categorical_crossentropy', 
              metrics=['accuracy'])

# Modeli veri artırma ile eğitin
# Flatten katmanı modelin ilk katmanı olarak (28, 28, 1) olarak kabul eder ve 
# veri artırma sırasında doğrudan datagen.flow ile çalışır.
model.fit(datagen.flow(x_train, y_train, batch_size=32), 
          epochs=5, 
          validation_data=(x_test, y_test))

# Modeli değerlendirin
loss, accuracy = model.evaluate(x_test, y_test)
print(f"Test Kayıp: {loss}, Test Doğruluk: {accuracy}")
