import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import FactorAnalysis
from sklearn.datasets import load_iris

# Adım 1: Iris veri setinin yüklenmesi
iris = load_iris()
X = iris.data

# Adım 2: Faktör analizinin uygulanması (2 faktör)
fa = FactorAnalysis(n_components=2, random_state=0)
X_fa = fa.fit_transform(X)

# Adım 3: Sonuçların görselleştirilmesi
plt.figure(figsize=(8, 6))
plt.scatter(X_fa[:, 0], X_fa[:, 1], c=iris.target, 
            cmap='viridis', edgecolor='k')
plt.xlabel('Faktör 1')
plt.ylabel('Faktör 2')
plt.title('Faktör Analizi (Iris Veri Seti)')
plt.colorbar(label='Sınıf Etiketi')
plt.show()

# Adım 4: Faktör yükleri matrisinin yazdırılması
print("Faktör Yükleri Matrisi:")
print(fa.components_)
