import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Adım 1: Iris veri setinin yüklenmesi
iris = load_iris()
X = iris.data

# Adım 2: Verilerin ortalamasını çıkararak merkezi hale getirme
X_meaned = X - np.mean(X, axis=0)

# Adım 3: Kovaryans matrisinin hesaplanması
cov_matrix = np.cov(X_meaned, rowvar=False)

# Adım 4: Kovaryans matrisinin özdeğer ve özvektörlerinin hesaplanması
eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)
# özdeğer ve özvektörlerin yazdırılması
print("Özdeğerler:", eigenvalues)
print("Özvektörler:\n", eigenvectors)

# Adım 5: Özdeğerlerin sıralanması ve en yüksek iki özdeğerin seçilmesi
sorted_index = np.argsort(eigenvalues)[::-1] #büyükten küçüğe doğru sıralar
sorted_eigenvalues = eigenvalues[sorted_index]
sorted_eigenvectors = eigenvectors[:, sorted_index]

# İlk iki bileşene karşılık gelen özvektörlerin seçilmesi
n_components = 2
eigenvector_subset = sorted_eigenvectors[:, :n_components]

# Adım 6: Verinin seçilen özvektörler ile boyut indirgeme işlemi
X_reduced = np.dot(X_meaned, eigenvector_subset)

# Adım 7: Sonuçların görselleştirilmesi
plt.figure(figsize=(8, 6))
for i in range(len(iris.target_names)):
    plt.scatter(X_reduced[iris.target == i, 0], 
                X_reduced[iris.target == i, 1], 
                label=iris.target_names[i])

plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('PCA on Iris Dataset (Manually Computed)')
plt.legend()
plt.show()

# Özdeğerlerin ve özvektörlerin yazdırılması
print("Özdeğerler:", sorted_eigenvalues[:n_components])
print("İlk 2 Özvektör:\n", eigenvector_subset)