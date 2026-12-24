import matplotlib.pyplot as plt
from sklearn.decomposition import PCA, KernelPCA
from sklearn.datasets import make_circles

# Örnek veri seti oluşturma (doğrusal olmayan çember verisi)
X, y = make_circles(n_samples=300, factor=0.3, noise=0.05)

# PCA'nın uygulanması
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

# Kernel PCA'nın uygulanması (Gaussian RBF kernel)
kpca = KernelPCA(n_components=2, kernel='rbf', gamma=15)
X_kpca = kpca.fit_transform(X)

# Sonuçların görselleştirilmesi
plt.figure(figsize=(12, 5))

# PCA projeksiyonu
plt.subplot(1, 2, 1)
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=y, cmap='viridis', edgecolor='k')
plt.title("PCA Projeksiyonu")
plt.xlabel("Bileşen 1")
plt.ylabel("Bileşen 2")

# Kernel PCA projeksiyonu
plt.subplot(1, 2, 2)
plt.scatter(X_kpca[:, 0], X_kpca[:, 1], c=y, cmap='viridis', edgecolor='k')
plt.title("Kernel PCA (RBF Kernel) Projeksiyonu")
plt.xlabel("Bileşen 1")
plt.ylabel("Bileşen 2")

plt.tight_layout()
plt.show()
