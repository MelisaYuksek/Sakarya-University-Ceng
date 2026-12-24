# PCA’nın Örnek Kullanımı
# Gerekli kütüphanelerin yüklenmesi
from sklearn.decomposition import PCA
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt

# Iris veri setinin yüklenmesi
iris = load_iris()
X = iris.data
y = iris.target

# PCA'nin uygulanması (2 bileşen seçildi)
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

# PCA ile indirgenmiş verinin görselleştirilmesi
plt.figure(figsize=(8,6))
for i in range(len(iris.target_names)):
    plt.scatter(X_pca[y==i, 0], X_pca[y==i, 1], label=iris.target_names[i])

plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('PCA on Iris Dataset')
plt.legend()
plt.show()
