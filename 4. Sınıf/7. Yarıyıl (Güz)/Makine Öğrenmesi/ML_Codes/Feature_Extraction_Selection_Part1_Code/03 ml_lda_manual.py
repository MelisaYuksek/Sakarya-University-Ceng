import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Adım 1: Iris veri setinin yüklenmesi
iris = load_iris()
X = iris.data
y = iris.target

# Adım 2: Sınıfların ortalama vektörlerinin hesaplanması
mean_vectors = []
for cl in np.unique(y):
    mean_vectors.append(np.mean(X[y == cl], axis=0))

# Adım 3: Sınıf içi yayılım matrisinin hesaplanması (S_W)
S_W = np.zeros((X.shape[1], X.shape[1]))
for cl, mean_vec in zip(np.unique(y), mean_vectors):
    class_sc_mat = np.zeros((X.shape[1], X.shape[1]))  # Sınıf içi scatter matris
    for row in X[y == cl]:
        row, mean_vec = row.reshape(X.shape[1], 1), mean_vec.reshape(X.shape[1], 1)
        class_sc_mat += (row - mean_vec).dot((row - mean_vec).T)
    S_W += class_sc_mat

# Adım 4: Sınıflar arası yayılım matrisinin hesaplanması (S_B)
overall_mean = np.mean(X, axis=0).reshape(X.shape[1], 1)
S_B = np.zeros((X.shape[1], X.shape[1]))
for i, mean_vec in enumerate(mean_vectors):
    n = X[y == i, :].shape[0]  # Her sınıftaki örnek sayısı
    mean_vec = mean_vec.reshape(X.shape[1], 1)  # Ortalama vektörü sütun vektörü haline getirme
    S_B += n * (mean_vec - overall_mean).dot((mean_vec - overall_mean).T)

# Adım 5: S_W^-1 * S_B'nin özdeğer ve özvektörlerinin hesaplanması
eig_vals, eig_vecs = np.linalg.eig(np.linalg.inv(S_W).dot(S_B))

# Adım 6: En yüksek özdeğerlere göre sıralama ve seçim
sorted_indices = np.argsort(abs(eig_vals))[::-1]
eig_vals = eig_vals[sorted_indices]
eig_vecs = eig_vecs[:, sorted_indices]

# Adım 7: En yüksek iki özvektörün seçilmesi ve verinin projekte edilmesi
n_components = 2
W = eig_vecs[:, :n_components]  # Projeksiyon matrisi
X_lda = X.dot(W)  # Verinin projekte edilmesi

# Adım 8: Verinin görselleştirilmesi
plt.figure(figsize=(8, 6))
for i, label in enumerate(np.unique(y)):
    plt.scatter(X_lda[y == label, 0], 
                X_lda[y == label, 1], 
                label=iris.target_names[label])

plt.xlabel('LDA Bileşen 1')
plt.ylabel('LDA Bileşen 2')
plt.title('Iris veriseti üzerinde LDA\'nın manuel hesaplanması')
plt.legend()
plt.show()
