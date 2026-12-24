import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import FastICA

# Adım 1: Örnek veri oluşturma (karışık sinyaller)
np.random.seed(0)
n_samples = 2000
time = np.linspace(0, 8, n_samples)

# 2 bağımsız sinyal oluşturma
s1 = np.sin(2 * time)  # Sinüzoidal sinyal
s2 = np.sign(np.sin(3 * time))  # Kare dalga sinyali
S = np.c_[s1, s2]  # Sinyalleri birleştirme

# Sinyallere gürültü ekleme
S += 0.2 * np.random.normal(size=S.shape)

# Karıştırma matrisi
A = np.array([[1, 0.5], [0.5, 1]])  # Karıştırma matrisi

# Karışık sinyallerin oluşturulması
X = np.dot(S, A.T)

# Adım 2: ICA'nın uygulanması
ica = FastICA(n_components=2)
S_ica = ica.fit_transform(X)  # Bağımsız bileşenler
A_ica = ica.mixing_  # Tahmin edilen karıştırma matrisi

# Adım 3: Sonuçların görselleştirilmesi
plt.figure(figsize=(12, 8))

# Orijinal bağımsız sinyaller
plt.subplot(3, 1, 1)
plt.title("Orijinal Bağımsız Sinyaller")
plt.plot(S[:, 0], label="S1")
plt.plot(S[:, 1], label="S2")
plt.legend()

# Karışık sinyaller
plt.subplot(3, 1, 2)
plt.title("Karışık Sinyaller")
plt.plot(X[:, 0], label="Karışık Sinyal 1")
plt.plot(X[:, 1], label="Karışık Sinyal 2")
plt.legend()

# ICA ile elde edilen bağımsız bileşenler
plt.subplot(3, 1, 3)
plt.title("ICA ile Elde Edilen Bağımsız Bileşenler")
plt.plot(S_ica[:, 0], label="Tahmin Edilen S1")
plt.plot(S_ica[:, 1], label="Tahmin Edilen S2")
plt.legend()

plt.tight_layout()
plt.show()
