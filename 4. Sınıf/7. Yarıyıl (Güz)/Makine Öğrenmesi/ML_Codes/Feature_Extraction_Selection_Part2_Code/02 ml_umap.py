import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
# pip install umap-learn
# conda install umap-learn
# NOT: numpy, llvmlite ve numba kütüphanelerini update etmen gerekebilir.
import umap

# Adım 1: Iris veri setinin yüklenmesi
iris = load_iris()
X = iris.data
y = iris.target

# Adım 2: UMAP'in uygulanması
umap_reducer = umap.UMAP(n_neighbors=15, n_components=2, random_state=42)
X_umap = umap_reducer.fit_transform(X)

# Adım 3: Sonuçların görselleştirilmesi
plt.figure(figsize=(8, 6))
for i in np.unique(y):
    plt.scatter(X_umap[y == i, 0], X_umap[y == i, 1], 
                label=iris.target_names[i])

plt.xlabel('UMAP Component 1')
plt.ylabel('UMAP Component 2')
plt.title('UMAP on Iris Dataset')
plt.legend()
plt.show()
