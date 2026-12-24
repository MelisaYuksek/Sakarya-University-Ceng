import cv2
import numpy as np
from skimage import io
import matplotlib.pyplot as plt

# Örnek bir görüntü yükleme
image_url = "renk_ozellikleri.png"
image = io.imread(image_url)
image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)  # BGR formatına dönüştürme

# Görüntünün gösterimi
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.axis('off')
plt.title("Orijinal Görüntü")
plt.show()

# 1. Renk Histogramları
# Her bir renk kanalı için histogramları hesaplayalım
def color_histogram(image):
    histogram_features = []
    color = ('b', 'g', 'r')  # BGR formatında
    for i, col in enumerate(color):
        hist = cv2.calcHist([image], [i], None, [256], [0, 256])
        hist = cv2.normalize(hist, hist).flatten()  # Normalize ederek bir vektör haline getiriyoruz
        histogram_features.extend(hist)
    return histogram_features

hist_features = color_histogram(image)

# Histogram sonuçlarını görselleştirme
plt.figure(figsize=(10, 5))
colors = ['blue', 'green', 'red']
for i, color in enumerate(colors):
    plt.plot(hist_features[i*256:(i+1)*256], color=color)
plt.title("Renk Histogramları")
plt.xlabel("Piksel Değeri")
plt.ylabel("Yoğunluk")
plt.show()

# 2. Renk Momentleri
# Renk momentleri: Ortalama, Varyans, Çarpıklık (Mean, Variance, Skewness) hesaplanması
def color_moments(image):
    moments = []
    # Görüntüyü BGR kanallarına ayıralım
    for i in range(3):  # BGR sırasıyla kanalları dolaşır
        channel = image[:, :, i]
        mean = np.mean(channel)  # Ortalama
        variance = np.var(channel)  # Varyans
        skewness = np.mean((channel - mean)**3) / (np.std(channel)**3 + 1e-10)  # Çarpıklık
        moments.extend([mean, variance, skewness])
    return moments

moment_features = color_moments(image)

print("Renk Histogram Özellikleri (İlk 10 değer):", hist_features[:10])
print("Renk Moment Özellikleri (Ortalama, Varyans, Çarpıklık - BGR):", moment_features)
