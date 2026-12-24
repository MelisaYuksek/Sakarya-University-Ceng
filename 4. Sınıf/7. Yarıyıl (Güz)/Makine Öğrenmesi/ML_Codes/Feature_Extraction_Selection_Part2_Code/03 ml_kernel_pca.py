import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.decomposition import KernelPCA

# Adım 1: Iris veri setinin yüklenmesi
iris = load_iris()
X = iris.data
y = iris.target

# Adım 2: Kernel PCA'nın uygulanması (Gaussian RBF kernel)
kpca = KernelPCA(n_components=2, kernel='rbf', gamma=15)
X_kpca = kpca.fit_transform(X)

# Adım 3: Sonuçların görselleştirilmesi
plt.figure(figsize=(8, 6))
for i in np.unique(y):
    plt.scatter(X_kpca[y == i, 0], X_kpca[y == i, 1], 
                label=iris.target_names[i])

plt.xlabel('Kernel PCA Component 1')
plt.ylabel('Kernel PCA Component 2')
plt.title('Kernel PCA on Iris Dataset with RBF Kernel')
plt.legend()
plt.show()
