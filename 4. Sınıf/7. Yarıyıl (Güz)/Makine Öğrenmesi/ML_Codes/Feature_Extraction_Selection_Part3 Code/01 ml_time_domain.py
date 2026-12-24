import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import skew, kurtosis

# Örnek sinyal oluşturma
fs = 1000  # Örnekleme frekansı (Hz)
t = np.linspace(0, 1, fs, endpoint=False)  # Zaman vektörü
signal = 0.5 * np.sin(2 * np.pi * 50 * t) 
signal += 0.3 * np.sin(2 * np.pi * 120 * t) 
signal += 0.1 * np.random.randn(len(t))

# Örnek sinyalin grafiği
plt.figure(figsize=(10, 4))
plt.plot(t, signal)
plt.title("Örnek Sinyal")
plt.xlabel("Zaman [s]")
plt.ylabel("Genlik")
plt.show()

# Zaman Domeni Özellikleri
mean_val = np.mean(signal)
std_val = np.std(signal)
skew_val = skew(signal)
kurt_val = kurtosis(signal)
rms_val = np.sqrt(np.mean(signal**2))

print("Zaman Domeni Özellikleri:")
print(f"Ortalama: {mean_val:.2f}") 
print(f"Standart Sapma: {std_val:.2f}") 
print(f"Çarpıklık: {skew_val:.2f}") 
print(f"Basıklık: {kurt_val:.2f}") 
print(f"RMS: {rms_val:.2f}")
