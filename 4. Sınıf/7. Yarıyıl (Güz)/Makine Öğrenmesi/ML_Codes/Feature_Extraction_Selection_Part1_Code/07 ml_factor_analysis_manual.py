import numpy as np
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt

# Adım 1: Iris veri setinin yüklenmesi ve merkezi hale getirilmesi
iris = load_iris()
X = iris.data
X_centered = X - np.mean(X, axis=0)

# Adım 2: Kovaryans matrisinin hesaplanması
cov_matrix = np.cov(X_centered, rowvar=False)

# Adım 3: Kovaryans matrisinin özdeğer ve özvektörlerinin hesaplanması
eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

# Adım 4: En büyük özdeğerlere göre sıralama ve seçim
sorted_indices = np.argsort(eigenvalues)[::-1]
eigenvalues = eigenvalues[sorted_indices]
eigenvectors = eigenvectors[:, sorted_indices]

# Adım 5: Seçilen faktör sayısı (örneğin 2 faktör)
n_factors = 2
selected_eigenvectors = eigenvectors[:, :n_factors]

# Adım 6: Faktör yüklerinin hesaplanması
factor_loadings = selected_eigenvectors * np.sqrt(eigenvalues[:n_factors])

# Adım 7: Verilerin yeni faktörlere projekte edilmesi
X_factors = np.dot(X_centered, factor_loadings)

# Adım 8: Faktörlerin görselleştirilmesi
plt.figure(figsize=(8, 6))
plt.scatter(X_factors[:, 0], X_factors[:, 1], c=iris.target, cmap='viridis', edgecolor='k')
plt.xlabel('Faktör 1')
plt.ylabel('Faktör 2')
plt.title('Manuel Faktör Analizi (Iris Veri Seti)')
plt.colorbar(label='Sınıf Etiketi')
plt.show()

# Adım 9: Faktör yükleri matrisinin yazdırılması
print("Faktör Yükleri Matrisi:")
print(factor_loadings)
